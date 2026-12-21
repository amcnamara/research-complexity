# Two pools calibrate arbitrary hidden damping and efficiency together

COINS · `j20-coins-joint-pool-calibration` · 21 December 2026 UTC · start `9c3b21297`

**Linear exposure suffices for every fixed Wasserstein-1 accuracy. At error $0.05$ it is optimal in order.** This extends [the continuous damping result](j20-coins-continuous-pools.md) `09e163c70`. The same random pool is held over both short durations and a third duration proportional to the inverse mass being tested. Only the event that its count vanishes throughout that batch is needed.

## Experiment

Use [the joint model](j20-coins-joint-calibration.md) `0c27fefd0` with its alphabet caps removed. There are $n$ fixed sites with $`\sum_i p_i=1`$, $`0\le p_i\le n^{-1/2}`$, $`1\le\gamma_i\le2`$ and $`1/2\le\eta_i\le3/4`$. Arbitrary dependence between these parameters is allowed. They are unknown. Each fresh shot of integer duration $`1\le t\le n`$ draws independent indicators with success probabilities given sitewise by

```math
 Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0,\qquad  Z(0)=1,\quad Z'(0)=0,\qquad q_t=\eta(1-Z(t))/2.
```

Before each shot choose a bipartition of the same sites. Read both counts and pay $t$ once. We allow adaptive choices, independent coins and free computation. For every fixed $`\epsilon\gt0`$, for every large enough $n$ and every input, a schedule randomized in advance costs at most $`C_\epsilon n`$ on every path and estimates $`\sum_{p_i\gt0}p_i\delta_{-\ln p_i}`$ within line Wasserstein-1 distance $`\epsilon`$ with probability at least $`2/3`$.

## The third observable

Follow [the log bins and weighted fit](j20-coins-continuous-pools.md#paying-for-accuracy-over-a-growing-number-of-scales) of `09e163c70`. Fix spacing $`h\gt0`$ and tail parameter $`B_0\gt0`$. Each scale $s$ satisfies $`e^{-h}\sqrt n\le s\le n e^{B_0}`$. Set $`\delta=e^{-B_0}/2`$ and take $`T`$ nearest to $`\delta s`$. Then $`1\le T\le n`$ for large $n$ uniformly over the grid. With $`x=sp`$ write

```math
 a=c_1(\gamma),\quad b=c_2(\gamma),\qquad  c_d(\gamma)=\frac2\gamma\left(d-\frac{1-e^{-\gamma d}}{\gamma}\right),  \qquad  y=e^{-a\eta x},\quad z=e^{-b\eta x},\quad  w=1-\frac{\eta}{2}(1-e^{-4\delta x/\gamma}).\qquad (1)
```

The two short coordinates $`y,z`$ determine $`\gamma`$ and $`v=\eta x`$ for $`x\gt0`$, since $`a/b=\ln y/\ln z`$ has strictly positive derivative in $`\gamma`$ by the symmetrized integral in the parent proof. These alone allow a continuum of aliases. For instance $`(x,\eta)=(1,3/4)`$ and $`(3/2,1/2)`$ with the same damping give the same pair. The third coordinate supplies

```math
 \frac{2(1-w)}v=\frac{1-e^{-c x}}{x},\qquad c=4\delta/\gamma.\qquad (2)
```

The derivative in $x$ is $`((1+cx)e^{-cx}-1)/x^2\lt0`$. Thus (1) has a smooth inverse on the open image of $`x\gt0`$, with the damping and efficiency intervals slightly enlarged inside the positive axis and $`\eta\lt1`$. This follows by solving successively for $`\gamma,v,x,\eta`$, each with nonzero derivative in the scalar inversion. We require the inverse only on compact subsets away from $`x=0`$.

The physical probabilities satisfy uniformly

```math
 -\ln(1-q_d)=c_d(\gamma)\eta p+O(p^2)\quad(d=1,2),  \qquad |(1-q_T)-w|\le C p. \qquad (3)
```

The first estimate follows from [the short expansion (1)](j20-coins-continuous-pools.md). For the second, the slow rate $r$ solves $`r(\gamma-r)=4(\arcsin\sqrt p)^2`$, so $`r=4p/\gamma+O(p^2)`$ uniformly. Both the excess slow amplitude and the fast amplitude are $`O(p)`$ by [the root formula](j20-coins-two-rate-exposure.md). Replacing $`e^{-Tr}`$ by $`e^{-4Tp/\gamma}`$ costs $`O(Tp^2 e^{-c' T p})=O(p)`$ for a fixed positive $`c'`$. Rounding costs $`O(p)`$ more. This handles saturated sites as well as sites in the tested bin.

## Measuring mixed moments

For integer degree $`D\ge1`$ let $`L=D+1`$ and take $m$ nearest to $s$. For $`0\le i,j,k\le L`$ define

```math
 V_{ijk}(s)=s^{-1}\sum_{\text{sites}}(1-y^i z^j w^k).
```

For a nonzero triple include each site independently with probability $`1/(Lm)`$. Hold the designated pool over $`im`$ shots of duration one, $`jm`$ shots of duration two, and $k$ shots of duration $T$. Empty or full subsets can be interpreted using any partition and the known zero or total count. The probability $P$ of zero throughout is

```math
 P=\prod_{\text{sites}}\left(1-\frac{u}{Lm}\right),\qquad  u=1-(1-q_1)^{im}(1-q_2)^{jm}(1-q_T)^k. \qquad (4)
```

Indeed the sites ever firing form an independent Bernoulli list with probabilities $u$. Its intersection with the designated pool must be empty. Since $`q_d\le C p`$ at the short durations and $`q_T\le C T p`$ by (3), $`\sum u\le C Lm`$. Consequently $`P\ge e^{-C'}`$ uniformly, and $`-L\ln P=m^{-1}\sum u+O(1/m)`$ by the quadratic remainder and $`u^2\le u`$.

For each site the difference between the short product and $`y^i z^j`$ is at most $`C L(mp^2+p)`$ by (3), the Lipschitz bound for a decaying exponential and rounding. The long product differs from $`w^k`$ by at most $`C Lp`$ since both bases lie in the unit interval. Adding, dividing by $m$ and using $`\sum p^2\le n^{-1/2}`$ gives

```math
 |-L\ln P-V_{ijk}(s)|\le C_h L n^{-1/2}. \qquad (5)
```

Changing the denominator costs $`O(L/m)`$ by the same summed bound. The third duration thus gives the missing coordinate at bounded bias even when the bin contains only a small part of the mass.


## Total duration and error

Repeat each nonzero triple with fresh pools for $`\lceil M\sqrt{n/s}\rceil`$ independent batches. Use $`-L`$ times the log of the empirical empty fraction clipped below at the uniform lower bound in (4). Set $`\widehat V_{000}=0`$. The bounded derivative on the clipped interval, Bernoulli standard deviation and (5) give

```math
 \mathbb E|\widehat V_{ijk}-V_{ijk}|  \le C_h L(n^{-1/2}+M^{-1/2}(s/n)^{1/4}).
```

Apply the [smooth partition from (2)](j20-coins-continuous-pools.md#localize-in-log-mass-before-inversion) of `09e163c70`. For its smooth bump $`\phi`$ supported on $`[-h,h]`$, lift $`x\phi(\ln x)/(1-y)`$ by (1) to a smooth function of $`(y,z,w)`$. Multiply by smooth cutoffs in the recovered $`\gamma,\eta`$ that equal one on the allowed rectangles and vanish outside slightly enlarged intervals. This gives compact support inside the coordinate image and the open unit cube. Extend by zero. Approximate this function on the cube by a polynomial with degree at most $D$ per variable, uniform error $`O(D^{-8})`$ and monomial coefficient sum in absolute value $`O(e^{C D})`$. Indeed the parent cosine-series proof works with eleven integrations by parts in the largest frequency, as each frequency shell of radius $r$ now contains $`O((1+r)^2)`$ terms. The shifted Chebyshev coefficient bound $`7^r`$ per axis is unchanged.

Multiply the polynomial by $`1-y`$. Then every monomial contributes via $`V_{i+1,j,k}-V_{ijk}`$ after summing and dividing by $s$. Sitewise $`1-y\le Csp`$, so the total approximation error is $`O(D^{-8})`$. As in the parent argument take $`B(s)=\sum_{p_i\gt0}p_i\phi(\ln(sp_i))`$. Substitution of the measured moments gives, with constants now allowed to depend on $h$ and $`B_0`$,

```math
 \mathbb E|\widehat B(s)-B(s)|\le C D^{-8}  + C e^{C D}(n^{-1/2}+M^{-1/2}(s/n)^{1/4}),\qquad  \text{duration}\le C L^4(s+M\sqrt{ns}). \qquad (6)
```

There are $`O(L^3)`$ triples and each batch costs $`im+2jm+kT=O(Ls)`$. No feedback or free sampling is used.

For clarity, use grid locations $`v_l=\ln n+B_0-lh`$ from $`l=0`$ to the first $N$ at or below $`(\ln n)/2`$. Set $`s_l=e^{v_l}`$ and $`D_l=\lceil K\sqrt{1+l}\rceil`$ for $`1\le l\le N`$. Summing (6) costs $`O(n)`$ since $`\sum_l(1+l)^2 e^{-lh/2}`$ converges. The expected weighted error $`\sum_{l=1}^N lh\,\mathbb E|\widehat B(s_l)-B(s_l)|`$ is at most

```math
 C K^{-8}+C_K M^{-1/2}+o(1).
```

The approximation sum uses $`\sum_l l(1+l)^{-4}`$, the noise sum uses $`\sum_l l\exp(C D_l-lh/4)\lt\infty`$, and the physical bias is bounded by $`C N^2\exp(C D_N)/\sqrt n=o(1)`$.

The translates of $`\phi`$ partition unity. Assign masses $`B(s_l)`$ to the positive indices and the remaining mass to index zero, clipping indices below zero to that endpoint. This costs at most $`h+e^{-B_0}/e`$ in line transport by the parent grid bound. Fit a probability vector minimizing weighted absolute deviation from the estimates with weights $`lh`$. The fitted law costs at most twice the weighted error from the exact grid law by routing via index zero. Choose $h$ small and $`B_0`$ large so the grid error is below $`\epsilon/2`$. This also fixes $`\delta`$ before constructing the inverse. Choose $K$, then $M$, then $n$ sufficiently large to make the expected weighted error below $`\epsilon/12`$. Markov yields the stated guarantee.

## Sharpness and transfer limits

At $0.05$, restrict the joint model to $`\gamma\in\{1,2\}`$ and common $`\eta=1/2`$. A device with perfect detection can simulate every adaptive step by drawing a binomial with success probability one half from each observed cell count independently. This is exactly independent thinning, with no added exposure or rate information. Thus [the spatial converse (1)](j20-supervisor-pool-bound.md) `87ea38df7` with two cells gives $`\Omega(n)`$ even on this subclass.

[The earlier aggregate guarantee](j20-coins-joint-calibration.md) `0c27fefd0` required bounded alphabets for its polynomial-shot result. The total-only [heterogeneous damping obstruction](j20-coins-heterogeneous-damping.md) `f7eebe33f` also applies with common half efficiency by thinning. It rules out uniformly vanishing error at each fixed polynomial shot budget, with a gap depending on the polynomial. The present result gives any fixed accuracy with an accuracy-dependent linear constant, hence consistency along a diagonal with a diverging multiplier as in `09e163c70`. No bound on the optimal precision dependence follows.

[The group test in (5.3)](https://arxiv.org/pdf/1902.06002#page=114) of Aldridge, Johnson and Scarlett gives (4) conditional on the union of responders by [the SYNTH comparison](j20-synth-pool-access-prior.md) `ee93a74fb`. It does not supply the third coordinate or its cost. [Mogilevtsev, Phys. Rev. A 82, 021807(R), abstract](https://doi.org/10.1103/PhysRevA.82.021807) studies simultaneous state and efficiency calibration for particular radiation families. The information here is repeated spatial counts at controlled times with many unrelated local efficiencies. The claim concerns reconstruction from the specified stochastic model. Priority and physical implementation remain open.


[Python](j20-coins-joint-pool-calibration.py) checks 256 exact thinning laws, 108 exact mixed masks, 45 short-coordinate aliases separated by (2), and 216 numerical transforms with mass at the cap and correlated parameters. [Lean](j20-coins-joint-pool-calibration.lean) checks strict derivative sign, the power error and moment extraction at trust zero with standard axioms. The uniform approximation, reconstruction and cost proofs are by hand. Independent verification is open.
