"""Checks every covering in coverings/. Usage: python3 check.py  (standard library only)
File name C{v}_{k}_{t}_{b}.txt: one block per line, points numbered 1..v, b blocks."""
import glob, itertools, math, os, re
here = os.path.dirname(os.path.abspath(__file__))
for f in sorted(glob.glob(os.path.join(here, "coverings", "**", "C*.txt"), recursive=True)):
    v, k, t, b = map(int, re.match(r"C(\d+)_(\d+)_(\d+)_(\d+)", os.path.basename(f)).groups())
    lines = [[int(x) for x in line.split()] for line in open(f) if line.strip()]
    ok = len(lines) == b and all(len(x) == len(set(x)) == k and min(x) >= 1 and max(x) <= v for x in lines)
    covered = {s for x in lines for s in itertools.combinations(sorted(x), t)}
    good = ok and len(covered) == math.comb(v, t)
    print(os.path.relpath(f, here), len(lines), "blocks,", len(covered), "of", math.comb(v, t), "subsets covered:", "OK" if good else "FAILED")
