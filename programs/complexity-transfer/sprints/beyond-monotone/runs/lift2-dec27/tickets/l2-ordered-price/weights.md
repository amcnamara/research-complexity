# Reweighting the two supplied lists independently

**Stronger candidate for the same experiment.** A different construction removes the score-approximation assumption in [the first result](decision.md). Even a strict separation of arbitrarily small advantage suffices to trigger the obstruction. The restriction still concerns the **choice of decision**. In particular, a freely chosen raw decision may evade it.

Use [the same graph, promise, size and ordered-law definitions](decision.md#assumptions-and-conclusion). Assume $`s=\lfloor P^b\rfloor`$, $`b\gt3`$ fixed, $`\eta_s\ge1/M`$, $M$ a power of two with $`2^{16}\le M\le2P`$. Write

```math
B=2^{\lfloor\log_2(P/8)\rfloor},\quad
n=M^2,\quad D=64n,\quad T=BD,\quad
\epsilon=1/(65536M).
```

There are two lists of $`O(T)`$ monotone tests of individual size at most $`s+O(P^2)`$. Their uniform means $p,q$ satisfy

```math
p(x)-q(x)\ge \epsilon/4,\qquad p(y)-q(y)\le-\epsilon/4
\quad(x\in U,\ y\in V). \qquad (8)
```

Use any convex weights on the first list, including zeros and repetitions, giving $p'$. The second list can also be reweighted, independently, giving $q'$. Assume only that on the calibration inputs specified below every positive has **strictly greater** $p'$ than every negative. This holds in particular if

* $`p'-q'`$ strictly separates the full closures at any threshold, since the entire second vector is constant on the calibration inputs, or
* a correct method chooses its leaf using only the second vector and at that leaf answers by a nondecreasing Boolean function of $p'$, since every calibration input then reaches the same leaf.

Subject to this assumption the following claims hold simultaneously for all such choices.

1. Keeping the positively weighted first-list tests as raw outputs needs $`\Omega_b(PM^2s)`$ gates even with unrestricted joint redesign. In particular at least $`\Omega_b(PM^2)`$ distinct first-list tests must be retained. Output values need only match on legal inputs.
2. Even discarding the raw outputs, take any decisions $`d_j(p')`$ nondecreasing in $p'$ with arbitrary thresholds, constants and ties. The adjacent requirements of [the first result](decision.md#why-changing-just-the-tests-fails) force one ordered test costing $`\Omega_b(PM^2s)`$. The split tests can use all raw inputs. Alternatively, for polynomially many ordered leaves, if the pivot answers are nonincreasing with leaf index, even producing just a correct leaf ordered on the paired data copies costs this much. The pivot below depends on the weights. This includes ordinary binning and adaptive search with ordered branch tests. Each cost is a lower bound on the **whole physical DAG**. The two costs need not be added.
3. If the leaf index uses **only the second vector**, even arbitrary pivot order and arbitrary processing of that vector are allowed for $O(P)$ leaves. No approximation or positive lower bound on the reweighted margin is required.

This rules out a uniform improvement by selecting and reweighting from these supplied lists, including when their signed gap may shrink. It does not extend to moving tests between lists, using new tests to define a different first score, or keeping the signed gap by some other representation.

## Middle inputs that constrain the weights

Use the legal paired words and omitted-port weight $h$ of [the packing construction](packing.md#the-two-legal-copies), with the above $B$ and extra fields for the following choices. Reuse the same $B$ positions for block membership or block signs according to the mode. A further bit allows flipping a calibration pattern while retaining the pairing. The pairs can encode $`B+O_b(\log^3 P)`$ bits. All are on the same middle layer. Use $F$ from [the cofactor argument](decision.md#putting-the-hard-score-inside-a-full-witness), equal there to one on all positives and zero on all negatives.

There are $T$ middle slots on each side. In calibration mode use a balanced zero-one vector of length $T$, specified below with a pairing of opposite bits. Put it on the first side, except that a cyclic interval of $`\epsilon T/2`$ pairs is replaced by $F$ on both entries of each pair. The start can be any pair. These lengths are integers by the choice of $M$. The second vector is always the same fixed half ones. Thus the first uniform mean is $`1/2+\epsilon(F-1/2)`$. Include the complementary orientation of every vector with the same pairing. All choices here are encoded by legal words and both signs occur for each choice.

In data mode use a vector $f$ of length $T$ defined below on **both** sides. Replace a cyclic interval of $`\epsilon T`$ slots by $F$ on the first side, by alternating zeros and ones on the second side. The start can be any slot. In either mode the uniform middle difference is $`\epsilon(F-1/2)`$. Unused encodings can default to first side all $F$ and second side half ones.

Complete the lists as in [equation (6)](decision.md#putting-the-hard-score-inside-a-full-witness), replacing the last **two** quarters on each side by its clipped middle list. Use $128T$ entries in each of the two outside quarters, and $256T$ in the middle half by repetition, for $512T$ per side. Since $`128T\ge512PM^2`$, the sampling failure bound for the two outside lists in the first proof is at most $`4\cdot2^P e^{-4P}`$. This gives (8) by the same outside calculation.

For clarity about implementation, on the middle layer every bit except $z$ has both signs by deletion tests. The control fields can thus be read in ordinary Boolean logic translated to two signs. If a field is invalid, use the default above. The cost of the middle test includes $`O(P^3)`$ for all deletion tests and $F$. Checking a valid pattern of coding pairs uses $O(P)$ more gates. A test at a fixed slot needs only its own bit, partner and pair number for the following patterns. It can check replacement by binary comparison of a cyclic distance. The data table lookup below costs at most $s/2$ by [the individual construction](packing.md#individual-prices-and-a-simultaneous-lower-bound). All other field computations have size polynomial in $`\log P`$ or at most $`O(P^2)`$ as detailed below. Hence the middle tests fit $s$ for large orders. The outside tests use at most $`s+O(P^2)`$. For a fixed data slot use the lookup predicate or its opposite according to the sign and row, reading the table only at that fixed column. On middle words with invalid pairs the default preserves (8). On other layers the clipping guarantees correctness regardless of the internal gates. This describes positive tests on the entire raw cube with no free complements.

## A consequence of strict separation alone

Write $`p'=c+\lambda A`$ on the middle layer, where $c$ comes from the outside quarters and $`\lambda`$ is total weight on the middle slots. We must have $`\lambda\gt0`$ since both signs occur on calibration inputs. Normalize their weights to $`\alpha_i`$ of sum one, combining repetitions. Then $A$ is their weighted answer. For any balanced calibration pattern $g$, compare a negative with this pattern to a positive with the complementary orientation, using the same replacement interval $I$. Use the explicit flip bit, so the same pairs carry the same numbers. The former has value $`\sum_{i\notin I}\alpha_i g_i`$ for $A$, and the latter has one minus this value. Interchanging orientations and averaging over the interval starts gives

```math
\left|\sum_i\alpha_i g_i-\frac12\right|
\le\frac{\epsilon}{2(1-\epsilon)}\le\epsilon. \qquad (9)
```

No uniform lower bound on the surviving margin is used.

Index the $T$ slots by $B$ blocks of $D$ positions each. Put $`a_l=\sum_j\alpha_{lj}`$ and $`e_{lj}=\alpha_{lj}-a_l/D`$. Use the following three kinds of calibration.

* **Blocks.** Choose any half of the blocks and mark all their positions. Pair blocks of opposite signs by their order in their respective lists, matching equal positions. The $B$ membership bits and prefix counts suffice to check balance and find a slot's pair number. This uses at most $`O(P^2)`$ binary gates. Applying (9) to the heaviest half gives $`\sum_l|a_l-1/B|\le4\epsilon`$. Indeed the upper half of a zero-sum list has sum at least half its positive mass, either by averaging the positive entries or by averaging the negative entries in the lower half.
* **Prefixes.** Each block has two equal halves called data and offset positions. Choose the first $t$ offset positions in each block, and on the data positions put the complement of this prefix rotated by a common cyclic shift. Pair by the rotation. Apply (9) and average over shifts. The total mass of data positions differs from $1/2$ by at most $`\epsilon`$ by the case $t=0$. Thus the mass of the offset prefix differs from $`t/D`$ by at most $`2\epsilon`$, for **every** $`0\le t\le D/2`$.
* **Within blocks.** Regard the position labels as binary strings. Pair $j$ with $`j\oplus u`$ for a common nonzero mask $u$. Index the pairs by deleting the first nonzero bit position of $u$ from the endpoint having zero there. Assign opposite signs in each pair by a common seed described next, and allow a separate overall sign per block. Use the positive sign as one. The pair number is the block label followed by the shortened index. The seed specifies a polynomial over the two-element field in the shortened index bits, with one bit for every squarefree monomial of degree at most three including the constant. Use the polynomial value as the sign bit. This costs $`O(\log^3 P)`$ bits and polynomial size in $`\log P`$ to evaluate. With uniform seed, any four or fewer distinct indices have independent fair signs. To isolate one of them multiply one affine literal per other index on a coordinate distinguishing them. This polynomial is in the allowed span and realizes the corresponding unit vector of evaluations.

For fixed mask and seed, write $`S_l`$ for the sum over pairs of their weight differences times the common pair signs in block $l$. Choosing block orientations separately in (9) yields $`\sum_l |S_l|\le2\epsilon`$. If the vector of pair differences in that block is $v_l$, four-wise independence gives second moment $`\|v_l\|_2^2`$ and fourth moment at most $`3\|v_l\|_2^4`$ by expansion. Hölder's inequality gives $`\mathbb E|S_l|\ge\|v_l\|_2/\sqrt3`$, also valid for zero vectors. Consequently, for each nonzero $u$,

```math
\sum_l \|e_l-e_l(\cdot\oplus u)\|_2\le2\sqrt6\,\epsilon .
```

The left side for zero mask is zero. Averaging all masks sends each shifted vector to zero since the block is centered. The triangle inequality gives

```math
\sum_l\|e_l\|_2\le 2\sqrt6\,\epsilon. \qquad (10)
```

The same seed across blocks suffices since the signs outside the sums can be chosen separately. No data table needs to be read at a variable column.

## Forcing a single comparison after reweighting

Use the [code and address tables of (2)](packing.md#packing-many-tables), now with $B$ as above. Use $32$ indicators per column, at thresholds one through $32$ for symbols zero through $31$. The last indicator is zero before a flip. For block $l$, column $j$, threshold $u$, the data bit in $f$ is

```math
\frac{1+\sigma_l W_{aj}(2[c_{lj}\ge u]-1)}{2}.
```

Use the first $t$ positions as ones in every offset half. The uniform mean of $f$ is

```math
H=\tfrac12(A_c+t/(32n)),\qquad
A_c=\tfrac12+\frac{\sum_{l,j}\sigma_l W_{aj}(2c_{lj}-32)}{64Bn}. \qquad (11)
```

For the same data word before replacement the weighted mean differs from $H$ by at most

```math
6\epsilon + L(a),\qquad
L(a)=\frac12\sum_l\left|\sum_j W_{aj}
 \sum_u e_{l,ju}(2[c_{lj}\ge u]-1)\right|. \qquad (12)
```

Indeed changing the block masses in the data part costs at most $`2\epsilon`$. The constant half of the deviations there costs at most $`\epsilon/2`$ by the data mass estimate. The prefix costs at most $`2\epsilon`$. The remaining error is bounded by the displayed expression uniformly in all signs and prefix lengths. Average over the common row $a$. By orthogonality, Cauchy-Schwarz and (10),

```math
\mathbb E_a L(a)\le \tfrac{\sqrt{32}}2\sum_l\|e_l\|_2
\le\sqrt{192}\,\epsilon\lt14\epsilon. \qquad (13)
```

Crucially, (13) is an average row bound. We check that large row errors cannot hide the table differences. For two distinct tables with **independently chosen successful weights**, take an address where their codewords differ. Choose the block signs at each row to maximize the difference $`A_c-A_{c'}`$. By (2) its average over rows is greater than $`1/(32M)`$. There is therefore a common row where

```math
(A_c-A_{c'})/4-L(a)-L'(a)\gt 1/(128M)-28\epsilon.
```

Round $`t/(32n)`$ to one minus the midpoint of those two $A$ values, to the nearest available grid point. The two means in (11) straddle $1/2$ with distances at least $`(A_c-A_{c'})/4-1/(128n)`$. Choose one start for the data replacement interval for which the sum of the two replaced masses is at most $`2\epsilon`$, by averaging. Each weighted answer changes by at most this much, on either legal copy. Thus for this **same word** the first normalized answer lies above $1/2$ on the lower copy, and the second lies below $1/2$ on the upper copy. Indeed the remaining clearance exceeds

```math
1/(128M)-36\epsilon-1/(128n)\gt0 . \qquad (14)
```

For each single table both extremes exist as well. Use a row with $`L(a)\le14\epsilon`$, choose signs for $`A_c\le1/2`$ and $t=0$, or their opposites and $`t=32n`$, and use a start of mass at most $`\epsilon`$.

Take the pivot $`c+\lambda/2`$ for each candidate's first score, where here $c$ denotes the constant outside contribution. The [adjacent and ordered leaf arguments](decision.md#why-changing-just-the-tests-fails) use only the two strict inequalities at this pivot and the existence of both extremes. They force a partial output on the lower copies equal to one when the lower answer exceeds the pivot and zero when the upper answer lies below it. The demands are pairwise conflicting **even after choosing the weights and decisions separately for each table**. If every table admitted some cheap method, select one per table. The resulting one-output circuits would have to be distinct on at least $`2^{BnL}`$ requirements, with $L$ the address count from [the lookup bound](packing.md#individual-prices-and-a-simultaneous-lower-bound). This contradicts the same counting bound there.

There is a useful simplification for a leaf computed from just the second vector. Its entire vector on the two data copies is identical because replacement on the second side ignores $z$, and the other second outputs are constant or read only fields shared by the copies. Thus the two leaf indices agree. At a high word, correctness forces the selected decision at the pivot to be zero by the lower copy. At a low word it must be one by the upper copy. Read this pivot bit from the leaf index and complement it. Even if the sequence of pivot bits is arbitrary, a binary selector with this fixed table costs $O(P)$ ordinary gates for $O(P)$ leaves. This establishes claim 3 by the same count. The selector does not need a physical wire for the first score. It does require the index, or enough branch wires to recover it at that cost.

If retaining the raw first outputs instead, compare their weighted sum directly to the pivot. This suffices on the lower copies by their monotonicity. There are only $`O(T)`$ slots, so even free real weights have an additional description costing $`O(T^2\log T)=o(BnL)`$ by [the affine comparison count](packing.md#two-consequences-for-discretization). Counting the union of the methods still gives some table defeating **all** of them. Since the retained tests can always be implemented separately at $`O(s)`$ each, this also proves the number of distinct tests. Uniform weights and the usual binned construction at (8) give the matching order of cost, with $`4/\epsilon`$ bins.

In contrast, deleting the entire encoded middle mechanism and using $F$ against a constant half there preserves separation while changing the menu. The obstruction does not constrain that choice. The hard data on the paired slice are avoidable by a raw decision there. Neither the full-promise scalar cost after arbitrary redesign nor the cheapest witness attaining the original game value is bounded below by this argument.
