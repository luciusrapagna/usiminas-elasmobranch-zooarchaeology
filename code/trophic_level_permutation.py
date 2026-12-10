"""Exact permutation test for trophic level (TrL), Sambaqui Usiminas elasmobranchs.

Question: do the extant archaeological taxa that are NOT reported in contemporary studies
have a higher mean TrL than expected if they were a random subset of the extant taxa
recorded at Usiminas?  The two lists (archaeological, contemporary) share taxa and are not
independent samples, so no two-sample test is used; mean TrL of each list is reported only
descriptively.

Input: the S4_TrophicLevel sheet of the revision workbook, with columns
  Taxon | Trophic level (TrL) | TrL source | Archaeological (1/0) | Contemporary (1/0) | N studies (from S2)

Usage:  python trophic_level_permutation.py <workbook.xlsx> [sheet]
Requires: Python >= 3.8, openpyxl.
"""
import sys
from itertools import combinations
from statistics import mean

import openpyxl

EXCLUDE = {"Carcharhinus cf. priscus", "Carcharhinus sp.", "Sphyrna sp."}  # extinct / possible congeners


def load(path, sheet="S4_TrophicLevel"):
    ws = openpyxl.load_workbook(path, data_only=True)[sheet]
    rows = []
    for r in ws.iter_rows(min_row=2, values_only=True):
        if not r or not r[0] or str(r[0]).startswith(("Mean", "Note")):
            continue
        taxon, trl, _src, arch, cont, nstud = (list(r) + [None] * 6)[:6]
        rows.append(dict(taxon=str(r[0]).strip(), trl=trl, arch=int(arch or 0), cont=int(cont or 0),
                         n=nstud))
    return rows


def main(path, sheet="S4_TrophicLevel"):
    rows = load(path, sheet)
    arch = [r for r in rows if r["arch"] == 1 and r["taxon"] not in EXCLUDE]
    missing = [r["taxon"] for r in rows if r["trl"] in (None, "")]
    if missing:
        sys.exit("TrL missing for: " + "; ".join(missing))
    cont = [r for r in rows if r["cont"] == 1]

    print(f"Archaeological extant taxa: n = {len(arch)}, mean TrL = {mean(r['trl'] for r in arch):.2f}")
    print(f"Contemporary taxa: n = {len(cont)}, mean TrL = {mean(r['trl'] for r in cont):.2f}")
    w = [(r["trl"], r["n"]) for r in cont if r["n"]]
    if w:
        print(f"Contemporary, weighted by n studies: {sum(t * n for t, n in w) / sum(n for _, n in w):.2f}")

    lost = [r for r in arch if r["cont"] == 0]
    k = len(lost)
    obs = mean(r["trl"] for r in lost)
    means = [mean(c) for c in combinations([r["trl"] for r in arch], k)]
    p = sum(m >= obs - 1e-12 for m in means) / len(means)
    print(f"Taxa not reported today: {', '.join(r['taxon'] for r in lost)} (k = {k}), mean TrL = {obs:.2f}")
    print(f"Exact one-sided permutation test: {len(means)} subsets, "
          f"{sum(m < obs - 1e-12 for m in means)} with lower mean, p = {p:.4f} (minimum attainable {1 / len(means):.4f})")


if __name__ == "__main__":
    main(*sys.argv[1:])
