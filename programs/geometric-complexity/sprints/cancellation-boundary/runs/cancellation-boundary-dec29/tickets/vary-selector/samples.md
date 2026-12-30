# What it costs to share lists of completed vertices

Write $`q=2^k`$, $`m=n-k\ge2`$, $`M=2^p`$ and $`D=n+\binom n2`$. Use the starting and terminal correlation hulls and all face and projection chains of [the universal construction](windows.md). There is another tradeoff if the addition may be **nonuniform**.

* All coordinate selectors, any $k$, admit one sampled addition with $`O(n^5(p+q))`$ lift inequalities.
* All real linear maps admit the same price for $`m\ge k+8`$. For smaller $m$ a direct sampling bound costs $`O(n^5 q^3(p+1))`$.
* Each works for all the qualifying chains at once after the choice is made. For every additional terminal summand, the unit-error depth test of [windows.md](windows.md#integer-probes) holds with integer radius $`O((m+1)M)`$. For coordinate selectors one can use radius $`6M`$. The sampled additions may decompose.

This argument counts occurrences of actual starting vertices in lists, with an explicit lift that shares their use through variable masses. The first construction in [windows.md](windows.md) instead gives a deterministic printing bound for an external addition. It needs only the directions forced by the surviving generators.

## Shared weights

Use the [three weighted lists from CANCEL](../deep-summand/register.md#every-normal-at-a-counted-price) at `4e4f14dd3e0acd715a1b9fc637402c6cf96549e3`. That argument treats one fixed terminal block using all the completions of three words. Here each group $`V_i`$ is the hull of a list of sampled starting generators, selected in advance. In one block use

```math
\lambda_0=1+M+M^2-s-t,\qquad\lambda_1=1+s,\qquad\lambda_2=1+t,\qquad (s,t)\in P_p ,
```

where $`P_p`$ is the convex hull of $`(j,j^2)`$ for integers $`0\le j\le M`$. Take all sums $`\sum_{i=0}^2\lambda_i v_i`$ with $`v_i\in V_i`$. The three masses are strictly positive and sum to the constant $`3+M+M^2`$. One nonnegative variable per list entry, totals set to these masses, gives exactly this polytope with the folded lift. This is a scaled convex-hull formulation with prescribed masses, related to [Balas's construction as stated by Conforti, Di Summa and Faenza, Theorem 1](https://arxiv.org/pdf/1711.00891#page=1).

Let $F$ be the face of the original target giving the surviving generators after pulling all prices back, and $A$ the composite map. Successive faces are a face, by taking a sufficiently large coefficient on the earlier of two exposed scores on the finite vertex set. If each list hits $F$, all three list optima match at every stage. Thus the block after restriction uses precisely the same masses and the three lists restricted to $F$ and mapped by $A$. No assumption on uniqueness of the maximizing weights is needed. In particular the normalized block meets the target face.

Sum many such blocks. Only one needs to work at each chain. Every other restricted block adds a convex support and preserves the second-difference inequality. The count per block is $`2p+2`$ inequalities plus the list lengths. For $a$ entries in total, its wiring uses $`O(p+Da)`$ terms with doublings available for the large constants. The list data use $`na`$ bits. Global indices cost logarithmic length in the total wiring. A direct support computation takes three maxima of linear forms followed by one polygon support on the two differences from the first maximum and an affine offset. With binary trees this costs $`O(a+p)`$ comparisons using unbatched folds or depth $`O(1+\log a+p/\log(2p))`$ with the polynomial-size [batched folds](../deep-summand/depth.md#attainment-with-signed-binary-gates). The inputs to that polygon depend on other maxima, outside the single-stage planar comparison in [oracles.md](oracles.md#a-sharper-obstruction-for-overlapping-planar-inputs).

## All coordinate selectors

There are at most $`(2^n+1)^{D+1}`$ target faces, since each is the intersection of the target with the affine hull of at most $`D+1`$ of its vertices. Take $`O(qn^3)`$ independent uniform starting words with replacement. With positive probability the list meets every face of density at least $`1/(4q)`$ among words. Indeed the miss probability per face for $s$ trials is at most $`\exp(-s/(4q))`$. Use for example $`s=\lceil4q(1+(D+1)\log_e(2^n+1))\rceil`$.

For every pair of starting bits partition this one list by that pair's pattern and build a block with the three groups $`00,10,01`$, skipping any pair with an empty group. For any admissible chain choose two retained bits. Intersecting $F$ with each prescribed pair of bit values gives a face with at least $`2^{m-2}`$ words, since every terminal word has a surviving representative. All three are hit. At final prices $`6j,-3`$ on those two singles alone their scores are exactly $`0,6j,-3`$. Thus the varying part of the block's support is $`3j^2`$ at each integer $j$ in the tested interval, with only an affine offset. This proves the first bound even when the retained set is unknown at sampling time.

## Arbitrary linear maps

The preceding partition by two input bits need not distinguish fractional terminal images. We use three independently sampled lists per block, with $q$ entries each. The following isolation argument is the extra step.

### A short score exposing any terminal triangle

Any three distinct correlation generators form a face. See [Deza, Laurent and Poljak, 1992, Corollary 2.5](https://pure.uvt.nl/ws/portalfiles/portal/1216097/ConeIII.pdf#page=5) in cut coordinates, also [1993 edition](https://doi.org/10.1007/BF02988300). For the coefficient bound, flip bits to make the first word zero. Group positions according to their pair of entries on the other two words. Pin type $`00`$ to zero and equate entries within each other type by squared disagreement penalties. At least two types among $`10,01,11`$ occur. Call their representatives $`a,b,c`$ when present.

* With all three, penalize $`(c-a-b)^2`$.
* With only the first two, penalize $`ab`$.
* With $c$ and just one other representative $u$, penalize $`u(1-c)`$.

These nonnegative integer penalties vanish exactly on the three words. Negate the sum, expand bit flips, reduce squares and ignore the constant. The price $W$ has coefficient magnitudes at most $`16(m+1)`$ by summing at most $m$ pins or equalities and the final three-variable quadratic. Its support deficit is zero on those vertices and at least one on every other vertex.

### Sampling for a fixed pair of face and map

Fix one representative in $F$ for each of the $`2^m`$ terminal words, using the first in lexicographic order. A uniform starting word is a representative with probability $`1/q`$. Each list has exactly one with probability at least $`1/4`$, since for $`q\gt1`$ this is $`(1-1/q)^{q-1}\ge e^{-1}`$. At $`q=1`$ it is certain. Given exactly one per list, their three images are independent uniform terminal vertices. They are distinct except with probability at most $`3/2^m`$.

Given distinct images, expose their triangle as above. Every other draw, conditional also on the representative positions, is independent of the chosen triple and uniform on nonrepresentatives. Draws off $F$ do not survive. For a fixed other surviving point, fix any convex decomposition of its image in $`C_m`$. The expected mass on the uniform triple is $`3/2^m`$. A deficit less than $`1/2`$ would require mass greater than $`1/2`$ there. Its probability is at most $`6/2^m`$. The union bound over the three lists costs at most $`18q/2^m`$. Hence at $`m\ge k+8`$ the unconditional probability of one representative in each list, distinct images and all other surviving images at deficit at least $`1/2`$, is at least $`1/128`$.

For such a block let $`z_0,z_1,z_2`$ be the three winners. Use the two-coordinate minor probe $`v(j)`$ of [windows.md](windows.md#integer-probes) on $`z_1-z_0,z_2-z_0`$. These columns are independent because three different binary points cannot be collinear. Their entries have magnitude at most one. Use the terminal line

```math
\bigl(8(6M+3)+1\bigr)W+v(j).
```

The two nonzero probe coefficients have magnitude at most $`6M+3`$. Thus each list winner stays fixed by the half-unit margin. The common score from $W$ contributes only a constant times the total mass. The remaining value is affine in $j$ plus $`3|\det H|j^2`$ for the integer minor $H$. This works even when other points project arbitrarily close to some terminal vertices.

### One choice for all real maps

Represent $F$ by a single price and height, and $A$ by its real matrix. At most $`d_0=(D+1)^2`$ real parameters suffice. For each input word record membership in $F$, equality of each terminal singleton coordinate to zero and to one, and whether the image has deficit less than $`1/2`$ at every prescribed triangle score, one test per triangle. Use fixed scores and optima for the terminal triangles. These are signs, including equalities, of at most

```math
N_0=2^n(1+2m+2^{3m})
```

affine forms in the parameters. On $F$, a binary singleton vector forces its entire correlation generator. Thus the signs determine the selected representatives and success of any block.

There are at most $`(1+2N_0)^{d_0}`$ possible sign patterns. To see this, inserting a hyperplane increases the count by at most twice the number of old patterns on that hyperplane. Each sign cell is relatively open convex and either splits, lies inside, or stays on one side. Induction gives $`\sum_{j\le d_0}2^j\binom{N_0}j`$, bounded as stated. Identically zero forms have no effect. Choose $`\lceil128(1+d_0\log_e(1+2N_0))\rceil`$ independent blocks and union bound over admissible patterns. Failure has probability at most $`e^{-1}`$. This proves simultaneous existence including choices after inspection of the addition.

For $`2\le m\lt k+8`$ use single-entry lists. A block hits three representatives with distinct images with probability at least $`3/(8q^3)`$. There are no other samples to isolate. Replace the factor $`128`$ in the block count by $`8q^3/3`$. These existence bounds use paid random words during selection and no random bits in evaluation. They give no efficient certificate that a particular draw works for every map.

## Which lower prices apply?

A list of starting vertices meeting every qualifying face must realize all patterns on **each** set of $k$ discarded bits. Every prescription can actually be forced by a signed singleton score on those bits. Thus at least $`2^k`$ words are necessary. For $`k\ge2`$, fix $`k-2`$ positions. Within each of the $`2^{k-2}`$ classes all remaining columns of the list must be distinct even modulo complement, since each pair realizes all four patterns. If there are $s$ rows in that class, $`2^{s-1}\ge n-k+2`$. This gives

```math
2^{k-2}(1+\lceil\log_2(n-k+2)\rceil)
```

rows overall, the elementary [covering-array argument related to Roux's bound](https://arxiv.org/pdf/1111.0587#page=7). The arbitrary list of one completion per terminal word used in [the density argument](windows.md) need not be forceable. The pricing test here uses only faces that really occur.

For fixed polyhedral readouts inside the target, one of which meets every tested fixing face with index allowed to vary, the convex hull of their union projects onto $`C_k`$ on any one discarded set. Containment gives one inclusion and the $`2^k`$ prescriptions give every required vertex. The usual scaled lift for this hull costs at most $`\sum_i(b_i+1)`$ inequalities, where each $`b_i`$ is a lift size. At zero mass the output recession direction is zero by boundedness. Hence the sum is at least $`(3/2)^k`$ by [Kaibel and Weltge](https://arxiv.org/pdf/1307.3543v6#page=3). For arbitrary signed outputs, even overshoots and unit error, see [contacts.md](contacts.md). None of these list bounds charges an addition that merely retains some deep response without agreeing with the target support.

## Matching control

Take a perfect matching product of $n$ disjoint four-cycles. Each has two matchings, so one segment per cycle gives the entire hull with $`2n`$ inequalities. A face fixes some of those choices. For a coordinate selector retaining $`n-k`$ free choices, use $`k+1`$ predetermined disjoint pairs of cycles when $`n\ge2(k+1)`$. Some pair survives. Put the polygon $`P_p`$ on the two matching differences of each pair. Every intermediate score annihilates both differences of the surviving pair since all terminal choices remain. Prices on an edge used only by the second matching of each cycle give the same $`6j,-3`$ line. At most $k$ pairs could all be hit by deleting one endpoint from each, for this pair-based test. For smaller $n$ use all pairs.

Even for arbitrary linear images retaining dimension at least two, some two free cycle differences project independently. With all pairs present the real line test works by solving the two independent price constraints. An unpriced real map gives no uniform integer radius this way. Both lifts for the matching identity after the common addition are small, and removing it restores the interval description. The test concerns supplied supports. It cannot establish a price for every redesign.

Run `python3 -B samples.py` here. [The checks](samples.py) expose all 5580 triples through five bits with integer margin, test fractional interference in 4096 seeded draws with 297 successes, and check 4017 retained sets on the matching product. The probability and projection proofs are human arguments.
