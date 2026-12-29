# Common replies for a first batch

In the [single-positive square](cone.md) put $`H=4a=2W`$, $`F=3a`$ and $`A=W+1`$. Consider a reader that fixes a first batch of $q$ addresses, then chooses a final batch after receiving all first replies. Each batch has arbitrary vertex positions. There is no adaptation **within** a batch. Again there is no supplied face or circuit access.

A seam height is called a pivot of a transcript if there are two completions differing only there, each with a single positive full triangle, on opposite sides. Different pivots need not use the same completions.

**Theorem.** Suppose some $`A+1\le X\le F-2`$ satisfies one of the following first-batch conditions. Count only probes strictly between the bottom and top.

1. Columns $X$ and $`X+1`$ are empty.
2. We have $`X\ge A+2`$. Column $`X+1`$ is empty, $X$ contains just one probe, and every probe of $`X-1`$ and $X$ is at height at least $`a+3`$.

There is a common vector of first replies with at least $`H-1-q`$ distinct pivots. Consequently the exact worst-case cost is $`H-1`$ for two batches under either condition, even with **every** position available in the final batch. In fact a final batch of size at most $`H-2-q`$ must miss a pivot. This includes a single nonadaptive batch by taking the first batch empty.

One useful sufficient count is the following. Take any specified interval of $n$ columns contained in $`[A+1,F-1]`$. Write $b$ for its number of first-batch probes, $l$ for those among them at height at most $`a+2`$, ignoring bottom and top. The theorem applies whenever
```math
b+l\le n-2.
```
Indeed if neither condition holds there are no consecutive empty columns. Apart from at most one empty column among the first two, each empty column has an occupied predecessor. Either that predecessor contains an extra probe or one of the two columns immediately preceding the empty column contains a low probe. These pairs of preceding columns are disjoint. Thus the number of empty columns is at most one plus the extra probes beyond one per occupied column plus $l$, proving the contrapositive. The entire interval has $`n=a-3`$. For example a saving requires more than $`(a-5)/2`$ first-batch calls there, and more than $`a-5`$ if none are low.

## Preserving the alternatives

Use the [collar profiles](collar.md). The left part will use many possible first stops and **one** common choice of crossing $i$ for returns. For now fix that $i$ and consider the family
```math
\mathcal F_i=\{B\}\cup\{C_{ij}:j\in J\}.
```
It has spread at most three at each height. Every member lies between $`P_i`$ and $`P_i+3`$. In particular $`|f(s)-h(t)|\le3+|s-t|`$ for any two members. This is where we use advance knowledge of the first addresses. The [full family over all crossings](gap.md#six-horizontal-steps) can have spread six.

Put $`R=X+2`$. In case 1 copy the chosen profile from $A$ through $`X-1`$. In case 2 copy it from $A$ through $`X-2`$. These full columns give the actual lifts, with the usual colours after adding two and reducing modulo three. In case 2 let $p$ be the row of the single probe in column $X$. Prescribe the lift of that probe as $`f(p+1)`$, and each probe of column $`X-1`$ at row $y$ as
```math
f(\rho(y)),\qquad \rho(y)=\begin{cases} y+1& y\le p,\\ y& y\gt p.\end{cases}
```
The fold in this formula matters. Shifting both columns by a full row gives too little separation in one direction. Only first-batch probes are prescribed in these two columns. Denote all prescribed nonexterior sites by $S$ and the lift there by $`f_S`$.

For each $f$ these prescriptions are mutually compatible. In case 2 the row map has changes zero or one per vertical step. An earlier unshifted row $t$ compared to a row $y$ or $`y+1`$ one or more columns farther right has absolute difference at most the graph distance. Also $`|\rho(y)-p-1|`$ is at most the distance from $`(X-1,y)`$ to $`(X,p)`$. All assigned heights obey the exterior bounds, since $`|f|\le a+2`$, $`X\le F-2`$, and shifting up by one can only improve the clearance from the top relative to the borrowed value. The low-row restriction provides clearance at the bottom.

## A common column to the right of the gap

Every point $v$ in column $R$ satisfies
```math
f_S(s)-h_S(t)\le d(s,v)+d(t,v)
```
for any prescribed sites $s,t$ and any $`f,h\in\mathcal F_i`$. Use the [grid distance](gap.md#six-horizontal-steps) and the spread bound.

* If both sites are at least three columns away and both use unshifted rows, the sum of distances is at least three plus their vertical separation. This also works if both use the fold at $`X-1`$, since the fold cannot enlarge the separation.
* If a site with row $y$ shifted to $`y+1`$ is at least two columns away, compare it to an unshifted site with row $t$ at least four columns away. The sum is at least $`\max(2+t-y,4+y-t)=3+|y+1-t|`$.
* Comparing the single probe with a row $t$ in column $`X-1`$, the sum is at least $`\max(2+t-p,3+p-t)`$. This is enough for $`3+|p+1-\rho(t)|`$ by the two cases of the fold. Comparing that probe to itself costs at least four in the distance sum, and the spread is at most three.

The declarations `same`, `offset` and `adaptiveRow` in [Batch.lean](Batch.lean) check the distance arithmetic. As a result the following common value at $`v=(R,y)`$ is feasible.
```math
V(y)=\max\left(-\min(y,H-y,H-R),\ \max_{f\in\mathcal F_i,\,s\in S}(f_S(s)-d(s,v))\right).
```
Each term is compatible with the exterior upper bound, and the first term is compatible with every upper bound from a prescribed site by its exterior clearance. This is a unit-step word. Fill the intermediate columns by the same maximum extension using the individual prescriptions, the common word and zero exterior. Continue to the right by clamping $V$ between $`\pm(H-x)`$. This introduces no full faces and adds only a constant number of exceptional columns to record explicitly.

## Counting seam pivots

We may suppose $`q\le H-2`$. The order inside the first batch does not matter. Simulate the [collar game](collar.md#online-choices) on all probes up through the last full copy column, and on every prescribed sparse probe as a copy at its **borrowed** row. Ignore the common suffix temporarily. For each simulated probe one virtual address suffices. All sites outside this simulation are on the fixed exterior or the common suffix. Let $u$ count the first-kind virtual requests and $w$ count those marking possible return heights on or to the right of the seam. Thus $`u+w\le q`$.

If there was no commitment, at least $`W-u`$ terminal heights survive. Every such height gives a pair of first stops on a surviving path, with $B$ on the right. Fix any **one** of those paths for the return comparisons. Its middle crossing and copies were unread. If there was a commitment, $`u\ge W`$, and use the committed path for those comparisons. In either case this fixes $i$ for the common continuation. All first-batch replies can now be returned, including the common suffix.

Each unmarked return height $j$ gives another pivot by the [two return stops](collar.md#all-the-returns) on that fixed path with profile $`C_{ij}`$ from $A$ onwards. First and return pivots lie in disjoint bands. There are at least
```math
\max(0,W-u)+\max(0,W-1-w)\ge H-1-q
```
in total. The proof allows a different common continuation for different first batches. It does not choose one after seeing a second batch of responses.

Each grid has a description of $`O(HP)`$ bounded fan-in gates and $`O(HP\log(HP+1))`$ printed bits for $`P=\lceil\log_2(H+1)\rceil`$ using the path, profiles, exceptional columns by height, and taper. [Replay](batch.py) tests 24 batches with 10,580 off-seam reads, including 21 tests of the fold. It checks every constructed pivot on a small control square and three choices per test at $`H=1152,2304`$. Across all sizes it checks 331 pivot pairs, comparing first answers across pivots and scanning both grids for their precise differences and full faces, 639,618,048 triangle positions. [Batch.lean](Batch.lean) checks scalar clearance in the graph metric and count bounds. The common extension, use of one crossing and adversary are hand proofs.
