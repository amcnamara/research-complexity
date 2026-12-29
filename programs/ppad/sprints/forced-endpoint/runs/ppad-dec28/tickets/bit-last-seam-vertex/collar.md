# Exact cost with all the left half and a right collar

The [single-face question](cone.md) has answer $`H-1`$ probes even when the reader can query arbitrary vertices in the first three quarters of the square up to a two-column margin. The result also permits some positions farther right. Put $`a=H/4=W/2`$, $`F=3a`$. Define

```math
B(y)=\min(H-y,\max(-y,y-W-1)),\qquad R(y)=\begin{cases} y&0\le y\le a,\\ a+1& y=a+1,\\ |B(y)|+3 & a+2\le y\le F-1,\\ a& y=F,\\ H-y & F+1\le y\le H. \end{cases}
```

**Claim.** For every deterministic adaptive reader making at most $`H-2`$ probes, if all probes lie in

```math
x\le H-R(y)\quad\text{or on the exterior},
```

there are two grids giving identical replies, one with the unique positive on each side, and no further full triangles. In fact it suffices that the specified condition holds along the adversarial transcript. Since $`R\le a+2`$ the permitted region contains $`x\le 3H/4-2`$. The known seam upper bound applies. Any saving on unrestricted positions would have to go outside this region. This proves neither that a saving exists nor that it is impossible.

## All the first crossings

Use the [one-site path](cone.md) with the following changes. At $`1\le x\le W`$ clamp the raw lift
```math
y+\lceil x/2\rceil-F-1
```
between $`\pm\min(x,y,H-y)`$. As usual add two and reduce modulo three to get the colour. Keep the prescribed left exterior. Both last columns $`W-1,W`$ have the same unswitched lift $B$. A path starts at $`k_1=F`$, then stays or decreases by one at **every** step. At its site in column $x$ subtract $`1+(x\bmod2)`$ from the lift, with one exception. At $`(W,F)`$ subtract two. In particular, the first column becomes colour one from height one through $`F-1`$, zero from $F$ through $`H-1`$ and two at the ends. No full face occurs in the exterior strip.

Between active columns there is no full triangle. For $`x\le W-2`$ the three heights around each site are in $`[F-x,F+1]`$, so the raw lift applies there. For two such columns use the `inside` table in [Cone.lean](Cone.lean) with $`\delta=1-(x\bmod2)`$. For the last two strips use `finalSteps` in [Collar.lean](Collar.lean). To see the normalization, subtract the raw left lift at $`k_x`$, use offsets from that site, and denote the drop by $d$. At $`x=W-2`$ the raw columns become $`t,t+1`$. At $`x=W-1`$ they become $`t,t`$. In the last two columns the raw expression at height $`F+1`$ is decreased by one. This matters only for $`k_x=F`$ at offset one. In the last strip the right entry at $a$ is increased by one when $`k_x=a+2`$ at offset minus two. These are exactly the adjustments of `near`. Only cells starting at offsets minus two through zero can contain a switch. All untouched triangles have lift range at most one.

There are $W$ possible terminal heights $`i\in I=[a+1,F]`$. Write
```math
P_i(y)=B(y)-\begin{cases} 0&y\lt i,\\ s_i&y=i,\\ 3&y\gt i, \end{cases} \qquad s_F=2,\quad s_i=1\ \text{otherwise}.
```

Stop after column $`W-1`$ or $W$ by using $B$ next. In the first case the upper right triangle in cell $`(W-1,k_{W-1}-1)`$ is positive. In the second it is the lower left triangle in cell $`(W,i)`$ unless $`i=F`$, when it is the upper right triangle in cell $`(W,F-1)`$. No other triangle is full. These are the four cases of `stops`, depending on the switch size and whether the site is next to a flat edge. The exceptional subtraction at $F$ matters. With subtraction one the switched column fails to transport the charge there.

## All the returns

Use the remaining $`W-1`$ heights $`j\in J=[1,a]\cup[F+1,H-1]`$. Define

```math
C_{ij}(y)=P_i(y)+\begin{cases} 0&y\lt j,\\ t_j&y=j,\\ 3&y\gt j, \end{cases} \qquad t_j=\begin{cases}2&j\le a,\\1&j\ge F+1.\end{cases}
```

Each $`C_{ij}`$ has endpoints zero and adjacent differences of magnitude at most one. At $i$ the subtracted step sizes are one and two on rising edges except at $F$, where two and one apply on a rise and a flat edge. At $j$ the added step sizes are two and one below and one and two above. The two flat edges of $B$ occur from $a$ to $`a+1`$ and from $F$ to $`F+1`$. A jump of size two never occurs on a flat edge. When both sites border the same flat edge their unit changes cancel there.

Continue the left path all the way through $W$. Either replace $`P_i`$ by $`C_{ij}`$ on the seam itself or start $`C_{ij}`$ in the next column. The intervening strip, starting at $`x=W-1`$ or $`x=W`$ respectively, has just one full face. It is positive, the upper right face at $`(x,j-1)`$ for $`j\le a`$ or the lower left face at $`(x,j)`$ for $`j\ge F+1`$.

Indeed, before the return switch both kinds of strip have no full face, by active propagation or repetition. The new switch is on the right. Normalize by subtracting $`B(j)`$. In the lower band the left value at $j$ is zero and the right value at $`j-1`$ is one. At $`j+1`$ either value is minus one or zero, allowing the flat edge and a possible nearby switch. In the upper band the left value at $j$ is zero and both values at $`j+1`$ are minus one. The right value at $`j-1`$ is one, zero or minus two. The latter two cases occur at $`j=F+1`$. The three incident faces are checked by `bottom` and `upper` in [Collar.lean](Collar.lean). In the second stopping option the right column of the preceding strip is still $`P_i`$, so no change has occurred there.

## The limit on positions

For $`x\ge W+1`$, use $`B(y)`$ if there is no return and $`C_{ij}(y)`$ if there is one. Clamp this chosen word between $`\pm(H-x)`$. The first column used here is unchanged by the clamp, since

```math
|B(y)|,\ |C_{ij}(y)|\le R(y)\le a+2\lt W-1.
```

These inequalities follow by the displayed cases and are checked by `clearance` in [Collar.lean](Collar.lean). The taper is one-Lipschitz on grid edges, gives the right exterior and creates no full face. Wherever reads are permitted in this part, other than the fixed exterior, the clamp changes nothing. Hence the returned profile differs in **colour** from the original only at $i$ and $j$. This is the reason for the position restriction.

## Online choices

Until a return is committed, count as a first kind of request any query at a possible left site $`1\le x\le W`$, $`F+1-x\le y\le F`$, or at a permitted nonexterior address to the right with $`y\in I`$. Treat the latter as a request at the seam at the same height. Other requests initially receive the reference colour or prescribed exterior.

Use the [forbid-unless-forced rule](cone.md) for first-kind requests. In the new path family at least $`W-u`$ terminal heights survive $u$ such requests by the same nonempty-set expansion, now from column one. If at least two survive before the request, a seam site can always be forbidden, so the answer there and at its copies to the right is the reference. Forced switches to the left occur on every remaining path.

If only one terminal height survives **before a first-kind request**, commit to a return just before answering that request. Choose any surviving path, fixing $i$ and all lower switches. At this point, including the triggering request, at least $W$ first-kind requests have been made. In the entire transcript there can be at most $`W-2`$ other requests. Give the left path colours, $`P_i`$ on the seam and its copies to the right, and fixed exterior colours. This is consistent with the earlier replies since neither $i$ on the seam nor any permitted copy of it was read. Keep track of all earlier and later probes on the seam or to its right at heights in $J$.

If there was no commitment, choose any surviving path and use the two first stops. If there was a commitment, some $`j\in J`$ has never been probed on or to the right of the seam. Use the two return stops with this $j$. The resulting two grids agree on every request, including the triggering one. In both cases they differ from each other at just one unread seam vertex.

## Price and coverage

For each grid a list of at most $W$ path coordinates and the two terminal heights suffices. The clamp, parity, arithmetic, lookup, and reduction modulo three take $`O(HP)`$ bounded fan-in gates for $`P=\lceil\log_2(H+1)\rceil`$, with $`O(HP\log(HP+1))`$ printed bits. This is a worst-case bound even if the queries are concentrated at a few heights. The reader observes only vertex colours.

[Replay](collar.py) handles twenty transcripts of $`H-2`$ probes at $`H=1152,2304`$, including attacks just at the allowed limit, both extreme paths, a horizontal segment, a vertical line off the seam, and a probe order depending on the replies. Eight transcripts commit to a return. The 27,608 off-seam requests include 13,511 strictly to the right. Both completions of every transcript were scanned over 265,420,800 triangle positions in total. Another 722 small controls pair every final path step with every return height. [Collar.lean](Collar.lean) checks local arithmetic and signs. The transcript proof, placement of the tables and gate bound are by hand.
