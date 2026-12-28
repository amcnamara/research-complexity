# Shorter comparisons for nearby changes

A second improvement addresses a different cost in the [earlier marker test](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md). It permits frequent competing continuations at repeated padded fields of a short input. It does not require bounded word periods. Work at the same measured times, with the same phase premise. Write $L$ for the full strip length as in [motion](motion.md).

## Parameters on actual stacks

On each tape use its alphabet, or finitely many fixed projections together determining its letters. In a stack and one projection use as markers the starts of a particular **unequal adjacent pair**. There is a separate test for every such pair. For a fixed tape, bound the following quantities over all genuine prefixes up through the required time, on both sides and for each individual pair. At a time let $N$ be its marker count and $S$ the sum of the distances of all of its starts from the head, the immediate neighbour having distance one. Use bounds $`N\le U,\ S\le V`$, where $`1\le U\le V`$. Put
```math
 H=\lceil\log_2(2(V+1)^2)\rceil,\qquad
 m=\min\big(U,\lceil(10000 U^2 H^2)^{1/3}\rceil\big).
```
The sufficient simultaneous level, truncated at $n$, is of order
```math
 b+L+1+(m+1)(H+1).
 \qquad (4)
```
Use the maximum of the individual extra costs over tapes, or use [the reach bound](motion.md#decisions-and-simultaneous-cost) on any of them instead. One may reuse space to test one disputed physical read at a time with its tag. For example with $`U=O(\log n)`$ and $`V=(\log n)^{O(1)}`$, (4) is $`O(b+\log n)`$. This is also true with $`U=O(1)`$ and $`V=O(s^2)`$.

## Measuring the short residue

For each projected stack expose its first letter in support. Track its length, marker count and $S$ in conditional mass for every pair. Also track the marker moments
```math
 M_l(f)=\sum_{i=0}^{N-1}f_i\binom{N-1-i}l,\quad
 f_i=1\ \text{or the number of cells before marker }i,\qquad 0\le l\le m ,
```
indexing from the head. As in the [window induction](https://github.com/amcnamara/research-complexity/blob/8fad97ec40253013a4147748c2115911e4c5d6fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/words.md#one-pop-and-one-push), count a pivot start, $l$ ordered distinct farther starts divided by $`l!`$ and, for the second feature, a single arbitrary cell before the pivot. The window uses just one outward step. The low quantities including $S$ use **full** comparisons for the constant number of cells involved. In particular correctness of $S$ assumes nothing about short comparisons.

In the presence of the larger-limit identities for $S$, retain an actual start $x$ and the head $y$ on its row. For any further conditioning in budget the conditional mean number of intervening cells plus one is at most $V$. Indeed, after testing the side by full comparison, this very occurrence already contributes that much to $S$ on its own side. Every other contribution is nonnegative. If the side is not yet fixed, extend to test the side first. Starts can equivalently be specified as an oriented pair before testing the side, provided the following precaution is used.

Discard a move around the horizontal cut by the endpoint flags. For a candidate pair $`(\alpha,\beta)`$ with $`\alpha\ne\beta`$ in one physical direction, the reverse side contributes a start of $`(\beta,\alpha)`$ at the other endpoint in the opposite reading direction. Both bounds are included. If the pair meets the head, the distance from the first endpoint to it is at most one. One may first test these coincidences on the named neighbours. Thus in all cases the first endpoint is at distance at most $`V+1`$ in conditional mean under each full side reading. This avoids selecting the side on the basis of an already truncated comparison.

Take
```math
 l_0=2\lceil\log_2(12(V+1)+1)\rceil .
```
If $`l_0\ge L`$, use the usual comparisons. Otherwise use the common vertical direction for a strip of $`l_0`$ steps, determined by the first column and the cut. In the notation of [the strip calculation](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#a-cut-and-a-cyclic-residue), its modulus $M$ is at least $`2^{l_0/2}\gt12(V+1)`$. Work with the signed representative of the residue difference between $x$ and $y$ in that strip, using the positive orientation for increasing columns.

Here is why the short calculation cannot wrap even if the measured row has enormous length. Retain both short strips. Adjoin the full comparisons to determine their physical order in a summand. Suppose $`x\gt y`$. The short-strip increments on the horizontal interval from $y$ up to $x$, excluding $x$, are between one and six. **Congruence of local increments alone does not justify reducing their expected sum modulo $M$.** Instead for residue $r$ count in conditional expectation the intervals of increments covering $r$ cyclically, within just this segment. Denote the result by $`F_r`$. The common multiplier word and short residues are available on every extra column in these sums by horizontal transport. The inverse horizontal step and immediacy in the full order give
```math
 F_r-F_{r-1}={\bf1}_{r=\phi(y)}-{\bf1}_{r=\phi(x)},\qquad
 \sum_r F_r\le 6(V+1)\lt M/2 .
```
The distance bound holds under these retained readings. The solution for $F$ is a constant plus the indicator of the forward arc from $`\phi(y)`$ up to $`\phi(x)`$, with empty arc for coincident endpoints. The constant is nonnegative. The arc is nonempty since the interval at $y$ contributes one and the total is small. Its length is less than $`M/2`$. Thus the signed residue is positive. The reverse case gives a negative residue. Equality is checked by name.

The same argument compares two observed marker starts on one side. For $`y\lt x\lt z`$ their three forward arc lengths for $`(y,x),(x,z),(y,z)`$ are all less than half the modulus since the subintervals are contained in the longer one. The first two therefore sum to the third, by congruence. Reverse the orientation on the other side. Thus **signed residues relative to the same head** are strictly ordered as the physical starts. To test any one possible error on a short tuple, keep the short readings and add full strips for only the head and the offending pair, plus one edge for the arc calculation. Restrictions allow the result to be used on the entire short tuple. The test also works with two consecutive rows by using full comparisons at the one disputed incidence. The first and last columns and the head may use full strips throughout.

## Use in the induction

With these short readings the [nearest-marker proof](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#expose-only-a-short-prefix) works as stated with its size parameter in the **coefficient bounds** replaced by $`V+1`$. Here are the needed details.

* If there is a disputed newly exposed second letter, at least one proposed pair has unequal letters. Test just this pair as the marker. For $`N=0`$ the count already decides it. Otherwise retain the disputed neighbour and successively choose $`\min(m,N)`$ nearest possible eligible starts by extremizing the signed residue under the fixed earlier observations. Keep each positive reading with its short strip. No later observed extra start can be nearer, by restriction. The position feature at the first selected start differs from the comparison by at least one if the marker status at the top is wrong.
* The binomial factor for a retained pivot is exact by sequential selection with the larger-limit count after fixing the possible extra position cell. Any other pivot must exclude every retained start and itself from the farther choices. The constant and position contributions of all pivots together before multiplying by the binomial factor are bounded by $V$ separately, using $N$ and $S$. Thus the earlier upper bounds on the tail and the prefix polynomial hold with $`V+1`$ regardless of the number of blank cells elsewhere. With $`N\le m`$ read the position of the first marker from degree $`N-1`$. When $`N\gt m`$, apply [the coefficient estimate](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#separating-the-first-coefficient). To check its strict inequality take $`\delta=m/(8N)`$, $`D'=\lceil\log(2(V+1)^2)/\delta\rceil\le9NH/m`$. Both $`\log(6D')`$ and $`\log(D'/\delta)`$ are at most $`10H`$ since $`N\le V`$. Hence $`\delta m\gt10H D'`$ by the choice of $m$.
* On a step the single old head write and movement give the same change in windows as in [the parent proof](https://github.com/amcnamara/research-complexity/blob/8fad97ec40253013a4147748c2115911e4c5d6fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/words.md#one-pop-and-one-push). The disputed second letter has just been forced. First propagate length, count and $S$ with full comparisons under the larger limit. In a prepend $S$ increases by the shorter marker count and the new start indicator. The count changes by that indicator. On removal recover the shorter count first. This supplies the short comparison on the new row **before** transferring higher moments. Each old pivot gains one possible nearer cell on prepend, so its position moment gains the corresponding shorter constant moment. The new pivot has position zero and contributes its indicator times $`\binom{N_{\rm short}}l`$ to the constant moment. For removal, use the constant moments first. These identities are conditional summations over the two measured rows with the same external observation, using a single full comparison for the extra position cell. Initialization holds since all tapes start blank.

For an explicit budget take
```math
 a=10^{11}(d+f+2)^3\big(b+L+2+(m+10)(l_0+2)\big).
```
Use length, count and $S$ through total size $`3a`$, moments through $a$, and $`10a`$ names before truncation at $n$. In the nearest-prefix selection keep one path of at most $`l_0+1`$ names and its adjacent cell per marker, besides the full references and discrepancy. This fits within $a$ with the retained base. A moment through $a$ needs those short paths for at most $`2m+4`$ additional starts including images before using $S$ or the count through $`3a`$. At that larger limit all time, full side and one-edge tests of [the step proof](motion.md#decisions-and-simultaneous-cost) with a bounded number of roots still fit. One putative comparison error is tested at a time. This accounts for every use of (4). No position of the head or of a marker has become an input label.
