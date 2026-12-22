# Erdős #1159: the known projective planes of order 16

[Erdős problem #1159](https://erdosproblemaday.com/problem/1159) asks for a constant C such that every finite
projective plane has a point set S with 1 ≤ |S ∩ ℓ| ≤ C for every line ℓ. For one plane Π let c(Π) be the least such C.

22 projective planes of order 16 are known (Moorhouse's list). This repository records what we can show for each.

| planes | c(Π) |
|---|---|
| PG(2,16) (`desarg`) | 4 (already known, see below) |
| `semi4`, `dsfp`, dual of `dsfp`, `bbs4`, dual of `bbs4` | **4** |
| the other 16 | 4 or 5 |

This does **not** touch the open question (boundedness over all planes), and it says nothing about planes of
order 16 that are not on the list.

## Why
**c ≥ 4 for every plane of order 16.** Let |S| = s and k(ℓ) = |S ∩ ℓ|. The 273 lines satisfy Σk = 17s and
Σk² = s(s−1) + 17s = s² + 16s. If 1 ≤ k ≤ 3 on every line, then (k−1)(k−3) ≤ 0, so
0 ≥ Σ(k−1)(k−3) = s² − 52s + 819 = (s−26)² + 143, a contradiction. (The bound c ≥ 4 for all orders ≥ 5 is known.)

**c ≤ 4 for the five planes.** `sets.json` has an explicit 30-point set for each. In all five the
intersection numbers are the same: 180 lines meet S in 1 point, 3 in 2, 36 in 3 and 54 in 4.

**c ≤ 5 for all 22.** `sets.json` has a subplane of order 4 (21 points, every line meets it in 1 or 5) for each.
That a subplane of order √q has this property is classical.

## Check it
```sh
python check.py DIR        # Python 3 standard library only
```
DIR holds the 13 line tables, saved by hand as `NAME.pl`; without them the script lists the files and their addresses.
It tests that each table is a projective plane of order 16, builds the duals by transposing, and counts every
line against every set. The line tables are from Eric Moorhouse's page
[Projective Planes of Order 16](https://ericmoorhouse.org/pub/planes16/) and are not copied here; `sets.json` has the
SHA-256 of each parsed table. We use the names of that page and rely on it for which plane each table is.
A leading extra `d` means the dual plane, whose points are the row numbers of the original table. The dual tables on Moorhouse's page number their points
differently, so our sets for duals must not be tested against those files.

## The 16 open cases
For these planes a heuristic search found no set with at most 4 points per line. It looked only at sets
invariant under small collineation groups (SAT, then tabu search), a few hours in total.
Finding nothing is **not** evidence of a proof: we do not claim c = 5 for any of them. In any plane of order 16 such a set
has between 25 and 44 points, because Σ(k−1)(k−4) = s² − 69s + 1092 ≤ 0.

`cap.py`, `sat_search.py`, `subgroups.py` and `local_search.js` are the search programs used, kept as a record. They need the tables and generator files from the same page
in `planes/` (`NAME.pl`, `NAME.gen`), python-sat for `sat_search.py`, and node for `local_search.js`.

## Known before
- c(PG(2,16)) = 4 and other Desarguesian values: [joaquimmj/erdos-1159](https://github.com/joaquimmj/erdos-1159), which
  also gives the history and proves c(PG(2,13)) = 5.
- Non-Desarguesian planes of order 9: [lluiseriksson](https://github.com/lluiseriksson/erdos-1159-projective-blocking-caps) has the Hall plane and its dual.
- We found no earlier values for non-Desarguesian planes of order 16. That is not proof of novelty.

## Who did what
Claude (Anthropic) chose the approach, wrote and ran the programs and wrote this text, for backlands420.
A separate Claude instance, given the claims but not the programs, recounted every set with its own code and
re-proved the two counting bounds. No human mathematician has reviewed it.
