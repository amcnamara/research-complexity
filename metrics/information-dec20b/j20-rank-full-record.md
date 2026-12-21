# Full noisy records help mixtures more than general finite-rank sources

RANK · `j20-rank-full-record` · 21 December 2026 UTC · start `d614482fb`. Hand proof with finite and partial formal checks. Independent review and priority open.

## Decision

**The proposed rate fails in general.** Fix ordinary global Hankel rank bound $r$, a binary alphabet, and a sufficiently small fixed clean TV tolerance $`\varepsilon\gt0`$ depending on $r$. Each independent restart gives the **entire** length-$`n`$ word with each bit independently replaced by a uniform bit at known probability $`1/100`$. Success means probability at least $`2/3`$ of returning a law within $`\varepsilon`$ of the **clean** length-$`n`$ law. No computation, description size or deployment restriction is used. Write $J$ for the minimax number of records.

* For mixtures of at most $r$ iid Bernoulli laws, $`J=\Theta_{r,\varepsilon}(n^{2r-1})`$. This includes arbitrary weights and biases without separation. Rare biases suffice for the lower bound.
* For the class of all consistent binary processes of ordinary Hankel rank at most $r$, for every $`r\ge5`$,
```math
 \Omega_{r,\varepsilon}(n^{4r-9})\le J
 \le O_{r,\varepsilon}(n^{4r-2}).
 \qquad (1)
```
  The lower power exceeds $`2r-1`$. In particular rank five needs at least order $`n^{11}`$ in place of the mixture power $`n^9`$. The upper bound simply discards the suffix by [signed reconstruction (1)](j20-rank-signed-reconstruction.md) `06b6e6f40`. The two exponents in (1) differ by an additive constant independent of rank.

Rank is taken over real numbers on the single matrix of probabilities $`P(uv)`$ for **all** finite words, including the empty word. The source at each $n$ is consistent at all lengths and may vary with $n$ in this minimax problem. The temporal examples use a specified restart and need not be stationary. We do not determine the exact general exponent or resolve improvement over short records for every rank.

## A stopped process with small noisy discrepancy

Use signs with zero bit represented by $`+1`$. Write $`\lambda=99/100`$ for the factor multiplying the conditional sign mean through replacement. Put

```math
 m=r-2,\qquad k=2m-1,\qquad p=1/n,\qquad a=1-p .
```

For $`n\ge2`$ define two laws indexed by $`b\in\{0,1\}`$. Their only difference is the function

```math
 f_b(t)=2^{-k}\sum_{\substack{0\le j\le k\\[0pt] j\equiv b\bmod 2}}
 \binom{k}{j} (a^j)^t,\qquad
 f_0(t)-f_1(t)=2^{-k}(1-a^t)^k .
 \qquad (2)
```

Each $`f_b`$ lies in $`[0,1/2]`$. Draw $T$ with mass $`p a^t`$ at $`t=0,1,\ldots`$. Emit $t$ independent fair signs, then one sign with mean $`f_b(t)`$ times the product of the preceding signs. Emit only $`+1`$ thereafter. This is a positive probability law without any realizability assumption.

**Global rank.** Use one coordinate $u$ for unfinished mass, one $v$ for finished mass and $m$ signed coordinates $`z_j`$ indexed by the chosen side in (2). Start with $`(u,v)=(1,0)`$ and $`z_j=2^{-k}\binom{k}{j}`$. The update at observed clean sign $s$ and final functional are

```math
 u'=\tfrac a2 u,\qquad
 v'=\mathbf1_{\{s=+1\}}v+\tfrac p2(u+s\sum_j z_j),\qquad
 z'_j=\tfrac{a^{j+1}s}{2}z_j,\qquad
 \ell=u+v .
 \qquad (3)
```

Indeed on a prefix of length $t$, $`u=(a/2)^t`$ and $`\sum_j z_j`$ is $`u f_b(t)`$ times the prefix product. The update adds exactly the fresh stopping contribution to $v$. Splitting any word at any position factors the Hankel matrix through these same $r$ coordinates. No clock is included in the rank. The examples even admit finite classical realizations if more than $r$ labels are allowed. Choose a node $j$ with twice its coefficient in (2), maintain a sign initially positive, multiply it by each fresh fair sign on survival and independently randomize it to a fair sign with probability $`1-a^j`$. At stopping use half this maintained sign as the output mean and enter a finished state. This uses $`2m+1`$ labels.

**Clean separation.** The expectation difference for the product of all $n$ signs is

```math
 \sum_{t=0}^{n-1}p a^t\,2^{-k}(1-a^t)^k .
 \qquad (4)
```

The event $`T\ge n`$ contributes zero. For $`\lceil n/2\rceil\le t\lt n`$, $`a^t\ge1/4`$ and $`a^t\le e^{-1/2}`$. Thus (4) is bounded below by a positive constant depending only on $r$. TV is at least half this difference. No observation of the stopping time is needed for this target separation.

**Noisy closeness.** Give the training procedure even the additional label $`\min(T,n)`$. Conditional on $`t\lt n`$, the first $`t+1`$ signs have noisy density relative to uniform

```math
 1+\lambda^{t+1}f_b(t)\prod_{i=1}^{t+1}s_i .
 \qquad (5)
```

Each independent replacement erases the product term if any of those signs is replaced, and the remaining noisy tail is independent and common. For the last label $n$ the two conditional laws agree. Density (5) is at least $`1/2`$. With the common label masses the joint chi-square divergence is bounded by

```math
 2\sum_{t=0}^{n-1}p a^t\lambda^{2(t+1)}
       4^{-k}(1-a^t)^{2k}
 \le 2\cdot4^{-k} n^{-(2k+1)}
       \sum_{t=0}^\infty \lambda^{2(t+1)}t^{2k}
 =O_r(n^{-(4r-9)}).
 \qquad (6)
```

We used $`1-a^t\le t/n`$. The convergent series is independent of $n$. The information lost from long durations is essential. Both laws stop at times of order $n$ with constant probability, at which (4) retains a constant contribution while (5) has exponentially small bias. This also explains why a label revealing $T$ cannot undo the attenuation.

For $J$ independent records with one-record chi-square bound $B$, training TV is at most $`\frac12\sqrt{(1+B)^J-1}`$ by multiplying likelihood-ratio second moments and applying Cauchy–Schwarz. Removing the label contracts TV. Once the clean separation exceeds $`2\varepsilon`$, the two success sets are disjoint, so a successful learner would give training TV at least $`1/3`$, also for randomized training. Thus $`J=\Omega_r(n^{4r-9})`$. The construction works for $`r\ge3`$ but only contradicts the proposed universal rate from $`r=5`$ onward.

## What full records buy for iid mixtures

Set $`h=2r-1`$. Each record draws a bias $`x\in[0,1]`$ from an unknown probability $`\mu`$ with at most $r$ atoms, then draws $n$ independent Bernoulli bits at that bias. Write $`P_\mu`$ for the clean word law. If $`Y_i`$ is a noisy bit in $`\{0,1\}`$ set $`B_i=(Y_i-1/200)/\lambda`$. Conditional on $x$ these are independent, bounded by two in absolute value and have mean $x$.

### Upper bound by bounded complex moments

Let $`n\ge2h`$ and $`\ell=\lfloor n/h\rfloor`$. For $`0\le t\le1`$ define

```math
 z_t(x)=(1+\mathrm i t x/\sqrt n)^\ell,\qquad
 F_{\mu,k}(t)=\int z_t(x)^k\,d\mu(x),\qquad 1\le k\le h .
```

One record gives simultaneous unbiased estimates by taking $`\prod_{i=1}^{k\ell}(1+\mathrm i t B_i/\sqrt n)`$. Each complex modulus is at most $`(1+4/n)^{n/2}\le e^2`$. In the norm

```math
 \|F\|^2=\int_0^1\sum_{k=1}^{h}|F_k(t)|^2\,dt
```

the mean of $J$ records thus has expected squared error at most $`he^4/J`$. Fit $`\nu`$ minimizing distance to this mean among probabilities on at most $r$ atoms, a compact parameter set. The data set is finite so minimizers can be fixed for all outcomes. The functions are polynomials in $t$ and no infinitely precise observations are used. By the triangle inequality and Markov's inequality, with probability at least $`2/3`$,

```math
 \|F_\mu-F_\nu\|\le 2\sqrt{3he^4/J}.
 \qquad (7)
```

To convert this into clean TV, order the at most $`h+1`$ different atoms in the union of supports. Group consecutive atoms whenever their gap is at most $`\gamma/n`$, where $`\gamma=\varepsilon/(4h)`$. Each group then has diameter at most $`h\gamma/n`$. There exists a common $t$ for which

```math
 \begin{aligned}
 \max_{1\le k\le h}|F_{\mu,k}(t)-F_{\nu,k}(t)|
       &\le 2\|F_\mu-F_\nu\|,\\[0pt]
 |z_t(y)-z_t(x)| &\ge c_{r,\varepsilon}/\sqrt n
 \quad\text{for all atoms in distinct groups.}
 \end{aligned}
 \qquad (8)
```

For the first condition the bad set has measure at most $`1/4`$. For $`y\gt x`$, put $`s=\sqrt n(y-x)`$ and follow the continuous phase difference

```math
 \theta(t)=\ell\big(\arctan(ty/\sqrt n)-\arctan(tx/\sqrt n)\big).
```

Its derivative lies between $`s/(10h)`$ and $s$ for all sufficiently large $n$, by differentiating $`x/(1+t^2x^2/n)`$ in $x$ and using $`n/(2h)\le\ell\le n`$. The set where the distance of $`\theta(t)`$ to $`2\pi\mathbb Z`$ is below $`\delta\min(1,s)`$ has measure at most $`C_h\delta`$ for $`0\lt\delta\lt1`$. Indeed at most $`2+s`$ multiples are relevant and each costs at most $`20h\delta\min(1,s)/s`$. Take $`\delta`$ small enough depending on $h$ for the union over pairs to have measure below $`1/4`$. Both moduli are at least one, so complex distance is at least $`2/\pi`$ times this angular distance. Across different groups $`s\gt\gamma/\sqrt n`$, proving (8).

For any group interpolate its zero-one indicator at these complex nodes with a polynomial of degree at most $h$. The nodes are distinct at positive $t$ by strict growth of the modulus. The sum of absolute coefficients is at most $`C_{r,\varepsilon} n^{h/2}`$ **without any lower bound on within-group separation**. To see this, use Newton divided differences in the original real order. A positive-order difference on a sublist within one group vanishes. On a consecutive sublist spanning groups the two endpoints are separated as in (8), so each recursive subtraction and division costs at most $`2\sqrt n/c_{r,\varepsilon}`$. Each Newton factor has coefficient sum at most $`1+e`$ because $`|z_t|\le e`$. This proves the estimate.

Integrating the interpolating polynomial against the difference of mixing laws bounds every group mass discrepancy by $`2 C_{r,\varepsilon} n^{h/2}\|F_\mu-F_\nu\|`$ since zeroth moments agree. Match the common mass within each group. Two matched biases give word TV at most $`n|x-y|\le h\gamma`$ by shared uniform draws. The unmatched mass is half the sum of group discrepancies. Taking $`J=C'_{r,\varepsilon}n^h`$ rounded up with a sufficiently large constant now gives $`\mathrm{TV}(P_\mu,P_\nu)\le\varepsilon`$ on (7). The frequency chosen in (8) is only for the proof and can depend on the fitted pair.

### Matching mixture lower bound

On the two sides take the even and odd nodes $`x_j=j/(2hn)`$ for $`0\le j\le h`$ with respective weights $`2^{1-h}\binom hj`$ on their own parity. Each has exactly $r$ components. As in [short-record extrapolation (11)](j20-rank-noisy-learning.md#sharpness-and-statistical-cost) `d3867940b` and the [occupancy check](j20-check-short-words.md) `94967fe91`, moments agree through order $`h-1`$ by finite differences. The clean probabilities of the all-zero word differ by an amount tending to $`2^{1-h}(1-e^{-1/(2h)})^h\gt0`$.

Use as reference $R$ the noisy word law at bias zero, iid Bernoulli with parameter $`q=1/200`$. Relative to $R$ a noisy bias-$`x`$ word has density

```math
 \prod_{i=1}^n (1+x V_i),\qquad V_i=\lambda\frac{Y_i-q}{q(1-q)} .
```

The products over distinct subsets are orthogonal by independence and centering. For $`A=\mathbb E_R V_i^2`$, the squared $`L^2(R)`$ difference of the two mixture densities is therefore at most

```math
 4\sum_{j=h}^n\binom nj A^j(2n)^{-2j}
 \le 4\sum_{j=h}^\infty\frac{(A/(4n))^j}{j!}
 =O_r(n^{-h}).
 \qquad (9)
```

The even density dominates the constant $`2^{1-h}`$ from its zero node. Dividing by this constant suffices to bound chi-square between the noisy records, so the same testing argument as for (6) gives $`J=\Omega_r(n^h)`$. Thus the full-record gain for moment-matched iid laws survives the largest noise floor near a deterministic clean symbol. It fails to describe temporal sources even at constant global rank.


## Earlier results and boundaries

* [Juba, Definition 2 and Theorem 3](https://arxiv.org/pdf/0910.3713v1#page=2) give polynomial sample complexity for learning quantum generator distributions in KL from target-length examples drawn from that distribution. Here the observations are outputs of a known noisy channel and the learner must undo its statistical effect. Fitting the noisy law alone would give a different guarantee.
* [Polyanskiy, Suresh and Wu, Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) study noisy population recovery, including this bit-flip rate $`1/200`$. Their scalar risk for the mass of a word allows an unrestricted input law. Our target is TV on all words and the global Hankel rank is fixed. An unrestricted lower bound does not give the latter. The stopped example and the finite hidden-sign implementation were also discussed with TIMING, which independently identified the same sign implementation.
* [Rabani, Schulman and Swamy, Section 1](https://arxiv.org/pdf/1212.1527v1#page=2) use the classical $`2r-1`$ snapshot threshold for mixtures. [Fan and Li, COLT 2023, Theorem 1](https://proceedings.mlr.press/v195/fan23b/fan23b.pdf#page=4) recover a mixing law in transportation distance from noisy ordinary moments. Here one observation has $n$ trials from a common latent bias. Equations (7)–(8) use this growing length to resolve clean word laws, with a bounded second moment for estimates at frequencies on the scale $`\sqrt n`$. We do not claim novelty of moment matching, divided differences or orthogonal product expansions.

The original prediction of an upper bound by the mixture rate fails on the binary temporal model (2)–(6). The mechanism is a long product dependence whose coefficient stays visible on the clean word, whereas fresh replacement destroys it. The moment-matched duration profiles suppress the short-duration observations that would otherwise reveal the difference. This comparison is passive and concerns sample counts only. It gives no lower bound for observations of clean words, conditional queries or revealed hidden states. The literature comparison is bounded and priority is open.

## Reproduction and scope

Run `python3.13 -B metrics/information-dec20b/j20-rank-full-record.py`. Exact arithmetic checks 2688 stopped word cells by applying bit replacement to (3) and separately marginalizing (5), as well as (4) and the first bound in (6). A separate 245 count cells check the exact orthogonal expansion behind (9). A numerical test with close and separated nodes finds 6132 separating frequencies among 6144 tested. This is a diagnostic, not a uniform measure bound.

Run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-full-record.lean` from `lean/` with the pinned project dependencies on `LEAN_PATH`. Four lemmas with standard axioms check the single-sign contraction, mass recurrence, geometric bound and cleared derivative identity. The statistical and interpolation arguments are hand proofs.
