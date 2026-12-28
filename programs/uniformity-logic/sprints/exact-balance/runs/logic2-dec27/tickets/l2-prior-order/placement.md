# Which full permutation averages come from fixed winners?

PRIOR · realization · implication conditional on the cited scalar inequality

The group matters in both directions. Fix name one as the unique isolate. A law with a prescribed winner set can be averaged over permutations fixing one if the winner prescription is removed. Every positive **ordered** answer then has the correct conditional expected vote total whenever one further query is available. This follows term by term from the deterministic total in each renamed law. In the other direction, a conditional total suffices with the explicit query cost below. A bare average at the empty observation would be insufficient.

## The scalar estimate supplies the missing conditional premise

Use the [scalar test](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md) at the pinned physical schedules with all its local rules. Denote the formal total vote by $B$, and put

```math
 P=L[(n-2B)(n+1-2B)],\qquad
 Q=4L[(B-n/2)^2],\qquad z=L[B]-n/2.
```

The cited inequality (1) gives $`0\le P\le 3Q`$ with $`m=O(\log n)`$ names and **no** hypothesis on the total. Use its stated sufficient budget, at least two names. Suppose laws at level $`K\ge m`$ satisfy $Q=0$. Fix any set of at most $K-m$ queried names. For each of its positive full answers $E$, make residual tables on sets of up to $m$ names by taking the law on the union, conditioning on $E$ and restricting. This includes sets meeting the original queries. All cross-comparisons are summed compatibly. These are again normalized consistent laws satisfying every required local test, with the same size, isolate and schedule. No invariance of the conditioned laws is needed.

Apply (1) to each residual family. By restriction, the probability-weighted average of the $`Q_E`$ equals $Q$ term by term. Each $`Q_E`$ is nonnegative, so each is zero. Then $`P_E=0`$ and $`P_E=Q_E-2z_E`$ gives $`L_E[B]=n/2`$. Thus the centred test yields **all** conditional vote totals with this slack. The same inference from $P=0$ alone would give only $`P_E=0`$. [The split argument](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/reweight.md#an-intermediate-variant) can instead retain a corner, changing the law. No assertion about all conditional type counts follows here.

## Returning the visible names to prescribed classes

Here is a general finite argument. Use a family $p$ invariant under all permutations fixing one. Give each nonisolate a binary colour when queried, determined by its vote. All tests other than prescribed colours are equivariant and survive restriction. Suppose the nonisolate winner total is conditionally $`H=n/2-1`$ on every positive full answer through $J-1$ centres, with laws through $J$. The loser total is then $N-H$ for $N=n-1$. Fix any desired partition of these $N$ names of the indicated sizes. Write $b$ for the bound on names in one ball, here $`b=3\cdot2^R-2`$.

**Claim.** Through $`\lfloor J/b\rfloor`$ centres there are laws invariant under the partition stabilizer with the prescribed winners whose average over all permutations fixing one is exactly $p$ at these levels. For the centred case above use $J=K-m+1$. Thus $bk+m-1$ original centres suffice for level $k$ when this budget fits. At full level $K=n$ a simpler argument conditions on the complete winner assignment, since the square of the actual vote error has mean zero there.

For an answer $E$ let $V$ be **all** visible nonisolate names and $`v=|V|`$. For a colour pattern $d$ on $V$ with $a$ winners put

```math
 r(d)=\frac{(H)_a(N-H)_{v-a}}{(N)_v},
 \qquad (t)_i=t(t-1)\cdots(t-i+1),\quad (t)_0=1.
```

This is the probability of matching the prescribed classes on $V$ under a uniform permutation. Let $`p(E,d)`$ be the probability of $E$ together with the observed pattern, querying the members of $V$ as centres and summing over omitted data. Including the isolate if queried and all the original centres costs at most $b$ times the original number. No recursive closure on newly displayed balls is required. Every pattern of positive mass fits both capacities. Indeed, condition on the votes of successive names alone and use the total equation after a colour has been exhausted. Every remaining name then has zero probability of that colour. These coarser events inherit the equation by summation.

Define $`q(E)=p(E,d)/r(d)`$ for the pattern prescribed on these very names. Its denominator is positive. It has the required subgroup symmetry and support. To prove restriction, fix the actual new centre $x$. For a fresh nonisolate $x$ and colour $t$, with $`H_t`$ names of colour $t$ in the partition and $`a_t`$ in $d$, we have

```math
 p(E,d,x\text{ has colour }t)=p(E,d)\frac{H_t-a_t}{N-v}.
```

All fresh names have equal mass in this equation by the stabilizer of $V$ and the isolate. Summation over them gives the residual count by the conditional total on the queried set underlying $`(E,d)`$. There is room for this extra query since the child fits the budget. With the prescribed colour of $x$ the factor is exactly the new placement probability divided by the old one. If $x$ was already visible or is the isolate, use factor one. Its identity remains fixed.

Write $`V_0=V\cup(\{x\}\setminus\{1\})`$ and $`d_0`$ for the now prescribed pattern there. Sum $`q(F)`$ over named children $F$ of $E$ by $x$. Equivalently, for each such $F$ sum $`p(F,d')`$ over its visible colourings extending $`d_0`$, multiplying by the indicator of matching the prescribed partition divided by $`r(d')`$. Average this expression over permutations **fixing $`V_0`$ and one pointwise**. The children with their colourings permute among themselves, masses and denominators stay unchanged, and the mean indicator is $`r(d')/r(d_0)`$ by sampling the remaining labels without replacement. Hence the sum reduces to $`p(E,d_0)/r(d_0)`$, where $`d_0`$ also tests $x$ if fresh. To see the reduction even with varying visible sets, first sum the extra votes for each particular $F$ by restriction and then sum the disjoint children. The last display gives $`q(E)`$ in every case. This proves full named restriction. Normalization follows from the empty event.

Finally average $q$ over the larger group. On $E$ pattern $d$ is sampled with probability $`r(d)`$, so the inverse weights cancel and the sum is $`p(E)`$. This is a local change of measure, without a law on a full graph. The placement factors use $`O(bk\log(n+2))`$ bits each. Evaluating the joint events may require the original tables through $bk$. This is a sufficient level cost, with no smaller running time established.

This use of finite exchangeability is distinct from evaluating a known joint distribution. Niepert and Van den Broeck [Theorems 1–2, PDF p. 3](https://starai.cs.ucla.edu/papers/NiepertAAAI14.pdf#page=3) decompose a partially exchangeable distribution over complete assignments by statistic values. Their inference bound needs assignment evaluation, a representative consistent with evidence or an emptiness decision, and for marginals the size of each such fibre. Here even the complete distribution may fail to exist. Raghavendra and Tan [§3, printed pp. 8–9](https://arxiv.org/pdf/1110.1064v1#page=10) impose conditional proportions in a vector relaxation. In the present transfer the scalar estimate is the specific source of those proportions for votes.

## Why the conditioning must include order

Here is a separate adverse control for that inference. Unlike the [previous pair control](https://github.com/amcnamara/research-complexity/blob/799d270a671ee31a64bb82a5872c0a05467a8e63/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-laws/aggregate.md#a-balanced-extension-for-every-tuple-still-fails-to-propagate), **all** laws after removing comparisons come from one genuine distribution, through the full queried level. This example uses different local predicates, with no clock constraints.

For any sufficiently large even $n$ take $`M=2\lfloor(n-4)/8\rfloor`$ blocks of four slots and $t=n-4M$ filler slots. Thus $t$ is 4, 6, 8 or 10. A winning block is a clique, a losing one a cycle. The filler is the winning isolate and a path on $t-1$ vertices whose even numbered vertices from either end win, numbering from one. It supplies $`t/2`$ winners altogether. Use radius nine so the votes and components are readable. Fix the isolate and uniformly label the remaining slots. Queried vertices of the same block tie. Distinct queried blocks are strictly ordered. Filler vertices do not participate.

Fix $`3\le k\le M/2`$. For any set of queries, assign its distinct queried blocks to distinct positions of a sample of $k$ colours without replacement from $`M/2`$ winners and $`M/2`$ losers. If the sample has exactly one winner, place it before all losers. Otherwise put all losers first. Randomize order uniformly within colours. Restrict to the assigned positions. This prescription is independent of the injection by exchangeability of the sample with its order. Restricting to fewer centres therefore gives exactly their law, including when some centres share a block. Each tuple extends individually to balanced blocks and a total order. Without comparisons the laws are restrictions of uniformly choosing exactly half the blocks to win. This even gives the conditional unannotated type inventory on every **unannotated** answer. The split and centred tests both vanish.

Now observe two named centres in different blocks, a winner strictly before a loser. This positive event forces exactly one winning position in the sample. In every three-centre extension any further distinct block must lose. The same holds on each positive full pair answer specifying that event. The winning block supplies four winners. The filler still supplies $`t/2`$ since its random placement outside the two revealed blocks is independent of the block experiment. Thus the conditional total is $`4+t/2`$ in place of $`n/2`$. This excludes recovery by averaging **any** fixed-partition laws through triples. It works at the numerical sizes of arbitrarily large odd-side waiting squares, with the indicated different predicates. For the actual compiler the residual inequality above is precisely an extra premise.

## Replay

[Conditional.lean](Conditional.lean) verifies the conditional scalar algebra, the fresh-name sum and the distinction between a marked summand and a constant block of entries. The finite law construction, the cited conditional applicability and the graph examples are hand arguments. The [same Lean configuration](directions.md#arithmetic-control-and-verification) gave only `propext`, `Classical.choice` and `Quot.sound` for each of the three lemmas.

Run `python3 -B placement.py` here. [The script](placement.py) uses all 120 labellings of an oriented five-vertex path plus the fixed isolate, with endpoints and isolate winning. It compares the formula with direct conditioning on a prescribed winning pair and reverses the averaging on every named set through triples. It checks 324 visible, 214 fresh and 142 isolate extensions counted by positive parent and added centre. In four block tests with $`(M,k)=(6,3),(8,3),(8,4),(10,5)`$ the mixed event for the first two sample positions has mass $`3/20,1/7,2/35,5/252`$ respectively, and a third winner is excluded.
