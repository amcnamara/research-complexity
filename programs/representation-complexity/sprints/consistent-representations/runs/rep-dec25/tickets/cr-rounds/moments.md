# Fixed measurements for a smooth coefficient

MIX · cr-rounds · rep-dec25 · [partition obligation](../../../../../../OBLIGATIONS.md) · candidate hand proof

## Model and physical inputs

Take the [experiment in cr-prefix](../cr-prefix/lower.md#model-and-notation) at `2d92bf5c04abe4c683dd634ecc43c1cff679d7fe`. Masses $`p_i\in[0,n^{-1/2}]`$ sum to one. Site damping $`\gamma\in[1,2]`$ and efficiency $`\eta\in[1/2,3/4]`$ are unknown and arbitrary. At each shot the site bits are fresh and independent, with

```math
 q_t=\eta(1-Z(t))/2,\qquad Z''+\gamma Z'+4(\arcsin\sqrt p)^2Z=0,\qquad
 Z(0)=1,\quad Z'(0)=0 .
```

One shot gives both counts of a chosen bipartition and costs its integer duration $`1\le t\le T`$ once. A singleton shot isolates one label and can ignore the complement. One balanced partition of $n$ sites into $d$ cells, sizes differing by at most one, is fixed independently of the experiment randomness given the input. In the early model it is known before measurement. Require all union answers within additive $`\varepsilon`$ simultaneously with probability at least $`2/3`$ for **every** input and partition. Computation, independent coins and storage are free. Minimize worst expected total duration. Each batch's entire list of masks and durations, including its length, must be fixed before observing any response in that batch.

The main test is $`T=n`$, $`d=10`$, $`\varepsilon=n^{-1/4}`$. The estimates will also use the parent range of sufficiently large $n$, $`d=10j`$ with $`1\le j\le n/40960`$, $`24\ln n\le T\le n`$ and $`0\lt\varepsilon\le1/4096`$.

Write $`q=q_1`$, $`q\in[c_0p,C_0p]`$, $`q_t\le Ctp`$ and, for positive mass,

```math
 v_t=(q_2/q,\ q_t/(tq)),\qquad s=Tp,\quad
 \ell=\lfloor T/3\rfloor,\qquad D=2q_{2\ell}-q_\ell-q_{3\ell}.
```

Use the [smooth split, (4)–(5)](../cr-prefix/calibration.md#split-by-two-observable-ratios) of the pinned parent. It gives functions with bounded values and first two derivatives on the full coordinate spaces, uniformly in the cap. The ratio functions have support in a fixed compact set. On physical inputs a smooth $`\chi=\chi(v_T)`$ equals one at $`s\le1`$ and zero at $`s\ge2`$, and

```math
 \frac{D F_T(v_T)}{T^2 q}=\chi p+O(n^{-6}/T^2),\quad
 P_T(v_T)=\chi T p,\quad qG(v_T,q,q_T)=(1-\chi)p,\quad
 |D|\le C(s^2+p n^{-6}). \qquad (1)
```

For the small argument identity at a shorter integer $t$ tending to infinity we use $`P_t(v_t)=tp`$ on $`tp\le1`$. In the [small rectangle proof](../cr-prefix/calibration.md#small-arguments) the exact map in $`(\gamma,tp)`$ converges in two derivatives to a triangular map with nonsingular diagonal on $`tp\le2`$. Only $`t\to\infty`$ is needed for this assertion. The transient estimate in (1) is only used at the full cap $T$. Neither of the parent's random waiting procedures is taken as a valid preset batch.

## Random level chosen in advance

For a random vector $X$ from a fixed measurement list and a bounded smooth $f$ with bounded Hessian, draw $`j\ge1`$ with $`\pi_j\propto 2^{-3j/2}`$. Use one copy $`X_0`$ and two independent means $U,V$ of $`2^{j-1}`$ copies each. Return

```math
 Y=f(X_0)+\Delta_j/\pi_j,\qquad
 \Delta_j=f((U+V)/2)-(f(U)+f(V))/2 .
```

This is the antithetic difference used in [Blanchet and Glynn, Theorem 1 and its construction](https://web.stanford.edu/~jblanche/papers/wsc15B_G_5_Revised.pdf#page=6) and [Wang and Wang, Algorithm 1](https://www.jmlr.org/papers/volume24/22-1468/22-1468.pdf#page=8). We give the estimates needed here. All $`1+2^j`$ copies are paid for, and their expected number is bounded. For uniformly bounded fourth moments, $`|\Delta_j|\le C\|U-V\|^2`$ and $`\mathbb E\Delta_j^2\le C 2^{-2j}`$ by expanding fourth centered moments. The series of expected absolute differences and $`\sum_j\mathbb E\Delta_j^2/\pi_j`$ converge. Thus the mean telescopes to $`f(\mathbb E X)`$ and the second moment is bounded. There is no dependence of the level on any observation.

## Localization from the counts themselves

Let $m$ and $t$ be integers with $`m\ge t\ge3`$. At a single label take $m$ shots at each of durations one and two, and $`k=\lceil m/t\rceil`$ shots at $t$. Write $X$ for the first two hit counts and the last hit count multiplied by $`m/(tk)`$. Its duration is at most $`5m`$. Its mean is

```math
 (x,y,z)=(m q,m q_2,m q_t/t),\qquad (y/x,z/x)=v_t
```

when $`p\gt0`$. Let $f$ have uniformly bounded value and Hessian, vanishing unless its first argument belongs to a fixed interval $`[a,b]\subset(0,\infty)`$. The random-level estimate above obeys

```math
 \mathbb E Y=f(\mathbb E X),\qquad
 \mathbb E Y^2\le C\min(1,m p)e^{-c m p}. \qquad (2)
```

The support condition is on the **function** and is enforced in postprocessing. No preliminary choice by true mass is required.

* For $`mp`$ bounded, the centered second and fourth moments of every coordinate are $`O(mp)`$. Indeed their summands are independent scaled bits with scale at most one and mean sum $`O(mp)`$. The fourth moment expansion contains single fourth moments and products of variances. Hence $`\mathbb E\|U-V\|^4\le C mp\,2^{-2j}`$. Also $`f(X_0)`$ vanishes unless the first count is positive, an event of probability at most $`C mp`$. This proves (2) in this range, including zero.
* For $`mp`$ above a sufficiently large constant, $`x\ge c_0mp\gt2b`$. The event that either half's first-coordinate mean is at most $b$ has probability at most $`2\exp(-c2^j mp)`$ by the binomial lower tail. Otherwise all three terms of the difference vanish. Boundedness gives $`\mathbb E\Delta_j^2\le C\exp(-c2^j mp)`$. The single draw has the analogous exponential bound. Summing with $`1/\pi_j`$ proves (2) here as well. For each fixed input the moment proof justifies telescoping even though the unprocessed counts can be large.

In applications $f$ contains a smooth factor in $x$ supported in this interval and a smooth compactly supported function of $`(y/x,z/x)`$, possibly also a factor $`1/x`$. Extend by zero around $`x=0`$. These functions and their first two derivatives are uniformly bounded, since wherever a derivative can be nonzero the ratios are bounded too.

## Saturated sites in one preset follow-up

The heavy part $`qG`$ in (1) is zero for $`Tp\le1`$. Record a first-batch duration-one singleton hit as a request for an estimate of $G$ in batch two. The following device costs $`O(T)`$ in expectation per request, even for a request at arbitrarily small positive mass.

For one copy **buy in advance** two streams of $T$ independent shots at times one and two, plus fresh bits at one and $T$. Let $K$ be the position of the first success of the first stream, set to $T$ if none, and let $I$ indicate any success there. Form a vector with coordinates

1. $I$,
2. the number of hits in the first $K$ positions of the second stream,
3. $`K/T`$ times the fresh bit at duration $T$,
4. the fresh duration-one bit and the fresh bit at duration $T$ as two separate coordinates.

Let $`\rho=1-(1-q)^T`$. Since $`\mathbb E K=\rho/q`$ for positive mass, the mean vector is $`(\rho,\rho v_T,q,q_T)`$ with the pair expanded. Reusing the long bit within one vector is allowed. Its coordinates need not be independent. All fourth moments are bounded. Only the second coordinate requires a calculation. Conditional on $K$ it is binomial with parameters $`K,q_2`$, and $`\mathbb E K^j\le C_j q^{-j}`$ for $`1\le j\le4`$ by comparison with an untruncated geometric variable. Use $`q_2\le Cq`$ in the factorial moments. Zero mass gives zero counts.

On the support of the physical target $G$ we have $`\rho\ge1-e^{-c_0}`$. Use a smooth cutoff in the first coordinate equal to one above this threshold and zero below half the threshold. Where positive, multiply it by $G$ evaluated after dividing the next two coordinates by the first and retaining the last two. This function has bounded value and Hessian by compact support of the extension of $G$. Its value at the mean is exactly $G$ for every positive mass, including the zero-target range. Apply the random-level construction. We obtain an unbiased estimate $`\widehat G`$ with uniformly bounded second moment. **Every stream position after the first success is measured and charged.** Only the calculation uses $K$.

A blind first batch of $M$ duration-one singleton trials per label, with independent requests for every hit including repetitions, therefore has total expected cost over the two batches at most

```math
 nM+C MT\sum_i q_i\le C' nM. \qquad (3)
```

For each label average the $M$ trial contributions, zero on a miss and $`\widehat G`$ on a hit. This has expectation $`(1-\chi)p`$ and variance at most $`Cp/M`$. Independent requests and trials give expected total absolute cell error at most $`C\sqrt{d/M}`$ by Cauchy–Schwarz. All requests, levels and second-batch shots are fixed from the first record and private coins.
