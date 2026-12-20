# Tolerant identity and six-cycle recognition under local privacy

VALUE · `j20-value-private-hull` · 20 December 2026 · starting `86acc4366`

## Result

An unknown distribution $p$ has $k$ cells. Each fresh iid observation is held by a separate observer. The referee may use public coins and previous answers to choose a channel before the next observation. For each history and public tape the channel must satisfy $`W(A\mid i)\le e W(A\mid j)`$ for every pair of inputs and every measurable output event $A$. There is one response per observation. Local computation is free. TV means half the absolute-sum distance.

**For any fixed $`0\lt a\lt b\lt 1`$, distinguishing TV from uniform at most $a$ versus at least $b$ with success $`2/3`$ takes**

```math
 \Theta_{a,b}\left(\frac{k^2}{(\log k)^3}\right)
 \qquad (1)
```

**observations.** The same rate holds for worst-case known-reference identity testing and for distance to the entire [six-cycle tilt hull](j20-depend-cycle-law-final.md#result) on $`k=m+1`$ diagonal counts. The hull lower bound allows restriction to a fixed interior interval of linear size. The lower bounds allow sequential interaction and arbitrary response alphabets. The upper bounds use **one private bit per observation with public coins and no interaction**. They estimate the distances to fixed additive accuracy, simultaneously over all candidate mixtures for the hull. Constants may depend on the accuracy.

The two difficulties are different. A one-bit equality probe [without privacy](j20-value-one-bit-hull.md) estimates a rare mass with small variance. Local privacy changes this noise scale. The upper bound estimates powers of many small probabilities together. For the converse, changing one unnormalized mass changes the normalization of every other probability and the distribution of all subsequent questions. We control both changes.

## Upper bound

### Public signs and three independent batches

For each observation $X$ draw a fresh vector $R$ of independent uniform signs publicly. Report a sign $D$ of conditional mean $`\gamma R_X`$ with $`\gamma=1/3`$, using independent private coins. At fixed signs the likelihood ratio is at most two. The referee uses $`Y_i=DR_i/\gamma`$ for every cell. Then

```math
 |Y_i|=3,\qquad \mathbb E Y_i=p_i,\qquad
 \mathbb E Y_iY_j=0\quad(i\ne j).
```

Fix a sufficiently small absolute $`c\gt0`$ and let $`L=\lfloor c\log k\rfloor`$. Work at large $k$. Put $`r=\tau L^2/k`$ for a small fixed $`\tau\gt0`$ to be chosen. Use two batches of $`T_0=\lceil A\log k/r^2\rceil`$ observations each and a third divided into $L$ groups of $`T=\lceil9/r^2\rceil`$ observations each. This totals $`O_\tau(k^2/\log^3 k)`$.

The first batch selects as light the cells whose empirical means are at most $`r/2`$. By Hoeffding and a union bound, with probability $`1-o(1)`$ all first-batch errors are at most $`r/4`$ for a sufficiently large absolute $A$. Condition on such a first batch. Light masses are at most $r$ and at most $`4/r`$ cells are heavy. On heavy cells use the second batch's empirical means clipped to $`[0,1]`$. Their total expected absolute error is at most $`12/(r\sqrt{T_0})=o(1)`$. This bounds their total error in overlap with **any** candidate by the same quantity.

### Polynomial approximation for a light cell

For $`0\le u\le1`$ there is a polynomial $`P_u(x)=\sum_{h=0}^L a_h(u)x^h`$ with

```math
 \left|P_u(x)-\min(x,u)\right|
 \le C\left(\frac{\sqrt{x}}L+\frac{1}{L^2}\right)
 \quad (0\le x\le1),\qquad
 \sum_h |a_h(u)|\le C_0^L . \qquad (2)
```

This is a pointwise Jackson estimate, as used for local moments by [Han, Jiao and Weissman, Lemma 22](https://arxiv.org/pdf/1802.08405#page=18). Here is a direct construction. With $`x=(1+\cos\theta)/2`$, convolve the even periodic function $`\min(x,u)`$ with the probability kernel proportional to

```math
 \left(\frac{\sin(d t/2)}{\sin(t/2)}\right)^4,
 \qquad -\pi\le t\le\pi,\quad d=\lfloor L/2\rfloor+1 .
```

It is a trigonometric polynomial of degree $`2(d-1)`$. The integral before normalization is at least a constant times $`d^3`$ on $`|t|\le1/d`$. The integrand is at most $`C\min(d^4,|t|^{-4})`$, so the normalized first absolute and second moments are $`O(1/d)`$ and $`O(1/d^2)`$. The change in $x$ under a shift $t$ is at most $`\sqrt x |t|+t^2/4`$ by Taylor. The minimum is one-Lipschitz, proving the error bound. The convolution stays between zero and one, and has cosine coefficients bounded by two. Writing $`\cos(j\theta)=T_j(2x-1)`$, the Chebyshev recurrence bounds the sum of absolute power coefficients of this term by $`7^j`$ by induction. This gives (2) with an absolute $`C_0`$. The coefficients depend continuously on $u$.

For a candidate law $q$, use $`x_i=p_i/r`$ and $`u_i=\min(1,q_i/r)`$ on light cells. Replacing $`\min(p_i,q_i)`$ by $`rP_{u_i}(x_i)`$ has total error at most

```math
 C\left(\frac{\sqrt{kr}}L+\frac{kr}{L^2}\right)
 =C(\sqrt\tau+\tau) . \qquad (3)
```

Here $`\sum_i\sqrt{p_i}\le\sqrt k`$. This is where nonnegativity and the known endpoint zero improve the attainable scale. A uniform approximation guarantee of order $`1/L`$ alone would be insufficient.

### Many powers from the same private bits

Let $`A_{it}`$ be cell $i$'s empirical mean in group $t$ of the third batch divided by $r$. Put $`Z_{ih}=\prod_{t=1}^h A_{it}`$ including the empty product. On light cells

```math
 \mathbb E Z_{ih}=x_i^h,\qquad
 \mathbb E Z_{ih}^2\le2^h,\qquad
 \mathbb E Z_{ih} Z_{j\ell}
 =x_i^h x_j^\ell (1-1/T)^{\min(h,\ell)}\quad(i\ne j). \qquad (4)
```

Indeed $`\mathrm{Var}(A_{it})\le9/(Tr^2)\le1`$. In a common group the diagonal-in-time terms of the product of averages for different cells vanish in expectation. The remaining pairs of times are independent. This gives (4) by group independence, and absolute covariance at most $`L/T`$. The calculation is conditional on the pilot and does not assume independent reports for different cells.

Estimate the light overlap by $`r\sum_{i,h} a_h(u_i) Z_{ih}`$. For one fixed known reference, its variance is bounded by

```math
 r^2 C_0^{2L}\left(k2^L+k^2 L/T\right)=o(1).
```

Use Cauchy–Schwarz within each cell and (4) across cells. Choose $c$ small enough that $`(C_0\sqrt 2)^L\le k^{1/8}`$. This proves the known-reference upper bound by taking $`\tau`$ sufficiently small for the fixed accuracy and then taking $k$ large. TV is one minus overlap.

### Simultaneous control over the hull

For the six-cycle columns $`H_b(i)\propto\binom mi^3 b^{3i}(m-b)^{3(m-i)}`$, include the endpoint point masses and use integer parameters $`0\le b\le m`$. At any fixed $`\xi\gt0`$, the [weighted variation estimate and partition](j20-value-one-bit-hull.md#a-common-partition-for-every-candidate) `558c2297e` give $`J=O_\xi(\sqrt k)`$ bins. Flattening any candidate mixture within the bins moves it by TV at most $`\xi`$. This uses the bound $`\sup_{b,i} H_b(i)\sqrt{1+\min(i,m-i)}=O(1)`$ and unimodality before mixing. It does not require the unknown law to be flat.

Evaluate the estimator on the flattened candidates. The light coefficients are now constant within each bin. For a bin with $s$ light cells the expected absolute centered sum of its degree $h$ estimates is at most $`\sqrt{s2^L}+s\sqrt{L/T}`$ by (4). Sum over powers and bins, using $`\sum\sqrt s\le\sqrt{Jk}`$. Even with the supremum over all flattened candidates **inside** the expectation, the centered light error is bounded by

```math
 r(L+1) C_0^L\left(2^{L/2}\sqrt{Jk}+k\sqrt{L/T}\right)=o(1). \qquad (5)
```

Take $`\xi`$ and (3) smaller than one quarter of the desired accuracy each. Markov controls the remaining uniform errors. Minimizing the continuous estimated distance over the compact simplex therefore estimates minimum TV to the original hull. Approximate minimization to smaller fixed slack also suffices. This argument charges samples and allows free processing. It supplies no bit complexity for optimization.

## Lower bound against adaptive private channels

### A transcript comparison with dependent answers

Fix a base law $P$ on the input alphabet and two laws $`P_+,P_-`$. Consider input law $`P+x(P_+-P_-)`$ for scalar $x$ where it is a probability. Write $`\mathbb P_0`$ for the transcript law from $N$ fresh base draws, including all public coins. For the channel chosen at history $h$ and step $t$ write $`Q_t^0,Q_t^+,Q_t^-`$ for its output kernels under the three input laws. The local privacy inequality also holds between any two such mixtures. Along the base path define

```math
 D_t=\frac{d(Q_t^+-Q_t^-)}{dQ_t^0}(Y_t).
```

Equivalently take the derivative after adjoining the common base history distribution to all three kernels, which avoids any need to select a density separately for every history. Relative to the past, $`D_t`$ has conditional mean zero and $`|D_t|\le M=e-1`$ almost surely. Indeed each of the two nonnegative densities is at most $e$ times the other, and at most $e$ relative to the base. By induction the transcript likelihood for input parameter $x$ is $`\prod_{t=1}^N(1+xD_t)`$. For the induction, multiply the joint history-and-answer density by the already obtained history likelihood. The question may depend on history but uses the same protocol under both laws.

For two priors on $x$, let $`c_j`$ be their difference of moments of order $j$ including $`c_0=0`$. The likelihood difference is

```math
 G_N(c)=\sum_{J\subseteq [N]} c_{|J|}\prod_{t\in J}D_t .
```

In fact for arbitrary real coefficients,

```math
 \mathbb E_0 G_N(c)^2\le \sum_{j=0}^N\binom Nj M^{2j}c_j^2,\qquad
 \mathrm{TV}(\text{transcript mixtures})
 \le \tfrac12\sqrt{\mathbb E_0 G_N(c)^2}. \qquad (6)
```

The second inequality uses the moment differences. To prove the first, write $`G_N(c)=G_{N-1}(c)+D_N G_{N-1}(c^+)`$ where $`c^+_j=c_{j+1}`$. Conditional expectation kills the cross term. Bound the second term using $`M^2`$ and apply induction and Pascal's identity. There is no assertion of orthogonality for arbitrary distinct subsets of times.

[Issartel, Theorem 3, equation (21)](https://arxiv.org/pdf/2611.25063v1#page=15) gives the corresponding binomial moment bound for product output mechanisms and independent perturbations of fixed-mass pairs. In that setting (6) applies at each replacement of one pair, taking the two input point masses at its coordinates and scaling $x$ by the pair parameter. Averaging the other coordinates and telescoping gives the same bound under sequential interaction. Here we also need to change the total unnormalized mass, which changes the perturbation parameter.

### Exact normalization

Suppose one coordinate has unnormalized weight $u$ and all other coordinates have fixed total weight $S$. Divide by $`S+u`$. Take $P$ to be the other coordinates normalized by $S$, $`P_-=P`$, and $`P_+`$ to be the distinguished point mass. Thus $`x=u/(S+u)`$.

Suppose two laws on $`[0,B]`$ match all moments through order $L$ and $`S\gt2B`$. Although the moments of $x$ need not match, their differences satisfy

```math
 |c_j|\le 2^{-L}\left(\frac{2B}{S-2B}\right)^j,\qquad j\ge1. \qquad (7)
```

Indeed expand $`(u/S)^j(1+u/S)^{-j}`$ into powers of $u$. Terms through degree $L$ cancel. For each remaining term, degree $`h\ge L+1`$, the difference of moments is at most $`2B^h\le2^{-L}(2B)^h`$. Summing the absolute coefficients at $`2B`$ replaces the plus sign in the denominator by a minus sign. This also handles $`j\gt L`$. By (6), the TV for replacing this one random weight is bounded by

```math
 2^{-L-1}\exp\left(\frac{NM^2}{2}
                  \left(\frac{2B}{S-2B}\right)^2\right). \qquad (8)
```

### Two nearly opposite distances with matching moments

We use the support-size construction underlying [Wu and Yang, Lemma 5](https://arxiv.org/pdf/1504.01227v2#page=21). Here is an explicit version to fix all constant tolerances. Given any small fixed $`\delta\gt0`$ and integer $`L\ge2`$, there are random variables $`U_0,U_1`$ with mean one on $`\{0\}\cup[1,B]`$, $`B=A_\delta L^2`$, matching powers through $L$, with

```math
 \Pr(U_0\gt0)\ge1-\delta,\qquad \Pr(U_1\gt0)\le\delta. \qquad (9)
```

Choose $`d\gt1/\delta`$. Interpolate at the $L$ extrema of the degree $`L-1`$ Chebyshev polynomial mapped to $`[d,B]`$. Write $`y_j`$ for the nodes in increasing order, and $`\ell_j`$ for their Lagrange evaluation weights at one. They sum to one and alternate in sign starting with positive, by the interpolation product formula. Thus their absolute sum is the absolute value of the interpolated Chebyshev polynomial at one,

```math
 \sum_j|\ell_j|=\cosh\left((L-1)\mathop{\mathrm{arcosh}}\nolimits
       \left(1+\frac{2(d-1)}{B-d}\right)\right).
```

This is uniformly as close to one as desired by taking $`A_\delta`$ large, since $`\mathop{\mathrm{arcosh}}\nolimits(1+t)\le\sqrt{2t}`$. The signed measure $`\delta_1-\sum_j\ell_j\delta_{y_j}`$, using subscripts for point masses, annihilates powers through $`L-1`$. Normalize its positive and negative parts separately by their equal mass $`(1+\sum|\ell_j|)/2`$. The first probability now has mass at least $`1-\delta`$ at one and the second is supported above $d$. Divide each nonzero probability weight by its location and fill the remaining mass at zero. The resulting variables have (9), mean one and matching moments through $L$.

For each prior draw $k$ independent weights of the corresponding law, then normalize exactly by their total. Use any default probability on the event of zero total. Write $`L=\lceil 4\log_2 k\rceil`$. The total divided by $k$ converges in probability to one by bounded variance at most $B$ per cell, and the fraction of nonzeros concentrates at the corresponding probability in (9). Before normalization the overlap of weights divided by $k$ with uniform is exactly this fraction, because positive weights are at least one. Normalization changes the overlap by at most the absolute error of the total divided by $k$ from one. Consequently the two distances from uniform are at most $`\delta+o(1)`$ and at least $`1-\delta-o(1)`$ respectively with probability tending to one.

Replace the weight priors coordinate by coordinate. In each comparison condition on all unchanged weights, whose sum $S$ is below $`k/2`$ with probability at most $`\exp(-\Omega(k/B^2))`$ by Hoeffding, uniformly in the hybrid. Otherwise apply (8). For

```math
 N\le c_\delta k^2/(\log k)^3
```

and small enough $`c_\delta\gt0`$, the exponent in (8) is at most $`\log k`$ for all large $k$, since $`B=O_\delta((\log k)^2)`$. Summing all $k$ TV bounds gives $`o(1)`$. A test with success $`2/3`$ would give a difference in acceptance probabilities at least $`1/3-o(1)`$ upon taking $`\delta\lt\min(a,1-b)`$. This proves (1) for uniformity and the worst-case reference. The reference is known, and the lower bound does not assert hardness for every reference.

### Passing to the six-cycle problem

Use the two priors on $`k'=\Theta(k)`$ interior cells and map them by one random bijection to the fixed interior interval. By [the random relabeling comparison (1)](j20-value-hull-test.md#one-randomly-relabeled-experiment) `ce0d4f03c`, the minimum TV to **all** columns mixed together differs from the original distance to uniform by $`o(1)`$ with probability tending to one, uniformly for every fixed histogram before relabeling. The same bijection acts on all records. Composing the local channels with any fixed bijection preserves their privacy inequality. The lower bound therefore holds after averaging over the bijection as well. In particular it applies at $`a=0.01`$, $`b=0.1`$ over the balanced interior class.

## What this changes

[Acharya, Canonne, Liu, Sun and Tyagi, v5, Corollaries 3 and 7](https://arxiv.org/pdf/2007.10976v5#page=7) give interactive local privacy lower bounds for learning and exact-null uniformity. With privacy one and fixed small error the respective rates are quadratic and linear. At **positive fixed tolerance**, (1) puts recognition within a factor of order $`(\log k)^3`$ of learning while still strictly subquadratic. Neither the linear non-tolerant testing rate nor the [clean tolerant rate](j20-synth-hull-estimation.md) `6529ea72e` gives the private tolerant rate.

The learning comparison holds even on the two hull promises. Averaging $Y$ over order $`k^2`$ samples gives small constant TV after positive-part clipping and normalization, by expected absolute-sum error at most $`3k/\sqrt N`$ before clipping. For the lower use [the adjacent perturbations](j20-value-one-bit-hull.md#one-family-forces-both-lower-bounds) on $`2h=\Theta(k)`$ interior cells with amplitude $`\rho=3/4`$. Every sign vector is far. Flipping one sign changes the output kernel at fixed history by $`(\rho/h)(W_i-W_j)`$ for two input cells. Relative to the neighbor output law the density change is bounded by $`M\rho/h`$ by privacy. Thus each neighboring transcript KL is at most $`N(M\rho/h)^2`$ by the chi-square bound and chain rule. The same paired decoding argument as in that record forces quadratic samples even for TV $`0.05`$ with success $`2/3`$.

Under uniformity within types, a full-word private channel induces a count channel by averaging over the type. Privacy holds between the averages, and count channels also act on words. The observation costs coincide. At whole-word TV $`0.05`$, the requested near and far thresholds distinguish at most $`m+1`$ visible quadratic labels from exponentially many by [DEPEND](j20-depend-cycle-law-final.md) `2eaddf1a3` and [CHECK](j20-check-cycle-law.md) `8bec1a65e` under their interior hypotheses. This uses their qualitative converse without a finite cutoff. The sample bound for distance to the count hull itself is independent of that converse.

The prediction before the test used a private frequency vector, the endpoint Jackson error and a hybrid in unnormalized masses. The public sign implementation removes the need to return a vector. The transfer combines established moment approximation and testing methods with (4)–(8). The prior search found the noninteractive pair comparison above and the clean [price of tolerance](https://arxiv.org/pdf/2106.13414v2#page=13). I found no direct resolution of this sequential local privacy comparison. Priority and independent review are open. The proof does not address shrinking tolerances, privacy across repeated reports by one person or efficient optimization over the hull.

## Checks

[Python](j20-value-private-hull.py) uses exact rational interpolation and 2,976 adaptive transcript leaves to check (6)–(8), including a nonzero first-moment difference after normalization. It checks 1,296 mixed powers in (4), including highly uneven masses and zeros. The small interpolation controls use rational nodes and check cancellation and the privatized comparison, without assuming asymptotic support separation for those nodes. [Lean](j20-value-private-hull.lean) checks a finite conditional square step, the geometric second-moment recurrence, pair covariance algebra and the overlap-in-groups inequality at trust zero with standard axioms. The asymptotic, approximation and general kernel arguments are hand proofs.
