# One common positive across arbitrary orders

**Candidate demand bound.** The physical counts in [the flat test](physical.md) and [the selective test](selective.md) fix the order of observations. A different construction gives an order-independent obstruction to compressing all actually used future terms into a short list of generators. It does not multiply ranks into a gate charge.

Use [exactly (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) with $`M=16P`$, $`P=16v`$, $`m=M+2g`$, $`16\le g\le\ell`$. Fix one admissible augmented matrix before any bank. For **any** polynomial number of predetermined orders and any polynomial menu of linear maps per order and cut, there is one common positive on which each order has at least $P$ cuts with both properties below. The maps can be arbitrary functions of the matrix, mark, order, cut and guessed count and rank. The menu precedes the mask. The usable map and guessed indices may then be chosen freely.

* The real prefix rank is at least $`P/8`$. For every map of rank at least $`P/10`$, the projected **indispensable** future columns have rank $`\Omega(P)`$. These columns are enabled and used in every expression of the mark. This includes the map after quotienting by a whole auxiliary span, whenever its remaining rank is large enough. A map losing only polylogarithmic dimension on the real prefix necessarily qualifies.
* The same observed prefix, including all read permissions, has an opposite extension at the same total count and nullity. The opposite extensions can depend on the cut and scan. Only the positive must work simultaneously.

The construction works at every layer. It even allows $`\exp(o(P))`$ prescribed choices. We give it on both the ordinary side and, on a separate legal matrix, the side using the disabled mask before dualization. Signs in the statement refer to the scan's own membership test. In particular a disabled-side positive becomes an original negative.

## Two parameter choices

Write $`[A\mid v_0]`$ for the tested array. Use height $R$, base mask weight $w$, and base nullity $b$ from the table.

| Scan | $R$ | $w$ | $b$ |
|---|---|---|---|
| Ordinary | $`M+2g`$ | $M$ | $g$ |
| Disabled | $`M+1-2g`$ | $`M-g+1`$ | $`4g`$ |

In both cases $`R-w+b=3g`$. The array has $`2M`$ ordinary columns. The disabled side is realized as in the [marked dual calculation](#marked-duality-and-the-two-physical-counts) below.

## Fix the matrix

Put $`K=2P`$. Make the first $K$ core columns in a fixed $`K-b`$ dimensional coordinate space with matrix $`[I\mid F]`$ there, where $F$ is a fair independent rectangle. Choose all other ordinary columns and the mark independently uniform in the full space. Designate $`27P`$ of the noncore columns as a pool.

The core has no nonempty dependence of weight through $`P/2=K/4`$ except with probability at most $`2^{b-K(1-H_2(1/4))}`$, where $`H_2`$ is binary entropy. Indeed each nonzero choice of the last $b$ coefficients gives a uniform initial word. For short supports meeting a noncore position or the mark the error is at most $`2^{M/4-R}`$. Here there are fewer than $`2^{M/4}`$ supports of size at most $`M/32`$ in $`2M+1`$ positions. Impose the stronger condition that every nonzero functional has weight above $`2P`$ on the pool alone. This costs at most $`2^{R-27P(1-H_2(2/27))}=o(1)`$ since $`27(1-H_2(2/27))\gt16`$, by the same entropy bound. This includes full rank.

In any subset, the part on $k$ core positions has rank at least $`k-b`$. In its quotient the remaining positions are independent uniform columns. The rectangular loss estimate, summed over subsets, costs at most $`4\cdot2^{2M+1-z^2}`$ for $`z=\lceil3\sqrt M\rceil`$. Thus the rank of each subset $I$ is at least $`\min(R,|I|)-b-z`$, strong enough for the required floor. These events have simultaneous probability tending to one.

Take the quotient by the entire core, of dimension $`R-K+b=14P+O(g)`$. Select a uniform binary word $X$ on the pool among those giving the projected mark as their sum. The pool spans the quotient. For a suitable fixed array, except with probability tending to zero over $X$, its support has size at most $`55P/4`$ and is independent in that quotient. To see existence average first over the uniform mark and arrays with a spanning pool. Given the array of ordinary columns the induced word is uniform on all pool words, since all fibers have equal size. The binomial upper tail above $`55P/4`$ vanishes. For any fixed support of size at most $`55P/4`$, before conditioning on spanning, a nontrivial dependence in the quotient costs at most $`2^{55P/4-(R-K+b)}`$. Spanning itself has probability tending to one. Markov's inequality therefore fixes the ordinary columns and mark with the required high fraction and all preceding properties. This use of a random mark is only for existence of a single fixed instance.

## Choose a positive after seeing the bank

For the fixed array, any set of at most $`P/2`$ word positions sees independent fair bits of $X$. Otherwise the affine projection of the uniform fiber would be proper and a nonzero functional on those positions would be constant on it. Extending by zero would give a short nonzero row word of the quotient map on the pool, contradicting the pool support property.

In each order take the cut immediately after each of the $P$-th through $`2P`$-th pool positions. The first $`P/2`$ pool positions have at least $`P/8`$ ones of $X$ except with exponentially small probability. The remaining pool has at least $`25P`$ positions and rank at least $`R-b-z`$. For each prescribed map of rank at least $`P/10`$ their projected rank is at least $`P/10-b-z\ge P/16`$ eventually. Fix $`P/16`$ of those positions independent after projection. At least $`P/64`$ have bit one except with exponentially small probability, again by the short-coordinate law and a fair-binomial tail. A union bound over the actual bank fixes the **same** word for all these tests, also satisfying the support size and independence conditions.

Enable the entire core and extend the support of $X$ to $`w-K+\Delta`$ independent pool columns modulo the core, for $`0\le\Delta\lt g`$. Take successive extensions if all layers are wanted. This is possible since $`55P/4\lt w-K`$ and the final dimension gap is $`3g-\Delta`$. Now the weight is $`w+\Delta`$, nullity $b$, and every representation of the mark uses every one of the original support positions, by uniqueness of the coefficients after quotient. This gives both ranks and the claimed simultaneity.

For the opposite extension remove one of those compulsory future positions. Replace it by a future pool column outside the entire old span. Such a column exists by the strengthened pool support bound since at most $`2P`$ pool positions have been read, so the remaining pool spans the whole space. The rank and count are unchanged. The mark is lost since no representation can use the independent replacement and one old compulsory position is missing. This uses one fixed array even when the alternative extension differs for each cut.

### Marked duality and the two physical counts

In the ordinary version take $`[B\mid t]=[A\mid v_0]`$. For the disabled version take any row basis of $`\ker[A\mid v_0]`$ as $`[B\mid t]`$ with the last coordinate marked. This has height $`2M+1-R=m`$ and interchanges the two short-support conditions. Its rank on an augmented subset $I$ is $`|I|-R+\mathrm{rank}([A\mid v_0]_{\bar I})`$ by projecting the kernel, so the same additive rank loss is allowed. For disabled set $X_0$ and complementary $T$, let $e$ be the membership bit on $`A_{X_0}`$. A witness with final coefficient one is equivalent to a row combination of the original array vanishing on $T$ and one on $t$. Thus the required answer is $`1-e`$. At disabled weight $`w+\Delta`$ and nullity $`b+\delta`$ the original mask satisfies

```math
 |T|=M+g-1-\Delta,\qquad
 |T|-\mathrm{rank}(B_T)=3g-1-\Delta+\delta+e .
```

Here $`\delta=0`$ for the independent extensions above. This lies in the required range for either sign. Swapping AND and OR and both constants on an entire positive circuit preserves the number of physical gates.

The same disabled-side parameter table applies separately to [the flat construction](physical.md#the-scan-and-the-true-demands) and [the selective construction](selective.md#one-matrix-and-two-families-of-signs). Keep $`K=15P`$. Use $b$ permanent zero bottoms and $`g-1`$ optional ones. Replace their spare counts respectively by

```math
             w-b-K-4d-1,\qquad w-b-K-2n-2a-r .
```

Then the total before optional positions is $w$, the rank $`w-b`$, and each construction needs just one extra independent bottom direction for an alternate sign. Since $`R-(w-b)=3g`$, there is room. Coordinate spreading in the second fits since $`9n+2a+r+1\le R-K`$ eventually. The same top and filler estimates apply with ambient height $R$, at least $`14P`$ fillers and $`R-K\le P+3g`$. Probe extensions in the first construction now end at rank $`w-b`$ followed by $b$ zero bottoms. Optional positions give $`\delta=\Delta`$. The guards in the second are interpreted on the tested side, with true layer $w$. The proofs of (5) and (9) then apply unchanged before circuit dualization. This yields a worst case for each orientation separately. It gives no common worst instance against free switching of orientation after seeing the matrix.

### Scope of the rank consequence

If a bank of scans justifies all compulsory future terms from an explicit common span of generators, with arbitrary translations counted by their joint span, it must cover linear rank on linearly many cuts of **every** scan on a single input. Giving the bank arbitrary preselected projections and choosing the successful projection with full knowledge of the mask does not remove this requirement. A rank count alone does not charge distinct wires at different cuts. Fused sums, adaptive changes of order and creating a new direction just when it is needed are different operations.
