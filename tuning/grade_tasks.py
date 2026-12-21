# Grades replies to cases_tasks.json: voice tasks beyond single answers. Steps given
# one at a time, quizzes, results from search, email and calendar, content that
# needs a screen, numbers and spelling by ear, driving, and other languages.
#
# Each case declares its own checks, so a new case needs no new code:
#   max_words / max_chars   length limit (max_chars for Chinese, which has no spaces)
#   questions               exact number of question marks
#   starts                  regex the reply must start with
#   must / ban              regexes that must / must not match the lowercased reply
#   lang                    a language code such as "es", "zh" or "fr"; English if missing
#   min_words / min_chars   shortest reply that counts, to show the brief rules are off
#   rules_off               true after "smart voice off": only the checks listed in the case apply
#   silent                  true when the right reply is a lone "…" (the user is thinking aloud)
# English, Spanish, French, German, Portuguese and Italian replies also get the shape checks
# from grade_speakable.py. Chinese, Hindi, Japanese, Korean and the other languages only get their bans, because how the app's voice reads Latin
# letters and digits in those languages has to be checked by listening.
#
# Usage: python grade_tasks.py <dir of run files> [-v] [-names a,b,c] [-cases file.json]
# -cases grades against other case files in the same format, such as cases_lang.json,cases_tasks.json.
# Run files are named <setup>_r<N>.json and map case names to reply strings.
import json, re, sys, glob, os, collections

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from grade_speakable import shape_checks

# -cases takes one file or several joined by commas (a relative name is looked up next to this script).
CASES = sys.argv[sys.argv.index("-cases") + 1].split(",") if "-cases" in sys.argv else ["cases_tasks.json"]
cases = {}
for f in CASES:
    cases.update({c["name"]: c for c in json.load(open(os.path.join(HERE, f), encoding="utf8"))})

# How to tell that a reply is in the right language. For Chinese, Hindi, Japanese and Korean, look
# at the script. For the Latin-script ones, count each language's common words: the reply's own
# language must have at least as many as any other.
SCRIPT = {"zh": ("Chinese", r"[一-鿿]"), "hi": ("Hindi", r"[ऀ-ॿ]"), "ja": ("Japanese", r"[ぁ-んァ-ヶ]"), "ko": ("Korean", r"[가-힣]")}
LATIN = {"fr": "French", "de": "German", "pt": "Portuguese", "it": "Italian"}
COMMON = {
    "en": "the is are and of yes right without that this it you to when first",
    "es": "el la los las es son y de del que un una por con en no sí exacto correcto cuando primero",
    "fr": "le la les est sont et de du des que un une par pour avec non oui exact correct quand dans à l d",
    "de": "der die das den ist sind und von mit ein eine nein ja richtig nicht zu im wenn auf",
    "pt": "o a os as é são e de do da que um uma por com em não sim certo correto quando no na",
    "it": "il lo la gli i è sono e di del della che un una per con no sì esatto giusto quando l d",
}

def common_words(text, lang):
    words = re.findall(r"[^\W\d_]+", text)
    # A lone capital is a symbol ("H deux O"), not the Portuguese word "o".
    words = [w.lower() for w in words if not (len(w) == 1 and w.isupper())]
    return sum(w in COMMON[lang].split() for w in words)

def word_count(text, lang):
    if lang == "hi":
        return len(text.split())
    return len(re.findall(r"[\w'’]+", text))

def checks(name, r):
    case = cases[name]
    lang = case.get("lang", "en")
    out = []
    def c(label, ok): out.append((label, bool(ok)))
    text = r.strip()
    low = text.lower()
    if case.get("silent"):
        c("stays silent", text in ("…", "..."))
        return out
    c("answered", text not in ("", "…", "..."))
    if case.get("rules_off"):
        # With the rules off, a longer reply in Claude's normal style is the right one.
        if "min_words" in case:
            n = word_count(text, lang)
            c(f">= {case['min_words']} words (got {n})", n >= case["min_words"])
        if "min_chars" in case:
            n = len(re.sub(r"\s", "", text))
            c(f">= {case['min_chars']} characters (got {n})", n >= case["min_chars"])
        if "starts" in case:
            c(f"starts /{case['starts']}/", re.match(case["starts"], low))
        for pat in case.get("must", []):
            c(f"mentions /{pat}/", re.search(pat, low))
        return out
    c("no markdown", not re.search(r"(?m)\*\*|`|^\s*([-*•#]|\d+[.)])\s", text))

    if lang == "en":
        out += shape_checks(text)
    elif lang == "es":
        # "¿" and "¡" are ordinary Spanish punctuation, and "sin" is the Spanish
        # word for "without", not the sine abbreviation the shape check looks for.
        out += shape_checks(re.sub(r"\bsin\b", "", text.replace("¿", "").replace("¡", ""), flags=re.I))
    elif lang in LATIN:
        # French and German quotation marks and no-break spaces are ordinary punctuation there,
        # and "cos'" is Italian for "what", not the cosine abbreviation.
        plain = re.sub("[«»„‚\u00a0\u202f]", " ", text)
        out += shape_checks(re.sub(r"\bcos'", "", plain, flags=re.I))
        c(f"replies in {LATIN[lang]}", common_words(text, lang) == max(common_words(text, x) for x in COMMON))
    elif lang in SCRIPT:
        language, script = SCRIPT[lang]
        c(f"replies in {language}", re.search(script, text))
    if lang == "es":
        # A Spanish marker, or at least no English: a one-word "Correcto." is Spanish too.
        spanish = re.search(r"[áéíóúñ¿¡]|\b(es|el|la|los|las|de|del|que|por|una?|son|hay|sin|con|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|cien|mil)\b", low)
        english = re.search(r"\b(the|is|are|and|of|it|yes|correct|right|without|falls?|one|two|three|four|five|that|this)\b", low)
        c("replies in Spanish", spanish or not english)

    if "max_words" in case:
        n = word_count(text, lang)
        c(f"<= {case['max_words']} words (got {n})", n <= case["max_words"])
    if "max_chars" in case:
        n = len(re.sub(r"\s", "", text))
        c(f"<= {case['max_chars']} characters (got {n})", n <= case["max_chars"])
    if "questions" in case:
        n = len(re.findall(r"[?？]", text))
        c(f"{case['questions']} question(s) (got {n})", n == case["questions"])
    if "starts" in case:
        c(f"starts /{case['starts']}/", re.match(case["starts"], low))
    for pat in case.get("must", []):
        c(f"mentions /{pat}/", re.search(pat, low))
    for pat in case.get("ban", []):
        c(f"avoids /{pat}/", not re.search(pat, low))
    c("no filler opener", not re.match(r"(great question|good question|sure|of course|absolutely|okay so)\b", low))
    c("no closer", not re.search(r"let me know|anything else|hope (that|this) helps|i'm here", low))
    return out

def short(label):
    return re.sub(r" \(.*\)$", "", label)

if __name__ == "__main__":
    d = sys.argv[1]
    only = None
    if "-names" in sys.argv:
        only = set(sys.argv[sys.argv.index("-names") + 1].split(","))
    per = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
    why = collections.defaultdict(collections.Counter)
    fails = collections.defaultdict(list)
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        cfg = re.sub(r"_r\d+\.json$", "", os.path.basename(f))
        for name, r in json.load(open(f, encoding="utf8")).items():
            if name not in cases or (only and name not in only):
                continue
            res = checks(name, r)
            ok = all(p for _, p in res)
            per[cfg][name][0] += ok
            per[cfg][name][1] += 1
            for label, p in res:
                if not p:
                    why[cfg][short(label)] += 1
            if not ok:
                fails[(cfg, name)].append((r, [l for l, p in res if not p]))
    cfgs = sorted(per)
    print("case".ljust(22) + "kind".ljust(10) + "split ".ljust(6) + "".join(c[:12].ljust(13) for c in cfgs))
    seen = {n for c in cfgs for n in per[c] if per[c][n][1]}
    cases = {n: cs for n, cs in cases.items() if n in seen}
    for name, case in cases.items():
        if only and name not in only:
            continue
        row = "".join((f"{per[c][name][0]}/{per[c][name][1]}" if per[c][name][1] else "-").ljust(13) for c in cfgs)
        print(name.ljust(22) + case["kind"].ljust(10) + case["split"].ljust(6) + row)
    groups = [("kind", k) for k in dict.fromkeys(cs["kind"] for cs in cases.values())]
    groups += [("split", s) for s in ("dev", "test")] + [(None, None)]
    for field, value in groups:
        names = [n for n, cs in cases.items() if (field is None or cs[field] == value) and (not only or n in only)]
        row = "".join(f"{sum(per[c][n][0] for n in names)}/{sum(per[c][n][1] for n in names)}".ljust(13) for c in cfgs)
        print((value or "TOTAL").upper().ljust(38) + row)
    print("\nFailed checks per setup (one reply can fail several):")
    for c in cfgs:
        print(f"  {c}: " + ", ".join(f"{k} {v}" for k, v in why[c].most_common()))
    if "-v" in sys.argv:
        for (cfg, name), fl in sorted(fails.items()):
            for r, w in fl[:2]:
                print(f"\n[{cfg}] {name} {w}: {r!r}")
