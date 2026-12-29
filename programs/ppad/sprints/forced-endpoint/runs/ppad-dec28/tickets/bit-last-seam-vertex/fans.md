# Known return group, arbitrary probe positions

Use the [fixed square and crossing profiles](collar.md). As in the [central rectangle test](middle.md), give the reader any fixed $`i\in I`$, a compatible path reaching $i$ and the promise of a return. **Also** give the reader the return band, either $`[1,a]`$ or $`[F+1,H-1]`$. Here $`H=4a=2W`$, $`F=3a`$ and $`A=W+1`$. Allow every vertex position, including those in the given band at every distance to the right.

**The exact remaining costs are $a$ for the lower band and $`a-1`$ for the upper.** In each case the matching measurement is the band on the seam. We prove necessity by two different path constructions. These conclusions cannot be added to each other or to an earlier cost of learning the group. The replies in the two cases can reveal which construction was used.

## Common form

Through $`W-1`$ use the given path. Put $`P_i`$ or $`C_{ij}`$ on the seam and $`C_{ij}`$ at $A$, where $j$ will be chosen during completion. These are the [two return stops](collar.md#all-the-returns). Write $`d=x-A`$, $`m=H-x`$. For nonnegative $d$ use the following profiles, clamping to $`[-m,m]`$ as the last operation at each vertex. Take colours after adding two and reducing modulo three.

The path is generated from a fixed source on the right toward $A$. The site at layer $d$ is $`j_d`$, with $`j_0=j`$. Let $`T_d(y)`$ be zero for $`y\lt j_d`$, equal to $`s_d`$ at $`j_d`$, and three above it. Past the source layer $D$, repeat the layer $D$ profile before clamping.

## Lower band

Take $`D=2a-2`$, so the source is one column inside the right edge. Set $`j_D=1`$. Moving left, allow $`j_d=j_{d+1}`$ or $`j_{d+1}+1`$ for even $d$, only equality for odd $d$. This gives $`a-1`$ opportunities to rise. Use $`s_d=2-(d\bmod2)`$ and the lift
```math
\begin{cases}
-y+T_d(y)&y\le a,\\[0pt]
P_i(y)+3&y\ge a+1.
\end{cases}
```

Across the interface the value at $a$ is $`-a+3`$ or $`-a+2`$, the latter only at layer zero with $`j=a`$. At $`a+1`$ the same two values are possible. Thus vertical and diagonal edges across the interface satisfy the unit bound. Elsewhere the only new tests involve $`T_d`$. At offset $u$ from the site a cross edge to the right uses offset $`u-r+p`$, where $r$ is its row drop and $`p=j_d-j_{d+1}`$. The raw change is
```math
r+T_{d+1}(j_{d+1}+u-r+p)-T_d(j_d+u).
```
It has magnitude at most one by `lowerStep` in [Fans.lean](Fans.lean). The vertical test is `vertical`. At every row $`1\le y\le a-\lceil d/2\rceil`$ where the path could occur, clamping is inactive for every path, by `lowerRoom`.

## Upper band

Now take $`D=a-2`$ and $`j_D=F+1`$. At every step to the left allow staying or rising by one. Set $`k=\lceil d/2\rceil`$ and $`s_d=1+(d\bmod2)`$. Use the lift
```math
\begin{cases}
\min(P_i(y),a-3-k+F-y)&y\le F,\\[0pt]
\max(y-H,H-y-3-k+T_d(y))&y\ge F+1.
\end{cases}
```

The extra minimum does not change the initial values, by $`P_i(F)\le a-3`$ and the vertical bounds. The maximum keeps the top endpoint zero. The raw cross edge change in the upper part, before that maximum, is the lower formula with $`1-(d\bmod2)`$ subtracted and the upper amplitudes. Both the vertical and cross edge bounds hold by `vertical` and `upperStep`. The minimum and maximum preserve them including on the diagonal. At $F$ the unclipped $`P_i(F)`$ is $`a-4`$ or $`a-3`$. At $`F+1`$ the raw value is $`a-4-k`$ plus zero or $`s_d`$. This proves the interface tests by `upperEdge`. Neither the maximum nor the final clamp changes the upper part on $`F+1\le y\le H-1-d`$ by `upperRoom`. The initial word here and in the lower case is exactly $`C_{ij}`$.

## Adversary and cost

Let $n$ be the number of sites in the given band. Each grid has the prescribed exterior and just the one positive full face from the return stop. The words from $A$ on have unit steps throughout. In either band only at the site of the path can the colour in a given layer depend on the path. Indeed outside the range of possible sites the whole lift is fixed. Within that range both clamping operations are inactive, and a change by three away from the path has no effect on colour.

Give fixed colours elsewhere. A seam probe at a possible return site counts as a layer zero probe. On each path probe forbid that site if a path remains, answering with the unmodified colour. Otherwise all remaining paths use that site, so answer with its switched colour. A surviving path always exists. Each allowed opportunity to rise increases the size of a nonempty set of reachable heights by at least one before that layer's forbidden sites are removed. Starting from a singleton gives at least $`n-q`$ possible terminals after $q$ probes, as in the [one-way proof](cone.md#a-reply-rule-with-no-shortcut-through-the-side). In particular every probe in layer zero or on the seam can be forbidden through $`q=n-1`$. Repeated probes are consistent. At the end use any surviving path for both stops. The two grids differ only at the unread seam site $j$.

For $`P=\lceil\log_2(H+1)\rceil`$, recording the two paths and using the profile formulas gives $`O(HP)`$ bounded fan-in gates and $`O(HP\log(HP+1))`$ printed bits per grid. The path count, placement and cost are hand arguments. [Replay](fans.py) scans both stops for all 3,648 paths and first crossings on small controls of side 24 and 32. It also checks twelve full-budget transcripts at $`H=1152`$ with 2,865 off-seam calls, six forced replies and 63,700,992 triangle positions across the 24 larger grids. These scans check all labels queried and signed faces, including the apex and both extreme terminal positions.
