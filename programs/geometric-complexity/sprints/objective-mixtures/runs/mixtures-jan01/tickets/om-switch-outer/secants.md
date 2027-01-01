# Planar tests for the fixed comparison body

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · [direct common-zero model](menu.md#model-and-first-adverse-tests) · author derivation. In the [signed criterion](signed.md) a cheap quadratic remainder alone leaves the signed contributions unpaid. For **prefix contacts** the following choice of quadratic includes that cost. The planar price then measures exactly the cost of forbidding these prefixes up to an additive linear term.

Two consequences for the [supplied outer body](gates.md) follow below.

* A **necessary** test uses any order of the comparison gates. It includes all completions of forbidden faces and any whole forbidden prefixes in that order.
* A **sufficient** test uses the actual endpoint bits of the retained zero-function copies. Each copy and length needs just one planar polytope. One line can exclude all completions after early termination. This is the test for which the [shorter depth](charges.md) gives a subexponential bound.

Neither estimate determines the polynomial question. In particular the two tests need not use the same points or the same lines.

## 1. The prefix price

In one of the tests let $m$ be the number of bits. Write the two values as signs. A column $s$ is a required full string. A row $b$ is a forbidden prefix of length $j$ between one and $m$. No column has any forbidden prefix. The corresponding cube test retains all the columns and misses every **whole face** obtained by fixing a forbidden prefix. Let $p$ be the least lift cost of such a polytope inside the cube. Recode the signs as zero and one in cube constraints.

Let $M(b,s)$ count differences in the first $j$ positions. For a positive matrix $A$ write $`\sigma(A)`$ for the least nonnegative rank of $`A-\epsilon\mathbf1`$ over positive scalar shifts with a nonnegative result. One common shift suffices by finiteness. Empty row sets need no constraints. With nonempty rows,

```math
                 \sigma(M)\le p+1,\qquad p\le\sigma(M)+2m.            \qquad (1)
```

Indeed the sum of the affine mismatch coordinates for each row is nonnegative on the cube and vanishes exactly on its forbidden face. Its minimum on a feasible compact polytope is positive. Subtract a common positive lower bound and take supporting multipliers with one extra constant. Conversely impose the shifted mismatch equations with a common vector of nonnegative coordinates in a factorization, together with the cube. The same argument is in [the facet test](../../reports/2027-01-01-facet-shrink.md#how-much-depends-on-the-supports-alone).

Choose positive places $`l_i`$ with $`T_i=\sum_{a\gt i}l_a\lt l_i/2`$. Define the reflected positions backwards,

```math
 \begin{aligned}
 x_{m+1}&=0,& x_i&=s_i(l_i+x_{i+1})                 &&(1\le i\le m),\\[0pt]
 c_{j+1}&=0,& c_i&=b_i(l_i+c_{i+1})                 &&(1\le i\le j).
 \end{aligned}
```

For row $b$, all completions have positions in $`[c_1-T_j,c_1+T_j]`$, and both ends occur. The suffix can attain either extreme by fixing its first sign appropriately and taking the remaining signs positive. Outer reflections may exchange the ends. Use the points $`(x_1,x_1^2)`$ of the required strings. Ask for one polytope in the plane containing them strictly above every indicated secant, meaning **every point of the polytope** satisfies

```math
               Y-2c_1 X+c_1^2-T_j^2\gt 0.                            \qquad (2)
```

At full length the secant becomes a tangent. Let $D$ consist of these left sides on the required points. Its ordinary rank is at most three. Let $q$ denote the least lift cost in (2) minimized also over the places. For each fixed list of places the price is between $`\sigma(D)-1`$ and $`\sigma(D)+4`$. Use the two directions of (1) with a finite bounding rectangle in place of the cube. We will show

```math
           \sigma(M)-5m\le\min_l\sigma(D)\le\sigma(M)+5m .
                                                                        \qquad (3)
```

Thus $`p\le q+7m+1`$ and $`q\le p+5m+5`$. The two coordinates in (2) are only a projection. Hidden coordinates and descriptions of the planar polytope are unrestricted.

## 2. Reflections charge exactly the live differences

Set

```math
 W(b,s)=\sum_{i\le j} 4(l_i+c_{i+1})(l_i+x_{i+1})\mathbf1_{b_i\ne s_i}.
```

A matched pair of signs preserves the squared difference from the next position. A mismatch adds the displayed product by the difference of two squares. Therefore

```math
 (x_1-c_1)^2=W+x_{j+1}^2,\qquad W=D+(T_j^2-x_{j+1}^2).              \qquad (4)
```

Each mismatching term exceeds $`l_i^2\ge l_j^2`$, so $D$ is positive. The last parentheses form a nonnegative matrix of width at most $m$ by grouping rows by length. Hence $`\sigma(W)\le\sigma(D)+m`$.

There are two orientations per place, each a rectangle including on the row side the requirement that the place is live. On such a rectangle write the payment as $AB$, with $`A=2(l_i+c_{i+1})`$ on the row and $`B=2(l_i+x_{i+1})`$ on the column. Choose a common bound $L$ on both. Since $`L^2-AB=(L-A)B+L(L-B)`$, the matrix $`L^2 M-W`$ has nonnegative width at most $4m$. Adding this to a shifted payment for $W$ and dividing by $`L^2`$ proves the first inequality of (3).

For the other inequality take a working shift $`\epsilon`$ for $M$ at minimum width. Choose places so rapidly decreasing that additionally $`T_j^2\lt\epsilon l_j^2`$ for all $j$. A geometric progression with sufficiently large ratio from each place to the next smaller place suffices. Precision is free. On each orientation rectangle

```math
 AB-l_j^2=(A-l_j^2/l_i)B+(l_j^2/l_i)(B-l_i)
```

is a sum of two nonnegative products because $`A,B\ge l_i\ge l_j`$. Extend by zero elsewhere. Now

```math
 D=l_j^2(M-\epsilon\mathbf1)+(W-l_j^2 M)
               +(\epsilon l_j^2-T_j^2+x_{j+1}^2).                    \qquad (5)
```

These are row scalings by the indicated length. The middle term costs at most $4m$ and the last costs at most $m$ even after subtracting a sufficiently small common positive constant. This completes (3). No bound on the required ratio in terms of $m$ is asserted.

**Full strings only.** When $j=m$ always, take $`l_i=2^{m-i}`$, giving consecutive odd integers centered at zero. Here $`T_i\lt l_i`$ and $`A,B\ge2`$ suffice. There is no tail term. Use $`AB-1=(A-1)B+(B-1)`$ for the reverse comparison. Then $`|\sigma(M)-\sigma(D)|\le4m`$ at these fixed places. With early termination the positive tail at a tangent need not be small enough. The **secant** and the free spacing in (5) address that problem.

## 3. A necessary planar test on the gate cube

Let $a$ be the least price of an admissible intermediate body and let $g$ count the binary comparison maxima. Fix [one pattern per required vertex](gates.md#1-exact-cost-on-gate-choices). Consider **any** order on the $g$ gates. Take as rows all prefixes whose whole face is contained in some marked forbidden face. In particular this includes all length-$g$ strings compatible with any marked face, regardless of ties. Use the chosen patterns as columns.

A successful intermediate lift gives a cube polytope avoiding all these prefixes at cost $`p\le a+6g`$. Hence $`q\le a+11g+5`$ for each order. On just the full strings the consecutive odd grid works with $`\sigma(D)\le a+10g+1`$. A superpolynomial lower bound even for one such planar price would obstruct arbitrary intermediate bodies for this $H$.

If polynomially many orders suffice to make **each marked face itself** a prefix face at least once, polynomial planar prices for these orders also suffice. Intersect the corresponding cube polytopes, keeping separate lifts at the common coordinates, and use [the reverse gate transfer](gates.md#1-exact-cost-on-gate-choices). No such covering by orders is assumed. Avoiding only all the completing corners of a face does not in general avoid the face. For example the triangle on $`(0,0),(1,0),(1/2,1)`$ avoids both upper corners of the unit square by mismatch at least $1/2$, yet meets the upper edge.

## 4. A sufficient planar test on the endpoint bits

Use exactly the [signal premise and contact constraints](trace.md#1-what-the-outer-geometry-must-supply) on the specified graph, including guards and a forced terminal zero. For each required winner choose one actual strict exposure and one successful copy and length there. Group by copy and length and ignore empty groups. In one group use these columns and rows.

* For each chosen exposure take the full binary string of the $`q_i,v_i`$ data of the copy through the declared length in chronological order.
* For each marked facet take its normal in this same copy. Ignore it if any required guard fails, the declared terminal scale is nonzero, or any bit in the initial live rounds is off its endpoints. In the remaining cases take the string **only through the first termination**, including the step producing zero residual. This is one nonempty prefix. The first scale is positive because the normal is nonzero.

No required string can begin with one of these prefixes. Otherwise the integers agree through that termination, in particular the multipliers are positive. At the true price every word has nonnegative loss. A first nonzero integer pairing on the common prefix must therefore be positive by [the first-integer bound](prefixes.md#1-what-must-be-certified-on-a-prefix). At the facet the same pairing gives the same sign and an all-zero prefix gives zero by termination. This precludes a mark. This proof does not assume correctness of a copy away from the actual prices. It only uses the retained identities at endpoint bits.

Suppose (2) has polynomial cost for each of these groups, uniformly in the size. Use (1)–(5) to get one polynomial cube lift per group. In [the contact construction](gates.md#2-forcing-a-zero-of-an-intermediate-signal) impose this cube lift on the bit probabilities in place of the word tests. Every chosen vertex is retained. At a contact the guards, terminal and endpoint constraints imply precisely one of the listed live prefixes for a marked facet. The cube lift excludes it, whatever the probabilities after early termination. Thus each piece avoids all marks. The groups are polynomially many, so take their convex hull by homogenization. Compactness and finiteness give one common dilation for every extra point and word. The [same outer slacks](trace.md#5-one-lift-and-all-its-costs) give the joint dictionary on the full direct simplex.

The [shorter-depth argument](charges.md) bounds the price of each of these planar tests by $`\exp(O(\sqrt r\log(r+2)))`$ under its premises. Indeed use the projection on the bit cube of its bounded prefix systems including the positive-multiplier constraints, omitting the physical contact links. The proof at a strict exposure supplies feasibility. On any listed forbidden prefix the first live rounds are binary. Admissibility and the word tests at those prefixes alone imply the nonnegative word signs there, a contradiction by termination. The proof never requires binary bits later. Hence the projection qualifies for (1). The empty row case costs at most a box. These arguments do **not** show that small arbitrary intermediate lifts force small lifts on these endpoint strings.

## 5. Attribution and checks

[Hrubeš, Theorem 1 and Section 4](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) gives the unshifted consecutive distance bound by reflection. Compare the explicit factors in [GLUE](../om-glue/cells.md) at `0a8d48db7`. [Hrubeš, Proposition 3.1(ii)](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=11) compares the shifted Hamming cut with separation. See [the supervisor's attribution](../../reports/2027-01-01-residual-prior.md) and [support replacement (4)](../../reports/2027-01-01-facet-shrink.md#how-much-depends-on-the-supports-alone). The additional calculation here prices the unobserved suffix by a secant and keeps one common scalar shift on these particular contacts. The consecutive full-string version follows directly from reflection and support replacement. Semantic searches of the local and DOI indexes, program matches and partial academic citation checks for [the distance paper](https://doi.org/10.1016/j.ipl.2012.02.009) and [the separation paper](https://doi.org/10.1007/s00037-020-00196-6) leave priority open. The local history index warned of staleness. Coverage included S2AG CS through 10 November, arXiv additions through 29 December and Crossref links through July 2026.

[Exact checks](secants.py) test the consecutive full-string case and two separated scales through six bits. Each separated control checked 5,334 allowed full pairs, 4,692 allowed proper-prefix pairs and 642 forbidden completions. One used shift $`10^{-24}`$. The checks include both ends of each interval, the factors in both directions and the fractional triangle. [Secants.lean](Secants.lean) checks the reflection identity, telescoping, the secant, scalar product decompositions and tail inequalities. Its seven trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. Rank assembly, geometry and transfer are by hand. No independent verdict on this planar test.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/secants.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Secants.lean")
```
