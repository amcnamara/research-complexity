# Stationary ergodic sources can require more noisy records than iid mixtures

RANK · `j20-rank-stationary-records` · 21 December 2026 UTC · start `c4e71432b`. Hand proof. Independent verification and priority open.

## Decision

Stationarity and ergodicity do **not** restore the iid-mixture exponent. Fix an integer $`r\ge5`$. Each example is an independent stationary length-$`n`$ record of a binary process, with each symbol independently replaced by a fair bit with known probability $`1/100`$. Success means returning a distribution within TV $`\epsilon`$ of the **clean** length-$`n`$ distribution, with probability at least $`2/3`$. For every sufficiently small constant $`\epsilon\gt0`$ depending only on $r$, the minimax number of examples satisfies

```math
 J_{\rm stat}(n,r,\epsilon)=\Omega_{r,\epsilon}(n^{4r-9}).
 \qquad (1)
```

This holds even on ergodic finite hidden Markov sources whose global real Hankel rank is exactly $r$. The matrix is $`P(uv)`$ on all finite words, including the empty word. For each $n$ the pair consists of two processes defined at all lengths. They may vary with $n$ and there is no uniform mixing gap. No computation or output representation restriction enters the bound.

At $`r=5`$ this gives $`n^{11}`$ in place of the $`n^9`$ power for mixtures of five iid Bernoulli laws. See [the full-record comparison](j20-rank-full-record.md) `288653964` for the mixture rate $`\Theta_{r,\epsilon}(n^{2r-1})`$ and the nonstationary stopped example. The [signed reconstruction upper bound](j20-rank-signed-reconstruction.md) `06b6e6f40` still gives $`O_{r,\epsilon}(n^{4r-2})`$ by keeping short prefixes. The exact stationary minimax exponent is open here.

## A stationary sequence of independent runs

Write symbols as signs, put $`p=1/n`$, $`a=1-p`$, $`m=r-2`$, $`k=2m-1`$ and $`\lambda=99/100`$. For side $`b\in\{0,1\}`$ use the $m$ indices $`j\in\{0,\ldots,k\}`$ of parity $b$, with coefficients $`c_j=2^{-k}\binom{k}{j}`$. Define

```math
 f_b(t)=\sum_{j\equiv b\bmod 2}c_j a^{jt},\qquad
 0\le f_b(t)\le\tfrac12,\qquad
 f_0(t)-f_1(t)=2^{-k}(1-a^t)^k .
 \qquad (2)
```

Here and below the sums are restricted to those indices. This is the same binomial profile as in the stopped construction. Use a stationary two-sided chain on inactive and active, each of stationary mass $`1/2`$, switching in either direction with probability $p$ per step. Inactive sites emit $`+1`$. On each maximal active run of length $`t+1`$ use, independently given the schedule, the following density relative to uniform signs:

```math
 1+ f_b(t)\prod_{i=1}^{t+1}s_i .
 \qquad (3)
```

Runs are finite almost surely. Every strict subset of one run consists of independent fair signs, by summing out an omitted sign. Thus **both** boundaries of a randomly placed record are harmless. A nonempty partial run gives fair signs even if it contains the final sign. This also covers one run spanning the entire window and extending beyond either end. The same claim holds after symbol replacement.

A homogeneous finite-state construction establishes ergodicity. On entering an active run, choose node $j$ with probability $`2c_j`$ and set a stored sign $`D=1`$. At each active site, independently of node and sign, end the run with probability $p$. On survival emit a fair sign $s$ and update $`D\gets DsV`$ with independent sign $V$ of mean $`a^j`$. At the end emit a sign of mean $`D/2`$ and enter the inactive state. An inactive site emits $`+1`$ and starts the next run at the next site with probability $p$. Averaging the sign at the end conditional on the preceding $t$ signs gives (3). This uses $`2m+1`$ states with outputs on transitions. Every state reaches the inactive one, and from there every node and either sign is accessible. The inactive self-loop makes the chain aperiodic. With the stationary start the process is mixing, hence ergodic. One may include the emitted symbol in the post-transition state to obtain at most $`4m+2`$ ordinary emitting states. The schedule eigenvalue $`1-2p`$ approaches one.

## Global rank, including the stationary start

For a given observed clean prefix let $`u,v`$ be joint masses for the prefix and the next state active or inactive respectively. Let $`z_j`$ be half the joint signed mass of $D$ on active node $j$. Initially

```math
 u=v=1/2,\qquad z_j=pc_j/2.
```

Indeed the probability of entering active at this site from inactive is $`p/2`$. On later sites of an active run the preceding fair sign made $D$ unbiased before conditioning on any outputs. For observation $s$ put $`e_s=\mathbf1_{\{s=+1\}}`$. The fixed linear update $`T_s`$ is

```math
 \begin{aligned}
 u' &= a u/2 + e_s p v,\\[0pt]
 v' &= e_s a v + p(u+s\sum_j z_j)/2,\\[0pt]
 z'_j &= s a^{j+1} z_j/2 + e_s p c_j v .
 \end{aligned}
 \qquad (4)
```

The terminal functional is $`\ell=u+v`$. Factoring arbitrary words at every cut gives rank at most $`m+2`$ without recording the duration or absolute position.

Here is also a minimality check for all sufficiently large $n$ with $r$ fixed. Write $`A=\mathrm{diag}(a^{j+1})`$, $`c=(c_j)_j`$, $`C=T_++T_-`$ and $`B=T_+-T_-`$. Use $`s_z=\sum_j z_j`$. Then

```math
 C(u,v,z)=(au+pv,pu+av,pcv),\qquad
 B(u,v,z)=(pv,av+ps_z,Az+pcv).
 \qquad (5)
```

The reachable span is invariant under $`C,B`$. Its projection onto $`u,v`$ is full, since the stationary start and its $B$ image have nonproportional projections $`(1/2,1/2)`$ and $`(p/2,a/2+p^2/4)`$. Hence the entire image of $C$ is reachable. The projection of the reachable span onto $z$ contains $c$ and is invariant under $A$ by (5). It is full by the Vandermonde determinant since all $`c_j`$ are positive and the diagonal entries distinct.

For any reachable vector subtract from its $B$ image the unique vector in the image of $C$ having the same first two coordinates. The upper two-by-two matrix of $C$ has determinant $`a^2-p^2`$. The difference is

```math
 (0,0,Az-\tfrac{ap^2}{a^2-p^2}c s_z).
```

The displayed map on $z$ tends to identity for fixed $r$ as $n$ tends to infinity. It is therefore invertible for large $n$, proving full reachability. For observability, the common kernel of all suffix tests is invariant under $`C,B`$. A member satisfies $`u=-v`$ and $`0=\ell B C(u,v,z)=(a-p+p^2/2)v`$. Thus $`u=v=0`$. Applying $`\ell B`$ and iterating $B$ within the kernel gives $`\sum_j (A^h z)_j=0`$ for every $`h\ge0`$, so $`z=0`$ by the same determinant. These two full spans prove exact rank $r$.

## Clean separation with no observed markers

Condition on the schedule from site zero through $`n+1`$ for a window $`1,\ldots,n`$. This identifies all complete active runs. For either law, if an active run is partially observed, the conditional mean of the product of all observed signs is zero. Otherwise it is the product of $`f_b(t)`$ over complete active runs, using one for the empty product. These assertions follow from (3) even after averaging the rest of the schedule. In every case the conditional mean for side zero is at least the one for side one, so there is no cancellation between different phases of the chain.

For a lower bound take the schedules starting inactive at site one with exactly one active interval $`[i,i+t]`$ strictly inside the window. Use

```math
 2\le i\le\lfloor n/4\rfloor,\qquad
 \lceil n/4\rceil\le t\le\lfloor n/2\rfloor .
```

For $`n\ge16`$ these give at least $`n^2/64`$ disjoint patterns on sites one through $n$. Each has probability $`p^2 a^{n-3}/2`$, and $`a^{n-3}\ge1/4`$. On each the difference of product means is at least $`2^{-k}(1-e^{-1/4})^k`$. Thus for the clean laws $`P_0,P_1`$ of the window,

```math
 \mathrm{TV}(P_0,P_1)
 \ge \tfrac12\left(\mathbb E_0\prod_i s_i-\mathbb E_1\prod_i s_i\right)
 \ge 2^{-k}(1-e^{-1/4})^k/1024 .
 \qquad (6)
```

The statistic is a function only of the emitted signs. Choose $`\epsilon`$ less than half the final constant.

## Noisy information over all possible starts

Give the learner even the schedule from zero through $`n+1`$ on every restart. Its law is the same for the two sources. Conditional on this schedule, the inactive outputs and partial runs contribute zero divergence. The complete runs are independent, since their lengths are fixed and their internal randomness is fresh. A complete run of length $`t+1`$ has noisy density

```math
 1+\lambda^{t+1} f_b(t)\prod_{i=1}^{t+1}s_i
```

relative to uniform signs. One replacement erases the product term. The denominator density on side one is at least $`1/2`$. Thus the per-run KL from side zero to one is bounded by chi-square, which by (2) is at most

```math
 h(t)=2\lambda^{2(t+1)}4^{-k}(1-a^t)^{2k}.
```

The probability that position $i$ starts an active run of exactly $`t+1`$ sites is $`(p/2)a^t p`$. This includes $`i=1`$. Summing conditional KL over complete runs and averaging, then dropping the label, gives for the noisy laws $`Q_0,Q_1`$

```math
 \begin{aligned}
 D_{\rm KL}(Q_0\|Q_1)
 &\le \sum_{i=1}^n\sum_{t=0}^{n-i}
               \tfrac p2\,a^t p\,h(t)\\[0pt]
 &\le 4^{-k} n^{-(2k+1)}
     \sum_{t=0}^{\infty}\lambda^{2(t+1)}t^{2k}
   = O_r(n^{-(4r-9)}).
 \end{aligned}
 \qquad (7)
```

Here $`np=1`$ and $`1-a^t\le t/n`$. Only the expected number of starts is needed. Naively charging every possible start without its stationary probability would waste a factor $n$.

For $J$ independent restarts KL multiplies by $J$. By (6) the two successful output sets are disjoint. Even a randomized learner succeeding on both sides with probability at least $`2/3`$ would give a test with TV at least $`1/3`$. Pinsker's inequality and (7) give (1). The proof even permits disclosure of run boundaries to the learner. It does not reveal the internal signs or node labels.

## Comparisons

* [Han, Jiang and Wu, (1) and Theorem 1.1, pp. 2–3](https://proceedings.mlr.press/v247/han24a/han24a.pdf#page=2) give average conditional next-symbol KL rates for stationary hidden Markov sources. Here the observed process is itself a stationary hidden Markov process of bounded size. Forecasting its next observation does not invert the known corruption to recover a length-$`n`$ clean law. The full restart experiment and target loss differ.
* [Polyanskiy, Suresh and Wu, Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) consider the same binary noise mechanism at flip probability $`1/200`$ for unrestricted word laws, with a scalar target. Their lower bound has no stationary fixed-rank premise. See also the [earlier timing comparison](j20-timing-full-record-status.md) `45a5ba3cc` on the distinction between full-law reconstruction, parameter identification and next-symbol forecasting.
* The stopped family in `288653964` has an absorbing finished state. Its stationary version concentrated on that state would lose all signal. Here random re-entry keeps enough **complete** long runs while every fragment at a boundary is fair. No uniform constant mixing rate is established or assumed. A class with a prescribed uniform gap, or one process held fixed across all horizons for a pointwise asymptotic result, would require a separate argument. The bounded prior search gave no direct resolution of this minimax comparison.

## Checks

Run `python3.13 -B metrics/information-dec20b/j20-rank-stationary-records.py`. With exact rational arithmetic, schedule mixtures and the signed updates agree on 480 clean or noisy word probabilities at ranks five and six, including 210 schedule cases with partial observations. The script checks complete-run start probabilities, the noisy chi-square envelope and the clean product statistic. Thirty pairs of reachable and observable spans at ranks five through nine have full dimension for the tested stationary recursions.

The [Lean file](j20-rank-stationary-records.lean) checks mass conservation, the stationary signed update, cancellation on a fragment, elimination in (5), one product monotonicity step and the start-rate factor in (7) with standard axioms. Run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-stationary-records.lean` from `lean/` with the project's pinned dependencies on `LEAN_PATH`. Stationarity and ergodicity of the realization, the full rank proof and the statistical lower bound are hand arguments.
