# Exact cost with a linear budget inside a chosen strip

Use the [same fixed square, exterior, cost and signs](cone.md), and $`a=H/4`$, $`W=2a`$, $`F=3a`$ as in the [collar proof](collar.md). Choose any integer $`q\ge0`$, put $`M=24(q+1)`$, and fix $Z$ with

```math
W+1\le Z,\qquad Z+M\le F-2.
```

**Theorem.** Even allowing any $q$ adaptive vertex reads strictly between $Z$ and $`Z+M`$ and unrestricted positions everywhere else, the exact worst-case cost is $`H-1`$. More precisely a reader stopping by $`H-2`$ reads must have an execution using more than $q$ inside this strip or it fails on one of two completions with the same transcript, each with just one positive triangle, on opposite sides. All heights count and repetitions are charged. The seam is available for the matching upper bound.

For example with $`q=\lfloor(a-3)/24\rfloor-1`$, one may use $`Z=W+1`$. A saving would need linearly many calls in this specific part of the right half even with arbitrarily many calls elsewhere within the overall budget. The quantifier is separately for each fixed strip. The argument does not require the same hard transcript for different choices of strip.

The moving background below replaces the [single protected gap](gap.md). In it, each probe at a possible switch forbids at most one starting height in the count. A full return consists of two switches per column except in short joins. We choose the locations of the joins as probes arrive.

## Three bands

Use the left construction of [the collar](collar.md) through the seam, with $W$ possible initial positive heights $I$ and $`W-1`$ possible return heights $J$. Copy the right-hand word from $`W+1`$ through $Z$. In columns $`x=Z+d`$, $`0\le d\le M`$, use
```math
k=\lceil d/2\rceil,\qquad
B_d(y)=\max(-y,y-H,\min(y-W-1+k,H-y-k)).
```
Thus $`B_0=B`$ from the collar proof. Every raw term has edge changes of magnitude at most one. Extend $`B_M`$ to the right, clamping it between $`\pm(H-x)`$. This gives the fixed exterior with no full face. The other exterior and all colours use the earlier conventions.

The three possible bands in increasing height order are
```math
\begin{aligned} L_d&=[1,a-\lceil k/2\rceil],\\[0pt] I_d&=[a+1-\lfloor k/2\rfloor,F-k],\\[0pt] U_d&=[F+1-k,H-1-\lfloor k/2\rfloor]. \end{aligned}
```

Use one path in $`I_d`$ and one in either $`L_d`$ or $`U_d`$. Each stays or descends one in increasing column order, always inside its band. In $`L_d`$ a descent is allowed only from even $d$. In any one band, orient the reference by using $`B_d`$ for $`I_d`$ and $`-B_d`$ for the other two. At a site $h$ of the band let $u,v$ be the oriented rises just below and just above it. Each is zero or one, with at most one zero. Set

```math
s=\begin{cases}1&u=0,\\2&v=0,\\1+(d\bmod2)&u=v=1,\ h\in I_d\cup U_d,\\2-(d\bmod2)&u=v=1,\ h\in L_d.\end{cases}
```

For the middle path subtract from $`B_d`$ a jump equal to zero below the site, $s$ there and three above. For the other path add such a jump. Denote the resulting pair of switches at $i,j$ by $`C_d(i,j)`$, a word indexed by height. This has endpoints zero and agrees modulo three with $`B_d`$ except at the two sites. At $`d=0`$ it is exactly $`C_{ij}`$. The background and all pair words are bounded in magnitude by $`a+2`$. Indeed the unshifted positive maximum is at most $`a-1`$, and the lower valley at least $`-a`$. The upper valley is at least $`-\lceil k/2\rceil`$. An offset of minus three is possible only strictly above the first middle site, where the lift is at least $`-a+1`$ for $`a\ge288`$. At the site itself the offset magnitude is at most two.

## No full faces while both paths move

Here are details linking the arithmetic in [Tilt.lean](Tilt.lean) to the paths. For a single path use the oriented reference and subtract its jump. Vertical differences at the site are $`u-s`$ and $`v+s-3`$. On going from $d$ to $`d+1`$, denote the drop of the site by $p$, the two rises in the new column by $w,t$ and the new jump size by $h'$. The change in oriented reference at the two sites is $`\delta-p`$ where $`\delta=k_{d+1}-k_d`$ for the middle and upper bands and zero for the lower band. This follows from the active raw terms $`y-W-1+k`$, $`y-H+k`$ and $y$ in oriented coordinates.

The tests needed on horizontal and diagonal edges are
```math
\begin{aligned} p=0:\quad &\delta+s\le1+w,\quad \delta+2\le h'+v,\\[0pt] p=1:\quad &h'\le\delta+u,\quad 3\le\delta+t+s,\quad h'\le\delta+s. \end{aligned}
```
The declarations `regular`, `vertical` and `crossing` verify sufficiency. For a cross edge the row in the second column is the first row or one less. Only edges incident to a site need checking since a change from strictly below to strictly above in one edge is impossible.

For clarity, the flat edges in the middle and upper bands are as follows. The middle site may have a flat below only at the low end for even $k$. Its high end always has a flat above. The upper band always has a flat below at its low end, and has a flat above at its high end for odd $k$. Thus when $d$ is odd and $k$ stays fixed, staying preserves both slopes and descending forces $`u=t=1`$. When $d$ is even and $k$ advances, staying forces $`w=v=1`$, while descending implies $`u=0\Rightarrow w=0`$ and $`t=0\Rightarrow v=0`$. These are the cases of `drift`. In the lower band the slope below is always one, and the slope above is zero exactly at its high end for even $k$. Staying at a flat keeps it flat if the site remains available. Descending requires even $d$ and lands with unit slope above. See `lower`.

Combining the paths preserves the edge bounds. If both jumps vary on an edge, neither one can have both endpoints at its own site. Otherwise the other path would be strictly to one side there. Both jumps therefore vary in the same direction before applying their opposite signs. For a horizontal edge that direction is nondecreasing, for the down-right diagonal nonincreasing, and for a vertical ascent nondecreasing. The combined edge change lies between the changes for the two single paths. Thus all triangles here have integer range at most one.

## Twelve columns to replace the return

Over any twelve steps join an arbitrary pair on the left to either the background or a pair with an **upper** return on the right. Each endpoint can be chosen independently. Write $`B_d=\max(A,T,\min(P,N))`$ for the four terms in order in its definition. Every permitted left value is between
```math
\max(A,T,\min(P-3,N-3))\quad\text{and}\quad
\max(A+3,T,\min(P+3,N+3)).
```
For the upper bound the term $`T=y-H`$ needs no increment. Where it governs near the top, the pair is unchanged or smaller. For the lower bound use the zero endpoints and unit vertical differences. On the right the same lower bound in that column applies, and the upper bound is the unaltered reference there because the second switch is above the first.

In twelve steps $k$ grows by six. For arbitrary heights $y,z$ compare corresponding terms in these bounds. The distance $`\max(12,y-z,12+z-y)`$ dominates the resulting differences in the required directions, including the three-unit allowances at both ends. This is `link` in [Tilt.lean](Tilt.lean). Use the [distance extension](gap.md#six-horizontal-steps) between the two columns, also imposing the exterior. There is room since $`Z+M\le F-2`$. This makes no full face. The interior eleven columns of each such join will be free of earlier probes.

## Counting possible starts

For each band and any segment of the layers starting at zero, forbid some of the possible sites. Assume fewer forbiddances in positive layers $`d\gt0`$ than the minimum band size. Before imposing restrictions at layer zero, the number of lost starting heights is at most the number of those forbiddances. Compute backwards from the last permitted set $S$. At a layer where a descent is permitted, take the intersection of the preceding interval with $`S\cup(S+1)`$. A low end and a high end can each only stay or decrease by one going forward. If both stay, retain $S$. If both decrease, retain $`S+1`$. If only the low end decreases the preceding interval is shorter by one and loses at most the lowest entry of $S$. If only the high end decreases, retain $S$ and also $`\max S+1`$. Thus the missing count never increases except by the actual forbidden sites. In the lower band where a descent is prohibited the interval is unchanged. The nonemptiness required here follows inductively since $`q`$ is smaller than every band size.

## Transcript and the two stops

Run the left path rule of the collar construction. The first-kind probes are those at possible left path sites through the seam, at heights in $I$ in its copies through $Z$, and in $`I_d`$ for $`0\lt d\lt M`$. Treat the copies as seam calls. Before the $W$-th first-kind request, use the left rule on the left and copies, and answer all positive layers of the strip with their background. Always answer the prescribed exterior and the fixed right suffix as specified.

If there is no $W$-th first-kind request, the left rule alone gives both original stops, with the unchanged right background. Otherwise make the following commitment **just before** responding to that request.

1. Choose the middle path. If $b$ of the previous $`W-1`$ first-kind requests were in positive layers of the strip, at least $`1+b`$ possible starts remain from the left. At most $b$ of these fail to continue through the strip avoiding those probes. Fix such a continuation and its left path, with seam site $i$. From now on give the left path colours through the seam, using $`P_i`$ on the seam and its copies through $Z$. These answers agree with all previous ones there.
2. Group the strip into $`2q+2`$ consecutive intervals of twelve steps. Scan from the right, skipping any group with a previously probed **interior**. Use the first clean group for a join to the background to its right. In the skipped portion keep the background. At the left end $D$ of the join use the fixed middle path and a constant upper height $s$ available throughout the strip, avoiding all previously queried heights **strictly inside the strip** and the incoming height. The interval $`[F+1,H-1-\lfloor k_M/2\rfloor]`$ permits this. Use this pair provisionally in $`0\lt d\lt D`$. It avoids every previously read site that could have changed. Fix the suffix from $D$ onwards.
3. If a request in $`0\lt d\lt D`$ is about to hit the provisional upper height, scan farther left, again skipping groups with probed interiors. In the next clean group join a new pair on the left to the old pair on the right. The new pair uses the same middle path and a new constant upper height chosen by the preceding rule. In skipped groups repeat the old upper height along the middle path. Fix the extended suffix and update $D$ to the new left end. Only then answer the request. In particular the answer can be in the newly fixed join. Answer other requests from the fixed or provisional columns. The triggering $W$-th request is also answered by these rules.

There are at most $q$ replacements. Skipped interiors are disjoint, so at most $q$ groups are skipped in total. Including the first join, one final clean group can always be obtained. The shared endpoints of groups cause no problem. The right endpoint of each join retains its specified value. The left endpoint is on an avoiding pair, and for the final join that avoidance is imposed in the following count.

After all reads choose this last group, with left end $E$. Use the current provisional pair from its right end up to the fixed suffix. From layer zero through $E$ choose a lower or upper return path avoiding all negative-site probes in those layers, including at $E$. For layer zero count probes at its heights from the seam through $Z$. Only non-first-kind probes can forbid any of these sites. There were at most $`H-2-W=W-2`$ such probes, while the initial two bands contain $`W-1`$ sites together. By the backward count in each band, a path remains. The last join permits either band on its left. Its right endpoint is an upper pair as required.

Let $j$ be the resulting initial return height. Put $`C_{ij}`$ in columns $`W+1`$ through $Z$. Either use that same word on the seam or retain $`P_i`$ there. The [two return stops](collar.md#all-the-returns) have their only full face on opposite sides, positive in both cases. The rest of the grid has no full face. The two grids differ only at the unread seam site $j$ and give the full common transcript.

## Representation and checks

Both descriptions have $`O(HP)`$ bounded fan-in gates with $`P=\lceil\log_2(H+1)\rceil`$, using $`O(HP\log(HP+1))`$ printed bits. List the path sites and join endpoints. A join uses a constant number of height comparisons and arithmetic operations per tested output, since each endpoint maximum for a distance of at most twelve need only consider at most thirteen neighbouring heights by unit steps. Broadcast the coordinate bits to the interval tests and select the applicable value. This charges the label evaluation circuit, including arbitrary path choices.

[Tilt.lean](Tilt.lean) covers the scalar edge and join tests. The placement, band arithmetic, backward count, online choices, extension and size are hand arguments. [The replay](tilt.py) tests 25,248 single-path steps on a small square and 24 full-budget transcripts at $`H=1152,2304`$. These include exhausting all but one initial height, hitting every current upper height, probing consecutive groups, and triggering the commitment inside the strip. The transcripts use 12,406 off-seam probes including 320 inside the strip, with 22 commitments, 12 lower returns, 124 replacements and 96 skipped groups. The 48 complete grids cover 318,504,960 triangle positions with multiplicity.
