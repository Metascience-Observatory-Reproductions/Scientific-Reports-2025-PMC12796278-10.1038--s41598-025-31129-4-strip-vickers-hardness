"""Regenerate the 1,200 Vickers hardness values in the six supplementary workbooks of Sun et al.
(2025), Sci. Rep. 16:1392, "Study on the transverse hardness distribution in strip-induced vibration
of the Stand S4 cold rolling mill", from MATLAB's default random stream, and compare every cell.

The workbooks (``strip_vickers_hardness.csv``, transcribed from 41598_2025_31129_MOESM1..6_ESM.xlsx)
each list 200 "measured Vickers hardness" values (Name 1..200, column 'value') for one strip and
one section of the strip width. The recipe is MATLAB's default generator (a fresh session, or
rng('default'): Mersenne Twister, seed 5489, which MATLAB also writes as rng(0)):

    rng('default');
    Z = randn(200, 6);                          % six columns of 200 draws, column by column
    strip2_operating = round(181.5 + 17.9*Z(:,1), 1);   % MOESM1, sheet A4  (draws    1-200)
    strip2_central   = round(176.8 + 17.4*Z(:,2), 1);   % MOESM5, sheet A5  (draws  201-400)
    strip2_drive     = round(180.4 + 18.5*Z(:,3), 1);   % MOESM6, sheet A6  (draws  401-600)
    strip1_operating = round(170.3 + 17.7*Z(:,4), 1);   % MOESM4, sheet A1  (draws  601-800)
    strip1_central   = round(168.6 + 17.2*Z(:,5), 1);   % MOESM2, sheet A2  (draws  801-1000)
    strip1_drive     = round(170.5 + 18.1*Z(:,6), 1);   % MOESM3, sheet A3  (draws 1001-1200)

Name n of a sheet is draw n of its block. Each published value is the generated one rounded to one
decimal (the sheets print one decimal; whole numbers are stored as integers).

MATLAB's `randn` is a ziggurat transform of the Mersenne Twister stream that has no NumPy
equivalent, so its first 1,200 values are read from ``matlab_randn_seed0.csv`` (exported from MATLAB
R2026b Update 1 with ``rng('default'); randn(1200,1)``). `replay.m` regenerates them in MATLAB.

Run:  python replay.py      (needs only numpy; writes compare.csv; exits non-zero on any mismatch)
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"      # published minus generated

z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv"))])
assert len(z) == 1200

# (workbook, sheet, mean a, sd b, first draw 0-based)  --  value = round(a + b*randn, 1)
RECIPE = [
    ("MOESM1", "A4-Strip 2# operating side", 181.5, 17.9, 0),
    ("MOESM5", "A5-Strip 2# central", 176.8, 17.4, 200),
    ("MOESM6", "A6-Strip 2# drive side", 180.4, 18.5, 400),
    ("MOESM4", "A1-Strip 1# operating side", 170.3, 17.7, 600),
    ("MOESM2", "A2-Strip 1# central", 168.6, 17.2, 800),
    ("MOESM3", "A3-Strip 1# drive side", 170.5, 18.1, 1000),
]
pub = list(csv.DictReader(open(HERE / "strip_vickers_hardness.csv")))

out = []
n_ok = n = 0
for wb, sheet, a, b, start in RECIPE:
    rows = sorted((r for r in pub if r["sheet"] == sheet), key=lambda r: int(r["Name"]))
    assert [int(r["Name"]) for r in rows] == list(range(1, 201)), sheet
    gen = a + b * z[start:start + 200]
    k = 0
    for i, r in enumerate(rows):
        p = float(r["value"])
        g = float(gen[i])
        ok = abs(round(g, 1) - p) < 1e-9            # printed to one decimal
        k += ok
        out.append({"file": r["file"], "sheet": sheet, "cell": r["cell"], "Name": r["Name"],
                    "draw": start + i + 1, "published": r["value"], "generated": repr(g),
                    "diff": sci(p - g)})
    n_ok += k
    n += 200
    print(f"{sheet} ({wb}): {a} + {b}*randn, draws {start + 1}-{start + 200}: {k} of 200 cells reproduced")

with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"\n{n_ok} of {n} published cells (column 'value', six sheets) reproduced exactly at one decimal.")
sys.exit(0 if n_ok == n else 1)
