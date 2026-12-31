# Exceptional lists survive exact replacement with new coefficients

**DIMENSION · author result.** [Model](../../../../SPRINT.md) · [Projection test](loss.md) · [Selection lemma](exact.md#picking-one-reading-at-each-slot) · [Three blocks in Lean](Tags.lean)

This test allows **any new dictionary on the same labels**. There is no bound on the dimension of a common correction space. The new readings may use entirely different decoding coefficients. We only require preservation of membership on short minimal lists.

## Statement

Fix any real dictionary $D$ at side $v$ with at most $`v^3`$ labels. For all sufficiently large $v$ set

```math
 u=3v,\qquad h=v,\qquad \lfloor\sqrt u\rfloor\le k\le\lfloor u/8\rfloor,
 \qquad q=96,\qquad p=192 .
```

There is a fixed strictly positive real dictionary $Z$ at side $u$ with at most $`u^3`$ labels. Suppose that for every nonzero grid query $a$ and every inclusion-minimal list $S$ of at most $`kh`$ labels serving $a$ in $Z$, its replacement satisfies

```math
 E_a\subseteq\mathop{\mathrm{span}}\nolimits_{i\in S}Z'_i .
 \qquad (7)
```

The list need no longer be minimal. Choose any invertible row and output coordinates for the projection test and any valid spaces $`B_i`$ fixed across lists. Call a query exceptional at budget $t$ if some inclusion-minimal list of length at most $t$ serving it in $Z$ fails (1) of [loss.md](loss.md) in the replacement for **every** maximizing subset and compression, even at loss zero.

* If $D$ covers the old grid at cost $s$ and $`45s+p\le kh`$, then $Z$ covers the new grid at cost $`45s+p`$. Every nonzero new grid query is exceptional at this same cost. In particular no nonzero homogeneous form of degree $`4u^2`$ annihilates the exceptional locus.
* For real queries require (7) also on the real lists of interest. If $`9s+p\le kh`$, the real exceptional locus $X$ at cost $`9s+p`$ contains an invertible linear image of $`A_s(D)^3\setminus\{0\}`$. Consequently, writing $`H_Y(d)`$ for the dimension of restrictions to $Y$ of homogeneous forms of degree $d$, for $`d\ge 1`$ we have

```math
 H_X(3d)\ \ge\ H_{A_s(D)}(d)^3 .
```

Indeed products of three independent evaluation bases on the old set give independent functions on the triple product, as is seen by fixing two arguments in turn. All these products vanish at the origin. A nonzero homogeneous annihilator of $X$ of degree $`4u^2`$ implies one of degree at most $`36v^2`$ on the old locus by the full restriction argument of [exact.md](exact.md).

This reduction targets the **union of queries of failed lists**. A query can still have a passing list. We impose (7) on *every* minimal grid list, including the auxiliary ones below. The grid tests alone do not imply preservation for an off-grid query.

## Coordinates and stored labels

Work initially in a frame with standard column vectors $`e_c`$, and write $b$ for the all-ones vector. The first $`3p`$ input rows are divided into three disjoint blocks with coordinate axes $`g_{lj}`$, $`1\le l\le 3`$, $`1\le j\le p`$. Call these tag rows. The remaining $`d=u-3p`$ rows are data rows. For each block let $`\iota_l:\mathbb R^p\to\mathbb R^u`$ denote its inclusion.

Embed every nonzero old label in each of nine tiles of side $v$, then multiply it on the left by

```math
 C=I+\sum_{t=1}^{3p}e_{v+t} e_t^\top.
```

Call the resulting matrices $`F_i`$, with $`N_0\le 9v^3`$ slots. Each has nonzero restriction to data rows. On the first row tile the shear copies the omitted coordinates to a disjoint tile. Other row tiles are unchanged. We take $`3p\le v`$ throughout.

Choose integer rows $`a_i\in[1,u^3]^p`$ with any at most $q$ distinct rows independent, and matrices $`M_j`$ with zero tag rows and data entries in $`[1,u^2]`$. Require the data matrices to be independent, each data part of $`F_i`$ to be outside their span, and the columns of each data matrix pairwise nonparallel. A further simultaneous symmetry condition and existence proof are given below.

Store the following labels in the frame.

1. Include the $p$ raw $`M_j`$ and, for each slot $i$, two alternatives
   $`F_i+\tau\sum_j a_{ij}M_j`$ and $`F_i+2\tau\sum_j a_{ij}M_j`$ for one sufficiently large positive $`\tau`$.
2. Include $`3p`$ tagged matrices $`L_{lj}=M_j+g_{lj} e_1^\top`$.
3. For every direction $x$ which is a column of a tagged matrix or an axis $`g_{lj}`$, include the two tables $`x e_c^\top`$ and $`(x+b)e_c^\top`$ for all $c$. Include one table for $b$ as well. Reuse identical pure labels. Every such $x$ is independent of $b$ since it is nonzero and has at least one zero coordinate.

Use the actual stored matrices $`A X Y^\top`$ for each displayed frame matrix $X$, where $A$ and $Y$ are both identity plus the all-ones matrix. They are invertible. All readings are strictly positive, choosing $`\tau`$ large enough to dominate the finitely many $`F_i`$ terms. Total storage is at most

```math
 18v^3+4p+2(3pu+3p)u+u\le u^3
```

eventually. Every frame direction used as a test query becomes a legitimate integer query after multiplication by $A$. For the pure tables and their sum tests the transformed coordinates are at most $`(u+1)(u^2+1)`$. For $`\iota_l a_i`$ they are at most $`(p+1)u^3`$. These are below $`u^4`$ eventually.

For recovery, either alternative in a slot suffices given the same $p$ raw mask readings for all slots. At a query $`AC(a_1,a_2,a_3)`$ with each vector served by $D$ in at most $s$ readings, use at most $`9s+p`$ labels and sum the three input blocks separately for each output block. The invertible output transform still gives all outputs. For an arbitrary new grid vector $x$ first write

```math
 C^{-1}A^{-1}x=C^{-1}x-\frac{\sum_c x_c}{u+1} C^{-1}b .
```

The first vector on the right has integer coordinates of absolute value less than $`u^4`$. Split its positive and negative parts each into two radix-$`v^4`$ digits since $`u^4\le v^8`$ eventually. The last vector $`C^{-1}b`$ is binary. Thus five old grid queries per tile suffice, giving $`45s+p`$ common labels, with all subtractions and coefficients independent of the measured values. The many auxiliary readings used to force (7) are stored but need not be read in these recovery lists.

## What exact preservation forces

Undo $A,Y$ on the replacement as well. Membership for the corresponding frame query is equivalent. The following lists are all minimal in the **original** dictionary. The longest has size $`pu+2\le kh`$ eventually.

**Pure tables.** Each full table on $x$ must still span $`E_x`$. Its new columns are $`x y_{x,c}^\top`$ with the $`y_{x,c}`$ a basis. Include here also the tables on $b$ and $`x+b`$. For each $x,c$ use the label $c$ of $x$, the label $c$ of $b$ and the other $`u-1`$ labels of $`x+b`$. This independent list covers $`E_{x+b}`$ minimally since both summands are required for the missing column. In the replacement those two summands must supply a nonzero tensor in $`E_{x+b}`$ modulo the other $`u-1`$ labels, which already belong to $`E_{x+b}`$. Independence of $x,b$ forces $`y_{x,c}`$ parallel to $`y_{b,c}`$. Undo one common output basis change. Now all the needed $x$ and $b$ labels are scalar multiples of their originals. No assertion about individual $`x+b`$ labels is needed.

**Tagged columns.** Fix one tagged matrix with columns $`x_c`$. To test $c$ use that matrix and the two pure labels $`x_f e_f^\top,x_c e_f^\top`$ for each $`f\ne c`$. This list covers $`E_{x_c}`$. It is independent by projection to column $c$ followed by nonparallelism in every remaining column. All labels occur in the unique representations of the outputs. Only the tagged matrix can supply column $c$ in the new list, so that column must be a nonzero multiple of $`x_c`$. Normalize each tagged matrix by the factor at column one. Its tag rows are exactly $`g_{lj} e_1^\top`$ on those rows, while its data part is

```math
 M_j^{\rm data}\,\mathrm{diag}(\lambda_{lj1},\ldots,\lambda_{lju}),\qquad
 \lambda_{lj1}=1,\quad \lambda_{ljc}\ne0 .
```

**Three independent blocks.** Fix a slot $i$. For each $l$ test the query $`\iota_l a_i`$ using both alternatives, the $p$ tagged matrices of block $l$, and all $`p(u-1)`$ labels $`g_{lj} e_c^\top`$ for $`c\ne1`$. The true first column is supplied by subtracting the difference of alternatives divided by $`\tau`$ from the weighted sum of tagged matrices. All other columns use the pure labels. For independence, a relation on data rows first forces the two alternative coefficients to sum to zero by the choice of $`F_i`$. The first tag column then forces all tagged coefficients to vanish, and the nonzero data difference forces both alternative coefficients to vanish. The pure terms are independent. Each tested reading occurs in the unique decoder since every $`a_{ij}`$ is nonzero.

In the replacement express the first output, with coefficients $`d_{ilj}`$ on the normalized tagged matrices. Restrict to the first column in **all** tag rows. The two alternative projections together span a space of dimension at most two containing all three vectors

```math
 \iota_l(a_i-d_{il}),\qquad l=1,2,3.
```

The blocks are disjoint, so one of these vectors vanishes. This is [`tags` in Lean](Tags.lean), taking the coefficient space to have dimension two and the three maps to be the separate tag projections of the same pair. For that block $l$ we have $`d_{il}=a_i`$. Projecting the same decoding equation to **all columns** in data rows now puts

```math
 Y_i=\sum_j a_{ij} M_j^{\rm data}\,\mathrm{diag}(\lambda_{lj1},\ldots,\lambda_{lju})
```

in the span of the two replacement alternatives on their data rows. The pure terms have no data there. Neither the replacement alternatives nor the raw masks needed to be pinned individually.

## Simultaneous avoidance on an integer grid

Set $`m=\lceil u/3\rceil-3p`$. Choose the data masks so that for **no** $q$ distinct slots, shared set of nonzero column scalings $`\lambda_{jc}`$, and full row rank matrices $`P\in\mathbb R^{m\times d}, R\in\mathbb R^{m\times u}`$ are all $q$ matrices

```math
 P\left(\sum_j a_{ij} M_j^{\rm data}\,\mathrm{diag}(\lambda_{j1},\ldots,\lambda_{ju})\right)R^\top
 \quad\text{symmetric}. \qquad (8)
```

The scalings may depend on all data. They are common within a chosen block.

First choose the rows $`a_i`$ independently and uniformly in their integer box. A fixed set of $t$ rows with $`1\le t\le q`$ is dependent with probability at most $`t(u^3)^{t-1-p}`$ by exposing rows in order and projecting a proper subspace to pivot coordinates. A union over at most $`u^{3t}`$ sets for each $t$ costs $`O(u^{-3})`$ since $`p=2q`$. Fix a good choice.

Now let $`N=pdu`$, $`H=u^2`$. For a fixed set of $q$ slots extend the $q$ rows to an invertible $`p\times p`$ matrix. Every tuple of data masks violating the avoidance condition for that set belongs to the image of one polynomial map with degree at most four and source dimension

```math
 D_*=N-q\binom m2+d^2+u^2+pu .
```

Indeed complete $P,R$ to square invertible matrices and allow their inverses $E,G$ as free parameters. The $q$ combinations before projection can be written $`E T_i G^\top`$ with $`T_i`$ arbitrary except that its first $`m\times m`$ block is symmetric. Use arbitrary remaining $`p-q`$ combinations in the completed mixing system. Undo the fixed mixing by its inverse, then multiply each recovered column by its own inverse scale as a free parameter. No division by a variable is needed in this parametrization. This proves the asserted count even allowing singular choices among the parameters.

For completeness, a degree-four polynomial image from $`D_*`$ parameters hits at most

```math
 \binom{4N(H-1)+D_*}{D_*}
```

points of $`[1,H]^N`$. At each hit take the ordinary product of the $N$ univariate Lagrange indicators of its coordinates. Their pullbacks are linearly independent by evaluation at one preimage per hit, and have degree at most $`4N(H-1)`$. This is the product argument for [Rónyai, Babai and Ganapathy's zero-pattern bound](https://people.cs.uchicago.edu/~laci/papers/zero.pdf), here applied to the $`NH`$ coordinate-minus-value polynomials with exactly $`N(H-1)`$ nonzeros per hit. Compare also the polynomial pullback in [Raz, proof of Lemma 4.1](https://theoryofcomputing.org/articles/v006a007/v006a007.pdf#page=33). Mere positive codimension over the reals would not justify bounded integer queries.

Here $`N-D_*=(q/18-2+o(1))u^2`$ and $`D_*=\Theta(N)`$. The bound is at most $`(C_0 H)^{D_*}`$ for an absolute constant by the binomial estimate. Dividing by $`H^N`$ gives $`\exp(-\Omega(u^2\log u))`$, sufficient for a union over at most $`u^{3q}`$ choices. With independent uniform entries in the box the other requirements fail with vanishing probability as well. For each fixed nonzero data part of $`F_i`$, expose it first and then the $p$ random matrices. The chance of dependence is at most $`p H^{p-du}`$. The same estimate bounds dependence of the masks alone. Two specified data columns of one matrix are parallel with probability at most $`H^{1-d}`$. These polynomially many tests therefore hold simultaneously with (8) avoided.

## From (8) to exceptional queries

All changes of frames above can be absorbed into arbitrary final invertible row and output changes $`U_0,V_0`$. Fix any valid assigned spaces. For any subspace $W$ of dimension at most $`2u/3`$, at most $`3(q-1)`$ slots have **both** their spaces inside $W$. Otherwise $q$ of them use the same block $l$ in the three-block argument. Choose a rank-$`m`$ projection $Q$ killing $W$ and all $`U_0 g_{lj}`$ from all three blocks, which is possible by the dimension bound. For each of the two replaced matrices $X$ at every chosen slot, $`Q U_0 X V_0^\top Q^\top`$ is symmetric by the exterior containment. The row map discards all tag rows. Its restriction $`P`$ to data rows has full row rank, as does $`R=Q V_0`$. Taking the proved linear combinations gives (8), a contradiction.

In the recovery lists there are also at most $p$ raw mask slots, for a total bound $`3(q-1)+p=477`$. For every subset $J$ of at most $`kh`$ slots we have

```math
 |J|\le 511+(k-512)\dim\sum_{i\in J} L_i^* ,
```

where $`L_i^*`$ is the sum of assigned spaces of the two alternatives or the one assigned space for a raw mask. Use the preceding count for dimensions at most $`2u/3`$ and $`k\ge1024`$ otherwise. Apply [`chooseAll`](Choose.lean) on a recovery list to choose one alternative per pair preserving these inequalities. Any subset with positive sum dimension then has size strictly smaller than $k$ times that dimension. Thus every maximizing sum space is zero, even after passing to a true minimal sublist. Under (7) the replacement still serves it. A nonzero query cannot belong to the zero space, so [the projection implication](loss.md#the-test-with-a-decoder-loss) forces failure at loss zero. This proves both assertions.

The first tag column is essential. If it may be lost on the three block tests, replacing both alternatives by $`F_i`$ and leaving all other readings fixed already preserves the other outputs there, all pure and tagged column tests, and the designated full recovery lists. This observation concerns those tests alone. It does not establish loss one on **all** other minimal lists. The [layer argument](layers.md) uses a different construction to handle positive losses on old decoders.
