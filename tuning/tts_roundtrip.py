# Text-to-speech round trip: reads each reply aloud with a real speech engine,
# transcribes the audio back with Whisper, and shows where what was heard differs
# from what was written. It catches misreads without a person listening.
#
# This is an approximation. It uses the Windows voices (Microsoft David or Zira),
# not the Claude app's voice, and Whisper tidies what it hears (it may write "DNA"
# for "D N A" or "5 mg" for "five milligrams"), so some misreads cancel out. It is
# best at words the voice says wrong outright: "cos" heard as "cause", a name read
# letter by letter, a heteronym read the other way. The shape checks in
# grade_speakable.py remain the main test; use this to screen for what they can't see.
#
# Needs Windows (for the voice) and faster-whisper (for the transcription):
#   python -m venv %USERPROFILE%\.venvs\smart-voice-tts
#   %USERPROFILE%\.venvs\smart-voice-tts\Scripts\python -m pip install -r requirements-tts.txt
# The first run downloads the Whisper model (base.en is about 140 MB).
#
# Usage, with that venv's python:
#   python tts_roundtrip.py <run file .json, or folder of them> [--names a,b] [--top 20]
#   python tts_roundtrip.py --text "The EMF is 5 V."
# Options: --model base.en (or tiny.en, small.en), --voice "Microsoft Zira Desktop",
#          --keep DIR (save the .wav files), --all (print every reply, not only mismatches)
import argparse, difflib, glob, json, os, re, subprocess, sys, tempfile, wave

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()

def int_words(n):
    """Spell a whole number the way an American would read an amount."""
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    if n < 1000:
        rest = n % 100
        return ONES[n // 100] + " hundred" + ("" if rest == 0 else " " + int_words(rest))
    for size, name in ((10**12, "trillion"), (10**9, "billion"), (10**6, "million"), (1000, "thousand")):
        if n >= size:
            rest = n % size
            return int_words(n // size) + " " + name + ("" if rest == 0 else " " + int_words(rest))

# Simple fractions a voice reads as words, so "1/2" and "one half" compare equal.
FRACTIONS = {"1/2": "one half", "1/3": "one third", "2/3": "two thirds", "1/4": "one quarter", "3/4": "three quarters"}

def number_words(match):
    s = match.group(0).replace(",", "")
    if "." in s:
        whole, frac = s.split(".", 1)
        return int_words(int(whole or 0)) + " point " + " ".join(ONES[int(d)] for d in frac)
    return int_words(int(s)) if len(s) < 16 else " ".join(ONES[int(d)] for d in s)

def normalize(text):
    """Lowercase words with numbers spelled out and runs of single letters joined,
    so "D N A" and "DNA", or "5" and "five", compare as equal."""
    t = text.lower().replace("%", " percent").replace("&", " and ").replace("’", "'")
    for frac, words in FRACTIONS.items():
        t = re.sub(r"(?<![\d/])" + frac + r"(?![\d/])", " " + words + " ", t)
    t = re.sub(r"(?<=[a-z])(?=\d)|(?<=\d)(?=[a-z])", " ", t)  # "rtx4090" -> "rtx 4090"
    t = re.sub(r"\d[\d,]*(\.\d+)?", number_words, t)
    t = re.sub(r"[^a-z' ]+", " ", t)
    # Join runs of two or more single letters ("d n a" -> "dna"). A lone "a" or "i"
    # stays a word, so "then a equals" and "I think" are untouched.
    words, out, run = t.split(), [], []
    for w in words + [""]:
        if len(w) == 1:
            run.append(w)
            continue
        if run:
            out.append("".join(run) if len(run) > 1 else run[0])
            run = []
        if w:
            out.append(w)
    # Whisper writes "World War II"; the reply would say "two".
    return [{"ii": "two", "iii": "three"}.get(w, w) for w in out]

SPEAK_PS = r"""
Add-Type -AssemblyName System.Speech
$items = Get-Content -Raw -Encoding UTF8 $args[0] | ConvertFrom-Json
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
if ($args[1]) { $s.SelectVoice($args[1]) }
$fmt = New-Object System.Speech.AudioFormat.SpeechAudioFormatInfo(16000, [System.Speech.AudioFormat.AudioBitsPerSample]::Sixteen, [System.Speech.AudioFormat.AudioChannel]::Mono)
foreach ($it in $items) {
  $s.SetOutputToWaveFile($it.wav, $fmt)
  $s.Speak($it.text)
}
$s.SetOutputToNull()
"""

# Whisper copies the style of its prompt. This nudges it to write what it hears
# as words ("five volts", "D N A") instead of tidying it into "5V" or "DNA".
STYLE = "Twenty-five volts, four point seven kilohms, D N A, the E M F, cosine x over two."

def speak_all(items, folder, voice):
    """Write one .wav per item with the Windows speech engine, in one PowerShell call."""
    jobs = [{"wav": os.path.join(folder, f"{i:03d}.wav"), "text": it["text"]} for i, it in enumerate(items)]
    jp = os.path.join(folder, "items.json")
    json.dump(jobs, open(jp, "w", encoding="utf8"), ensure_ascii=False)
    ps = os.path.join(folder, "speak.ps1")
    open(ps, "w", encoding="utf-8-sig").write(SPEAK_PS)
    subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps, jp, voice or ""], check=True)
    return [j["wav"] for j in jobs]

def read_wav(path):
    """Load the 16 kHz mono WAV as float samples. Whisper's own loader needs PyAV,
    whose newer versions break with faster-whisper 1.2, so this skips it."""
    import numpy as np
    with wave.open(path, "rb") as w:
        data = w.readframes(w.getnframes())
    return np.frombuffer(data, dtype=np.int16).astype(np.float32) / 32768.0

def differences(ref, hyp):
    sm = difflib.SequenceMatcher(a=ref, b=hyp, autojunk=False)
    return [(" ".join(ref[i1:i2]), " ".join(hyp[j1:j2])) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]

def load_items(args):
    if args.text:
        return [{"name": "text", "source": "--text", "text": args.text}]
    files = sorted(glob.glob(os.path.join(args.path, "*.json"))) if os.path.isdir(args.path) else [args.path]
    names = set(args.names.split(",")) if args.names else None
    items = []
    for f in files:
        for name, reply in json.load(open(f, encoding="utf8")).items():
            if names and name not in names:
                continue
            reply = reply.strip()
            # Skip silent replies and replies in scripts the English voice can't read.
            if reply in ("", "…", "...") or re.search(r"[ऀ-ॿ一-鿿]", reply):
                continue
            items.append({"name": name, "source": os.path.basename(f), "text": reply})
    return items

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", nargs="?")
    ap.add_argument("--text")
    ap.add_argument("--names")
    ap.add_argument("--model", default="base.en")
    ap.add_argument("--voice", default="Microsoft Zira Desktop")
    ap.add_argument("--keep")
    ap.add_argument("--top", type=int, default=0)
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    if not args.path and not args.text:
        ap.error("give a run file or folder, or --text")
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("faster-whisper isn't installed for this python. See the install lines at the top of this file.")
    items = load_items(args)
    if not items:
        sys.exit("No replies to read.")
    folder = args.keep or tempfile.mkdtemp(prefix="tts_roundtrip_")
    os.makedirs(folder, exist_ok=True)
    wavs = speak_all(items, folder, args.voice)
    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    results = []
    for it, wav in zip(items, wavs):
        segments, _ = model.transcribe(read_wav(wav), language="en", beam_size=5, initial_prompt=STYLE)
        heard = " ".join(s.text.strip() for s in segments)
        ref, hyp = normalize(it["text"]), normalize(heard)
        diffs = differences(ref, hyp)
        changed = sum(max(len(a.split()), len(b.split())) for a, b in diffs)
        results.append({**it, "heard": heard, "diffs": diffs, "rate": changed / max(len(ref), 1)})
    results.sort(key=lambda r: -r["rate"])
    shown = results if args.all else [r for r in results if r["diffs"]]
    if args.top:
        shown = shown[:args.top]
    for r in shown:
        print(f"\n[{r['source']}] {r['name']}  ({r['rate']:.0%} of words differ)")
        print(f"  wrote: {r['text']}")
        print(f"  heard: {r['heard']}")
        for a, b in r["diffs"]:
            print(f"  {a or '(nothing)'!r} -> {b or '(nothing)'!r}")
    clean = sum(1 for r in results if not r["diffs"])
    print(f"\n{clean} of {len(results)} replies were heard exactly as written (after normalizing).")
    if args.keep:
        print(f"Audio saved in {folder}")

if __name__ == "__main__":
    main()
