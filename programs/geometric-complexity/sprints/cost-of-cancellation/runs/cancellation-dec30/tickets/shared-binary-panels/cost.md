# What it costs to allow simultaneous optimizers

Consider any polytopal $H$ and $`P\supseteq C_n+H`$ exact in support on the [mixed prices (39), (42)](panels.md), including the special case $`P=C_n+H`$. Use any one lift of $P$ with $b$ inequalities or one nonnegative table of that width on all these sums. No equivariance is needed. Suppose $H$ has a lift with $`a_-`$ inequalities. Allow free equations, unbounded fibers and all tied maximizers. Only the tested support values, and one column per visible sum across prices, are needed.

Fix $`4a-1\le N`$, with $`a=\Theta(N)`$. Use every selector set of size $a$ within those $4a-1$ data labels, taking the complement in the **full** data set as payload. In each of $p$ positions choose just one profile for each split. The choices may vary across positions. Let $w$ denote such a price with positive order step $`\delta_w`$. Require the genuine binary winning rule of (39) and the earlier prices tied on all paired words, as proved for (42).

Sample one split independently and uniformly for each position. For any tuple of prices so obtained define the best common normalized deficit as

```math
        \eta=\min_{y\in H}\ \frac1p\sum_{w\ {\rm in\ tuple}} \frac{h_H(w)-w\cdot y}{\delta_w C}, \qquad C=100N^3 .
```

There is an absolute $`\kappa\gt0`$ such that for all sufficiently large $N$, with $`\rho=\min(1,b\,2^{-\kappa a})`$,

```math
      \Pr[\eta=0]\le 2^{a_-}\rho^p,\qquad \Pr[\eta\le 1/32]\le 2^{a_-+p}\rho^{\lceil p/2\rceil}.           \qquad (57)
```

In particular if a positive fraction of the tuples permit even that average deficit, then $`a_-=\Omega(pN)`$ for polynomial positive width. If every tuple permits an exact common optimizer then

```math
                      a_-+p\log_2 b\ \ge\ \kappa pa .                 \qquad (58)
```

Thus $`a_-=o(pN)`$ under this sharing requirement forces $`b=2^{\Omega(N)}`$. The [control (55)](control.md) meets the order of the cost on the negative side. This is a bound on **an extra simultaneous-optimizer property**. Nothing forces an arbitrary addition to have that property.

## Proof

At one position fix any $`y\in H`$. Mark a row good for this point if its normalized deficit is at most $1/16$. This use of a numerical threshold is independent of any slot designation. Let $`\alpha`$ be the fraction of marked rows. For each subset $B'$ of size $a$ in the pool take the paired binary word with those data bits on, the counter for this position set to $a-1$ with correct product bits, and all remaining free logical bits fixed once. Use the same physical realization plus $y$ on all rows. Divide each slack by $`\delta_w C`$ and zero the unmarked rows. This table has nonnegative rank at most $b$.

On disjoint pairs the selector count is zero and the payload size is $a$. Thus $`E_B=1`$ and the binary contribution to a marked entry is $1+2/C$. On singleton intersections, $`E_B=0`$ and the binary contribution is at most $`2N^2/C`$. The other contribution on either event is between zero and $1/16$ in the marked rows. Write $`D_0,D_1`$ for the conditional uniform laws on these events. Each has the same uniform row marginal, so for the resulting matrix $M$,

```math
         \tfrac12\mathbb E_{D_0} M-\mathbb E_{D_1}M \ \ge\ \alpha(1/2-1/16-2N^2/C)\ \ge\ \alpha/3.
```

Apply [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, equation (5)](https://arxiv.org/pdf/1204.0957v3#page=10) with parameter $1/2$ to each rank-one product, extending by zero outside the fixed-weight layer. The maximum of each product on the two events is bounded by two, because it is bounded by the total there. The right side after summation is at most $`2b\,2^{-a/(64\ln 2)+O(\log a)}`$. This proves $`\alpha\le\rho`$. The same argument works for the bare singleton test with the disjoint loss $`C-a^2`$. Unlike [the variable-column estimate](../expanded-probes/columns.md) at `578aa0872bdc7be8192688ebf1387a80a2811c2f`, the point here is common to all columns in a marked row set, so no clipping estimate is needed.

The minimum defining $`\eta`$ is attained at a vertex, since the sum of deficits is affine in the point. Even an optimizer originally in a positive-dimensional face gives this conclusion. For a fixed vertex, the marked events in the different positions are independent and each has probability at most $`\rho`$. A common optimizer implies all are marked. Average deficit at most $1/32$ implies at least $`\lceil p/2\rceil`$ are marked. A union bound over index subsets gives the second estimate with the factor $`2^p`$. Finally $H$ has at most $`2^{a_-}`$ vertices. Each vertex exposes a distinct preimage face in any lift and a nonempty face is determined by the inequalities tight throughout. A union bound over vertices proves (57). The multiplication of probabilities has no interpretation as addition of panel ranks.

## The positive budgets

For [the containing display](control.md), the exceptional count is also sharp in order under the stated good budget. On a balanced split, (44) works with its true columns on the tested prices because all the slacks agree there. For any redesign on this display with $`|J|=o(n^3)`$, $`r_\tau\le e`$ since there are only $e$ exceptional generators. Consequently

```math
                  t\log_2(m!)\le e+(e+2(t+1)T)\log_2 m ,
```

forcing $`e\ge(1-o(1))tm=\Omega(D)`$. This conclusion needs the full order family, whereas (57) used one profile per split. For fixed $p$, total width in (55) has optimal order $`D\log D`$ as well, by counting the distinct faces witnessed by the singleton chains. Indeed for fixed role assignments one may keep one common translating point for all orders on the split. The first differing prefix then gives a point winning on one row but not the other. No optimality in the growing factor $p$ of the total positive cost is claimed.
