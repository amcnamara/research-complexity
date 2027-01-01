# Cubic width even with changing optimizers

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author proof. Work in the [unknown-core union and edge problem](reduction.md) at `7eed83d8b141aa6a1b2e6be5794ddeb2d6d6c5ba`. Throughout, use a **single** core. The losses at the tested binary words are the probabilities of a monochromatic triple. No new labels inside a mask are needed.

**Obstruction.** Suppose the support of the chosen negative body is affine on each part of the price domain cut out by a fixed list of polynomially many affine hyperplanes. Then every joint dictionary needs $`\Omega(k^3)`$ width, matching the trivial order after allowing redesign within this class. The number of parts may be exponential. The hyperplanes can compare arbitrary dense linear combinations of pair frequencies with real thresholds. The conclusion applies in particular to bodies with polynomially many different edge directions, including products followed by projections and sums of permutahedra. It also applies to their higher-width lifts giving the same support. Sorting the pair readings, even after arbitrary linear changes of coordinates, does not suffice.

There are two quantitative versions. Let $`N_0=2r-3`$ be the number of outsiders after reserving six, and let $b$ denote joint width. In the edge problem on $n'$ labels take $`N_0=n'-6`$. The statements are for large sizes.

1. For a fixed list of $M$ hyperplanes, if $`2sm\le N_0`$, $`m\ge3`$, $`s\ge1`$ and $`M\lt m^{2s-1}`$, then
```math
                  b\ \ge\ \frac85\binom m3 .                            \qquad (1)
```
In particular $`b=O(k^2\log k)`$ requires a list of size $`\exp(\Omega(k^{1/3}\log^{2/3} k))`$ or larger. For this substitution take $m$ a sufficiently large constant times $`(k^2\log k)^{1/3}`$, rounded up, and $`s=\lfloor N_0/(2m)\rfloor`$.
2. Allow $h$ successive subdivisions. In round $i$ use up to $`M_i\ge1`$ hyperplanes **per current part**, chosen separately using all previous signs, including equalities. Only the final parts must have affine support. Then
```math
            8^h b+\sum_{i=1}^h 8^{i-1}M_i=\Omega(N_0^3).                 \qquad (2)
```
In particular if $b$ and each $`M_i`$ are $`O(k^2\log k)`$, then $`h\ge\frac13\log_2(k/\log k)-O(1)`$. For any fixed number of rounds and polynomially many hyperplanes per part, width is cubic by repeated use of the first restriction with constant $s$.

These are conditions on the subdivision, independent of the cost of realizing it. They count neither the number of inequalities nor the number of distinct optimizer sets as a proxy for the other. The proof works inside arbitrarily small perturbations of either of the two parity distributions, even allowing all the new optimizer vertices in [GLUE's test](../om-glue/simplex.md).

## 1. Keep the anchor and the moving triples separate

Reserve **any** three disjoint label pairs outside the core. Let $`\nu`$ be uniform on the four triples selecting one endpoint of each with either specified parity. The two parities give identical pair frequencies and hence identical readings at all points, even if different masks are used as witnesses. On the test words give the first pair two zeros and the second two ones. Turn core labels off, use mode $`(0,1)`$ and leave all remaining word labels available. The loss at $`\nu`$ vanishes throughout these tests.

For any $`0\lt\delta\lt1`$ consider the rows
$`(1-\delta)\nu+\delta\rho`$, with $`\rho`$ any triple law on the other $`N_0`$ labels, reattaching the core throughout. Cross weights between the two sets never occur, and every moving pair frequency is at most $`\delta`$. The target loss on these words is $`\delta`$ times the moving one. The first perturbation can already be a single triple. We will need all their mixtures.

At every later step the current rows are an affine copy of all triple laws on some $N$ available labels. The fixed part has zero loss on the current words. The moving part has positive common scale. Restricted to this copy, any affine hyperplane comparison has value at a pure moving triple $`\{i,j,l\}`$ of the form

```math
                         E_{ij}+E_{il}+E_{jl}                         \qquad (3)
```

for a fixed symmetric array of edge weights. Indeed the readings are quadratic and mass and singles reduce to pair sums. Drop identically zero comparisons while retaining their equality sign. These comparisons are for the geometry of the support only. No restriction is placed on the row factors.

## 2. Opposite copies and a necessary matrix equality

Keep $`N=2sm`$ labels, discarding any spare labels before (3). Assign them uniformly at random to $m$ blocks each with $s$ copies of each sign. On the new words the positive copies in block $i$ all use free bit $`x_i`$, and its negative copies use $`1-x_i`$. A triple containing two opposite copies from a block is tight on **all** these words. Let $`\mathcal T`$ be all such triples, with any distinct third label.

Call an array surviving if (3) vanishes throughout $`\mathcal T`$. If $a,b$ and $u,v$ are disjoint opposite pairs, summing the two tight equalities for $a,b$ with $u$ and with $v$ gives
$`2E_{ab}+E_{au}+E_{av}+E_{bu}+E_{bv}=0`$. Reversing the two pairs shows $`E_{ab}=E_{uv}`$. Even overlapping opposite pairs can be compared using another block, so write this common entry as $g$.

Two different copies of the same sign in a block have entry $`-2g`$, by adding an opposite. On any other block the entries to opposite labels sum to $`-g`$. Thus the off-diagonal row sum is
$`sg-2(s-1)g-(m-1)sg=(2-N/2)g`$.
For $`N\ge6`$ this determines $g$ **before** the random assignment, by using the first row. Set

```math
      B_{ii}=-3g/2,\qquad B_{ij}=E_{ij}+g/2\quad(i\ne j).
```

For a surviving array, opposite labels have opposite rows in $B$, including at their own two indices. Same-sign copies have identical rows. This also holds for columns. A nonzero comparison gives nonzero $B$, since $`B=0`$ forces $`g=0`$ and $`E=0`$.
## 3. One list of any fixed polynomial size

Choose any nonzero column of $B$ beforehand. If its support is proper it must be a union of blocks of size $`2s`$. If the support size is $`2sj`$, $`1\le j\lt m`$, the probability is at most

```math
     \frac{\binom mj}{\binom{2sm}{2sj}}
       \le \binom mj^{1-2s}\le m^{1-2s}.
```

The denominator counts in particular the choices taking $j$ positions from each of $`2s`$ groups of size $m$. If the column has full support, after fixing the blocks at most two sign assignments in each block give it the required signs. The probability is at most $`(2/\binom{2s}s)^m`$. For $`s\ge2`$ we can use $`\binom{2s}s\ge 2\cdot 3^{s-1}`$ by the successive ratios. Then $`3^{m(s-1)}\ge m^{2s-1}`$ by $`3^m\ge m^3`$ for $`m\ge3`$. For $`s=1`$ the full-support column must have equally many positive and negative entries and each matched pair must be split between them. Its probability is at most $`2^m/\binom{2m}m\le 2/5`$ at $`m\ge3`$. A sharper bound at small $m$ follows in the next paragraph.

For $`s=1`$ and full support we need only compare with $`1/m`$. The ratios $`u_m= m2^m/\binom{2m}m`$ have $`u_4=32/35`$ and $`u_{m+1}/u_m=(m+1)^2/(m(2m+1))\le1`$ for $`m\ge2`$. For $`m=3`$ there are at most two listed comparisons when $`M\lt m`$, so even $`2/5`$ suffices for the union bound.

Consequently there is an assignment on which no nonzero comparison survives. Use a generic strictly positive law $`\mu`$ on $`\mathcal T`$. Every comparison that did not survive is nonzero, by avoiding finitely many proper hyperplanes in this simplex. Replace the moving distribution by

```math
                      (1-\epsilon)\mu+\epsilon\rho,                    \qquad (4)
```

where $`\rho`$ is arbitrary on the retained labels. One sufficiently small $`\epsilon\gt0`$ fixes all these signs over the entire copy by finiteness of the pure rows. The old identically zero comparisons stay zero. For iteration take one positive representative per block as the new labels. Their bits remain free, and the word at each old label is now specified by them. The target scale gains a factor $`\epsilon`$. With a fixed number of rounds and polynomial lists choose constant $s$ large enough for every round, retaining a constant fraction each time.

At the **last** round we may use both signs of each block. The whole convex set (4) is in one part with affine support. Hence a single actual vertex wins on all its rows. Indeed choose a winner at a strictly positive average of the pure moving alternatives. Its deficit is affine and nonnegative on the copy and averages to zero. In fact every winner at the average works, and any one fixed preimage suffices. This argument permits ties in all auxiliary spaces.

### The cubic charge

For each triple of blocks use the four patterns of signs up to simultaneous reversal as the moving triple in (4). Use all $`2^m`$ words. Restrict the joint columns to the common vertex. Apart from common positive scaling this is the transpose of [KERNEL's four-pattern matrix](../om-kernel/triples.md#four-columns-per-triple) at `9d84989ccc4c1601f8964398bae3daea0d3bc1ea`. There is exactly one positive pattern per triple and word.

Inside any nonempty positive rectangle the triples impose relative signs within each connected component of their union. For component sizes $`v_j\ge3`$ this leaves at most $`2^m/\prod_j 2^{v_j-1}`$ words and $`\sum_j\binom{v_j}3`$ patterns. Since $`8\binom v3\le5\cdot2^{v-1}`$ for $`v\ge3`$ (check to five and then compare ratios), and the sum of the powers is bounded by their product, the rectangle has at most $`5\cdot2^m/8`$ entries. Every nonnegative factor gives such a rectangle on its positive entries. Counting $`2^m\binom m3`$ positives proves (1), with no restriction on how the final nonnegative factors were chosen.
## 4. Nearly half the labels per adaptive round

For (2) we use $`s=1`$ and keep most of the pairs even when some comparisons survive. For a current copy on $N$ labels put $`m=\lfloor N/2\rfloor\ge3`$ and restrict to $`2m`$ of them. Consider one nonzero comparison and the matrix $B$ fixed before the pairing, as in section 2.

For survival the support of the **rows** of $B$ must consist of $`2j`$ labels paired among themselves. Here $`j\ge2`$. Indeed when $`g\ne0`$ the diagonal gives full support. When $`g=0`$, a sole pair of nonzero rows is impossible since the diagonal and the entry between opposite labels are zero and $B$ is symmetric.

Conditional on pairing those $`2j`$ labels internally, the matching must pair each nonzero row with its negative. Fix either orientation of every distinct line of row vectors. There must be $j$ rows on each side of these orientations and at most $`j!`$ matchings pair the two sides. Thus

```math
 \Pr(\text{survival})\le
    \frac{\binom mj}{\binom{2m}{2j}}\frac{2^j}{\binom{2j}j}
 \le\frac{1}{\binom mj}\frac{2j+1}{2^j}.
```

For every surviving nonzero comparison discard the $j$ pairs on which its rows are supported. The expected cost per comparison is at most $`C/m^2`$ for an absolute constant $C$, since $`\binom mj\ge m(m-1)/(j(j-1))`$ and $`j^4/2^j`$ is bounded. Choose one pairing discarding at most $`CM_i/m^2`$ pairs in total.

Whenever any pair remains, every surviving comparison vanishes on **all** triples of the retained pairs. Indeed it must have $`g=0`$ and all retained rows of $B$ vanish. Use (4) with $`\mu`$ supported on the full tight list before discarding pairs. This freezes the other signs, and all surviving comparisons stay zero. The new free bits are those of the retained pairs. Fix discarded bits arbitrarily, respecting the opposite signs. Use one positive representative per retained pair for the next round. This restriction takes place after the previous signs are fixed, so all choices of hyperplanes based on those signs are permitted.

Write $`N_i`$ for the number of free labels after round $i$. When there are fewer than three, stop and put later counts equal to zero. As long as $`m\ge3`$ we have $`N_i\ge m-CM_i/m^2`$ and hence

```math
 (N_i+1)^3\ \ge\ (N_{i-1}+1)^3/8-C' M_i .
```

Indeed $`m+1\ge (N_{i-1}+1)/2`$ and the loss on cubing is at most $`3(m+1)^2 CM_i/m^2`$. For $`N_{i-1}\lt6`$ simply put $`N_i=0`$ and enlarge $`C'`$, using $`M_i\ge1`$. If the restriction reaches the end with $`N_h\ge3`$, even using only positive representatives the rectangle argument gives $`b\ge(2/5)\binom{N_h}3`$. This also works with no rounds and one affine support. Thus $`(N_h+1)^3=O(b)`$ in all cases since $`b\ge1`$. Multiply the recurrence by $`8^i`$ and sum to get (2).

## 5. What this excludes

* A list covering the directions of the edges of $Q$ gives one comparison per direction by evaluating the price on it. For each vertex, the cone of differences to other points is generated by its incident edges. Thus the signs determine the maximizing face, including all ties. The same conclusion holds for a sum of images of polytopes using the union of the lists from the summands. Maximization separates in the sum. For a permutahedron, the order comparisons on the coordinates suffice by rearrangement.
* If the earlier support values are affine on a part, all comparisons of affine combinations of the readings and those values are hyperplanes on that part. In particular (2) tests layered maxima including signed linear reuse. Arbitrarily many different comparisons may be used in different parts of one round. This is a price-space condition, with no representation of the joint row factors required.
* The [earlier successive restrictions](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md#successive-levels) at `a15027aa27475cf4b7aa00504922400ba2805579` impose tests with larger variable subsets. Here the moving support has exactly three outsiders at every step. [GLUE](../om-glue/simplex.md#triple-masks-with-extra-labels) at `0b7b03bba379b7e3130f2d892a0ab4c81aab90ad` allows arbitrary redesign but uses extra banks and gives an alternative involving new vertices. No bound on new vertices was needed above. [KERNEL](../om-kernel/triples.md) had fixed singles across complementary masks and a common optimum as hypothesis for its rectangle charge. Here every price can use all pair readings. The common optimum follows from a condition on how the **same** body changes across mixtures.

An arbitrary projected lift with few inequalities need not supply a short list of directions or a shallow subdivision. Charging such a lift from (1) or (2) is the missing implication. Counting the cubic list of pure triples alone gives no such charge. These tests make no assertion for the full mixture question after free redesign.
