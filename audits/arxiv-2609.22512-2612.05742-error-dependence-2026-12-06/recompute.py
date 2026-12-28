#!/usr/bin/env python3
"""recompute.py -- arithmetic recomputed from numbers CARRIED out of two papers (via a fetch
summarizer, not byte-verified). Co-authored, CC0. Stdlib only, exact fractions where possible.

Each line: what is recomputed, the paper's stated value, the recomputed value, MATCH / MISMATCH
at the stated rounding. A MATCH says the stated numbers are consistent with each other and with
the stated formula; it says nothing about whether the inputs were measured right.

  python3 recompute.py           # prints every line; exit 0 if all MATCH, 1 otherwise
"""
from fractions import Fraction as F
import sys

rows = []


def neff(n, rho):
    """Eq. 2 of arXiv 2609.22512: n_eff = n / (1 + (n - 1) rho). Same form as Kish's design
    effect for equal pairwise correlation (pointer, NC)."""
    return F(n) / (1 + (n - 1) * F(rho))


def rho_from(n, ne):
    return (F(n) / F(ne) - 1) / (n - 1)


def check(what, stated, got, places):
    ok = round(float(got), places) == round(float(stated), places)
    rows.append((what, stated, float(got), "MATCH" if ok else "MISMATCH"))


def half(v):
    """A printed value to its rounding interval: '0.56' -> [0.555, 0.565]."""
    d = len(v.split(".")[1]) if "." in v else 0
    h = F(1, 2 * 10 ** d)
    return F(v) - h, F(v) + h


def check_interval(what, stated, lo, hi):
    """MATCH when the stated value's rounding interval overlaps [lo, hi] (inputs were rounded)."""
    s_lo, s_hi = half(stated)
    ok = s_lo <= hi and lo <= s_hi
    rows.append((what, stated, float((lo + hi) / 2), ("MATCH" if ok else "MISMATCH")
                 + f" [{float(lo):.4f}, {float(hi):.4f}]"))


# --- arXiv 2609.22512 (Hossain, Yousefi, Lim) ---
r_lo, r_hi = half("0.56")   # rho printed to two places; n_eff falls as rho rises
check_interval("A1 three-provider frontier bank: n=3, rho=0.56 -> n_eff (App. E.1 says 1.41)", "1.41",
               neff(3, r_hi), neff(3, r_lo))
check("A2 ten-judge open bank: n_eff 3.51 -> implied rho (paper elsewhere: ~0.21, NOT byte-verified)",
      "0.21", rho_from(10, "3.51"), 2)
rows.append(("A3 mixed eleven-judge bank: n_eff 3.83 -> implied rho (no rho stated to compare)", "-",
             float(rho_from(11, "3.83")), "COMPUTED"))
# within one bank of n judges, n_eff can never exceed n and is 1 at rho = 1
check("A4 bound: n=3, rho=1 -> n_eff 1", "1", neff(3, 1), 3)

# --- arXiv 2612.05742 (Wei, Ruan, Jiang, Lan, Mueller), Table 11: LLM vs human error correlation ---
T11 = {"ICLR 2021": ("0.62", "0.22"), "ICLR 2022": ("0.48", "0.23"), "NeurIPS 2022": ("0.59", "0.15"),
       "NeurIPS 2023": ("0.53", "0.15"), "ICLR 2025": ("0.48", "0.21"), "ICML 2025": ("0.36", "0.16")}
ratios = {v: F(a) / F(b) for v, (a, b) in T11.items()}
for v, r in ratios.items():
    rows.append((f"B1 Table 11 {v}: LLM/human error-correlation ratio", "-", float(r), "COMPUTED"))
lo, hi = min(ratios.values()), max(ratios.values())
check("B2 'two to four times': minimum ratio (stated as 'two')", "2", lo, 0)
check("B3 'two to four times': maximum ratio (stated as 'four')", "4", hi, 0)

w = max(len(r[0]) for r in rows)
for what, stated, got, verdict in rows:
    print(f"{what:{w}s}  stated {stated:>5}  got {got:.4f}  {verdict}")
sys.exit(0 if all(r[3].split()[0] in ("MATCH", "COMPUTED") for r in rows) else 1)
