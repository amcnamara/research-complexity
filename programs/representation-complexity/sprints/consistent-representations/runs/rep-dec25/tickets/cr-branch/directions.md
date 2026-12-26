# When growing bonds still give polynomially many squares and edges

TIMING · `rep-dec25/cr-branch` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate extension

The dimension of the exact message vector need not be constant. The same measure of the set of reachable messages controls two costs in the [branching construction](branch.md) at `b1f6802aa2719e2b7f62adfcf693e49af95a8e5a`. It bounds how many rounded directions have to be distinguished and how many polynomial functions of the exact messages must be stored. It can be small even at unbounded matrix rank on **every** possible balanced tree cut.

## Source condition

Use the nonnegative bilinear tree after balancing, of depth $D$, with one exact vector $`g_v`$ of dimension at most $R$ per node and a scalar output. Use $`M=8m\,16^D R`$, where $m$ is the original vertex count, and $`K=2^{D+1}`$ from [the local certificate](branch.md#a-local-certificate). Write $`\nu(g)=g/\sum_i g_i`$ on nonzero vectors and $`\nu(0)=0`$. The points $`\nu(g_v(x))`$ obtained from all subtree inputs are the reachable directions.

Assume the positive values of **each coordinate** of the reachable directions at **each node** are covered by at most $J$ intervals of the form $`[a,2a]`$ with positive $a$. The intervals may vary, with arbitrary gaps. Take $`J\ge1`$. Set

```math
q=64M,\qquad L=q(n+1),\qquad U=\max\{K,R(3q+1)JL\}.
```

Let $`H=1+\max_v H_v(U)`$, where $`H_v(k)`$ is the rank of the matrix evaluating all **homogeneous** monomials of degree $k$ on the nonzero reachable directions at $v$. This is a Hilbert function of the finite set of lines. For positive degrees, using the unnormalized messages including zeros gives the same rank. For degree zero retain the constant one. For positive degrees up to $U$, the ranks are at most $`H_v(U)`$ since one can multiply by a power of the coordinate sum, equal to one on the nonzero directions.

**Bound.** There is an exact compatible real list with $`O(nR^3(D+1))`$ amplitudes, and total explicit edges at most

```math
O\big(nR^3(D+1)(n^2 W^6+1)\big),\qquad W=(K+1)H^2 . \qquad (1)
```

In particular $`R,J,H`$ polynomial and depth logarithmic suffice. This uses no bound on the total scale of a message. The proof uses only exact source data. There is no choice of target amplitudes in the definition of $H$.

## Rounding only the direction

The path calculation [Removing the scales](../cr-words/ratios.md#removing-the-scales) at `b91e72474e4c8dfb1060825737bfb8e1b9565790` factors scalars off two rounded messages. Here only the upward direction is needed. It is important to select **reachable** representatives. Arbitrarily rounding coordinates could move the state outside the sets used in the rank test.

Write $`\lambda=1+1/(4M)=1+16/q`$. Say vectors are close if each coordinate of either is at most $`\lambda`$ times its counterpart. This requires identical support. At a leaf store the direction of the exact table entry as label $t$ and take the removed sum as local multiplier $`\beta`$, using one for zero.

At an internal node apply the following finite rule on all pairs of child labels $a,b$.

1. Form $`s=T(a,b)`$, $`d=\nu(s)`$. The candidate directions are reachable. Indeed each nonzero child label is proportional to an actual message, the two child inputs can be chosen independently, and the update is bilinear. The same conclusion holds at zero.
2. Select a maximal subset of the candidates such that no two are close. Greedy selection suffices. For each pair choose a selected label $t$ close to its $d$ by a fixed tie rule. Take $`\beta=\lambda\sum_i s_i`$ if that sum is positive and one if it vanishes. Then

```math
s\le \beta t\le\lambda^2 s\le(1+1/M)s.
```

Let $`C_v`$ be the product of the local multipliers up to and including $v$ in its subtree. The conceptual rounded message $`f_v=C_v t_v`$ satisfies [the original enclosure](branch.md#a-local-certificate) (2) since the child scale factors cancel. There is no need to store $`C_v`$ as a label. On a fixed pair of labels, use the transformed update $`T/\beta`$ on exact scaled vectors $`\bar g_v=g_v/C_v`$. The ratios for the local square list are $`\bar g_{vi}/t_{vi}`$, with one for zero denominators. The row weights are $`T_{ijk}a_j b_k/(\beta t_i)`$ at positive coordinates. Therefore every coefficient in the local correction is fixed by the label pair. This verifies the full mixed-product rule, including the deterministic offset in (4) of the original argument.

## Why the labels are few

At any one node a set of pairwise non-close directions has size at most $H$. Separate zero first. On every coordinate include the following thresholds for each covering interval $`[a,2a]`$,

```math
a/2,\qquad a j/q\quad(q\le j\le3q,\ j\text{ integral}).
```

There are at most $`R(3q+1)J`$ coordinate-threshold pairs. If two non-close directions have entries $`x\lt y`$ with $`y\gt(1+16/q)x`$, some threshold $t$ satisfies

```math
(1+1/q)x\le t,\qquad (1+1/q)t\le y .
```

For $`x=0`$ use half the left endpoint of an interval containing $y$. Otherwise take an interval containing $x$ and round $`(1+2/q)x`$ up on its mesh $`a/q`$. The result is at most $`(1+3/q)x`$ and stays in the displayed threshold list.

For each nonzero selected direction $b$ build a single monomial times a positive constant. At each coordinate-threshold pair $`(i,t)`$ use factor $`X_i^L`$ if $`b_i\ge t`$ and $`t^L`$ otherwise. Multiply the factors. Its degree is at most $U$, so multiply by a power of $`\sum_i X_i`$ to reach homogeneous degree $U$ without changing the evaluations. Evaluate the columns so constructed at all nonzero selected directions $a$. Divide each row by the common positive factor

```math
\prod_{(i,t)}\max(a_i,t)^L.
```

Every diagonal entry is one and every normalized factor lies in $`[0,1]`$. Off the diagonal at least one factor is at most $`(1+1/q)^{-L}\le2^{-n-1}`$ by the separating threshold and the binomial theorem. The matrix has at most $`2^n`$ rows and is strictly diagonally dominant. Its columns are independent, as also follows by testing a kernel vector at a largest absolute entry. Hence at most $`H_v(U)`$ nonzero directions have been selected. Zero uses at most one more label. The leaves, which were kept exact, have at most two labels and if two then $`H\ge2`$.

The bound uses occupied intervals and the finite evaluation rank. For related covering results, [Y. Zhang and Kileel, Theorem 2.6](https://arxiv.org/pdf/2311.05116#page=6) treat bounded regular sets with additive resolution. Here coordinatewise relative resolution and exact zeros are needed. No geometric regularity bound is assumed or invoked.

## A basis on the same tree

Fix a node and a degree $`1\le k\le K`$. Each homogeneous polynomial of degree $k$ evaluated at $`\bar g_v`$ equals its value at $`g_v`$ divided by the same scalar $`C_v^k`$ at that input. Thus the space of these functions has dimension at most $`H_v(k)`$. Choose a homogeneous polynomial basis on the actual messages at each such degree, and include one constant. Even if two identical exact messages receive different scales, every relation at the given degree survives division. Sum the dimensions over degrees to get at most $`(K+1)H`$.

At the gate level, store each such basis element of the scaled message multiplied by its label indicator and by $`\sqrt{C_v}`$. This uses at most $W$ entries. On a fixed pair of labels, substituting $`T/\beta`$ into a homogeneous parent feature of degree $k$ gives a polynomial homogeneous of degree $k$ **in each child separately**. Expand in the two child bases. The expansion on unscaled exact vectors holds on the whole Cartesian product of child inputs, and the common scalings at that degree preserve it. Multiply the coefficients by $`\sqrt\beta`$ for the new gate, since $`C_v=\beta C_L C_{R'}`$. Summing over consistent label pairs gives the stored quantity. Leaves use singleton tables.

Each local amplitude in [the original certificate](branch.md#the-single-shared-witness) has degree at most $K$ in each child separately. Decompose by the degree in each before expanding. At and above the selected location use the same local square-root multipliers, including on sibling indicators. This produces the global $`\sqrt{C_{\rm root}}`$ exactly once. The terminal factor left to apply is $`\sqrt{t_{\rm root}/2}`$ because $`Q=C_{\rm root}t_{\rm root}`$. The scalar root ratio is likewise recovered from the scaled vector and the root label. Thus the list is still one exact witness with the claimed cost (1).

### Obtaining the ranks without enumerating assignments

At any given degree $k$ use row features $`g^{\otimes k}`$. Repeated entries have the same span dimension as the homogeneous monomials, and the Gram entry is $`(g^\top g')^k`$ by expansion. For $`k=0`$ take the constant feature. Starting at the leaves, keep an independent spanning set of **actual rows** at each node. At the next node it suffices to apply $T$ to the selected child pairs and test their Gram matrix. Indeed the parent tensor power is a fixed linear image of the two child powers tensored together, by multilinearity, and every selected pair is realizable. Gram elimination gives the next basis.

This works at $`k=U`$ for the rank test and at all degrees through $K$ for the compiler. Use as polynomial functions the inner products with the selected row features. The sampled square Gram matrix on independent features is invertible. Evaluating at the two child sample sets and solving in the two Gram matrices expands a function of given bidegree. For an inhomogeneous local polynomial, evaluate it on independently rescaled children, keeping the labels and local coefficients fixed, and interpolate the two scalar variables to separate bidegrees. The expansion is valid even though a rescaled sample need not itself be reachable. It is the polynomial with fixed coefficients that is evaluated there. These are structural constructions over the reals. The interval cover is needed to **bound** the number of greedy representatives. One can run greedy selection from the child pairs without knowing the intervals.

## Larger families and tests of the hypotheses

**Low-dimensional parametrizations.** Suppose at each node all nonzero exact vectors belong, up to arbitrary positive scaling, to a union of $a$ polynomial images, each of degree at most $b$ on $k$ real parameters. Restrict any homogeneous polynomial of degree $U$ to those images. Counting monomials in the parameters gives

```math
H\le 1+a\binom{k+bU}{k}.
```

Positive row rescalings multiply homogeneous evaluations at degree $U$ by a common nonzero factor per row and preserve rank. Fixed $k$ with polynomial $`a,b,R,J`$ at logarithmic depth therefore suffices.

* One source criterion is real rank at most $s$ on each individual hidden leg of each local tensor against its remaining indices. A balanced cluster has at most two exposed edges. For each exposed edge, fix all other exterior labels. The slice is in the column span of that leg's flattening at its interior endpoint, by contracting the other indices. This is true also for two edges at the same endpoint. In bases extending both spans the coefficients outside either span vanish. Thus a two-boundary message lies in a fixed space of dimension at most $`s^2`$. This gives $`k=s^2`$ with linear maps. The criterion uses nonnegative source updates throughout, even if the bases require negative coefficients.
* For a growing-bond example take $`T(i,j,k)=(i+j-k)^2`$ with indices from zero through $`r-1`$. Any single-leg flattening has real rank at most three. Take bounded-rank root and Boolean leaf tables, for example a root matrix $`1+(i-j)^2`$ and leaf entries $`1+ix`$. At $`j=0`$ in the trivalent tensor one gets the diagonal-zero matrix $`(i-k)^2`$. Covering its support by rectangles requires at least $`\log_2 r`$ rectangles. Two rows with the same memberships would have the same union of columns despite their different zero positions. Hence the corresponding nonnegative leg rank is unbounded. Polynomially growing $r$ still works in (1) because the logarithmic range is polynomial. This argument concerns the given local tensors.
* Even **ordinary** ranks can grow. For the first $n$ primes $`p_i`$ and $`r=n`$ take the law $`\sum_{j=0}^{r-1}(\prod_i p_i^{x_i})^j`$ on a balanced tree. Use singleton powers, coordinatewise multiplication at every merge and a root dot product. The nonroot vectors are $`(1,t,\ldots,t^{r-1})`$ for subset products $t$, so $`k=1`$ and $`b=r-1`$ suffice. On any split with each side having at least $`\log_2 r`$ bits the table is the product of two Vandermonde matrices with inner dimension $r$ and full column ranks before transposition. Every binary tree contains such a split for large $n$. Every exact scalar tree network therefore needs a bond at least $r$ on some edge by the cut expansion. In contrast the criterion above gives polynomial size. The example itself also has $r$ direct product squares. It tests strict enlargement of the source class, without claiming an optimal conversion for this example. The first $n$ primes are at most $`4^n`$ by the [squarefree count](../cr-build/lift.md#why-one-square-can-be-expensive-here) at `920affd4871ad26e48b977431fb8a757bc85bc3e`.

**Arbitrary gaps between scales.** For the hypothesis of [the first bound](branch.md), each nonzero direction coordinate is at least $`2^{-mB}/(Rr^m)`$, giving polynomial $J$ for polynomial log range and polynomial bond. More generally, after the permitted local normalizations suppose each original positive entry is in one of $b$ common intervals $`[a_j,2^B a_j]`$ with arbitrary centers. The largest positive summand of each contraction is within a factor $`2^{mB}`$ of a product of centers of total degree at most $m$. The whole entry is between that largest term and $`r^m`$ times it. The denominator of a direction is a sum of at most $R$ such entries. Thus the direction coordinate is within a factor $`R r^m 2^{mB}`$ in either direction of a product of centers with exponents between $`-m`$ and $m$. We can take

```math
J=O\left((2m+1)^b (1+mB+m\log_2 r+\log_2 R)\right).
```

At fixed $b$ and polynomial $B$ this allows arbitrarily large gaps without increasing the bound. This extends the [fixed-menu path argument](../cr-words/ratios.md#counting-directions-without-a-magnitude-bound) at `b91e72474e4c8dfb1060825737bfb8e1b9565790` to intervals and joins. No finite-bit endpoint convention is used.

**Why a scale condition occurs.** Use the same control as the [path comparison](../cr-words/ratios.md#a-failure-even-with-every-transition-positive), now with componentwise product joins. On a subtree with $s$ bits the two entries are one and $`16^{-\sum_{i=0}^{s-1}2^i x_i}`$. The smaller normalized coordinates differ by factors at least eight between distinct exponents, so the $`2^s`$ directions are pairwise non-close. At any subtree using distinct powers of two the same argument holds. Starting at the leaves the greedy rule retains every one by induction. This defeats the label count even with only two coordinates. The sum of these two products has two immediate compatible squares. The obstruction concerns the compilation rule alone.

## Checks

[Lean](Packing.lean) checks the separated product estimate, the cardinality inequality given normalized factors, separation and a basis factorization, and the scalar enclosure step. At trust zero the three axiom reports list `propext`, `Classical.choice` and `Quot.sound`. The threshold construction, homogeneity argument, tree realization and asymptotic bounds are hand proofs.

[Python](directions.py) uses [branch.py](branch.py). On six bits it checks 64 exact reconstructions with 32 zeros, 64 distinct accumulated scales and at most two direction labels per join. On 64 power vectors it recovers homogeneous ranks 1, 5, 9 and 17 at degrees 0, 1, 2 and 4 both recursively and directly, and checks interpolation at all the points. It tests both directions of separation on 23 selected centers, retains 64 separated directions in the two-coordinate control and checks matching sizes and exposed bonds on 84 trees up to 511 leaves. These are finite checks. Priority and independent review remain open.

```sh
python3 -B "$T/directions.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Packing.lean")
node graph/github_math.cjs "$T/directions.md"
```
