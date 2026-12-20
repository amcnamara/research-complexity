# How many unfinished pairs cross a classical memory cut?

MIX · `j20-mix-memory` · start `a7f7a561b` · [structural transfer](../../PROGRAM.md#testing-a-structural-prediction). Compares [the checked decoder reduction](j20-check-transfer.md) at `c11ce81ac` and [the checked grouped band calculation](j20-check-resolution.md) at `6668d3182`. The new bounds are handwritten with partial Lean and finite controls. Independent review and priority open.

## One law under different output orders

Give $m$ pairs of groups of $r$ signs each. Let $`A_i,B_i`$ be the paired sums and define

```math
 T=\sum_{i=1}^m A_iB_i,\qquad S=r\sqrt m,\qquad D=\{|T|\le w\},\qquad s=\min(\sqrt r,S/w).
```

Take $`m,r\to\infty`$ and $`1\le w=o(S)`$ so that $`s\to\infty`$. Let $U$ be the fair product law and $`P=U(\cdot\mid D)`$. The ordering of the $2m$ whole groups and a single cut between groups are given. Write $k$ for the number of pairs with one group on each side of the cut. The prefix is sampled **exactly** from its target marginal. The only resource is the number $`M_\epsilon`$ of possible classical states passed across that cut. The suffix may use only this state and fresh private randomness. Work and memory local to either side are free. There is no shared seed, side data or feedback. Require whole-word TV at most a fixed $`0\lt\epsilon\lt1`$.

For any $`k=\Theta(m)`$,

```math
 \log M_\epsilon=(1+o(1))\,k\log s . \qquad (1)
```

In particular all left groups followed by all right groups gives $`k=m`$. The same formula holds when the prefix and suffix each contain additional complete pairs. At a cut between completed pairs with $`k=0`$ and at least a fixed positive fraction of the pairs on each side,

```math
 M_\epsilon=\Theta_\epsilon(S/w), \qquad (2)
```

with constants also depending on the fraction. This includes the middle cut of the order $`A_1,B_1,A_2,B_2,\ldots`$ where the names denote the corresponding groups. Thus changing only the emission order can reduce log memory from order $`m\log s`$ to order $`\log(S/w)`$ at these cuts.

**Prior exposure.** The first checkpoint predicted (1) at $`k=m`$ based on the determinant estimate in [the band proof](j20-mix-resolution.md) at `d53b9ee31` and the known classical decoder equivalence. A later checkpoint recorded the forecast for a positive fraction of unfinished pairs before testing the offset costs, with prior exposure to the anchor trick of `05abac230`. The threats were contamination in a good joint TV fit, extra complete-pair offsets and failure of the order-independent prediction under interleaving. The sharper no-unfinished-pair estimate is a follow-up control.

## What transfers

A state of size $M$ yields a joint law that is a mixture of $M$ products on prefix and suffix, with the prescribed first marginal. Indeed condition on the state. Conversely sample the state from its posterior given the prefix and then use its suffix law. Equivalently a sender seeing the prefix transmits $`\lceil\log_2 M\rceil`$ fixed bits to a private-coin receiver, with mean conditional TV under the prescribed prior equal to joint TV. A stochastic factorization of the channel with $M$ decoder rows gives the identical resource. See [the checked comparison](j20-check-transfer.md#what-transfers-without-loss) and the exact classical nonnegative-rank formula discussed in [Jain, Shi, Wei and Zhang, page 2](https://arxiv.org/pdf/1203.1153#page=2). Formula (1) allows arbitrary dependence **within** either side of every product term. The quadratic-mixture theorem by itself would not prove this converse.

The prescribed-marginal product count is nonincreasing under local stochastic maps applied to both target and fit, by closure of products and TV contraction. Independent tasks can pass the tuple of states with multiplicative count and additive TV allowance. This is distinct from imposing one band on an aggregate score. The latter joins contributions before the restriction, so the number of open pairs and the scale of the aggregate both matter.

For an upper bound it is enough to construct a product mixture $Q$ without fixing its prefix marginal. Keep the posterior encoder and decoder rows and change the prefix law from $`Q_X`$ to $`P_X`$, assigning any existing decoder row on a null prefix of $`Q_X`$. The change in joint TV is precisely $`\mathrm{TV}(Q_X,P_X)\le\mathrm{TV}(Q,P)`$. Hence the price of marginal repair is at most doubling the original error with no extra state. This uses mean row error, without a worst-row claim.

## Local statistics

Let $`X,Y\in\mathbb Z^k`$ be the unfinished group sums on prefix and suffix, respectively. Let $`a,b`$ be the total contributions of completed pairs contained within prefix and suffix. Thus

```math
 T=X^\top Y+a+b.
```

The same symbol for a full side and its vector of unfinished sums is avoided below by calling the full sides $`x,y`$. The scalar offsets are local functions $`a(x),b(y)`$ even though the test uses their sum.

Write $`p=U(D)`$. We will use $`\Pr_U(T=t)\le C/S`$ at every integer $t$ from [the local upper estimate (3)](j20-mix-physical.md#uniform-point-upper-bound), and $`\Pr_U(T=t)\ge c/S`$ for central compatible $t$ from [the local lower estimate (2)](j20-mix-simulate.md#local-mass-by-reserving-a-few-pairs), applied to the fair law. Both are handwritten results pending independent review. The lattice is $`4\mathbb Z`$ for even $r$ and $`m+2\mathbb Z`$ for odd $r$. Thus $`p\asymp w/S`$ throughout, including at unit width. For (1) it also suffices to use just the earlier checked estimates of `6668d3182`. They give $`p\ge c/(r^2\sqrt m)`$ for $`w\le\sqrt{mr}`$ and $`p\asymp w/S`$ with interval upper bound $`C\ell/S+o(1/\sqrt r)`$ at lengths $`\ell`$ for $`w\ge\sqrt{mr}`$. Either way,

```math
 \log(1/p)=o(k\log s)\qquad\text{for } k=\Theta(m).
```

On each side impose the good event that the sum of squares of all its group sums is at most $`Cmr\log s`$. Under $U$ failure costs $`\exp(-\Omega(m\log s))`$ by the fair exponential square moment, hence $`o(p)`$. On these events $`|a|,|b|\le Cmr\log s`$.

## Upper bound with offsets

For $`w\le\sqrt{mr}`$ keep $X$ and $a$ exactly on good prefixes. The suffix test is then local. The possible $X$ in the norm ball number at most $`(C\sqrt{r\log s})^k`$ since $`m/k`$ is bounded, by unit cube volume. The integer offset needs $`O(mr^2)`$ choices. Their product has log at most $`(1+o(1))k\log s`$ since $`s=\sqrt r`$ and $`\log(mr)=o(k\log r)`$. The omitted mass is negligible.

For $`w\ge\sqrt{mr}`$, $`s=S/w`$. Choose a small fixed $`\delta\gt0`$ and use a grid of spacing

```math
 h=\frac{\delta\sqrt r}{s\sqrt{\log s}} .
```

On a good prefix round each $`X_i`$ independently to one of its neighboring grid points, with probabilities making the estimate $`Z_i`$ unbiased. Round $a$ to its nearest multiple $`\hat a`$ of $`\delta w`$. The number of possible tuples $`(Z,\hat a)`$ is at most

```math
 (C_\delta s\log s)^k\,(1+C_\delta s\sqrt m\log s) .
```

The vector bound follows by enlarging the Euclidean radius by $`\sqrt k h`$ and using disjoint cubes of side $h$. Charging the scalar at its exact integer range could spoil the rate when $r$ grows very rapidly.

Form a nonnegative joint measure by multiplying $U$ by the two good indicators and the conditional probability of $`|Z^\top Y+\hat a+b|\le w`$ over the rounding. This is a sum of products, one per tuple. Each term consists of the fair prefix mass times the local probability of that tuple and the fair suffix mass times its test. The suffix need not know $a$ itself. In the exact construction use the same formula with exact tuples. Normalize nonzero product terms with their actual masses, then apply the marginal repair above. In particular the probabilities used by the final encoder generally include the suffix acceptance masses. Sending the raw rounded tuple without these weights is not the construction.

To bound the pre-normalization error on the good event, for each fixed full word,

```math
 \mathbb E[(Z^\top Y-X^\top Y)^2\mid x,y]\le h^2\|Y\|^2\le C\delta^2 w^2 .
```

Writing $`d=\big||T|-w\big|`$, the chance of changing membership is at most one on $`d\le2\delta w`$, and at most $`C4^{-j}`$ for $`2^j\delta w\lt d\le2^{j+1}\delta w`$, $`j\ge1`$, by Chebyshev including the offset error. Each shell has $U$ mass at most $`C(2^j\delta w+1)/S`$ by the interval estimate, also at the initial shell. Summing gives $`O(\delta p)+o(p)`$ since $w$ diverges in this case. Using the earlier checked interval bound instead adds only a summably weighted $`o(1/\sqrt r)=o(p)`$. After adding the excluded tails, normalization costs at most the integrated absolute error divided by $p$ in TV. Take $`\delta`$ sufficiently small, then repair the marginal. This proves the upper bound of (1).

## Lower bound with unrestricted suffix decoders

Let $`\alpha=1-\epsilon`$ and take any fit $`Q=\sum_i\pi_i Q_i`$ by $M$ product laws. Even its first marginal can be arbitrary here. It suffices to consider $`\log M=O(k\log s)`$. Write the density of $`Q_i`$ relative to $U$ as $`f_i(x)g_i(y)`$ with both factors normalized. The overlap with $P$ on the good event is at least $`\alpha-o(1)`$. Pointwise subadditivity of clipping gives

```math
 \sum_{i:\pi_i\gt0}\pi_i\,\mathbb E_{Q_i}\left[ 1_{D\cap\mathrm{good}}\min\left(1,\frac{1}{p\pi_i f_i g_i}\right)\right]\ge\alpha-o(1).
```

Ignore indices of weight below $`\alpha/(4M)`$. For some remaining index the conditional expectation in brackets is at least $`\alpha/2`$ for large sizes. Thus under its independent factors there is probability at least $`\alpha/4`$ of the event

```math
 E=D\cap\mathrm{good}\cap\{fg\le 16M/(\alpha^2 p)\}.
```

This uses only overlap. It does not assume high acceptance at every label.

Discard $f$ or $g$ below $`\alpha/32`$, losing at most $`\alpha/16`$ probability. On $E$ the remaining log densities are bounded above by $`\log(M/p)+O_\alpha(1)`$. Bin each in intervals of width $`\eta k\log s`$ for fixed small $`\eta\gt0`$, keeping only the relevant range. Include local goodness as a condition for each side. Also bin each local completed score to width $w$ on its good range. There are $`\exp(o(k\log s))`$ rectangles. Indeed the density bins number $`O_{\alpha,\eta}(1)`$ and for the score bins one uses the exact integer range at small widths, or $`O(1+s\sqrt m\log s)`$ choices at large widths.

Some rectangle has both conditional probability of $E$ at least $`\alpha/16`$ and probability at least $`\exp(-o(k\log s))`$. Rectangles with smaller conditional success contribute at most $`\alpha/16`$ in total, so pigeonhole the rest. Condition the two factors separately on this rectangle. They remain independent. Their marginal densities relative to the original fair references have caps $`D_X,D_Y`$ with

```math
 \log(D_XD_Y)\le\log M+2\eta k\log s+o(k\log s).
```

Indeed the product of the two normalizers is the rectangle probability and the upper bounds of the density bins are controlled by a common witness of $E$. Projection to $`X,Y`$ preserves these caps. The score bins also give a fixed real offset $`b_0`$ with

```math
 \Pr(|X^\top Y+b_0|\le 3w)\ge\alpha/16 .
```

Apply [the bilinear slab estimate (3)](j20-mix-resolution.md#lower-bound-for-a-bilinear-slab) or [its independent deletion proof](j20-check-resolution.md#determinant-by-exchangeability). Take dimension $k$, identity pairing, reference atom $`\theta=C/\sqrt r`$ per coordinate and norm bound $`\sqrt k R_0`$ with $`R_0=C\sqrt{r\log s}`$. The determinant step depends only on the columns. The row ellipsoid already admits arbitrary offsets, so $`b_0`$ changes no estimate. We get

```math
 1\le D_XD_Y\,[C_\alpha\theta^2(R_0+3w/\sqrt k)]^k \le D_XD_Y\,[C'_\alpha\sqrt{\log s}/s]^k .
```

Taking logs and then $`\eta`$ arbitrarily small proves (1). Compared with the quadratic-mixture proof, this pays a single $`\log M`$ and uses one open sum per pair, avoiding the two-copy mask.

## Complete pairs on both sides

For (2) we have $`T=a+b`$ with $`a,b`$ independent under $U$. Apply the point upper estimate separately to the two linear-sized parts. Each atom of either local score costs at most $`C/S`$, so

```math
 P(a=i)=U(a=i)U(|i+b|\le w)/p\le C/S .
```

For each state $j$ the joint law of prefix and state is a submeasure $`\mu_j`$ of the prescribed prefix law. Write $`q_j`$ for the corresponding suffix distribution. Under any fit the probability of the band is at most

```math
 \sum_{j=1}^M\int q_j(dy)\,\mu_j\{x:|a(x)+b(y)|\le w\} \le MCw/S .
```

It must be at least $`1-\epsilon`$. For the reverse inequality omit $`|a|\gt L S`$. Under $P$ this costs at most $`C U(|a|\gt L S)\le C/L^2`$ by the suffix bound, the lower estimate for $p$ and $`\mathrm{Var}_U(a)\le S^2`$. On the retained interval keep the integer $a$ exactly if $`\delta w\lt1`$, and otherwise round to the nearest multiple of $`\delta w`$. As before form a product term for each advertised offset and test the band at that offset on the suffix. Rounding can change membership only in a boundary strip of $U$ mass at most $`C\delta w/S`$ when $`\delta w\ge1`$. Choose $L$ large and $`\delta`$ small depending on the desired error. Normalize and repair as above. Both cases need only $`O_\epsilon(S/w)`$ states. This proves (2).

As an exact control for the order of adjacent pairs, even a generator emitting one sign at a time can keep the integer completed score, the sum of the first group of the current pair once complete and the current partial sum. The score lies in $`[-mr^2,mr^2]`$ and each group sum in $`[-r,r]`$. At each fixed time this uses $`O(mr^4)`$ states. Every suffix completion count is determined by time and this state. Counting backwards from the terminal indicator of $D$ and selecting the next sign in proportion to accepted completion counts samples $P$ exactly. This costs $`O(\log m+\log r)`$ bits, including a position counter if needed. It is an upper bound for this particular order. At coarse widths $`\log r`$ can greatly exceed $`\log s`$, so the sharper comparison between cuts uses (2).

## Consequences and verification

The same two prices hold for the least fractional cap in [the shared decoder test](j20-transfer.md) giving prescribed mean overlap $`\alpha=1-\epsilon`$. In its notation $`O_M`$ is optimal actual overlap and $`V(B)`$ is optimal fractional overlap with cap $B$. The [checked sampling estimate](j20-check-transfer.md#simultaneous-approximation) gives

```math
 O_M\le V(M),\qquad V(B)-\alpha/2\le O_{\lceil64 B/\alpha^2\rceil}.
```

Use the results for actual states at the two fixed overlaps $`\alpha`$ and $`\alpha/2`$. Thus (1) survives on the log scale and (2) up to constants. In contrast, under $P$ the mutual information of the two sides is at most the divergence from $U$, namely $`\log(1/p)=o(m\log s)`$. Small mutual information alone misses the cost of the large cut. The [polynomial sampler](j20-mix-simulate.md) is allowed to generate the joint word without this memory constraint.

* [Exact checks](j20-mix-memory.py) run with `python3.13 -B metrics/information-dec20b/j20-mix-memory.py`. Across 138 instances and 47,058 cells of grouped sums the coarse construction tests posterior selection, 107 missing positive-mass prefix rows and 96 instances with positive error.
* [Lean checks](j20-mix-memory.lean) cover unbiased interpolation, averaging a suffix acceptance bound and the exact cost of marginal repair. The three declarations pass with standard axioms and trust level zero. The determinant, lattice and asymptotic estimates and the probabilistic reductions remain handwritten.

The results price one cut specified in advance. They leave open the cost of making all representations in an arbitrary order consistent with a single generator. A test for reopening is whether the largest number of unfinished pairs controls that cost when it is proportional to $m$.
