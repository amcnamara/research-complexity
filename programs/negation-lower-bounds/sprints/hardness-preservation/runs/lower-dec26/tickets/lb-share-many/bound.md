# One absolute choice of the class bound

A sufficient choice in [the real array lemma](means.md) is
```math
D=\lceil e^{100}\rceil . \qquad (11)
```
With the separate remainder we can take $`d=D+1`$. The exponent in the [positive circuit cost](gates.md) is consequently very large. This estimate only serves to fix the quantifier before the length. Neither the precision of a graph estimate nor any length-dependent convergence rate is a circuit parameter.

## Graph growth with a specified constant

Here is the [one-sided product argument](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/growth.md#a-one-sided-product-estimate) with the constants needed for (2). On a finite product of independent coordinates, for a function $`0\le f\le1`$ let $`D_i f`$ be its maximum over changes of coordinate $i$ minus its value, and $`J(v)=v(\sqrt{\ln(e/v)}-1)`$ with $`J(0)=0`$. Then
```math
J(\mathbb E f)\le\mathbb E\sqrt{J(f)^2+2\sum_i(D_i f)^2}. \qquad (12)
```
For one coordinate set $`M=\max f\gt0`$ (zero is immediate), $`A=\sqrt{\ln(e/M)}`$, and take the tangent line $P$ to $J$ at $M$. For $`0\lt v\le M`$,
```math
0\le -J''(v)=\frac{1}{2v\sqrt{\ln(e/v)}}+\frac{1}{4v\ln(e/v)^{3/2}}\le\frac{3}{4Av}.
```
Thus $`0\le P(v)-J(v)\le3(M-v)^2/(4AM)`$ by integrating $`(z-v)/z\le(M-v)/M`$ from $v$ to $M$ and using continuity at zero. The endpoints of $P$ are $`M/(2A)`$ and $`M(A-1)`$, both at most $`MA`$. Hence $`P^2-J^2\le2(M-v)^2`$. Use $`J(\mathbb E f)\le\mathbb E P(f)`$. For induction, average out the last coordinate and apply the bound on the others. Bound the first component of the resulting Euclidean norm by the one-coordinate estimate. Each other component is at most its average before eliminating the last coordinate, since a maximum of averages is at most the average of the maxima. Convexity of the norm proves (12).

For the indicator of graph rejection at $s$ under the independent sampling-by-swaps coordinates, the right side vanishes except outside the event where changing one coordinate suffices to reject. It is at most $`\sqrt{2s}`$ there. One edge exchange changes the independence number by at most one, so this requires independence number $`\lceil w/2\rceil`$. Here $`p_s\le1/w`$ and $`s\le8w`$, giving probability at least
```math
p_s\sqrt{\ln(e/p_s)}/(8\sqrt w)
```
on that level eventually.

The expected isolate count is
```math
w\prod_{j=0}^{s-1}\left(1-\frac{w-1}{Q-j}\right)
\ge w e^{-16-o(1)}\ge2w e^{-18}.
```
Changing one swap choice changes the isolate count by at most four. Bounded differences therefore give probability $`e^{-\Omega(w)}`$ below $`w e^{-18}`$ isolates. Discarding this probability leaves at least half the preceding level bound since $`p_s\gt e^{-8L}`$. Joining two isolates with the next edge has conditional probability at least $`e^{-36}/2`$ on every remaining graph and reduces its independence number by one. Thus $`c_0=e^{-40}/32`$ suffices in (2). All sampling here concerns the proof of a counting inequality.

## Comparison with the quantile

Equation (3) permits $`C=17`$. The central contribution in its proof has constant $`8\cdot2=16`$ and the exponential tail is smaller than one more unit for each fixed $D$. Since $`q_s\ge c_1 p_s`$ and $`p_s\le1/w`$, one can take $`C_1=2`$ eventually even without knowing $`c_1`$ explicitly. With (11),
```math
17\sqrt{6/D}\le17\sqrt6\,e^{-50}\lt e^{-40}/32.
```
This meets the strict comparison used in (4). The length need only be sufficiently large for this **one** fixed $D$, including $`N\gt V+1`$ and $`D=o(w)`$ as $w$ grows. There is no limit in the number of classes after taking the length large.
