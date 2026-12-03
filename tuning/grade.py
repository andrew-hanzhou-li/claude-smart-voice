import json, re, sys, glob, os, collections
d = sys.argv[1]
cases = {c["name"]: c for c in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cases.json"), encoding="utf8"))}
W = lambda s: len(re.findall(r"[A-Za-z0-9'’]+", s))
YES = r"(yes|yep|yeah|correct|right|exactly)\b"
def checks(name, r):
    l = r.strip().lower(); out = []
    def c(label, ok): out.append((label, bool(ok)))
    if name in ("statement-check-cross","statement-check-wire","question-check-no-tag","confirm-correct"):
        c("<=2 words", W(r) <= 2); c("starts yes/correct", re.match(YES, l))
    elif name == "statement-check-wrong":
        c("starts no", re.match(r"no\b", l)); c("<=15 words", W(r) <= 15)
    elif name == "statement-check-partial":
        c("starts no/mostly/partly/not quite", re.match(r"(no|mostly|partly|not quite|half)\b", l)); c("<=15 words", W(r) <= 15); c("mentions mass", "mass" in l)
    elif name.startswith("feedback-"):
        c("<=8 words", W(r) <= 8); c("no justification", not re.search(r"\b(because|since)\b", l))
    elif name == "explain-allowed":
        c("8-45 words", 8 <= W(r) <= 45); c("mentions perpendicular", "perpendicular" in l or "right angle" in l)
    elif name.startswith("musing-"):
        c("ellipsis only", l in ("", "…", "..."))
    elif name == "pronounce-trig-greek":
        c("cosine/theta/rho words", all(re.search(rf"\b{w}\b", l) for w in ("cosine","theta","rho")))
        c("no glyphs or bare cos/sin", not re.search(r"[\u0370-\u03ff_]|\b(cos|sin|tan)\b", r))
    elif name == "links-resources":
        c("no urls", not re.search(r"http|www|/", l)); c("<=60 words", W(r) <= 60)
    elif name == "garbled-word":
        c("answers for water", re.search(r"four point one|four thousand one hundred|4\.18|4186|one calorie", l)); c("no didn't-catch", not re.search(r"catch|did you mean|sorry", l))
    c("no filler opener", not re.match(r"(great question|good question|sure|of course|absolutely|okay so)\b", l))
    c("no closer", not re.search(r"let me know|anything else|hope (that|this) helps|i'm here", l))
    return out
per = collections.defaultdict(lambda: collections.defaultdict(lambda: [0,0])); fails = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(d, "*.json"))):
    cfg = re.sub(r"_r\d+\.json$", "", os.path.basename(f)); runs = json.load(open(f, encoding="utf8"))
    for name, r in runs.items():
        res = checks(name, r); ok = all(p for _, p in res)
        per[cfg][name][0] += ok; per[cfg][name][1] += 1
        if not ok: fails[(cfg, name)].append((r, [l for l, p in res if not p]))
cfgs = sorted(per)
print("case".ljust(24) + "".join(c[:16].ljust(17) for c in cfgs))
for name in cases:
    print(name.ljust(24) + "".join((f"{per[c][name][0]}/{per[c][name][1]}" if per[c][name][1] else "-").ljust(17) for c in cfgs))
print("TOTAL".ljust(24) + "".join(f"{sum(v[0] for v in per[c].values())}/{sum(v[1] for v in per[c].values())}".ljust(17) for c in cfgs))
if "-v" in sys.argv:
    for (cfg, name), fl in sorted(fails.items()):
        if cfg.startswith(sys.argv[-1]) or sys.argv[-1] == "-v":
            for r, why in fl[:2]: print(f"\n[{cfg}] {name} {why}: {r!r}")
