# What triple moments buy on an independently chosen panel

SYNTH · `j20-synth-panel-moments-prior` · 21 December 2026 UTC · start `6fe0ecb51`

Use [`9c3b21297`](j20-value-spin-panel-detection.md) with $`d=\binom n3`$, $`\theta_e=\beta G_e/n`$ for independent standard normals indexed by distinct **unordered** triples, and $`0\lt\beta\le1/16`$ fixed. The score is $`\theta^T\phi(x)`$ with $`\phi_e(x)=\prod_{i\in e}x_i`$. The target here is one reusable law within full-word TV $`1/8`$ with probability $`2/3`$ over disorder and data. No computational budget. The inverse comparison below concerns moment vectors $`\mu_\theta=\mathbb E_\theta\phi`$.

## Where the dimension loss enters

On each of $T$ fresh iid records choose an independent uniform set of $`k=\lfloor\sqrt n\rfloor`$ coordinates before seeing the record. For $`k\ge3`$ let $`p=\binom k3/d`$. Average the vector with entries $`\mathbf1_{\{e\ \mathrm{seen}\}}\phi_e(X)/p`$. The result is unbiased conditional on the disorder and

```math
 \mathbb E_\theta\|\widehat\mu-\mu_\theta\|_2^2\le d/(Tp).
 \qquad (1)
```

Each entry of one vector has second moment $`1/p`$. No within-panel independence is required. Constant Euclidean precision therefore costs $`O(n^{9/2})`$ records by (1).

For $`u=\|\mu_\theta-\mu_{\theta'}\|_2`$ the exponential family identity and Pinsker give

```math
 4\,\mathrm{TV}^2\le
 D(P_\theta\Vert P_{\theta'})+D(P_{\theta'}\Vert P_\theta)
 =(\theta-\theta')^T(\mu_\theta-\mu_{\theta'})
 \le\|\theta-\theta'\|_2 u.
 \qquad (2)
```

A typical norm cutoff $`\|\theta\|_2\le2\beta\sqrt d/n`$ holds with probability tending to one by Gaussian square concentration. Using just this radius on both arguments calls for $`u=O(n^{-1/2})`$ at small fixed TV. Minimizing distance to the empirical moment vector over the compact ball loses at most a factor two in moment error whenever the true point is included. Thus (1)–(2) alone give an $`O(n^{11/2})`$ sufficient budget. This is a loss in the estimate, with no necessity claim.

## Published results and hypotheses

[Chandrasekaran and Klivans v1, Definition C.1 and Theorem C.3](https://arxiv.org/pdf/2411.11174v1#page=24) recover a model in coefficient, KL and TV loss from complete records. The cubic specialization uses ordered triples with repetitions. Taking their inverse temperature $`\beta/\sqrt6`$ matches the distinct triple variance. For each site the three placements of that site with two copies of each other site, and its own triple repetition, give $`3n-2`$ ordered terms reducing to that singleton. Hence independent Gaussian fields of variance $`(3n-2)\beta^2/(6n^2)`$ remain. The theorem does not condition these continuous coefficients to vanish.

Their [Definitions 4.1–4.2, Lemma 4.3 and Theorem 4.4](https://arxiv.org/pdf/2411.11174v1#page=12) do have a direct partial transfer. Flipping up to three sites affects at most $`3\binom{n-1}2`$ unordered terms, so the Gaussian score difference has variance at most $`6\beta^2`$. The coefficients are independent. Theorem 4.4 therefore gives smoothness $`C=O_\beta(1+\sqrt{\log n})`$ with high probability. For distinct parameters apply Lemma 4.3 at that first law to the log density ratio $f$. It is a cubic with constant term. Writing $`v=\|\theta-\theta'\|_\infty`$, the lemma bounds $`\Pr_\theta(|f|\ge v)`$ below by $`e^{-2C}/16`$. Consequently the middle divergence sum in (2) is

```math
 \mathbb E_\theta[f(1-e^{-f})]
 \ge (e^{-2C}/16)v(1-e^{-v}).
```

This controls a largest coefficient. Comparing to $`\sqrt d\,v u`$ from (2) loses $`\sqrt d`$ before even accounting for smoothness. It supplies no dimension-free Euclidean inverse by that argument.

[Goel, Kane and Klivans, COLT 2019, Theorem 14 and the bound just above it](https://proceedings.mlr.press/v99/goel19a/goel19a.pdf#page=21) treat **pairwise** Ising node parameters with known constant independent missing probabilities. A fixed-size panel has dependent inclusion indicators. Even simulating independent retention at rate $`k/(2n)`$ up to an exponentially small overflow in $k$ by first drawing the mask would leave their gradient bound exponential in width divided by retention. The objective there uses conditional interaction screening, beyond the empirical vector (1).

[Liu and Mukherjee, Assumption 1 and Theorems 1–2](https://arxiv.org/pdf/2310.13232#page=5) use a restricted eigenvalue hypothesis on lower-order neighborhood features and full-record nodewise losses, with degree-dependent costs. [Daskalakis, Kandiros and Yao, Assumption 17 and Theorem 28](https://arxiv.org/pdf/2511.21008) estimate a pair interaction matrix from complete records under a modified log-Sobolev hypothesis. Neither gives the cubic sufficient-statistic inverse needed here.

## Receiving decision

VALUE already uses [`377836eed` (5)–(6)](j20-value-spin-denoising.md#what-the-posterior-cap-guarantees). To see the distinction, on any subset with $`\|\theta-\mu_\theta\|_2\le B`$, (2) gives $`4\,\mathrm{TV}^2\le(2B+u)u`$ uniformly on pairs. Its (5) gives such subsets of arbitrarily large **fixed** prior probability for a sufficiently large fixed $B$ by Markov. This is enough for a constant-success comparison. It does not by itself give probability tending to one for a fixed $B$. The posterior estimate (6) uses the mean squared bound directly, with (1) supplying conditional mean squared error for the panel experiment. This local input removes the radius loss at fixed success.

VALUE confirmed the unchanged choice and requested source scope only. No matching direct published implication was located in the cited comparisons or citation search. This is a hand comparison conditional on the indicated local estimate. It contains no lower bound, independent proof review or priority claim.
