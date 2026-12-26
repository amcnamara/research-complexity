# The extra margin in the dyadic test is necessary

DEPEND · `cr-dyadic` · `reuse` · candidate hand proof. The supervisor's [five-block calculation](../../reports/2026-12-26-063558-five.md#when-profile-error-alone-exhausts-the-tolerance) at `e20f87f90376bc59c0a7a210569d02b23d0deff0` already uses a single count tuple to recover slack. The [earlier two-block argument](../cr-two-marks/profiles.md#proof-of-7) at `b60c979d73c9a3701a9965e717b77192969cab1a` rescales a template and adds a law on several tuples. Here the cell profile can vary arbitrarily with $n$. Several cells can have a deficit at once.

## A sufficient upper test at equality

Keep the setting of [the hierarchy](hierarchy.md#claim-and-scope) at `9d3de83aae8d2f62f1bb0470bd47c16c378b38b0`, dropping only its heavy-cell premise. Take $`0\lt\epsilon\lt1`$. Suppose the target profile on $`\mathbb F_2^m`$ is within TV **at most** $`\epsilon`$ of the convex hull of distributions uniform on affine subspaces of dimension $s$. Then a single list of finite quadratic components achieves TV at most $`\epsilon`$ with

```math
 K=O_{m,s,\epsilon}\!\left((n\log(2n))^{(m-s)/2}\right)
   =o\!\left(n^{(m-s+1)/2}\right). \qquad (10)
```

Choose a witnessing profile and lift it to a law $Q$ uniform within cells. Its TV distance $`\delta`$ to $P$ is unchanged. If $`\delta\le\epsilon/2`$ the [affine upper bound](hierarchy.md#affine-controls-and-sharpness) with constant slack suffices. Otherwise there is a cell $c$ with

```math
 P(c)-Q(c)\ge \eta,\qquad \eta=\epsilon/2^{m+1}.
```

Among the at most $`(n+1)^m`$ joint block counts in $c$ choose a most probable tuple under the uniform law on $c$. Its conditional probability $`\mu`$ is at least $`(n+1)^{-m}`$. Let $W$ be uniform on this tuple, and set $`\alpha=\eta\mu`$. On its support $`\alpha W\le P-Q`$ pointwise. Consequently

```math
 \min(P,(1-\alpha)Q+\alpha W)
 \ge (1-\alpha)\min(P,Q)+\alpha W
```

pointwise, both on the tuple and elsewhere. Summing gives TV at most $`(1-\alpha)\delta`$, leaving at least $`\zeta=\epsilon\eta(n+1)^{-m}/2`$ of the tolerance. No proportionality between the other cell masses is needed.

For each affine law in $Q$ use its $`r=m-s`$ defining count equations. Each count has at most $`mn`$ sites. Under fair signs, its centered exponential moment at real $u$ is at most $`\cosh(u/2)^{mn}\le\exp(mnu^2/8)`$. Here comparing the power series gives the last inequality. Optimizing the exponential bound for both tails gives probability at most $`2\exp(-2w^2/(mn))`$ of deviating by more than $w$. Use

```math
 w=\sqrt{\frac{mn}{2}\ln(2^{r+2}r/\zeta)}.
```

The density bound $`2^r`$ and union bound make each truncation cost at most $`\zeta/2`$. The number of different affine subspaces is bounded in terms of $m$ only. For every retained tuple and the one extra tuple use finite squared-deviation penalties with strength $`mn\ln 2+\ln(2/\zeta)`$. Their TV costs average to at most $`\zeta/2`$. Flatten the indices and their prechosen probabilities. This proves (10).

## Counterexample and a two-block check

For any fixed $`0\lt\epsilon\le1-2^{-s}`$, start with a law uniform on one affine subspace of dimension $s$. Move exactly $`\epsilon`$ of the total mass from its other cells to one cell, keeping words uniform inside each cell. The new maximum is $`2^{-s}+\epsilon`$. The original profile witnesses (10). Therefore replacing the fixed positive margin in (3) by equality at the error budget would be false.

For the [two separate half tilts](../cr-two-marks/cells.md#sharp-obstruction-to-sharing-via-one-parity) at `6de5c24d7931a923b9709281523f764eeb6c7e13` take $`m=2`$, $`s=1`$ and $`\epsilon=1/16`$. In order $`++,+-,-+,--`$ the respective profiles $`(9,3,3,1)/16`$ and $`(8,3,3,2)/16`$ differ by exactly this amount. The latter mixes the three pairs through the first cell with weights $`3/8,3/8,2/8`$. Thus (10) gives $`O(\sqrt{n\log(2n)})`$ labels at equality. Testing just the first block gives $`\Omega(\sqrt n)`$ by (5) in the cited comparison. This leaves a logarithmic factor open. For general profiles (10) is only sufficient. Failure of the convex hull test does not prove a lower bound for unrestricted quadratics.
