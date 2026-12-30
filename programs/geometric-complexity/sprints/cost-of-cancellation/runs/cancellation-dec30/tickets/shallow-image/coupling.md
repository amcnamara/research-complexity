# Coupled lifts need many independent active rows on a common edge

The [edge law](image.md#an-intrinsic-consequence-for-the-whole-edge-set) applies even when a negative lift is obtained by coupling independent blocks. The blocks may be high dimensional, and only their output ranks matter. Equations are free for ordinary lift size. A shared equation can still impose a coupling.

**Consequence.** Suppose $`C_n+Q=R`$ and $R$ has polynomially many inequalities in a real lift. Fix polynomially many descriptions of this same $Q$, each with polynomially many variable blocks, arbitrary local linear systems, arbitrary joint linear systems and an affine readout. In each description let $r$ bound the dimension contributed to the output by any single block before coupling. There is **one** negative edge, eligible at a target face with $`\lfloor\log_{3/2} b\rfloor+1`$ free bits for positive budget $b$, with the following property in every description and for **every** pair of preimages of the two endpoints. Write $h$ for the rank of the active joint rows evaluated on the separate block displacements, defined below. Then

```math
(h+1)(r+n\log^2 n)=\Omega(n^2). \qquad (7)
```

Constants may depend on the polynomial bounds. In particular if $`r=O(n\log^2 n)`$ this requires $`h=\Omega(n/\log^2 n)`$. When the joint rows have globally small rank this can instead force a large block. A finite version below gives a near-full dimension condition for the **sum of just a few block images**, without replacing it by the sum of their dimensions.

## Why one can test subsets of blocks

Take a product of finitely many real polyhedra in disjoint variable blocks, impose any further linear equations and inequalities, and apply an affine map with linear part $L$ to obtain $Q$. Local equations or inequalities are included in the separate polyhedra. All further equations and inequalities are called joint. There is no boundedness assumption upstairs. For block $i$ set

```math
V_i=L_i\,\mathrm{span}(P_i-P_i),
```

where $`P_i`$ is its local polyhedron and $`L_i`$ the readout restricted to that block. In particular one may always use $`r=\max_i\dim V_i`$. Hidden variables can be assigned to any blocks before the edge test.

Choose any preimages $x,y$ of the endpoints of an edge. Let $`d_i`$ equal $y-x$ in block $i$ and zero elsewhere. Let $A$ consist of the coefficient rows of all joint equations and of the joint inequalities tight at $(x+y)/2$. Define

```math
h=\dim \mathrm{span}\{Ad_i : i\text{ a block}\}.
```

This is at most the rank of those rows. Redundant copies do not raise it. Each active inequality is tight at both endpoints, so $`\sum_i Ad_i=0`$. Choose a linear functional $`\lambda`$ detecting the output difference and put $`c_i=\lambda Ld_i`$. The sum of the $`c_i`$ is nonzero. The augmented columns $`(Ad_i,c_i)`$ span a space of dimension at most $h+1$. Their sum can be expressed using a basis from them. Therefore there are coefficients $`\alpha_i`$, at most $h+1$ nonzero, such that

```math
A d=0,\qquad \lambda Ld\ne0,\qquad d=\sum_i\alpha_i d_i .
```

Both signs of a sufficiently small step along $d$ from the midpoint are feasible. Each block stays on the segment between its own endpoint lifts, all active rows stay equalities and every other row has positive margin. The projected midpoint belongs to the edge. Since an edge is a face, both nearby images lie on the edge, so $Ld$ spans its direction. Thus **the edge line is in the sum of at most $h+1$ of the $`V_i`$**. This works for arbitrary lifted endpoints, including those inside unbounded fibers. The step may have to be arbitrarily small.

This statement also holds for a line of an edge obtained after any finite sequence of exposed faces and affine images of $Q$. Choose endpoint preimages satisfying the whole sequence and compose the linear parts in $L$. At each exposure the two movements map to feasible points averaging to an optimizer, so each maximizes too. Induction through the sequence proves feasibility at the terminal face. There is **no charge to $h$ for exposing equations**. Only the original joint rows enter it.

## From coupling to a point or a common edge

Write $N=n+1$, $`D=\binom N2`$. In the first direction, one fixed description of $K$ in $`C_n+K+S=R`$ has $`M\ge1`$ blocks. Suppose each eligible edge has **some** endpoint lifts with $`h\lt l`$ for an integer $`l\ge1`$. For $`2\le t\lt N`$ and $`k\ge t`$, assume

```math
4t^2 M^l \exp(-k/(16t))\lt 1,\qquad
\dim\sum_{i\in I} V_i \le D-128Nk\quad (|I|\le l). \qquad (8)
```

There are at most $`M^l`$ nonempty subsets of size at most $l$, by ordered lists padded with repetitions. Their sums cover the edge lines just tested. By (3)–(4) of [the image proof](image.md), some signed partition and price keep $m=t-1$ bits and expose a **point of $K$**. The support of the remaining negative image takes only the depth and comparison budget of $S$ plus affine operations. This is the requested large shallow image, now allowing actual joint constraints.

For instance, let $M$ be polynomial, $`0\le\gamma\lt\delta\le1`$, $`l=O(n^\gamma)`$, and suppose every sum of at most $l$ blocks misses at least $`c n^{1+\delta}`$ dimensions for fixed $`c\gt0`$. Take $`k=\lfloor c n^{1+\delta}/(128N)\rfloor`$ and $t$ a sufficiently small constant times $`n^{\delta-\gamma}/\log n`$, rounded down. The first inequality of (8) holds since $k/t$ dominates $`16\log(4t^2 M^l)`$ for this choice of constant. For any $`\alpha\lt\delta-\gamma`$ with $`\alpha\gt0`$, eventually $`m\ge n^\alpha`$. If the positive cost and the comparison budget are polynomial and $`d=o(m/\log m)`$ for $S$, (5) rules out the identity. In the case $`S=\{0\}`$ the positive lift needs at least $`(3/2)^m`$ inequalities. Joint rank below $l$ everywhere suffices even if there are many shared equations and inequalities.

For the converse necessary condition, use $K=Q$, $`S=\{0\}`$ and $`t=\lfloor\log_{3/2} b\rfloor+2`$ for the actual positive budget $b$. For large $n$, $`t\lt N`$ and $`b\lt(3/2)^{t-1}`$. Take $J$ descriptions with at most $M$ blocks each, padding by zero blocks and using $`M\ge2`$. For $`1\le l\le M`$ put

```math
k_l=\left\lceil16t\log(16Jt^2 M^{l+1})\right\rceil .
```

The law in (6) assigns mass at most $`1/(2JM^{l+1})`$ to each sum of $l$ blocks missing at least $`128Nk_l`$ dimensions. There are at most $`JM^l`$ sums at that level, so the union over all levels has mass at most $1/2$. Fix one edge outside the union, **before choosing its preimages in any description**. For each such choice some subset of at most $l=h+1$ block images must therefore have sum of dimension strictly greater than $`D-128Nk_l`$. Here $`h+1\le M`$ since the columns sum to zero. This gives

```math
D\lt (h+1)r+128Nk_{h+1}.
```

For polynomial $J,M,b$ the second term is $`O(n(h+1)\log^2 n)`$, proving (7). This edge also lies on a negative face exposed simultaneously with the specified target face. Descriptions may be unrelated except for their common output $Q$. If the designer removes a shared summand and changes $Q$, repeat the argument for the new pair at the new positive cost. The edge can change.

Apply the same proof separately to each [projected conflict slot](tests.md#a-projected-conflict-face-with-many-independent-tests) with $s$ correlation bits. Intersect block image sums in the projected coordinates with $`U_l`$ of that slot before measuring codimension there. Use the direct preimage argument above on the original lift of $Q$. Thus if $s$ is polynomially large in $n$, each slot forces an edge in the common projected negative face satisfying (7) with $s$ in place of $n$ and with the original active joint rows. Edges from different slots have different lines, but the rows paying their ranks may coincide.

## Controls and review boundary

The factor $h+1$ is necessary even on a segment. Use $h+1$ four-cycle bipartite perfect matching switches, one marked coordinate $`x_i`$ per cycle, and require all marks to agree by $h$ successive equalities. The mark hull before coupling is the cube with $2(h+1)$ inequalities, since each cycle has the two complementary perfect matchings. Read out all marks. The coupled hull is the segment from zero to the all-ones vector. Its endpoint displacement gives the difference matrix of a path, of rank $h$. The line uses every one of the $h+1$ coordinate blocks. This also shows why large coupling need not mean many charged inequalities. Reading one scalar variable into every coordinate removes all coupling for that segment.

[Borgwardt and Brugger, Lemma 1](https://arxiv.org/pdf/2208.05467v2#page=5), [journal](https://doi.org/10.1016/j.disopt.2024.100825), record inheritance of edge directions under projection. Their proof uses vertices upstairs. The midpoint and basis steps here are elementary linear algebra. They price the joint rows at arbitrary supplied preimages without assuming an upstairs vertex or prescribing an edge walk. The new dependence on correlation is the common choice against a list of block systems, through the signed partition bound. No claim is made that every lift can be put in the small-coupling class.

[Coupling.lean](Coupling.lean) proves the sparse augmented-column assertion over the reals in an abstract row image space. It uses `propext`, `Classical.choice` and `Quot.sound`. Replay the [Lean command](blocks.md#verification) with `Coupling.lean` replacing `Anchors.lean`. Feasible perturbations, costs and the probabilistic application are human arguments.
