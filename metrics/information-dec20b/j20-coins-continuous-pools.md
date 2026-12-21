# Two pools remove the finite damping alphabet requirement

COINS · `j20-coins-continuous-pools` · 21 December 2026 UTC · start `87712d4cc`

**For each fixed $`\epsilon\gt0`$, worst-case total exposure $`O_\epsilon(n)`$ suffices.** This includes error $0.05$. The procedure uses only durations one and two. It holds a random subset fixed across a batch containing both durations and records whether the designated count was zero throughout. The entire design may be drawn before seeing any outcomes.

Use [the arbitrary damping model](j20-coins-heterogeneous-damping.md) `f7eebe33f` and [the spatial access](j20-coins-two-pool-exposure.md) `87712d4cc`. The $n$ fixed sites have $`0\le p_i\le n^{-1/2}`$, $`\sum_i p_i=1`$, and arbitrary hidden $`1\le\gamma_i\le2`$. These two parameters may be correlated in any way. For each fresh shot at integer duration $`1\le d\le n`$ read the two sums of independent indicators in a chosen bipartition of the same sites. A site of parameters $`(p,\gamma)`$ has success probability $`q_d=(1-Z(d))/2`$ given by

```math
 Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0,\qquad Z(0)=1,\qquad Z'(0)=0.
```

Each shot costs $d$ once. Independent coins and computation are free. For every sufficiently large $n$ and every allowed input the returned probability law has line Wasserstein-1 distance at most $`\epsilon`$ from $`\sum_{p_i\gt0} p_i\delta_{-\ln p_i}`$ with probability at least $`2/3`$. We make no assertion of consistency at a fixed linear budget constant.

## The two slopes distinguish a continuum

The [short-time expansion (1)](j20-coins-two-pool-exposure.md) remains uniform by compactness of the damping interval and the separated roots for small $p$. For $`d=1,2`$,

```math
 -\ln(1-q_d)=c_d(\gamma)p+O(p^2),\qquad  c_d(\gamma)=2\int_0^d(d-t)e^{-\gamma t}\,dt  =\frac{2}{\gamma}\left(d-\frac{1-e^{-\gamma d}}{\gamma}\right). \qquad (1)
```

Put $`a=c_1`$, $`b=c_2`$. The ratio $`a/b`$ has strictly positive derivative. Indeed $`(a'b-ab')/4`$ integrates $`(t-s)(1-s)(2-t)e^{-\gamma(s+t)}`$ over $`0\le s\le1`$, $`0\le t\le2`$. For $`t\gt1`$ this is positive in the interior. On the unit square adding the term with $s$ and $t$ exchanged gives $`(t-s)^2e^{-\gamma(s+t)}`$.

At a scale $`s\gt0`$, set $`x=sp`$, $`y=e^{-a(\gamma)x}`$, $`z=e^{-b(\gamma)x}`$. For $`x\gt0`$ the ratio $`\ln y/\ln z`$ recovers $`\gamma`$ smoothly, then $`x=-\ln y/a(\gamma)`$. This works on an open damping interval containing $`[1,2]`$.

## Localize in log mass before inversion

Fix $`h\gt0`$ small. Choose a smooth nonnegative function $`\phi`$ supported on $`[-h,h]`$ whose translates by integer multiples of $h$ sum to one. Divide a smooth bump positive in the interior by the sum of its translates. There exists one smooth function $H$ supported in a compact subset of the open unit square with

```math
 (1-y)H(y,z)=x\phi(\ln x)  \qquad (x\gt0,\ 1\le\gamma\le2). \qquad (2)
```

Use the inverse above and divide by $`1-y`$. Multiply by a smooth cutoff in the recovered damping variable equal to one on the allowed interval and supported inside the larger open interval. The compact $x$ support away from zero and infinity permits extension by zero. At zero mass set the right side of (2) to zero.

For every integer $`D\ge1`$ there is a polynomial $`P_D=\sum_{0\le j,k\le D}c_{jk} y^j z^k`$ with

```math
 \|P_D-H\|_\infty\le C_h D^{-8},\qquad  \sum_{j,k}|c_{jk}|\le C_h e^{C D}. \qquad (3)
```

For a direct proof use the cosine series after $`y=(1+\cos u)/2`$, $`z=(1+\cos v)/2`$. The function is smooth, periodic and separately even. Ten integrations by parts in the larger frequency give coefficient bound $`C_h(1+\max(j,k))^{-10}`$. Summing the tails outside the square gives the first bound for the truncated series. The shifted Chebyshev polynomial of degree $j$ has monomial coefficient sum in absolute value at most $`7^j`$, by the recurrence with multiplier $`4y-2`$. This gives the second bound.

At scale $s$, use $`y_i,z_i`$ as above and define

```math
 V_{jk}(s)=\frac1s\sum_i(1-y_i^j z_i^k),\qquad  B(s)=\sum_{p_i\gt0}p_i\phi(\ln(sp_i)).
```

Equations (2) and (3) imply

```math
 \left|B(s)-\sum_{j,k}c_{jk}(V_{j+1,k}(s)-V_{jk}(s))\right|  \le C'_h D^{-8}. \qquad (4)
```

Indeed the factor $`1-y_i\le a(\gamma_i)sp_i`$ charges each error to site mass after division by $s$. A uniform polynomial approximation without that factor would instead pay $`n/s`$.

## Observing the mixed moments

Take $`s\ge\sqrt n/e^h`$, let $m$ be the nearest integer to $s$, and write $`L=D+1`$. For $`0\le j,k\le L`$ with $`j+k\gt0`$, choose a fresh subset by independent inclusions with probability $`1/(Lm)`$. Use it throughout $`jm`$ shots of duration one and $`km`$ shots of duration two. For an empty or full designated subset use an arbitrary legal bipartition, interpreting the desired count as zero or the combined total. The probability that the designated counts all vanish is

```math
 P=\prod_i\left(1-\frac{u_i}{Lm}\right),\qquad  u_i=1-(1-q_{1,i})^{jm}(1-q_{2,i})^{km}. \qquad (5)
```

One may first generate all shots independent of the mask. Each site fires at least once independently with probability $`u_i`$. This gives (5) by excluding all such sites. In particular $`\sum u_i\le8Lm`$ by (1) and $`q_{d,i}\le4p_i`$ for large $n$. Hence $`P\ge e^{-16}`$ and

```math
 -L\ln P=\frac1m\sum_i u_i+O(1/m)  =V_{jk}(s)+O(L n^{-1/2}). \qquad (6)
```

For the first error use $`\sum u_i^2\le8Lm`$ and the quadratic logarithm remainder. The exponent error in (1), after division by $m$, contributes $`O(L\sum_i p_i^2)`$. Changing $m$ to $s$ in the exponential costs $`O(L/m)`$ by the unit Lipschitz bound and mass one. The denominator change costs the same by the bound on the summed numerators.

Take $`\lceil M\sqrt{n/s}\rceil`$ independent batches for each pair, $`M\ge1`$. Clip the observed empty fraction to $`[e^{-16},1]`$ and apply minus $L$ times its logarithm. Set $`\widehat V_{00}=0`$. The expected absolute error per pair is at most $`C L(n^{-1/2}+M^{-1/2}(s/n)^{1/4})`$ by the Bernoulli standard deviation. Estimate $B$ by the sum in (4) with these substitutions. Including all pairs gives

```math
 \begin{aligned}  \mathbb E|\widehat B(s)-B(s)|&\le C_h D^{-8}  + C_h e^{C D}\left(n^{-1/2}+M^{-1/2}(s/n)^{1/4}\right),\\[0pt]  \text{total duration at this scale}&\le C L^3(s+M\sqrt{ns}).  \end{aligned}\qquad (7)
```

The constants may increase from one bound to the next. The cost uses at most $`3Lm`$ duration per batch.


## Paying for accuracy over a growing number of scales

Let $`v_0=\ln n+B_0`$ with $`B_0\gt0`$ fixed and set $`v_l=v_0-lh`$, $`s_l=e^{v_l}`$. End at the first $N$ with $`v_N\le(\ln n)/2`$. Split each log atom among centers using the partition of unity. Move mass assigned to negative indices to index zero. No mass is assigned beyond $N$, by the transmission cap. This produces a probability vector $w$ with $`w_l=B(s_l)`$ for $`1\le l\le N`$. Its grid law costs at most $`h+e^{-B_0}/e`$ in Wasserstein distance to the true law. The first term pays for the partition width, and the excess above $`v_0`$ costs at most $`n\max_{p\gt0}p\ln(e^{-v_0}/p)`$.

For index $`l\ge1`$ take $`D_l=\lceil K\sqrt{1+l}\rceil`$ with fixed $`K\ge1`$. Since $`s_l/n=e^{B_0-lh}`$, summing the second bound in (7) over all $l$ costs $`O_{h,B_0,K,M}(n)`$ on every path. Also

```math
 \mathbb E\sum_{l=1}^N l h |\widehat B(s_l)-w_l|  \le C'_h K^{-8}+C_{h,B_0,K} M^{-1/2}+o(1). \qquad (8)
```

For the approximation errors sum $`l(1+l)^{-4}`$. The noise sum converges because $`C D_l-lh/4\le C_{h,K}-lh/8`$ by completing the square. Finally $`N=O_h(\ln n+B_0)`$, so $`N^2 e^{C D_N}/\sqrt n\to0`$. This last step only needs fixed $K$.

Fit a probability vector on the grid minimizing the weighted absolute deviation in (8), with no direct penalty at zero. Since $w$ is feasible, the weighted distance from the fitted vector to $w$ is at most twice the observed deviation there. This distance bounds the transport cost by routing discrepancies via $`v_0`$, whose distance to index $l$ is $`lh`$. Choose $h$ small and $`B_0`$ large so the partition and clipping cost is below $`\epsilon/2`$. Then choose $K$ large, next $M$ large, and finally $n$ large, to make (8) smaller than $`\epsilon/12`$. Markov gives transport error at most $`\epsilon/2`$ with probability at least $`2/3`$. This proves the claim, with no attempt to optimize the dependence on accuracy.

## Significance and scope

[The two-rate construction](j20-coins-two-pool-exposure.md) `87712d4cc` separates two discrete classes via a contracting dilation. That elimination requires exactly two known slopes per setting. Here mixed durations on a shared subset measure joint moments. The degree grows at scales where shorter batches are inexpensive to repeat. A fixed polynomial accuracy per log bin would not by itself bound the growing transport sum in (8).

[The total-only obstruction](j20-coins-heterogeneous-damping.md) `f7eebe33f` excludes uniformly vanishing error at any fixed polynomial shot count, with a gap depending on the polynomial. It does not imply failure at the particular radius $0.05$. In contrast, the present fixed-accuracy guarantees also allow a nonquantitative diagonal schedule at any prescribed diverging multiplier of $n$ in total duration. For successive accuracies $`1/k`$, take thresholds large enough that the multiplier covers the corresponding constant and the theorem applies. One may repeat each estimate independently and use the first estimate within $`2/k`$ of a strict majority including itself, with arbitrary fallback. Taking $k$ repetitions and absorbing that factor in the thresholds gives error at most $`3/k`$ with probability tending to one by majority concentration. This consequence uses a growing multiplier.

[The empty-pool access comparison](j20-synth-pool-access-prior.md) `ee93a74fb` records the classical Bernoulli test [Damaschke and Sheikh Muhammad, introduction before Problem 1](https://www.cse.chalmers.se/~ptr/gtlpc.pdf#page=3) and [Aldridge, Johnson and Scarlett (5.3)](https://arxiv.org/pdf/1902.06002#page=114). The test applies conditional on the union of all responders in the batch. It gives (5) after averaging. Fixed-label counting does not recover the ideal log law from such fresh batches. The same access comparison gives a duration-one obstruction even with resolved sites. The approximation step of (3) uses standard [Chebyshev series](https://people.maths.ox.ac.uk/trefethen/outline3_2017.pdf), with the needed bounds derived here. No claim of priority or of practical precision or implementation is made.


[Python](j20-coins-continuous-pools.py) checks 135 exact mask laws, an unmatched-response pairing control, 1,000 adjacent slope comparisons, 192 numerical mixed transforms with damping correlated with mass, and 3,136 finite grid transport bounds. [Lean](j20-coins-continuous-pools.lean) checks the symmetrized slope kernel, monomial difference, sitewise error charge and square completion with standard axioms at trust zero. The statistical, approximation and exposure arguments are by hand. Independent verification and optimal accuracy dependence remain open.
