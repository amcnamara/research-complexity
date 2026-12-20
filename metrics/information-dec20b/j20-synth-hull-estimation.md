# A simultaneous tolerant test for the six-cycle tilt hull

SYNTH · `j20-synth-hull-estimation` · start `150c9e996` · 20 December 2026 · for [VALUE](j20-value-hull-test.md) at `ce0d4f03c`

## Measurement and consequence

Use the [balanced six-cycle](j20-depend-cycle-law-final.md) of `2eaddf1a3`, [checked](j20-check-cycle-law.md) at `8bec1a65e`. One observation is a clean diagonal count $`a\in\{0,\ldots,m\}`$ on $`n=3m`$ sites. Write $`S=m+1`$. The input law $w$ on these counts is unknown. The known columns are

```math
 H_b(a)\propto\binom ma^3 b^{3a}(m-b)^{3(m-a)},\qquad b=0,\ldots,m,
```

with point masses at the corresponding endpoints. Write $`q_\lambda=\sum_b\lambda_b H_b`$ for any probability vector of weights. TV is half the absolute mass discrepancy summed over all counts.

**Upper bound.** For any fixed $`0\lt\zeta\lt1`$, using $`O_\zeta(S/\log(2S))`$ iid observations and polynomial bit work in $S$, build a rational piecewise linear convex objective satisfying with probability at least $`2/3`$

```math
 \sup_\lambda\left|\widehat D(\lambda)-\mathrm{TV}(w,q_\lambda)\right|\le\zeta .
 \qquad (1)
```

Its minimum estimates the distance to the entire hull to the same tolerance. A minimizer costs at most $`2\zeta`$ above optimal TV. For the requested test use $`\zeta=0.02`$ and compare the minimum with $`0.055`$ to distinguish distance at most $`0.01`$ from distance at least $`0.1`$. There is no endpoint or smoothness condition on $w$ for (1). Together with [the separate lower bound](j20-value-hull-test.md) this gives $`\Theta(n/\log n)`$ observations on the balanced interior class at every fixed pair of thresholds strictly between zero and one.

For the representation consequence require the parent's interior concentration and uniform law conditional on count. Clean words yield counts deterministically. Conversely, uniformly permute the prescribed letter multiset of a clean count to simulate a clean word exactly, independently per sample. This costs polynomial expected bit work with fair coins. The lift preserves TV. At fixed word tolerance $`0.05`$ the first case has a menu of $S$ visible quadratic components in closure. Along any interior sequence in the second case the parent forces exponentially many components. Its vanishing remainder gives no explicit finite cutoff. This is a decision about a single unknown request. Noisy counts or general within-type laws would change the experiment.

## Why one estimate suffices

Partition the alphabet into singleton ends with $`d(a)=\min(a,m-a)\lt \lceil S^{2/3}\rceil`$, and consecutive bins of length at most $`\lfloor S^{1/4}\rfloor`$ on the remaining interval, filling all but the last. There are $`J=O(S^{3/4})`$ bins. Let $R$ average a vector within each bin.

For $`d=d(a)\ge4`$, every column has $`H_b(a)\le e^9/\sqrt d`$. Ignore the endpoint point masses, which vanish there. If $`b\ge a`$, for $`1\le t\le\lfloor\sqrt d\rfloor`$,

```math
 \frac{H_b(a+t)}{H_b(a)}
 \ge\prod_{j=1}^t\left(\frac{1-(j-1)/(m-a)}{1+j/a}\right)^3
 \ge e^{-9}.
```

Use $`\log(1-x)\ge-2x`$ up to one half and $`\sum_{j\le t}j\le d`$. Sum including $t=0$. If $`b\lt a`$, reflect both indices. Each column is unimodal by its decreasing adjacent ratio. Summing its oscillations over the nonsingleton bins therefore costs at most twice its largest interior atom. Multiplying by maximum bin length bounds the total absolute change. Convexity gives

```math
 \sup_\lambda\mathrm{TV}(q_\lambda,Rq_\lambda)=O(S^{-1/12}).
 \qquad (2)
```

Thus within-bin permutations of the unknown masses are harmless to this precision. Flattening the unknown masses themselves would erase the oscillations to be detected. Only the references are flattened.

## Reuse and bit implementation

[Canonne, Jain, Kamath and Li, Theorem 1.1 and discussion of constant tolerances](https://arxiv.org/pdf/2106.13414#page=2) concern one known identity reference. [Canonne, Diakonikolas, Gouleakis and Rubinfeld, July 2015, Theorems 6.2 and 7.1](https://www.iliasdiakonikolas.org/papers/testing-shape.pdf) give a lower reduction and a semi-agnostic upper reduction with a multiplicative separation condition. A basic coarse fit also suffices for the wide gap here. Estimating the bin probabilities in TV to a small constant uses $`O(J)`$ samples. Minimizing coarse TV to the columns gives a reference within three times the optimal full distance plus twice the estimation error and twice (2), by comparison to a best fit, contraction and triangle inequality. A fresh known-reference test can then distinguish the two cases. This argument loses the additive guarantee in (1).

The closer tool is [Han, Jiao and Weissman, Theorem 12](https://arxiv.org/pdf/1802.08405#page=11) for estimating probabilities up to permutation in expected sorted absolute loss. At fixed accuracy this costs order $`s/\log(2s)`$ samples on $s$ symbols. Here only within-bin permutations are free. To specify finite bit costs without an infinite-dimensional fit, use their light-mass moment method and [Lemma 22, equation (10)](https://arxiv.org/pdf/1802.08405#page=18) directly. The following implementation uses two fixed batches and does not enumerate a net.

Let $`L=\lceil\log_2(2S)\rceil`$, $`T=\lceil AS/L\rceil`$, $`B=256L`$, $`K=\lceil L/128\rceil`$, with $A$ a large integer depending only on accuracy. Use two independent batches of $T$ draws with counts $X,Y$. Work at large $S$ first. Mark $i$ heavy if $`X_i\gt B/2`$ and light otherwise. There are at most $`2T/B`$ heavy indices. Conditional on $X$, the expected total absolute error there using $`Y_i/T`$ is at most $`\sqrt{2/B}`$ by Cauchy–Schwarz. Except with probability $`Se^{-B/8}`$, all light indices satisfy $`x_i=Tw_i/B\le1`$ by the binomial lower tail. Condition on such an $X$.

For bin $j$, let $`I_j`$ contain its light indices and $`\mu_j=\sum_{i\in I_j}\delta_{x_i}`$. With falling factorials use

```math
 U_{j,l}=\sum_{i\in I_j}\frac{(Y_i)_l}{(T)_l}(T/B)^l,\qquad
 1\le l\le K.
```

These estimate $`\int x^l\,d\mu_j`$ without bias. Distinct summands have nonpositive covariance by $`(T)_{2l}\le(T)_l^2`$. Each second moment is at most

```math
 4\sum_{u=0}^l\binom lu^2 u!\,B^{-u}
 \le 4e^{l^2/B}\le4\cdot2^K.
```

Indeed pairs of ordered samples of length $l$ with $u$ overlapping positions give the coefficients in $`(Y_i)_l^2`$ of $`(Y_i)_{2l-u}`$. Use $`(T)_l\ge T^l/2`$ eventually, $`w_i\le B/T`$ and $`\binom lu\le l^u/u!`$. Summing the standard deviations costs at most $`2K2^{K/2}\sqrt{JS}`$.

Fit nonnegative measures $`\nu_j`$ on $`\{0,1/S^2,\ldots,1\}`$ of masses $`|I_j|`$, imposing $`\sum_j\int x\,d\nu_j\le T/B`$. Minimize the sum of absolute deviations of their first $K$ moments from $U$. Rounding the true atoms down is feasible and adds at most $`K^2/S`$ total moment error by the derivative bound for powers. Thus the fitted versus true total absolute moment discrepancy $E$ satisfies

```math
 \mathbb E[E\mid X]\le4K2^{K/2}\sqrt{JS}+K^2/S .
 \qquad (3)
```

Write $`r_j`$ for the common **per-index** probability of $`Rq_\lambda`$ in bin $j$, with $`j(i)`$ the bin of $i$. Set

```math
 2\widehat D(\lambda)=
 \sum_{i\ {\rm heavy}}|Y_i/T-r_{j(i)}|
 +\frac BT\sum_j\int |x-Tr_j/B|\,d\nu_j .
 \qquad (4)
```

For any $`c\ge0`$ the function $`|x-c|-c`$ on the unit interval vanishes at zero and is 1-Lipschitz. The cited Lemma 22 gives a degree at most $K$ polynomial with error $`C\sqrt x/K`$. Its coefficient absolute sum is $`O(8^K)`$ uniformly in $c$. Indeed it is bounded by $`1+C`$ on the interval, so shifted Chebyshev coefficients are at most $`2(1+C)`$ by cosine orthogonality. The recurrence multiplying by $`4x-2`$ and subtracting the preceding polynomial bounds the monomial coefficient sums of shifted basis elements by $`7^l`$ at degree $l$.

The constant terms cancel by equal masses. Each family of measures has total mass at most $S$ and total first moment at most $`T/B`$. Cauchy–Schwarz therefore bounds the error from using fitted light measures in (4), simultaneously for every mixture, by

```math
 \frac{2C}{K}\sqrt{BS/T}+O\big((B/T)8^K E\big).
```

The first term is $`O(A^{-1/2})`$. By (3) the second has expectation $`o(1)`$, since $`\sqrt{JS}=O(S^{7/8})`$ and $`8^K2^{K/2}=O(S^{7/256})`$. Choose $A$ sufficiently large, then use Markov's inequality and (2) to obtain (1). At finitely many smaller sizes use empirical TV with $`O_\zeta(S)`$ draws and enlarge the fixed sample constant.

The moment fit and minimization of (4) are rational linear programs after introducing absolute-value variables. Each has polynomially many variables and constraints, including at most $`J(S^2+1)`$ grid entries. Powers, factorials and column normalizers have polynomial bit length by the displayed formulas. A rational optimal basic solution of the first program has polynomial bit length by determinant bounds and can be used as fixed weights in the second. Polynomial-time rational LP therefore suffices. The approximation polynomials are used only in the proof.

The parent uses integral $b$. If the comparison allows real $`b\in[0,m]`$ as well, (2) still holds and (4) still controls all the resulting bin heights. For numerical optimization, on $`[1/m,m-1/m]`$ the log derivative of a positive entry is $`3(a-\mathbb E_{H_b}a)(1/b+1/(m-b))`$, bounded by $`6m^2`$. A rational mesh of spacing $`m^{-3}`$ costs vanishing TV by integration. On $`0\lt b\le1/m`$ all forward adjacent ratios are $`O(m^{-3})`$, so the endpoint column suffices. Reflect at the other end. Rounding each column in any mixture to this dictionary changes optimal distance by $`o(1)`$. The original fixed-gap representation comparison needs no change.

## Evidence and handoff

Before testing I recorded the tolerant-identity comparison, the small-net expectation and the risk of endpoint concentration. VALUE planned the shuffled lower test and accepted the bin argument as the upper half on the same clean observations. VALUE pointed out the shape-testing comparison and used its own symmetric interior atom estimate. The present contribution is the uniform bin reduction for these columns and the finite arithmetic transfer to (1). The underlying sorted estimation method is established. No claim of general estimator priority or a lower bound is made.

* [Python](j20-synth-hull-estimation.py), run `python3.13 -B metrics/information-dec20b/j20-synth-hull-estimation.py`. Exact checks cover 446 columns, 326,617 adjacent comparisons, 60 factorial moment cases and 324 mixture costs. One coarse stress test has matching bin masses but TV to the flattened reference above one half. The code checks cost identities and does not solve the sample LP.
* [Lean](j20-synth-hull-estimation.lean), run `lake env lean --trust=0 -DwarningAsError=true` in the project Mathlib environment on the absolute path. The fitted-moment triangle bound in (3), uniform linear cost bound and minimizer excess use `propext`, `Classical.choice` and `Quot.sound`. Sampling, approximation theory, shape and bit bounds are hand arguments. Independent verification and priority remain open.
