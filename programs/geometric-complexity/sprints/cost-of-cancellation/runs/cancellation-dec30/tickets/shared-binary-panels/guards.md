# Transporting a whole affine payment in an outer display

This lemma converts repeated identical blocks to equivariant price coefficients with few exceptional slots. It supplies one exact table on **all prices of the new display**. The additional property of matching the binary target on the specified rows requires [the panel tests](panels.md) and a separate support check. Compare [the cardinality control](../row-cone/control.md) at `2da38e12f8b1fa59c4adc2679d29a33748f60474`, where each column used one copy.

## 1. Ordinary and repeated inequalities

Let the output have $n=2M$ physical labels with singles and pairs. Use these data.

A nonempty compact polytope $`K_0`$ in auxiliary variables $`\xi`$ has an ordinary description with $a$ inequalities, and affine output $`y(\xi)`$. There is a nonempty subpolytope

```math
       K=\{\xi\in K_0:R_i(\xi)\in U\ \text{for all }i\},              \qquad (45)
```

Here the $`R_i`$ are affine and $U$ is one polytope with a lift of $b$ inequalities. The $s$ copies may depend on the same coordinates of $`\xi`$ in arbitrary ways.
A polytope $B$ contains $`y(K_0)`$. A further polytope $`B_-`$ may be omitted. Their given lifts cost $`b_0,b_-`$ respectively. They need no symmetry. The negative term may already include a polytope $Q$ in the sense that $`B,B_-`$ incorporate it and $y$ includes its coordinates.

A useful form of (45) will follow from the next elementary observation. On $`K_0`$, consider affine functions $f$ that are nonnegative on $K$ and at least $`-\lambda`$ throughout $`K_0`$, with $`\lambda\ge0`$. There is a constant $A$ depending only on (45) such that each such function admits the identity on $`K_0`$

```math
     f(\xi)=f_0(\xi)+\sum_{i=1}^s f_i(R_i(\xi)),\qquad f_0|_{K_0}\ge0,\quad f_i|_U\ge0,\quad |f_i(R_j(\xi))|\le A\lambda\quad(1\le i,j\le s,\ \xi\in K_0).    \qquad (46)
```

In particular the bound holds for a payment on a **different** copy and outside the domain $`R_j(\xi)\in U`$.

To prove this, the pairs $`(f,\lambda)`$ form a polyhedral cone by taking the finitely many vertex evaluations, working on the affine hull of $`K_0`$. Choose finitely many conic generators, including signs for lineality if needed. For a generator with $`\lambda=0`$ use $`f_0=f`$ and no other payment. For a positive generator write the nonnegative affine function on $K$ as a nonnegative combination of the constraints of $`K_0`$, constraints for the inverse images of $U$ and a nonnegative constant by affine Farkas. Here one may use the full facet descriptions of $U$ and both signs of its equations **only for this existence proof**. Grouping by copy gives the affine functions in (46). For each such generator maximize their absolute values on all compact $`R_j(K_0)`$ and divide by its positive $`\lambda`$. A common upper bound works by conic addition. No bound on the number of conic generators enters the slot count.

To implement the functions take a lift of $U$ with $b$ inequalities and use their slacks and a constant. Every nonnegative affine function on $U$ has nonnegative coefficients on these $b+1$ entries, by duality at its minimum. This holds also for an unbounded lift with attained finite minimum. Thus each copy uses its own fixed column entries but the **whole** row payment on one copy still has an affine interpretation on any other copy. The ordinary part uses at most $a+1$ entries in the same manner.

## 2. A set of prices separated from all nonidentity translates

Order the labels within groups as $`a_i,b_i`$, $`1\le i\le M`$. Take the vector $l$ of single entries $`l_{a_i}=i`$, $`l_{b_i}=-i`$. For a price $v$ with singles vector $`v_s`$, let $`\overline v`$ be the mean of those singles, and define

```math
 \begin{aligned} \lambda(v)&=(v_{a_M}-v_{b_M})/(2M),\qquad c=1/32, \\[0pt]
    d(v)&=\max\{0,-\lambda(v),\|v_s-\overline v\mathbf 1-\lambda(v)l\|_\infty-c\lambda(v)\}. \end{aligned}                                                        \qquad (47)
```

A price is selected when $`\lambda(v)\gt0`$ and $`d(v)\le c\lambda(v)`$. Pair prices are **unrestricted**. For every selected $v$ and nonidentity label permutation $g$,

```math
                         d(gv)\gt c\lambda(v).                         \qquad (48)
```

In fact suppose otherwise. Write $`\lambda=\lambda(v)`$ and $`\lambda'=\lambda(gv)`$. Selection places the centered singles within $`2c\lambda`$ of $`\lambda l`$. Thus $`-c\lambda\le\lambda'\le(1+2c/M)\lambda`$, using the assumed violation bound for the lower estimate. Comparing the two centered vectors after permutation gives

```math
           \|\lambda gl-\lambda'l\|_\infty\le 2c\lambda+c\lambda+c\lambda' \le5c\lambda .
```

Taking norms forces $`M\big|\lambda-|\lambda'|\big|\le5c\lambda`$. Hence $`\lambda'\gt0`$, and $`\|gl-l\|_\infty\le10c\lt1`$. All entries of $l$ are distinct integers, forcing the identity. If both $v$ and $gv$ were selected, applying (48) in both directions would give contradictory strict comparisons of their scales. In particular every orbit meeting the selected set has a unique selected price and trivial stabilizer.

## 3. Negative and positive displays

Identify linear readings with their price coefficient vectors in the output space. For a large constant $`R\gt0`$ take the list $`\mathcal G`$ consisting of the vector of the reading $`-\lambda`$ at **unit** scale, and $R$ times the vectors of the nonconstant linear alternatives inside (47), including $`-\lambda`$. The norm supplies both signs for each centered coordinate. All these points have support only on singles. Put

```math
 Z=\mathrm{conv}(\{0\}\cup\mathcal G),\qquad P=\mathrm{conv}\left(y(K)\ \cup\ B_-\ \cup\ (B+\mathrm{conv}\mathcal G)\right).                 \qquad (49)
```

This costs $O(n)$ inequalities for $Z$ by a simplex. If $`y(K)\cup B_-`$ contains a set $X$ and $B$ also contains it, then $`P\supseteq X+Z`$. Constant singles make every guard tie with zero, even at arbitrarily large pair prices.

**Claim.** There is a positive system on $P$ for every price, with at most

```math
              n\lceil s/n\rceil(b+1)\ \text{good slots and}\ a+b_0+b_-+O(n+1)\ \text{exceptional slots}.            \qquad (50)
```

Take $`\lceil s/n\rceil`$ lists indexed by the physical labels, using dummy copies as necessary. A real copy has one chosen preimage of $`R_i(\xi)`$ for each core generator. Its slot values are the slacks and constant from section 1. Dummy columns are zero there. All good entries are zero on the other branches.

At a selected price use (46) for $`f(\xi)=h_P(v)-v\cdot y(\xi)`$. This is valid because $P$ contains $B$ translated by the **unit** negative marker vector. Thus $`f\ge-\lambda(v)`$ on $`K_0`$, without bounding the pair prices by the singles. Use the copy payments on their assigned labels, zero on dummies. Pay $`f_0`$ from the ordinary exceptional slots. Transport the good rows to every permutation of this price, preserving the internal indices in each lift. This is unambiguous by section 2. Use zero good rows on every other orbit.

At $w=gv$ with $v$ selected and $g$ nonidentity, the good payment on the core is now a sum of at most $s$ whole functions $`f_i(R_j(\xi))`$ on real copies. It extends affinely to $`K_0`$ with absolute value at most $`s A\lambda(v)`$. In contrast,

```math
                 h_P(w)-w\cdot y(\xi)\ \ge R\,d(w) \ \gt R c\lambda(v)\qquad(\xi\in K_0).
```

Here $`d(w)\gt0`$ guarantees that a scaled guard in the list achieves its maximum. Take $`R\gt32sA`$ and at least one. The remaining payment on $`K_0`$ is nonnegative affine, so the ordinary entries suffice. On all other unselected prices with zero good rows we have $`h_P(w)\ge h_B(w)`$, either by a positive violation or by the unit guard when $`\lambda\le0`$. This covers zero and every boundary. The constant $A$ in (46) is independent of $R$.

Use disjoint exceptional slots for the other two branches, their ordinary lifts and a constant per branch. The guard hull uses its own simplex, so adding its image to $B$ costs only $O(n)$ more. Any generator of any branch now has a single column working on every price. For each visible point take one representation in those generators and combine the columns with the same weights on all prices. In particular a chosen point of $y(K)$ can use one particular core preimage. There is no per-price duplication. The table itself defines a real lift by imposing a basis of the affine slack equations and nonnegativity of the entries. These arguments permit arbitrary reuse, free equations and unbounded fibers.

**Prescribed selected payments.** At specified selected prices one can instead use any explicit decomposition satisfying (46), increasing $A$ beforehand to a common bound. It suffices to bound the prescribed $`f_i`$ on all the $`R_j(K_0)`$, then prove that the assigned support really equals $`h_P`$ for this choice of $R$. The application does this by making every guard strictly lose uniformly for $`R\ge1`$. These bounds concern real inequality counts. Neither an evaluation time bound nor a small bit bound on $A$ is used.

**Exceptional supports.** When a family of ordinary nonnegative affine payments has the same zero face, each payment can use exactly the same support of its ordinary generators. Use all inequalities tight throughout that face. Subtract a small positive multiple of their sum, which is possible by the finitely many vertex slacks on the bounded ordinary domain, and represent the remainder by Farkas. Every other coefficient and the constant must be zero at the original face. For a strictly positive payment use all ordinary slacks and the constant by the same subtraction. The application uses bounded ordinary descriptions for this step.

[Finite checks](guards.py) exhaust the physical label permutations of eight labels on three marker settings including the boundary. See [Shared.lean](Shared.lean) for `conicBound`, `unique` and `separation`.
