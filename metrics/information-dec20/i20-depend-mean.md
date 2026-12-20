# Mean interaction forces a square-root lower bound for one proposal

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Local interaction definition](i20-depend.md) · [Earlier upper example](i20-depend-moment.md) at `f337fc455` · [Bounded cost without the mean assumption](i20-depend-bounded.md) at `874ef6ec9`. Author derivation with partial formal checks. Priority and independent verification are open. Class obligations are unchanged.

## A finite inequality

Let $P$ be positive on $r$ disjoint visible binary triples. Let $`p_i(t)`$ denote the conditional probability of word $t$ in triple $i$ given all other triples. With $`\pi(t)=(-1)^{|t|}`$ assume at every exterior

```math
\min_t p_i(t)\ge s\gt 0,\qquad |\Delta_i|\ge d\gt 0,\qquad \Delta_i=\sum_t \pi(t)\log p_i(t).
```

The sign may vary arbitrarily. At a configuration $x$, let $`w_{ij}(x)`$ be the largest absolute two-block mixed difference of $`\log P`$ at the **actual exterior** $`z=x_{-\{i,j\}}`$,

```math
w_{ij}(x)=\max_{a,a',b,b'}\left|\log\frac{P(a,b,z)P(a',b',z)}{P(a',b,z)P(a,b',z)}\right|,\qquad W=\sum_{i\lt j}w_{ij}.
```

For any one visible pairwise Gibbs law $Q$ with arbitrary unary and pair factors, including complete graphs and unbounded field strengths,

```math
\boxed{\displaystyle \log\sum_x\frac{P(x)^2}{Q(x)} \ge 2 d r\sqrt{\frac{s}{8(r+(1+4/d)\mathbb E_P W)}}-\log4 .}
```

Thus $`\mathbb E_P W=O(r)`$ with fixed $`s,d`$ forces log reverse moment $`\Omega(\sqrt r)`$. This also bounds the log maximum ratio below. The statement uses a single proposal, with no latent variables. A mixture need not have zero log contrast, so the proof does not supply this bound for arbitrary mixtures. There is no computational or timing restriction.

The [folded construction](i20-depend-moment.md) gives log cost $`O(\sqrt{r\log r})`$ even for vanishing mean interaction, with its stated floor and gap. This leaves a factor $`\sqrt{\log r}`$ in log cost between the guarantees. The [bounded-cost construction](i20-depend-bounded.md) omits a mean bound. At any fixed error budget, its bounded cost and the inequality here imply $`\mathbb E_P W=\Omega(r^2)`$, which is also the largest possible order under a fixed floor.

## A signed conditional score

If $Q$ vanishes anywhere, cost is infinite. Otherwise let $`F=\log(P/Q)`$. At any exterior the restriction of $`\log Q`$ to a triple is a sum of functions involving at most two of its bits. Every such term cancels in the alternating sum. This also holds by continuity for positive limits.

Write $`e_i=\mathrm{sign}(\Delta_i)`$ and define

```math
S_i(x)=\frac{e_i\pi(x_i)}{p_i(x_i)},\qquad S=\sum_i S_i.
```

Condition on all blocks except $i$. The sign is fixed and each atom cancels its inverse. Therefore

```math
\mathbb E_i S_i=0,\qquad \mathbb E_i S_i^2=\sum_t1/p_i(t)\le8/s,\qquad \mathbb E_i(S_i F)=|\Delta_i|.
```

The last identity also uses cancellation of the normalizing constant of the target conditional. In particular $`\mathrm{Cov}_P(S,F)\ge dr`$, with no dependence on the size of the proposal fields.

## Charging changes of sign

For distinct $`i,j`$, change only $i$ and write $`w=w_{ij}`$ at their common exterior. Compare the old and new conditional tables for $j$, called $p$ and $q$. The eight log differences $`\log q(t)-\log p(t)`$ have range at most $w$ by the mixed difference definition. Their minimum is nonpositive and maximum nonnegative by normalization. Consequently each has magnitude at most $w$, and the corresponding contrasts $`u,v`$ differ by at most $`4w`$ by pairing the four even entries with the four odd ones.

On this range of log atoms, the derivative of $`x\mapsto e^{-x}`$ has magnitude at most $`1/s`$. If signs change then $`|u-v|\ge2d`$. In both cases

```math
\left|\frac{\mathrm{sign}(u)}{p(t)}-\frac{\mathrm{sign}(v)}{q(t)}\right| \le \frac{w}{s}+\frac{|u-v|}{sd}\le(1+4/d)\frac{w}{s}.
```

This bounds the entire oscillation of $`S_j`$ when only $i$ varies. Condition once more on all blocks except $i$. The cross moment is a signed sum of four differences of $`S_j`$, by cancellation of the $i$th atom. Hence

```math
|\mathbb E_i(S_i S_j)|\le 4(1+4/d)w_{ij}/s.
```

The right side is constant throughout this conditional expectation. Counting both orders and averaging yields

```math
\mathrm{Var}_P S\le\frac8s\left(r+(1+4/d)\mathbb E_P W\right),\qquad \mathrm{Var}_P F\ge\frac{d^2 r^2}{\mathrm{Var}_P S}.
```

The second inequality is Cauchy–Schwarz. In particular, rapid sign changes cannot be treated as free variation of the score.

## From variance to the reverse moment

For a general random variable, a large variance can come from a long negative tail. Here likelihood normalization controls that tail exactly. Put $`L=\log\mathbb E_P e^F`$. We have $`\mathbb E_P e^{-F}=1`$. Center at $`L/2`$ to balance the two exponential moments,

```math
e^{L/2}=\mathbb E_P\cosh(F-L/2) \ge\cosh\left(\sqrt{\mathbb E_P(F-L/2)^2}\right) \ge\tfrac12 e^{\sqrt{\mathrm{Var}_P F}} .
```

The first inequality is Jensen since $`x\mapsto\cosh(\sqrt x)=\sum_{k\ge0}x^k/(2k)!`$ is convex on the nonnegative axis. The second uses the minimum squared error at the mean. Taking logs proves the displayed bound for the actual reverse moment.

## Verification and related work

[Chatterjee, Lemma 1.2](https://arxiv.org/pdf/math/0604634#page=4) controls the second moment of a normalized pseudolikelihood score under a binary quadratic Gibbs law by an exchangeable-pair argument. Here the target need not be pairwise and the statistic uses the inverse full conditional probabilities to read out a signed third-order contrast. The calculation of cross moments uses the mean of the local mixed differences under that target. No external estimation theorem is assumed.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout as in the [earlier checks](i20-depend-bounded.md#checks).

```sh
python3.13 -B metrics/information-dec20/i20-depend-mean.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-mean.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Exact finite tests](i20-depend-mean.py) evaluate 6,144 score entries on four targets, including parity-dependent sign flips, and 16 covariance comparisons with proposal fields through one million bits. Working in unnormalized base-two log units cancels additive constants. For the oscillation checks the script uses the larger base-two mixed differences with a one-nat lower contrast. [Lean](i20-depend-mean.lean) checks the signed reciprocal estimate and the two-sided exponential moment identity. Pinned Lean 4.19.0 at trust zero with prebuilt libraries reports only standard axioms. The other steps, including the final Jensen inequality, are handwritten.
