# An area obstruction to the coset construction

## Improved upper by cyclic descents

In [the construction](cover.md) one can take $`\eta=\sqrt3`$. This gives an invariant integer upper of

```math
3^{n^2}2^{O(n\log(n+1))} \qquad (2)
```

on the same $`2n\times n`$ board with every term charged. Keep the case $`p=2`$ unchanged. For every odd prime $p$ a hit on the cycle is either the all-one word or has a descent from one to zero at some cyclic edge. The two events are disjoint. Include and exclude over nonempty sets of descents. Adjacent descents are contradictory, so only independent sets on a cycle occur. Every surviving term fixes a positive. This list is invariant and integral.

If $`L_p`$ counts independent sets including the empty one, the cost including the all-one word is $`L_p`$. These are the traces of powers of the two-state adjacency matrix with both transitions from zero and only the transition to zero from one. Consequently $`L_2=3`$, $`L_3=4`$ and $`L_{i+2}=L_{i+1}+L_i`$. We need $`1+L_p\le3^{p/2}`$ to pay for inclusion-exclusion across all blocks. Check $`p=3,4,5`$ directly from $`L_4=7`$, $`L_5=11`$. The inequality then propagates by the recurrence and $`1+\sqrt3\lt3`$. Thus the cyclic part costs at most $`3^{ap/2}`$ for odd primes. For two it costs at most $`2\cdot3^a`$. The remaining charges are just those in (1). This alternative removes the need for the wildcard partition.

## Why improving the line lists alone cannot settle the ticket

Let $`U`$ be the indicator of every row being hit, $`a=\lfloor n/2\rfloor`$ and $`k=\lfloor a/3\rfloor`$. Call a mask row-covering here if it fixes a positive in every row. Such a mask is always legal on this board. Consider the following class of integer lists representing $U$.

* Allow arbitrary integer linear combinations of coset sums with the hole subgroups in [the construction](cover.md). At prime $p$ a base list is invariant under this subgroup before summing over left cosets. Require row-covering masks in all these base lists.
* At two, require that the base list respects arbitrary permutations of the **pairs of holes separately in each row**. This holds for every product of individually invariant line lists. Neither a product factorization nor a particular base target is required. For odd primes there is no such extra condition. Allow arbitrary conjugate choices of the base partitions.

Then, even after **all** cancellations, support is at least

```math
\left(\binom a k\right)^{2n}=2^{\Omega(n^2)} . \qquad (3)
```

Here $`\left(\binom a k\right)^{2n}`$ denotes the $`2n`$-th power of the binomial coefficient. Adding the empty-row inclusion-exclusion cannot cancel these terms. This rules out the factorial upper for the whole indicated method. We prove the stronger assertion that it is enough for the folded coefficient vector below to respect independent permutations on each row.

### Fixed pairs pick out one coset

Fix a canonical pairing of the holes, leaving a singleton when $n$ is odd. Let $P$ be the group of independent pair flips, acting on the whole board. Substitute a common bit for the two positions of each pair within each row and set any singleton column to zero. Reduce the equality modulo two. For every substitution of the remaining bits the board is fixed by $P$. At a nonfixed orbit of masks the contributions vanish by even orbit size and invariance. Thus retain only masks fixed by every pair flip, which have identical symbols on each pair in a row. The substitution and merging cannot increase support.

Equivalently project each coset sum onto the fixed masks first. The projected coefficients for a coset and its $P$-translate agree since every retained mask is fixed. Thus again only fixed cosets contribute. A fixed coset would require the conjugated subgroup to contain every pair flip. At odd primes this is impossible. A permutation moving a whole block moves at least two blocks, an internal nonidentity shift moves at least three points, and the other labels are fixed. At two, cosets correspond to pairings with at most one singleton. A transposition preserving such a pairing must swap partners. Only the canonical pairing survives.

The surviving base coefficients are invariant under permutations of pairs independently in each row. The condition that a mask be constant on each pair is also preserved by these independent permutations, as is the zero singleton substitution. Every nonvanishing term still fixes a positive in every row. This proves the claimed independent action on the resulting coefficient vector over the two-element field. The target is the product of the $`2n`$ line hits on $a$ bits.

### A simultaneous test in all rows

For $`a\ge3`$ call a ternary line mask thin if a symbol appears more than $`a-k`$ times. The hit function is outside the span over the two-element field of all thin masks with a required positive. To see this, restrict to words of weight between $k$ and $`a-k`$, inclusive. A thin mask with too many forced zeros or too many forced ones vanishes there. The other thin masks give multilinear polynomials of degree less than $k$ and vanish at zero. If their combination gave one throughout this central band, subtracting one would give a nonzero polynomial of degree less than $k$ vanishing there. Select a monomial of highest degree. Leave its variables free, put exactly $k$ ones outside them and set the rest to zero. This face is central since $`2k\le a-k`$. The coefficient of the full monomial on it remains nonzero, which contradicts vanishing. This face test is related to [the earlier ordering argument](../ge-primal-integral/symmetry.md) at `957e18ece95a824199682a4d806969a73fbb4373`.

By finite linear separation there is a functional sending the line hit to one and every indicated thin mask to zero. Apply its tensor power across the rows. Some contributing mask has **no thin row**. Its row orbit in each line has at least $`\binom a k`$ members. Indeed some symbol occurs at least $k$ times and at most $`a-k`$ times, and all placements of its occurrences are possible. Independent permutations give (3). This is a certificate-wide obstruction, including signed cancellations and unbounded coefficient height.

## Falsification controls

The projected independent action does not follow merely from simultaneous permutations. For instance, the full orbit of masks requiring just all entries in one common pair of holes, with other cells free, projects modulo two to the sum over the canonical pairs, with the **same** pair in every row. Moving that pair on just one row breaks the support. This control concerns the inference from invariance alone.

With named holes take the first hit in each row in a fixed order. This gives a row-invariant list for $U$ with $`n^{2n}`$ terms. Summing over the $`n!`$ orders and dividing by $`n!`$ restores both actions at the same mass and at most $`n!\,n^{2n}`$ terms. Thus the corresponding general row-covering task has factorial-scale solutions on dropping hole symmetry or allowing rationals. The even denominator defeats projection. For the original board task the [single-axis](../ge-primal-actions/single.md) and [rational](../ge-primal-actions/rational.md) controls at `cff7bea3d3714981dc8170dc927aec94b071d14f` are cheaper still.

[fold.py](fold.py) enumerates fixed cosets for every prime through eight holes, verifies the cyclic descent lists at lengths 3, 5, 7 and 11, and checks separation by binary elimination for line widths 3 through 11. At width 11 the 595 thin positive masks have rank 199, rising to 200 with the hit. [Cyclic.lean](Cyclic.lean) proves descent existence, adjacent cancellation and the signed recombination step given coset costs and the scalar relation. The projection, tensor test, counting and assembly are hand proofs.
