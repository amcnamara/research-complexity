# Two variables on two unlabelled orders

**Yes with both comparisons. Hiding the fixed comparison restores a polynomial inspector even with fixed counting thresholds.** This is a candidate for independent review under [symmetry](../../../../../../OBLIGATIONS.md).

On a nonempty finite carrier let $`\lt_1,\lt_2`$ be strict linear orders, with $`S_1,S_2`$ their genuine directed immediate successors, respectively. Hold the first pair fixed. Change the second order and recompute its successor. Disagreement means that some two choices on this **same** input give different truth values. There are no colours, constants, arithmetic predicates or other relations. An inspector is one deterministic algorithm on a description and a unary bound, polynomial in that bound per fixed description. Its degree need not be computable.

| Visible in the sentence, besides equality | Exact size | Through a bound | Some finite size |
|---|---|---|---|
| $`\lt_1,S_1,\lt_2,S_2`$, ordinary $`\mathrm{FO}^2`$ | Exact accepting times at the sizes below | Equivalent to the [full inspection question](../../../../../../STATE.md) | Undecidable |
| $`S_1,\lt_2,S_2`$, even $`\mathrm C^2`$ with fixed integer thresholds | Polynomial per sentence, including exact pair counts | Polynomial per sentence | Decidable using a published finite satisfiability theorem |

The first row gives a reduction. A time lower bound remains open. The second row excludes an effective translation preserving even eventual disagreement for all blank machines.

## The common witness and its cost

For each blank nondeterministic multitape machine $M$ in the [checked clock model](https://github.com/amcnamara/research-complexity/blob/10da02e94861998767383813165a5bb36897c43b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-next/review.md) there is one effective ordinary two-variable sentence and a constant $K$ such that

```math
P_M(t)=2K(t+1)(2t+1),\qquad t\ge0.
```

At exactly $`P_M(t)`$ points on any fixed first order, true second orders correspond **bijectively** to indexed accepting histories of $t$ simultaneous steps. There are none off this image. The first two points agree in both orders on every true instance. Exchanging their ranks in order two gives a false instance. Thus true orders and disagreement have identical size support.

1. The [row trace](trace.md) lists each cell twice. A finite automaton checks successive rows side by side. Equality of the two projected words binds every repeated row to the same contents and transition choice. Two moving markers force the width, including one cell at time zero.
2. The [unlabelled encoding](blocks.md) stores a transition as disjoint adjacent reversals. A unary test reads the same physical start from either order. Inside either side, **all** point comparisons are fixed up to those reversals. This forces the whole second traversal. It avoids naming the endpoints of a long walk simultaneously.
3. For $q$ transition letters take $`K=7+3\min\{j\ge1:2^j\ge q\}`$. The [bound proof](trace.md#translating-bounds-in-either-direction) covers inclusive endpoints, gaps and both polarities. The [reverse simulation](trace.md#uniform-inspection-for-arbitrary-descriptions) works for arbitrary sentences by timing an exact-size witness check. No compiler takes the horizon as an input.

## What counting changes

On the [one-comparison side](counts.md), a marked adjacent exchange detects existence at the same size. It counts departures to neighbors. With $a$ true orders on one fixed first path, all ordered disagreeing pairs number $`2a(n!-a)`$ at size $n$. At three points two marked departures are consistent with either 10 or 16 arbitrary ordered pairs. The product can be computed from a single count here because all possible first paths are isomorphic. That premise fails for general shared tables.

The [threshold argument](threshold.md) eliminates fixed counting quantifiers on that signature, pointwise, and gives the precise global dependency. With **both** comparisons, the forced prefix instead lets one recover the smaller root from the pair count. The [fixed-sentence consequence](pairs.md) gives completeness for $`\#\mathrm P_1`$ under a parsimonious tally reduction for true orders, and one query with polynomial postprocessing for ordered pairs. Neither conclusion is a separation.

## Review decision

The [source audit and receiver status](sources.md) distinguish Manuel's labelled comparison, the order-successor exchange argument, the counting preprints and the separately reviewed three-name path result. SYMMETRY's successor-only pair result is separate. Uptake here is pending. The direct bounded arguments do not depend on the disputed readings of any displayed formulas.

**Next test.** On a fresh review, try to realize a second ordering of the same indexed history by displacing non-start points, or splice a different duplicate tag into one occurrence of a row. For the hidden-comparison result challenge the contact counts where both paths use the same edge in opposite directions. A change to the semantic path promises or the common-input convention requires a new argument.

Run from the repository root.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders
for f in blocks rows counts adverse
do
  python3 -B "$p/$f.py" || exit 1
done
(
  cd lean || exit 1
  for f in Ranks Inverse Threshold
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$p/$f.lean" || exit 1
  done
)
node graph/github_math.cjs "$p"/*.md
```

The controls are finite. Seven named Lean checks cover local lemmas with `propext` and `Quot.sound` in Lean 4.19.0. The full compiler, elimination, counting and time reductions are hand proofs. Priority and independent verification remain open.
