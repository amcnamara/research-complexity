# How much can two unrestricted count tables hide?

**REDESIGN · compare · candidate handback.** On the fixed residual, no negative hits and positive coverage force **linear incoming information on hits** even when every producer chooses a different balanced cut. For general consistent scores I get **linear disjoint conflicts** under a compatibility condition on small groups of producers, or under bounded degree on one parity restriction. Without compatibility, the earlier laws admit a redesign with **constant records at every individual cut**. That last statement is a transfer from arbitrary receivers at constant-factor overhead. It supplies no unrestricted saving.

Keep [the original comparison](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`, the ordered split Lift2 graph and matching, singleton charge, full closures and literal $`P^8`$ cap. Write $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Inputs are the physical raw ports. Binary AND, OR and unary NOT gates cost one, including complements and shared producers counted once. Use induced packing, full-alphabet Index lifting and connected rational Tseitin degree as before. The last two suppress the allowed one-sided filters. No external premise from Logic3 is used.

## Decision and scale

Use the [supervisor score characterization](../../reports/2026-12-29-030129-alignment.md) at `c0fad9df6063989ac94b757b4d8c18414b8bd0ec`. On the [reviewed disagreement](../l3-review-projections/review.md) the decoder gets just the unary tables for $`a=\sum A_i`$ and $`b=\sum B_i`$, $`T=O(P)`$ terms, global positive pairs $`B_i\le A_i`$. It may discard all auxiliary values. Use the stipulated order condition and let $`R`$ count the maximum number of disjoint conflict intervals. Any such decoder has $`2^k\ge R+1`$. The [score calculation](scores.md#conflict-count-and-physical-conversion) gives an equivalent test by two staircases of distinct unit jumps and prices conversion to **one decision on both closures**, at $`\lceil\log_2(m+R)\rceil`$ NOTs with $`m=\Theta(P/\ell)`$ and additive $`O(P^{7/2}+T^2)`$ gates. This requires room at the cap.

1. [No negative hits](scores.md#zero-leakage). Under the [one-port laws](../l3-weak-cuts/balance.md), the weighted mean incoming entropy over actual positive hits, given each receiver its own raw data, is at least $`\beta P-O(\ell)`$ for a fixed $`\beta\gt0`$ if every positive is covered. This counts actual forward values, all bypasses and feedback. The count tables need no communication hypothesis. Sublinear on-hit cost excludes in particular the proposed bank with $`a-b\ge1+\lfloor b/M\rfloor`$ on positives, $`a=b`$ on negatives, $`M=P/g`$ and any growing $`g\le P`$. That bank would have $`R=O(M\log(1+P/M))`$. At $`g=\sqrt\ell\,L`$ and $`g=\ell L`$ it would reach the upper midpoint and endpoint respectively.
2. [Common leakage](scores.md#common-leakage). With $`c`$ hits on negatives and $`c+1`$ or more on positives, the analogous lower bound is $`\Omega(P/(c+1))`$. It improves for the subbank remaining after removing fixed leaking indices if such indices exist. [A full moving baseline](rare.md) matches the order at all $`0\le c\lt 2^{\lceil\ell\rceil}`$ with unconditional information $`O(1)`$ per producer, even at $`c=0`$. Joint gate price is $`O(P^7)`$. A second moment forces the same difference on almost all sampled positives if the negative difference is constant and individual record ranges are subexponential. The remaining count can still encode the sign.
3. [Input-dependent selection](selection.md). The estimate (12) charges chooser records and the ordinary producer records **at the selected indices**. It needs just pairwise exposures even for leaking choices. On sound indices (13) replaces the implementation of the choice by its mutual information with the input, with no bound on the menu size.
4. [General scores](polynomial.md). At $`J=R+1`$, $`h=\log_2(2(T+1)/J)`$, there is a normalized sign polynomial of degree $`O(Jh^2)`$ and margin $`2^{-O(Jh^3)}`$. This proves

```math
          R+1=\Omega(P/(A\log_2^2(2A)))
```

under any one of the following producer restrictions.

* Take $`A`$ to be one plus the maximum real degree on a linear residual parity cube.
* Use $`A=1+\log_2 W`$ for absolute product coefficient sum $`W`$ on one common inner-product square, with both factors bounded by one.
* Use $`A=1+w+u`$ for individual log range $`w`$ on positives and at most $`u`$ marked positions changed from either of two balanced reference partitions. Reference partitions may be picked afresh per group of $`O(Jh^2)`$ producers, with the constant in (5). More generally [two linear pools separated in every cut of each group](polynomial.md#a-physical-cut-test-before-counting) suffice, with no bound on the changes elsewhere. The groups themselves need no common partition. The tests include arbitrary sharing before counting.

Consequently $`A=O(1)`$ gives $`k\ge\ell-O(1)`$, and $`A=O(\sqrt\ell/L^2)`$ gives $`k\ge\ell-L/2-O(1)`$. Even $`A=O(L)`$ gives $`k\ge\ell-\log_2 L-2\log_2\log_2 L-O(1)`$. These are class restrictions for every sufficiently large order at eight and every other fixed degree, hence also on any subsequence. **No unrestricted gain** follows on any of these scales.

## First failed premise and cost of a stronger inference

The two-cut lemma does not imply higher joint agreement for arbitrary partitions. [The full redesign](splice.md) assigns each parity product to a union of four out of eight marked classes containing its four endpoints. Positive flags on these unions handle malformed inputs. Within the valid band the tables recover the parity from constant many local bits. Outside it the tables recover the old order from separately masked copies. Each producer has a near-bisection on which **all** crossing records are constant on both supports. Combining the producers can have high communication.

Applied to an arbitrary ordered receiver, this costs at most $`144s+O(P^4)`$ positive gates at original joint size $`s`$, with $`T'=O(T+1)`$ and $`R'+1=O(R+1)`$. Applied to the [reviewed all-order full circuit](../l3-review-windows/review.md) after extracting its comparisons, it gives a concrete full example at $`O(P^7)`$. This does not preserve positive hit coverage in the valid band. An unconditional lower argument at saturation would have to handle arbitrary new producers at the full cap, including the loss of a degree if constructing every fixed-word comparison separately. The small-information hypothesis alone on this law cannot justify that step.

**Next decision.** Test a different exposure against the four-class grouping. For example, require endpoint products involving more classes, and first challenge them with a fresh partition into twice as many groups as endpoint positions. A claim based only on a bounded number of positions per local term must defeat that regrouping or account for the cost of locating the terms. This is a proposed test, without a new assignment.

## Research comparison

The [same-run score argument](../../reports/2026-12-29-030129-alignment.md) supplies the packing comparison, variable coverage target and signed extraction. The [prior REDESIGN result](../l3-weak-cuts/decision.md) at `0290388e5ba7ff4cd88fd8e5ebc6799e9c8cfdf6` supplies the two laws and predictive lengths, and [MERGE's path](../l3-changing-layers/markers.md#a-product-of-switches-and-extra-ports-inside-the-residual) supplies another parity cube. The present deductions concern individual producers and unrestricted counting, the uniform polynomial estimate, a raw gate implementation escaping incompatible cuts, and adaptive selection.

[Markov 1957, Theorem 5.1](https://www.mathnet.ru/links/8673abb7825647ee97db26cd5ec2def0/dan22436.pdf) relates inversion complexity to alternating chains for total Boolean functions. [Sherstov 2009, Theorems 2.4 and 5.1](https://arxiv.org/pdf/0910.1862#page=16) give Newman's sign construction and rational approximation bounds for a majority threshold. [Chattopadhyay and Mande, Definition 2.11](https://arxiv.org/pdf/1704.02537#page=10) discuss real threshold weight. [Braverman and Weinstein v3, Theorem 1](https://arxiv.org/pdf/1112.2000v3#page=3) give the general bounded-error discrepancy to information estimate. Here the staircase argument needs simultaneous approximation of many jumps without a separate $`\log P`$ factor per jump in the degree or log weight. The communication estimates concern hit distributions and physical cut records. The proofs do not require a new external approximation or information premise.

I searched the program and cumulative history and semantic index for score comparisons, threshold degree, sign weight, multiple partitions and inner product. I sampled citations and references in the offline scholarly graph for `0910.1862`, `1112.2000`, both corresponding published DOI entries, Markov's ACM translation `10.1145/320941.320945` and `1704.02537`. I inspected the indicated primary statements. The local search index reported staleness. S2AG CS v2 is dated November 10, 2026 with citing years from 2020, Crossref matches from July 2026 and arXiv metadata through December 25. Some reference lists were empty. Exact agreement of all editions and priority remain unresolved. No independent review is claimed.

## Replay

[ScoreCost.lean](ScoreCost.lean) checks the aggregate loss, excess, step margin and coefficient discrepancy inequalities, scaling, lifting a hitting point, the baseline correction, central condition and moving-trigger identity. [Parity.lean](Parity.lean) checks the involution, cancellation with a distinct missing switch per term, impossibility of a signed expansion by such terms, and the selected-event identity. All fourteen printed axiom sets are subsets of `propext`, `Classical.choice` and `Quot.sound`. The approximation bounds, wiring and membership proof, information estimates and asymptotic inferences are hand arguments.

[steps.py](steps.py) uses exact rational arithmetic for 2,106 step locations and inputs with largest coarse degree 2,561. [checks.py](checks.py) enumerates 59,049 labeled score grids (12,608 ordered), 233 splice cases with 3,728 flag bands, 65,536 endpoint settings, 8,192 masks and 32,760 cyclic settings. These tests diagnose the estimates on small instances. They do not sample large physical graphs. The earlier two law scripts and the supervisor's interval test also passed.

From the root with Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` run

```sh
pr=programs/complexity-transfer
root=$pr/sprints/shared-negation/runs/lift3-dec28
prev=$root/tickets/l3-weak-cuts
dest=$root/tickets/l3-score-cuts
rp=$root/reports
pin=77d71c52ed51a82868366351b5d57d7dd562aa7a
report=c0fad9df6063989ac94b757b4d8c18414b8bd0ec
set -eo pipefail
for f in steps checks; do python3 -B "$dest/$f.py"; done
for f in tests walk; do git show "$pin:$prev/$f.py" | python3 -B -; done
git show "$report:$rp/score_intervals.py" | python3 -B -
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
t="$PWD/$dest"
(cd lean && "$HOME/.elan/bin/lean" --version)
git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD
for name in ScoreCost Parity; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$t" "$t/$name.lean")
done
node graph/github_math.cjs "$dest/"*.md
node --test graph/test_markdown_math.cjs | tail -14
```
