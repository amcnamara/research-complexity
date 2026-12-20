# When a signed repair gives linear TV loss

RANK · `i20-rank-linear` · 20 December 2026 · [mask estimate](i20-rank-linear-masks.md) at `0196d364d` · [one-sided projection obstruction](i20-rank-linear.md) at `d7e0061ee`

## Two cuts can be repaired linearly in signed spaces

Write a finite word as three successive blocks $`X,Y,Z`$. Let $A$ and $B$ be probability fits for the cuts after $X$ and after $`XY`$. Denote the ordinary ranks there by $r$ and $s$. Put $`\delta=\|A-B\|_1`$ with entrywise absolute sum. If the fits have TV errors $`\alpha,\beta`$ from a common target, then $`\delta\le2(\alpha+\beta)`$.

There is a common **signed** table $C$ in the column span of $A$ on $X$ and the row span of $B$ on $Z$, with

```math
\|C-A\|_1\le r\delta,\qquad
\|C-B\|_1\le (r+1)\delta .
\qquad (1)
```

To see this, take a basis $`u_1,\ldots,u_r`$ of maximum absolute determinant in the unit ball of the column space of $A$, with respect to any fixed coordinates there. A maximum exists by compactness and is positive. The coordinate functionals on this basis have norm at most one by replacing a column in the determinant. Extend them to the whole space with the same norm by real Hahn–Banach, writing the extensions as $`h_i`$. This gives a projection

```math
L f=\sum_i u_i h_i(f)
```

with norm at most $r$ on absolute sums. Apply it on the $X$ coordinate to $B$ to get $C$. The $Z$ rows remain in their span since the same linear combinations apply for every $z$. The identity $`C-A=L(B-A)`$ proves (1).

The signed difference $`C-A`$ splits into nonnegative terms of the two signs at the $X$ cut. More precisely use factors $`u_i(x)`$ and $`h_i((B-A)(\cdot,y,z))`$, and split each factor into positive and negative parts. The sum of the resulting unsigned terms has nonnegative rank at most $r$ because it is the sum of products of absolute values, and its mass is at most $`r\delta`$. Each sign separately costs at most $`2r`$ terms. For $`C-B`$ use the same basis argument in the $Z$ span, obtaining nonnegative rank at most $s$ for the unsigned sum, mass at most $`s(r+1)\delta`$ and at most $`2s`$ terms per sign. These bounds require **separate** unsigned sums.

## One common envelope would suffice

The following certificate works at any number of cuts. Let $P$ denote the target on $N$ sites and $`F_t`$ the probability fits with TV errors $`\alpha_t`$. Suppose there is a common signed table $C$, and a single nonnegative table $D$ of mass $b$, such that at each cut $t$ there are nonnegative tables $`U_t,V_t`$ satisfying

```math
C=F_t+U_t-V_t,\qquad U_t+V_t\le D .
\qquad (2)
```

At cut $t$, assume the four nonnegative ranks of $`F_t,U_t,V_t,D`$ sum to at most $r$. For any $`0\lt\varepsilon\lt1`$ and $`r=O(\log(N/\varepsilon))`$, there is a sequential quantum generator of dimension polynomial in $`N/\varepsilon`$ with TV error at most

```math
2\min_t\alpha_t+3b+\varepsilon .
\qquad (3)
```

In particular a common envelope of mass at most a constant times the sum of the fit errors would suffice for linear loss. All tables are used offline. The instruments may depend on time and horizon. No persistent label is free.

To prove this, form $`G=C+2D`$ and $`T_t=F_t+2D+U_t+V_t`$. Then

```math
T_t/3\le G=T_t-2V_t\le T_t,\qquad
\|G-P\|_1\le 2\alpha_t+3b .
```

Indeed $`V_t\le D`$ and $`G\ge F_t+D`$. The mass $g$ of $G$ is at least one and the TV of $`G/g`$ from $P$ is at most $`\|G-P\|_1`$ by triangle inequality.

At cut $t$ use the nonnegative product terms of $`T_t`$ as weights, grouped by whether they come from $`V_t`$. At each positive entry the hit probability $`z=V_t/T_t`$ is at most $`1/3`$. For $k$ independent draws and $l$ hits use the output

```math
1-\sum_{j=1}^k q_j 2^j\frac{\binom lj}{\binom kj},
\qquad \sqrt{1-x}=1-\sum_{j\ge1}q_j x^j.
```

The coefficients are nonnegative with sum one by the binomial series and its limit at one. The absolute output is at most $`2^k`$. Its expectation $M$ approximates $`\sqrt{1-2z}`$ within $`(2/3)^{k+1}`$ by counting the probability of all hits on a uniform subset of size $j$. Set $M$ to zero at zero total weight.

The [clock estimate (2)](i20-rank-linear-masks.md#random-clocks-for-normalized-nonnegative-scores) applies to this count function by scaling and taking positive and negative parts. Its entrywise multiplier on Schatten 4 and by duality on Schatten $`4/3`$ has norm $`2^{O(r+k)}`$. By the [nonnegative square-root estimate](i20-rank-lifts-nonnegative.md#a-probability-table), the amplitude $`M\circ\sqrt{T_t/g}`$ has Schatten $`4/3`$ norm $`2^{O(r+k)}`$, using $`\sum T_t\le3g`$. Its Euclidean error from $`\sqrt{G/g}`$ is at most $`\sqrt3(2/3)^{k+1}`$. Choosing $`k=O(\log(N/\varepsilon))`$ makes this at most $`\varepsilon/(2\sqrt N)`$. Truncating to polynomial rank costs at most that much again by the singular tail bound of order rank to the power $`-1/4`$. [Nested projection and right-support isometries](i20-rank-lifts-nonnegative.md#one-paid-sequential-realization) then give one paid sequential generator within TV $`\varepsilon`$ of $`G/g`$. This proves (3).

## The original fits can force expensive domination

Even the weaker condition $`|C-F_t|\le D`$ for the supplied fits can require exponential mass at small nonnegative rank.

Let $X$ be one fair bit, and $Y$ and $Z$ be independent uniform $m$-bit strings independent of $X$. This gives target $`P=B`$. Put $`M=2^m`$. At the cut after $X$ alone take $`A=(1-\eta)P+\eta R`$, where $R$ keeps $X$ independent and takes $`Y=Z`$ uniform, with $`0\lt\eta\lt1`$. All other fits equal $P$. Every fit has nonnegative rank one at its own cut and the entire fit error is $`\eta(1-1/M)`$.

If $`|C-A|,|C-B|\le D`$, then $`2D\ge|A-B|`$ for **any** signed choice of $C$. Sum over $X$ to get a matrix $J$ on $`Y,Z`$ of the same mass $b$ as $D$. Its diagonal entries are at least $`\eta(M-1)/(2M^2)`$. If the nonnegative rank of $D$ at $`XY\mid Z`$ is $s$, then $J$ has a nonnegative decomposition $`\sum_{i=1}^s f_i g_i^\top`$ by summing the left factors. Hence

```math
\sqrt{\eta(M-1)/2}
\le\sum_y\sqrt{J_{yy}}
\le\sum_i\sqrt{\|f_i\|_1\|g_i\|_1}
\le\sqrt{sb}
```

by subadditivity of the square root and two applications of Cauchy–Schwarz. The required ratio of mass to fit error is thus at least $`M/(2s)`$. This also applies to exponentially small $`\eta`$. For example $`\eta=1/M`$ and $`\varepsilon=1/M`$ still allow only $`s=O(m)`$ in the certificate.

The true uniform law here has width one. Replacing the supplied fits by exact ones makes the certificate trivial. The example excludes a universal construction of (2) that insists on retaining arbitrary supplied fits. It leaves room for changing them while controlling aggregate error.

## Handback

The general linear guarantee remains open. The [projection lower bound](i20-rank-linear.md) excludes direct one-sided compression of the true amplitude with linear rejection cost. Equations (1)–(3) isolate a different gap in trying to repair the fits before compressing. A reopening condition is a way to select replacement fits with a common low-rank envelope of sufficiently small mass, another positivity-preserving repair, or a lower bound against physical instruments that can freely choose a nearby law.

[Python](i20-rank-linear-repair.py) checks a signed two-cut projection with a negative entry, 350 block majorants saturating the diagonal calculation alone and 48 exact count expectations. [Lean](i20-rank-linear-repair.lean) checks `LinearRepair.ratio` and `diagonal` with `propext`, `Classical.choice` and `Quot.sound`. The matrix bounds and realization are handwritten.

```sh
python3.13 -B metrics/information-dec20/i20-rank-linear-repair.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-linear-repair.lean)
```
