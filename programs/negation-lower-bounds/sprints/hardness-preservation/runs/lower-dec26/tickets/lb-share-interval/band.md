# One ordered output with a single unresolved active band

**Unconditional construction.** Set
```math
\beta=r/Q,\qquad v_0=(1+\beta)s_0,\qquad x=\sqrt{s_0 L}.
```
For an absolute constant $K$ at every sufficiently large length there is one deterministic increasing rule of the prescribed two counts and the whole tree word satisfying **all three integer equations (2)** on the active ranks
```math
0\le v\le v_0-Kx\qquad\text{and}\qquad v_0\le v\le100w . \qquad (24)
```
In particular it gives the requested exact original pinned and unpinned counts **including padding through total $`v_0-Kx`$**. The upper interval in (24) applies before padding. Unknown discrepancies in the middle can convolve into upper padded totals. This is why (24) does not answer the whole question. The unresolved active band is on the low side of the transition, has width $`O(\sqrt{wL})=o(w)`$ and contains the moderate deviations in [the persistence test](persist.md).

The construction extends [the unconditional prefix](lift.md) without (17). Moreover for each graph edge it admits **one fixed adjacent pivot** on a tree subcube of dimension at least $w$. This goes beyond just allowing long chains of active rows in the definition.

## 1. Truncate one graph response

Run [the lift](lift.md#2-start-from-the-ordered-numbers) through $100w$ with the following substitute for (11),
```math
f(i,l)=(1-\lambda)(p_s-p_\sigma)_+\,\mathbf1_{s\ge\tau},\qquad
s=i+l,\quad \tau=\min\{s:p_s\ge w^{-100}\}.
```
Use the same rare terms and $`b(s)`$. Here $`\tau\gt\sigma`$, and the substitute is increasing with each nonzero entry at least $`w^{-101}`$. Define the modified target to have graph fraction $`\min(p_s,p_a)+b(s)+f(i,l)`$. This depends only on $s$. Use sections 2–3 of the lift to correct the omission at small tree weights and the added polynomial terms for **that** target. Those steps solve real equations without using integrality. Their slack at a graph step uses the uniform portion of each jump and hence still holds.

It remains to add the missing part $`(1-\lambda)(p_s-p_\sigma)`$ for $`\sigma\lt s\lt\tau`$ in the observations, only on the two required intervals. Write
```math
J_v(s)=\binom Qs\binom r{v-s}.
```
Its successive ratio, at feasible neighbors with $`s\ge w/3`$ and $`v\le100w`$, is
```math
\frac{J_v(s+1)}{J_v(s)}
=\frac{(Q-s)(v-s)}{(s+1)(r-v+s+1)}
=(1+O(1/w))\frac{v-s}{\beta(s+1)}. \qquad (25)
```
Each component of the missing vector is bounded by the sum of $`J_v(s)d_{v-s}p_s`$ over the missing graph counts.

## 2. The lower interval

There is no missing part for $`v\le\sigma+t`$. Choose a fixed $M$ large enough that
```math
s_-=\lfloor s_0-Mx\rfloor\le \sigma-x.
```
This is possible by [the location of the cut](lift.md#1-graph-estimates-used-for-the-lift). We need the graph estimate
```math
p_{s_{-}-2}\ge e^{-C_M L} . \qquad (26)
```
Use the same binomial from the isolated four-vertex components as in the proof of (12). The unconditional mean of independence number at this count differs from $`\lceil w/2\rceil`$ by $`O_M(x)`$ since one step changes it by at most one. With probability at least a positive constant the number of components is linear and the conditional mean is within $`O(\sqrt w)`$ of the unconditional mean. A point at $`\lceil w/2\rceil-1`$ then has conditional probability at least $`w^{-1/2}\exp(-O_M(x^2/w))`$. This follows from Stirling for a binomial of linear size with success probability one quarter at distance $`O_M(x)=o(w)`$ from its mean. This proves (26). In particular these counts are above $a$.

For $`\sigma+t\lt v\le v_0-Kx`$ use the three cells of [section 3](lift.md#3-three-cells-for-the-errors) at $`s_-,s_{-}-1`$. Their tree ranks are at least $x$, hence greater than the cutoff $`\lceil\sqrt w\rceil`$. They have normalized graph-step slack $`e^{-O_M(L)}`$ from (12), (26) and (4). This includes steps on either side of each cell, after the first corrections. Their total weights $`C_{v-s} W_{i,l}`$ are at least $`w^{-O(1)}J_v(s_-)`$ by the central binomial comparison in (16) and (25).

From (25) all successive ratios from $`s_-`$ upwards are bounded by
```math
\exp(-c(K-3M-1)x/w)
```
for $`K\gt3M+1`$ fixed and $w$ sufficiently large, since $`\beta\le2`$ and $`s_0=\Theta(w)`$. There are at least $x$ steps to the missing range. Summing and using $`x^2/w=\Theta(L)`$ bounds the missing vector by
```math
J_v(s_-)\,w^{O(1)}\exp(-c'(K-3M-1)L).
```
Use the same determinant as in (16) to add it exactly. Take $K$ large depending on the constants in (26) and the slack. Each change divided by its tree binomial can be made at most $`e^{-C L}`$ for any required fixed $C$. This preserves (3), graph order and the margins for rounding.

## 3. The upper interval

Choose $`s_+=s_c`$, the first count at probability at least $`1/8`$ in the lift. The concentration and drift in (12) give $`s_+=s_0+O(\sqrt w)`$, by taking a large enough constant times $`\sqrt w`$ on either side. The upper increment bound implies $`\tau\lt s_+-3`$. At $`v\ge v_0`$ put $`h=v-s_+`$. Then $`h=\Omega(w)`$ and all relevant tree ranks are through $100w$.

For $`\sigma\lt s\lt\tau`$ put $`d=s_+-s`$. The following uniform bound holds over the missing range.
```math
J_v(s)\,d_{v-s}\le O(1)J_v(s_+)\,d_h . \qquad (27)
```
Indeed (25) in the reverse direction gives at the step from $`s_+-i`$ to $`s_+-i-1`$ a ratio with logarithm at most $`C/\sqrt w-c i/w`$. The numerator in the leading reverse ratio is $`\beta(s_+-i)`$, the denominator is $`v-s_++i+1`$ and $`v\ge(1+\beta)s_0`$. The estimate applies from $`s_+`$ down through the needed range $`s\gt\sigma`$. Also
```math
d_{h+d}/d_h\le 3\exp(O(td/w)).
```
To check the latter, use the witness estimates in [the proof of (4)](layers.md#growth-of-the-tree-probabilities). At either rank the one-branch probability equals the sum of inclusion probabilities of minimal witnesses through size $`5t`$ up to a factor $`1+o(1)`$, and disagreement is twice that up to the same error. For each such witness the ratio of inclusion probabilities is at most $`(1+d/(h-5t))^{5t}`$. Combining the bounds gives (27), since $`t=o(\sqrt w)`$ and $`C d/\sqrt w-c d(d-1)/(2w)`$ is bounded above.

Thus the vector to add costs at most $`O(w^{-99})J_v(s_+)d_h`$. Use the three cells at $`s_+,s_+-1`$ in (16). Their original fractions from (3) are at least a constant times $`d_h`$. Their graph increments on both sides are at least $`c d_h/w`$ by (12), since the full probabilities there enter the substitute array. The three weights are at least $`c w^{-1} J_v(s_+)`$ by (25) and the balanced central binomial estimate. Scaling the incidence components and applying the determinant-one inverse costs at most $`O(w^4)`$. The resulting normalized changes are $`O(w^{-94})d_h`$ at worst. They fit within (3) and the graph-step margins. These bounds allow changes on both ends of the same graph step.

## 4. Rounding and actual persistence

Use the rounding of [section 4](lift.md#4-one-deterministic-increasing-output) at the totals in (24), where the right sides are the original integers. Inside the intervening band simply round each allowed entry down, changing it by less than one. The other entries are already integral. The same graph and tree tests hold across the joins, so there is one ordered rule throughout. Its values above $100w$ can be set to rejection.

For any specified graph position choose a fixed set of $`\tau-1`$ other missing edges, and add that position. At tree weight $`30w`$ the rejection fraction at graph weight $`\tau`$ is at least $`e^{-L-o(L)}`$, by (3), (4) and $`f\ge w^{-101}`$. At tree weight $`31w`$ and graph weight $`\tau-1`$ it is at most $`e^{-2L+o(L)}`$, by (3) and the witness upper bound for simultaneous failure. These estimates use the actual specified counts. A uniform increasing maximal tree chain therefore has positive probability to reject on the larger graph zero set at the smaller tree weight while accepting on the smaller graph zero set at the larger tree weight. The chosen edge is pivotal throughout the interval between those two tree words by order. Both endpoints and the full intervening tree subcube are within the tested range.

This example admits long pivot intervals while leaving the exact active counts near the transition unresolved. It gives no evidence that padding by itself eliminates the intervening discrepancy.
