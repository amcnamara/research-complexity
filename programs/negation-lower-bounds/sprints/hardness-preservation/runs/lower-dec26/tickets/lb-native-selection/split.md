# How many old levels must a successful selection split?

There is a variant of [the starting rank in (7)](selection.md) for which even a rule with access to the **whole graph** must break many specific equalities. The price, capacity, simultaneous occupancy with both signs and actual-law conventions are unchanged. Use the same $`H,f,L_-,B_0`$ and write
```math
h_*=\lfloor H/4\rfloor,\qquad
D_0=\left\lfloor\frac{H-2h_*}{f+1}\right\rfloor .
```
In particular $`D_0=\Omega(N/R^9)`$ with the first choice of board in (7).

For an old value $v$ consider the set
```math
\mathcal C_v=\{x:r(\sigma x)=v\ \text{for every vertex permutation }\sigma\}.
```
A new score **splits** this set if it takes two different values there. The sets used below are nonempty. The new score $s$ may be any increasing integer rank with valid polynomial positive tests on each projection and new value. Here and only here let $b$ denote the number of sets split among the $H$ specified below.

**Claim.** For all sufficiently large $m$, if $`b\lt h_*`$, then on every actual boundary and every pair of labellings
```math
s(\sigma X_i)-s(\tau Y_{i+1})\ge D_0-b . \qquad (10)
```
Moreover if the right side is positive, at least this many common threshold indices separate **all** terminal no graphs from **all** initial yes graphs in this direction. Hence the target mean bound requires at least $`D_0-(1-\eta)q`$ different split sets, even with arbitrary redesign. If $`b\ge h_*`$ this necessary count is automatic. This is an obstruction to repairing fewer than that many levels, without any assumption on the treatment of the remaining graphs. The sets are adapted to one starting witness, so this does not charge the positive gate price of splitting them.

## Let the data mask tolerate two changes outside the array

Extend the promise in [the mask proof](mask.md). Delete any set of edges between selectors and fillers with at most $M$ deletions per selector, and arbitrarily add edges inside the original set of isolates. Keep the array arbitrary as before. There is a polynomial positive cut $`B'`$ agreeing with $B$ on the original images and testing $`J\ge q(a+1)`$ on all these modified ones, including all relabellings.

Use the first mark $`U_v=[\deg(v)\ge k-1]`$ instead of nonisolation. Even deleting $M$ edges at one selector leaves its degree at least $`W-3M-128\lceil\log_2 M\rceil\gt k-1`$ by [(3)](strip.md#how-much-room-the-array-leaves) and the bound $`W\ge1405M-o(M)`$. A filler loses at most $M$ neighbours. The separate block has fewer than $k$ vertices. Thus $U$ marks precisely the old main block.

The second mark $`A_v=[\deg(v)\ge W-M-2]`$ still omits just the selectors among those marked by $U$. The first fixed report $`(U,A,x')`$ is **unchanged**. In its graph on $A$ the fillers are precisely the universal vertices. Every address misses its partner, every control misses part mates, each matching row and section choice has part mates, and an unused bucket vertex has row conflicts even if it has no part mates. Other bucket options have part mates.

For the second fixed report build the zeroed array image using only edges with both endpoints in $U$. Set selector-to-filler edges high by OR with the corresponding predicate of the first report, and set the data low as before. This is exactly the original $`x^0`$. All predicate bits used here have positive implementations on the first report. The rest of the [programmed position argument](mask.md#recognizing-exactly-the-positions-used-by-the-programme) is unchanged. The final marks are conjoined with the original **data** bits. This proves the extended assertion under the stated per-selector limit.

## Spread the two comparable values over two intervals

In [(8)](selection.md#constructing-the-starting-rank) replace $`T_j`$ by
```math
T'_j=[w_x\ge\beta+\min(j,h_*)]
\lor\big(B'\land[w_x\ge\alpha-h_*+1+\max(0,j-B_0+h_*)]\big).
```
Replace the hard interval offsets by
```math
u_*=\lfloor H/2\rfloor,\qquad
\lambda'_j=\min(j,u_*)+\max(0,j-u_*-(B_0-H)).
```
Thus the auxiliary weight $`a_0+i`$ has offset
```math
\nu'(i)= i+(B_0-H)[i\ge u_*],\qquad 0\le i\lt H .
```
These are the offsets defining the $H$ sets in (10), namely $`v=L_-+\nu'(i)`$. They include both the first and last $`h_*`$ offsets.

The two end cuts in (8) are still independent of $`B_0`$. Case 1 of the level tests changes as follows.

* If $`B'=0`$ then the middle has weights $`\beta+j`$ at offsets $`0\le j\lt h_*`$.
* If $`B'=1`$ then the middle has weights $`\alpha-h_*+1+j`$ at offsets $`B_0-h_*+j`$ for $`0\le j\lt h_*`$.

These follow directly by testing consecutive cuts, since $`\alpha\lt\beta`$. Both are single weights for each offset. Case 2 still assigns at most one weight to any offset by strict increase of $`\nu'`$. Case 3 is unchanged. The same disjoint positive guards work on every middle level. Thus all the rank requirements and the exact capacity option persist.

For any actual initial yes $Y$ start with the graph $`Y^+`$ of [the proof of (9)](selection.md#why-every-selection-of-the-indicated-kind-loses). Add $j$ edges among the old isolates, keeping one vertex isolated. Since $`V-W=\Omega(M)`$ there is room for $`h_*=o(M^2)`$ such edges. This gives a graph above $Y$ at each of the first $`h_*`$ offsets with the indicated constant orbit value. For any terminal no $X$ start with $`X^-`$ and delete $`h_*-1-j`$ selector-to-filler edges. Use only $M$ of the fillers, giving $`M^2`$ possibilities and meeting the per-selector cap. These are graphs below $X$ at each of the last $`h_*`$ offsets. The extended mask ensures the correct value of $`B'`$. All these graphs have $`Q=1,Z=0`$ under all labellings. These changes are used only for comparisons in the full cube. They make no substitutions into any law.

## Counting forced increases on disjoint intervals

Write $`g_i=s(z_i)`$ for the [nested all-low graphs](selection.md#a-sequence-of-weights-that-cannot-be-made-constant). They give a nondecreasing sequence regardless of splits. Pack $`D_0`$ disjoint consecutive intervals of length $`f+1`$ inside the indices $`h_*,\ldots,H-h_*-1`$. For an interval $`[i,i+f]`$ containing no split index, all graphs in the matching projection starting at $`z_i`$ have the corresponding $`g_{i+j}`$ as their new value at weight $`a_0+i+j`$. They share the indicated old constant vectors. If $`g_i=g_{i+f}`$, one level test would cover this whole cube, impossible by the same matching lower bound. Thus at least $`D_0-b`$ disjoint intervals force a unit increase each.

Choose any unsplit index $`i_-`$ among the first $`h_*`$ and $`i_+`$ among the last $`h_*`$. Both exist when $`b\lt h_*`$. The comparisons above now give simultaneously
```math
s(\tau Y)\le g_{i_-},\qquad
s(\sigma X)\ge g_{i_+},\qquad
g_{i_+}-g_{i_-}\ge D_0-b .
```
The same indices and scores work at every reset. This proves (10) and the common-cut assertion. It also explains why the actual direction matters. The two graphs at one reset cannot themselves be put in increasing edge order from yes to no. The argument compares them to different graphs having specified old values.
