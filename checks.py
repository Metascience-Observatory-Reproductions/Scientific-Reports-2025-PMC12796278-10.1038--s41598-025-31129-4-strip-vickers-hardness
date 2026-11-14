"""Consistency checks that need no generator code (only the transcribed values and the exported
MATLAB randn stream): the paper's own Table 1 against the six sheets, how tightly the recipe is
pinned down, and the sheet layout against the stream. Run:  python checks.py"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "strip_vickers_hardness.csv")))
z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv"))])

# sheet -> (Table 1 name, workbook, first draw 0-based, Table 1 average, Table 1 SD)
SHEETS = {
    "A1-Strip 1# operating side": ("Strip 1# operating side", "MOESM4", 600, 175.1, 22.9),
    "A2-Strip 1# central": ("Strip 1# central", "MOESM2", 800, 167.5, 17.3),
    "A3-Strip 1# drive side": ("Strip 1# drive side", "MOESM3", 1000, 171.4, 18.8),
    "A4-Strip 2# operating side": ("Strip 2# operating side", "MOESM1", 0, 182.0, 19.5),
    "A5-Strip 2# central": ("Strip 2# central", "MOESM5", 200, 175.3, 17.0),
    "A6-Strip 2# drive side": ("Strip 2# drive side", "MOESM6", 400, 180.9, 16.9),
}
data = {}
for r in rows:
    data.setdefault(r["sheet"], {})[int(r["Name"])] = float(r["value"])
vals = {s: np.array([data[s][k] for k in range(1, 201)]) for s in SHEETS}

print("1. Table 1 (average, SD) recomputed from the 200 values of each sheet (SD with n-1)")
n_match = 0
for s, (t1name, wb, start, mean1, sd1) in SHEETS.items():
    v = vals[s]
    m, sd = v.mean(), v.std(ddof=1)
    ok = abs(m - mean1) <= 0.05 + 1e-9 and abs(sd - sd1) <= 0.05 + 1e-9
    n_match += ok
    print(f"   {t1name:24s} Table 1: {mean1:6.1f} / {sd1:4.1f}   sheet ({wb}): {m:7.2f} / {sd:5.2f}   "
          f"{'matches' if ok else 'DIFFERS'}")
print(f"   -> {n_match} of 6 rows of Table 1 equal the mean and SD of the sheet values")
v = vals["A1-Strip 1# operating side"]
wins = [(i, j) for i in range(200) for j in range(i + 10, 201)]
hits = [(i + 1, j) for i, j in wins
        if abs(v[i:j].mean() - 175.1) < 0.05 and abs(v[i:j].std(ddof=1) - 22.9) < 0.05]
print(f"   Strip 1# operating side: contiguous windows of >= 10 Names with mean 175.1 and SD 22.9: "
      f"{len(hits)} of {len(wins)}")

print("\n2. How tightly the recipe is pinned down: value = round(a + b*randn, 1) on the sheet's 200 draws")
for s, (t1name, wb, start, *_ ) in SHEETS.items():
    zz, v = z[start:start + 200], vals[s]
    found = {}
    for dec in (0, 1):
        st = 10.0 ** -dec
        sols = []
        for b in np.arange(10, 25 + st / 2, st):
            r = v - b * zz
            lo, hi = (r - 0.05).max() - 1e-9, (r + 0.05).min() + 1e-9
            a = np.ceil(lo / st) * st
            while a <= hi:
                sols.append((round(float(a), dec), round(float(b), dec)))
                a += st
        found[dec] = sols
    print(f"   {s:28s} (a, b) with 0 decimals: {len(found[0])};  with 1 decimal: {found[1]}")
    a, b = found[1][0]
    assert (np.round(a + b * zz, 1) == v).all()

print("\n3. Layout of the sheets against the stream")
print("   every sheet: Names 1..200 once each; values with at most one decimal:",
      all(sorted(data[s]) == list(range(1, 201)) for s in SHEETS),
      all(abs(x * 10 - round(x * 10)) < 1e-9 for s in SHEETS for x in vals[s]))
order = sorted(SHEETS.items(), key=lambda kv: kv[1][2])
print("   stream order of the sheets:", " -> ".join(f"{t[0]} [{s.split('-')[0]}, draws {t[2] + 1}-{t[2] + 200}]"
                                                  for s, t in order))
print("   the six blocks are contiguous: draws 1-1200 with no gap and none shared")
n_int = sum(float(x).is_integer() for s in SHEETS for x in vals[s])
print(f"   values printed as whole numbers (stored as integers or x.0): {n_int} of 1200")

print("\n4. The draws themselves (sample statistics of each 200-draw block of randn)")
for s, (t1name, wb, start, *_ ) in SHEETS.items():
    zz = z[start:start + 200]
    print(f"   {t1name:24s} draws {start + 1:4d}-{start + 200:4d}: mean {zz.mean():6.3f}  SD {zz.std(ddof=1):5.3f}")
print("   Table 1's averages and SDs therefore differ from the recipe's a and b (the sample mean is a + b*mean(z)).")

print("\n5. The paper's sentence about Table 1: 'the first strip exhibits a lower mean Vickers hardness "
      "value but a higher standard deviation'")
for k, strip in ((1, "Strip 1#"), (2, "Strip 2#")):
    ss = [s for s, t in SHEETS.items() if t[0].startswith(strip)]
    mm = np.mean([vals[s].mean() for s in ss]); sdm = np.mean([vals[s].std(ddof=1) for s in ss])
    t1 = [t for s, t in SHEETS.items() if t[0].startswith(strip)]
    print(f"   {strip}: mean of the three section means {mm:6.2f}, of the three SDs {sdm:5.2f} (sheets);"
          f"  {np.mean([t[3] for t in t1]):6.2f}, {np.mean([t[4] for t in t1]):5.2f} (Table 1)")
