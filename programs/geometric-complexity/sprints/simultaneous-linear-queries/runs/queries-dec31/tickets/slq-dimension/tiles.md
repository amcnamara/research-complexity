# How many outputs must a directional degree test keep?

**DIMENSION · author result for [faces](../../../../../../OBLIGATIONS.md).** [Simultaneous query model](../../../../SPRINT.md) · [Grid lemma in Lean](Grid.lean)

One dense cubic dictionary separates two tests. A common annihilator exists at list size just below $`u\lceil u/g\rceil`$ for $`g=\Theta(\log u)`$. But any certificate obtained by bounding a polynomial's degree along each reading separately and testing $k$ outputs at once can force at most order $`\min(k,g)u^2/g^2`$ readings on this dictionary. A product of minors attains that order. In particular $`k=o(\log u)`$ cannot prove a universal $`\Omega(u^2/\log u)`$ by this method. This leaves unrestricted lower bounds at that scale and at $`u^{3/2}`$ open.

## What has already ruled out the quadratic target?

CONSTRUCT's [common list](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md) and TENSOR's [parallel argument](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md) give an author refutation of (1). They split the input into radix digits and share the selected readings through the seven products. Use CONSTRUCT's exact labeled cost $s$ on its fast branch, or $`u^2`$ on fallback. All $`K^u`$ queries are then covered, where $`K=u^4`$. Any annihilator on the covered real locus vanishes on that grid. If each variable has degree below $K$, it is zero by successive univariate interpolation. This applies at every larger budget too, including every fixed positive fraction of $`u^2`$ eventually. The construction and its independent review are separate from this implication.

## A certificate that records reuse

Fix an arbitrary real dictionary $`(D_i)_{i=1}^L`$, $`L\le u^3`$. Write $`M=\mathbb R^{u\times u}`$. One set $S$ must span $`E_a=\{az^\top:z\in\mathbb R^u\}`$. This means a common choice before testing any output, since pairing with every $W$ detects matrix equality. For a polynomial $F$ on $`M^k`$, define $`\rho_F(H)`$ as the maximum degree in $t$ of $`F(Y+tH)`$ over base points $Y$, taking degree zero for a zero restriction. Write $`D\otimes v=(v_1D,\ldots,v_kD)`$. Suppose

```math
 \rho_F(D_i\otimes v)\le b\quad\text{for every }i,\ v\in\mathbb R^k,\qquad b\ge 1.
```

Each distinct reading can contribute arbitrary coefficients to all copies at cost $b$ once. Indeed, introduce one parameter per reading, then set all parameters equal. Individual degrees at most $b$ imply total degree at most $`b|S|`$. Thus every tuple in the Cartesian product of $k$ copies of its span has directional degree at most $`b|S|`$.

Define $`H(a,Z)=(az_1^\top,\ldots,az_k^\top)`$ for the columns of $`Z\in\mathbb R^{u\times k}`$. If

```math
 d=\max_{a,Z}\rho_F(H(a,Z))\gt bs,
```

choose $Y,Z$ witnessing the maximum and take the coefficient of $`t^d`$ in $`F(Y+tH(a,Z))`$. This gives a nonzero homogeneous polynomial of degree $d$ in $a$ vanishing whenever $`E_a`$ fits a list of size at most $s$. One may take this coefficient already at degree $`bs+1`$, by shifting the base point along a witnessing line in characteristic zero. This meets the grid requirement when $`bs+1\lt K`$.

This test includes polynomials annihilated by all order $`b+1`$ directional derivatives along the indicated atoms, equivalently the inverse system for powers of the corresponding linear forms. The directional degree and its triangle inequality are classical, see [Ardila and Postnikov, Proposition 2.6, Proposition 2.9 and Lemma 2.10](https://arxiv.org/pdf/0809.2143v2#page=4). Here the charge takes an entire coefficient vector per atom.

## One dictionary with a sharp change as the number of copies grows

Take integers $`h\ge 3`$, $`1\le g\le u`$ with $`h^{2g}\le u`$. Partition both axes into $`p=\lceil u/g\rceil`$ consecutive nonempty blocks, the final one possibly short. Use $`A=\{1,\ldots,h\}`$. For every tile $`I\times J`$ store all matrices $`xy^\top`$ supported on that tile with entries of $x$ on $I$ and $y$ on $J$ in $A$, and both vectors zero elsewhere. Count duplicate labels. This takes at most $`p^2 h^{2g}\le u^3`$ readings.

Make every reading dense by replacing each matrix $D$ by $`B D C^\top`$, with $B,C$ fixed invertible strictly positive matrices, for instance identity plus the all-ones matrix. All entries become positive. Write the target as $`H(Ba,CZ)`$. In these coordinates we can check each tile separately by undoing the two changes of basis. This argument permits arbitrary signed linear combinations, with no restriction on conditioning. It uses all real $a,Z$ for directional maxima. We do not assume the grid is invariant under $B$.

Set

```math
 R_k=p\sum_J \min(k,|J|).
```

**Upper obstruction.** For this dictionary *every* polynomial with the indicated directional bounds satisfies

```math
 d\le \frac{h}{h-2}\,b R_k. \qquad (2)
```

First restrict $a,Z$ to entries in $A$. On a tile choose one stored outer product for each column of $Z$ restricted to $J$, using the same left factor $`a_I`$. If $`k\gt |J|`$, instead select $`|J|`$ right patterns spanning that block. The all-ones matrix plus identity provides such a basis. All $k$ matrices now use the same list of at most $`R_k`$ readings. For general $Z$ with $a$ in the alphabet, the basis version always works at cost $`R_u=pu`$.

Fix $Y$ witnessing $d$. Let $`P(a,Z)`$ be the coefficient of $`t^d`$ in $`F(Y+tH(Ba,CZ))`$. It is nonzero of total degree $`2d`$. At every alphabet point its multiplicity is at least $`d-bR_k`$. To see this, write the perturbed direction as $`H_0+\Delta`$, where $`H_0`$ is the grid direction and every entry of $`\Delta`$ has positive order in the perturbation variables. In $`F(Y+t_1H_0+t_2\Delta)`$ the degree in $`t_1`$ is at most $`bR_k`$, by the bound at **every** base point and polynomial identity over the reals. Terms of combined degree $d$ have at least $`d-bR_k`$ factors from $`\Delta`$. Setting $`t_1=t_2=t`$ proves the multiplicity claim.

The grid multiplicity estimate gives $`h(d-bR_k)\le 2d`$, proving (2). This is a consequence of [Dvir, Kopparty, Saraf and Sudan, Lemma 8](https://arxiv.org/pdf/0901.2529#page=9). A sufficient direct proof chooses the maximal exponent in one variable, retains its leading coefficient polynomial and repeats on the remaining variables. A nonzero mixed Taylor coefficient of this leading polynomial gives a nonzero univariate polynomial with the chosen leading degree. Some grid node has root multiplicity at most that degree divided by $h$. Induction supplies a nonzero mixed Taylor coefficient with order at most the sum of the chosen exponents divided by $h$. That sum is the degree of a single monomial and hence at most $`2d`$.

**Matching test.** For a tuple of $k$ matrices undo the basis changes. In each tile pick the first row, take its first $`m_J=\min(k,|J|)`$ entries in each of the first $`m_J`$ copies, and form the square matrix whose rows are those strings. Let $F$ be the product of these determinants over all tiles. One stored direction with arbitrary coefficient vector changes only one factor, by a rank at most one update. At every base point the determinant is affine along this update by row multilinearity. Thus $`b=1`$. The product has degree $`R_k`$ and is nonzero on a target tuple. Use $a$ all ones and choose the first $`m_J`$ rows and columns within each block of $Z$ to give identity. This proves $`d=R_k`$.

At $`h=4`$ and $`g=\lfloor\log_4(u)/2\rfloor`$, for large $u$ the two bounds differ by a factor at most two. At $`k=u`$ the matching test yields a common annihilator below $`pu`$. In fact a smaller one suffices. Put $`r_I=\min I`$ and take

```math
 P_0(x)=\prod_I (B^{-1}x)_{r_I}.
```

Whenever this is nonzero, the designated row of each tile must range over all $`|J|`$ entries independently as the output vector varies. This needs at least $`|J|`$ atoms in that tile. Summing gives $`pu`$ because the inverse changes restore disjoint support. The polynomial has total degree $`p\lt K`$. With $`k=1`$ the same dictionary permits at most $`2p^2`$ from the directional test. Cheap scalar lists at the test nodes depend on the output. That quantifier is exactly what the product of minors repairs.

## Beyond directional bounds

Even without the cap $b$, suppose an ambient polynomial $F$ vanishes on the product of $k$ copies of each span of at most $`s\ge R_k`$ readings. At a grid tuple on the short list it has multiplicity at least $`s-R_k+1`$. Expand in perturbation directions consisting of one stored atom in one copy. Those directions span the whole ambient space, as each tile has bases in both factors. Every term of order at most $`s-R_k`$ uses that many or fewer extra labels, so its coefficient vanishes by restriction to the enlarged list. Surjectivity of the perturbation map preserves nonzero homogeneous terms. Consequently a nonzero restriction $`F(H(Ba,CZ))`$ from an ambient polynomial of degree $D$ requires

```math
 2D\ge h(s-R_k+1).
```

For example, take $`k=1`$, $`h=2^{\lfloor c\sqrt{\log_2 u}\rfloor}`$ and $`g=\lfloor\log_h(u)/2\rfloor`$. For any fixed $`\epsilon\gt0`$ and $`s=\lfloor\epsilon u^2/\log_2 u\rfloor`$, sufficiently small fixed $`c\gt0`$ gives $`R_1\le s/2`$ eventually. The required ambient degree then exceeds $s$ by a factor $`2^{\Omega(\sqrt{\log u})}`$. This weaker obstruction does not rule out degree $`K-1`$ or an equation imposed only on queries with full simultaneous recovery.

## Scope and replay

RECURSE's [one-sided sign table after (19)](https://github.com/amcnamara/research-complexity/blob/84256cd220b5ec5739d76f49bfd178853459c594/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) was read at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`. The two-sided table here tests the loss from keeping too few outputs in a polynomial. No external result is required for its proof. Priority remains open.

[Grid.lean](Grid.lean) proves the interpolation step for ordinary finite monomial sums over a field, after collecting distinct nonzero terms. `gridJet` supplies a coordinatewise order bound from one surviving monomial. `orderBound` gives the total multiplicity implication and `boxHit` gives the individual degree version. All four printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The dictionary, determinant analysis, Taylor substitution, asymptotics and earlier upper constructions remain hand arguments.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Grid.lean")
node graph/github_math.cjs "$d/tiles.md"
```
