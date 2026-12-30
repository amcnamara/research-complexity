# One hard cell after arbitrary redesign

Use the [split graph and normalized rows](control.md). Even after the designer fixes **any** exact signed graph with $`G\ge d`$ physical binary maxima, there is a common open cell and a nonzero price in its closure with $r$ independent, strict-on-cell, tight-at-price gap slopes. Every nonzero combination needs **more** than

```math
 k=\left\lfloor \frac{m}{512\log_2(2G/m)}\right\rfloor
```

raw labels. Hence every linear-size representation has linear minimum support here, and every polynomial-size representation has minimum support $`\Omega(d/\log d)`$ on a suitable cell. In particular the designer cannot avoid the large number of actual path incidences by choosing a different minimum representation.

The order is target, graph, then cell and price. No masks are supplied to the graph. The proof uses the tight-row argument of [scalar-records, equation (6) and preceding paragraphs](https://github.com/amcnamara/research-complexity/blob/4912abeb9d7a7895ca7728534c7d49556113ffff/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/execution.md). The new input is a family of simplex faces in a tractable **binary** target and a bound on how many of their direction spaces meet one fixed subspace. A refinement at the end locates a limitation near half the ambient dimension.

## The faces

For a mask $`R\in\{0,1\}^m`$ write $`D_R=\mathrm{diag}(R)`$. Give every independent vertex a nonzero price, positive exactly in $R$. Put $`y=A D_R x`$. Every option ties. Within each option there is a unique winning indicator. The baseline is $`(R,0)`$ and the other $r$ indicators differ from it by $`(-D_R A_j^\top,e_j)`$. The exposed face is therefore a simplex with direction space

```math
 W_R=\{(-D_R A^\top v,v):v\in\mathbb R^r\}.
```

These exposing prices form a nonempty relatively open cone in $`W_R^\perp`$, disjoint from the origin. Each such price records one **simultaneous** face.

## Counting masks

Suppose every $`A^\top v`$ for $`v\ne 0`$ has at least $`\Delta`$ nonzero entries. Define $`B(n,h)=\sum_{j=0}^{\min(n,h)}\binom nj 2^j`$. For a fixed linear space $`V\subseteq\mathbb R^{m+r}`$ of dimension $b$, consider the fraction of masks for which $`V\cap W_R\ne\{0\}`$. It is bounded by

```math
 B(m,b)2^{-\Delta}.                                                   \qquad (3)
```

Indeed, for a vector $`(p,v)`$ in $V$ use the $m$ equations

```math
 p_i+R_i(A^\top v)_i=0 .
```

For any hitting mask choose at most $b$ indices whose forms span the restricted forms in the dual of $V$. Group such masks by the chosen indices and their bits, at most $`B(m,b)`$ possibilities. In a nonempty group take a single nonzero solution from **one** mask. It solves the chosen equations throughout the group, hence all the equations throughout the group. It has $`v\ne0`$ since otherwise $`p=0`$. On every nonzero coordinate of $`A^\top v`$ the bit is forced. At most $`2^{m-\Delta}`$ masks belong to this group, establishing (3) without a union over a continuum of vectors.

The finite counting statement is proved in [Masks.lean](Masks.lean), theorem `countMasks`. Take $`X=V`$ and $`L_i(0),L_i(1)`$ equal to the two restrictions at index $i$. Its `Hit` premise asks for a solution on which at least $`\Delta`$ pairs of choices give different evaluations. The proof constructs the determining indices, shows injectivity on the remaining free bits in each group, and sums the bounds. Matrix existence, the application to these subspaces and the circuit argument are hand proofs.

**A single list.** For $`1\le h\le n`$,

```math
 B(n,h)\le (2en/h)^h .
```

To see this, bound $`2^j\le2^h`$ and weight the binomial sum by $`(h/n)^j\ge(h/n)^h`$ for $`j\le h`$, then use $`(1+h/n)^n\le e^h`$. For $`b\le m/512`$ this gives $`B(m,b)\le (1024e)^{m/512}\le 2^{12m/512}`$ by monotonicity, including $`b=0`$ directly. Use $`\Delta\gt m/8`$ from (1) of [the control](control.md). A union over any list of at most $`2^{m/16}`$ such spaces still gives a fraction at most $`2^{-20m/512}`$ of masks with a hit. Fix one mask avoiding all listed spaces except at zero.

**Raw rows.** Take the list of spans of all sets of at most $k$ raw rows. Each has dimension at most $`m/512`$. If $`k\ge1`$, the count is at most $`(eG/k)^k`$ by the same weighting argument without the factor $`2^j`$. With $`L=\log_2(2G/m)\ge1`$ and $`s=m/(512L)`$ we have

```math
 \log_2(eG/s)=\log_2(256e)+L+\log_2 L\le 12L,\qquad
 k\log_2(eG/k)\le s\log_2(eG/s)\le 12m/512 .
```

For $`k=0`$ only the zero space occurs. Thus the list fits, and every nonzero vector in the chosen $`W_R`$ needs more than $k$ raw labels. For an invertible affine image of the hull one can pull back the candidate graph by the dual map and remove the translation term. The list size, dimension, raw support and path coefficients are preserved.

## Passing to actual comparisons

Choose a price $u$ in the exposing cone generic against every conditional affine gap of the fixed graph. There are only finitely many. For each gap whose restriction to $`W_R^\perp`$ is not identically zero, avoid its zero set there. Take a full-dimensional comparison cell incident to $u$. Such cells cover by their closures, by subdividing successively at every nontrivial affine comparison. Allow identically tied gates on a cell and use multiplier zero for those gates. The remaining comparisons are strict in its interior. Substituting the choices describes its closure by weak affine inequalities, since mixing with a fixed interior point approaches every weak solution.

The nonzero tight gap slopes lie in $`W_R`$ by genericity. They span it. Indeed, take a direction annihilating them. Both sufficiently short steps from $u$ in that direction remain in the cell closure. The scalar is affine there, with slope a vertex $z$ of the hull because on the open cell it agrees locally with a unique winning linear function at a generic point. The affine formula therefore equals $`z\cdot w`$ throughout the closure. At $u$, $z$ belongs to the exposed simplex. For every vertex $`z'`$ of the simplex, the margin $`(z-z')\cdot w`$ vanishes at $u$ and stays nonnegative at both steps. The direction annihilates $`z-z'`$ for each such vertex, proving the reverse span inclusion by orthogonality. The argument still works if one first discards redundant inequalities describing the cell closure.

Select $r$ independent tight slopes from this single cell, with label set $S$. Their entire span is $`W_R`$. For each $`i\in S`$ expand the normalized gap recurrence backwards, stopping at earlier selected labels. This gives

```math
 g_i-\sum_{h\in S,\ h\lt i} C_{ih}g_h
   =a_i+\sum_{j\notin S,\ j\lt i} P_{ij}a_j .                         \qquad (4)
```

Each $`P_{ij}`$ is the sum over paths from $j$ to $i$ with no selected interior label, multiplying $`b_{pq}\sigma_q`$ on the step from $q$ to $p$. The left side is nonzero by independence. Even allowing all alternative representations in the raw dictionary, the right requires more than $k$ labels. Consequently at least $k$ **other, unselected** labels have nonzero raw row and nonzero summed coefficient. The same lower bound on other labels holds in the fully expanded expression for $`g_i`$ itself, now allowing selected ancestors. The two sets of labels need not coincide in an arbitrary graph. This is at least $`rk`$ ordered pairs under either convention. For $`G=O(d)`$ some one physical ancestor serves $`\Omega(d)`$ destinations. No downstream visibility of each individual selected comparison is asserted for every redesign. For all-real uniformly bounded error this conclusion concerns the exact homogeneous limit.

## A variant approaching half dimension

For any fixed $`0\lt\varepsilon\le1/8`$ we can choose the proportions in the control so that $`r=\Theta_\varepsilon(d)`$, still with minimum $d$, and obtain both statements below for every sufficiently large $d$.

1. Any list of at most $`2^{\varepsilon m/4}`$ spaces of dimensions at most $`(1/2-\varepsilon)d`$ admits one simplex direction space $`W_R`$ meeting all of them trivially. In every exact graph the above cell argument realizes a basis of that space. The graph and list may both precede the choice of face.
2. In the displayed minimum graph, a fixed polynomial list of spaces of dimensions at most $`\lfloor d/2\rfloor`$ covers **every individual gap slope** on every open cell. Hence no nonempty collection of such gaps can have its entire span avoid that list.

These are a pair of bounds for these examples, with the proportions depending on the tolerance. They do not assert a universal threshold for binary targets.

**First remove the pure independent coordinates.** For arbitrary $V$ let $`U=\{p:(p,0)\in V\}`$ have dimension $a$. Choose $a$ coordinate positions $I$ giving an isomorphism from $U$ to $`\mathbb R^I`$. Condition on the mask there. For every $v$ in the projection of $V$ to the clique coordinates there is now a unique $p$ with $`(p,v)\in V`$ and $`p_I=-(D_R A^\top v)_I`$. Indeed the possible $p$ form one coset of $U$. This choice is linear in $v$ for the fixed bits. On the remaining positions apply (3) to these substituted linear forms on the projection, which has dimension $`b-a\le r`$. Every nonzero solution has at least $`\Delta-a`$ forced bits there when $`a\le\Delta`$. The hit fraction, also after averaging over the first bits, is bounded by

```math
 B(m-a,b-a)2^{-\Delta+a}\le B(m,r)2^{-\Delta+b}.                      \qquad (5)
```

**Choose the matrix.** Set $`\eta=\varepsilon/4`$. Take $`r=\lfloor c d\rfloor`$ with fixed $`c\gt0`$ so small that for large $d$,

```math
 r\le\eta m/2,\qquad r\log_2(2em/r)\le\eta^2m/8,\qquad m=d-r .
```

Again draw fair independent entries. We can impose minimum support $`\Delta\gt (1/2-\eta)m`$. Otherwise some nonzero functional on columns vanishes on at least $`(1/2+\eta)m`$ columns. Guess the positions of a basis of those columns, at most $`r-1`$ positions, and expose their values. Every other vanishing column is in their span. This fixed proper subspace has probability at most $`1/2`$ per fresh column by the pivot argument in [the control](control.md). If $j$ positions were guessed, the number of fresh columns in their span must exceed or equal half of $`m-j`$ plus $`\eta m-j/2\ge\eta m/2`$. The upper tail has probability at most $`\exp(-\eta^2m/2)`$. Indeed for $n$ independent fair bits the centered exponential moment at $`t\gt0`$ is $`\cosh(t/2)^n\le\exp(nt^2/8)`$ by the power series. Taking $`t=4s/n`$ bounds a deviation of at least $s$ by $`\exp(-2s^2/n)`$, also for smaller success probabilities by domination. The union over at most $`B(m,r)`$ choices tends to zero.

The transition bound in (1) still holds with probability tending to one. We can simultaneously require all pairwise distances including row zero to be at most $`m/2+r/4`$, using the same tail estimate with $`s=r/4`$ and a quadratic union. Fix a successful matrix. In (5) we now have

```math
 \Delta-b\gt(\varepsilon-\eta)m-r/2\ge 11\varepsilon m/16 .
```

This dominates both $`\log_2 B(m,r)\le\eta^2m/8`$ and the list exponent together. This proves the first statement. For the second, take the coordinate spaces from the adverse case in [the control](control.md). Now their dimensions are at most $`m/2+r/4+2\le d/2`$. The same control can therefore withstand long lists somewhat below half and fail even short lists at half. The correlation argument permitting near-full dimensions has a genuinely stronger parameter.
