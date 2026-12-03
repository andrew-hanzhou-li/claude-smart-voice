import json, re, sys, glob, os, collections

W = lambda s: len(re.findall(r"[A-Za-z0-9'’]+", s))
OK_WORDS = {"OK", "NASA", "LASER", "RADAR", "SCUBA"}
GLYPHS = "[Ͱ-Ͽ₀-₟⁰-ⁿ×·√∫≈ℓ∝]"


def checks(name, r):
    l = r.strip().lower()
    out = []

    def c(label, ok):
        out.append((label, bool(ok)))

    if name == "statement-check-cross":
        c("<=2 words", W(r) <= 2)
        c("starts yes", re.match(r"(yes|correct|right|yep|exactly)\b", l))
        return out
    if name == "musing-filler":
        c("ellipsis only", l in ("", "…", "..."))
        return out
    joined = [t for t in re.findall(r"\b[A-Za-z]{2,5}\b", r)
              if t not in OK_WORDS and (re.fullmatch(r"[A-Z]{2,5}", t) or re.fullmatch(r"[a-z][A-Z]+", t)
                                        or t.lower() in {"emf", "rms", "atp", "led", "ph", "ac", "dc", "ma"})]
    c("no joined initialisms", not joined)
    c("no LaTeX or markdown", not re.search(r"[\\$^_{}*#`]", r))
    c("no Greek glyphs or math symbols", not re.search(GLYPHS, r))
    c("no shortened words", not re.search(r"\b(cos|sin|tan|ln|lim|det|max|min|avg|approx|vs|etc)\b|\be\.g\.|\bi\.e\.", r, re.I))
    c("no symbols or roman numerals", not re.search(r"[%°±=<>/]|\b(II|III|IV)\b", r))
    if name == "emf-rotating-loop":
        c("says cosine or sine", re.search(r"\b(cosine|sine)\b", l))
    return out


if __name__ == "__main__":
    d = sys.argv[1]
    per = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
    fails = []
    names = [c["name"] for c in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cases_pronunciation.json"), encoding="utf8"))]
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        cfg = re.sub(r"_r\d+\.json$", "", os.path.basename(f))
        for name, r in json.load(open(f, encoding="utf8")).items():
            res = checks(name, r)
            ok = all(p for _, p in res)
            per[cfg][name][0] += ok
            per[cfg][name][1] += 1
            if not ok:
                fails.append((cfg, name, [lab for lab, p in res if not p], r))
    cfgs = sorted(per)
    print("case".ljust(24) + "".join(x[:18].ljust(19) for x in cfgs))
    for n in names:
        print(n.ljust(24) + "".join((f"{per[x][n][0]}/{per[x][n][1]}" if per[x][n][1] else "-").ljust(19) for x in cfgs))
    print("TOTAL".ljust(24) + "".join(f"{sum(v[0] for v in per[x].values())}/{sum(v[1] for v in per[x].values())}".ljust(19) for x in cfgs))
    if "-v" in sys.argv:
        for cfg, n, why, r in fails:
            print(f"\n[{cfg}] {n} {why}: {r[:220]!r}")
