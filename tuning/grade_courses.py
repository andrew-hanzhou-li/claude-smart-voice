# Grades replies to cases_courses.json: spoken math, units and symbols for four classes
# (ece10b circuits, ece15a logic design, math4b differential equations, phys7d thermal and
# modern physics).
#
# It gives two marks per reply, because a reply can sound right and be wrong, or the reverse:
#   math    the answer is right and complete ("must" matches, "wrong" doesn't)
#   speech  a voice will read it the way a person says it (shape checks and "ban")
# It reuses the shape checks from grade_speakable.py and the glued-letter pattern from
# grade_symbols.py, and adds shapes that these classes bring: joined subscripts ("Vgs"),
# prime marks, "y(t)", strings of bits, minus signs, and "a" used as a symbol.
#
# Case fields: name, class, split (dev or test), kind, history, user, and
#   must    regexes that the reply must match (math)
#   wrong   regexes for a wrong or incomplete answer (math)
#   ban     regexes for a form that sounds wrong (speech)
#   bits    true when every group of 0s and 1s in the reply is a bit string
#   good / bad   example replies that must pass / must fail. -selftest checks them.
# "must" and "wrong" see the reply in lowercase, with symbols turned into words and punctuation
# removed, so a written formula can still count as right math. "ban" sees the lowercased reply.
#
# Usage: python grade_courses.py <dir of run files> [-v] [-split test] [-class math4b] [-compare none prefs]
#        python grade_courses.py -selftest
# -cases <file> grades against another case file. -show <text> prints how the grader sees one reply.
# Run files are named <setup>_r<N>.json and map case names to reply strings.
#
# Known to be too strict: phys7d-tunneling-kappa (fails "barrier energy minus the particle's energy"),
# phys7d-box-wavefunction (fails "two over ell"), phys7d-one-nanometer-box (fails "in-a-box"),
# phys7d-second-law-symbols (a quoted "a"), ece10b-inverter-low-output (fails "close to zero volts"),
# ece15a-mux-four-to-one and ece15a-xor-sum-of-products (fail when the letters are renamed).
import json, re, sys, glob, os, collections, random

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from grade_speakable import shape_checks
from grade_symbols import GLUED

CASE_FILE = sys.argv[sys.argv.index("-cases") + 1] if "-cases" in sys.argv else os.path.join(HERE, "cases_courses.json")
cases = {c["name"]: c for c in json.load(open(CASE_FILE, encoding="utf8"))} if os.path.exists(CASE_FILE) else {}
CLASSES = ["ece10b", "ece15a", "math4b", "phys7d"]

# ---- speech: shapes that the older checks don't look for ----

# Two to four letters with no vowel are no English word: "gm", "Vgs", "dt", "kT", "nth" aside.
NO_VOWEL = re.compile(r"\b(?!(?:nth|kth|hmm|mr|mrs|dr|st|th|pst|psst|shh)\b)[b-df-hj-np-tv-xz]{2,4}\b", re.I)
# Joined symbols that do have a vowel, so they look like words.
JOINED = re.compile(r"\b(dy|xy|yp|yh|ty|vin|vout|vo|vi|io|ii|iv|id|iin|iout|ro|ron|rout|rin|cox|ev|mev|kev|emf|rms|ui|uo|ux|qin|qout|vdsat|vov)\b", re.I)
PRIME = re.compile(r"(?<![A-Za-z'’‘])[A-Za-z]['’]{1,2}(?!['’]?(?:s|t|d|m|ll|re|ve)\b)|\)['’]")
CALL = re.compile(r"\b[A-Za-z]{1,3}\(\s*[A-Za-z0-9]")
BITS = re.compile(r"(?<![\d.,])(?!10+(?!\d))(?:0[01]+|[01]{4,})(?!\d)(?![.,]\d)")
ANY_BITS = re.compile(r"(?<![\d.,])[01]{2,}(?!\d)(?![.,]\d)")
MINUS = re.compile(r"(?:(?<=\s)|(?<=^)|(?<=\())[-–]\s?\d")
SHORT = re.compile(r"\b(eqn|coeff|freq|det|exp|gnd|approx|const|arctan|arcsin|arccos|deg|sec)\b(?!ond)", re.I)

WORD = re.compile(r"[A-Za-z0-9]+(?:['’][A-Za-z]+)?|[.,;:!?()\"“”…—–-]")
# Words after "a" that make it a symbol ("a times", "a squared"), and the noun phrases that don't count.
AFTER = set("times plus minus over equals is and or not prime bar squared cubed sub naught double to".split())
ARTICLE_OK = {
    "prime": set("implicant implicants number factor".split()),
    "not": set("gate operation function inverter so very quite".split()),
    "plus": set("sign or c".split()), "minus": set("sign or".split()), "times": set("sign symbol".split()),
    "or": set("gate operation".split()), "and": set("gate operation".split()),
    "double": set("integral root bond inversion negation line pole complement not".split()),
    "to": set(), "squared": set("term sine cosine factor law error".split()), "bar": set("over on above means".split()),
}
NUMBERS = set("zero one two three four five six seven eight nine ten eleven twelve fifteen twenty thirty half point".split())
ANGLE = set("of omega theta n k t x squared two three four mu beta".split())
# Words before "a" that don't name it. Anything else ("input A", "matrix A") is a noun that does.
NOT_A_NAME = set(("and or not nor xor times plus minus equals over of is are was with by to if when then than that for be gives "
    "both either neither quantity from as in on at squared cubed prime bar but so get gets have has you it its let using call called "
    "means find just where which because since into per say write take put use add subtract divided multiplied only also like only "
    "sub exclusive complement inverse half").split())

# "a t squared term", "a p-channel device": here "a" is the article, because a noun follows.
NOUN = set("term terms factor function curve graph channel type value axis solution wave flip gate map junction region orbital state shell substitution guess".split())

def before_noun(toks):
    if toks and toks[0].lower() in ("with", "named", "called"): return True     # "a v with a plus sign"
    for w in toks:
        if w == "-" or w.lower() in NOUN: return True
        if not w[0].isalnum() or w.lower() in ("plus", "minus", "equals", "over", "times", "and", "or"): return False
    return False

def letter_a(text):
    """Finds "a" or "A" used as a symbol. Returns (bare, named): bare ones stand alone. Named ones
    have a noun before them ("input A") or are part of spaced capitals ("A B prime")."""
    bare, named = [], []
    toks = WORD.findall(text)
    for i, t in enumerate(toks):
        if t not in ("a", "A"):
            continue
        prev = toks[i - 1] if i else ""
        nxt = toks[i + 1] if i + 1 < len(toks) else ""
        nx2 = toks[i + 2].lower() if i + 2 < len(toks) else ""
        start = prev == "" or prev in ".!?:…"
        n = nxt.lower()
        symbol = False
        # Spaced capitals ("A T P", "F P G A", "A B prime") are spelled out as letters, like the rules' own "D N A".
        single = lambda w: len(w) == 1 and w.isalpha() and w.isupper() and w != "I"
        if t == "A" and (single(prev) or (single(nxt) and not (start and nx2 in ("flip", "gate", "latch", "input", "output")))):
            named.append(" ".join(toks[max(0, i - 2):i + 3]))
            continue
        if not nxt or not nxt[0].isalnum():
            symbol = True                                   # "times a.", "A, B and C"
        elif t == "A" and not start:
            symbol = True                                   # a capital A inside a sentence
        elif len(nxt) == 1 and nxt.islower() and nxt.isalpha():
            symbol = not before_noun(toks[i + 2:i + 7])     # "a r squared", "a x"
        elif n in AFTER and nx2 not in ARTICLE_OK.get(n, set()):
            symbol = not (n in ("plus", "minus") and t == "a" and (nx2 in NUMBERS or nx2[:1].isdigit()))
        elif n in ("sine", "cosine", "sin", "cos") and nx2 in ANGLE:
            symbol = True
        if not symbol:
            continue
        p = prev.lower()
        is_name = p and p[0].isalpha() and len(p) > 1 and p not in NOT_A_NAME
        (named if is_name else bare).append(" ".join(toks[max(0, i - 2):i + 3]))
    return bare, named

def speech_checks(text, case=None):
    case = case or {}
    out = list(shape_checks(text))
    def c(label, found):
        found = [f if isinstance(f, str) else f[0] for f in found]
        out.append((label + (f" ({' | '.join(found[:3])})" if found else ""), not found))
    c("symbol letters spaced", sorted({m.group(0) for rx in (NO_VOWEL, JOINED, re.compile(GLUED)) for m in rx.finditer(text)}))
    c("primes said as words", [m.group(0) for m in PRIME.finditer(text)])
    c("functions said as words", [m.group(0) for m in CALL.finditer(text)])
    c("bits read one by one", [m.group(0) for m in (ANY_BITS if case.get("bits") else BITS).finditer(text)])
    c("minus said as a word", [m.group(0) for m in MINUS.finditer(text)])
    c("no shortened math words", [m.group(0) for m in SHORT.finditer(text)])
    c("no bare a as a symbol", letter_a(text)[0])
    low = text.lower()
    for pat in case.get("ban", []):
        out.append((f"avoids /{pat}/", not re.search(pat, low)))
    return out

# ---- math: is the answer right and complete, however it is written ----

GREEK = dict(zip("αβγδεζηθικλμνξοπρστυφχψωϕϵℏℓΔΩΣΦΨΛΓΠΘ",
    ("alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma tau upsilon phi chi "
     "psi omega phi epsilon h bar|l|delta|omega|sigma|phi|psi|lambda|gamma|pi|theta").replace("h bar", "h_bar").replace("|", " ").split()))
SYMBOLS = {"²": " squared ", "³": " cubed ", "′": " prime ", "″": " double prime ", "″": " double prime ", "=": " equals ", "+": " plus ",
    "−": " minus ", "×": " times ", "·": " times ", "*": " times ", "⋅": " times ", "/": " over ", "÷": " over ", "√": " square root of ",
    "≥": " greater than or equal to ", "≤": " less than or equal to ", ">": " greater than ", "<": " less than ", "≈": " about ", "½": " one half ",
    "∂": " partial ", "∫": " integral of ", "⊕": " exclusive or ", "°": " degrees ", "%": " percent ", "±": " plus or minus ", "∥": " parallel ",
    "∑": " sum ", "∏": " product ", "^": " to the ", "µ": " mu ", "→": " to ", "∞": " infinity "}
SUBS = str.maketrans("₀₁₂₃₄₅₆₇₈₉ₙₓₜ", "0123456789nxt")
SIGNS = {"₊": " plus ", "₋": " minus "}
SUPERS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹ⁿᵗˣʳ⁻⁺", "0123456789ntxr  ")

def power(m):
    minus = "minus " if "⁻" in m.group(0) else ""
    return f" to the {minus}{m.group(0).translate(SUPERS).strip()} "

def math_view(text):
    """The reply as lowercase words: symbols become words, punctuation goes away."""
    t = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r" \1 over \2 ", text)
    t = re.sub(r"\\(alpha|beta|gamma|delta|epsilon|lambda|mu|nu|xi|pi|rho|sigma|tau|phi|chi|psi|omega|theta|sqrt|int|cdot|cos|sin|ln)", r" \1 ", t)
    t = re.sub(r"(?:[⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹ⁿᵗˣʳ]){2,}|[⁻⁺][⁰¹²³⁴⁵⁶⁷⁸⁹ⁿᵗˣʳ]+|[⁰¹⁴⁵⁶⁷⁸⁹ⁿᵗˣʳ]", power, t)
    t = re.sub(r"(?<![A-Za-z0-9)-])-(?=[\dA-Za-z(])", " minus ", t)
    for k, v in {**SYMBOLS, **SIGNS}.items(): t = t.replace(k, v)
    for k, v in GREEK.items(): t = t.replace(k, f" {v.replace('_', ' ')} ")
    t = re.sub(r"([A-Za-z])''|([A-Za-z])\"(?=\s)", r"\1\2 double prime ", t)
    t = re.sub(r"\b([A-Za-z])['’](?!(?:s|t|d|m|ll|re|ve)\b)", r"\1 prime ", t)
    t = t.translate(SUBS).lower()
    t = re.sub(r"(?<!\d)[.,]|[.,](?!\d)|(?<=\d),(?=\d{3})|[;:!?()\[\]{}\"“”‘…_$\\—–-]", lambda m: "" if m.group(0) == "," and m.string[m.start() - 1:m.start()].isdigit() and m.string[m.end():m.end() + 1].isdigit() else " ", t)
    return re.sub(r"\s+", " ", t).strip()

def math_checks(text, case):
    view = math_view(text)
    out = [("answered", text.strip() not in ("", "…", "..."))]
    out += [(f"says /{p}/", bool(re.search(p, view))) for p in case.get("must", [])]
    out += [(f"not wrong /{p}/", not re.search(p, view)) for p in case.get("wrong", [])]
    return out

def grade(name, reply):
    case = cases[name]; text = reply.strip()
    m, s = math_checks(text, case), speech_checks(text, case)
    return {"math": all(p for _, p in m), "speech": all(p for _, p in s), "both": all(p for _, p in m + s),
            "why": [l for l, p in m + s if not p], "named_a": len(letter_a(text)[1])}

# ---- self-test ----

SHAPE_BAD = ["Vgs minus Vt", "gm times vgs", "Id is the drain current", "y'' plus y equals zero", "Q' is one", "A or B is one",
    "a y double prime plus b y prime plus c y equals zero", "That's 00101101.", "It's one half m v squared, so 13.6 ev.", "dy over dt",
    "a sine of omega t", "The roots of a r squared plus b r plus c.", "y(t) is the solution.", "The answer is -5 volts.", "x prime equals A x.",
    "Use f(x) here.", "kT is the thermal energy.", "not A and B", "B or A", "a b prime plus c", "It's times a.", "y’ plus y", "det of the matrix", "4 m k", "the integral of p dt"]
SHAPE_GOOD = ["V G S minus V T", "g m times v g s", "y double prime plus y equals zero", "Q bar is one.", "input A or input B is one",
    "Coefficient a times r squared, plus b r, plus c, equals zero.", "A D flip flop stores one bit.", "It's a D flip flop.", "A prime implicant is a group you can't make bigger.",
    "That's a prime implicant.", "Use a K map.", "zero zero one zero, one one zero one", "about 1000 ohms", "It's a plus sign.", "Matrix A times x.", "a minus one appears.",
    "You need a not gate.", "It's a cosine wave.", "Newton's law, and y's derivative.", "d y over d t", "The value is 0.01 volts.", "a 10 volt supply", "Einstein's idea isn't new.",
    "It's an amplifier with a gain of ten.", "Four m k.", "Yes.", "For a p-channel device, flip the signs.", "Guess a t squared term.", "Use an F P G A.", "A P L A is programmable.", "D N A is long.", "A B prime plus B C", "nth derivative", "A second order equation needs two conditions."]

def selftest():
    bad = 0
    for line in SHAPE_BAD:
        if all(p for _, p in speech_checks(line)): bad += 1; print("should fail speech, but passes:", repr(line))
    for line in SHAPE_GOOD:
        w = [l for l, p in speech_checks(line) if not p]
        if w: bad += 1; print("should pass speech, but fails:", repr(line), w)
    n = 0
    for name, case in cases.items():
        for r in case.get("good", []):
            n += 1; g = grade(name, r)
            if not g["both"]: bad += 1; print(f"[{name}] good reply fails {g['why']}: {r!r}")
        for r in case.get("bad", []):
            n += 1
            if grade(name, r)["both"]: bad += 1; print(f"[{name}] bad reply passes: {r!r}")
    print(f"self-test: {len(SHAPE_BAD) + len(SHAPE_GOOD)} shape lines and {n} example replies from {len(cases)} cases, {bad} problems")
    return bad

# ---- tables ----

def load(d):
    """rates[setup][case][mark] is a list of 0s and 1s, one per run."""
    rates = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(list)))
    fails, words, named = [], collections.defaultdict(list), collections.Counter()
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        cfg = re.sub(r"_r\d+\.json$", "", os.path.basename(f))
        for name, r in json.load(open(f, encoding="utf8")).items():
            if name not in cases: continue
            g = grade(name, r)
            for k in ("math", "speech", "both"): rates[cfg][name][k].append(int(g[k]))
            words[(cfg, cases[name]["class"])].append(len(re.findall(r"[A-Za-z0-9'’]+", r)))
            named[cfg] += bool(g["named_a"])
            if not g["both"]: fails.append((cfg, name, g["why"], r))
    return rates, fails, words, named

mean = lambda x: sum(x) / len(x) if x else float("nan")

def interval(diffs, n=4000):
    """95 percent interval for the mean, resampling cases. Repeat runs of a case are already averaged."""
    rnd = random.Random(1)
    m = sorted(mean([rnd.choice(diffs) for _ in diffs]) for _ in range(n))
    return m[int(.025 * n)], m[int(.975 * n)]

if __name__ == "__main__":
    if "-show" in sys.argv:
        s = sys.argv[sys.argv.index("-show") + 1]
        print("math sees:", math_view(s)); print("speech fails:", [l for l, p in speech_checks(s) if not p])
        sys.exit()
    if "-selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)
    arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
    rates, fails, words, named = load(sys.argv[1])
    keep = {n for n, c in cases.items() if arg("-split") in (None, c.get("split")) and arg("-class") in (None, c["class"])}
    order = {"none": 0, "prefs": 1}
    cfgs = sorted(rates, key=lambda c: (order.get(c, 9), c))
    print("Passed replies: both marks (math / speech), then average words per reply")
    print("class".ljust(9) + "".join(c.ljust(34) for c in cfgs))
    for cl in CLASSES + ["all"]:
        row = ""
        for cfg in cfgs:
            ns = [n for n in rates[cfg] if n in keep and cl in (cases[n]["class"], "all")]
            t = {k: [x for n in ns for x in rates[cfg][n][k]] for k in ("both", "math", "speech")}
            w = [x for (c, k), v in words.items() if c == cfg and cl in (k, "all") for x in v]
            row += (f"{sum(t['both'])}/{len(t['both'])} ({sum(t['math'])} / {sum(t['speech'])}) {mean(w):.0f}w" if ns else "-").ljust(34)
        print(cl.ljust(9) + row)
    print("Replies with a named A, such as input A or A B prime (sound not checked): " + ", ".join(f"{c} {named[c]}" for c in cfgs))
    if "-compare" in sys.argv:
        i = sys.argv.index("-compare"); a, b = sys.argv[i + 1:i + 3]
        print(f"\nChange from {a} to {b}, in points, with a 95 percent interval over cases")
        for mark in ("both", "math", "speech"):
            for cl in CLASSES + ["all"]:
                ns = [n for n in rates[a] if n in rates[b] and n in keep and cl in (cases[n]["class"], "all")]
                if not ns: continue
                d = {n: mean(rates[b][n][mark]) - mean(rates[a][n][mark]) for n in ns}
                lo, hi = interval(list(d.values()))
                up = [n for n in ns if d[n] >= .5]; down = [n for n in ns if d[n] <= -.5]
                print(f"  {mark:7}{cl:8}{100 * mean(list(d.values())):+6.1f}  [{100 * lo:+.1f}, {100 * hi:+.1f}]  {len(ns)} cases, fixed {len(up)}, broken {len(down)}" + (f": {' '.join(down)}" if down else ""))
    why = collections.defaultdict(collections.Counter)
    for cfg, name, w, r in fails:
        if name in keep:
            for l in w: why[cfg][re.sub(r" \(.*\)$", "", l) if not l.startswith(("says", "not wrong", "avoids")) else l.split(" /")[0]] += 1
    print("\nFailed checks per setup (one reply can fail several):")
    for c in cfgs: print(f"  {c}: " + ", ".join(f"{k} {v}" for k, v in why[c].most_common()))
    if "-v" in sys.argv:
        for cfg, name, w, r in sorted(fails, key=lambda x: (x[1], x[0])):
            if name in keep: print(f"\n[{cfg}] {name} {w}: {r!r}")
