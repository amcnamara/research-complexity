# Sound splices force the inequality matrix inside one rectangle

**Result for [reuse](../../../../../../OBLIGATIONS.md).** An exponential obstruction remains after allowing high-guard proofs. It applies to the cost of recognizing which accepted fillings still need the NOT. Ordinary all-one rectangles in the question pay only for recognizing acceptance.

Use [the full cost model and notation](wiring.md). At each binary producer gate cover the ones of the one-hole incidence matrix for one arbitrary sound language $K$. It must cover every true input missed by the zero cofactor $A$ of a redesign of size $t$. Throughout, $A$ and the guard $G$ are evaluated on the **support of the filled proof**, including all other uses of any shared gate. In the positive case take $`G=0`$.

In each covering rectangle $B$ allow a completely separate real matrix $`T_B`$ on its rows and columns. Require only

```math
 A=0\ \Longrightarrow\ T_B(p,c)\ne0,\qquad
 G=1\ \Longrightarrow\ T_B(p,c)=0. \qquad (2)
```

The other entries are free, even across overlaps. Soundness makes the requirements compatible. Write $`L=\sum_B \mathrm{rank}(T_B)`$, counting each rectangle at its physical gate once. Keep the original charges for all $t$ redesign gates, $b$ producer gates and $R$ rectangles, plus at most $`b+1`$ leaf rectangles. These matrices are an **additional hypothesis**. No method to evaluate them is assumed.

**Theorem.** For every nonconstant increasing one-NOT source $f$ of size $s$ on $`1\le n\le s+1`$ used inputs, there is an increasing one-NOT source $F$ of size $`O(s+1)`$ with the following property. For **every** redesign, sound language, producer and covers for $F$ as above, either

1. $`S_0(f)\le t`$, or
2. in one all-one rectangle there is a square of order at least $`2^{4(s+1)-n-1}/R`$ on which **both** $A$ and $G$ are zero on the diagonal and one everywhere off it. In this alternative $`L\ge 2^{4(s+1)-n-1}`$.

If no rectangle is needed at a binary gate, the first alternative must hold. The construction of linear size is nonuniform. An explicit quadratic version has the same bounds.

Consequently the universal hypothesis with a fixed polynomial bound **also on** $L$ is equivalent to polynomial removal. This allows even $`L=2^{o(s)}`$ in the size of the source being redesigned, since we use a linear enlargement. Conversely take a positive redesign computing the target, accept all proofs of a copy and take all matrices zero. For the forward implication constants need no gates and unused inputs can first be fixed to constants. For each individual instance $`S_0(f)\le\max(t,L)`$, since increasing functions on $n$ bits cost less than $`2^{n+1}`$ by recursively joining the ordered cofactors.

**What is new in the comparison.** The [two-selector argument](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/lift.md#why-even-a-new-guard-is-constrained) and [identification proof](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md#after-identifying-the-pairs) forbid every high splice. The [edge-label check](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs/review.md#independent-check-with-edge-labels) counts the words compatible with a single reference inside. We use its directed bound to find a large square where *all* off-diagonal splices are high, independent of the chosen language. This also distinguishes the conclusion from [many exceptional supports in one column](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-proof/exceptions.md) for a fixed guard. All these links use the starting revision `005526c2a70f35229216dd9be868ea4bd5f71be2`.

## Construction and both restrictions

Choose a simple graph on $`N\gt 3`$ vertices of maximum degree four with at least $d$ edges leaving every set of size between $`N/3`$ and $`2N/3`$. Write $e$ for its edge count. Give each vertex one independent input per local bit labeling of its incident edges. Let $P$ test that every vertex has some selected label. Let $Q$ test that some edge is reported as both zero and one by selected labels, allowing the two reports at the same vertex. A word $`w\in\{0,1\}^e`$ gives a conflict-free orientation by selecting precisely its prescribed label at each vertex.

Use fresh bits $`a_1,\ldots,a_n`$ and the original $x$. Put

```math
 M=\bigwedge_i a_i,\qquad U_i=x_i\lor(Q\land a_i),\qquad
 F=(PM\lor Q)\land f(U). \qquad (3)
```

This is increasing on the entire cube, with the original one-NOT circuit used once. Occupancy costs at most $`16N-1`$. For each edge each of the two report bits uses at most sixteen raw bits, then take one AND and OR over edges. This costs at most $`32e`$. Since $`e\le2N`$, paying also for $M$, all routes and the three combining gates gives size at most $`s+80N+3n+4`$.

Take $`d=4(s+1)`$. A grid of side $`12(s+1)`$ works. At least one third of its rows are mixed, or there is a full row and an empty row and every column is mixed. For linear size take $`N=80(s+1)`$ for all sufficiently large $s$ and use the [two paths](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/price.md#existence-of-the-graphs). In brief, for a fixed balanced cut the side sequence along a random spanning path is uniform at its weight. At most $`2^{1+NH_2(1/20)}`$ sequences have at most $`N/20`$ transitions, out of at least $`2^{NH_2(1/3)}/(N+1)`$ by the binomial mode bound. The binary entropy difference exceeds $`1/2`$. Square the probability for two independent paths and sum over at most $`2^N`$ cuts. Eventually this is below one. Their simple union retains all crossings of either path. Use the grid at the finitely many exceptions.

Suppose $`t\lt S_0(f)`$. A positive redesign is impossible by restricting (3) to any orientation with the bank full. Cut the redesigned NOT and denote the positive high cofactor by $D$. We have $`A\le F\le D`$, with equality on the left at high guard and on the right at low guard.

* At **every** orientation with the bank full, $`F=f(x)`$. The positive $A$ cannot be right for all $x$ at that orientation. Choose a true input missed by $A$ and any enabled accepted proof. Its support is still missed by $A$ by positivity. It is true by soundness, so its guard is low. As it has no conflict, it must use **every** prescribed vertex label and **every** bank marker.
* At **every** conflict with the bank full, $`G=1`$. If the guard were low, retain these ports, fix $`x=0`$ and vary $a$ freely below that word. Positivity keeps the guard low, so $`D=F=f(a)`$ throughout this restriction, contradicting the size bound.

These tests use the actual paid cofactors of the proposed redesign. They do not prescribe its guard, input tests or producer.

## From a directed count to simultaneous splices

For each of the $`2^e`$ words, descend in the chosen proof by the number of distinct vertices supplied by an occurrence. This number starts at $N$, is at most one at a leaf, stays unchanged through a chosen OR and is subadditive at an AND. While above $`2N/3`$, take a heavier child. At first entry into the balanced range the occurrence is binary. Assign its actual incidence $`(p_w,c_w)`$ to one covering rectangle there. Group by that rectangle and the set of markers supplied by the inside. There are at most $`2^n`$ groups per rectangle. Within a group every directed splice $`c_v[p_w]`$ is accepted and has the whole bank. A marker absent inside is supplied by every exterior. Repetitions across the cut cause no problem.

Fix $w$ in a group. Call $`w\to v`$ good if its directed splice has $`Q=0`$. This includes $`v=w`$. Soundness and (3) force occupancy on every good splice. At each edge crossing the inside vertex set of $w$, the far vertex must get its label from $`c_v`$. The edge bit there must agree with the inside bit. Thus $v$ agrees with $w$ on at least $d$ **specified** bits, and $w$ has at most $`D_{*}=2^{e-d}`$ good out-neighbors, including itself. The reverse splice can behave differently.

In any remaining set of words, some word has good in-degree at most $`D_{*}`$, by equality of total in-degree and out-degree. Select it and remove all its good in- and out-neighbors. At most $`2D_{*}`$ words disappear, including the selected word. Iteration in a group of size $m$ selects at least $`m/(2D_{*})`$ words with no good off-diagonal splice in either direction. [Lean](Square.lean) checks this step.

Every such cross has a conflict and the full bank. It is accepted, true and high, so $`A=1`$. At each diagonal $`A=G=0`$. Consequently the actual chosen rows and columns are separately distinct, and (2) restricts to a nonsingular diagonal matrix. This last rank calculation is also checked in Lean. For a rectangle $B$ each of its groups therefore has size at most $`2D_{*}\,\mathrm{rank}(T_B)`$. Sum over marker sets and rectangles to get

```math
 2^e\le 2^n\,2^{e-d+1}L.
```

A largest group has at least $`2^e/(2^n R)`$ members, giving the asserted single square. All counts use the one language on all occurrences at a physical gate.

## What the square costs

On an extracted square of order $m$ the entire acceptance matrix is all ones. The matrix for $A$ is inequality. It takes at most $`2\lceil\log_2 m\rceil`$ overlapping rectangles to cover its ones, by guessing a differing bit and its direction. So a polynomial Boolean cover of those entries on the square is consistent with an exponential $m$. An exact real sum of rank-one terms giving the zero-cofactor answers needs at least $`m-1`$ terms, since subtracting it from the all-ones matrix gives the identity. No lower bound on positive circuit size follows just from this ordinary rank.

For instance, suppose within each accepting rectangle the high-guard entries admit a further all-one cover of size $u$ and multiplicity at most $j$. Inclusion-exclusion through order $j$ is exact, since every entry lies in at most $j$ rectangles. Every intersection is a rectangle. Subtract that sum from one to obtain (2) at rank at most $`\sum_{i=0}^{\min(j,u)}\binom ui`$. The same works for entries where $`A=1`$. Hence a universal polynomial bound on the original charges and $u$, with $`j=o(s/\log(s+2))`$, would suffice for removal by the linear version. This is an extra assumption on the cofactor test. A bound on the ambiguity of the acceptance cover alone gives no such calculation.

The [wiring comparison](wiring.md) still applies to (3). The square is a necessary feature of cheap sound descriptions when extraction fails. It does not disprove their existence. In particular it leaves the universal question with **only** the requested Boolean covers open.

**Checks.** [Finite tests](cross.py) include all 4,165 reflexive directed graphs on one to four vertices, 24,576 directed tests on the four-cycle with arbitrary outside overlap and the six-marker grouping control. [Lean](Square.lean) checks the directed extraction and rank of the resulting minor under their stated hypotheses. The reduction, count for one fixed inside, submatrix restriction and asymptotics are hand arguments.
