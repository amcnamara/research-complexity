# Sharing all cut indices in the cleared-set construction

Keep [the data and model](chain.md) at `7b5ee8da229f6e61fd9fabb764ea60d45e19fbe7`. The first fixed-width upper estimate there can be sharpened by sharing the cuts inside the recursion. The benefit is one power of the data length in a direct implementation. It leaves a growing exponent on large data.

## A single recurrence

For a cleared set $D$ of size $j$ put $`z=x\setminus D`$, using set notation for the enabled positions. Compute a single chain value

```math
 H_D=|z|+j+(w-j) f(z),\qquad 0\le j\le d=w-1.
```

Use one signed circuit for $f$ with the bits of $D$ pinned to zero. Keep both signs of every gate by De Morgan, replacing AND and OR by minimum and maximum. Inputs are at the two endpoints. For each uncleared position $i$ make the negative input

```math
 \begin{cases}
 H_{D\cup\{i\}} & j\lt d,\\[0pt]
 |z\setminus\{i\}|+w & j=d.
 \end{cases}
```

Clamp the result from below at $`|z|+j`$ and above at $`|z|+w`$. These numerical counts require no arithmetic oracle. For a live set sort its endpoint bits to get all positive thresholds. To make the count plus a shift $s$ take the maximum of $s$ and all minima of $`l+s`$ with the bit for count at least $l$. This costs at most $`m(m+1)+2m`$ gates even by a triangular threshold table.

Here is the induction for the clamp. If $`f(z)=1`$, every true negative literal has $`i\notin z`$ and receives exactly $`|z|+w`$. At that cut the rails dominate the correct rails. If $`f(z)=0`$, every false negative literal has $`i\in z`$ and receives $`|z|+j`$, since deletion preserves failure and the last formula gives the same value there. At cut $`|z|+j+1`$ the rails are dominated by the correct ones. The signed computation is monotone in those rails. The respective clamps give the formula, including when all live positions have gone. This directly gives $`H_\varnothing`$ and is the chain version of [the clipped recursion](../l3-short-bands/obstruction.md#two-controls-used-to-choose-the-data) at `fefb8c24e73b83066f3f20d0670864713de975d1`, using [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10).

## Costs and adverse tests

Write $`N_d=\sum_{j\le d}\binom mj`$. For a fixed binary matrix with $m$ columns one can restrict coordinates to a basis of the column space when the target is in that space, else output the constant predicate. A signed span calculation costs $`O((m+1)^3)`$ by the pivot procedure of [the projected budget](../l3-projected-budget/budget.md#physical-circuit-cost) at `812d6c58bf954295bbc902deddfc45780f44b82a`. Even each of the up to $m$ counts in a final state fits that cubic total. Repeating per cut costs $`O((m+w)(m+1)^3N_d)`$ with sharing by cleared set within a cut. The chain costs $`O((m+1)^3N_d)`$ with arbitrary repeated use in earlier states and the selector. The [return price](return.md#the-joint-physical-price) at `ee958e882af4c8bdeb1493d3672acc638de13ac8` adds just $`O(P^{7/2})`$ including the reviewed outputs.

On either the receiving matrix $`m=P`$ directly or the supplying graph $`m=\Theta(P\ell^2)`$, fixed $d$ gives $`P^{\max(7/2,3+d)+o(1)}`$ total. At $d=5$ the crude estimate alone does not certify literal slack. The issue for growing $`d=O(\ell)`$ is already the state count. Its logarithm is $`d(\ell+O(\log_2\ell))`$, so merely sharing all cut indices and all deletion orders has failed the fixed-degree test, even on arbitrarily slow diverging widths. This is a cost of the specified enumeration. The states need not be distinct physical gates in other circuits.

* The [two-class circuit](../l3-short-bands/choices.md#sharpness-on-the-restricted-comparison) at `cfbfe3a995c3933c0dc41dc290740bb17139b58c` never reads the data. On the new full data test, take all paths intact. At any socket one can change a coherent one-per-socket word to an inconsistent one by changing the label at just one end of an edge, keeping its weight. An odd solution would have to use all the unique choices. Both can be placed with the same exterior, so no path-and-count rule alone suffices. This remains true when the total count and every socket count are supplied.
* The [whole small-data circuit](../l3-short-bands/whole.md) at `5c2c1ef862ee7c0b47fe59baf73d16b01e5bced5` correctly tests all assignments on its smaller projection. With $`m=O((d+1)\ell)`$ and $`d\le c\ell/\log_2\ell`$ its price is $`P^{\max(2,c)+o(1)}`$ including all paths and neutral padding. This gives genuine growing width below the literal cap for fixed $`c\lt8`$ **on that projection**. Its count of states uses the small data length. Substitution of the full independent data changes that premise.
* [The comparison obstruction](comparisons.md) permits arbitrary sharing of the physical signals and a stronger low-cost attempt using the exact signed reference. The price of handling one reference does not bound the number of names needed for simultaneous comparisons. The routing control there avoids the comparison premise.

The finite tests in [controls.py](controls.py) include both arbitrary off-band answers at every irrelevant cut, all twenty monotone functions on three bits in signed normal form, widths one through five with two paths and free padding, and a two-class failure with one decisive data bit. The resulting counts are 7,200 guard cases, 294,200 embedded cases, and 69 two-class errors on extending the data. The selector uses all lengths through forty, all widths through two above the length and every smaller positive bin size, giving 407,250 cases. The switch test covers all permutations through four terminals at powers of two and every pair of terminal vectors, 6,180 cases with 1,300 off-diagonal crosses. The density check counts 279,936 center and mask relations. These finite tests use small abstract inputs and check no asymptotic lower premise.
