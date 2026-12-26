# Degree reduction for real signed ordering identities

**Candidate theorem.** Unrestricted degree and degree $N$ have the same leading log-squared exponent for minimum real mass. More precisely, let $`C_N`$ and $`D_N`$ be the minimum masses at arbitrary degree and degree at most $N$ on $N$ labels. Then

```math
C_N\le D_N\le 2^{O(\log N\,\log\log N)} C_N . \qquad (10)
```

The second inequality is a conversion valid for **every** input list, with its actual mass on the right in place of $`C_N`$. It preserves rationality as well. No assumption on support, coefficient precision, pattern of signs, or original degree is needed. The output support and the common denominator can grow substantially. The conversion uses rational averages and gives no integer preservation guarantee.

The model is pointwise equality on **all** tournaments on a fixed label set $V$, one independent bit per unordered pair. Write $`x_{ab}`$ for the indicator that $a$ beats $b$. A column is a conjunction of comparison literals specifying an outgoing star beating everyone or specifying a directed triangle, with any further literals of either polarity. Use a finite sum of such columns with signed real coefficients and target one. Count every distinct fixed pair in the degree, including the violation. Delete inconsistent terms, remove repeated literals and merge equal columns. Mass is the sum of absolute coefficients. All bounds below cover merged costs, even though we pay separately for occurrences during the construction. This model has no auxiliary variables or dynamic steps.

## Parameters and a quantitative inequality

Write $`L=\lceil\log_2 N\rceil`$. For sufficiently large $N$ take

```math
K=L^2,\qquad B=(8(K+1))^8,\qquad
m=\left\lfloor\frac{N}{64B}\right\rfloor,\qquad p=\frac mN .
```

Assume $`m\ge4`$ throughout the construction. Define

```math
t=\left\lceil\log_2\frac{N-2}{m-2}\right\rceil,\qquad
\rho=\frac{1089}{2048}.
```

Assign each input column to one violation it forces. For each triangle column $W$ choose any inclusion-maximal matching in the undirected graph of all its fixed comparisons, and let $`q_W`$ be its size. For input coefficients $`c_W`$ the output mass is at most

```math
N+(3N)^t(N+1)\sum_{W\ {\rm triangle}} |c_W|\,\rho^{q_W}. \qquad (11)
```

In particular $`t=O(\log L)`$, since for $`m\ge4`$ we have $`m-2\ge m/2`$ and $`m\ge N/(128B)`$. Every full proof has mass at least $N$ by testing transitive orders with each possible winner. This proves (10) from (11). The finitely many sizes omitted in the asymptotic statement have degree-$N$ proofs by [the direct expansion](forest.md). No limit of normalized logarithms is required. In particular the upper limits agree and the lower limits agree separately.

## Normalize once

Use $`F(A)=1-\sum_{i\in A}s_i(A)`$ for nonempty $A$, where $`s_i(A)`$ is its outgoing star centered at $i$. The indicator $`F(V)`$ of having no winner is the sum of the triangle terms on every winnerless input, and is zero if there is a winner. Consequently

```math
F(V)=\sum_{W\ {\rm triangle}} c_W
   \left(W-\sum_{i\in V} W s_i(V)\right). \qquad (12)
```

This permits all star refinements, including multipliers with large support and degree. Each occurrence on the right is a triangle term, or zero. Each nonzero refinement retains the original matching, which can be extended to a maximal matching. This is the factor $`N+1`$ in (11). If the input already represents $`F(V)`$ with triangles alone, omit this factor. Compare [the earlier normalization](../ge-primal-sharing/interpolation.md) at `c28ee9f12b9e91440b1e98184f19d3a22a3a7fcf`.

## One restriction and one map for every term

Choose $m$ distinct leaders uniformly. Every leader beats every outsider and the outsiders form a uniformly ordered transitive tail. Keep the comparisons within the leader set $A$ free. The restriction sends $`F(V)`$ to $`F(A)`$. A surviving triangle is wholly inside $A$. Relabel the leaders by $`1,\ldots,m`$ and use a **single** pair order for all columns.

Apply the [linear map](chains.md) at `4d5c3abc1420e8e14105880657d43e874d532501` with cutoff $K$, followed by uniform symmetrization of the $m$ labels. Both operations fix $`F(A)`$ since the first fixes every outgoing star and the second preserves their sum. For the terms on the other side use their two possible exact expansions as follows.

For one triangle occurrence in (12), take its chosen maximal matching with $q$ pairs and endpoint set $P$. On the restriction put $`S=P\cap A`$ and $`h=|S|`$. The maximality makes $P$ a cover, so $S$ covers every residual edge. Define $`U(S)`$ as the labels **outside** $P$ required by the occurrence to beat at least one member of $S$, and $`u=|U(S)|`$. This set depends on $S$ and the fixed original requirements alone. Every one of these $u$ labels must enter $A$ for survival. On survival these are precisely the outside-of-cover labels counted in the [chain bound](chains.md).

1. For $`h\le K`$ use (5), then symmetrize. The output uses only triangles of degree at most $m$, with mass at most $`B^h2^u`$.
2. For $`h\gt K`$ the scan can reject characters. Expand the accepted part in forests, symmetrize and use [the pruning identity (6)](forest.md) at `9c4a3845e808b2133a5edc70338319e69f17b3aa`. There is a scalar and a sum of triangle terms of degree at most $m$. The triangle mass is at most

```math
(2K)!\,2^{h+u}\,2m H_m\le B^h2^u,\qquad
H_m=2(3m)^{\lceil\log_2 m\rceil}. \qquad (13)
```

Indeed $`\log_2(2m H_m)\le L^2+3L+2\le3K`$ for $`L\ge2`$. Use $`(2K)!\le(2K)^{2K}`$ and $`2^4(2K)^2\le B`$.

The choice between expansions affects only how we write the output. It never changes the linear map. For each fixed restriction the total scalar with all coefficients included is zero. Evaluate the transformed identity on any transitive tournament on the leaders. The target $`F(A)`$ and every triangle term vanish there. Thus constants that can be nonzero for individual terms cancel exactly. All further bounds use absolute values on the entire remaining triangle list.

## The cost of the restriction

For each fixed $`S\subseteq P`$, the probability of having that exact intersection **and** of survival is at most

```math
p^{h+u} 2^{h-q}. \qquad (14)
```

Indeed $`S\cup U(S)`$ must be included, which has probability at most $`p^{h+u}`$ by sampling without replacement. On each possible leader set at least $`q-h`$ of the matched pairs fall wholly in the tail. Their disjoint orientations are independent fair comparisons, by swapping their endpoints. When $`h\gt q`$ the tail factor is simply an overestimate. No independence is claimed between the endpoint set and the forced additional labels. The matching estimate uses [ORDER's placement calculation](../ge-order-growth/support.md) at `d09bd087e75798d05c24a083e9fa158db5993650` and [the hour-one calculation](../../reports/2026-12-26-052058-hour-one.md) at `2f928da38e59c1289fb452411836b2be567077dc`.

Multiply by the cost $`B^h2^u`$ in both cases above. Since $`2p\le1`$, the expected charge for this original unit occurrence is at most

```math
2^{-q}\sum_{S\subseteq P}(2Bp)^{|S|}(2p)^{|U(S)|}
\le 2^{-q}(1+2Bp)^{2q}
\le \rho^q . \qquad (15)
```

The factor for extra forced leaders is essential. Without it the interpolation of many oppositely directed leaf constraints need not be cheap. [Charge.lean](Charge.lean) proves the sum inequality given (14) and the two class cost bounds.

Average the resulting lists over restrictions. This gives one exact triangle list for $`F([m])`$. The sum of absolute coefficients after merging is at most the average sum. Equivalently one may keep a restriction of no greater total charge, using the **same restriction for every term**. Equation (15), the matching extension in (12) and $`0\lt\rho\lt1`$ give the weighted sum in (11) before lifting.

## Return to all labels

A triangle list for $`F([m])`$ of degree at most $m$ does not automatically give one of degree at most $s$ on $`s\lt m`$ labels. Restriction can leave more than $s$ comparisons inside the smaller set. For (11) the terminal sizes and their degree caps need to be handled together.

**Each triangle term produced above has just one undirected cycle, its directed triangle.** The graph may be disconnected. Here are the guarantees at the three places where we generate such terms.

* In (3) delete one edge of the chain, inserting the triangle on those two consecutive vertices and the new center. The two remaining chain segments each attach at just one end of the old edge. In (2) each outside label contributes at most one edge to a particular summand. No other cycle is created.
* In (7) take the two triangle base cases on three labels. At every expansion a multiplier is absent or is a tree meeting the child's label set in at most one vertex. Thus this property holds at every size.
* In the pruning corrections (8)–(9), the remaining multiplier is a forest meeting the deficit's label set in at most one vertex. In (8) the only possible shared label is the parent. In (9) there is none. The assertion therefore follows from the preceding item, and the permutation average preserves it term by term.

Consequently restricting our triangle list to $s$ leading labels above a transitive tail gives $`F([s])`$ at degree at most $s$, at no greater mass. Any surviving term contains its entire triangle, and deleting an edge of the triangle leaves a forest, with at most $`s-1`$ edges inside the retained set. Alternatively the entire restriction and averaging argument through (15) may be run separately for each smaller size since $`s/N\le p`$.

Use these terminal lists in (7), starting on the original $N$ labels and splitting as evenly as possible while the current size exceeds $m$. A child of a call of size $r$ has size at most $`2+\lceil(r-2)/2\rceil`$. After $t$ steps the size minus two is at most $`\lceil(N-2)/2^t\rceil\le m-2`$. There are at most $`3N`$ signed child occurrences per node counting both copies in the difference. Products with local stars keep the same single cycle, hence the required degree bound. The final deficit expansion costs at most the terminal bound times $`(3N)^t`$. Append the $N$ bare stars to prove (11).

In fact all these terms also have a cover of at most $`3K+L+t+2`$ rows **per term**. In the small-cover expansion take every center used in (5). In the large-cover forest every edge leaves a center in the at most $`2K`$ matched endpoints. In (8) the replacement parent was already an outgoing vertex. No new outgoing vertex is needed for the residual forest. Any individual correction attaches only one direct deficit expansion to such a forest. A path in (7) adds one row per step and two rows suffice in the triangle base case. This pays $`L+2`$ for the deficit expansion and $t$ for returning to the original size. The proof uses no common cover condition across columns.

## What the conversion costs besides mass

If the input has a common denominator $D$ then one possible common denominator of the output divides

```math
D\,N!\, 2^{\binom m2}\,(m!)^{m+1}. \qquad (16)
```

Use all $`N!`$ orders for the choice and labeling of leaders and the tail. There are at most $`\binom m2`$ fair sign choices for a conjunction. The last factor pays for symmetrization and all divisions in (8)–(9). Restriction, lifting and appending bare stars require no further division. Peak absolute coefficient is at most (11), so multiplying that bound by (16) bounds every output numerator. In particular additional denominator length is $`O(N^2\log N)`$ bits. The real statement is algebraic and needs no oracle for coefficient comparison.

For input support $J$, a literal implementation produces at most $`J\,2^{O(N\log N)}`$ occurrences. Indeed there are at most $`N!`$ outer orders and $`m!`$ relabelings on the inner set. In (4) enumerate **accepted records**, specified by at most $K$ positive unordered pairs, in $`m^{O(K)}`$ choices. At a fixed input conjunction a positive set determines all answers of the scan. Discard invalid choices and use probability $`2^{-d}`$ when $d$ specified pairs were queried. In (2) an individual leaf has at most $`m+1`$ summands, and there are at most $`m!`$ orders of centers. Pruning takes at most $m$ steps of the coarse direct bound followed by one common average. Lifting multiplies by at most $`(3N)^t`$. These are all within the stated support bound. One can sort and sum expanded coefficients, with $`O(N^2)`$ bits per literal set and polynomial work per enumerated choice in $N$ and the input coefficient bit lengths using a supplied common denominator. The full runtime can be exponential. This is an absolute mass conversion. Small support, polynomial time and preservation of integrality are separate questions.

## Adverse tests

[Exact replay](transfer.py) constructs a degree-five proof whose simple restriction keeps degree five on four labels. Add to the five-label deficit list the zero relation splitting $`0\to1\to2\to0`$ with $`0\to3`$ by the two orientations of $`\{1,3\}`$, with magnitude twenty. All three columns survive restriction to the first four, and a term fixing five pairs remains after merging. This shows the need for the single-cycle argument or the separate construction at each size.

The end-to-end test starts on six labels with a directed triangle and two rows sharing two further opponents, leaving a possible global winner outside. Write $A$ for this conjunction, $I$ for the direct full identity, and use $`(1+3A/5)I-3A/5`$. Each old star receives a literal refinement where consistent. After (12) the terms have maximum degree twelve. The small tests use cutoffs and leader counts chosen to exercise the algebra. They do not meet the asymptotic upper bound on $p$. The replay checks (14) directly by tail enumeration, scalar cancellation at **each** restriction, the single-cycle condition after merging and the final equality as an identity of multilinear polynomials.

| Leader count | Cutoff | Small-cover uses | Forest uses | Final triangle support | Final triangle mass |
|---|---|---|---|---|---|
| 4 | 1 | 0 | 270 | 152 | 56 |
| 4 | 2 | 38 | 232 | 338 | $`11371/200`$ |
| 5 | 2 | 8 | 154 | 338 | $`22463/400`$ |
| 5 | 3 | 68 | 94 | 338 | $`94937/1600`$ |

All four final lists have degree six. Add six for the stars. These are tests of a transformation, with no assertion of finite optimality.
