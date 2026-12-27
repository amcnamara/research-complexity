# Logarithmically many starts can force full bounded inspection

**Candidate for symmetry and the endpoint.** Let $`b_G`$ count the vertices of a labelled simple graph $G$ that make an ordinary two-variable sentence true when the unary first predicate names that vertex. At size $`n\ge1`$ require

```math
 \min(b_G,n-b_G)\ge \lceil\log_2(n+1)\rceil .
```

A single deterministic computable algorithm on the sentence and a unary horizon, deciding existence of such a graph at **some** positive size through the horizon in polynomial time per fixed sentence, exists **if and only if** the full bounded order inspector exists. By [Chen and Flum's equivalence](sources.md#closest-constructions) this is also equivalent to a p-optimal propositional proof system for tautologies. The polynomial degree need not be effective. Whether such an algorithm exists remains open.

**The unconditional easy side reaches every polynomial-time unary threshold $`f(n)=o(\log(n+1))`$** in the same inclusive problem. In particular both signs can be required at $`\lceil\sqrt{\lceil\log_2(n+1)\rceil}\rceil`$ distinct vertices each. All starts, including the false ones, must work on one common graph.

## Why the two arguments meet here

| Threshold for each sign | What the argument delivers |
|---|---|
| Fixed $k$ | The [signed count](small.md#the-fixed-count-comparison) counts ordered choices of $k$ distinct vertices for each sign. Its direct population loop has up to $`(n+1)^{(2k+1)3^{2kq}}`$ choices for $q$ quantified occurrences per copy, rounded up to at least one. |
| Sublogarithmic | A marked model rebuilds within $`B_\theta(k)=(1+8kq)(2k+1)2^{2kq}`$ points. Find a fixed $K$ whose entire size range through $`B_\theta(K)`$ asks for at most $K$ of each sign. A later success requiring at least $K$ would give an earlier one. [Repeated types handle later dips](small.md#an-effective-finite-cutoff-for-inclusive-bounds). |
| Exact logarithmic rule above | [Binary prefixes](prefix.md) force $`n\ge 2^{b_G}-1`$ whenever the layout parses. The threshold forces the reverse inequality. Equality forces every selector to pass and every required prefix to have exactly one representative per role. |
| Exact **size** in place of an inclusive bound | [Enumeration and safe cloning](small.md#exact-size-control) suffice at polynomial-time unary $`f(n)=o(\log\log(n+2))`$. At the stated logarithmic rule an exact detector would already give full bounded inspection. The reductions here do not settle the converse for exact size. |

The [grid argument](grid.md) gives a fixed sentence per blank machine. Its successful sizes are precisely $`2^{d+2a}-1`$ for integers $`a\ge1`$ with acceptance by $`2^a-1`$ steps. The constant $d$ pays for the graph layout and tile alphabet. A qualifying graph supplies all binary addresses of a square tape history. Carry checks and overlap force one computation including its nondeterministic choices.

The bound is sparse. For an order sentence, compile the machine before the bound and round the evaluator clock up to a grid side. The unary graph query has length polynomial in the original bound. A negative answer excludes every disagreement through that bound. A positive answer may come from later. In that case scan from the first size through the requested bound, stopping at the first disagreement. For each fixed sentence either this scan never starts or its enumeration cost is capped by a single finite first disagreement. There is no assertion that the rounded query alone preserves the bit. Conversely least fixed-point logic computes the logarithmic comparison by truncated doubling and witnesses disagreement by choosing the first point. This direction preserves sizes exactly.

## What transfers to the power comparison

The [receiving test and pinned evidence](sources.md#pinned-comparison-in-this-run) concern the square root and rational powers. The shared step is to count **forced distinct positions** even before knowing that every intended check passes. At logarithmic growth, count only the passing selectors and require extension from every earlier level. Each extra selector that fails still costs one vertex. The marked-model upper bound survives for fixed $k$, but the exponential size can be attained with a fixed sentence. The signed population estimate cannot be read as a fixed polynomial when $k$ grows.

For review, the most consequential test is to remove intermediate selectors from the passing set and try reusing an extension vertex at two different prefixes. Then test an extra top vertex and the exact rounding of a first disagreement. No independent verdict or priority claim is made.

## Verification and replay

Run from the repository root.

```sh
set -e
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-minority
python3 -B "$p/graphs.py"
python3 -B "$p/models.py"
for file in Prefixes Bounds
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/$file.lean")
done
node graph/github_math.cjs "$p"/*.md
```

* [Graph controls](graphs.py) use eight bonus starts, a stationary accepting head, shuffled labels and sizes 511, 1,023, 2,047, 4,095 and 16,383. They recover roles from the graph at sampled starts including all selectors and both guide arms, and test the selector rules. All five prefix layouts pass. Only even numbers of levels pass the grid. A jump with four choices survives the first three witness deletions and fails at the fourth. Eleven individual edge changes fail. Adding one duplicate point preserves all selector checks but violates the threshold.
* [Marked models and timing](models.py) cover all 1,099 graphs through five vertices for a sample nested test with equality, edges and nonedges. They rebuild 1,471 positive graph and threshold cases, exercise 422 safe clones and separately reduce a 320-point example to 125. The rank comparison agrees at both adjacent thresholds through size 4,096. Among 10,240 synthetic bounded queries, the final scan corrects 182 positive overshoots.
* [Prefixes](Prefixes.lean) proves abstract word coverage, the population identity and elimination of surplus. [Bounds](Bounds.lean) proves the inclusive split given compression and stability, and existence of a fixed cap for the scan given the two implications about a preliminary query. Lean 4.19.0 reports only `propext`, `Quot.sound` and, for some results, `Classical.choice`. These checks assume their stated interfaces. Formula expansion, graph semantics, type reconstruction, machine simulation and complexity bounds remain hand arguments. The finite controls do not enumerate arbitrary malformed graphs or machines.
