# What changes while one branch keeps winning?

ADVERSARY · [Signed obligation](../../../../../../OBLIGATIONS.md) · Author result, **Open** on rates.

Fix the entire winning field and all pair prices. Vary just the losing field and its offset, staying on the winning side. In a polynomial graph, comparisons that really reverse sign must carry almost the whole quadratic rank. The conclusion concerns slopes on **one common execution**, including when all later gates can read all earlier answers. A second bound charges changes along a single approach. Neither charge is automatically a saving.

## One parent and one actual child

Use the [sprint](../../../../SPRINT.md) with $m=n+1$, $`D_n=n(n+1)/2`$, and $`p(y)=(y_i y_j)_{i\lt j}`$. Write

```math
 L_x(a,J)=a\cdot x+J\cdot p(x),\qquad A=h_n(a,J),\qquad B=h_n(b,J),
 \qquad H=\max(A,s+B).
```

Here $`x,y\in\{0,1\}^n`$. This is exactly $`h_m`$ in linear coordinates. The star prices are $b-a$ and the new single is $s$. With several splits only the corresponding sums of stars are available. The proofs here use one split.

Take any finite graph of $M$ physical binary maxima with signed real affine maps, raw bypasses, arbitrary sharing and depth. Use the exact homogeneous graph, obtained for uniformly bounded absolute error on the whole price space by evaluating at a positive multiple, dividing by that multiple and passing to infinity in gate order. There is no randomness or bound on coefficients.

Choose any two generic centers

```math
 q_0=(0,b_0,0,s_0),\quad s_0+\max_y b_0\cdot y\lt 0,
 \qquad q_1=(a_1,0,0,s_1),\quad s_1\gt\max_x a_1\cdot x
```

in coordinate order $`(a,b,J,s)`$. Let $`S_j`$ be the strict comparisons at $`q_j`$ and $`r_j=|S_j|`$. Generic means avoiding the zeros of all formal resolved gap rows nonzero on the corresponding normal space. The derivative at **either one**, in directions $`(v,v,K,0)`$, gives $`h_n(v,K)`$ for all prices. Freeze strict choices and differentiate ties with one maximum each, sharing across consumers. This is one child with cost at most $`M-r_j`$, including all repairs.

Each $`r_j\ge n+1`$. Indeed in the normalized graph below the raw gap rows are injective in aggregate. A common kernel direction would have the same output slope everywhere, impossible since the vertex differences span the whole price dual by independence of the squarefree monomials. Every resolution preserves rank by triangular substitution. On the normal space of dimension $`n+1`$, all tied rows vanish by genericity.

## A common execution for exponentially many tests

Normalize a comparison to the positive part of its gap plus a free slot. Substitute linear operations and denote by $`d_i^\sigma`$ its gap row after formal binary choices $`\sigma`$.

```math
 g_i(w)=\ell_i w+\sum_{j\lt i} c_{ij}[g_j(w)]_+,\qquad
 d_i^\sigma=\ell_i+\sum_{j\lt i}c_{ij}\sigma_j d_j^\sigma.
```

Fix generic $`(a,J)`$ with unique maximizing $x$. Any prescribed $x$ is possible. For every $y$ choose $`b_y`$ in the open set where $y$ wins uniquely for $B$, possible by making single prices sufficiently large with the desired signs. Put $`w_y=(a,b_y,J,A-L_y(b_y,J))`$. The true wall there has normal

```math
 v_y=(-x,y,p(y)-p(x),1).
```

Make every formal row vanishing at $`w_y`$ either zero or a multiple of $`v_y`$. Indeed for a row $d$ subtract $`d_s v_y`$ and test the remainder on $`(a,b_y,J)`$. When the $b$ part vanishes, avoid its nontrivial zeros in the initial choice of $`(a,J)`$. Otherwise avoid them in the open choice of $`b_y`$. There are finitely many tests.

Compare points $`w_y+tq_0`$ for large and small positive $t$. Throughout this path $A$ stays strictly ahead, since every competing score decreases strictly. For all sufficiently large $t$, **one** choice word $`\sigma`$ works for all $y$. The strict center slots agree, and every tied row of every resolution respecting them vanishes on the $`(b,s)`$ space. This follows by evaluating that resolution at $`q_0`$ and using genericity. Thus the remaining signs are determined in order by $`(a,J)`$ alone. Choose the common word accordingly. At the large end a zero gap has zero resolved row by the same generic choice of $`(a,J)`$.

For small positive $t$ the signs stabilize since there are finitely many linear pieces. Choose $`\tau(y)`$ agreeing with $`\sigma`$ at ties. Some nonzero row $`d_{i(y)}^{\tau(y)}`$ vanishes at $`w_y`$. Otherwise all inequalities in that resolution remain valid in a neighborhood, including the identically zero rows. A linear output there would miss the true kink. Hence this row is proportional to $`v_y`$. All strict signs used here occur on open sets. The test needs correctness just across the wall as well as on the flat side.

Let $`F_y`$ consist of the gates **before** $`i(y)`$ with strictly opposite signs at the two ends. For every such test,

```math
 v_y\in\mathrm{span}\{d_{i(y)}^\sigma\}
        +\mathrm{span}\{d_j^\sigma:j\in F_y\}. \qquad (5)
```

Indeed changes of earlier choices add only combinations of their old rows, by induction in the triangular recurrence. A changed choice at a large-end tie contributes the zero row. [Switch.lean](Switch.lean) verifies the recurrence step with arbitrary real multipliers and the rescaling. The proof puts no limit on the influence of one change. It allows a different wall gate and a completely different one-sided execution for each $y$.

## Projecting onto a union of lines

**Lemma.** Suppose a vector $`Y(y)`$ of multilinear polynomials of degree at most two on the full binary cube takes values in a union of $M$ lines through the origin, with $`M\ge1`$. Its values span dimension at most

```math
 C(M)=1+2(2\log_2 M+1)(2\log_2 M+3).
```

Take an echelon basis of the coordinate functions, with distinct leading squarefree monomials in graded lexicographic order. Its size is the value rank. Choose a maximal disjoint collection of $k$ nonempty leading supports. Pair these supports arbitrarily, leaving at most one unused. Choose one function from each pair and take their product. These $`2^{\lfloor k/2\rfloor}`$ products have distinct leading monomials given by the respective unions. Indeed the ordinary leading term is squarefree, and reduction of any nonsquarefree term on the cube strictly drops its degree. Thus the products are independent. All are homogeneous in the vector coordinates of the same degree $`\lfloor k/2\rfloor`$, so their evaluation rank on the union of lines is at most $M$. Hence $`k\le 2\log_2 M+1`$.

For any bit $i$, the difference between the two restrictions of $Y$ is affine in the remaining bits. Its linear part has rank at least the number of leading pairs through $i$. Those basis functions yield distinct leading linear terms upon differencing, since division by the common variable preserves order. If the linear rank is $d$, vary $d$ bits with independent columns and fix the rest. The resulting affine copy of a $d$-cube lies in at most $`M^2`$ planes of dimension at most two, each spanned by two of the original lines. A plane meets it in at most four points. Pull back to the parameter cube and project the intersection injectively onto at most two independent coordinates. Thus $`d\le 2\log_2 M+2`$. Every nonempty leading support meets the at most $`2k`$ bits of the maximal collection. Count one possible singleton per bit and one possible constant overall to get the bound. Projection onto all monomials of the first $`\lfloor\log_2 M\rfloor`$ bits shows why the squared logarithm can occur for this lemma.

## What a shared descendant must carry

Write $`F=\bigcup_y F_y`$. Quotient (5) by the span of the reference rows in $F$. The projected $`v_y`$ lie on at most $M$ lines, counting zero as lying on any line and the all-zero case separately. Before projection the rank is $`D_n+1`$, by the constant, single and pair coordinates. Therefore

```math
 \mathrm{rank}\{d_i^\sigma:i\in F\}\ \ge\ D_n+1-C(M). \qquad (6)
```

For polynomial $M$ the deficit is $`O(\log^2 n)`$. The contribution from gates tied at **both** centers is at least the right hand side minus $`|S_0\cup S_1|`$. This subtraction bounds what remains shared. It gives no permission to add the two losses.

In fact (6) holds using just probes arbitrarily near the wall. Use one small-end probe as the reference for the others and resolve other ties to match. Any formal row vanishing at that probe for all small $t$ must be zero, since $`v_y q_0\lt0`$. Thus the same proof counts strict signs arbitrarily close to equality with $`(a,J)`$ still fixed. The original large-end choice has the additional benefit of identifying the tied rows with those of the actual first child.

For a single approach define $`s_y=|F_y\cap S_0|`$. Restrict (5) to $`(b,s)`$. Only rows of $`S_0`$ survive. Thus $`(y,1)`$ lies in a span of at most $`s_y+1`$ of $`r_0`$ fixed rows. For any integer $`k\ge0`$,

```math
 |\{y:s_y\le k\}|\ \le\ \sum_{j=1}^{\min(r_0,k+1)}\binom{r_0}{j}2^{j-1}. \qquad (7)
```

Indeed slicing a span of dimension at most $j$ at last coordinate one leaves at most $`j-1`$ free bits, by injective coordinate projection. For polynomial $M$, all but an exponentially small fraction of $y$ require $`\Omega(n/\log n)`$ strict-center slots to reverse **on their own path**. This follows already by taking $`k+1\le n/(3\log_2(2M))`$. When $`r_0=O(n)`$ it requires $`\Omega(n)`$ by $`\binom rj\le(er/j)^j`$ and a sufficiently small linear cutoff. These are sign reversals before a wall gate, even though the output stays constant. The same argument works with the branch names exchanged and the offset negated after subtracting $s$.

## Allowing a different exceptional set per approach

Give the graph any one free subspace $W$ of dimension $p$ in the dual, after inspecting the graph, anchor and probes. On approach $y$ count the rank $`k_y`$ of its actual changed rows $`\{d_i^\sigma:i\in F_y\}`$ modulo $W$. For $`d=p+k+1`$,

```math
|\{y:k_y\le k\}|\ \le M\left(\sum_{j=0}^{\min(k,M)}\binom Mj\right) (1+d+d\,2^{\sqrt{2d}}). \qquad (8)
```

Choose the wall index and at most $k$ changed rows giving a basis modulo $W$. For each choice (5) puts the normals in one subspace of dimension at most $d$. On any family of such $y$, the rank of evaluations of degree at most two is at most $d$, since these monomials are linear readings of $`v_y`$.

For completeness, greedily retain independent monomial evaluations in increasing graded lexicographic order on this family. The resulting subsets are downward closed. If a monomial is dependent on earlier ones, multiplying by an absent variable preserves the dependence on earlier terms after reduction to squarefree form. The basis size is the family size since all point indicators are polynomials. There are at most $d$ singletons and at most $d$ pairs. Higher sets are cliques of the graph of retained pairs. Remove vertices of minimum degree successively. Every removal has at most $`\sqrt{2d}`$ later neighbors since minimum degree $b$ needs at least $`b(b+1)/2`$ edges. Charge each clique to its first vertex and an arbitrary subset of later neighbors. This proves (8).

Consequently for any fixed $`\eta\gt0`$, $`p\le(1-\eta)D_n`$ and polynomial $M$, almost every individual path needs rank $`\Omega_\eta(n/\log(2M))`$ **outside** the free space. To see it, take $`k=\lfloor c n/\log_2(2M)\rfloor`$ with $`0\lt c\lt 1-\sqrt{1-\eta}`$. The log of the bound is at most $`(c+\sqrt{1-\eta}+o(1))n`$. For example, give away the span of **all** strict slots of both centers and as many further shared rows as fit this budget. Almost every probe still needs other common gates. The exceptional set may vary by path while the free subspace stays fixed.

## Deletion test and scope

Let $P$ be the reference rank of the changed rows outside $`S_0`$ in (6). For the actual first child,

```math
 M-M'\ \ge\ r_0\ \ge\ \max\{n+1,D_n+1-C(M)-P\}. \qquad (9)
```

The first term is elementary. The second would pay for cubic at small cubic records if a fixed fraction of $`D_n`$ were missing from $P$. Indeed $`M=o(m^3)`$ along those records, so $`3M/m=o(D_n)`$. The argument does not bound $P$ away from full rank. It permits almost all switching rank to reside in the very gates returned to the child. Equation (8) tests that possibility even when the exceptional positions can vary with the approach. It does not authorize deleting them.

## Evidence

The [earlier scalar and block tests](../ir-adversary/readings.md) at `58909dc040ae9ef4f75420e75187e8502a796427` restrict the dimension of an outside observation or the number of returns of a block. Neither hypothesis is used here. The [adjacent edge charge](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/adjacent.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` supplies the generic wall method. Here all $y$ use one fixed winning field, a common $J$, one reference and changes strictly on the same side. The [downward-closed basis method of Moran and Rashtchian, v3, Section 3.2](https://arxiv.org/pdf/1511.08245v3#page=8) is related to the count in (8). The elementary graded argument above supplies the needed degree control directly.

The offline academic search for `Shattered Sets and the Hilbert Function` resolved both `arxiv:1511.08245` and `doi:10.4230/lipics.mfcs.2016.70` to five citing and zero reference records per query. The arXiv 316 window ran through 2026-12-29, the CS-only S2AG snapshot was 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref links through July. These are incomplete discovery sources. Priority remains open.

Reproduce the two formal steps from the root with Lean 4.19.0. Both axiom reports give `propext`, `Classical.choice` and `Quot.sound`. The realizability arguments, polynomial and cube counts, asymptotics and application to signed graphs are hand proofs.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-opposite
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Switch.lean"
)
node graph/github_math.cjs "$d/wall.md"
```
