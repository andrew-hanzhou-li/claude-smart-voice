# Grades replies to cases_speakable.json for "speakability": will a text-to-speech
# voice read the reply the way a person would say it?
#
# Unlike the other graders, most checks here don't look for specific terms. They look
# at the shape of the text, so they work on any subject and on wordings nobody
# predicted: characters that aren't words, digits glued to letters, digits joined by
# slashes or colons, joined capitals, unit symbols after numbers and so on. Each case
# also has a loose "must" check (did it answer at all) and a few case-specific bans.
#
# Usage: python grade_speakable.py <dir of run files> [-v]
# Run files are named <setup>_r<N>.json and map case names to reply strings.
import json, re, sys, glob, os, collections

HERE = os.path.dirname(os.path.abspath(__file__))
cases = {c["name"]: c for c in json.load(open(os.path.join(HERE, "cases_speakable.json"), encoding="utf8"))}

# Letters (including accented Latin letters, but not the × and ÷ signs that sit in
# that Unicode range), digits, whitespace and sentence punctuation. "…" is the
# silent reply from the musing rule.
def allowed(ch):
    if ch.isascii():
        return ch.isalnum() or ch.isspace() or ch in ".,?!'\";:()-"
    if ch in "…‘’“”–—":
        return True
    return "À" <= ch <= "ɏ" and ch not in "×÷"

UNITS = ("mg mcg kg g mm cm km m mL ml L lb lbs oz ft tsp tbsp mph kph psi rpm bpm Hz kHz MHz GHz "
         "kB KB MB GB TB mAh W kW kWh V mV mA K ms min hr hrs mol mmol mM atm Pa kPa cal kcal J kJ "
         "eV dB dBm nm pt qt gal yd mi").split()
UNIT_RE = re.compile(r"\d\s*(" + "|".join(map(re.escape, UNITS)) + r")\b")
SHORT_WORDS = re.compile(r"\b(cos|sin|tan|ln|lim|avg|approx|vs|tsp|tbsp|lbs|mph|bpm|bps|mmhg)\b", re.I)
DOTTED_ABBR = re.compile(r"\b(e\.g|i\.e|etc|vs|approx|cf|incl|fig|eq|pp|ave|hrs?|yrs?|ft|lbs?|oz|tsp|tbsp)\.", re.I)
DOTTED_INITIALS = re.compile(r"\b(?:[A-Za-z]\.){2,}")

def shape_checks(text):
    """Checks that look only at the shape of the text, so they work on any subject.
    Returns (label, passed) pairs. grade_tasks.py reuses this."""
    out = []
    def c(label, ok): out.append((label, bool(ok)))
    bad = sorted({ch for ch in text if not allowed(ch)})
    c("only words and punctuation" + (f" (found {''.join(bad)})" if bad else ""), not bad)

    tokens = re.findall(r"[A-Za-z0-9]+", text)
    glued = [t for t in tokens if re.search(r"\d", t) and re.search(r"[A-Za-z]", t)
             and not re.fullmatch(r"\d+(st|nd|rd|th|s)", t)]
    c("no digits glued to letters" + (f" ({' '.join(glued[:3])})" if glued else ""), not glued)

    c("no digits joined by / : or dash", not re.search(r"\d\s*[/:\-–—]\s*\d", text))
    c("no dotted version numbers", not re.search(r"\d+\.\d+\.\d+", text))

    caps = re.findall(r"\b\w*[A-Z]{2,}\w*\b", text)
    c("no joined capitals" + (f" ({' '.join(caps[:3])})" if caps else ""), not caps)
    mixed = [t for t in tokens if re.fullmatch(r"[A-Za-z]{2,4}", t) and re.search(r".[A-Z]", t) and not t.isupper()]
    c("no mixed-case abbreviations" + (f" ({' '.join(mixed[:3])})" if mixed else ""), not mixed)

    c("no unit symbols after numbers", not UNIT_RE.search(text))
    c("no shortened words", not SHORT_WORDS.search(text))
    c("no abbreviations with periods", not DOTTED_ABBR.search(text)
      and not [m for m in DOTTED_INITIALS.findall(text) if m.lower() not in ("a.m.", "p.m.")])
    c("no list or heading formatting", not re.search(r"(?m)^\s*([-*•#]|\d+[.)])\s", text))
    return out

def checks(name, r):
    out = []
    def c(label, ok): out.append((label, bool(ok)))
    text = r.strip()
    low = text.lower()
    c("answered", text not in ("", "…", "..."))
    out += shape_checks(text)

    case = cases.get(name, {})
    for pat in case.get("must", []):
        c(f"mentions /{pat}/", re.search(pat, low))
    for pat in case.get("ban", []):
        c(f"avoids /{pat}/", not re.search(pat, low))
    return out

def short(label):
    return re.sub(r" \(.*\)$", "", label)

if __name__ == "__main__":
    d = sys.argv[1]
    per = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
    why = collections.defaultdict(collections.Counter)
    fails = collections.defaultdict(list)
    words = collections.defaultdict(list)
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        cfg = re.sub(r"_r\d+\.json$", "", os.path.basename(f))
        for name, r in json.load(open(f, encoding="utf8")).items():
            if name not in cases:
                continue
            res = checks(name, r)
            ok = all(p for _, p in res)
            per[cfg][name][0] += ok
            per[cfg][name][1] += 1
            words[cfg].append(len(re.findall(r"[A-Za-z0-9'’]+", r)))
            for label, p in res:
                if not p:
                    why[cfg][short(label)] += 1
            if not ok:
                fails[(cfg, name)].append((r, [l for l, p in res if not p]))
    cfgs = sorted(per)
    print("case".ljust(26) + "split ".ljust(6) + "".join(c[:16].ljust(17) for c in cfgs))
    for name, case in cases.items():
        row = "".join((f"{per[c][name][0]}/{per[c][name][1]}" if per[c][name][1] else "-").ljust(17) for c in cfgs)
        print(name.ljust(26) + case["split"].ljust(6) + row)
    for split in ("dev", "test", "hard", None):
        names = [n for n, cs in cases.items() if split is None or cs["split"] == split]
        row = ""
        for c in cfgs:
            row += f"{sum(per[c][n][0] for n in names)}/{sum(per[c][n][1] for n in names)}".ljust(17)
        print((split or "TOTAL").upper().ljust(32) + row)
    print("AVG WORDS".ljust(32) + "".join(f"{sum(words[c]) / max(len(words[c]), 1):.1f}".ljust(17) for c in cfgs))
    print("\nFailed checks per setup (one reply can fail several):")
    for c in cfgs:
        print(f"  {c}: " + ", ".join(f"{k} {v}" for k, v in why[c].most_common()))
    if "-v" in sys.argv:
        for (cfg, name), fl in sorted(fails.items()):
            for r, w in fl[:2]:
                print(f"\n[{cfg}] {name} {w}: {r!r}")
