# Varying the upper packing scale in the same family

Use the [definitions, two outputs and physical costs](budget.md) at `496ffd047fbec9d7ef5a71c5f7fc8cc7779cf20f`. Keep the same graph, constants, charge and exact closures. This is an upper result.

Let $`1\le X=X(P)\le P/\ell`$. Include simultaneously every packing with piece sizes from $`T_0`$ to $`\min(n,\lfloor X\ell\rfloor)`$, allowing mixtures as before. Empty ranges are immaterial. Choose the circuit using only this upper bound and the host. The two outputs have total cost $`O(P^{29/4})\le P^8`$ eventually, using

```math
 k\le \ell-\log_2\ell+\log_2(1+\log_2 X)+O(1) .\qquad (1)
```

The additive constant and threshold for sufficiently large order can be taken independent of $X$. At bounded $X$ the [sharper size estimate](budget.md#physical-circuit-cost) applies. Every prescribed subpolynomial maximum size with $`\log_2 X=o(\ell)`$ still permits a growing NOT saving on its full union of direct images, including either full side separately. For example, if $`X=(\log_2\ell)^d`$ for fixed $`d\gt0`$, the additional term is at most $`\log_2(1+d\log_2\log_2\ell)`$. If $`X=P^\epsilon`$ for a fixed $`0\lt\epsilon\lt1`$, (1) guarantees no growing saving. This gives one rank for each prescribed upper range. It does not assume a circuit can learn a smaller active range from the input.

## Scale the covering sets first

Write $`a=1+h'/4\gt1`$ for the [physical expansion growth factor](budget.md#cover-all-regions-without-determining-the-partition). Use

```math
 r=\lceil r_0+K\log_2 X\rceil,\qquad K\log_2 a\ge 2.
```

The center tree estimate of [Lift2](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/nets.md) at `c060812c806717c8acbca153a2de1d39121b3dfc` now bounds the size of its connected set by

```math
 1+\frac{(4r+1)DX\ell}{a^r}
 \le 1+\frac{(4r_0+5+4K\log_2 X)D\ell}{a^{r_0}X}
 \le\delta\ell .
```

The last step holds uniformly by fixing $`0\lt\delta\lt1/16`$, taking $`r_0`$ sufficiently large and then $P$ large. Indeed $`(\log_2 X)/X`$ is bounded. The number of connected sets to list is still at most $`P^{5/4}`$ with room for singletons. A radius-$`2r`$ neighborhood of one vertex has at most $`2\cdot3^{2r}`$ vertices, even if it saturates the graph. Hence every listed set uses at most

```math
 h=\min\{P,\lceil H\ell X^\gamma\rceil\},\qquad
 \gamma=2K\log_2 3
```

ports for fixed sufficiently large $H$. There are $`O(P^{9/4})`$ local tests even charging one response per vertex per set. The direction and hull arguments are unchanged.

## Fit all the tests at one rank

Take $`L_X=1+\log_2 X`$, $`t=c\ell/L_X`$ and $`w=\max(1,\lfloor t\rfloor)`$. Choose the constant $`0\lt c\lt 1/4`$ so small that

```math
 c\big(\log_2(2eH/c)+1+\gamma\big)\lt 1/2.
```

For $`t\ge 2`$ we have $`w\le t\le h/2`$. Since $`z\log_2(eh/z)`$ increases up to $h$,

```math
\begin{aligned}
 \log_2\sum_{j=0}^{w}\binom hj
 &\le t\log_2(eh/t)\\[0pt]
 &\le\frac{c\ell}{L_X}
 \big(\log_2(2eH/c)+\log_2 L_X+\gamma\log_2 X\big)
 \le\ell/2.
\end{aligned}
```

For $`t\lt 2`$ we use just $`1+h\le1+P`$ cleared sets per cut. In either regime the [clipped computation](budget.md#physical-circuit-cost) uses $`O(P^5)`$ binary gates per test, since $`h,w\le P`$, including the outside thresholds and gating. The shared selector and final formulas are within the same total bound. Thus the physical exponent is at most $`5+9/4=29/4`$. The width always satisfies $`w\ge t/2`$, giving (1) from $`k=\lceil\log_2(1+\lfloor P/w\rfloor)\rceil`$.

The [Lift2 ball construction](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/host.md#one-test-for-all-bounded-radius-placements) and [its growing-width calculation](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/bands.md#costs-at-growing-width) at the same Lift2 revision already give a saving for local negative obstructions of sublogarithmic radius. The estimate here can use the logarithm of the **ratio** of the largest piece size to $`\ell`$ in the price, pays for both outputs, and interpolates to bounded ratios. At large radii neither (1) nor the [fixed-profile collision](budget.md#a-necessary-distinction-at-larger-scales) settles the best possible width.
