# A common encoding forces exponential cost above the edge dimension

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · candidate for a restricted method. Work with the [registered binary promise](../../../../MODEL.md#the-registered-test), $k=3r$, $`d=\binom k2`$, field width $w=dJ$. The same nonnegative array has many encodings. We use that freedom to fix **one actual binary corner** from which changes preserving the decoded entries can offset the price of arbitrary carries on a remaining block.

**Claim.** There are absolute constants $`c,\eta\gt0`$ such that the following holds for all sufficiently large $r$. Take any real affine observation of the bits of rank at most $a$ with

```math
                      a^2\log^3 k \le c w .                         \qquad (1)
```

Any polyhedral acceptance test on this observation separating the two promises needs $`s+1\ge 2^{\eta r}`$ for its number $s$ of inequalities in an arbitrary lift. This also holds for **any** lift of the intersection of the inverse image with the cube. In fact it suffices that each forbidden corner be strictly separated from that lifted set by some valid affine inequality whose bit normal belongs to one fixed subspace of dimension $a$.

Here $`w=\Theta(k^7)`$, so the obstruction includes ranks up to a constant times $`k^{7/2}/\log^{3/2} k`$. The [unsigned proof](digits.md) has a stronger explicit base at the minimum possible rank and does not require duplicates. This proof uses both fields. It still allows a polynomial separator whose necessary normals span more directions. A bound on the number of inequalities of a general lift does not force (1).

## A background tight for the whole table

Take $r$ pairs of labels and $r$ neutral labels. Each row $S$ chooses one label of each pair and no neutrals. Its unnormalized loss $`\ell_S`$ on an $r$-clique indicator $`v_A`$ is $`g(|A\cap S|)`$ with $g(j)=(j-1)(j-2)/2$. Tight masks hit once or twice.

For each edge take an $r$-mask containing that edge and a whole pair. Use the pair of one endpoint if possible, otherwise any pair, and complete by neutrals. This works for $`r\ge4`$. Each mask is tight for **every** row. Sum these $d$ masks to get the pair vector $C$. We have $`1\le C_e\le d`$ on every edge. Choose

```math
 b=\lceil\log_2(d+1)\rceil,\quad L=100r,\quad
 t=b+\lceil\log_2(4(d+4)L)\rceil,\quad T=2^{t-b}.
```

Use disjoint blocks of $t+1$ consecutive bits in each field, identical offsets across edges. In each block encode $C$ in local units. Set unused bits to zero. The resulting background $Z$ is a positive sum of scaled copies of $C$. All its encodings are required and all rows are tight there.

## Exact changes in a block

Take a linear map $P$ of rank at most $a$ spanning the required bit normals by its rows. Thus every relevant affine reading has linear part $fP$ for a linear functional $f$ on the image. Suppress the block and edge subscripts. Call the columns of $P$ on the positive and negative fields $`P_h,Q_h`$. For each $`b\le h\lt t`$ use the two vectors

```math
                  E_h=P_h+Q_h,\qquad
                  D_h=P_{h+1}+Q_h-P_h .
```

Each is a difference of two equivalent encodings of $`u=C_e`$. For $`E_h`$ use $(u,0)$ and $`(u+2^h,2^h)`$. For $`D_h`$ use $`(2^h,2^h-u)`$ and $`(2^{h+1},2^{h+1}-u)`$. The latter comparison adds exactly the bit $h$ to the second field since $`0\lt u\lt 2^h`$. Neither reaches outside the block.

Write $`\mathcal V_i`$ for all these vectors in block $i$, with multiplicities, and define

```math
                   w_i(f)=\sum_{v\in\mathcal V_i}|f(v)|.
```

On an active block start at $`(C_e,0)`$ on each edge. Add arbitrary unsigned positive-field digits at levels $`b,\ldots,t-1`$ decoding to $Y$ in units of level $b$. Let $F$ be the edge functional with coefficients $`f(P_t)`$. The observed change under $f$ is

```math
                       F(Y)/T+\xi,\qquad |\xi|\le w_i(f).             \qquad (2)
```

Indeed $`x_h=f(P_h)-2^{h-t}f(P_t)`$ has $`x_t=0`$ and $`x_{h+1}-2x_h=f(D_h)-f(E_h)`$. Sum $`2|x_h|\le |x_{h+1}|+|f(D_h)|+|f(E_h)|`$ to bound the sum of absolute digit errors. This controls every binary expansion at once. The top digit itself realizes the reference price exactly.

## One fixed encoding for every functional

We prove the following finite selection fact. With $`O(a^2\log^2 k)`$ blocks there is one active block $i$ and a choice of a **single encoding** of $C$ in every other block such that, for every $f$, changing only those other encodings can decrease the reading by at least $`2w_i(f)`$. The changes can depend on $f$. The starting bits and the active block cannot.

Assume $`a\ge1`$. In a block a choice consists of a level $h$, a type $E$ or $D$, and an orientation. There are $`q=4(t-b)=O(\log k)`$ choices. Use the corresponding starting endpoint on every edge. We may switch to the other endpoint independently on any subset of edges. For orientation $`\sigma=\pm1`$ the available discount is

```math
           B_{j,h,\mathrm{type},\sigma}(f)=
                \sum_e\max(0,\sigma f(v_{j,h,\mathrm{type},e})).
```

Orient endpoints so the starting value minus the other one is $`\sigma f(v)`$. The sum of the $q$ discounts in block $j$ is $`w_j(f)`$.

**Extract groups.** Start with $aM+1$ blocks where $`M=\lceil K a\log^2 k\rceil`$ for a sufficiently large absolute $K$. Repeat the following $M$ times. Among all vectors of the form $`\sum_{v\in\mathcal V_j}\pm v`$ for a single remaining block $j$, take a maximum-volume basis of their span. Use Euclidean volume in that span. Remove into one group all blocks represented in the basis, at most $a$ of them. If the span is zero, any remaining block can be active with zero weight for all $f$, and we are done.

Choose a remaining block $i$ after the last round. For any $f$ the signed sum in that block attaining $`w_i(f)`$ has coefficients of magnitude at most one in **each** extracted basis. Replacing a basis vector would otherwise increase volume. Hence in every group

```math
 w_i(f)\le a\max_{j\ \mathrm{in\ group}} w_j(f)
          \le aq\max_{j,\ \mathrm{choice\ in\ group}} B_{j,\mathrm{choice}}(f).
```

The signed sums are only for this comparison. They need not be legal physical switches.

**Fix the starting corners.** Independently sample one uniform choice per removed block. For fixed $f$ designate a maximizing block and choice in every group, with fixed tie breaking. The number of groups receiving their designated choice has distribution $`\mathrm{Bin}(M,1/q)`$. The probability of fewer than $M/(2q)$ is at most $`\exp(-M/(8q))`$ by the binomial lower tail.

Only $`\exp(O(a\log k))`$ different lists of designated choices can arise. First subdivide the space of functionals by the signs of all $f(v)$, including equality. In each cell the discounts are linear. Subdivide again by all pairwise comparisons within groups. Each stage uses polynomially many hyperplanes since (1) implies $`a\le k^4`$ eventually and the signed sums are absent from this count. For $H$ hyperplanes in dimension at most $a$, the number of all sign patterns including zeros is at most $`(H+1)^{2a}`$. Choose an independent subset of at most $a$ vanishing forms to specify the common flat. Count open regions of the other hyperplanes on it by the [usual insertion argument](views.md#many-observations-of-smaller-rank). Each factor is bounded by $`\sum_{j=0}^a\binom Hj\le(H+1)^a`$.

Choose $K$ large enough. The union bound leaves an encoding simultaneously good for every list, with $`M/(2q)\ge2aq`$. Indeed $`q=O(\log k)`$ and the hyperplane count has a fixed polynomial exponent for every fixed $K$ and sufficiently large $k$. The designated discounts on distinct groups now sum to at least $`2w_i(f)`$ for every $f$. Unused blocks may keep the canonical encoding. The total bit cost per field is $`(aM+1)(t+1)=O(a^2\log^3 k)`$, as required. This probabilistic argument proves existence with no error on any reading. It is not a uniform construction of a separator.

## Force a table from one background

Use the chosen encoding off the active block, and the canonical one there. Call this bit string $z$. Fix the required columns $z$ and $`z_A`$, where $`z_A`$ additionally sets the active top digit on the edges of $A$. They encode the genuine background and its sums with scaled pure masks. Fix their lifts once for all rows.

For a given row $S$ choose a maximum-volume basis among the augmented tight vectors $`(1,v_A)`$. Use one copy of each corresponding mask. Add two further tight masks as follows. Take a disjoint $r$-mask $D$, two labels $`f_1,f_2`$ in it and two $`u_1,u_2`$ in $S$. Use the swaps $`f_j\to u_j`$ with subscripts denoting application. Set

```math
           \Delta=v_D-v_{D_1}-v_{D_2}+v_{D_{12}} .
```

Include $`D_{12}`$ and a one-hit mask containing both $`f_1,f_2`$ in the two extra copies. Let $V$ be the total pair vector of the list and $`m\le d+3`$ its length. Then $`\ell_S(\Delta)=1`$, and the two positive edges of $`\Delta`$ are covered by the extra masks. Consequently $`Y=LV-\Delta`$ is integral with $`0\le Y_e\lt T`$. Add these digits to $z$ as in (2). This is a forbidden corner. Its loss on $S$ is minus one in the active units. All the other blocks remain tight.

Choose a valid affine inequality strictly separating this corner, oriented nonnegative on the accepted set. For an observed polyhedron this follows by strict separation and pullback. Denote its reading at $z$ by $`\alpha`$ and its linear part by $fP$. We have $`\alpha\ge2w_i(f)`$ because every allowed change of the other encodings at $z$ is still required. Write $`s_A=\alpha+F(v_A)`$ for the readings at the columns. All are nonnegative. Strict violation and (2) give

```math
 0\gt\alpha+\frac{LF(V)-F(\Delta)}{T}+\xi
 \quad\Longrightarrow\quad
       (T/2-mL)\alpha+L\sum_{A\ \mathrm{in\ list}}s_A\lt F(\Delta).
                                                                    \qquad (3)
```

Normalize by the maximum reading on $z$, the tight columns and the disjoint columns. It is positive since the right side of (3) is positive and is a signed sum of four such readings. After normalization $`F(\Delta)\le2`$, and $`T/2-mL\ge L`$. Thus $`\alpha`$ and the sum over the list are each below $2/L$. Every augmented tight vector is a combination of the chosen basis with coefficients bounded in absolute value by one. Hence **every** tight reading is below $2/L$.

Two disjoint masks differing by one swap have readings within $12/L$ of one another. Take two further common labels and swap them for two distinct labels of $S$. On the three independent swap bits the reading is quadratic, so its third mixed difference vanishes. Besides the original neighboring masks the six terms are tight. Any two disjoint masks are connected by at most $r$ such steps, and the maximum reading one must occur at a disjoint mask. We have therefore forced

```math
 1-12r/L\le s_A\le1 \quad (|A\cap S|=0),\qquad
 0\le s_A\lt2/L \quad (|A\cap S|=1).                                  \qquad (4)
```

No coefficient magnitude bound on the original observation or lift was used.

## Price of the common columns

By Farkas' lemma, valid readings on the common lifted columns are sums of $s$ nonnegative products from physical inequalities plus a nonnegative constant per row. Equations vanish. This also works for unbounded fibers. For a test in the observed coordinates use the same argument there on the observed columns. Thus the nonnegative rank of this table is at most $s+1$.

Take $`n'=4l-1\le r`$ as large as possible. Index the rows by $l$-subsets of the first $n'$ pairs, picking the first label there on the subset and the second elsewhere. Index columns by $l$-subsets, taking their first labels and padding to size $r$ with neutrals. Hits are exactly the intersection sizes.

Apply [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, equation (5)](https://arxiv.org/pdf/1204.0957v3#page=10), [journal edition](https://doi.org/10.1287/moor.2014.0694), with parameter $1/2$ to each nonnegative product. Extend factors by zero to the other subsets. For uniform pairs of $l$-sets conditioned on zero or one intersection, half the disjoint mean minus the one-hit mean is at most $`2^{-\Omega(l)}`$ times the product maximum on those two events. Each maximum is at most one by (4) and nonnegativity. Summing over the products, (4) gives

```math
         (1-12r/L)/2-2/L \le (s+1)2^{-\Omega(l)} .
```

This proves the claim. Only this last step uses the external corruption bound. The [elementary rectangle proof](digits.md#from-strict-separation-to-a-common-nonnegative-table) needs exponentially small one-hit entries. Replacing $L$ by $`2^{8r}`$ and keeping the same construction gives that version with longer blocks.

## What the argument charges

A polynomial lift cannot first discard all but the indicated number of affine directions and then distinguish the corners in that image. The order matters. All directions are fixed before the common encoding is selected. The separating row can then be chosen separately for every forbidden input. Every comparison uses actual required corners, strict losses and the same lifted columns. Larger spans, nonlinear preprocessing, or a coupled lift whose projection needs extra directions remain open. The argument allows arbitrary choices on the free gap. It claims no construction or generation cost for an algorithm.

[Reservoir.lean](Reservoir.lean) checks the switch identity, absolute error step and summation implication, the translation to (3), and the final scalar discount comparison. Only `propext`, `Classical.choice` and `Quot.sound` occur. Use the [pinned command](caps.md#verification-and-comparison) with `Reservoir.lean`. Run `python3 -B reservoir.py` for [exact checks](reservoir.py) on 24,096 common row and column pairs, 20,180 signed digit and carry cases and 441 functionals on a small basis example. The simultaneous choice, asymptotic bounds, table proof and external lemma remain outside those checks. Independent review and priority are open.
