# Covering a section of a generated cone by bases

On a fixed wall the number of bases that must be used can be much smaller than the number of independent subsets of the active rows. This note gives a sufficient condition that allows many dependencies, arbitrary real coordinates and overlapping basis cones. The [wall calculation](walls.md) uses it in the original price space.

## A section and two kinds of exceptions

Write the active inequality normals as **columns** $`a_j`$ in their linear span $E$ of dimension $c$. There are $a$ columns. Let $L$ be any subspace of $E$. Put

```math
 C=\mathrm{pos}\{a_j\},\quad K=L\cap C,\qquad
 \kappa=\min\left\{|\mathcal B|:
 K\subseteq\bigcup_{B\in\mathcal B}\mathrm{pos}\{a_j:j\in B\}\right\}.
```

Here $B$ must index a basis of $E$ drawn from the columns. Pos means nonnegative span. The union may overlap, and only its intersection with $L$ matters. Let $N(K)$ count nonempty faces, including the whole cone. A global binomial estimate would allow $`\binom ac`$ bases. Even the number of actual bases can greatly overstate $`\kappa`$.

In one presentation of these columns, set aside $l$ arbitrary columns, called exceptional. Also choose a $q$-dimensional subspace $H$ of $E$. In $E/H$ require the remaining columns to divide into blocks whose spans are in direct sum. Each block has size $`m_i\le s`$ and projected rank $`r_i`$. The projected columns may be zero. No relation between $l$ and $q$ is required. In coordinates,

```math
 E=H\oplus E_0\oplus\bigoplus_i E_i,\qquad
 a_{ij}=(d_{ij},0,\ldots,v_{ij},\ldots),\quad
 \mathrm{span}\{v_{ij}:1\le j\le m_i\}=E_i .
```

The unused complement in the quotient is $`E_0`$. Write $Z$ for the matrix of exceptional columns and $`Z_i`$ for its component in $`E_i`$. For $`y\in L`$ write $`y_i`$ for its component in $`E_i`$. Define $p$ as the rank of the linear map

```math
 (y,z)\longmapsto\big(z,(y_i-Z_i z)_i\big),\qquad
 (y,z)\in L\times\mathbb R^l .
```

In particular $`p\le\dim L+l`$. Define

```math
 \begin{aligned}
 A(m,d)&=\sum_{j=0}^{\min(m,d)}2^j\binom mj,\\[0pt]
 P&=l+\sum_i r_i\binom{m_i}{r_i},\qquad
 T=\sum_i (m_i-r_i)\binom{m_i}{r_i},\\[0pt]
 B_*&=A(P,p)A(T,q).
 \end{aligned}
```

**Claim.** With these data, for any such decomposition,

```math
 \kappa\le B_*,\qquad
 N(K)\le B_*(s+1)^q .                                             \qquad (1)
```

One may take the smaller of each estimate and any independent bound. In particular the second estimate does **not** require multiplying the first by the face count of a section of a simplicial cone. Here $`P+T\le a2^s`$. A block of rank zero uses its one empty basis. A list with no blocks is allowed.

## Fixing one certificate rule

Let $`A_0`$ have columns $`a_j`$. Choose a single strictly positive real vector $`\gamma`$ such that every set of simultaneous equalities

```math
 u(a_j)=\gamma_j
```

for a functional $u$ on $E$ indexes independent columns. For each dependent subset, take one nonzero dependence and avoid the proper hyperplane imposed by that dependence on $`\gamma`$. There are finitely many subsets. This choice changes no column or price.

For each $`y\in K`$ minimize $`\gamma\cdot x`$ subject to $`A_0 x=y`$, $`x\ge0`$. Feasibility and positive costs give an optimum by compact sublevels. Finite linear programming duality gives a functional $u$ with $`u(a_j)\le\gamma_j`$ and $`u(y)=\gamma\cdot x`$. All columns used with positive coefficient are tight. The minimization is for an existence proof, with no claim about finding a minimum cover or representing this rule at small printed cost.

Write $z$ for the exceptional coefficients in $x$ and $`h=u|_H`$. In block $i$ put

```math
 b_i=y_i-Z_i z,\qquad g_{ij}=\gamma_{ij}-h(d_{ij}).
```

Then the local coefficients minimize $`\sum_j g_{ij}x_{ij}`$ over nonnegative representations of $`b_i`$ by the $`v_{ij}`$. Indeed $`u|_{E_i}`$ gives the matching lower bound by tightness on the support. Costs here can have either sign and local optimal sets can be unbounded. Nothing asserts that replacing a local optimum by another preserves the common $H$ coordinates.

## Recording all possible local supports

For each block take every basis $B$ from its projected columns. Record these signs, including zero.

1. Record signs of $z$ and of the coordinates of $`b_i`$ in every $B$. These are at most $P$ linear tests in dimension $p$.
2. For each $B$, let $`v_B^*`$ be the functional taking values $`g_{ij}`$ on its basis columns. Record the signs of $`g_{ij}-v_B^*(v_{ij})`$ outside $B$. They are at most $T$ affine tests on $h$ in dimension $q$.

For $m$ affine tests in dimension $d$ there are at most $A(m,d)$ ternary records. Adding a nonconstant test splits each old relatively open cell it cuts into three, adding two records. Such cut cells have distinct records on the new hyperplane. Contained or disjoint cells add none. Induction with Pascal's recurrence proves the bound, also for coincident or constant tests. Thus there are at most $`B_*`$ combined records. Choices of dual certificates for the same $y$ need not agree.

**Key point.** For a fixed record, the list of exact positive supports of all optima of each local problem is constant. Here a support specifies all positions of strictly positive coordinates. To see this, fix a subset $S$ in that block.

* Primal feasibility with support exactly $S$ holds iff for all sufficiently small positive $`\epsilon`$ one has
```math
 b_i-\epsilon\sum_{j\in S}v_{ij}\ \in\ \mathrm{pos}\{v_{ij}:j\in S\}.
```
  Subtract a common small amount from a strictly positive representation on $S$, or add it back. Cone membership in this test is determined by independent subsets of $S$, extended to full local bases with the extra coefficients required zero. A support-minimal nonnegative representation is independent by subtracting a dependence up to a first vanishing coefficient. For each basis the coordinate signs for all sufficiently small positive $`\epsilon`$ are determined by the first record. At a zero use the fixed sign of the negative shift in that coordinate. This includes $S$ empty and lineality in a projected cone.
* Optimality of a feasible support $S$ is equivalent to the existence of a local functional $`\lambda`$ with $`\lambda(v_{ij})\le g_{ij}`$ everywhere and equality on $S$. One can require tightness on a whole basis in addition. If the current tight span is proper, move the functional in a nonzero direction annihilating it. Some remaining column has nonzero evaluation by spanning. Choose the sign to encounter a new tight row, stopping at the first one. Tight rank increases, with all previous equalities preserved. At full rank the functional is one of the $`v_B^*`$, and the second record decides the condition.

This proves the key point even in the presence of zeros in both records. Where the other reduced costs are strictly positive, uniqueness for a feasible basis is also the direct gap argument in `strictBasis` below.

## Why the same basis works throughout a record

For a nonempty record let $`U_i`$ be the union of its possible optimal supports in block $i$. Take **one** realization $(y,x,u)$ of the record. Every column of $`U_i`$ is tight at that actual $u$. Indeed the actual local dual is optimal and attains equality against every local optimum. The sum of nonnegative reduced-cost contributions vanishes, so each positive coordinate forces equality. Use the same $u$ for all blocks. The exceptional support is specified by the signs of $z$ and also tight there.

Consequently the entire union including the positive exceptional columns is independent by the choice of $`\gamma`$. Extend it once to a basis of $E$. Every price with the given record has a nonnegative representation on this basis, with possibly many zeros. This proves the first part of (1). The argument never needs a global coefficient vector simultaneously positive on all those columns.

For the second part put

```math
 t_i=|U_i|-\dim\mathrm{span}\{v_{ij}:j\in U_i\}.
```

The direct sum of the kernels on these column sets has dimension $`\sum_i t_i`$. Its map into $H$ given by the common coordinates is injective since a kernel there would be an actual dependence. Therefore $`\sum_i t_i\le q`$.

At the fixed realization the nonnegative representations of $`b_i`$ on $`U_i`$ form a polyhedron of dimension at most $`t_i`$ with at most $`m_i`$ inequalities. Every representation on this set is optimal by the same tightness, so its possible positive supports are the full list for that record. Two different supports have different minimal faces. There are at most $`\sum_{j=0}^{t_i}\binom{m_i}j\le(s+1)^{t_i}`$ faces, since independent tight rows in the affine hull determine a face. Count subsets by lists padded with a blank. Multiplication gives at most $`(s+1)^q`$ full supports per record.

Finally two points in $K$ with representations on the same positive support have the same minimal face in $K$. Each point minus a sufficiently small positive multiple of the other still has nonnegative coefficients and belongs to $L$. Every supporting equality at either therefore holds at both. This includes zero. Choosing one point in the relative interior of each face now proves (1).

## Refinements and limitations

* For the **cover** when $l=0$, blocks with $`r_i=m_i`$ can be removed from both test counts and from the price map defining $p$. Include all their columns in the final basis. Their independent projections to separate summands prevent any new dependence. Always use the unabridged counts for the face part of (1).
* For $q=0$ there is a second face bound. Keep $z$ as extra nonnegative coordinates. Require the residual $`E_0`$ component zero and $`b_i`$ in each local projected cone. Such a cone has at most $`2^{m_i}`$ facets by its generating subsets. Thus $K$ is the projection of a cone in dimension at most $`\dim L+l`$ with at most $`l+\sum_i2^{m_i}`$ inequalities and free equations. Each face of $K$ pulls back to a different face. This larger cone is pointed as well when $K$ is pointed, since a line projects to zero and its $z$ component vanishes by nonnegativity. Use the section estimate in [the application](walls.md). A surviving common direction can already change the answer, as the cube example there illustrates.
* Arbitrary presentations allow $q=c$ or $l=a$, in which case a small right side is not guaranteed. One must exhibit the stated structure of the active rows or compare to another estimate. No perturbation of a nonsimple lift into a cheap simple lift is justified.

## Verification

[Support.lean](Support.lean) checks uniqueness on a local strict basis, tightness at a common certificate for any usable column, and the dimension bound on the joint kernel. For `ambiguity` take the coefficient space on the $`U_i`$, the direct sum of projected column maps, and the map of common coordinates. All three axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. Cone duality, the transfer of supports across sign cells and the combinatorial estimates are human proofs.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/wall-bases
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Support.lean"
```

The replay used Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero. No independent review is implied.
