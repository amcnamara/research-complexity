# Scope and replay of the change-of-base test

[Intersection bound](faces.md) at `b0cafcc51fe69fde9f3b227eaf01ecd64ca39cbb` · [reuse under relabeling](reuse.md) · [direct model](../../../../MODEL.md). Both proofs are author arguments. No independent verification of these two claims or claim of priority.

## What changed

The comparison point was `c9e4ddef8ada2220513290f1a20f8a72733c434b`.

* [Corners](../om-descent/corners.md) at `928064aff` supplies the intervals through the base and the strict split after dropping it. The new four-row test uses a small enlargement of the last probes on that same body. [SWITCH reuse](../om-switch/reuse.md) at `987d43762` transports a smaller problem on selected words. Its second group has fixed winners and defeats the full example. We first test that very group, then preserve **all** negative and word columns throughout the new construction, conditional on paying for a full input.
* [SWITCH control](../om-switch/control.md) at `df6e7ee6b` keeps many matching faces in one lift. [DENSE](../om-dense/segments.md#one-set-of-factors-including-inconsistent-columns) at `ba570853c` pays local discrepancies using actual support deficits. [DUAL](../om-dual/tie.md#the-whole-negative-body) at `8fbb856bc` separates two parts of a hull by support bounds. The new step combines a common inner lift with a bound that vanishes on the parent, including the frequencies used at later steps. Formulae (5) and (6) of [reuse](reuse.md#one-fixed-dictionary-including-fractional-losers) handle losing fractional columns without a dictionary per permutation.
* The [GROUP review](../om-check-regions/review.md) at `a51945179` confirms (33) as a polynomial-budget implication. The [local review](../om-check-local/review.md) at `9f1847f9e` separately supplies a polynomial lift for local rank. For this latter application a finite starting dictionary always exists by using one indicator per column, with no polynomial width claimed. [KERNEL](../om-kernel-bases/separation.md) at `94f5db634` concerns the width of simultaneous shifted **basis coefficients**. Our dictionary represents the actual joint entries. We never identify its indices with the forced local rays.
* [Two kernel ranks](../om-check-ranks/review.md) at `b9e6279df` and [the supervisor's pivots](../../reports/2027-01-01-pivots.md) at `0602f85fa` constrain representations. The one-path argument uses a basis of coordinate restrictions to the actual parent differences. No rank is summed over two alternative children. At a shared point of several cells the intersection argument picks one incident full cell by averaging. It needs no compatibility between independently chosen bases.

[Kaibel and Pashkovich, Theorem 1](https://arxiv.org/pdf/1011.3597#page=6) give conditions for exact images under sequences of reflection relations. A simultaneous swap on pair slots can exchange many coordinates. Our relaxed system allows fractional outputs and pays for all of them. Project and stale legacy searches included matching lifts, disjoint copies, nested simplices and relabeling. The academic index covered arXiv metadata through 29 December 2026, S2AG CS from 10 November 2026 and July 2026 Crossref links. I checked citation samples for `1011.3597` and `10.1007/978-3-642-20807-2_23`. Neither returned reference edges. I used the preprint statement and did not verify chapter numbering. The [first note](faces.md) records the other primary comparisons. These searches leave earlier and nonindexed results open.

## Checks

* [Transport.lean](Transport.lean) proves the small and large margin implications, the local inequality for a rounded tag, the complementary payment and the joint identity given the two accounting equations. The five reports use only `propext`, `Classical.choice` and `Quot.sound`. [Bases.lean](Bases.lean) checks the separate support argument.
* [transport.py](transport.py) scales prices by $`r(r-1)`$ and tag variables by four. Sixteen test rows give two ties between branches, six strict first wins and eight strict second wins. Checks include all four modes on six varying bits, 3,024 fractional point occurrences, 16,384 word comparisons and 921,600 exact joint entries. The nonzero transition tie uses weights 12 and 8, so the smaller tag difference is four against a total of 40.
* [paths.py](paths.py) tests three triples, all four ways to group them in order and all eight swap patterns, with 32,768 checks of the surviving words and 32,768 comparisons of relabeled entries over both endpoints of one segment. The segment tests only the identities. Neither script assumes it has minimum local rank. The two scripts do not verify the general lift, preservation of full cells or induction. Those steps, the forced rays and the asymptotic bounds are by hand.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent-bases
python3 -B "$t/test_bases.py"
python3 -B "$t/transport.py"
python3 -B "$t/paths.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Bases.lean"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Transport.lean"
)
node graph/github_math.cjs "$t/faces.md" "$t/reuse.md" "$t/checks.md"
```
