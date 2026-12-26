# Lifting graph-layer means to every labeled integer count

Use [the notation of the tree and integer tests](layers.md) and [the construction for the very rare jumps](rare.md). Let
```math
\sigma=\max\{s:p_s\le e^{-8L}\},\qquad L=t\ln w,\qquad V=100w .
```
Then $`u\le a\le\sigma\lt8w`$. Both cuts are made on the actual graph profile. Denote by $`s_0`$ the first graph rank where the expected independence number of the missing graph is at most $`\lceil w/2\rceil`$.

**Unconditional prefix.** One increasing deterministic rule on the original tree and the two prescribed counts realizes (2) through every total $`v\le\sigma+t`$ at all sufficiently large lengths. In particular $`\sigma=s_0-O(\sqrt{wL})`$ with $`\sigma\le s_0`$ eventually. These are total counts, including a pinned zero and padding when present. This prefix still ends before the transition for the **whole** active input.

**Sufficient condition through the entire interval.** Write $`\lambda=e^{-8L}`$. Suppose there is **one array** $`f(i,l)`$ for $`i+l\le V`$ with values between zero and one, nondecreasing in each argument. Every positive value must be at least $`w^{-C}`$ for some fixed $C$. At each graph rank $`s\le V`$ require
```math
\sum_{i+l=s} b_{i,l} f(i,l)
=\binom Qs (1,s/Q,s/Q)(1-\lambda)(p_s-p_\sigma)_+ .\qquad (11)
```
Only a real array on the graph counts is needed. Then one increasing deterministic output realizes all the integer observations (2) through total $V$. The unconditional part uses the same proof with $`f=0`$ because whenever the right side of (11) is positive the tree disagreement is zero on its feasible tree ranks in that prefix. [The graph test](quantiles.md) gives a scalar sufficient condition for (11).

## 1. Graph estimates used for the lift

Put $`k=\lceil w/2\rceil`$. The missing graph at rank $s$ is uniform among graphs with $s$ edges. Write $`W_s`$ for its independence number. The event in $`p_s`$ is $`W_s\lt k`$. In the range $`w/3\le s\le9w`$ the following estimates hold with absolute constants, interpreting the third bound when $`e^{-o(w)}\le p_s\le1/2`$:
```math
p_{s+1}-p_s=O(w^{-1/2}),\qquad
p_{s+1}\le C_1 p_s+e^{-c_1 w},\qquad
p_{s+1}-p_s\ge c_2 p_s/w. \qquad (12)
```

Here are details supplementing [the fixed-count estimates](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/layers.md). The expected numbers of isolated vertices and isolated four-vertex paths in this range are linear, by direct sampling. For paths the probability of the three specified edges and no others incident on the four given vertices is $`\Theta(w^{-3})`$. A single edge exchange changes each statistic by a bounded amount. Exposing an ordered sample without replacement and coupling by transpositions therefore gives exponentially small lower tails below a sufficiently small fixed multiple of $w$ by bounded martingale differences. The same exposure gives
```math
\Pr(|W_s-\mathbb E W_s|\ge y)\le2\exp(-c_3 y^2/w)
```
since an exchange changes the independence number by at most one. The first estimate in (12) follows as in the cited proof by resampling the shapes on the four-vertex tree components. Conditional on their vertex sets and the exterior, each is independently a star with probability one quarter and otherwise a path. A linear number gives point masses $`O(1/\sqrt w)`$ for $`W_s`$. For the second estimate delete a random edge at size $`s+1`$. A positive fraction are middle edges of isolated paths except on the exponentially small tail. Deleting one preserves the independence number and gives a uniform graph of size $s$ under the unconditioned deletion procedure.

For the last bound generate the edge sample by $s$ independent choices of the successive partners in sampling by swaps, as in [the product argument](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/growth.md#sampling-a-uniform-layer). Changing one choice permutes at most three labels, hence changes the sampled set by at most one exchange. The variance of the indicator is bounded by the sum of the expected conditional variances over coordinates. This follows by revealing the independent coordinates successively, applying conditional Jensen to each martingale difference before squaring. Each summand is the probability of changing from outside to inside under an independent resampling of that coordinate. It is at most $`\Pr(W_s=k)`$. Thus $`\Pr(W_s=k)\ge p_s(1-p_s)/s`$. On that level joining two isolates decreases the independence number, proving the last estimate. The exponentially small exceptional probability is absorbed in the stated range.

At $`s_0`$ the rejection probability is bounded below by a positive constant. For example at expectations within one of $k$, conditioning on the four-vertex tree components leaves a binomial with linear size except on the small tail. The conditional mean has variance $`O(w)`$ by total variance. With probability bounded below that mean lies within $`O(\sqrt w)`$ of $k$ and the binomial has linear size. The masses on a length-$`\sqrt w`$ interval immediately below $k$ then sum to a positive constant by Stirling. Also the expected independence number decreases by at least a fixed constant per step by the isolate argument. These facts and the displayed concentration bound give the claimed location of $`\sigma`$. For this comparison $`s_0\ge w/2-O(1)`$ by $`W_s\ge w-s`$, and $`s_0\le8w`$ by the union bound on independent sets even of size $`\lceil .4w\rceil`$.

## 2. Start from the ordered numbers

We describe the construction only through the requested last total, either $`\sigma+t`$ or $V$. Start with $`U_h`$ and the [rare-jump contributions](rare.md) including the endpoint subtractions. They reproduce the requested profile through the graph fraction $`\min(p_s,p_a)`$. Use for the remaining graph means the function
```math
b(s)= (\min(p_s,p_\sigma)-p_a)_+
      + \lambda(p_s-p_\sigma)_+ .
```
This is nondecreasing and between zero and $`2e^{-8L}`$. Add to the entries only at $`h\ge H=\lceil\sqrt w\rceil`$ the amount
```math
D_h\big(b(s)+f(i,l)\big). \qquad (13)
```
The scalar $`b(s)`$ here denotes a graph fraction, distinct from the three-coordinate columns $`b_{i,l}`$. Without the restriction on $h$, (11) and (13) give all the remaining observations. With the restriction they still give them for $`v\lt a+1+t`$. At totals $`v\ge a+1+t`$ add also $`\Lambda s`$ to all cells of tree weight $`h\ge H`$, where $`\Lambda=w^{20}`$ as before. This creates room for integer changes.

The errors in each of the three observations relative to (2) at a total $`v\ge a+1+t`$ have magnitude at most
```math
\binom Qv \exp(O(\sqrt w\ln w)). \qquad (14)
```
For the omitted part use at most $`2C_h\binom Q{v-h}`$ per tree rank below $H$. For the added amount use $`\binom Q{v-h}\le\binom Qv`$ and the polynomial factors. All earlier jump payments were exact including their signed endpoint changes.

## 3. Three cells for the errors

Put $`R=\lceil w^{2/3}\rceil`$, and let $`s_c`$ be the first count with $`p_{s_c}\ge1/8`$. At a total requiring correction take
```math
s=\min(v-R,s_c),\qquad h=v-s .
```
Here $`h\ge R`$, $`w/3\le s\le8w`$. The graph increments at indices $`s-1,s,s+1`$ are each at least $`\exp(-O(R))`$. Indeed $`p_{a+1}\gt e^{-\sqrt w}`$. The second bound in (12) propagates this lower bound backwards through at most $`R+3`$ steps at cost $`\exp(O(R))`$, by induction since the additive error is exponentially small in $w$. The same works from $`s_c`$ when needed. By the first estimate and the definition of $`s_c`$, all the relevant probabilities are below one half. Apply the last bound of (12).

Use pairs
```math
(i,l),\quad(i+1,l-1),\quad(i,l-1),\qquad
i=\lfloor s/2\rfloor,\quad l=s-i,
```
at tree ranks $`h,h,h+1`$ respectively. At each pair and each neighboring graph step entering or leaving it at fixed tree rank, the current numbers have a positive difference at least
```math
C_{h'}\exp(-O(R)),\qquad h'=h\ \text{or}\ h+1 . \qquad (15)
```
For a graph jump through $a$, its height $`\delta\ge e^{-O(R)}`$ gives $`H_s=O(R/\ln w)\lt R`$ for its own cutoff in [the rare-jump construction](rare.md#1-prescription-for-a-jump). At least half its step survives. For later jumps use the portion at least $`\lambda\delta`$ retained in $`b(s)`$. In both cases $`D_{h'}/C_{h'}\ge e^{-O(L)}`$ by (4). Other terms are nondecreasing. Only graph steps within the requested totals matter.

The three vectors $`(1,i,l)`$ and its two indicated neighbors form a matrix of determinant of absolute value one. After multiplying the second and third observation rows by $A$ and $B$, respectively, each required correction to a cell count is thus at most a polynomial times (14) divided by that cell's $W$. Uniformly at these cells
```math
\frac{C_{h'}W}{\binom Qv}\ \ge\space
w^{-O(1)}\binom v{h'}\ \ge\space
\exp(\Omega(R\ln w)). \qquad (16)
```
Indeed the balanced pairs are within two of the hypergeometric mode, or use falling factorials and the central binomial estimate, since $`s\le8w`$. Changing the graph total by one costs at most a polynomial. The ratio using tree and total graph binomials follows by expanding falling factorials with $`r\ge Q-2m`$ and $`v\le100w`$. Both $`h'`$ and $`v-h'`$ are at least $R$ eventually, while $`v\ge w/3`$. This proves the last bound by comparison with $`\binom vR`$.

Make the three signed **real** changes solving the observation equations. They have magnitude at most $`C_{h'}\exp(-\Omega(R\ln w))`$ by (14) and (16). Even for neighboring cells altered on different totals the sum of these errors is negligible in (15). Thus order is preserved and all graph differences of at least $`\Lambda`$ required for rounding still exceed $`\Lambda/2`$.

## 4. One deterministic increasing output

At every total use as the rounding cutoff the lesser of the available cutoffs, $`H_v^{\rm low}`$ from [the rare part](rare.md#3-paying-the-total) and $H$ once $`v\ge a+1+t`$. With no available cutoff leave $`U_h`$ unchanged. The cutoff is nonincreasing once it appears. Entries outside the allowed triangle are exactly $`U_h`$. Every graph step into its positive graph counts has at least the stated slack, and a step out to a larger graph count still has an allowed endpoint if the starting point is allowed. Thus [the integer rounding](layers.md#2-local-integer-rounding) preserves graph order and (2).

For the tree comparison, the changes from the rare part are negligible relative to $`U_h`$. The term involving $`b(s)`$ is at most $`2e^{-8L}C_h`$, the three-cell corrections are smaller still, and the added polynomial amounts and rounding errors occur only at tree ranks $`h\gg t`$. At these ranks $`C_h e^{-4L}`$ dominates every polynomial in $w$. With the bound after (5), all these changes fit within relative $`w^{-3}`$ of (3), taking $`f_h=0`$ below $H$ and $`f_h=f(i,l)`$ thereafter. Below $`2t`$ the entries are zero. Thus the sizes are legal and the shadow condition holds. Take the indicated initial segments and force rejection above the last active total. Ignoring the original suffix now gives both values of every named graph pin and the unpinned totals through the specified total exactly. No claim is made on any named tree bit.
