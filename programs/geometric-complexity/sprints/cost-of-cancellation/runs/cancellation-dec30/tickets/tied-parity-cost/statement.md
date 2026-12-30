# Statements for separate verification

All polytopes are nonempty. Let $`h_X`$ denote support and $`F_X`$ the entire maximizing face. Charge $`\mathrm{xc}`$ in inequalities of a real polyhedron with affine image $X$, free equations and unrestricted fibers. The binary moment polytope $`C_n`$ is the hull of the singles and unordered pair products of $n$ bits. Write $`D=n(n+1)/2`$.

## Projected prices

Take a connected simple graph $G$ with $`k\ge2`$ vertices and maximum degree $`\Delta`$. Give each vertex one label per assignment of three bits to each incident edge. Labels at the same vertex conflict. Labels at adjacent vertices conflict when their triples on the common edge disagree. Let $r$ be the number of labels. Among the $n$ bits take $g$ disjoint copies of these $r$ labels and $t$ other bits called selectors, $`g,t\ge1`$. Give price $u$ equal to minus one on products of conflicting labels within a copy, labels from different copies, or distinct selectors. All other prices are zero. The projection $`\pi`$ reads the $d=gtr$ selector-label products in $gt$ slots, one per copy-selector pair.

In each slot independently take binary charges $`b_a`$ of odd sum over vertices and two binary coefficients $`\gamma_{e1},\gamma_{e2}`$ per edge. Set $w$ to one at a label $x$ of vertex $a$ exactly when

```math
 \sum_{e\ni a}(x_{e1}+\gamma_{e1}x_{e2}+\gamma_{e2}x_{e3})=b_a\pmod 2
```

and zero otherwise. Set $`P=\pi F_{C_n}(u)`$ and $`T_w=F_P(w)`$. Use $F$ for the face of $`T_{w_0}`$ maximizing total coordinate sum, where $`w_0`$ has all edge coefficients zero and only one vertex charged in each slot, the same vertex throughout. Define $`b_F(c)`$ as the least $`\mathrm{xc}(F+B)`$ for $`\mathrm{xc}(B)\le c`$.

**Local comparison.** Define $`a(c)`$ as the least $`\mathrm{xc}(R)`$ over a single pair $`Q,R`$ in the original space with $`\mathrm{xc}(Q)\le c`$, $`C_n+Q\subseteq R`$ and both

```math
 h_R(v)=h_{C_n}(v)+h_Q(v),\qquad
 \pi F_R(v)=\pi F_{C_n}(v)+\pi F_Q(v)
```

for every $`v=L u+\pi^\top(w+z)`$, every menu $w$, $`L\ge n^2+1`$ and $`\lVert z\rVert_1\lt1`$. Does some $K$ depending only on $`\Delta`$ suffice for both of the following, uniformly over layouts and nonnegative integer budgets?

```math
 a(c)\ge b_F(c)+d-\dim F,\qquad a(c+Kd)\le b_F(c)+KD .
```

Take $K$ integral. A column of any lift has one fixed preimage across all prices.

**Locations at one menu.** Is there an absolute $`\epsilon\gt0`$ such that for every sufficiently large $n$ there is one layout of maximum degree three, $g=1$ and $`t,k=\Theta(n)`$, with this property? Choose any one menu $w$, $`v=L u+\pi^\top w`$ with $`L\ge n^2+1`$, and arbitrary polytopes with

```math
 \pi F_R(v)=T_w+A,\qquad A=\pi F_Q(v),\qquad
 \mathrm{xc}(R)\le 2^{\epsilon n/\log_2 n}.
```

Every cover of the vertices of $A$ by $J$ affine spaces of dimension at most $p$ satisfies $`p+\log_2 J\ge\epsilon n^2`$. The spaces need not be parallel. For a stronger statement let $E$ maximize total occupation in just the first $`\lfloor t/2\rfloor`$ slots of $`T_w`$. Take the vertices of the image of $A$ modulo $`\mathrm{span}(E-E)`$ whose whole fibers are exposed on $A$ by prices exposing exactly $E$ on $`T_w`$. Does the same bound hold for these quotient vertices, and separately for the vertices within each of their fibers?

## Original prices

Let $n=q+h+1$ with $`q,h\ge n/4`$. Partition the bits arbitrarily into $q$ nonempty groups and let $E$ be the face of $`C_n`$ of words constant on each group. Is there an absolute $`\epsilon\gt0`$ such that for every sufficiently large $n$ and every such partition one price $`v_0`$ can be fixed with the following property?

For every $`C_n+Q=R`$ with $`\mathrm{xc}(R)\le2^{\epsilon n/\log_2 n}`$ take the vertices of the image of $Q$ modulo $`\mathrm{span}(E-E)`$ whose full fibers are contained in $`F_Q(v_0)`$ and are exposed on $Q$ by prices exposing exactly $E$ on $`C_n`$. Any cover of these vertices by $J$ affine spaces of dimension at most $p$ has $`p+\log_2 J\ge\epsilon n^2`$. The bound holds also for covering the vertices of any one of their fibers.
