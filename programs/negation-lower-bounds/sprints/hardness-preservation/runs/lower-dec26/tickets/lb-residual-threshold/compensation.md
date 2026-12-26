# Simultaneously gaining an earlier input in many orders

Work under the assumptions of [the comparison lemma](compare.md), including the fixed constant $p$. Fix in advance a coordinate $j$ of word $i$. Consider a list of at most $Q$ nonempty sets $T$ of source coordinates excluding $`(i,j)`$. In the application each $T$ is the set of positions **earlier** than $`(i,j)`$ in one edge's weight order. They may overlap arbitrarily, including in other words.

For sufficiently large fixed constants $`\alpha,\beta`$ put $`u=\lceil\alpha\log_2 m\rceil`$, $`v=\lceil\beta c\rceil`$. Assume

```math
\begin{aligned}
\sum_T -\ln(1-(1-p)^{|T|})&=O(1),\\[0pt]
\#\{T:|T|\lt u\}&=O(\log m),\\[0pt]
\#\{T:u\le |T|\lt v\}&=O(c).
\end{aligned}\qquad (3)
```

The implied constants may depend on $`\alpha,\beta,p`$ and a fixed capacity gap. There is a choice in [equation (2)](compare.md#a-sparse-positive-against-many-negatives) with $`\phi(a)=j`$ and

```math
T\cap(N\setminus P)\ne\varnothing\quad\text{for every listed set }T. \qquad (4)
```

The event that the random $`R,Y`$ admit this choice has probability bounded away from zero. Thus we can also demand any further conditions on those random variables that hold with probability $`1-o(1)`$.

## Sets of size at least the upper cutoff

Use just the first $v$ positions in each such set in any fixed order. Fix one map $`\phi`$ and pull this subset back under its action, obtaining a fixed set $`T'`$ of $v$ positions in the $b$ words. We will make (4) hold **for all maps and all eligible supports** in this range. Regard a support $S$ as placed just in word $i$. Failure requires

```math
R\cap T'\subseteq S,\qquad
S\in\mathcal H,\qquad S\subseteq R_i\cup Y,\qquad |S\setminus R_i|\ge k/4. \qquad (5)
```

Here is the moment estimate used twice below. For a fixed set $H$ of at most $d$ positions, for $`0\lt\lambda\le1`$ and $`\lambda d\ge 2c`$,

```math
\Pr[|Y\cap H|\ge\lambda d]\le
\frac{\binom d c (k/m)^c}{\binom{\lceil\lambda d\rceil}c}
\le \left(\frac{2k}{\lambda m}\right)^c . \qquad (6)
```

Count contained $c$-subsets in expectation. Each specified subset has probability at most $`(k/m)^c`$ by choosing its distinct preimages and using polynomial interpolation. Positions outside the sampled word cannot be hit. We take $`d=v`$ or $k$ below and choose $`\beta\ge 4/p`$ so all applications satisfy the size condition for large $n$.

With probability $`1-\exp(-\Omega_p(v))`$, the number of mask hits on $`T'`$ lies between $`pv/2`$ and $`v/4`$ by binomial tails. If $`|S\cap T'|\gt v/2`$ in (5), then $Y$ must cover at least $`v/4`$ of $`T'`$. By (6) this costs at most $`(8k/m)^c`$.

In the remaining case $`pv/2\le |S\cap T'|\le v/2`$. There are at most

```math
m^c\left(\frac{4k}{p m}\right)^c
```

candidate supports. This is (6) for an **enumerating** uniform polynomial, counting all $`m^c`$ polynomials with multiplicity. For each fixed candidate, $R$ must avoid $`T'\setminus S`$ and $Y$ must hit at least $`k/4`$ positions of $S$. These two necessary conditions concern independent samples. Summing their product over the candidates gives at most

```math
m^c\left(\frac{4k}{p m}\right)^c (1-p)^{v/2}
\left(\frac{8k}{m}\right)^c
\le \left(\frac{32 k^2}{p m}\right)^c e^{-pv/2} . \qquad (7)
```

Since $`k^2/m`$ is bounded, choose $`\beta`$ large enough for (7) to be at most $`e^{-c}`$. The total failure probability per set and map is $`\exp(-\Omega_p(c))`$ or smaller. Now $`c/\log n\to\infty`$, so we can sum over $`Qm^2`$ choices. There was no conditioning on which support minimizes the comparison, on cofactor success or on the location of the deleted bit.

## Intermediate sizes

With probability $`1-o(1)`$, simultaneously for every $T$ with $`u\le |T|\lt v`$ and every map $`\phi`$, the mask $`R^\phi`$ hits $T$ at least $`p|T|/2`$ times. The error is at most $`O(cm^2)\exp(-pu/8)`$ by (3), small for sufficiently large $`\alpha`$.

For any fixed $S$ and $`a\in S\setminus R_i`$ consider the $`m-1`$ maps

```math
\phi_s(t)=j+s(t-a),\qquad s\in\mathbb F_m^\times .
```

The image of any position different from $a$ is uniform off $j$ under uniform $s$. Hence $`\mathbb E_s|P\cap T|\le k|T|/(m-1)`$, since $`(i,j)`$ is excluded and the rest of $P$ is within word $i$. By Markov's inequality at most $`2k/(p(m-1))`$ of the multipliers as a fraction can cover all the mask hits on one such $T$. Over all intermediate sets the bad fraction is $`O(ck/m)=o(1)`$. This is a deterministic bound once the simultaneous mask estimates hold, even for $`S,a`$ chosen later.

## Small sets

For $`|T|\lt u`$, require that the product mask meet each $T$. These increasing events have joint probability at least the product of their probabilities, which is at least some fixed $`\gamma\gt0`$ by (3). Positive association follows by conditioning on the last bit, using induction inside each condition and nonnegative covariance for two increasing functions of one bit. Iterate with the conjunction of earlier events. Over the other words $`R_{-i}`$ there is therefore probability at least $`\gamma/2`$ of conditional success probability at least $`\gamma/2`$.

Fix any such other words. Let $H$ be the union in word $i$ of the small sets, excluding all outside positions. Its size is $`O((\log m)^2)`$ and $`j\notin H`$. For each $`a\in\mathbb F_m`$, let $`Z_a`$ be the fraction of the $`m-1`$ maps above for which $`R^{\phi_s}`$ meets all small sets. The expectation over $`R_i`$ is at least $`\gamma/2`$ since each map permutes the product law. Two indicators are independent for disjoint preimages of $H$. For fixed $s$ at most $`|H|^2`$ multipliers have an intersecting preimage, by the ratios of nonzero differences from $j$. Consequently

```math
\mathrm{Var}(Z_a)\le |H|^2/(m-1),\qquad
\mathbb E\,\#\{a: Z_a\lt\gamma/4\}=O((\log m)^4)=o(k).
```

This also covers $`H=\varnothing`$, when the fraction is one. The second estimate follows from Chebyshev's inequality and summing over $a$. With probability $`1-o(1)`$ there are fewer than $`k/4`$ bad positions. Hence after $S$ is chosen one may choose $`a\in S\setminus R_i`$ with $`Z_a\ge\gamma/4`$. At most $`k|H|/(m-1)=o(1)`$ of the multipliers as a fraction put any point of $S$ into $H$, again by uniformity off $j$. All other successful small-set hits are gains outside $P$.

## Joint choice

The favorable outside words have probability bounded below. The small-set estimate loses $`o(1)`$ conditionally there. Remove the $`o(1)`$ mass of masks unsuitable for the comparison lemma. Given a remaining mask, the fresh image succeeds with probability at least $`2/3-o(1)`$. Subtract the **unconditional** large and intermediate failure probabilities. The remaining probability is bounded below. Choose the support, a good position and then a multiplier from the fraction at least $`\gamma/4-o(1)`$ satisfying all three ranges. This proves (4).
