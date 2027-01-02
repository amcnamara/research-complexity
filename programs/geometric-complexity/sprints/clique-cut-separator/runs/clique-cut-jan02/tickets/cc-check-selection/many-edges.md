# Full completeness with local fields and global affine readings

**Second claim confirmed.** Fix $`0\lt\delta\le1`$ and take $`l=\lfloor r^{\delta/27}\rfloor`$. Let $k$ denote the maximum number of affine readings per block here, so $`k\le l^{1/4}`$. The lower bound is $`s\ge\exp(\Omega_\delta(\sqrt l))`$ for the exact model of the question. The following checks the reduction to [the price estimates](readings.md) and [the common columns](columns.md), at the [pinned revision](https://github.com/amcnamara/research-complexity/tree/444d1c3faa4b2356e69dde18490cc2284ad648cb/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-selected).

## Why a selected measure suffices

Use the old masks on $`3l`$ labels. We need prescribed statistics of an entire old measure, even though the assignment only promises that **one** representation works at any particular input. The following check of `states.md` handles arbitrary statistics and rare atoms.

Let $`p=2^t\in[l^3,2l^3)`$, $`b=2^u\in[l^6,2l^6)`$ and $`L=p^2b`$. Use two binary strings $U,V$ of length $`2t+u`$. Define $E$ on measures by copying each old atom with its full weight at each of the $`L^2`$ states. Use the old labels with indicators $`x_i`$. For each new bit use two labels with exactly one present. Include all nonzero parities on each side. For each nonsingleton parity include the product of the parities of its lowest set bit and the rest on that side. Include $`x_i P_f(U)`$ for each old label and nonzero parity $`P_f`$ of the first string. There are $`O(lL)=O(l^{13})`$ variable labels. Add fixed present labels up to size $r$ and fixed absent ones up to $`3r`$. This fits since $`r\ge l^{27}`$.

Pairs determine masses of singletons and expectations of squares of affine discrepancies. Therefore fixed labels, exactly-one equations and the old size persist almost surely under any competing realization. For a product label $`d=ab`$, zero expectations of $`d(1-a),d(1-b)`$ and equality of the masses of $d$ and $`ab`$ force the identity. The square of the affine discrepancy for each recursive parity then forces all listed parities. Write $`\chi_f=1-2P_f`$, including the constant character. The state indicators are linear combinations of $`\chi_f(U)\chi_g(V)`$, by the finite character identity

```math
\mathbf1[(U,V)=(u_0,v_0)]
=L^{-2}\sum_{f,g}\chi_f(U+u_0)\chi_g(V+v_0).
```

Each nonmatching coordinate pairs equal and opposite terms. The expectations of these products and of their multiples by any $`x_i`$ are known because $`x_i\chi_f(U)`$ is linear in labels. Thus a law assigning a single old mask to each occupied state is **unique** from its pairs. Every conditional old singleton is then zero or one, and all new labels have been determined as well. This uses the ordinary [Fourier basis on the binary cube, de Wolf, Section 2.2](https://toc.cs.uchicago.edu/articles/gs001/gs001.pdf#page=2).

For any nonnegative integer input measure to $E$, first thin it preserving the constant, old singleton and old pair sums, altogether $`d_0=O(l^2)`$ binary features. If the support size $s_0$ exceeds $`8d_0\log_2(4d_0)`$, then $`2^{s_0}\gt(s_0+1)^{d_0}`$. Two subsets collide in all sums. Their nonzero signed difference has both signs by the constant feature. Move in **both** directions by maximal integral steps until a weight vanishes. The original is a convex combination of the two endpoints. Iterating keeps the full measure in the average with each component supported on at most $p$ atoms. Compare [Shmonin, Theorem 5.2](https://www.epfl.ch/labs/disopt/wp-content/uploads/2018/09/Shmonin2007.pdf#page=61) and the integer-hull vertex argument in [Berndt, Jansen and Klein, Sections 3–4](https://arxiv.org/pdf/2006.10847#page=4). Preserving a single sparse solution would not justify the required average.

Assign the atoms of a thinned component distinct $t$-bit colors $`a_A`$. For each of the $b$ binary polynomials $c$ of degree below $u$, use the injection $`J_c(a)=(a,ca)`$ with ordinary binary polynomial multiplication, zero-padded to the stated length. Distinct images intersect only at zero by cancellation of nonzero polynomials. The transpose $`\pi_c`$ is onto. For one uniform color offset $z$, at state $`(U,V)`$ put $`p q_A`$ units of the thinned atom $A$ exactly when $`\pi_c(U+V)+z=a_A`$. Each state has at most one atom. Each atom occupies $`L^2/p`$ states. The average over translations restores $`q_A`$ at **every** state for that atom. Averaging thinnings completes the identity on measures. Unequal weights therefore do not require an extra visible weight label.

The placement density for each atom relative to uniform states expands as

```math
p\,\mathbf1[\pi_c(U+V)+z=a_A]
=\sum_a\chi_a(z+a_A)\chi_{J_ca}(U)\chi_{J_ca}(V).
```

At fixed old mask a physical label has at most three possible nonconstant frequencies, all on one side. A change in a pair is possible only between opposite sides carrying the same nonzero frequency in the image of $`J_c`$. Call these edges $`F_c`$. Each label touches at most three choices. At the reference all $`\mathcal F=\bigcup_c F_c`$ depend only on mass and old singletons since only the first side carries old data products. Each reference pair depends on at most two old labels and hence at most one old pair. A nonzero pair coefficient is $`\pm L^2`$, $`\pm L^2/2`$ or $`\pm L^2/4`$, according as the event uses no parity, one or two equal parities, or two independent ones. Consequently thinning before placement leaves all reference pairs unchanged.

## Location and spacing on the integer grid

Use the five-label groups and $`B=2^{l^4}`$ of [the old comparison](columns.md). A label is active there if it belongs to one of the groups, fillers included. Let $G$ consist of physical pairs reading an old pair of distinct active labels with nonzero coefficient. They include every possible reference change between the signed tests, columns and repairs. They are disjoint from $`\mathcal F`$.

The following arithmetic checks the buffers in `band.md`. Let $Z$ list once each universally tight old pattern on active labels using at most four groups, completed to size $l$ with inactive fillers. There are enough of these since $`3l-5m\ge l`$. For $`e\in G`$ let $`z_e=4Y_e(E(Z))/L^2`$. These are positive integers. To realize both prescribed active indicators one can use two markers, a marker and a literal, opposite literals, or two different variables' literals with one opposite adjoined. A lone literal can use a fresh marker. For absences and fillers use a fresh marker if needed. This covers all four prescriptions on two distinct labels, including complemented product labels since the necessary nonzero parity bits can be one simultaneously.

For fixed local types these integers are polynomials in $m$ of degree at most four with denominators dividing 24, by choosing the unspecified groups. At $`m=4`$ the value lies between one and $`4\cdot2^{20}`$, since there are 20 active labels. Put $`g=23`$, $`R=2^g-1`$, and take the largest $`m\le l/4`$ congruent to four modulo $`24R`$. This loses only a constant in the asymptotics. Multiplying the polynomial by 24 before comparing values shows $`R\nmid z_e`$ for every type.

Let $D$ be the determinant product in [columns.md](columns.md#checking-the-comparisons). With $`h=10(g+10)`$, two subsets of the first $`1+\lceil\log_2D\rceil`$ powers of $`2^h`$ have equal sums modulo $D$. Their positive difference $`D'`$ is nonzero by binary uniqueness. It has bit length $`O(h(1+\log D))=o(l^4)`$. Use

```math
K=D' B^6,\qquad
C=\sum_{j=0}^{\lfloor19l^4/g\rfloor}2^{gj},\qquad
\widehat q=E(Kq+CZ).
```

This one affine map clears denominators for all genuine comparisons, leaving an integer measure before placement. Its common mass has bit length at most $`20l^4+o(l^4)`$, using the old bound $`2^{3l}B^{14}`$ and polynomial size of $Z$ and $L$. All rigid arrays fit $`W=32l^4`$ low bits with a spare top position. The registered width at $r$ exceeds $W$ for large sizes. On a signed point the old cut still has strictly negative loss $`-KL^2`$, since $Z$ is universally tight.

Divide each pair on $G$ by the power of two $`L^2/4`$. The common base gives an integer multiple of $`B^{20}`$. The remainder is

```math
z_e C + D'\sum_{j\in\{6,9,11,12,14,17\}} a_{ej} B^j,\qquad |a_{ej}|\le128.
```

Indeed the constant and orientation trades have exponents zero and 11 before scaling, the column comes with $`4B^6`$, and the repair adds exponents eight, five, zero and three. A pair belongs to at most one group orientation and one cross-group product per sum. The constant trades can overlap. Multiplying by the old-pair coefficient after division costs at most four. In particular the two *integer* repairs avoid placing a varying fractional correction below this range.

Write $`z_e=Rk_0+s_0`$ with $`1\le s_0\lt R`$. The low part of $`z_e C`$ is $`s_0 C-k_0`$ modulo $`2^{g(1+\lfloor19l^4/g\rfloor)}`$. The subtraction changes only $`O(\log l)+g`$ initial digits, since every repeated block has both digits. Within the interval from $`l^4`$ through $`18l^4+2g`$ the remaining changes start at least $h$ positions apart and have absolute coefficients at most 128. The shifted copies of $`D'`$ do not overlap. Each carry or borrow stops within $`9+2g`$ positions, leaving unchanged periodic digits between changed intervals. Thus identical runs have length at most $h$ there. Pick a common one near the lower end and a common zero just above $`18l^4`$ as the spare upper position. Outside this band the fields can be copied unchanged. The truncated integer is odd and affine in the pair value. Its normalized low residues and their distances from one are at least $`2^{-h-2}`$ by the run bound and oddness. This justifies [the carry construction](readings.md#a-single-threshold-for-the-whole-field) with $`a=2^{-h-4}`$.

## One placement for arbitrary overlap

Assume for contradiction $`s\lt\exp(c_0\sqrt l)`$ for a sufficiently small positive constant $`c_0`$. Place the $`O(l^{13})`$ variable physical labels by one random injection. Fixed labels do not create any change, since all physical singletons and the total are preserved. On a given observed graph a matching of $`j=\lfloor l/64\rfloor`$ variable edges has at most $`(C_1l^{26})^j`$ ordered candidate preimages. Reveal the disjoint images successively. Each conditional probability of hitting the graph is at most $`C_2r^{-\delta}`$, since it has at most $`r^{2-\delta}`$ edges and $`j=o(r)`$. Thus failure costs at most $`(C_3/l)^j`$ using $`l^{27}\le r^\delta`$. Union over all blocks is valid even for overlapping stars and leaves a fixed placement where every restricted graph has a vertex cover of size at most $`l/32`$, given by endpoints of a maximal matching.

In each block freeze the old groups used by its cover labels. Each such label uses at most one old indicator. At most three choices of $`F_c`$ per cover label are lost, leaving at least $`b/2`$ possibilities that miss the observed edges. For protected edges of [the moving-edge argument](readings.md#moving-edges) freeze at most $`l/64`$ additional groups. Thus the set $I$ frozen by the block has size at most $`l/16`$, and $`J=[m]\setminus I`$ has linear size. These choices require only the graph, linear reading maps and band locations. They precede the sampled encoding table.

Fix disjoint outside bits $`x_I,y_I`$. No trade in the differences between $Q$, the columns and the repairs changes an old pair involving a frozen group. A physical edge meeting a cover label either has no varying old pair or involves that label's frozen group. Its value is therefore unchanged. The signed reference depends only on the row, with each pair varying with at most one row bit, since the orientation trades have disjoint groups. The table gives identical bits to identical values at that location. Each observed pattern is fixed for this comparison. Positive reference pairs are nonnegative by construction, and each signed pair entry agrees with a genuine column obtained by freezing at most its two contributing old groups. This last check is coordinatewise and suffices for a nonnegative signed array within field range.

## Predictions, witnesses and the final count

All predictions here are affine functions on the old measure space for one fixed block and outside pattern. On the observed and protected edges take the fixed signed bits. On correlation edges use the sampled reference, whose value depends only on common singletons and mass. Everywhere else except the remaining moving edges copy the fixed values. On an unprotected moving edge use the mean bit vector of its comparison value plus the constant sampled deviation when the signed value is constant. When it varies with group $i$, interpolate the two sampled deviations by

```math
Z_e(0)+\lambda_i(q)(Z_e(1)-Z_e(0)),\qquad
\lambda_i(q)=\frac{Y(q)_{f_i}-(H-\Delta)_{f_i}}{B^{11}},
```

where $`f_i`$ joins the marker to the negative literal in that group. Here $`Z_e(0),Z_e(1)`$ denote the two deviations after applying the reading maps. The formulas for [the comparisons](columns.md#checking-the-comparisons) show $`\lambda_i(Q)=x_i`$. On $`P_z`$ it equals the frozen bit on $I$ and is within $`O(B^{-5})`$ of zero on $J$. On either repair it equals the frozen bit on $I$ and differs from $`x_i`$ by $`O(B^{-3})`$ on $J$. A deviation in one direction has magnitude at most $`M_e`$, so the interpolation costs at most $`O(B^{-3})M_e\le aM_e/2`$ for sufficiently large $l$. This comparison is independent of the precision or size of the linear readings.

For a fixed signed row, [the simultaneous price proof](readings.md#directions-and-timing) therefore applies to every column and every repair needed for it. The test for columns uses the modified row with all free bits zero. Fix one table good in every block on $`1-o(1)`$ of all disjoint pairs. The target readings at each such signed point are the actual readings of that **same** binary input. At a comparison, convex averaging of rigid inputs gives the predicted readings, the exact decoded array, and the required affine vector because the average restores the full measure. The averages can differ across blocks. The column predictions and the entire projected column point depend on $z$ and the frozen outside pattern alone. In every pattern with at least one good pair, choose their private lifts once for the full free column list.

The projected identity needed by [the direct lift proof](columns.md#a-direct-witness-instead-of-projection-separation) now holds, including the $k$ readings. Since $`s_j+1\le s\lt B^3`$, the fraction of all disjoint pairs that are good but rejected by some block is bounded above by

```math
3s\left(3/2^{3/2}\right)^{-(m-l/16)}=o(1).
```

A good pair survives all blocks at the same signed common vector. Its private witnesses can coexist, but its cut loss is strictly negative. This contradiction proves the second lower bound. In particular, an injective raw scalar is covered because it enters affinely. Choosing a different polyhedron on the basis of that scalar would break the averaging step. No unrestricted lower bound follows.
