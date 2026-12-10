"""Exact permutation test for trophic level (TrL), Sambaqui Usiminas elasmobranchs.

Question: do the extant archaeological taxa that are NOT reported in contemporary studies
(Table 1, status Absent) have a higher mean TrL than expected if they were a random subset
of the extant taxa recorded at Usiminas?  The archaeological and contemporary lists share
taxa and are not independent samples, so no two-sample test is used; the mean TrL of each
list is reported only descriptively.

Input: data/Supplementary_Table_S4_trophic_levels.xlsx (header in row 2), columns
  Taxon | TrL | TrL source | Archaeological (1/0) | Reported today, Table 1 (1/0) |
  Contemporary list (1/0) | N studies (S2)

Usage:  python trophic_level_permutation.py [workbook.xlsx]
Requires: Python >= 3.8, openpyxl.
"""
import sys
from itertools import combinations
from statistics import mean

import openpyxl


def load(path):
    ws = openpyxl.load_workbook(path, data_only=True)["S4_TrophicLevel"]
    rows = []
    for r in ws.iter_rows(min_row=3, values_only=True):
        if not r or not r[0] or str(r[0]).startswith("Note") or r[1] in (None, ""):
            continue
        rows.append(dict(taxon=str(r[0]).strip(), trl=float(r[1]), arch=int(r[3] or 0),
                         reported=int(r[4] or 0), cont=int(r[5] or 0), n=r[6]))
    return rows


def main(path="data/Supplementary_Table_S4_trophic_levels.xlsx"):
    rows = load(path)
    arch = [r for r in rows if r["arch"] == 1]
    cont = [r for r in rows if r["cont"] == 1]
    print(f"Archaeological extant taxa: n = {len(arch)}, mean TrL = {mean(r['trl'] for r in arch):.2f}")
    print(f"Contemporary taxa: n = {len(cont)}, mean TrL = {mean(r['trl'] for r in cont):.2f}")
    w = [(r["trl"], r["n"]) for r in cont if r["n"]]
    print(f"Contemporary, weighted by n studies: {sum(t * n for t, n in w) / sum(n for _, n in w):.2f}")
    lost = [r for r in arch if r["reported"] == 0]
    kept = [r for r in arch if r["reported"] == 1]
    print(f"Archaeological taxa still reported: n = {len(kept)}, mean TrL = {mean(r['trl'] for r in kept):.2f}")
    k, obs = len(lost), mean(r["trl"] for r in lost)
    means = [mean(c) for c in combinations([r["trl"] for r in arch], k)]
    ge = sum(m >= obs - 1e-9 for m in means)
    print(f"Taxa not reported today: {', '.join(r['taxon'] for r in lost)} (k = {k}), mean TrL = {obs:.2f}")
    print(f"Exact one-sided permutation test: {len(means)} subsets, {len(means) - ge} with lower mean, "
          f"{ge} with equal or higher mean, p = {ge / len(means):.4f} (minimum attainable {1 / len(means):.4f})")


if __name__ == "__main__":
    main(*sys.argv[1:])
