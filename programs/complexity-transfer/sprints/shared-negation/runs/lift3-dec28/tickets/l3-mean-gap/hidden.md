# One hidden failure forces linear complemented input support

**PRODUCT · circuit · candidate under the three Lift2 lower premises.** [The approximation (14)](../l3-linear-data/reads.md) fails at **every** diverging width. One pair of laws works against all classifiers of a prescribed fixed polynomial size, including classifiers chosen after seeing the laws and prices. It even forces the classifier to spend a constant fraction of the **actual** price vector of these laws. The total price is logarithmic, so this does not refute [the weaker mean inequality (9)](../l3-linear-data/laws.md). Both tests are taken at the completed parent `b951727a038e543f3121502ad23d4a5438f932ac`.

## Statement

Use the [brief](../../../../SPRINT.md) and [fixed ordered split family](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Fix the labelled graph, requests, split link trees, matching and first-core singleton charge before any circuit. Let $`P=16v`$, $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. The positive side $U$ includes every superset of a coherent binary edge row. The negative side $V$ includes every subset of a common two-entry edge table word satisfying the charge equations. These are the two full closures, with other answers free. Require exact decisions. Count each physical binary AND, binary OR and unary NOT once including input complements and shared producers. Wires, depth, inputs, constants and fan-out are free. Put $`Z=\{F_-=0,F_+=1\}`$ for the [reviewed regional pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c`. The inputs here are the raw ports.

Fix any real $`a\ge4`$, taking $`a=4`$ for (14) and $`a=8`$ for the full cap. For all sufficiently large orders there are laws $`\mu,\nu`$ on $`U\cap Z,V\cap Z`$ respectively. Define

```math
 \begin{aligned}
 t&=\max_{B\text{ positive of size at most }P^{a+1}}
        (\mathbb E_\mu B-\mathbb E_\nu B),\\[0pt]
 d_j&=\mathbb E_\nu x_j-\mathbb E_\mu x_j,\quad
 c_j=t+d_j,\quad
 \Delta=\sum_j d_j .
 \end{aligned}
```

With $`d(S),c(S)`$ denoting sums, these laws satisfy

```math
 \begin{aligned}
 0\le t&\le P^{-2},\qquad
 \Delta=\Theta(\ell),\qquad
 0\le c_j\le O(\ell/P),\\[0pt]
 \mathbb E_\mu F-\mathbb E_\nu F
 &\le d(S)/w+o(1)\le c(S)/w+o(1),
 \qquad w=\lfloor c_*\ell\rfloor . \qquad (5)
 \end{aligned}
```

Here $`c_*\gt0`$ depends only on the fixed exponent and family. The last line holds simultaneously for **all** size at most $`P^a`$ AND/OR circuits with arbitrary positive raw inputs and the complements of any set $S$ of raw inputs. The $`|S|`$ physical NOTs are included. There are no syntactic restrictions on sharing or depth. In fact the proof can allow a separate $`P^a`$ binary budget in addition to the raw NOTs. Conditioning on random circuit choices gives the same bound with expected expenditure.

Consequently any fixed positive advantage needs $`c(S)=\Omega(\ell)`$ and $`|S|=\Omega(P)`$. The normalized price $`c_j/(\Delta+Pt)`$ has maximum $`O(1/P)`$. Either this weighting or uniform weights make every classifier spending $`o(1)`$ mass have error sum at least $`1-o(1)`$. This applies to $`1/(2W)`$ for any $W$ tending to infinity and in particular rules out error sum $`1/128`$. It separates the one-varying-piece guarantee from the simultaneous case. The auxiliary error is a distributional test only.

## A single connected installation

Use **all** $`n=\Theta(P)`$ owners at once as one connected socket graph. This is the scale $`T=n`$ of [the direct map and packing](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. Retain every cycle and internal link with all $`q=2^{32784}`$ labels. There is one freely variable tuple permission per socket tuple in this linear installation. The decision $f$ is feasibility of binary coefficients supported on these tuples, with matching label marginals on every edge and unit total at one reserved socket. Thus every socket has odd total by connectivity.

Use [the long core path](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) at `570dc500ef509dfb9874f879449eeaba8e9ff428` with just the mark of this one anchor. The path needs no padding margin. Start the small connected set at the mark alone. The cubic core expansion gives a linear path avoiding it by the same depth first search, and a shortest connection with an arm of linear length suffices. Force one at its far end, equality along the path and through the mark to the anchor request, then equality to the selected unit tree at the anchor. Unused incidences are zero. Each logical permission enables a distinct nonzero port in addition to the fixed zero choice. All other physical ports are pinned. The parity trees give exactly the matching equations. A solution supplies a coherent row. On failure the inconsistent physical affine system gives equal edge slopes by summing a contradiction, then offsets on a spanning tree adjust the right sides to the **original** charge. This supplies a common covering table. A missing interior equality outside any queried region allows ones up to that point and zeros beyond it. Conversely a source response internal to one region would have to traverse the entire path. Hence every assignment belongs to $Z$, as in the core proof.

Inside this **same** installation use a packing at $`T=\lceil C_0\ell\rceil`$. Keep $`m=\Theta(P/\ell)`$ disjoint induced owner sets. Give each its direct predicate on the retained internal socket edges. At its sockets allow only tuples padded with label zero on every outgoing edge. At all other sockets permit just the all-zero tuple. Outgoing edges include links joining two packed sets. In a full solution the marginal at the zero label there must be one by odd totals. Thus the restriction is exactly the AND of the piece predicates. Conversely inner solutions extend by these same unit marginals and the zero tuples everywhere else. This holds irrespective of the location of the single marked socket. Every inner permission has one distinct raw position. The restriction uses no decoder and costs zero gates. In particular no reduction of the label alphabet or additional graph premise is needed. The argument also applies directly to the disjoint placement with many anchors.

Write $`n_i`$ for the number of free positions in piece $i$, with $`T\le n_i\le C\ell`$ for fixed $C$. Hardness uses [induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at the family pin. By the direct map any monotone separator of coherent rows from the deficient table columns with $g$ gates gives a full rectangle DAG of at most $`2g+1`$ nodes, forcing middle boundary at most $`768\lceil\log_2(4g+2)\rceil`$. The boundary is at least $`\lambda T`$ for the fixed positive cycle-rounding constant $`\lambda`$. Choose $`C_0`$ once with $`\lambda C_0\gt768(a+10)`$. Then the required monotone size exceeds $`P^{a+9}`$ on **each** piece.

## The laws

Set $`\epsilon=P^{-2}`$. Each piece admits two laws $`\alpha_i,\beta_i`$ on coherent rows and deficient columns respectively with

```math
 \mathbb E_{\alpha_i} B-\mathbb E_{\beta_i} B\le\epsilon
 \quad\text{for every positive test of size at most }P^{a+3}. \qquad (6)
```

Otherwise finite minimax gives a mixture with gap greater than $`\epsilon`$ between every row and every column. Fix $`O((n_i+1)/\epsilon^2)`$ samples simultaneously approximating all means to $`\epsilon/4`$ by Hoeffding and a union bound, as in [the parent sampling argument](../l3-linear-data/laws.md#one-ordinary-monotone-test-at-a-time). One count threshold separates exactly. Copies and the quadratic table cost $`O(\ell P^{a+7}+\ell^2 P^8)`$, below the lower estimate. These are existence arguments for laws, with no efficient sampler assumed.

Take $w$ as in (5) with $`c_*`$ small enough for [the binomial estimate](edits.md#distributional-implication) in (2) for $C$, and $`w\le T`$. Let $`\mathcal A_i`$ consist of all subsets of piece $i$ of size below $w$, including the empty set. Write $`R_i=|\mathcal A_i|`$, $`R=\max_i R_i\le P^{1/4}`$. Let $`\zeta_i`$ be the law of $`x\vee A`$ for independent $`x\sim\alpha_i`$ and uniform $`A\in\mathcal A_i`$. Use $`\zeta=\prod_i\zeta_i`$. Every such edit preserves a positive.

Draw one index $I$ uniformly from the $m$ pieces. All other pieces are independent with their laws $`\zeta_i`$. The special piece is drawn from **unedited** $`\alpha_I`$ on the positive side and $`\beta_I`$ on the negative side. Neither the index nor the edits are supplied. These are $`\mu,\nu`$. Using the unedited law here preserves (6) on conditioning on all other inputs. It gives $`t\le\epsilon`$ even for size $`P^{a+3}`$. For $j$ in piece $i$ the marginal difference is exactly the difference on $`\beta_i,\alpha_i`$ divided by $m$. Elsewhere it vanishes. This gives $`|d_j|\le 1/m`$, $`\Delta\le C\ell`$ and $`c_j\ge0`$ by the individual port tests.

## Why even dispersed actual prices work

Fix the entire classifier $F$ and its set $S$ just once. Write $`S_i`$ for its signed positions in piece $i$, and $`G=1-F`$ for its rejection indicator, used only in the analysis. Let $`p=\mathbb E_\zeta G`$. For a local input $u$ define

```math
 f_i(u)=\mathbb E_{z_{-i}\sim\zeta_{-i}}G(u,z_{-i}),\qquad
 V_i=\mathbb E_{\zeta_i}(f_i-p)^2 .
```

The centered functions $`f_i-p`$ are pairwise orthogonal under $`\zeta`$, and their inner products with $`G-p`$ are $`V_i`$ by conditioning. Expanding the nonnegative mean square of $`G-p-\sum_i(f_i-p)`$ gives

```math
 \sum_i V_i\le p(1-p)\le 1/4. \qquad (7)
```

This use of the product law is only at the auxiliary reference $`\zeta`$. The index creates dependence in the actual laws. Since the empty edit has probability $`1/R_i`$,

```math
 \mathbb E_{\alpha_i} f_i\ge p-\sqrt{R_i V_i}. \qquad (8)
```

To handle $`\beta_i`$ draw $`N=P`$ independent outside completions from $`\zeta_{-i}`$ and let $`\widehat f_i`$ be the empirical rejection fraction. For each fixed draw and $`1\le h\le N`$ use as $T$ the event $`\widehat f_i\lt h/N`$. It is a count of at least $`N-h+1`$ acceptances of $F$ with these completions pinned. It uses only the raw variables of piece $i$ and the complements on $`S_i`$. Its size is at most $`N(P^a+P)+N(N+1)`$. No complement of the classifier output is used. Each positive cut in [the edit comparison (4)](edits.md#distributional-implication) costs $`O((P^{a+1}+P^2+\ell^3)P^{1/4})`$, within (6).

Apply (4) and average over $h$. At a fixed input the fraction of thresholds with **some** rejecting edit is the maximum of the empirical rejection fractions over those edits. The same outside draws are used for all local inputs. With $`\Delta_i`$ the mean count on $`S_i`$ under $`\beta_i`$ minus that under $`\alpha_i`$, this gives

```math
 \mathbb E_{\beta_i}\widehat f_i\le
 \mathbb E_{x\sim\alpha_i}
 \max_{A\in\mathcal A_i}\widehat f_i(x\vee A)
 +\frac{\Delta_i+(|S_i|+w)\epsilon}{w}. \qquad (9a)
```

Enlarging edits from subsets of $`S_i`$ to the full piece can only increase that maximum. For every realization the squared deviation from $p$ at a maximizing edit is bounded by the **sum** of squared deviations over all edits. Average over independent draws and $`x\sim\alpha_i`$. A uniformly chosen edit gives law $`\zeta_i`$, and at each local input the empirical mean has conditional variance at most $`1/(4N)`$. Hence

```math
 \mathbb E_{\rm draws,\alpha_i}\max_{A\in\mathcal A_i}\widehat f_i(x\vee A)
 \le p+\sqrt{R_i(V_i+1/(4N))}. \qquad (9b)
```

The left side of (9a) averages to $`\mathbb E_{\beta_i}f_i`$. Subtract (8), then average uniformly in $i$. The left difference becomes $`\mathbb E_\nu G-\mathbb E_\mu G`$. The average of the $`\Delta_i`$ is **exactly** $`d(S)`$, since the other pieces have identical laws and exterior bits are pinned. By (7) and Cauchy–Schwarz the result is

```math
 \mathbb E_\mu F-\mathbb E_\nu F\le
 \frac{d(S)}w+
 \frac{(C\ell+w)\epsilon}w+
 \sqrt{\frac R{4m}}+
 \sqrt{\frac R{4m}+\frac R{4N}} . \qquad (10)
```

The last three terms are $`O(P^{-3/8}\sqrt\ell)`$ uniformly over classifiers, even when the signed positions concentrate on very few pieces. This proves the key line in (5). The lower estimate on $`\Delta`$ follows by using **all** positions and an exact classifier on this restriction. Binary elimination in each piece costs $`O((n_i+1)^3)`$ as in [the parent's span count](../l3-linear-data/states.md#costs-and-adverse-tests) and both rails of internal gates cost at most twice the binary gates by De Morgan. AND the results. This fits $`P^4`$ and gives $`\Delta\ge(1-o(1))w`$. Equivalently, apply (4) once per piece to its exact predicate, which has no rejecting edit on any row.

The attack allows every circuit to use the full layout, any raw data in any number of pieces and arbitrary global mixing. It is the use of **one fixed set of raw opposite literals** with small total price that fails. It leaves arbitrary internal NOTs, chosen computed signals and location-dependent paired vetoes open. The proof differs from a simple test of whether the hidden piece was touched. Touching every piece takes only $`\Theta(P/\ell)`$ reads here.

## A literal linear number of disjoint factors

There is room to use a linear number of pieces even when counting each fixed-size factor individually. Keep a subpacking of the hard sets with between a quarter and a half of the available sets. There remain $`\Theta(P)`$ owners. At each such owner use two neighboring sockets on its cycle. Leave two choices on their common edge, labelled zero and one, with every other edge incident there padded by zero. All remaining sockets outside the hard pieces have just the zero tuple. This factor on four permissions is

```math
 (x_0\land y_0)\lor(x_1\land y_1).
```

Indeed odd coefficients on at most two choices must select just one. These factors use disjoint raw inputs even across adjacent owners. Every one has to pass on a positive. Draw each independently from an arbitrary nonconstant law of passing settings on both sides. The original proof conditions on these additional factors as part of the outside draws. Pairwise orthogonality for the hard pieces is unchanged. Thus (5) still holds with $`\Theta(P)`$ simultaneously varying pieces and one hidden failure uniform among the $`\Theta(P/\ell)`$ hard pieces. Every piece can have a positive probability of being the failing one if desired. Replace the negative distribution with probability $`P^{-3}`$ by a draw having a uniformly chosen small failure and all other pieces passing. This changes every advantage by at most $`P^{-3}`$, every signed mean sum by at most $`P^{-2}`$ and $t$ by at most $`P^{-3}`$. The conclusions hold with $`t\le 2P^{-2}`$.

**Uniform location among all the linear number of pieces is a different test.** Then merely checking all these small factors by a linear positive circuit has error sum at most $`O(1/\ell)`$. More generally with $`\Omega(P)`$ disjoint coordinate factors and a uniform single failure, only $`O(P/\ell)`$ factors can have more than $`\lfloor\ell\rfloor`$ coordinates. List the positive words of each smaller monotone factor and OR their positive terms. This takes $`O(P^2\ell)`$ gates altogether, and the error sum of their conjunction tends to zero. A uniform choice among linearly many factors cannot by itself force the obstruction in that model.

[Hidden.lean](Hidden.lean) checks the weighted orthogonality estimate from the inner product identities, domination of a selected edit by the sum of squares and the cut-to-error arithmetic in (4). [The finite controls](hidden.py) test 256 arbitrary classifier tables, 768 pairs of conditional means, 24,576 empirical thresholds and 256 restrictions on a connected path. The point laws in the first control are ordered and test only the averaging algebra. All asymptotic claims, the physical installation and hypotheses of the orthogonality calculation are hand arguments.
