# Quadratic rank is necessary across translates in every replacement

**REPLACE · [recourse](../../../../../../OBLIGATIONS.md) · author proof, unreviewed.** This strengthens the [support argument](support.md) at `f7b89984bd52a60765ee73878f0d3dda19a18bf4` using other required prices of the same positive lift. The full cost question in the [sprint](../../../../SPRINT.md) remains open.

For **every** polynomial-size positive replacement, some physical inequality carries ordinary rank $`\Omega(n^2)`$ across the maximizing translates and words specified below. In fact almost every disjoint cell gets all its mass from inequalities of at least this rank. Even splitting each inequality's profiles among exponentially many spaces of sufficiently small quadratic dimension fails. This lower bound holds for arbitrary choices of maximizers and preimages. It measures how a fixed inequality varies and gives no license to count it repeatedly.

## 1. Two forbidden intersection sizes

Use $`2m`$ labels, $`m\ge1`$. Here $m$ denotes **half** the number of labels and is independent of the panel parameters. Assign each subset $B$ a subspace $`Y_B`$ of a common real space of dimension $d$. For a row $A$, let

```math
 S_A=\sum_{B':\ |A\cap B'|\in\{1,2\}} Y_{B'}.
```

On disjoint pairs put $`K(A,B)=[Y_B\not\subseteq S_A]`$. Let $p$ be the fraction satisfying $K$ under the uniform distribution on the $`3^{2m}`$ ordered disjoint pairs.

**Theorem.** If $`p\gt0`$, then

```math
 \frac{m^2}{288}\le d+5m\log_2(1/p).
 \qquad (1)
```

For a $d$-dimensional linear space of real functions of $B$, take $`Y_B`$ to be the span of its evaluation functional in the dual. Then $K$ is equivalent to existence of a function in the space nonzero at $B$ and zero at every column meeting $A$ in one or two labels. This follows by taking the annihilator of $`S_A`$. The function can vary on every cell. In particular (1) applies to the row space of any signed matrix zero on these two levels, with no bound on other entries.

### Sampling and prediction

Split the labels into fixed sides $`L,R`$ of size $m$. Draw a fair subset $T$. Given $T$, draw $A$ outside $T$ and $B$ inside $T$ independently with bit probability $`2/3`$. Draw a fair mask $H$ inside $T$ independently given $T$. All bit choices are independent within their designated sets. Each coordinate is in $A$, in $B$ or in neither with probability $`1/3`$ each. Thus $`E=\{K(A,B)\}`$ has probability $p$. Write $`q=\log_2(1/p)`$. Use repeatedly the fact that

```math
 \mathbb E[2^X]\le1 \quad\Longrightarrow\quad \mathbb E[X\mid E]\le q
 \qquad (2)
```

by Jensen and restriction of the expectation to $E$.

Reveal $A$ and $`C=B\cup H`$. Among pairs $`(i,j)\in L\times R`$ with both endpoints outside $`A\cup C`$, mark the pair if

```math
 \exists B'\subseteq C,\quad K(A,B'\cup\{i,j\}).
```

Let $F$ count marked pairs with both endpoints outside $T$ and $M$ count unmarked pairs with both inside $`T\setminus C`$. Mixed pairs carry no cost.

For each eligible label the conditional probability of belonging to $T$ is $`1/3`$, independently. Indeed the original masses of a hidden inside label and a hidden outside label are $`1/12`$ and $`1/6`$. Thus for an eligible pair the conditional error probability is either $`4/9`$ if marked or $`1/9`$ otherwise. Given $`A,C`$, along any fixed perfect matching between $L$ and $R$ the errors are independent. The eligibility events on this matching are independent before conditioning and each has probability $`1/16`$. If $`e_\pi`$ counts errors on that matching, then

```math
 \mathbb E[2^{-e_\pi}]\le(1-(1/16)(1/9)(1/2))^m=(287/288)^m .
```

For any outcome, the mean of $`e_\pi`$ over a uniform random matching is $`(F+M)/m`$ since every edge has probability $`1/m`$. Jensen in the matching and then (2) give

```math
 \mathbb E[2^{-(F+M)/m}]\le(287/288)^m,\qquad
 \mathbb E[F+M\mid E]\ge m^2\log_2(288/287)-mq .
 \qquad (3)
```

### Charging outside pairs

Fix $T$. For $`i\in L\setminus T`$ and $`j\in R\setminus T`$ set

```math
 W_{ij}=\sum_{B'\subseteq T}Y_{B'\cup\{i,j\}},\qquad
 W_i=\sum_{j\in R\setminus T}W_{ij}.
```

Whenever at least one endpoint belongs to $A$, the whole space $`W_{ij}`$ lies in $`S_A`$. This is where both forbidden levels are essential. Conversely a marked outside pair has $`W_{ij}\not\subseteq S_A`$ since $`C\subseteq T`$.

**First exposure.** Reveal the bits of $A$ on $`L\setminus T`$ in a fixed order. Maintain $P$, the sum of $`W_i`$ for previously selected indices. Just before revealing $i$ set

```math
 a_i=\min\{m,\dim(P+W_i)-\dim P\}.
```

Let $`D_0`$ sum these charges on zeros and $N$ on ones. The actual dimension gains on ones telescope, so $`N\le d`$. For $`0\le t\le1`$,

```math
 (1/3)2^t+(2/3)2^{-t}\le1
```

by convexity and the two endpoints. Apply this at $`t=a_i/m`$ conditionally at each step. Thus $`\mathbb E[2^{(D_0-N)/m}]\le1`$, also after averaging over $T$. By (2),

```math
 \mathbb E[D_0\mid E]\le d+mq .
 \qquad (4)
```

**Second exposure.** Now condition on $T$ and the left bits of $A$. Write $`P_*`$ for the final left sum. For every $`i\in L`$ let $`F_i`$ count its marked outside pairs and $`b_i`$ denote its contribution to $`D_0`$, zero when uncharged. We claim

```math
 \mathbb E[2^{F_i-b_i}\mid T,A\cap L]\le1 .
 \qquad (5)
```

If $`i\in T\cup A`$ the count is zero. If $`b_i=m`$ this is immediate. Otherwise $i$ was a left zero with uncapped dimension gain $`a_i=b_i`$. Enlarging the earlier sum to $`P_*`$ can only reduce the gain of adjoining $`W_i`$.

For this $i$ expose the right bits in a fixed order. Start with $`P_*`$ and add $`W_{ij}`$ at selected right labels. Test $j$ if its space is not already contained, before revealing its bit. The number $`N_i`$ of tested ones is at most $`\dim(P_*+W_i)-\dim P_*\le b_i`$. Every marked outside pair at $i$ is a tested zero since the maintained sum is contained in $`S_A`$. If $`D_i`$ counts tested zeros then $`F_i\le D_i`$ pointwise, and the conditional mean of $`2^{D_i-N_i}`$ equals one by the two bit probabilities. This proves (5), even though the marks themselves can depend on the unrevealed word and mask.

Use (2) separately for each $i$ after averaging (5). Independence across these tests is unnecessary. Since $`\sum_i b_i=D_0`$, (4) gives

```math
 \mathbb E[F\mid E]\le d+2mq .
 \qquad (6)
```

### Charging inside pairs

Given $`T,A,H,B\setminus H`$, consider all completions inside $T$ agreeing with the visible bits and satisfying $K$ with $A$. Let $Z$ count pairs in $`(H\cap L)\times(H\cap R)`$ which occur together in no successful completion, setting $`Z=0`$ if none succeeds. Some perfect matching contains at least $`Z/m`$ of these forbidden pairs by averaging. The hidden bits are independent with probability $`2/3`$ of a one. Success requires avoiding two ones on each such matching edge. Consequently

```math
 \Pr(E\mid T,A,H,B\setminus H)\le(5/9)^{Z/m},\qquad
 \mathbb E[\mathbf1_E(9/5)^{Z/m}]\le1 .
```

Conditioning this last bound on success and using Jensen gives $`\mathbb E[Z\mid E]\le mq/\log_2(9/5)`$.

Fix $`T,A,B`$ with success. At a mask $H$ missing an inside pair $`(i,j)`$, adjoin both labels to $H$ and keep the pair as a tag. The actual $B$ still succeeds. A successful completion containing both endpoints would have all its other bits inside the old $`B\cup H`$, witnessing the old mark. Thus the tagged pair is forbidden at the new mask. Removing the two tags recovers the original mask, so the map is injective. Masks have equal probabilities and success is independent of the mask given $`T,A,B`$. It follows that

```math
 \mathbb E[M\mid E]\le\mathbb E[Z\mid E]\le mq/\log_2(9/5).
 \qquad (7)
```

Combining (3), (6) and (7) yields

```math
 m^2\log_2(288/287)\le d+(3+1/\log_2(9/5))mq .
```

Now $`(288/287)^{288}\gt2`$ by the first two binomial terms and $`(9/5)^2\gt2`$. This proves (1).

## 2. Consequence for the full replacement test

Take $`m=\lfloor n/2\rfloor`$ and any $`2m`$ labels. Keep the original prices and all vertices, offsets and cross entries of [the full matrix (8)](support.md). Include in addition, for each nonempty $A$ in these labels, the price $`w_A`$ with binary score

```math
 2t-2\binom{t}{2},\qquad t=\sum_{i\in A}x_i .
```

This is linear in singles and pair products. The support on $`C_n`$ is two and the slack at word $B$ is $`H_A(B)=(t-1)(t-2)`$ for $`t=|A\cap B|`$. Here the words are plain subsets on the chosen labels with all remaining bits zero. This test uses the same physical lift required at every real price. No choice of the lift after seeing a price is allowed.

For each row choose any maximizing $`q_{g(A)}`$ on $Q$. Include all translated word columns for every such group $g$, with arbitrary simultaneous preimages per group. Use the support dual rows of the positive lift. As in (8), the same $U$ measures the vertex slacks, offset columns and every selected point. For raw columns take zero offsets, or include the physical minima as offsets. On every one of these groups,

```math
 U_A Y_{gB}=H_A(B)+h_Q(w_A)-w_A\cdot q_g-e_{Ag}.
 \qquad (8)
```

The own shift is zero because the support is attained at the translated one-hit words and the offset is nonnegative. Other shifts can be arbitrarily large. Equation (8) remains in force at **all** of them. The same calculation applies when exact support is obtained after tightening by any means, using the corresponding row constant as in [the first test](support.md). For other rows and projected faces retain their actual cross entries. The raw whole-body tests remain necessary on every lift. Free equations and unbounded fibers present no problem for attained support duality.

For each physical index $`\ell`$ let its payment matrix be

```math
 P_\ell(A,B)=U_{A\ell}Y_{\ell,g(A)B}.
```

The entries are nonnegative and sum over indices to $`H_A(B)`$. Therefore **every** payment is zero at both forbidden levels. For the missing empty row extend every payment by zero. The disjoint pairs with that row have relative mass $`(2/3)^{2m}`$.

**Numerical bound.** Any one space of dimension at most $`m^2/576`$ covers at most $`2^{-m/2880}`$ of all disjoint pairs by (1). Even a list of $`2^{m/5760}`$ such spaces covers at most $`2^{-m/5760}`$. Outside this exception and the empty row, every payment contributing to the total two has its row function outside the list. Take as list the row spaces of *all* the payments of rank at most $`m^2/576`$. For any polynomial width, the list fits eventually. This proves the claim in the introduction and forces all the disjoint mass on the remaining pairs into larger ranks. Centering the rows by any constants changes each matrix rank by at most one.

One can also list any collection of spaces for each inequality, selecting freely among them on each row. A width $r$ reused for $G$ groups, with one line per coordinate and group, costs $`rG`$ entries on this list. Independent group widths cost $`\sum_g r_g`$. More generally with $`L_\ell`$ proposed spaces per coordinate the count is at most $`\sum_\ell L_\ell`$. Under a hypothetical $`a+b=o(D^{3/2})`$, even $`2^{m/11520}`$ proposed spaces per physical inequality fit the list eventually. This holds again at padded total cost at most $`a+2b`$, since $`2R=C_n+(Q+R)`$ supplies the same raw test. There is no assumption that negative and positive inequalities coincide.

### A test for cancellation of the group dependence

The cross entries give another way to charge coordinate sets. In the raw groups fix a reference $`g_0`$, center the columns by $`Z_g(B)=Y_{gB}-Y_{g\varnothing}`$, and let

```math
 N=\mathop{\mathrm{span}}\nolimits
 \{ Z_g(B)-Z_{g_0}(B):g,B\}.
```

For each challenged row in (8), $`U_A`$ annihilates $N$. For a set $I$ of physical coordinates let $`N_I`$ be the coordinate projection of $N$ to $I$. All linear combinations supported in $I$ and annihilating $N$ read the same centered function in every group. Including free constants, these functions lie in one space of dimension at most

```math
 1+|I|-\dim N_I .
 \qquad (9)
```

Indeed the coefficients on $I$ lie in the annihilator of $`N_I`$ and can be evaluated at $`g_0`$. Thus any fixed list of at most $`2^{m/5760}`$ coordinate sets, even overlapping, with (9) at most $`m^2/576`$ cannot separate more than $`2^{-m/5760}`$ of the disjoint pairs. This allows arbitrary signed coefficients chosen afresh per cell, as long as the resulting function with its constant vanishes at both forbidden levels.

In particular, suppose for each row its multiplier is split into nonnegative vectors, each of which individually annihilates $N$ and is supported in a listed set. Their own-group payments vanish at the required hits. At a disjoint cell some piece contributes positively. It separates the cell by a function from (9), with the own-group value at the empty column as constant. Hence such a split cannot work throughout the list bound. For a fixed partition with independent cancellation on each block, almost all disjoint mass must be carried by blocks of size at least $`m^2/576-1`$. At a physical width $`r=o(D^{3/2})`$ there can be only $`o(n)`$ disjoint blocks this large. No multiplicity is charged to a physical coordinate in this last count.

**First missing implication.** To contradict the width by this argument one would need, for example, a reason that $`\Omega(n)`$ disjoint blocks of that size must contribute. The cross equation only forces cancellation for the total row. Even the single block consisting of the entire row is allowed, with every price using it. In fact the full reference space already contains all the quadratics $`H_A`$ with free constants by (8), so that one block does separate every disjoint pair on the tested rows. The span of just those quadratics has dimension at most $`D+1`$, far below the cubic target. This shows exactly why the dimension of the visible scores alone cannot yield the requisite multiplicity. No claim of low physical cost for their simultaneous nonnegative realization follows.

## 3. Other bearing and prior work

For $`|A|\ge2`$ these inequalities even expose facets of $`C_n`$. Any affine function of the word image vanishing on the one- and two-hit words has a constant $c$, single coefficients $`-c`$ on $A$ and pair coefficients $c$ within $A$, by testing just those one- and two-element words. For an outside label, comparing its addition to each of those words forces its single and all its mixed coefficients to vanish. Adding two outside labels to one hit then forces their pair coefficient to vanish. Thus the vanishing affine forms make up exactly one dimension. The empty word, singletons and pairs show full dimensionality of $`C_n`$.

It also follows that decomposing this facet slack submatrix into positive semidefinite blocks of size at most $`m^2/576`$ requires more than $`2^{m/5760}`$ blocks for sufficiently large $m$. As in [the block argument](support.md), take $`Y_B`$ to be the range of the column matrix for one block. Each hit range lies in the kernel of the row matrix, so a positive contribution requires $K$. On deleting rows of size zero or one, the disjoint fraction lost is $`(1+m)(2/3)^{2m}`$. Apply (1) and the union bound. This consequence concerns the slack table of $`C_n`$. The moving translates of a replacement need not give a fixed block representation of that table.

The [earlier triple test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/reports/2026-12-31-003313-triples.md) at `b712922c76912b4cec0f91cb2c33fa5a62b6f04b` used a different price with only one forbidden level. It allowed bounded loss with additional magnitude hypotheses. Here the second exact zero lets the outside argument charge a pair when **either** endpoint is selected. It gives quadratic rank even for exponentially many separate spaces and arbitrary larger entries. The price is available with zero loss on the maximizing translate in every actual pair, but arbitrary positive shifts without an exact test need separate treatment.

For the literature and index coverage see [the first test](support.md). In particular [Fawzi and Parrilo, Theorem 1 and Section 2.5](https://arxiv.org/pdf/1311.2571v1#page=3) treat fixed block size via the single forbidden level. I additionally checked the program index, academic graph and public search for intersections, low rank, disjoint pairs and growing blocks. [Hunter, Milojević, Sudakov and Tomon, v1, abstract and Section 1](https://arxiv.org/pdf/2411.13510v1) study counts of disjoint pairs in families and rectangles in low rank matrices, different from measuring disjoint support under these two required zero levels. No S2AG corpus identifier resolved for that preprint. A broader local full-text query exhausted temporary storage, so that comparison is incomplete. Priority remains open.
