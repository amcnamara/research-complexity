# Checking uniformity in the counts

This is my check of the [fixed-count argument](https://github.com/amcnamara/research-complexity/blob/a45e80db1d83e5301de6c5d34b55389c5f06ae89/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-many-receivers/comparison.md). I used the [boundary arguments](https://github.com/amcnamara/research-complexity/blob/a45e80db1d83e5301de6c5d34b55389c5f06ae89/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-many-receivers/edges.md) within the same pin. The estimates below explain why a single threshold suffices even when the receiver count grows arbitrarily fast. They also give a separate way to handle the logarithm.

## Normalization and pair order

A count below $K$ gives two zero probabilities. If all counts are full, the laws agree. Otherwise delete the full receivers. A remaining success already certifies spanning for the whole population. The common intersection stays the same and dropping requirements can only increase the redraw success. Thus a strict reversal persists through deletion. At most two receivers left means equality for the reduced task.

Use the pin's notation, with $`a=m_1\le b=m_2\le c=m_3\le\cdots\lt N`$ and $`D=N-K`$. Let $`s_m`$ be the success probability on $m$ independent rows and $`f_m`$ the fraction of spanning $m$-subsets in a realized matrix divided by $`s_m`$. Every score has mean one and is bounded by $32/9$ for $`m\ge K\ge2`$. The square case suffices, keeping the first two factors $`(1-1/2)(1-1/4)`$ and bounding the rest below by $3/4$. All scores are positive precisely on the event $G$ that the full matrix spans. Write

```math
C_{ij}=\mathbb E f_{m_i} f_{m_j}-1,\quad
V_m=\mathbb E(f_m-1)^2,\quad
\delta=1/s_N-1,\quad S=2^K-1,\quad F(j)=2^j-1 .
```

Subscripts on $C$ here denote receivers. For $`i\lt j`$ the order $`\delta\le V_{m_j}\le C_{ij}\le C_{1j}\le C_{12}`$ has two useful checks in [rank.md](https://github.com/amcnamara/research-complexity/blob/a45e80db1d83e5301de6c5d34b55389c5f06ae89/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-many-receivers/rank.md).

1. The binary character coefficient for rank $h$ and row support $A$ is $`(-1)^h P_m(A)/D_m(h)`$, where $`P_m(A)`$ is the inclusion probability and $`D_m(h)=\prod_{\ell=0}^{h-1}F(m-\ell)`$. After conditioning on inclusion and reducing the character to diagonal form, the first $`h-1`$ columns on the sampled positions vanish on the final tested coordinate with probability $`F(m-h+1)/F(m)`$. Only then is the next character mean nonzero, equal to $`-1/F(m-h+1)`$. This gives the recursion to one fewer coordinate and column.
2. At fixed rank, multiplying by $`P_m(A)D_N(h)/D_m(h)`$ changes the uniform character measure to the law supported on a random $m$-set. The normalizing ratio follows by counting ordered independent $h$-tuples in dimensions $m$ and $N$. The weight at support size $j$ is proportional to $`\binom mj`$ times a count independent of $m$. Increasing $m$ increases this support size in likelihood ratio order. The other receiver's multiplier decreases in size. This proves the covariance order by summing the squared full-matrix coefficients. The full count against itself gives $`\delta`$.

For a fixed overlap $j$ let $`c_{uv}(j)`$ be normalized pair excess at sizes $`u,v`$. Orthogonality retains exactly the characters supported on the overlap. The rank-one contribution is $`SF(j)/(F(u)F(v))`$. Dividing successive rank counts by their normalizers gives ratio at most $`2^{h-1}/F(h)\le2/3`$ for $`h\ge2`$. Thus

```math
S2^{-u-v}F(j)\le c_{uv}(j)\le6S2^{-u-v}F(j).
```

The constant six works down to dimension two. Also $`c_{uv}(j)/F(j)`$ increases for positive $j$. The weight per specified nonempty support is increasing in its size by copying a nonzero row, and a uniform nonempty subset grows stochastically with $j$. This second order justifies shortening an overlap after tilting. It is distinct from varying one reception count.

## Relative error in the moments

I checked the estimates for $`D\ge4`$. For a tested size $m$ put $`d=N-m`$. When $`d\le N^{1/5}`$, the excess variance on $G$ is

```math
\mathbb E[\mathbf1_G(f_m-1-\delta)^2]=V_m-\delta=o(\delta).
```

For disjoint omissions the rank terms versus the full masks have ratio at most one since $`(1-z)(1-2^{2d}z)\le(1-2^dz)^2`$ in the feasible factors. For an overlap $u$ of omissions, the upper rank bound costs at most $`6S2^{-N}2^u`$. The expectation of $`2^u`$ on $`u\gt0`$ is at most $`2(e^{d^2/N}-1)`$ by factorial moments. Since $`\delta\ge S2^{-N}`$, this is a relative estimate even for exponentially small failure probabilities.

Now take $`d\gt N^{1/5}`$. Write $`f_m-1=H-W`$ with $`-W`$ the rank-one part. I checked the following inputs to [log.md](https://github.com/amcnamara/research-complexity/blob/a45e80db1d83e5301de6c5d34b55389c5f06ae89/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-many-receivers/log.md).

* **Higher ranks.** If $`m\le N^{1/10}`$, the overlap $I$ of two $m$-sets has $`\mathbb E F(I)\ge m^2/N`$ and the part from $`I\ge2`$ is $`O((m^2/N)^2)`$ by binomial moments. This bounds all higher ranks. For larger $m$, $`V_m\le6\exp(-md/(2N))`$. The ratio of the rank-two term to rank one is $`O(2^{I-m})`$. With $`w=\min(m,d)`$, the mass tilted by $`2^I`$ at deficit $`u+1`$ divided by that at deficit $u$ is $`(m-u)(d-u)/(2(u+1)^2)`$. It exceeds two up to $`\lfloor w/4\rfloor`$ in the range used. Thus under the $`F(I)`$ tilt, deficit at most $`w/8`$ has exponentially small probability in $w$. This proves $`\mathbb E H^2=o(V_m)`$ and $`V_m=o(1)`$ uniformly.
* **Minimum-count weight.** In $`\mathbb E f_a W^2`$ the rank-one correction is nonpositive. A rank-two contribution uses two different directions and has union support. For a uniform $a$-set $A$ the sum $`\sum_{\varnothing\ne B\subseteq A}P_m(B)`$ is constant given its size. Thus its second moment equals its squared mean. The positive correction is at most $`F(a)C_{1j}^2/F(a-1)`$ when $`m=m_j`$. This is at most $`3V_aV_m=o(V_m)`$ by Cauchy–Schwarz and $`N-a\ge d`$. The bounded density then gives $`\mathbb E f_a(f_m-1)^2\le(1+o(1))V_m`$.
* **Fourth moment.** For a centered word statistic with character coefficients $`z_A`$ and variance $v$, the surviving ordered patterns are one direction, two pairs, a repeated direction with two related singletons, and four distinct directions summing to zero. Their counts are $S$, $`3S(S-1)`$, $`6S(S-1)`$ and $`S(S-1)(S-3)`$. The third expectation is bounded in absolute value by $`v^2`$ by translating supports by symmetric difference and applying Cauchy–Schwarz. The fourth equals $`\sum_A z_A^4`$ by orthogonality. For the rank-one statistic the four-distinct contribution relative to $`Sv`$ is at most the ratio of expected $F$ for four versus two overlapping sets. For $`m\le N^{14/25}`$ this is at most $`(m/N)^2`$. Above that threshold the pair tilt puts exponentially little mass below $`m^2/(2N)`$ by Jensen. A further subset gives an exponential factor at most $`\exp(-m^2d/(4N^2))`$ on the rest.

For the one-direction term I checked the rare-word estimates separately. When $`m\le N^{1/10}`$ the binomial tail outside $`N/2\pm N^{2/3}`$ is negligible against $`2^{-2m}m^2/N`$. Inside, the product of the $m$ successive avoidance probabilities is $`2^{-m}(1+O(mN^{-1/3}))`$. For larger $m$ and $`d\gt N^{14/25}`$ the exceptional mass $`2^{-N+O((N/m)\log^2 N)}`$ is negligible against $`2^{-N+d^2/N}(1-2^{-m^2/N})`$. Indeed $`d^2/N\ge N/4`$ below the midpoint and $`d^2/N\gt N^{3/25}`$ above it, where the error in the exponent is only logarithmic squared.

In the remaining band $`N^{1/5}\lt d\le N^{14/25}`$ the zero word is a real problem. The [unconditional obstruction](https://github.com/amcnamara/research-complexity/blob/a45e80db1d83e5301de6c5d34b55389c5f06ae89/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-many-receivers/fourth.md) explains why. After removing and centering its indicator as in the pin, the absolute word score is $`O(d/N+2^{-m})`$ and its variance is $`O(v)`$ since $`v\gg2^{-N}`$. Each nonconstant coefficient changes by $`O(2^{-N})`$, costing $`O(2^{-2D})`$ relative to $`Sv`$ in the fourth-power sum, up to the constant factor on the original sum. On $G$ the removed indicators are all zero, leaving a shift of order $`S2^{-N}`$ whose fourth power relative to $`Sv`$ is $`O(2^{-3D})`$. This proves the needed $`\mathbb E[\mathbf1_G W^4]=o(V_m)`$. The restriction to $G$ is essential here.

## A second check on the log loss

Here is a way to finish the lower comparison without needing a rate for the smallest positive score. Take $`x=f_a`$ and $`y=f_{m_j}`$. Extending a uniform smaller subset to a uniform larger one gives $`x\le4y`$. Set weighted logs to zero at zero weight. With $`w=\mathbf1_G W`$, [Loss.lean](Loss.lean) proves the following deterministic inequality in `Counts.away`.

```math
x\log y\ge x(y-1)-\frac{16}{17}x(y-1)^2-16H^2-20736w^4.
\qquad (1)
```

Indeed $`y\log y-y+1\ge(y-1)^2/9`$ for $`y\le4`$ as in [the sparse check](sparse.md). At $`y\ge17/18`$ this gives the first two terms. Below that point the loss is at most $`4(y-1)^2`$ by the weight bound. At positive weight $`y-1=H-w`$, so either $`(y-1)^2\le4H^2`$ or $`(y-1)^2\le4w^2`$ and $`4w^2\ge1/18^2`$. This gives the two error terms.

Taking expectations for $`N-m_j\gt N^{1/5}`$ gives $`\mathbb E f_a\log f_{m_j}\ge(1/17-o(1))C_{1j}`$. The pin's Taylor estimate yields a larger leading fraction, but any fixed positive fraction suffices in the cases using this coarse bound.

Near the full count put $`t=1+\delta`$. Let $q$ be a unit-mass density supported on $G$ with $`q\le16y`$. The choice $`q=f_a`$ works for every $`j\ge2`$. For $`j\ge3`$ the choice $`q=f_a f_b/(1+C_{12})`$ works too by the same subset extension and the score cap. Apply `Counts.near` on $G$, using $`\log(y/t)\ge1-t/y`$.

```math
\mathbb E_q\log y\ge
\log t+\frac{\mathbb E_q y-t}{t}-\frac{16}{t}(V_{m_j}-\delta).
\qquad (2)
```

For $`q=f_a`$ this is at least $`C_{1j}/t-o(\delta)`$ since $`\log t\ge1-1/t`$. Here $`1/t\ge15/16`$ and $`1/t\to1`$ if $`D\to\infty`$. For the second density it suffices that $`\mathbb E_q y\ge1`$, giving a lower bound of $`-o(\delta)`$.

To check that last inequality, fix the three masks. Fix also the rows in the first two but absent from the third. Restrict the third matrix to the kernel of those fixed rows. Given this matrix, the first two tests complete independently on that kernel. Their probabilities increase with inclusion of the restricted image, since each uses the dimension after a coordinate projection. Given the dimension the image is uniform by invariance under invertible operations on the third receiver's row coordinates. Under success of the third receiver it is uniform of maximal dimension, which dominates by coupling nested initial segments of a uniform basis. This conditioning is independent of the fixed rows. Averaging gives the required comparison, since the third marginal success is constant across its masks at the specified count.

## Thinning and the final comparisons

Write $U$ for original joint success divided by the product of marginals, minus one, and $B$ for the corresponding redraw excess, as in the pin. Put $`A_*=\sum_{j\ge2}C_{1j}`$ and $`P=C_{12}`$. Conditional independence of masks given the original matrix and $`z-1\ge\log z`$ on the positive support give

```math
U\ge(1/17-o(1))A_*,
\qquad
B\le\sum_{i\lt j}\beta_{ij}C_{ij}.
```

The first error is uniform before summation. The second bound is [thin.md](https://github.com/amcnamara/research-complexity/blob/a45e80db1d83e5301de6c5d34b55389c5f06ae89/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-many-receivers/thin.md), with the following checks.

* For a fixed common size all private completion probabilities are increasing in common rank. Telescoping the product in the two-copy formula for covariance gives only nonnegative pair terms. Bounding the unused factors by their maxima gives the displayed upper bound with the pin's $`\beta_{ij}`$.
* Tilt only the two masks by normalized pair excess at their overlap. The remaining masks are still independent. At current common size $u$ a mask with $d$ omissions removes $h$ points. The step costs at most $`F(u-h)M/F(u)`$, where $M$ is the maximum normalized score at size $`u-h`$. The generating function of $h$ is bounded by $`(1-(1-z)u/N)^d`$ for $`0\le z\le1`$ by sampling without replacement. For $`K,D\ge4`$, $`(1/K+1/D)\log(32/9)\lt1/3`$ eventually, uniformly by convexity at the endpoints. Thus $`\log M\le ud/(3N)`$ by the column product and $`2^{D-d}\ge D/d`$. This leaves contraction $`e^{-ud/(6N)}`$ and, separately, a bound of one even with only $`2^{-4h/5}`$ in place of $`2^{-h}`$. The mean retained fraction also gives $`(32/9)(N-d)/N`$.
* At $`K=2,3`$ the same log bound holds for counts at least eight since $`2^m(N-m)`$ is nondecreasing to $`m=N-1`$. For smaller counts and $`u\le10`$ use the survival probability at most $`70/N`$ and the absolute score cap. The zero-size indicator must be kept here. At $`u\gt10`$ the cap alone gives the log bound for large $N$.
* For a pair with both counts at least $`\epsilon N`$, its tilted starting overlap is at least $`\epsilon^2N/2`$ except with exponentially small probability by the pair bounds and Jensen. Any designated additional mask with $d$ omissions then gives attenuation $`e^{-\gamma d}+O(e^{-\gamma N})`$ for $`\gamma\gt0`$ depending on $`\epsilon`$. To bound many steps, either all sizes stay above $`\epsilon^2N/4`$ or the reserved factors $`2^{-h/5}`$ already cost exponentially little. This gives $`e^{-\gamma(L-2)}+O(e^{-\gamma N})`$ after decreasing $`\gamma`$ if needed.

Suppose strict reversals exist at unbounded $N$. The bound $`B/P\le L^2 e^{-(L-2)/(6N)}`$ rules out $`L\gt N^3`$ eventually. Take converging subsequences of the first three counts divided by $N$. Call a count small here if its ratio tends to zero.

1. **Three small counts.** For each $j$ the sum of $`\beta_{ij}`$ over $`i\lt j`$ tends to zero uniformly. A pair with $`i\le3`$ leaves another small mask outside it. For $`i\ge4`$ with $`m_i\le N/8`$ use receiver one and then factors at most $4/9$ from indices two through $`i-1`$. The remaining pairs are dense and receiver one alone costs exponentially little. Thus $`B=o(A_*)`$.
2. **Two small counts.** Keep the exact first pair. All other failures and pair terms cost $`O(L^2 S2^{-c})=o(P/N)`$ since $`P\ge S2^{-a-b}ab/N`$. At least one further nonfull mask gives $`\beta_{12}\le1-1/(12N)`$ eventually. This beats the error.
3. **One small count.** Let $`w=\sum_{j\ge2}(1-s_{m_j})\le LS2^{-b}`$. Conditional on first success the failure probability at $j$ is $`1-s_{m_j}-s_{m_j}C_{1j}`$. The union bound and normalization give $`U\ge A_*-6w^2`$ for $`w\le1/2`$. Here $`w^2/P\le L^2 S2^{a-b}N/(ab)=o(1/N)`$. Pairs excluding the first receiver are exponentially attenuated relative to $P$ and every remaining factor loses at least $`1/(12N)`$. This justifies use of the small margin without charging a second copy of the first receiver.
4. **No small counts.** The many-step bound rules out $`L\to\infty`$. For fixed $L$ put $`d_i=N-m_i`$. If $`d_3\to\infty`$, every pair is attenuated to $`o(P)`$. With bounded $`d_3`$ and diverging $`d_2`$, only the first pair matters. Use (2) under the second density and sum the fixed number of remaining log costs to get $`U\ge P-o(P)`$. With only $`d_1`$ diverging, use (2) under the first density to get $`U\ge(1-o(1))A_*`$. The corresponding leading redraw terms in both cases have a factor bounded away from one, since a third nonfull mask is available.
5. **All omissions bounded.** Then $`C_{ij}=(1+o(1))\delta`$. For one, two and three omissions the score caps are $8/7$, $4/3$ and $2$. For more use $32/9$. Multiplying by the expected factor $`2^{-h}`$ gives at most $`4/7+o(1)`$ per step. Relative to $`(L-1)\delta`$ the redraw excess is bounded above by $`(L/2)(4/7)^{L-2}+o(1)\le6/7+o(1)`$. The original excess is at least $`15/16-o(1)`$ in these units by (2).

Passing to further subsequences with each integer parameter fixed or tending to infinity as needed exhausts the possibilities. Every case contradicts a strict reversal. The [boundary checks](review.md#boundary-checks) handle $`K=1`$ and $`D\le3`$.
