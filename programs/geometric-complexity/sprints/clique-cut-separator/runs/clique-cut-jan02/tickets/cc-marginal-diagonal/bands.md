# A cut test for a low rank completion with several diagonal scales

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · author candidate on the [signed grid](../../../../MODEL.md#the-registered-test). Use the unnormalized notation and the necessary inequalities from [the product proof](prefix.md#a-conditional-two-moment-inequality) at `1d438a85de3bac4dca4797f5842d0858dc4775db`. For disjoint sets $H,T$ write

```math
         B_H(T)=2D_H(T)-P(T),\qquad
            D_H(T)=\sum_{i\in T}(p_i-z(i,H)).
```

On genuine arrays $`3F(H)\ge B_H(T)`$ for all such sets. It suffices to check a small collection of these inequalities together with ordinary cut readings. There is no measure or diagonal input.

**Claim.** Fix integers $h,b\ge1$. Include every genuine array for which the distinct pairs have a real symmetric completion of rank at most $h$, with **positive** diagonal entries occupying at most $b$ dyadic bins $`[2^j,2^{j+1})`$ for integer $j$. Any numbers of zero or negative diagonal scales are allowed. The bins are in original unnormalized units, with arbitrary separations. Exclude every forbidden name. For $`k=3r`$ and field width $W$ the lift size, bit lengths and deterministic generation cost are at most

```math
                         \mathrm{poly}(k,W)\,(k+1)^{\mathrm{poly}(h+b)} .        \qquad (1)
```

This includes arbitrary sums of $h$ nonnegative outer products when the squared row lengths meet the bin cap. The rank promise itself needs neither a positive semidefinite completion nor sign restrictions on factors. The completeness premise can be weakened to the observable bin check below. The main restriction is the number of scales.

## Getting a matrix and the uncertain labels

Reject any negative pair and accept zero. Use the [disjoint off-diagonal pivots](../cc-marginal-exchange/span.md#supplying-the-space-without-the-diagonal) at `63d018f987a269c5c91eaf36670ec80cd3d303cc`. Each pivot uses a nonzero off-diagonal entry, then retires both indices on both sides. If more than $h$ pivots are needed, reject this branch. With $t$ pivots denote the disjoint row and column lists by $I,J$. On all other labels use the rational matrix

```math
                  M=z_{\cdot,J}(z_{I,J})^{-1}z_{I,\cdot}
```

interpreted as zero for $t=0$. Its off-diagonal entries are the original pairs, so it is symmetric. Its rank is at most $h$. On the promise, ordinary elimination on the unknown completion leaves a diagonal difference of rank at most $h-t$ on these labels. Thus at most $h-t$ of its diagonal entries can differ from those of $M$. Keep all choices of up to $h-t$ exceptional labels for which deleting them leaves at most $b$ positive bins in $M$. Require at least one such choice. This is the sole additional observable scale check. For every choice, try every assignment of the exceptional labels and $`I\cup J`$ to the cut or its complement, and always use the original singleton and pair readings.

Every trial below only adds necessary inequalities for genuine arrays. All of them must pass. For the exclusion proof follow a negative global minimizer $S$ of smallest size. One assignment above agrees with it. For any label define its cost of deletion if selected, or of addition if omitted, by

```math
 a_i=p_i-z(i,S\setminus\{i\})\gt0\quad(i\in S),\qquad
 b_i=z(i,S)-p_i\ge0\quad(i\notin S).
```

Fix the already assigned selected set $H_0$. Restrict $M$ to the yet unassigned labels. Write $`w=M\mathbf1_{S\setminus H_0}`$, $`l_i=p_i-z(i,H_0)-w_i`$ and $`D_i=M_{ii}`$. On selected sites $`a_i=l_i+D_i`$, on omitted sites $`b_i=-l_i`$. Try all patterns of the two strict signs $`l_i\gt0`$, $`l_i+D_i\gt0`$ in the column space of $M$, using the finite prescription below. Positive first sign forces selection and nonpositive second sign forces omission. Drop inconsistent patterns. All remaining uncertain sites have

```math
                  D_i\gt0,\qquad 0\lt a_i\le D_i
             \quad\text{or}\quad 0\le b_i\lt D_i .                  \qquad (2)
```

In a bin $`[\lambda,2\lambda)`$ join uncertain sites when $`z_{ij}\gt4\lambda`$. Each connected component has one common decision. Indeed exchanging a selected $i$ with an omitted $j$ costs $`a_i+b_j-z_{ij}\ge0`$. At most $h$ components per bin contain an edge of weight greater than $`4(h+1)\lambda`$. Otherwise take one such ordered edge per component from $h+1$ of them. The submatrix on first endpoints against second endpoints is strictly diagonally dominant, hence nonsingular by using a largest absolute coordinate of a proposed null vector. Enumerate the common decision for these components and remove them. In the remaining pool all pairs within each bin satisfy

```math
                            z_{ij}\le4(h+1)\lambda .               \qquad (3)
```

## Pricing a hidden union inequality

At any visited node let $H$ be the already selected set, $L$ the remaining pool and $M$ its restricted completion. Check $`F(H)\ge0`$. The following deterministic list of $`(k+1)^{O(h)}`$ subsets of $L$ allows checking $`3F(H)\ge B_H`$ there. Passing implies, **for all** $`T\subseteq L`$,

```math
                   B_H(T)\le 3F(H)+h D_{\max}/8,                 \qquad (4)
```

where $`D_{\max}=\max_{i\in L}D_i`$, or zero for an empty pool.

For the indicator $x$ of $T$ the score is $`c^\top x-x^\top M x/2`$ with $`c_i=2d_i(H)+D_i/2`$. Let $R$ be a row basis matrix for $M$ with $s\le h$ rows. Consider the image of the unit cube under

```math
              x\longmapsto (Rx,c^\top x).
```

A fiber of the first coordinate fixes $Mx$ and therefore the quadratic term, even for an indefinite matrix. If $`|L|\le s`$, list all subsets. Otherwise give each $`c_i`$ an additional $`\epsilon^i`$ for distinct positive indices $i$, using a formal positive infinitesimal. For every $s$ independent columns of $R$ find the linear function on the first coordinate matching their perturbed heights. Set each other bit to one precisely when its perturbed height is above the function there. List all binary settings on the $s$ chosen columns. All comparisons use the first nonzero coefficient in increasing powers of $\epsilon$. The exponent of the tested column is distinct from those of the basis, so there is no tie.

Here is why this suffices. For sufficiently small positive $\epsilon$ all signs stabilize simultaneously. The perturbed image has dimension $s+1$. At the top of the fiber of $Rx$ there is an incident upper facet with positive last normal component. Otherwise a small upward step satisfies every facet inequality. The image is the sum of its generating segments. Maximizing a linear functional fixes each segment at the endpoint of the given sign except for perpendicular segments. These free columns span the facet directions, hence some $s$ of their projections are independent. The perturbation precludes further ties. Thus a fractional point with the same $Rx$ and at least the perturbed height of $x$ is represented by one of the listed faces. By taking the limit, one such point $y$ has at least the original height. Only those $s$ entries can be fractional. This argument also covers $s=0$.

Taking independent endpoint choices on the face with means $`y_i`$ decreases the expected score from its value at $y$ by exactly $`\sum_i D_i y_i(1-y_i)/2\le hD_{\max}/8`$. At least one listed setting attains this estimate. There is no paid randomness, and the test never has to know $x$, its projection or the probabilities. This proves (4).
## Paying for high scores

At a node on the correct path write $`U=S\setminus H`$. If $U$ is empty, the ordinary check fails. Otherwise try every candidate largest selected diagonal on the remaining pool, discarding all sites above it as omitted. Perform (4) after this restriction. Use the constants

```math
          C=8(h+1)^2,\quad J=C(2b+h+4),\quad
                             K=8(h+1)J^2.
```

Try every bin $`[\lambda,2\lambda)`$ and positive selected count $n$ there. For the proof take a bin maximizing $`n\lambda`$ among all remaining bins, with the corresponding true count. Then

```math
        A=\sum_{i\in U} a_i\le2bn\lambda,\qquad
                             D_{\max}\le2n\lambda .                \qquad (5)
```

For $n\le K$ try every subset of size $n$ in this bin as selected and mark the rest omitted. This finishes that bin. Otherwise consider in it the high scores

```math
                            d_i(H)\ge n\lambda/C.                 \qquad (6)
```

Claim that **fewer than $J$ high scores can be omitted** on the correct path if the checks passed. If $V$ consists of $J$ such omitted sites, write $`B=\sum_{j\in V}b_j`$, $`Z=z(U,V)`$. Then $`Z=D_H(V)+B\ge Jn\lambda/C`$, $`B\le2J\lambda`$ and $`P(V)\le2(h+1)J^2\lambda`$ by (3). The calculation of [the first omission](prefix.md#why-a-violation-cannot-escape) gives

```math
    B_H(U\cup V)-3F(H)
       = Z-A-2B-P(V)-3F(S)\gt hD_{\max}/8 .                      \qquad (7)
```

Indeed $`4J+2(h+1)J^2\le K\lt n`$, so after (5) and subtraction of those costs the surplus exceeds $`(h+3)n\lambda`$. This contradicts (4). In this large step try fewer than $J$ omissions among the high scores, setting all other high scores to selected. Leave the low scores in the pool. Only the decisions in the chosen bin are made in this step. A child expends one step even if there are no high scores.

### A rank bound on the depth

In one bin there cannot be $h+1$ large steps on the correct path. Suppose there were, and let $`U_i`$ be the selected labels of that bin still in the pool just before large step $i$, with size $`n_i`$. These sets are nested. Every selected site $v$ remaining after step $i$ in this bin satisfies

```math
            \sum_{u\in U_i\setminus\{v\}}z_{vu}
                 \le d_v(H)\lt n_i\lambda/C .
```

The first inequality follows from its strictly positive deletion cost and nonnegative pairs. Choose one representative of each set **in reverse order**. For each already chosen later representative, fewer than $`2h n_i/C`$ other sites in $`U_i`$ have interaction greater than $`\lambda/(2h)`$ with it. Excluding these and the later representatives themselves rules out at most $`2h^2 n_i/C+h\lt n_i`$ sites. We obtain $h+1$ distinct representatives with diagonal at least $\lambda$ and each off-diagonal entry at most $`\lambda/(2h)`$. This again gives a strictly diagonally dominant submatrix, contradicting the rank bound. The calculation works unchanged if some consecutive selected sets are equal.

Truncate after $`b(h+1)`$ steps, checking $F(H)$ also at every leaf. In a passing trial with a negative minimizer, there would always be a correct next child while any selected sites remain. Every bin has at most $h$ large steps and at most one small step. At maximum depth a correct path has exhausted the selected sites, since a nonempty pool of selected labels still allows a step and would exceed one of these bounds. This proves exclusion. Even wrongly guessed nodes impose only genuine inequalities, so no choices are needed from a witness in the lift.

## Precision and physical cost

Here are details for the sign enumeration. Use coordinates from a column basis of the restricted matrix, so all the sign expressions are affine in at most $h$ real parameters. Take a common positive integer denominator for the singletons and matrix. On the true word, a strictly positive expression is at least its reciprocal. Use that gap for the positive closed half space and use the nonpositive half space for the other sign. Bound each parameter in absolute value by the sum over columns of the absolute values of that parameter in the column basis. This finite box contains every binary sum. Enumerate intersections of independent boundary lists of full parameter dimension from the box and all these half spaces. Evaluate both signs there, skipping any points falling in a gap. Every true pattern has a nonempty bounded polytope and hence a vertex among the intersections. In dimension zero test the unique pattern directly. This takes $`(k+1)^{O(h)}`$ operations. No real diagonal has to be approximated.

All input submatrices for the pivots are integral with $W$-bit entries. Their minors have bit lengths $`O(k(W+\log k))`$ by determinant expansion. Computing the completion by these minors, testing signs, computing its positive dyadic bins by integer shifts and comparisons, clearing denominators, and the bounded number of further row solves and determinant tests at each stage all take polynomial bit lengths. Each node recomputes its scores from the original pairs and its chosen set $H$. The infinitesimal comparisons only take signs of rational coefficients. The signs in (1) of [the product proof](prefix.md#a-conditional-two-moment-inequality) use the unrounded grid values.

With at most $k$ bins and rank at most $k$, cap the given parameters there. Each node has at most $`(k+1)^{O(K+J+1)}`$ children, including all guesses of bin, diagonal cutoff and selected count. The initial choices cost $`(k+1)^{O(h+hb)}`$ including sign enumeration and component decisions. Testing (4) at every node for every diagonal cutoff adds a factor $`(k+1)^{O(h+1)}`$. Bounded loops and selection by integer comparisons can be padded to these counts. Unroll with $G$ two-input AND gates, using NOT and copies by equation. An AND costs four inequalities $`0\le u\le x`$, $`u\le y`$, $`u\ge x+y-1`$. Include the input cube and require the accepting output by equation. The **physical cost is $`2N+4G`$**, with $G$ and the generator satisfying (1) by polynomial overhead for bounded bit operations. In particular there is only one lift, with no discrete auxiliary choice.

All signed names are decoded before testing. Ties remain included on the promised genuine family, every negative entry and every strict negative cut are excluded and the gap remains free. All readings are taken on the actual array with the same common winner. The argument applies independently of how a designer might use a positive shift. No universal price lower bound follows.
## Checks and comparison

[Bands.lean](Bands.lean) checks (7), the numerical surplus implication, the one-bit rounding bound, the finite union step in choosing a representative and nonsingularity of the representative matrix. Together with [Prefix.lean](Prefix.lean), Lean 4.19 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The depth argument, generation of lists, existence of a correct path and the physical price are hand proofs.

[bands.py](bands.py) compares all 32,768 subsets across 32 ten-label projections. It includes indefinite completions with positive diagonal, positive semidefinite completions, generic integer scores and exact dependencies in the height. The upper lists missed the unconstrained maximum in three tied indefinite tests, all within (4). Thus the argument should retain its error allowance. These are algebraic tests of the subset lemma with arbitrary residual linear scores. A separate count example makes three successive large steps in one bin by giving three all-ones blocks geometrically different multiplicities. The test handles these multiplicities symbolically and concerns the rank argument only.

For the two-product control, sum the positive example in [prefix.py](prefix.py) and its reversal, scaling the reversal by one or $`2^{201}`$. Both are genuine by the separate decompositions. All 27 factors in the first list are in the reverse order to the second, with a factor spread above $`2^{257}`$ in each. In either case two observed pivots recover the full remaining square on 23 labels. The positive diagonal occupies two bins, so the proof includes both. The score checks and witnesses are exact rational calculations. No exponentially large lift was instantiated.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-diagonal
python3 -B "$D/bands.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Bands.lean")
```

The segment representation and small facet counts in fixed dimension are classical. See [Fukuda, Zonotopes, pp. 1–2](https://www.cs.mcgill.ca/~fukuda/760B/handouts/expoly3.pdf#page=1). The new application proposed here is to pay for the hidden conditional union inequality with a one-sided error and absorb it using (5)–(7). Compare [the earlier exchange argument](../cc-marginal-exchange/result.md) at `63d018f987a269c5c91eaf36670ec80cd3d303cc`. Here no invariant summand or template for any mask is required. A limitation of this implementation is the cost per occupied bin. A bound on rank by itself gives no similar bound on the number of bins. Priority and independent review remain open.
