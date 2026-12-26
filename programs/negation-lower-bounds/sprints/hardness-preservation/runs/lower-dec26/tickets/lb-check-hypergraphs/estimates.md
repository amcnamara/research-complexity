# Checking the supply of background edges

This note derives [links (7)–(8)](https://github.com/amcnamara/research-complexity/blob/b13a690b45258a88d2ca28d03e2f111788923dee/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/links.md) for the [comparison under review](review.md). Use $`r\ge2`$ fixed. All original edge sets are distinct, have sizes in $`[2,r]`$ and are fixed independently of the row experiment. A witness $W$ of size at most $k$ may be chosen using all the original data, including the product set $R$ of fixed density $u$. A fresh uniform invertible affine map on $`\mathbb F_m`$ gives $`E=W'`$ and $`R'`$. Use the pinned scales

```math
D=\lceil128ru^{-2r}\ln m\rceil,\quad L_0=D^{12r^2},\quad
\theta_0=\frac{u^r}{4D^{r-1}},\quad C=4u^{-r}.
```

## Sparse witnesses by degree levels

I checked the load argument in (2)–(3). Above degree $`rM^{1-1/r}`$ in a family with $M$ edges, fewer than $`M^{1/r}`$ vertices reach that degree, by the degree sum. At a minimum-degree endpoint the other vertices come from this set, so there are at most $`\sum_{j=1}^{r-1}M^{j/r}`$ possible assigned edges. Ties are harmless. The resulting prefix estimate follows by telescoping the sorted loads.

Here is an independent reduction that avoids assigning edges. Write $`A_i=\{v:\deg(v)\gt i\}`$. Fix $`\theta_0\le\theta\le1`$ with $`\theta^2 M^{1/r}`$ sufficiently large depending on $r$. Set $`s_0=\lfloor\theta M^{1/r}/(4r)\rfloor`$ and let $a$ be the first index with $`|A_a|\lt s_0`$. There are at most $`(r+1)s_0^r\le\theta M/4`$ edges inside $`A_a`$, by summing the counts of subsets at each allowed size. Every other induced edge meets $`E\setminus A_a`$. If all earlier levels have hit fraction at most $`\theta/(2r)`$, their contribution is bounded by

```math
\sum_{v\in E\setminus A_a}\deg(v)
\le\sum_{i\lt a}|E\cap A_i|
\le\frac{\theta}{2r}\sum_{i\lt a}|A_i|
\le\theta M/2 .
```

Thus $`e_H(E)\ge\theta M`$ forces a level of at least $`s_0`$ vertices with larger hit fraction. [Layers.lean](Layers.lean) proves this for finite families of sets in `richLevel`, with the scale inequality explicit.

Sort by decreasing degree and round the rich prefix length up to a power of two $b$. Then $`s_0\le b\lt4rk/\theta\lt m`$ eventually and the enlarged prefix has more than $`\theta b/(4r)`$ hits. Fix the original data. Each inverse affine map giving these hits determines a different line on the grid of this prefix times $W$. If $N$ lines qualify, ordered pairs of distinct hits give $`N=O_r(k^2/\theta^2)`$ because each pair determines at most one line.

For ordered grid side lengths $`a_1\le a_2`$, we have $`a_1N=O_r(k^3/\theta^2)=o(m^2)`$ since $`k=\Theta(\sqrt m)`$ and $`1/\theta`$ is polylogarithmic. For $`a_1a_2^2\le N^3`$ these are the hypotheses of [Stevens and de Zeeuw, v4, Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3) in characteristic $m$. I take this [published theorem](https://doi.org/10.1112/blms.12077) as a premise. Exchanging axes if needed gives

```math
\frac{\theta bN}{4r}\ll a_1^{3/4}a_2^{1/2}N^{3/4}+N
\ll_r b^{3/4}(k/\theta)^{1/2}N^{3/4}+N .
```

Absorb the linear term using the lower bound on $`\theta s_0`$ and raise to the fourth power. This yields $`N\ll_r k^2/(\theta^6 b)`$. Otherwise $`N\ll_r (bk^2/\theta^2)^{1/3}\ll_r k^2/(\theta^2 b)`$ by the upper bound on $b$. Summing the weaker bound over dyadic sizes and dividing by $`m(m-1)`$ proves

```math
\Pr[e_H(E)\ge\theta M]\ll_r\frac{\theta^{-7}}{m M^{1/r}}.
\qquad (2)
```

For $`M\gt L_0`$, $`\theta_0^2 M^{1/r}\gg_{u,r}D^{10r+2}`$. Over $`O(mD^r)`$ predetermined families and a fixed number of rows the error is $`O_{u,r}(D^{r+7(r-1)-12r})=o(1)`$. This calculation needs the inverse map to be fresh even when $W$ depends on $R$.

## Link degrees and the two inequalities in (7)

At a step with $`M_i\gt L_0`$ select a largest qualifying nonempty core $S$ of size $`s\lt r`$ occurring in $`d\gt M_i/D^s`$ edges. Removing those edges shrinks the count by a factor at most $`1-1/D^{r-1}`$. There are $`O_r(D^{r-1}\ln m)=O_r(D^r)`$ steps since initially $`M\le r m^r`$. Ties, stopping and every residual can be fixed without looking at the sample. Once a singleton is removed it cannot recur.

The link removes $S$ from each incident edge. This is injective on that family, including when an edge equals $S$ and gives the empty set. A vertex outside $S$ has link degree equal to the number of edges through it and $S$. If $`s\le r-2`$, maximality bounds this by $`M_i/D^{s+1}\lt d/D`$. If $`s=r-1`$, at most one edge contains that extension by simplicity and $`M_i\gt D^r`$. Vertices in $S$ have degree zero. This verifies the premises of [the pinned `diffuse` lemma](https://github.com/amcnamara/research-complexity/blob/b13a690b45258a88d2ca28d03e2f111788923dee/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/Link.lean) even for mixed sizes. If the terminal family still has more than $`L_0`$ edges, failure of the singleton test bounds every degree by $`M_*/D`$.

For a fixed family of $Q$ edges of size at most $r$, expose an arbitrary fixed set $A$ outside which each degree is at most $`Q/D`$. Given that exposure, the remaining bits of $`R'`$ are independent. Changing bit $x$ changes the count $Z$ by at most its degree $`d_x`$. Then

```math
\sum_{x\notin A} d_x^2\le (Q/D)\sum_x d_x\le rQ^2/D .
```

I used the standard bounded differences inequality. For completeness, on revealing a bit the centered increment of the conditional mean has range of length at most $`d_x`$. Under any exponential tilt its variance is at most $`d_x^2/4`$ by bounding squared distance from the midpoint. This bounds the second derivative of the conditional log moment generating function. Integrating twice from zero bounds that function by $`\lambda^2 d_x^2/8`$. Iterating over bits and optimizing the exponential bound at deviation $`u^rQ/4`$ gives lower-tail probability at most $`\exp(-u^{2r}D/(8r))\le m^{-16}`$ for $`Q\gt0`$. With no varying bits the tail is empty. The bound is uniform in the exposure, so averaging suffices.

On each link and each large terminal family take $`A=\varnothing`$. Every edge contributes at least $`u^r`$ to the mean, even an empty link edge. Thus the background supplies at least $`3u^rQ/4`$ outside the tail. Combine with (2) for the **residuals** to get the two comparisons

```math
\begin{aligned}
e_{H_i}(E)&\lt\theta_0M_i\lt u^r d_i/2\le e_{\mathcal L_i}(R'),\\[0pt]
M_*\gt L_0&\ \Longrightarrow\ e_{H_*}(E)\lt\theta_0 M_*\le e_{H_*}(R').
\end{aligned}\qquad (7)
```

Here $`d_i\gt M_i/D^{r-1}`$ and $`\mathcal L_i`$ is the selected link. The number of tail events is $`O(mD^r)`$, including one auxiliary family per original slot below. No union over assignments of exposed bits is needed. Conditioning on a core being retained could bias the sample. These bounds are simultaneous before that choice.

## Local exposure for (8)

Let $F$ contain $`Q\gt Cb`$ edges, all avoiding the proposed deletion point. Take $A$ to consist of points of degree above $`Q/D`$. Their number is at most $`rD`$ by summing degrees. The point to delete is absent from $A$. Conditional on $`R'\cap A`$, the mean is

```math
\mu=\sum_{e\in F} [e\cap A\subseteq R']u^{|e\setminus A|}.
```

It increases with the exposed bits, is bounded by $Q$ and has expectation $`\sum_{e\in F}u^{|e|}\ge u^r Q`$. Require $`\mu\ge u^rQ/2`$. Since $`\mathbb E\mu\le u^rQ/2+Q\Pr[\mu\ge u^rQ/2]`$, the test passes with probability at least $`u^r/2`$. The global lower-tail bound now gives $`Z\ge u^rQ/4\gt b`$. [Exposure.lean](Exposure.lean) proves the support and squared degree bounds, monotonicity, upper bound, mean identity and mass inequality given the inclusion probabilities of sets inside $A$. The conditional distribution and concentration arguments above are by hand.
