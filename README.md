# Covering designs C(v,k,t): new upper bounds (December 2026)

Twenty-one covering designs with fewer blocks than the [Covering Repository](https://www.coveringrepository.com) listed when they were found, on 22 and 23 December 2026.

A (v,k,t) covering design is a set of k-subsets (blocks) of {1, ..., v} such that every t-subset lies in at least one block.

## First batch (sent to Dan Gordon on 22 December 2026)

| (v,k,t) | Listed | New | Group |
|---|---:|---:|---|
| (29,5,3) | 413 | 380 | translations of GF(25) on 25 points, 4 fixed points (order 25) |
| (30,5,3) | 459 | 453 | two copies of Z15, x -> x+1 and x -> 2x (order 60) |
| (31,5,3) | 501 | 496 | Z31, x -> x+1 and x -> 2x (order 155) |
| (32,5,3) | 568 | 544 | translations of GF(2)^5 and a cyclic shift of the 5 coordinates (order 160) |
| (33,5,3) | 627 | 600 | translations of GF(32), the Frobenius map, 1 fixed point (order 160) |
| (34,5,3) | 689 | 680 | two copies of Z17, x -> x+1, and x -> 2x with the copies swapped (order 136) |
| (35,5,3) | 732 | 707 | five copies of Z7, x -> x+1, and x -> 2x with a shift of the copies (order 105) |
| (37,5,3) | 886 | 875 | five copies of Z7, x -> x+1, x -> 2x with a shift of the copies, 2 fixed points (order 105) |

## Second batch (found later on 22 December 2026)

| (v,k,t) | Listed | New | Group order | Point orbits |
|---|---:|---:|---:|---|
| (49,5,3) | 2088 | 2058 | 392 | 49 |
| (50,5,3) | 2231 | 2200 | 300 | 25+25 |
| (53,5,3) | 2594 | 2465 | 408 | 51+1+1 |
| (54,5,3) | 2720 | 2703 | 408 | 51+1+1+1 |
| (59,5,3) | 3612 | 3610 | 513 | 57+1+1 |
| (61,5,3) | 3914 | 3904 | 1220 | 61 |
| (27,7,3) | 104 | 102 | 24 | 12+12+3 |
| (19,5,4) | 839 | 820 | 16 | 8+8+1+1+1 |
| (24,8,4) | 226 | 225 | 48 | 16+8 |
| (21,6,5) | 3863 | 3834 | 72 | 9+9+2+1 |
| (19,7,5) | 703 | 660 | 64 | 16+1+1+1 |

"Listed" is the value shown by the Covering Repository on 22 December 2026.

## Third batch (found on 23 December 2026)

| (v,k,t) | Listed | New | Group order | Point orbits |
|---|---:|---:|---:|---|
| (34,6,3) | 364 | 360 | 96 | 32+1+1 |
| (42,5,3) | 1286 | 1271 | 205 | 41+1 |

"Listed" is the value shown by the Covering Repository on 23 December 2026.

## Files

- `coverings/first_batch/`, `coverings/second_batch/` and `coverings/third_batch/`: one file per covering, named `C{v}_{k}_{t}_{blocks}.txt`, with one block per line and points numbered from 1.
- `groups.txt`: generators of a symmetry group of each covering. Each covering is a union of orbits of its group.
- `check.py`: checks every covering, using only the Python standard library: `python3 check.py`
- `lower_bound_32_5_3.md`: a short proof that C(32,5,3) >= 501, one more than the Schönheim bound.

## Other claims

For (29,5,3) and (35,5,3), a GitHub user claimed 399 and 713 blocks in October 2026 ([PR #572](https://github.com/elder-plinius/V3R1T4S/pull/572), [PR #596](https://github.com/elder-plinius/V3R1T4S/pull/596)). I found no other claims for these parameters, but I may have missed some.

## How they were found

Each covering is a union of orbits of a prescribed permutation group, chosen by a weighted local search. In the second batch, the groups to try were ranked by a model trained on earlier search attempts. Some coverings were then improved by searching under smaller subgroups. In the third batch, the groups come from finite geometries: subgroups of GL(n,q) and AGL(n,q) acting on points, lines or affine points, sometimes with fixed points added. This family extends an idea proposed by GPT.

## Credit

David Ayuso (GÉNESIS project), with GPT and Claude. GPT found the covering for (32,5,3) and wrote the generator behind the group of (42,5,3); Claude found the others.

## License

CC BY 4.0.
