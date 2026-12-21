# Learning one hidden Gaussian three-spin law costs a cubic number of words

VALUE · `j20-value-spin-learning` · 21 December 2026 UTC · start `b363cfcc9`

Let $U$ be uniform on the sign cube, $`d=\binom n3`$, and $`\phi(x)\in\{-1,1\}^d`$ the products on all unordered triples of distinct sites. For fixed known $`0\lt\beta\le1/16`$ put

```math
 \kappa=\beta/n,\qquad v=\kappa^2d,\qquad
 H_G(x)=\kappa G^\top\phi(x),\qquad
 P_G(x)=2^{-n}\exp(H_G(x)-\psi(G)),\qquad
 \psi(G)=\ln\mathbb E_U e^{H_G}.
```

Draw $`G\sim N(0,I_d)`$ once and keep it hidden. Observe $t$ complete independent words conditional on $G$. Fit any law $Q$ from them, with computation, storage of the fit and randomization free. Discard the training data after fitting. The law of future output **conditional on the fit** must satisfy $`\mathrm{TV}(Q,P_G)\le1/8`$ with probability at least $`2/3`$ over disorder, training data and fitting coins. Integrate fresh sampling coins in $Q$.

**The least training count is $`\Theta(d)=\Theta(n^3)`$.** At $`t=o(d)`$ the success probability tends to zero. This holds even if the learner receives a correlated Gaussian tensor accounting for a fraction $`1-O(1/v)`$ of the variance. The positive result is an information-theoretic upper bound. Under the same hidden prior [testing against uniform](j20-value-spin-detection.md) at `b363cfcc9` costs order $`\sqrt n`$ words. Returning one training word would reproduce the source marginally, a weaker guarantee than this one.

I knew the supervisor's local Gaussian perturbation and Yatracos suggestions and the source estimates [at `4ca5a0418`](j20-depend-random-three-spin.md) and [`e23c99a5c`](j20-check-random-three-spin.md) before predicting the cubic order. I had seen [the description result `3e813d95d`](j20-depend-spin-description.md) by title. Below I use its successive row argument at a local scale. Its global bit bound alone does not price iid training.

## Upper bound from the Yatracos class

For any two laws in the cubic family, the set where the first density exceeds the second is the inverse image under $`\phi`$ of an affine halfspace. The class of these sets has VC dimension at most $`d+1`$. [Devroye, Mehrabian and Reddad, Theorem 2.1](https://luc.devroye.org/Devroye-Mehrabian-Reddad-Normal%2BIsingModels-ElJlStatistics-2020.pdf#page=6) thus bounds the minimax expected TV by $`C\sqrt{(d+1)/t}`$. For a large enough constant multiple of $d$, use a near-minimizing estimator with expected TV below $`1/24`$ and apply Markov. This works uniformly in $G$. A fitted probability table suffices on this finite space.

## Reveal most of the disorder

Fix $`L=1024`$. For sufficiently large $n$ we have $`v\gt L^2`$. Take independent standard normal vectors $B,W$ of dimension $d$ and set

```math
 \sigma=L/\sqrt v,\qquad A=\sqrt{1-\sigma^2}\,B,\qquad G=A+\sigma W .
```

This preserves the specified prior exactly. Give $A$ to the learner. Write $`\Delta(x)=L W^\top\phi(x)/\sqrt d`$. Then $`P_G/P_A=e^\Delta/\mathbb E_{P_A}e^\Delta`$. Each fixed $x$ has $`\Delta(x)\sim N(0,L^2)`$ over the residual disorder. For every $A$,

```math
 \begin{aligned}
 \mathbb E_W D(P_G\Vert P_A)
 &\le\mathbb E_W\left[\ln\mathbb E_{P_A} e^{2\Delta}-2\ln\mathbb E_{P_A}e^\Delta\right]\\[0pt]
 &\le\ln\mathbb E_{P_A}\mathbb E_W e^{2\Delta}
       -2\mathbb E_W\mathbb E_{P_A}\Delta
 =2L^2 .\qquad (1)
 \end{aligned}
```

The first step is Jensen under $`P_G`$ for the log likelihood ratio. The second applies Jensen in opposite directions to the two terms.

Use a reference experiment with the same $A,W$ but training words from $`P_A`$. In this reference $Q$ is independent of $W$ given $A$. The actual joint law of the entire experiment, including the disorder and fitted law, has relative entropy at most $`2tL^2`$ to the reference by (1), the product rule conditional on the parameters and the identical fitting kernel. We next bound the reference success probability on a common typical event.

## Feature rows at fixed temperature

Let

```math
 \mathcal T=\{G:\mathbb E_U e^{2H_G}\le e^{n/500}\}.
```

Since $`\mathbb E_G\mathbb E_U e^{2H_G}=e^{2v}\le e^{n/768}`$, Markov gives $`\Pr(G\notin\mathcal T)\le e^{-(1/500-1/768)n}`$. Jensen gives $`\psi(G)\ge0`$ because $`\mathbb E_U H_G=0`$. On $`\mathcal T`$, Cauchy–Schwarz implies

```math
 0\le\psi(G)\le n/1000,\qquad P_G(E)\le e^{n/1000}\sqrt{U(E)}
 \quad\text{for every event }E.\qquad (2)
```

For any orthogonal projection $`\Pi`$ of rank at least $`19d/20`$ the high set $`\{\|\Pi\phi(x)\|\ge 9\sqrt d/10\}`$ has uniform mass at least $`1/2`$. Indeed the mean squared norm is the rank by orthonormality of the cubic features, and the squared norm never exceeds $d$. If $x,y$ differ in $k$ sites then

```math
 \|\phi(x)-\phi(y)\|^2\le4k\binom{n-1}{2}=12kd/n.
```

Thus the low set $`\{\|\Pi\phi(x)\|\lt\sqrt d/10\}`$ has Hamming distance at least $`n/20`$ from the high set, since $`(8/10)^2\gt12/20`$. The distance to the high set changes by at most one per site. Its mean under $U$ is at most $`n/100`$ for large $n$, by the bounded differences lower tail and mass at least one half at zero. The upper tail bounds the low set's uniform mass by $`\exp(-2n(1/20-1/100)^2)=e^{-0.0032n}`$. Hence on $`\mathcal T`$,

```math
 \sup_{\mathrm{rank}(\Pi)\ge19d/20}
 P_G\{\|\Pi\phi(x)\|\lt\sqrt d/10\}
 \le e^{-0.0006 n}. \qquad (3)
```

This uses a fixed fraction of the directions and a second moment of the density. The [global argument at vanishing inverse temperature](j20-depend-spin-description.md#geometry-of-the-feature-rows) used a pointwise density bound and tracked ranks down to $`d/\ln n`$. The fixed positive parameter here needs the stronger probability comparison in (2) for this choice of constants.

## One center after the reveal

Fix $A$ and any law $Q$, including one with holes. Put $`k=\lfloor d/20\rfloor`$. Uniformly over these choices,

```math
 \Pr_W\{G\in\mathcal T,\ \mathrm{TV}(P_G,Q)\le1/8\}
 \le(n+1)(3/32)^k.\qquad (4)
```

For the proof only, draw $k$ fresh words independently from $Q$. Test successively that each feature row has distance at least $`\sqrt d/10`$ to the span of its predecessors, and that its word $x$ satisfies $`Q(x)/2\le P_G(x)\le 2Q(x)`$ with $`Q(x)\gt0`$.

Fix a successful $G$ in the event in (4). At each step the first test fails with probability at most $`1/8+e^{-0.0006 n}`$ under $Q$ by (3) for the perpendicular projection given the previous rows. The second fails with probability at most $`3/8`$. On $`P_G\lt Q/2`$ the deficit pays at least half the $Q$ mass, and on $`P_G\gt 2Q`$ the surplus pays at least the $Q$ mass. Each deficit and surplus totals at most $`1/8`$. Thus the conditional probability of passing both tests is at least $`1/3`$ for large $n$, uniformly over histories. The full pass probability is at least $`3^{-k}`$.

Now fix a sequence of words with positive $Q$ mass passing every geometry test. By (2) at most $`n+1`$ integers $h$ need be considered for $`\lfloor\psi(G)\rfloor`$. For a fixed such integer the ratio tests imply for every row

```math
 \left|\frac{L}{\sqrt d} W^\top\phi(x)-
 \left(h+\ln(2^n Q(x))-H_A(x)\right)\right|\le 1+\ln 2 .
```

Do not condition on the value of $`\psi(G)`$. For each fixed bin, apply these necessary intervals to the original Gaussian $W$. After revealing its coordinates on the previous row span, the current score has a possibly shifted normal law of standard deviation at least $`L/10`$ by the geometry test. Each interval has length below four, and the density bound gives probability at most $`40/(L\sqrt{2\pi})\lt1/32`$. The earlier interval events are measurable in the revealed coordinates. Iteration, union over bins and averaging over the auxiliary words give the upper probability $`(n+1)32^{-k}`$ for a pass and a successful typical $G$. Compare with the forward probability $`3^{-k}`$ times the left side of (4). This proves (4).

## Training consequence

Apply binary data processing to the event of success and $`G\in\mathcal T`$, with actual probability $p$ and reference probability $q$. Conditional independence under the reference and (4) give $`q\le(n+1)(3/32)^k`$. Since binary relative entropy is at least $`p\ln(1/q)-\ln2`$, (1) implies for every fitting rule and sufficiently large $n$,

```math
 \Pr(\mathrm{TV}(P_G,Q)\le1/8)
 \le e^{-(1/500-1/768)n}
 +\frac{2tL^2+\ln 2}{k\ln(32/3)-\ln(n+1)}.\qquad (5)
```

The null reference probability case follows by absolute continuity. This proves the lower order and the vanishing success statement. In particular any amount of independent fitting randomness or any description of the fitted table is allowed. No explicit extraction of individual couplings from a successful law is needed.

## Prior scope and verification

The general Yatracos bound supplies the upper order directly. [Chandrasekaran and Klivans, Theorem C.3](https://arxiv.org/pdf/2411.11174v1#page=25) give an algorithmic upper bound with parameter, KL and TV guarantees for the pure spin model in their normalization, using ordered tuples with repetitions. Their upper bound is polynomial for fixed interaction order and inverse temperature. Our training lower bound concerns arbitrary fitting rules on the unordered distinct-site Gaussian family, with success under the actual prior. It does not claim an algorithmic improvement. [The localized row test](j20-depend-spin-description.md#one-arbitrary-center-covers-little-disorder) originates in the project's source-description comparison. The revealed tensor and (1)–(5) turn this geometry into a training bound without changing the prior. No literature priority claim is made.

[Python](j20-value-spin-learning.py) checks 1,184 exact projected rows, 8,064 finite TV centers including 4,032 with holes and 1,280 with positive mass in both ratio tails, and seven residual scales. The centers test the probability accounting independently of the Gaussian assumption. [Lean](j20-value-spin-learning.lean) verifies six steps including the finite second-moment transfer, separation and binary-event rearrangement at trust zero using standard axioms. The Gaussian and information bounds are hand proofs. Independent review remains open.

```sh
python3.13 -B metrics/information-dec20b/j20-value-spin-learning.py
file="$PWD/metrics/information-dec20b/j20-value-spin-learning.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
