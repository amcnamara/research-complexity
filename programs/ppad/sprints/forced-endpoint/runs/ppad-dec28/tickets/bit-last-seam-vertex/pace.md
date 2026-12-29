# Moving the valley and peak toward zero

Use [the single-positive square](cone.md). Write $`H=4a=2W`$, $`F=3a`$, $`A=W+1`$ and put

```math
T=\lfloor(a-20)/5\rfloor,\qquad M=6T+11,\qquad K=W-7,\qquad g=3T-19 .
```

**Unrestricted theorem.** Every deterministic adaptive reader of at most $`K+g-1`$ vertex colours has a transcript with two completions differing only at an unread seam site. Each has just one full face, positive, on opposite sides. No face or circuit is supplied. This raises the necessary count to $`13H/20-O(1)`$. The [split argument](split.md) still applies with a new geometry and a new allowance for the marked probes.

## Six layers

On the left use the [collar construction](collar.md) unchanged. On the right at $`x=A+d`$, $`0\le d\le M`$, write $`d=6q+z`$ with $`0\le z\le5`$. Define
```math
u_d=2q+\min(2,\lceil z/2\rceil),\qquad v_d=4q+\lceil z/2\rceil .
```

The four functions and background lift are
```math
L=-y,\quad R=y-H,\quad P=y-W-1+u_d,\quad N=H-y-v_d,\quad B_d=\max(L,R,\min(P,N)).
```

Thus $`B_0=B`$. Adding two and reducing modulo three gives colours. Each function has edge differences of magnitude at most one, including on the descending diagonal. During six steps the low and high values of the main wave move inward by one each. In particular
```math
|B_d(y)|+3\le H-(A+d).
```
This gives room for every pair profile up to layer $M$, which is now about $`6a/5`$. The terminal background thereafter is $`B_M`$ clamped between $`\pm(H-x)`$.

Use the following site ranges. At layer zero we retain just $K$ of the original $W$ possible first crossings for the continuation argument.
```math
\begin{aligned}
I_d&=[a+4-\lfloor d/6\rfloor,F-4-\lfloor d/2\rfloor],\\[0pt]
J^-_d&=[1,3T+1],\\[0pt]
J^+_d&=[F+2-\lfloor d/2\rfloor,H-9-d].
\end{aligned}
```
The middle interval always has more than $g$ sites. The raw functions $P,L,N$ apply respectively throughout each range and one additional site on either end. See `room`, `raw` and `bands` in [Pace.lean](Pace.lean).

A forward step of a path stays at the same height or descends one row. Its restrictions are
* in $`I_d`$, stay when $`z=4`$,
* in $`J^-_d`$, stay when $d$ is odd,
* in $`J^+_d`$, descend when $`z=5`$.

Use the [pair of jumps](tilt.md#three-bands), subtracting at the middle site and adding at the return site. A jump is zero below, $s$ at the site and three above. In the middle and upper bands $`s=1+(d\bmod2)`$. In the lower band $`s=2-(d\bmod2)`$. This agrees with the required initial profile $`C_{ij}`$. Each pair has endpoints zero and no edge change of magnitude more than one. For the check orient the reference to rise in the chosen band, negating it for the two return bands. All the vertical rises near a site are one. In the [edge tests](tilt.md#no-full-faces-while-both-paths-move) use $`\delta=u_{d+1}-u_d`$, zero and $`v_{d+1}-v_d`$ respectively. In the middle and upper bands these give `movement` and `movementUp` in [Pace.lean](Pace.lean). In the lower band the old test is unchanged. Since the ranges are separated, an edge cannot touch both paths. Thus the switched colours propagate without producing any full triangles.

## Three options in each block

Use these candidates for every $`2\le t\le T`$. Each row specifies a join beginning at $D$, its provisional return height at every layer up to $`D+8`$, and the number $r$ of opportunities for a choice between two backward steps from layer $D$ to zero.

| Band | $D$ | Provisional height at $d$ | $r$ |
|---|---|---|---|
| Lower | $`6t`$ | $`T+1-t`$ | $`3t`$ |
| Upper | $`6t`$ | $`F+6-t+D-d`$ | $`5t`$ |
| Upper | $`6t+3`$ | $`F+6-t+D-d`$ | $`5t+3`$ |

After choosing a candidate we may change the provisional path strictly before $D$ using the indicated steps. The lower range spans from the provisional row to at most $`T+1+2t`$. The upper range runs from $`F+6-\lfloor d/6\rfloor`$ up to the provisional row, since one rise is compulsory per six steps. These ranges fit the stated bands, including both upper provisional paths throughout the join. At the optional steps a nonempty set of reachable heights gains at least one site before prohibitions. At a compulsory step it retains its size.

## Eight-step joins

Use a common middle path and the selected provisional return. Write $C$ for their pair word at the current layer. Between $D$ and $`E=D+8`$, put $`w=E-d`$, $`s=u_E-u_d`$, $`b=v_E-v_d`$. Use the following profiles.

* For a lower return take $`\min(C,V^+)`$ with $`V^+=\max(L+w,R,\min(P+s,N+w-b))`$.
* For an upper return take $`\max(C,V^-)`$ with $`V^-=\max(L,R-w,\min(P-w+s,N-b))`$.

Each new affine term has edge changes of magnitude at most one. For instance $`P+s=y-W-1+u_E`$ and $`N+w-b=H-y-v_E+w`$. At $D$ for a lower join both $s$ and $`w-b`$ are at least three. For an upper join $`w-s`$ and $b$ are at least three. At the lower join start the envelope is at least $`B_D+3`$ wherever the pair is raised, since $R$ is inactive between the sites. At the upper join start it is at most $`\max(L,B_D-3)`$ and $`C\ge L`$ by the zero bottom endpoint. Thus the joins start at the required pair. At $E$ both end at the background. In between they stay between pair and background, hence retain the right clearance and the exterior.

For the [marking rule](ranked.md#geometry-of-the-options) omit the shared middle path. We need two properties.

1. The marks for distinct options are disjoint. As before, the two bands are separated by the middle path. In either band a deeper provisional return is farther out at every shared layer. For overlapping lower joins whose starts differ by six, the parameters $`(w,s,b)`$ of the later envelope increase by $`(6,2,4)`$. For overlapping upper joins whose starts differ by three, they increase by $`(3,1,2)`$ because the endpoints are two modulo three. Thus if a lower envelope is strictly above background, the next one is at least three above it. If an upper envelope is strictly below background, the next one is at most $`\max(L,B_d-3)`$. These conclusions persist on further increases of the same kind. Hence at every earlier mark within the overlap the later profile uses its own pair value, unaffected in colour there. These are `front`, `lowOverlap` and `highOverlap` in [Pace.lean](Pace.lean).
2. Order by decreasing $r$, resolving ties either way. A mark of a preceding candidate cannot hit the variable return range of a later candidate strictly before the latter's join, including the optional seam copy. This follows from the two ranges and outward ordering of the provisional sites. Within either band the $r$ order is strictly increasing with $D$ when read from smaller to larger $r$.

## Charging probes

Apply the [split proof](split.md#trigger-and-probes-to-be-credited) with threshold $K$ in place of $W$ for the number of left probes plus the actual number of lost middle starts. Keep counting **all** original potential left probes in $u$. At least $`K-u`$ starting heights in $`I_0`$ survive from the left, since just seven heights were dropped. If $`b+c\ge g`$ before commitment then the reader can make at most $`K-1`$ left probes, so the first stops work. Here $b$ now denotes the number of middle probes and $c$ the count outside left and middle. Otherwise just before the trigger choose a compatible first path and continuation as in the split proof. The middle intervals move at the ends only on steps permitting both choices, so the weak predecessor count applies.

There are $`3(T-1)\ge g`$ candidates. Let $k$ precede the first unhit candidate, $`k=p+s\lt g`$ with $p$ marked middle probes and $s$ probes elsewhere chosen as before. Each marked middle probe occurs strictly inside its join. If $`L'`$ is the number of lost starting heights including a tentative triggering middle probe ($`e=1`$, otherwise zero), the [split calculation](split.md#split-count) now gives
```math
L'\le b+e-p+22.
```
For completeness, in $m$ consecutive steps write $`h=\lfloor(m-1)/6\rfloor`$. The number of marked lower probes is at most $`h+2`$. The number of marked upper probes is at most $`2h+4`$, applying the same estimate separately to each upper sequence. The possible join starts have spread at most $`m+5`$ in each sequence. In the last $`m-1`$ steps there are at least $h$ moves of the lower middle endpoint and at least $`2h`$ steps with stationary upper endpoint **and** both path choices available. These latter steps have residues zero and two. The compulsory stay at residue four changes neither endpoint and requires no contraction.

Consequently each run with the chosen path present costs at most six beyond the unmarked probes, by the reset argument there. A gap run recovers one site on every optional step, at least $`5h`$ in the interval, so costs at most six. A run with heights only on one side costs at most four, since only one kind of mark can be effective. The same four-run decomposition gives $`6+6+6+4=22`$.

All options with larger $r$ were hit. There are at most $`\lfloor r/3\rfloor+2\lfloor r/5\rfloor`$ options with at most $r$ opportunities. This gives
```math
k\ge3(T-1)-\lfloor r/3\rfloor-2\lfloor r/5\rfloor,\qquad r+1+k\ge g+22
```
by `capacity` in [Pace.lean](Pace.lean). At most $`c-s`$ earlier probes restrict the selected return. The trigger gives $`K\le u+1-e+L'`$. After $n$ more probes, $`u+b+c+1+n\le K+g-1`$ so $`r+1-(c-s)-n\ge1`$. The [same forced reply rule and stops](split.md#available-heights-after-commitment) prove the claim.

## Verification

[Replay](pace.py) checks 32 full-budget transcripts at $`H=1152,2304`$, including extreme paths, the first $`g-1`$ choices all blocked by middle probes, and all three situations during absence of the path. There are 28 commitments, fourteen lower returns, 7,620 off-seam probes, 3,176 eliminated candidates and 1,192 marked middle calls. A trigger increases the missing count by as much as 117. Every response and every signed face were checked in both completions, 424,673,280 triangle positions in total. The proof of placement, path and mark counts, online adversary and size is by hand. The two lists of sites and fixed formulas give $`O(HP)`$ bounded fan-in gates and $`O(HP\log(HP+1))`$ printed bits per grid, where here $`P=\lceil\log_2(H+1)\rceil`$.
