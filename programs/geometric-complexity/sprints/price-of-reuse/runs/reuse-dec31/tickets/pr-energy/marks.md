# What the on-path starts rule out within a stage

**ENERGY · [Slack](../../../../../../OBLIGATIONS.md) · author result.** Use DESIGN's [adaptive tests, Sections 1–5](../pr-design/adaptive.md) at `42d91187e36af7a0418cebdeb1d03a87e68b59e1` conditionally, including the coloring argument. The [historical review](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` covered the two original historical consequences only. Here are three distinct decisions.

* **All selections for (2).** One inexpensive common addition, fixed before the path, makes the best reciprocal energy on switches starting on *any* single path at most $`(1+\epsilon)^2 t`$ for arbitrary $`\epsilon\gt0`$. It reaches at least $t$ if every stage supplies such a switch. The estimate allows all ends, the enlarged terminal averages, reselection of the path and arbitrary redesign.
* **Existence of bad marks.** A product presentation admits DESIGN's adaptive selection with just $`O(k)`$ marked recipients per stage across all $m$ sources, where $`k=\lfloor d/(256\log_2 n)\rfloor`$. Each marked position can have a mixed readout of full row rank. The $k$ marked readouts can even be independent at every payload. The resulting graph requires recipient cap $`\Omega(m)`$ to keep a constant fraction. This tests an implication about **any given marking**. Other choices might be much better.
* **Reselection.** On the very same good switches one may discard all groups of payments with canceling mixed contributions, in a precise sense below. This removes the entire example's added contribution. After this operation one can still mark independent positions of unit capacity in DESIGN's graph. A new bound on their overlap is missing.

## One addition before padding

Start with the arbitrary real lifts of the [brief](../../../../SPRINT.md), of sizes $a,b$ for $Q$ and $`R=Q+C_n`$. Use one ordinary layout with all branches. For every stage $h$ write $u,v$ for its weight-two and weight-one bit positions and $g$ for a data position. Use REGISTER's direction

```math
 Z=\sum_{h,g} [0,M(E_u/2+E_{gv})].
```

See the [common-column calculation](../pr-register/crosses.md) at `0118ce689ba69a5a81c6c5ac2207be2afb92bfd4` and [credit for parallel versions](../../reports/2026-12-31-125734-startup.md). At elementary payload price $`F_{A,p}`$ the direction has score $`1/2-A_g`$, independent of payload step $p$. Other stages vanish. Choose $`M\ge8`$ so that the width on $Q$ plus that on $`C_n`$ at **each elementary payload** is at most $`\epsilon M/2`$. This is a finite list.

Apply DESIGN's padding after adding $Z$. For $`\lambda=n^9`$ the two bodies are

```math
 Q_*=Q+\lambda R+(1+\lambda)Z,\qquad R_*=(1+\lambda)(R+Z).
```

These identities preserve the exact answer at all real prices. The box costs $`2td`$ per side before padding. In the final product presentation below, use four inequalities for each scaled segment on the negative side, two on the positive side. Thus $`a_*=a+b+4td`$, $`b_*=b+2td`$. Equations, affine outputs and unbounded fibers are allowed. To apply DESIGN's numerical budget verbatim take $`a+b+4td\le n^3`$, as on any hypothetical benchmark sequence eventually. Alternatively its counting estimates use only $`a_*,b_*=O(n^3)`$. No cheap starting pair has been shown.

## The whole table on an adaptive path

Fix any path after seeing the lifts. Keep all starts on that path and any legal sibling ends with the same prefix. All original positive witnesses, retained payments, multipliers and indexed preimages stay fixed on the full table. Let $`c_e`$ be the sum of the positive coefficients of the current stage's payload readings through the starting price of $e$. In its stage the path mask $A$ is shared. For an end $f$ in that stage write $`V_f`$ for its end mask and $`l_f=|A\triangle V_f|\ge1`$. Every component of every decomposition of an optimizer minimizes on its summand. In particular *all* components in the enlarged terminal average minimize at their own prices. Successive minimization preserves the strictly chosen segment endpoints. Hence for the negative losses,

```math
 B_{ef}=(1+\lambda)M c_e l_f/2,\qquad
 B_{ef}\le A_{ef}\le(1+\epsilon)B_{ef}                               \qquad (13)
```

within the stage. Earlier terms vanish on this prefix, and the old components cost at most $`(1+\lambda)c_e\epsilon M/2`$ by the elementary widths. Nothing in (13) requires a visible product in a replacement lift. For different stages the earlier starting price is won by every later end, so that cross is zero. This also proves the disjointness of the actual supports of these columns between stages. It is important that the **starts** lie on the path.

Within the stage $B$ is a single product. Consequently every interaction is at least $`(1+\epsilon)^{-2}`$ there, and the squared stage masses sum to at least $`1/t`$ for any distribution. One switch from each stage gives equality at $`1/t`$ in the upper direction. A history containing one probe per stage with weight $`(1+\epsilon)^2`$ blocks every next probe on this path. In (3) of the brief one may extend the product $B$ by zero outside its stage. This also bounds that score by $`(1+\epsilon)t`$. All these bounds concern the switches with on-path starts. DESIGN's subsequent disjoint-interval reselection can use other starts. The [fixed-layout metric argument](register.md) explains why one should test that larger class separately. In fact the same $Z$ gives a $`144(1+\epsilon)^2t`$ ceiling for (2) on all siblings of this tree: replace $`l_f`$ by the Hamming distance from the starting mask of $e$ to $`V_f`$ in the lower bound, keeping the upper bound only on diagonals, and use [the four-edge estimate](weights.md).

## A concentrated marking with nonzero mixed differences

Use DESIGN's terminal average at every leaf $V$. Its component with data set $X$ and payload $y$ is

```math
 (1+\lambda)(q_V^0+z_V)+\lambda c_V(X,y).
```

Here $`q_V^0`$ is any old terminal optimizer, $`z_V`$ is the segment sum at the endpoints fixed by the path, and $`c_V`$ is the matched word of DESIGN. Use the old lifts at $`q_V^0`$ and $`q_V^0+c_V(X,y)`$ in $Q,R$. The product model optimizes each of these projections whenever required, since the matched word wins every price on $V$. Keep one lift for each component and take the actual average in the lift. On the positive side use the scaled product and the actual retained payers. For example any tested sum has an old positive component obtained by combining the matched words with the tested word in proportions $`\lambda:1`$ at the same old translation. In particular this includes every demanded translated column with the prescribed lifts. No source or order is set by hand.

Present each scaled segment by an endpoint parameter $`\theta\in[0,1]`$ and two pairs of nonnegative variables summing respectively to $`\theta,1-\theta`$. These are four physical inequalities with free equations. When the price on the segment is positive the multiplier on both members of the first pair is the same positive price in the scaled parameter. For negative price use the second pair and its absolute value. This is an optimal dual allocation at every row, since it gives the exact gap at every feasible point. At a matched leaf the parameter is the mask bit. Split the nonzero sum into $`r_g`$ and $`1-r_g`$, where

```math
 r_g(\{i\},e_j)=\frac14+\frac{1+[i=g]+[i=j]}{6},\qquad
 r_g(X,y)=\frac14\quad\text{on the other components}.
```

The enumeration of data and payload indices starts at one and $`m\ge d`$. This assignment is fixed before all switch choices. The shares are between $`1/4`$ and $`3/4`$. On a changed bit both corresponding physical payments on the enlarged average are at least $`(1+\lambda)M c_e/8\ge1`$ since the current elementary coefficient is one.

The mixed difference at $`(\{i\},e_j),(\{i\},0),(\varnothing,e_j),(\varnothing,0)`$ has respective signs $`+,-,-,+`$. On the first member it is $`(1+[i=g]+[i=j])/6`$. On the other it is its negative. Dividing by that member's positive average slack scales the whole matrix. Each has rank $d$ since its first $d$ columns, up to a scalar, form $`I+(\mathbf1+e_g)\mathbf1^\top`$. At fixed $j$ the first members across different changed bits are also independent: after rescaling they are a subset of the columns of $`I+(\mathbf1+e_j)\mathbf1^\top`$, interpreting $`e_j=0`$ when $`j\gt d`$. Invertibility follows by summing the coordinates of a putative null vector. Nevertheless, after multiplying by their payments each pair cancels in the mixed test.

### Enough changed positions in the actual graph

Use DESIGN's first test with one extra exception. At each fixed end exclude starts of distance less than $`d/512`$ at its current mask. The number excluded is at most

```math
 (d+1)(512\,\mathrm{e})^{d/512}=o(2^{d/32})
```

by the binomial bound. DESIGN's original $`m6^k(a_*+1)^k`$ is also $`o(2^{d/32})`$ since its base-two logarithm is at most $`3d/256+o(d)`$. Thus one may keep the same $`G=\lfloor 2^{d/32}\rfloor`$ indegree bound and the original colors. In particular the suffix is still fixed while applying the count. Excluding these starts does not require coloring by their distance.

Conditionally on DESIGN's argument this gives the same high-probability conclusion, intersecting also with its common-end test. Each first-test switch has at least $`d/512`$ changed positions. Every first member on a changed bit is in $`N'_i`$ for its actual source $i$. Otherwise its unit raw capacity would increase the disjoint exception count $`D_i`$ across this same-color switch. This is a statement about the graph defined by the original full payments, at threshold $`T'=2^{d/128}`$.

Given any such path with its $tm$ switches, take a subset of the $d$ data indices by independent inclusion with probability $`4096k/d`$, below one eventually. Its size is at most $`8192k`$ with probability at least half by Markov. For any one differing set the number $L$ selected has mean at least $`8k`$. Hence

```math
 \Pr(L\lt k)\le 2^k\mathbb E[2^{-L}]\le 2^k\exp(-4k).
```

The union bound over $tm$ loses less than half for large $n$. Fix one successful subset. Mark any $k$ of its changed first members per source. For one stage the starting bit fixes which of the two pairs is charged, so the pool has size at most $`8192k`$ across **all** payloads. Different stages use disjoint physical positions. These are available marks on the actual adaptive switches, even with the independence check just given. DESIGN's interval-hull reselection in Section 4 applies to the same marks, delivering more than $`2^{d/256}`$ per marked edge. The remaining splits keep their original freedom. We do not add loads of the single switches to the reselected loads.

A cap $B$ can keep at most $`8192tk B`$ of these $tmk$ edges. Thus the proposed $`B=o(n/\log^3 n)`$ retains a vanishing fraction of this marking. This avoids fixing the path before constructing special factors, a different situation from [JOINT's prescribed-path transfer](../pr-joint/transfer.md) at `ee30f34b4f48ea8266a663ccea319ed43674c795`. All feasibility claims here use a supplied all-price pair, with the cost charged above. No assumption on the support of its remaining payments was made.

## Removing cancellation before choosing marks

Now return to an arbitrary presentation in DESIGN's lemma. No product structure is needed. For each end $V$ let $`U_\ell^V`$ be the $`d\times m`$ array of normalized mixed differences of position $`\ell`$, with zero for zero average slack. Let $e$ range over the finite list of tested starts at **all stages** at this end, including auxiliary readings in DESIGN Section 3. Use $`Y_{\ell e}=\beta_{e\ell}\bar z_\ell^V`$. Put

```math
 D_\ell^V=(Y_{\ell e} U_\ell^V)_e .
```

Choose $`0\le s_\ell^V\le1`$ to minimize $`\sum_\ell s_\ell^V`$ subject to

```math
            \sum_\ell s_\ell^V D_\ell^V=\sum_\ell D_\ell^V.             \qquad (14)
```

The all-ones vector is feasible and the box is compact. This is a witness selection, with no algorithmic requirement. Multiply the whole slack column at $V$ entrywise by $`s^V`$. Every crossed reading of the resulting table still uses the same nonnegative factors $`\beta_{e\ell},s_\ell^V\bar z_\ell^V`$ with at most $`a_*`$ physical indices. The new readings are subpayments. They need not be full gaps of feasible lift points. Keep the original columns for feasibility, orders, demands and the graph.

No nonzero **nonnegative combination** of retained $`D_\ell^V`$ vanishes. Otherwise subtract a small positive multiple of its coefficient vector in (14). This preserves the constraints and lowers the objective. Equivalently there is a linear functional positive on every retained array, by separating zero from their finite convex hull when nonempty. In the product example every pair of added arrays sums to zero, even as an array over all starts, and all their positions disappear at every minimum.

Let $`\widehat Y_{\ell e}=s_\ell^V Y_{\ell e}`$. By (14) the exact identity from DESIGN still holds,

```math
 \sum_\ell\widehat Y_{\ell e} U_\ell^V
    =-\lambda(A-V_h)\alpha_p^\top ,
```

for its start mask $A$ at step $p$, where $`\alpha_p`$ contains the cumulative weights on current payloads and $`\alpha_{p,p}=1`$. At any of the nonexceptional first-test switches the current $p$ columns of $`U_\ell^V`$ on positions with $`\widehat Y_{\ell e}\ge1`$ have rank **greater than** $k$. Otherwise a basis on at most $k$ positions approximates $`A-V_h`$ in maximum norm to error at most $`a_*N/\lambda\lt1/4`$, using $`|U_{\ell,ip}^V|\le N`$ for the number $N$ of averaged components. This contradicts the same exception test. Every such position belongs to the original $`N'_i`$ since $`Y_{\ell e}\ge\widehat Y_{\ell e}`$. One may re-mark any $k$ independent ones and reapply the interval selection using original capacities. Stage separation survives by support containment. On the common-end columns any deletion of $k$ positions still preserves independence by the original triangular mixed identity, now with (14). No colors or end choices have changed.

A stronger **single-switch** option minimizes the same sum with only the current $p$ column of the displayed identity as constraint. The retained current mixed vectors themselves then lie in an open halfspace, with rank greater than $k$ already on unit positions. This helps when choosing graph edges independently for each source. Those pointwise choices need not give a single column across rows for (2). The common version (14) has that compatibility but only gives the separating functional on the stacked arrays.

Thus the bad marking does not obstruct optimizing all marks. It also explains why testing the rank of individual mixed arrays before checking their combined contribution can be misleading. Neither operation bounds the number of payloads that can still require the same surviving position. This is the missing implication for the degree cap. The unrestricted decision remains open.

[Exact checks](marks.py) use small component arrays to test the split, the mixed differences, cancellation and the on-path box product. They do not test an asymptotic path probability or supply a cheap starting pair. Geometry, sampling, the application of DESIGN and (14) are hand proofs. The proof of (13) uses the [metric averaging](Energy.lean) only for the extra all-sibling estimate. No independent review or priority claim.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-energy
python3 -B "$d/marks.py"
node graph/github_math.cjs "$d/marks.md"
```
