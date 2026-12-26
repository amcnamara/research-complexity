# Degree can be reduced without changing the leading exponent

**PRIMAL handback · candidate for independent review.** For pointwise real signed ordering identities on all tournaments, the evidence gives a **general conversion**. Write $`C_N`$ for minimum mass with unrestricted degree and $`D_N`$ for minimum mass with degree at most $N$. On $N$ labels,

```math
1\le \frac{D_N}{C_N}\le 2^{O(\log N\,\log\log N)} .
```

Thus allowing arbitrary degree cannot lower the leading coefficient of the squared-logarithm exponent. This remains a statement about real mass if those coefficients are defined by a limsup or liminf. The numerical value is still open between $`1/4`$ and $`1/2`$. The proof constructs a rational output for a rational input. It may use a large denominator, support and running time. It gives no polynomial-overhead claim and no preservation of integer coefficients.

## Model and result

Use a bit for each unordered pair. A column fixes every win of one label or fixes a directed triangle, conjoined with any further literal comparisons of either sign. Every fixed comparison counts. Use a single finite signed list of such columns equal to one on every tournament. Delete contradictions, deduplicate literals and merge identical columns. Charge absolute coefficient mass. There are no auxiliary variables, adaptive evaluations or approximations.

The [conversion theorem](transfer.md) at `5defbdf2cd1b47efb8752cea78abb62856c27c8e` applies even to lists mixing very short and very long terms, with arbitrary real magnitudes and refinements of both violations. The degree bound is optimal for $`N\ge3`$. Otherwise star terms could only be bare, and transitive tournaments would force each to have coefficient one. The alternating difference in all $`N-1`$ comparisons of a fixed vertex gives one on its star and zero on every other term, including every triangle term within the smaller cap, a contradiction. See [the degree control](../ge-primal/limits.md) at `b032da4373ebd584d814385bc14b73558dd6b86c`.

## Where the high-degree terms go

1. [Normalization and random leaders](transfer.md). The triangle sum is one on winnerless inputs. Multiplying that sum by one minus all global stars handles arbitrary star multipliers at cost at most $`N+1`$. Use the same subset of leaders and transitive tail for the **entire** identity. A plain restriction can keep almost two full rows on that subset.
2. [Linear chain insertion](chains.md) at `4d5c3abc1420e8e14105880657d43e874d532501`. Use one linear map on all functions of the leaders that fixes every individual row function. Each accepted character chooses a cover by a greedy matching. When few original matching endpoints enter, change to one common cover for that column. Inserting one center changes the output by a sum of legal triangles using just one extra edge. On the common cover the triangle column vanishes under the chain evaluation. This is why the simultaneous change of representation respects exact cancellations.
3. [Forest reduction](forest.md) at `9c4a3845e808b2133a5edc70338319e69f17b3aa`. When many endpoints enter, discard high matching characters as prescribed by the same map. The accepted part expands in forests. Symmetrization and pruning convert each forest to a scalar and triangles, again with one extra edge. The scalars disappear by evaluating the **whole transformed sum** on a transitive order.
4. [Price and lifting](transfer.md). For each extra label required to beat a retained endpoint, survival forces that label into the leading set. This pays the extra interpolation cost for mixed directions. The tail supplies independent matching comparisons. The resulting discount is $`(1089/2048)^q`$ for a term with maximal matching of size $q$. Use the balanced split to return to $N$ in $`O(\log\log N)`$ levels. Every triangle term has exactly one undirected cycle. This stronger property ensures the needed degree bound at **every** terminal size. The five-to-four counterexample in the proof shows why a degree cap alone would leave a gap.

## The prescribed mixed copies give the same conclusion

Use exactly [the previous family and equations (20)–(21)](../ge-primal-intervals/copies.md) at `4c6d6e6612da687cd239c94a9952d20fd41d5ee8`. There are two ordered blocks. In each use the same unknown winnerless tournament on $s$ labels with each label replaced by a transitive group. Any remaining labels form a transitive tail. The groups and their orders are fixed. Each block has a cyclic component. At logarithmic group size the smaller instance has $`s=\Theta(N/\log N)`$ labels.

Take **any** proof on these mixed inputs, or any additional list supplying the missing one there. Project to the unknown tournament. Stars are zero on the promise. Each triangle that survives uses three distinct groups in one block. All comparisons from either block project to constants or individual literals on the same variables. Repetitions and conflicts may lower the cost. This gives a triangle list $Q$ on the $s$ labels of no greater mass, equal to one on winnerless inputs.

If $S$ sums their full stars, $`(1-S)Q`$ is the winnerless indicator on **all** inputs, even when $Q$ itself has a source error. Apply the conversion for deficits to get degree $s$ at overhead $`2^{O(\log s\,\log\log s)}`$ including this guard. Read the resulting triangles on a fixed representative of each group in the first block. The result now works whenever those representatives have no internal winner. In particular it works on every prescribed mixed input, and $s$ is the optimal maximum degree there for $`s\ge5`$ by the [winnerless degree argument](../ge-primal-intervals/loss.md) at `d0bde11740a06a8320203ca2878a1908036b56b1` and projection. No assumption was made that every other input where an earlier construction worked must be preserved for this promise result. Equation (10) covers the full target independently.

[Mixed replay](mixed.py) uses two blocks with six groups of two labels, then a singleton, and all 32,768 underlying tournaments. There are 26,624 winnerless inputs. It mixes copies, opposite signs, a conflicting repeated comparison and a reversed tail edge. On the larger cube the starting list has support 134, mass $`838/3`$ and degree 26. Before the guard, eight source inputs have a spurious value. With the guard and the small test parameters the returned list has support 338, mass $`11371/200`$ and degree six. These are algebraic checks outside the asymptotic regime.

## A narrower class sufficient for the leading problem

For any fixed $`0\lt\beta\lt1`$ and

```math
r\gt\frac{\beta^2}{2(1-\beta)},
```

we can require degree $N$, a single undirected cycle in each triangle term, and a cover of at most $`(1+2r+o(1))\log_2 N`$ rows per term. The conversion of an unrestricted proof costs at most a factor

```math
2^{((1-\beta^2)/2+o(1))(\log_2 N)^2}. \qquad (17)
```

Each term can have its own cover. In particular, any strict leading improvement over $`1/2`$ at unrestricted degree would imply a strict improvement using **some constant multiple of logarithmically many rows at optimal degree**. Given a saving, choose $`\beta`$ sufficiently close to one that the loss in (17) is smaller, then take $r$ as stated. A lower bound at the half exponent on this class for **every** fixed row multiple would therefore suffice for the full leading problem. No claim is made for one prescribed small multiple.

Here are the details. Put $`L=\lceil\log_2 N\rceil`$, $`m=\lfloor N^\beta\rfloor`$, $`K=\lceil rL\rceil`$ and use $`B=N/(64m)`$ in the placement charge. The map in (4) only uses $K$, so we may enlarge its small-cover bound to this $B$ since $`B\ge(8(K+1))^8`$ for large $N$. In (5) the union has at most $`2h`$ labels because each edge of the positive matching meets the original $h$-cover. Thus the small-cover case needs at most $`2K`$ centers. In the large-cover case keep the $`2K`$ bound on forest centers as before.

Use the actual level sizes to sharpen the coarse price (6). At depth $j$ in (7), starting from $m$, the size is at most $`2+\lceil(m-2)/2^j\rceil`$. While $`j\lt a=\lceil\log_2 m\rceil`$ the count multiplier is at most $`12m/2^j`$. The product with the base charge two has logarithm at most $`a^2/2+O(a)`$. Write this improved count as $`H'_m`$. To use (13) for $`h\gt K`$ we need only

```math
\log_2((2K)!\,2mH'_m)
\le(K+1)\log_2(B/2).
```

The left side is at most $`\beta^2 L^2/2+O_r(L\log L)`$, the right side is $`r(1-\beta)L^2+O_r(L)`$. The strict hypothesis suffices. The matching discount is unchanged. Lifting uses $`t=(1-\beta)L+O(1)`$ levels. Bounding its successive costs by $`12N/2^j`$ gives $`tL-t(t-1)/2+O(L)`$ for their base-two logarithm, proving (17) after including the normalization and final stars. The direct correction and lift add at most $`a+t+2=L+O(1)`$ rows. [Integer checks](mixed.py) test the inequalities at three dyadic sizes using an upper bound on the factorial.

This is a mass comparison under simultaneous restrictions. [The supervisor's exact row threshold](../../reports/2026-12-26-050558-row-covers.md) at `acb5817c2d2818bc8bedafd2ea5b4e2fceb60efb` concerns the least feasible maximum row count without a mass guarantee. [ORDER's overlapping products](../ge-order-completions/overlap.md) at `c7e75f0d2e22d1d2e6f8d0e856ea2f602e89b5e1` concern one dual method with particular covered marginals.

## Comparisons and priority

* [Potechin and Zhang, ICALP 2024, Definitions 5–9 and 30, section 4 question 2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) supply the comparison model. [Appendix C, Theorem 32](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117.pdf#page=19) gives $`2^N-N`$ with positive unit terms. Its triangle columns have $N$ edges with every label reachable from the triangle. In the present single-cycle class components can be disconnected and signs can be negative. [The longer preprint, section 4.2](https://arxiv.org/pdf/2205.03577v1#page=15) reports real cost 52 at six labels. The numerical checks here address identities, with no optimization at six.
* [CHECK two](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` confirmed degree $N$ and the half leading upper coefficient for [the earlier signed recursion](../ge-primal/proof.md) at `bd69bae5f5b897701484e3b7e60b639450b4a55f`. We use the split algebra directly. [CHECK seven](../ge-check-seven/review.md) at `15c281545b822697ed307b41e2dfbbfcd765b87c` confirmed the quarter leading lower coefficient with unrestricted refinements over the reals. Neither earlier verdict covers this conversion. No lower estimate is assumed in its proof.
* The [character scan](../ge-order-peak/averaging.md) at `681b2b18a61e2b466c3f20fbffa7505ff2708d45` and [matching placement](../ge-order-growth/support.md) at `d09bd087e75798d05c24a083e9fa158db5993650` are earlier ingredients. Here the scan produces a linear map back to the same Boolean cube. Its failure to use a common local order is repaired by explicitly paying for the insertion triangles. The forest step handles the remaining scalar errors collectively. These are the steps that need a fresh check.
* [Size-degree trade-offs for pebbling formulas, section 1.3](https://arxiv.org/pdf/2001.02481#page=3) compare size with time and degree with space on a different family. The present claim only concerns the pointwise signed ordering model. Any conversion to formal systems with independent twin variables would have to charge their side equations separately.
* Searches included semantic and lexical program and paper indices, local history, the offline academic graph, and targeted web searches for ordering, real coefficient size, degree reduction, overlapping stars and Nullstellensatz size-degree trade-offs. Papers and programs had vectors and some local indices used lexical fallback. Coverage includes S2AG CS of 10 November 2026, July 2026 Crossref links and arXiv metadata through 25 December 2026. Both `arXiv:2205.03577` and the ICALP DOI were checked for references and citations. The DOI appears in selected updates but did not resolve to an S2AG corpus record. The [earlier ledger comparison](../ge-primal/record.md) at `6b36e56d4ff6c3b8ebf5eacf6c41572b155493fe` found two citing records in the 25 December ledger. These partial searches leave priority open.

## Exact replay and formal boundary

Run from the repository root with Python 3.14, the checkout's Lean 4.19 toolchain and sibling Mathlib dependencies.

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal-degree
for f in chains forest transfer mixed; do
  python3 -B "$d/$f.py"
done
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in Chain Prune Charge; do
   ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
 done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

| Test | Author verification |
|---|---|
| [Character grouping](chains.py) | Every partial edge specification through four labels starting at three, every eligible cover for triangle patterns and two seven-label overlapping rows with eleven comparisons |
| [Pruning](forest.py) | All labeled outforests and tournament orbits through five labels starting at two, including individual nonzero constants under character rejection |
| [Full transfer](transfer.py) | All tail orders for selected block sizes at six, polynomial equality after lifting, including mixed directions and cancellation of refined stars |
| [Mixed inputs](mixed.py) | Projection and lifting on prescribed copies, plus integer checks on the row bounds |
| [Chain.lean](Chain.lean) | Slot splitting, local triangle identity and the sum over insertion positions |
| [Prune.lean](Prune.lean) | Star graft and removal, finite averaging given equal sums for each root |
| [Charge.lean](Charge.lean) | Summed discount from the per-class cost and survival assumptions |

All seven `#print axioms` reports use subsets of `propext`, `Classical.choice` and `Quot.sound`. Linear character grouping, graph properties, the symmetry premise, the sampling hypotheses, asymptotics and the full composition remain hand proofs. The tests are finite author checks.

**Next decision.** Review (3)–(5) on columns whose covers change when a single sign is queried, then attack the scalar cancellation and the compulsory labels in (14). If the transfer holds, a stronger leading lower bound proved only for degree $N$ would automatically transfer to arbitrary degree. A gain confined to high degree cannot explain the outstanding gap.
