# Verification of the two cone test

[Paired dependencies](paired.md) at `bfa6d4182bbd4f13cc74b704b0707fee6fcf1fb9` and [toggle example](toggles.md) at `2e3d4bbf952f090d197c33485b290c09b963f2b4`. Author coverage.

* [Lean 4.19.0](Paired.lean) checks the trace and row replacement identities, rank-one evaluation, persistence of a negative reading after separating a product block, the scalar support subtraction and the tilt sign. All six axiom reports at trust zero have only `propext`, `Classical.choice` and `Quot.sound`. The kernel, cone, projection, rank, charging and face arguments are hand proofs. The [earlier conditional checks](condition-checks.md) include the last-bit count.
* [Exact fixtures](paired.py) at $`r=5,6,7`$ check 133,280 supporting multiplier entries and 399,952 preimage coordinates, omitting repeated copies of slacks. The checks include 5,376 ordered supporting slacks and 1,852 comparisons on the two lists of triangular pivots. All 171 retained lists with four or more free toggles have support coverage by a common toggle per entry. For the 434 choices leaving three free, the indicated coordinate product is positive at the miss and zero in all 3,942 corresponding single-hit cases. These small checks use the actual chosen labels and the fixed simplex mass. The open neighborhood size, the common dilation and arbitrary lift quantifiers remain hand arguments.
* [Aubrun, Lami, Palazuelos and Plávala, v3, Theorem A](https://arxiv.org/pdf/1911.09663v3#page=4) gives the general dichotomy for minimal and maximal tensor cones. The proof here constructs a specific matrix constrained by actual equality incidences and one physical direction, and conditions two chains together. It does not need the hard direction of the general dichotomy. The semantic indexes and both reference and citation directions were checked under `arXiv:1911.09663` and `10.1007/s00039-021-00565-5`. Only partial Crossref links appeared, without a resolved S2AG identifier. The [snapshot limitations](incidence-checks.md) apply. Independent review, edition differences and priority are open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
python3 -B "$d/paired.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Paired.lean")
```
