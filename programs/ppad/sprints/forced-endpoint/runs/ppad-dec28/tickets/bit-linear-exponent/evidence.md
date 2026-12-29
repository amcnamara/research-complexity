# A common list with degree linear in the name arity

**BARRIER · uniform · candidate.** Yes. For fixed $`a,w,d`$ the number of copies and the time to print them have exponents at most linear in $h$. Every qualifying core has at least three quarters clean in **one effective list**, with no advice depending on length. The previous upper degree was $`O_{a,w,d}((h+1)^8)`$. The order in $h$ now matches the projection lower bound for universal lists in this split. The leading constant remains open.

## Exact claim

Retain [the parent problem](../bit-fixed-arity-names/evidence.md#claim) at `62cb4d100fced7d15f63f8a51d2d73ed7563e3a0`. Fix $`0\lt\epsilon\lt1`$ and integers $`d\gt1/\epsilon,\ a\ge0,\ w\ge1,\ h\ge3`$. Eventually for every power of two $n$ take $`m=n^d,\ k=m-n,\ M=m^a`$. Use all distinct promised locality-three prints at dimension $m$, with their [full printed measure](../bit-fixed-arity-names/clock.md#distinct-promised-mass). Write $`B_m`$ for their count and $`h_2`$ for binary entropy. Allow **any** error set $E$ in that domain with

```math
\frac{|E|}{B_m}\le 2^{-\gamma m-m^\epsilon},\qquad
\gamma=\max_{0\le t\le1}\left(h_2(t)+\log_2(1+(1-t)^3)-1\right).
```

For a promised core $X$ use products $`X\otimes Y`$, core first. The full background slice on the last $k$ positions has three distinct ordered internal names per record, both maps zero at zero, only the mutual edge from zero to zero, and the first three background successor tables identically zero. A record is one output position of one map. Define $`E_X=\{Y:X\otimes Y\in E\}`$ on this slice.

A qualifying core has at most $M$ terms. Each term is a conjunction of arbitrarily many predicates each on at most $w$ affine binary forms of the printed name and truth bits, and arbitrarily many relations each on at most $h$ distinct name slots. The relations may allow any tuples of absolute names, including across maps and within one record. Core constants specialize in these tests. At every error in $`E_X`$ require a term it satisfies and at most $n$ pinned complete background records such that every background in the full slice matching those pins and satisfying that term lies in $`E_X`$. The pins and choice of term may vary with the error. It suffices to have this positive certificate at listed errors, keeping the implication on the entire slice.

One deterministic printer, depending on the fixed integers and dimension, supplies $J$ distinct backgrounds with

```math
\Omega_{\epsilon,h}(M k^h\log m)\ \le\ J\ \le\ m^{O_{a,w,d}(h)} .
```

The same backgrounds work for all such sets and cores, even when the errors and terms are selected after the list. For each qualifying core at most $J/4$ products are in $E$. Clean indices can differ across cores. The [lower bound](transfer.md#what-every-common-list-costs) applies to every list with this universal strict-majority guarantee, including repeated prints and arbitrary length-specific choices. The [larger lower bound](transfer.md#what-the-old-sampling-cost-forces) requires preserving the old catalog sampling law.

## Argument

1. [Printer and clock](printer.md). The top $h$ catalogs have equal size. Actual level triples allow a long path and a shortcut starting in the same record to reach the same target. One pair of polynomials supplies entries across all levels. A separate polynomial supplies record selectors. A truth prefix and a translated block make every seed recoverable. The enumeration counts all rejected catalog tuples, field trials and all $`J(m+1+2m(2+3(\log_2 m+1)+8))`$ printed bits.
2. [Shared prohibitions](centers.md). When many forbidden patterns share a center, carry a distribution of original violations extending the center. Its small link masses persist through repeated replacements. An original avoider hitting a final center must miss all the extensions in this distribution. A [second proof](tight.md) obtains such laws in one step by a counting argument from Sheshadri.
3. [Coordinates and moments](moments.md). For degree $j$ in the expansion by coordinate subsets, use even moment $`2\lceil P/j\rceil`$, where $`P=O_{a,d}(h)`$. Each surviving monomial must repeat at least half its coordinate uses. Estimate the cost for every repeated entry or record. Thus the total required independence is linear in $h$, even at the largest order.
4. [Placement and trimming](placement.md). After placing targets in catalogs, remove patterns on overly heavy links. Charge total removal by exposing only the entries required by one representative. A link loses at most a factor $`z^5`$ per prescribed literal on normalization. Apply the record estimate simultaneously with hitting the center. [Summing the witnessed center costs](centers.md#simultaneous-charge) eliminates the union over all possible replacements. The partial agreement bound then leaves sparse prohibitions, each of whose remaining literals differs from the listed print.
5. [Affine predicates](rank.md). Test the supported mask dimension against a threshold proportional to the number of records in the support. When a sparse vector disappears, reveal its entire support. Both the number of heavy records and the cost of sparse and dense losses now fit the linear selector budget.
6. [Completion](transfer.md). An early accepting hit gives too many distinct errors at this one core by the parent's bounded-depth closure, pivot choices and unique-loop count. The name exceptions, exceptional selectors, late-region mass and inner error each cost at most $`1/(16M)`$ per term. Sum over terms.

## Consequence for uniform computation

Use the [canonical End-of-Line pair and normalization](../bit-canonical-padding/canonical.md#interface-and-clocks) at `30a50e324c906eee8ae9973c49c3a146d8511704`. For the padded total relation $`\mathcal R`$, side $i$ contains the full descriptions $`(x,C_0)`$ such that $`C_0(y)=i`$ for every legal $y$. The [schedule and clock](printer.md#copies-and-all-trials) count the supplied circuit and its wiring in $N$, then include the normalized readout in every print. Use one fixed onset to cover short inputs by padding. The threshold is existential if an assumption has no specified onset. There is no per-length choice.

In the local promise an edge requires both proposals and the distinguished zero has a mutual first step with its successor. All genuine endpoints other than zero have the common label. Each product preserves every core edge exactly once with both suffixes zero, since the only background edge is its zero loop. Other product vertices are isolated. Thus labels are preserved on every component. Given one deterministic computation with an all-input polynomial clock meeting the two hypotheses eventually on the schedule, including the positive condition on all normalized side cores, the strict majority of its $J$ answers uniformly separates the canonical pair. The clock covers mixed inputs as well. Under [the reverse comparison](../bit-canonical-padding/canonical.md#quantifiers-and-converse) an exact separator gives empty errors.

**First gap.** General polynomial running time has not supplied the global error bound and the positive shape of the errors on the specified slice. No such computation is constructed here. The markings in the lower bound need not describe any particular computation. The [uniform obligation](../../../../../../OBLIGATIONS.md) remains open, as does independent review of this candidate and its inherited inputs.

## Prediction and next decision

I authored the parent construction and its projection obstruction. Before comparisons at `a495f69c2e934b50818f2b03f7206b1288ef1476` I predicted that sharing randomness and separating the costs of different tuple sizes could give linear degree. A long path meeting a shortcut was my first test. The competing possibility was a large loss on nested fans. I recorded the projection, witness composition, conditional placement and rank predictions as the argument developed. I later found the recent tight-set comparison and recorded the conditional incidence test before applying it. [Related work and search limitations](comparison.md) are separate from the proof. Priority is unresolved.

**Next decision.** Can a common printer attain $`m^{h+O_{a,w,d}(1)}`$ copies with an all-input polynomial clock under the same universal quantifiers? The projection argument permits this. A first test is whether one can avoid paying separately for catalog and selector randomness while still controlling simultaneous placement and realization of a full-length chain and its shared subpatterns.

## Author checks

* [levels.py](levels.py) tested 17,406 ordered acyclic cases, including 15,798 individual arrows skipping levels, 55,737 disjoint menu prescriptions and 540 budget cases.
* [projection.py](projection.py) checked 2,134 singleton cancellations. A 512-point even-parity sample matched all four selected degree moments, but failed two higher-order comparisons. [composition.py](composition.py) checked 53 promotions and 1,312 link bounds, including promotion to the empty center.
* [clipping.py](clipping.py) enumerated 10,000 catalog states. Of aggregate placed weight 5,096, it removed 2,128 with an upper charge of 2,296. [tight.py](tight.py) tested all 32,768 families on four literals. These finite tests probe individual arguments outside the eventual parameter regime.
* [Ledger.lean](Ledger.lean), [Projection.lean](Projection.lean), [Compose.lean](Compose.lean) and [Tight.lean](Tight.lean) check the dimension accounting, projection identities and repeat count, one-step weighted composition and the conditional tight-set count. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` for the eight displayed results. The probabilistic estimates, enumeration, asymptotic bounds, transfer and inherited inputs remain hand arguments. I also replayed the [parent's five Python checks and three Lean files](../bit-fixed-arity-names/evidence.md#author-checks-and-replay) at the unchanged parent bytes.

Replay from the repository root with the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-exponent
T="$PWD/$D"
for f in levels composition clipping projection tight; do
  python3 -B "$D/$f.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Ledger Projection Compose Tight; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$f.lean")
done
node graph/github_math.cjs "$D/"*.md
node --test graph/test_markdown_math.cjs
```
