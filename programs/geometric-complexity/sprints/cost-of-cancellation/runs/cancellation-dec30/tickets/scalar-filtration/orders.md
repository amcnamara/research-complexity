# Realizing prescribed face orders with unit prices

[Scalar theorem and notation](scalar.md) · [Lean lemma](Tilts.lean) · [Exact controls](filtration.py)

Let $P$ have dimension $`d\ge1`$ in $`\mathbb R^D`$. Fix any norm on price space. Give the proper positive-dimensional faces integer levels $`1,\ldots,h`$, strictly increasing under proper inclusion. Incomparable faces may tie. Vertices are to enter at zero and $P$ strictly last. We will realize this order including the prescribed ties by the face grades $a(F)$ in (3). No numerical values for the levels are promised in advance.

One probe per vertex and two per proper positive-dimensional face suffice. In total this is $`2N(P)-2-f_0`$ prices. Every probe has unit norm and a unique optimizer. They are all fixed before querying any representation. Direction selection here is an existence statement about a polytope with its faces given. Neither finding this list from a small implicit representation nor charging its construction to the scalar graph is justified.

## Construction

In each nonempty face $F$, including $P$, fix a point $`c_F`$ in its relative interior. Fix one linear functional $w$ taking distinct values on all vertices. For each proper face choose a unit normal $`n_F`$ exposing precisely that face. Use $`n_F`$ itself at a vertex.

On each positive-dimensional proper face take the two linear forms $v=w,-w$. For either sign define

```math
d_{F,v}(x)=\max_{y\in F}v\cdot y-v\cdot x,\qquad
b_{F,v}=d_{F,v}(c_F)\gt0.
```

The strict inequality holds because $w$ is nonconstant on $F$. A positive-dimensional $`G\subseteq F`$ also has $`d_{F,v}(c_G)\gt0`$. Indeed the maximizer in $F$ is a single vertex. Choose $`0\lt\eta\lt1`$ at most every ratio $`d_{F,v}(c_G)/b_{F,v}`$ for these incidences. There are finitely many. Set

```math
T_F=\delta\eta^{h-\mathrm{level}(F)}
```

for a small common $`\delta\gt0`$. Thus $`T_G\le\eta T_F`$ on strict positive-dimensional inclusions. For each sign take the price

```math
u_{F,v}=A_{F,v}n_F+\frac{T_F}{b_{F,v}}v.
\qquad (5)
```

Choose $`A_{F,v}`$ between $1/2$ and $3/2$ so the norm of (5) is one. For small $`\delta`$ the perturbation has norm less than $1/2$, so continuity and the triangle inequalities suffice. The coefficients may differ between signs. For every vertex outside $F$ the normal has a strictly positive slack. By finiteness and $`A_{F,v}\ge1/2`$, for sufficiently small $`\delta`$ the unique winner is the maximizer of $v$ in $F$. Thus the actual slack everywhere is

```math
A_{F,v}\big(h_P(n_F)-n_F\cdot x\big)
 +T_F\,d_{F,v}(x)/b_{F,v}.
\qquad (6)
```

At every $`c_G`$ with $G$ not contained in $F$, even for $G=P$, the first summand has a positive lower bound independent of $`\delta`$. The second may be negative there but tends to zero. Choose $`\delta`$ small enough that all these slacks exceed $`\delta`$ simultaneously. The unperturbed vertex prices also have slack greater than $`\delta`$ at centers outside their own vertices. If there are no proper positive-dimensional faces only the vertex prices and this last choice of $`\delta`$ are needed.

## Checking the two extrema

* At $`c_G`$ for any proper positive-dimensional $G$ the two probes assigned to $G$ give exactly $`T_G`$. Probes for larger faces containing it give at least $`\eta T_F\ge T_G`$. All other probes give more than $`\delta`$. Thus the minimum slack there is $`T_G`$.
* Throughout $G$ one of its own two slacks is at most $`T_G`$. Compare $`w\cdot x`$ with $`w\cdot c_G`$ and choose the sign for which $`v\cdot x\ge v\cdot c_G`$. The normal slack is zero on $G$. Equation (6) proves the bound. Together these inequalities give $`a(G)=T_G`$.
* Each vertex has zero slack at its own probe. At $`c_P`$ all slacks exceed $`\delta`$. Thus $a(P)$ is strictly last. No extra price for the whole polytope is used.

Equation (4) now gives equality in (1) over every field. There is no requirement that the price magnitudes grow with the number of faces. The resolution between grades can be small.

## Rational size in the binary case

Suppose the vertices lie in $`\{0,1\}^D`$ and use the infinity norm. The following loose bound prices the perturbations. Write

```math
C=(D+1)2^D,\quad L=2(2D)!,\quad
\eta=1/C,\quad \delta=1/(8L(D+1)C).
```

* Use $`w=(1,2,\ldots,2^{D-1})`$ with successive powers of two, and let $`c_G`$ average $`\dim G+1`$ affinely independent vertices spanning $G$. Their simplex has full relative dimension so its barycenter is in the relative interior of $G$. Positive values of $`d_{F,v}`$ at such centers are at least $1/(D+1)$, and all absolute values on the polytope are less than $`2^D`$. This gives the stated ratio bound.
* An integer exposing normal can be chosen with maximum absolute entry at most $L$. Relative to a fixed vertex in $F$ require slack zero on $F$ and at least one on every exterior vertex. A rescaled exposing normal is feasible. Split its coordinates into differences of nonnegative variables. The feasible polyhedron is pointed and nonempty, hence has a vertex. Solve $2D$ independent tight rows there. Matrix and right side have entries of absolute value at most one, so after multiplying by the absolute determinant, each split entry is at most $(2D)!$ by the determinant expansion. Subtract the parts. Normalizing the resulting integer vector gives exterior slack at least $1/L$.
* The perturbation norm and absolute second term of (6) are at most $`\delta C`$. Exterior centers have normal slack at least $1/(L(D+1))$ before the factor $`A_{F,v}`$. Hence (6) exceeds $`\delta`$ there and at exterior vertices. This also verifies that the proposed support value giving (6) wins. The normalizing coefficient may be taken at contact with a coordinate hyperplane $`u_j=\pm1`$ of the unit box, with $`(n_F)_j\ne0`$. It is rational.
* Each rational coefficient uses $`O(D\log(2D)+h(D+\log(2D)))`$ bits for $`h\ge1`$, by (5) and the integer bounds above. For vertex probes alone use $`O(D\log(2D))`$. With dimension as the level there are at most $D$ levels, so $`O(D^2)`$ bits per price coordinate suffice. Even then the full list can be exponential or larger. No precision guarantee on a fixed finite price grid follows from this counting statement.

## Formal scope

[ScalarFiltration.realize](Tilts.lean) proves the center lower bound against **all** probes and the covering upper bound on each assigned face from the displayed slack shape, positivity, nested margins, level spacing and a sufficient exterior normal bound. Use the proper faces as indices with inclusion, take the two parts as $`\max_F w-w(x)`$ and $`w(x)-\min_F w`$, and use (6). For a vertex take time zero, set the auxiliary low and high to $`w(c_F)\mp1`$ and duplicate its single normal formally. For either sign the scaled normal gives at least the target level plus the absolute tilt outside by the same smallness choice as above. The term $w(x)$ here denotes $`w\cdot x`$.

The geometric choices, vertex and final-face arguments, the topological comparison, boundary-rank identity, rational size and physical resource consequences are outside the Lean statement.
