# A test that survives a change of pair

WILD · [Witness model and shifted factorization](span.md) · [Supplied matching witnesses](controls.md)

**Decision.** Even on perfect matching, demanding one joint maximum to select translation witnesses would rule out every polynomial pair. This holds with arbitrary separate features, one common negative choice per tested row and polynomially many rectangular pieces. Under the matching circuit theorem V3 a polynomial signed scalar graph nevertheless exists. The lower bound on witness dimension uses published rank results independently of V3.

## Prices of norm at most one

Fix the pair and the positive lift first. Use $m$ positive inequalities, affine projection, free equations, and errors in the **sum** of absolute projected coordinate differences. Put $D$ for output dimension. In [the rectangular model](span.md#the-observations) even allow a chosen $`q_i\in Q`$ with defect $`0\le d_i=h_Q(w_i)-w_i\cdot q_i\le\eta`$. Let $\epsilon$ bound the projected error on each cell, $H=11\epsilon+\eta$, and define

```math
R(m,g,D)=1+\sum_{s=1}^{g+1}\binom ms+\sum_{s=1}^{g}10^s\binom ms+2D+2.
```

For $`\|w_i\|_\infty\le1`$, equation (3) of [the factorization](span.md) gives nonnegative rank at most $R(m,g,D)$ for $S+HJ$ on this rectangle. Indeed, centering in the column index still cancels the summand point. The dual output now has the extra row term $`d_i`$. Apply the argument with $`S_{ij}+d_i`$ in place of $`S_{ij}`$, then add $`(\eta-d_i)J_{ij}`$ at cost at most one. This prices a defect of the **chosen** point, even when a different point would be optimal.

On a finite rectangular partition sum these bounds by zero extension. Nonnegative weights giving total coverage exactly one on every required entry work as well. The common lift stays fixed. The negative point, preprocessing, subspace and features can vary between rectangles. Let $`g_*`$ be the largest dimension used. With polynomially many rectangles and polynomial $m,D$, the logarithm of the bound is $`O((1+g_*)\log n)`$. Below, all statements about $\Omega$ are for sufficiently large sizes, with constants allowed to depend on those polynomial bounds.

## Correlation with bounded coefficients

Take $`C_n`$ and put $b=\max(1,\lceil\sqrt{2H}\rceil)$. Reserve $b$ anchor bits. Use $k=\lfloor (n-b)/b\rfloor$ disjoint further blocks of $b$ bits, assuming $k\ge1$. For every subset $A$ of the nonanchor positions with $`|A|\ge b`$, let $U$ count active anchors and $V$ count active bits in $A$. Use the price

```math
UV-\tfrac12 V^2 .
```

It has cross coefficients one, pair coefficients $-1$ inside $A$, singles $-1/2$ inside $A$, and zeros elsewhere. The maximum is $`b^2/2`$. Indeed

```math
b^2/2-UV+V^2/2=(b-V)^2/2+(b-U)V .
```

The winners are precisely all configurations with $U=V=b$. The price never exceeds the stated norm budget. Ties on the other bits are unrestricted.

Use nonempty unions of the blocks as rows and activate all anchors and the blocks in $B\subseteq[k]$ as columns. With $I$ the block indices of the row, divide the shifted table by $`b^2/2`$. It becomes

```math
(1-|I\cap B|)^2+2H/b^2 .
```

Pad to shift one by a single nonnegative constant and add the empty row of twos at cost one. The rank is $`2^{\Omega(k)}`$ by [Braun, Fiorini, Pokutta and Steurer, Theorem 5(i)](https://arxiv.org/pdf/1204.0957v3#page=16) with fixed disjoint level two. Thus

```math
1+g_*=\Omega\!\left(\frac{n}{\sqrt{1+H}\log n}\right)
```

when $b=o(n)$. In particular one can omit the one on the left for $`H=O(n^{2-\delta})`$ with any fixed $\delta\gt0$. This is a statement about approximate witnesses for an exact pair. No approximation of the set identity was used.

**How many rows can one set of directions handle?** The same argument applies if a family of admissible subsets $A$ shatters $s$ nonanchor positions and the witnesses serve all columns on that family in one rectangle. Shattering means it realizes every trace there. Use $\lfloor s/b\rfloor$ blocks on those positions, choose realizing rows and set every payload outside the blocks to zero on the tested columns. The row maximum is unchanged. It follows that $s=O(b(1+\log R(m,g,D)))$. By the Sauer–Shelah bound, if $`H=o(n^2/\log^2 n)`$, polynomial $m$ and bounded $g$ allow just $`2^{o(n)}`$ of these rows. Indeed $s=o(n)$ and the sum of binomial coefficients through $s$ in $n-b$ positions is $`2^{o(n)}`$. Thus even a menu of $`2^{o(n)}`$ such whole-row rules cannot cover the $`2^{n-o(n)}`$ eligible rows. Full columns per rule matter here.

**Credit.** [The previous defect bound](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/defect.md) at `d4db31edbfa303d83a1a78e3e0998a5a488641fb` already groups shattered labels, pads row deficits and divides by the square of the group size. It fixes one summand point and uses singles priced at $2b-1$. The common anchors above implement the quadratic scale at unit price norm. The mixed-difference bound permits a different near-optimizer on every row and approximate lifted witnesses depending jointly on both sides.

## Perfect matching under arbitrary redesign

Let $C$ be the incidence hull of perfect matchings in $`K_n`$, $n$ even. Put $b=\max(1,\lceil8H\rceil)$ and let $k$ be the largest even integer at most $n/b$. Take $b$ disjoint blocks of $k$ vertices and pair off the even remainder arbitrarily. For every odd subset $U\subseteq[k]$ use unit edge prices inside its copy in each block, zero elsewhere. Any perfect matching gains at most $`(|U|-1)/2`$ in each block. Pair internally up to this bound and match the remaining vertex of $U$ outside it within each block. Hence allowing arbitrary crossings between blocks cannot increase the support.

Column $M$ repeats the same perfect matching of $`K_k`$ in every block and uses the fixed remainder. Divide the shifted table by $b$. Its entries are

```math
\frac{|\delta(U)\cap M|-1}{2}+\frac{H}{b},
```

where $\delta(U)$ denotes the cut. Add a nonnegative constant to reach shift $1/8$. This is the transpose, up to orientation of indices, of the matrix $`S^{+1/4}`$ in [Braun and Pokutta, v6, Section 2.2, pp. 9–10](https://arxiv.org/pdf/1403.6710v6#page=9). Their [Theorems 2.8 and 3.1](https://arxiv.org/pdf/1403.6710v6#page=11) imply nonnegative rank $`2^{\Omega(k)}`$ for these odd sets and **perfect** matching columns. We use their first, fixed-shift formulation bound and the inequality from formulation complexity to nonnegative rank. A multiplicative approximation to the matching polytope alone would not give the displayed entry identity.

Consequently for $b=o(n)$,

```math
1+g_*=\Omega\!\left(\frac{n}{(1+H)\log n}\right).
```

For $`H=O(n^{1-\delta})`$ one may drop the one. This applies to every polynomial positive lift and every negative summand, after any common addition or replacement preserving the identity and that budget. The exact, full-table case also follows from (1) and [Rothvoß, Theorem 1](https://arxiv.org/pdf/1311.2369v4#page=3) on the facet rows. All prices here are fixed before seeing the pair. No computational hardness of the matching value is assumed.

**Scalar consequence, conditional on V3.** [Kolman, Koreček and Tiwary, v1, Corollary 1.3, pp. 4–5](https://arxiv.org/pdf/2612.21167v1#page=4) supplies polynomial size max, plus and minus circuits for the support of this same perfect matching family on all real edge scores. Under this external preprint premise, polynomial scalar size cannot force a polynomial pair equipped with one such joint maximum, even after redesign and at fixed total error. The two separate upper and lower bounds for matching are prior results. The comparison here is with the dimension of an approximate section. This leaves polynomially many joint directions entirely viable.

## What a scalar graph does imply

Here is an explicit size comparison, to specify the gap. Let an acyclic graph of real affine operations and $G$ physical binary maxima compute $`h_C`$ up to bounded absolute error on **all** real inputs. Scaling the input along rays and dividing by the scale removes every bias by induction and gives exact $`h_C`$. Topologically inline affine wires up to each maximum. Subtract one argument inside it and add it back outside. Thus with $d=\dim C$ we have

```math
t_i=\max(0,a_i\cdot w+\sum_{j\lt i} B_{ij}t_j),\qquad
h_C(w)=p\cdot w+c^\top t.
```

Write $A$ for the matrix of rows $`a_i^\top`$. In reverse order set $`L_i=|c_i|+\sum_{j\gt i}|B_{ji}|M_j`$, $`s_i=1+L_i`$, $`M_i=1+2L_i`$. For $r=s$ or $s+c$ take

```math
Z(r)=\{z:0\le z_i\le r_i+\sum_{j\gt i}B_{ji}z_j\}.
```

Each upper limit is in $`[1,M_i]`$ by backwards induction. These are compact nonempty lifts with $G$ variables and $2G$ inequalities each. For either choice,

```math
h_{A^\top Z(r)}(w)=r^\top t .
```

Indeed multiply the inner affine expression by $`z_i`$, bound it by $`z_i t_i`$, and bound this by the upper limit times $`t_i`$. Sum and cancel. Equality is attained by using the upper limit for positive arguments and zero for negative ones in reverse order. Either endpoint or any intermediate value works at a tie.

Thus $`Q=A^\top Z(s)`$ and $`R=p+A^\top Z(s+c)`$ work. Every exact witness table for this lift has mixed differences in $`\ker A^\top`$, so $g\le G-\mathop{\mathrm{rank}}\nolimits A\le G-d$ since $C$ lies in $`p+\mathop{\mathrm{im}}\nolimits A^\top`$. The table exists by the set identity. This counts arbitrary joint features. It does not construct a low gate count decoder for them. The size comparison is consistent with [Hertrich and Loho, v4, Theorem 4.1 and Proposition 4.2](https://arxiv.org/pdf/2411.03006v4#page=12). The explicit kernel bound concerns the two lifts here. The triangular arrays use $`O(G^2+GD+D)`$ real entries. No bit budget follows for arbitrary reals. With a rational input graph of total description length $N$, coefficients after affine substitution have polynomial bit length by summing path products with common denominator dividing the product of the printed denominators. The same argument on the reverse triangular recurrence uses the new polynomially many rational entries and factors two. None of this prices the representation of the witness functions.

**Ties inside the graph.** On the line,

```math
2\max(0,u)-\max(0,-u)-u=\max(0,u).
```

At zero choose the second argument in both gates, in both triangular lifts. The residual slope is $2$ although the target face is $[0,1]$. Even synchronized choices of individually tight comparisons can be incompatible with a common perturbation. Conversely, for any identity and price, each vertex of the target maximizing face can be selected by a common small perturbation. Expose that vertex strictly inside the face, avoid the finitely many tie hyperplanes of the negative vertices and shrink the perturbation to retain both old maximizing faces as constraints. The positive optimizer is then their sum by support additivity. Convex mixtures give the whole target face as compatible differences. This existential compatibility imposes no small dimension on a simultaneous table.

**Boundary.** The lower estimates and $G-d$ comparison give an additive excess over dimension in this conversion. They do not beat the sprint's face-count scale on correlation. The first missing implication for a stronger scalar bound is a substantially cheaper shared section forced by a small scalar graph. The matching test excludes forcing constant dimension merely from polynomial scalar size under V3.
