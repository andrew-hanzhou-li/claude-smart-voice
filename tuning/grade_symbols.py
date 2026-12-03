import json, re, sys, glob, os, collections, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("gp", os.path.join(here, "grade_pronunciation.py")); gp = importlib.util.module_from_spec(spec); spec.loader.exec_module(gp)
GLUED = r"\bd(I|t|x|p|q|v|B|y|s|E|U|W|r|Q|V)\b|\bmv\b|\bd\^?2x\b"
BARE_A = r"(^|[\s,(])[aA](?=\s+(sine|sin|times|cosine|cos|equals)\b)"
def checks(name, r):
    out = gp.checks(name, r)
    if name in ("statement-check-cross", "musing-filler"):
        return out
    out.append(("symbol letters spaced", not re.search(GLUED, r)))
    out.append(("no bare a/A as a symbol", not re.search(BARE_A, r)))
    return out
if __name__ == "__main__":
    d = sys.argv[1]; per = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0])); fails = []
    names = [c["name"] for c in json.load(open(os.path.join(here, "cases_symbols.json"), encoding="utf8"))]
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        cfg = re.sub(r"_r\d+\.json$", "", os.path.basename(f))
        for name, r in json.load(open(f, encoding="utf8")).items():
            res = checks(name, r); ok = all(p for _, p in res); per[cfg][name][0] += ok; per[cfg][name][1] += 1
            if not ok: fails.append((cfg, name, [l for l, p in res if not p], r))
    cfgs = sorted(per)
    print("case".ljust(24) + "".join(x[:16].ljust(17) for x in cfgs))
    for n in names: print(n.ljust(24) + "".join((f"{per[x][n][0]}/{per[x][n][1]}" if per[x][n][1] else "-").ljust(17) for x in cfgs))
    print("TOTAL".ljust(24) + "".join(f"{sum(v[0] for v in per[x].values())}/{sum(v[1] for v in per[x].values())}".ljust(17) for x in cfgs))
    if "-v" in sys.argv:
        for cfg, n, why, r in fails: print(f"\n[{cfg}] {n} {why}: {r[:200]!r}")
