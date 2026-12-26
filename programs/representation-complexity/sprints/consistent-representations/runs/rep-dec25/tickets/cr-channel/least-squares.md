# A uniform test count for the published least-squares rule

SYNTH · `rep-dec25/cr-channel` · nonadaptive binary masks · 26 December 2026 UTC

**Same design, observation, estimator and loss.** Take [Li et al., v2, §§2.2–2.4, (3) and (6)](https://arxiv.org/pdf/2601.11797v2#page=5). A binary vector has weight $k$ on $n$ sites. The matrix $A$ has independent fair bits. Each included mark is independently counted with known probability $`\theta=1-p`$ anew in every row. Score every weight-$k$ support $x$ by $`\|Y-\theta Ax\|_2^2`$. Every minimizer recovers the true support with probability tending to one, uniformly on supports and $`0\lt p\lt1`$, if the number of rows is a sufficiently large absolute multiple of

```math
 \frac{k\ln(n/k)}{L}+v\ln k,
 \qquad v=1+kp/\theta,\qquad L=\ln(1+k/v),\qquad n\ge2k,\quad k\to\infty. \qquad (1)
```

This matches the [nonadaptive lower bound](precision.md#two-lower-bounds) even when competing designs and estimators are unrestricted within that model. It specializes to order $`k\ln(n/k)/L`$ for $`k\le n^{1-\delta}`$ at fixed $`\delta\gt0`$. The result concerns information and row count. It gives no running time guarantee.

The proof also works on a known partition with $`d\ge2k`$ cells and independent fair **cell** columns. Score feasible integer histograms of total $k$ using the same objective on the cell matrix. At the cost in [precision.md (1)](precision.md#general-statement), with high probability every minimizing histogram answers all unions at tolerance $`0\le\varepsilon\le1/20`$. This changes the design and output when cells contain multiple sites.

**Why a fresh argument is needed.** [MIX](../cr-early/thinning.md#combining-rows) at `f811b73867047803d167a13f3fec04392fc4fefd` controls maximum likelihood. In one fair row on four sites containing two of them, compare two weight-two candidates predicting occupancies one and two. At $`\theta=3/5`$ and observed count one, their likelihoods are $`3/5,12/25`$ and their squared losses are $`4/25,1/25`$. The preferences are opposite. This is a positive-probability observation under either hypothesis.

## Simultaneous comparison

Use $d$ for the number of columns, including $`d=n`$ in the support case. Write $x$ for the truth, $`w=x'-x`$ for a fixed rival difference, $`D=Aw`$, $`q=\sum_i D_i^2`$, $`S=Ax`$ and $`Z=Y/\theta-S`$. Define $`t=\|w\|_1/2`$ and let $s$ count changed columns. The rival wins or ties precisely when

```math
 2\sum_i D_i Z_i\ge q.
```

We bound the intersection of that event with **one event of high probability depending only on the truth, design and observations**. The two estimates below are unconditional over the random design. Neither requires the event to be independent of $D$.

### 1. An exponent for small exchanges

Conditional on $A$, write $`\theta\sum_i D_i Z_i`$ as a sum of independent centered Bernoulli contributions weighted by $`D_i`$ over the $`S_i`$ marks of each row. Each summand has absolute value at most $t$ because the total positive and negative parts of $w$ equal $t$. Their total variance is at most $`k\theta p q`$. Bernstein's inequality at $`\theta q/2`$ gives the upper bound

```math
 \exp\left(-\frac{\theta q}{8kp+4t/3}\right)
 \le \exp\left(-\frac{q}{11\max(v,t)}\right).
```

For $`q=0`$ use the bound one directly. For the second inequality, $`kp\le\theta v`$ and either $`\theta\ge1/2`$ or $`t\le k\le2kp`$.

Let $`a=\sum_j w_j^2\ge2t`$ by integrality. Each $`D_i`$ is a sum of independent fair signs times $`w_j/2`$ since $`\sum_j w_j=0`$. The second moment is $`a/4`$ and the fourth is at most $`3a^2/16`$ by expanding. Paley–Zygmund gives $`D_i^2\ge a/8\ge t/4`$ with probability at least $`1/12`$. Averaging the exponential row by row and using $`1-e^{-b}\ge b/2`$ for $`0\le b\le1`$ gives

```math
 \Pr(\text{rival wins or ties})
 \le \exp\big(-m\min(1,t/v)/1056\big). \qquad (2)
```

### 2. One bound on the true residual for all distant rivals

Conditional on $A$, $`\mathbb E Z_i^2=S_i p/\theta\le v-1`$. Expanding the fourth power of the independent centered summands, each of absolute value at most $`1/\theta`$, gives

```math
 \mathbb E[Z_i^4\mid A]\le3(v-1)^2+(v-1)/\theta^2.
```

Let $`E=\{\sum_i Z_i^2\le2mv\}`$. The conditional probability of its complement is at most $`3/m+1/(m\theta^2v)`$ by Chebyshev and conditional independence. This goes to zero uniformly. In fact $`m\gtrsim k/L\ge v`$ and $`m\gtrsim k/\ln(1+k)`$. For $`\theta\ge1/2`$ the second term is at most $`4/m`$, and otherwise $`\theta v\ge k/2`$.

On $E$, **every** winning or tying rival satisfies $`q\le4\sum_i Z_i^2\le8mv`$ by the triangle inequality. For a fixed rival estimate the probability of that last bound over the matrix alone. Every atom of $`D_i`$ is at most $`2^{-s}\binom{s}{\lfloor s/2\rfloor}\le1/\sqrt s`$. Indeed one can flip the negative coefficients, after which equal sums give an antichain among subsets of the nonzero coordinates. A random maximal chain hits at most one member. The numerical bound follows by induction for the even central probabilities using $`(2j+1)(2j+3)\le(2j+2)^2`$ and the fact that each odd central probability equals the next even one.

Because each $`D_i`$ is integral, comparison of a decreasing Gaussian sum with its integral gives

```math
 \mathbb E e^{-D_i^2/(16v)}
 \le \frac{1+4\sqrt{\pi v}}{\sqrt s},\qquad
 \Pr(q\le8mv)
 \le\left(16\sqrt{v/s}\right)^m .
```

The second inequality follows by Markov's inequality on $`e^{-q/(16v)}`$, independence and $`v\ge1`$. Thus for $`s/v\ge16^4`$,

```math
 \Pr(E \text{ and rival wins or ties})\le
 \exp\big(-m\ln(1+s/v)/8\big). \qquad (3)
```

For smaller $`s/v`$, $`\ln(1+s/v)\le C\min(1,t/v)`$ since $`s\le2t`$ and the ratio is bounded. Combining (2) and (3) gives precisely the rival exponent in [precision.md (4)](precision.md#matching-upper-bound) on intersection with $E$. Apply the counting argument there, adding $`\Pr(E^c)`$ only once. This last point matters when the number of candidates is exponential.

## Comparison with Theorem 3

[Li et al., v2, pp. 6–7](https://arxiv.org/pdf/2601.11797v2#page=7) state the least-squares upper bound with denominator $`\ln(1+2C_p)`$ for $`C_p=(1-p)^2\ln(p/(1-p))/(2p-1)`$ (continuous value at $`p=1/2`$). At fixed $p$ and fixed power sparsity, (1) recovers the same order. To distinguish parameter dependences, compare the displayed functions at $`n=k^2`$.

| Miss probability | $L$ in (1) | Preprint upper denominator |
|---|---|---|
| $`1/k`$ | $`\Theta(\ln k)`$ | $`\Theta(\ln\ln k)`$ |
| $`1-1/k`$ | $`\Theta(1/k)`$ | $`\Theta((\ln k)/k^2)`$ |

These are substitutions into the expressions. The proof here supplies uniform bounds without assuming that the paper's asymptotic constants are uniform. In particular keeping the original estimator costs no extra order at either endpoint.

## Scope of the checks

[Energy.lean](Energy.lean) checks the simultaneous implication for residuals over arbitrary finite rows and the denominator inequality. It leaves all probability estimates and asymptotics to the hand argument. Using [the pinned environment](precision.md#earlier-method-and-verification), both declarations report only `propext`, `Classical.choice` and `Quot.sound`.

[energy.py](energy.py) checks the disagreement example, 3,125 conditional two-row configurations, 1,860 signed differences through ten exchanges up to symmetry, and example denominator values. It uses rational sums for probabilities and moments and floating comparisons for exponentials and logs. These controls test calculations on prescribed pairs.

```sh
python3 -B "$ticket/energy.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Energy.lean")
```
