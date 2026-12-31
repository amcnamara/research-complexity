# One law for all decompositions of the translated slack matrix

**ENTROPY · author result for [slack](../../../../../../OBLIGATIONS.md).** The unrestricted cubic decision is open. This is a limitation on lower bounds obtained from sampling the paying term. There are two distinct conclusions.

* Even if the law can depend on the entire factorization, a uniform $h$-bit lower bound on mutual information with the term implies one signed linear inequality worth $`2^h`$ on the same full matrix. The conversion below preserves the exponent and the constant. It applies to every finite price list, with arbitrary choices of translations and arbitrary conditioning before sampling. This brings such arguments within the scope of the CERT question in the [brief](../../../../SPRINT.md).
* The simpler argument from **observed** price-column dependence, paying even a one-sided relative entropy for changing the law, can give only $`\log_2(D+2)`$ bits on the two blocks. On the translated block alone its exact supremum is $`\log_2(D+1)`$. This rules out that argument at cubic scale for every pair, including after padding and replacement.

The first conclusion uses a quantifier over **all** exact factorizations. A proof using the width promise inside its information estimate, or counting the support of the term directly, can escape it.

## Experiment and physical cost

Fix any real polytopes $`Q,R=C_n+Q`$ of the brief, with $`D=n(n+1)/2`$. Take all words and a generating list $`(q_j)`$ for $Q$. For a finite price set including the required facet normals write

```math
 S_{wj}=h_Q(w)-w\cdot q_j,\qquad T_{w,xj}=h_R(w)-w\cdot(p(x)+q_j),\qquad M=[S\mid T].
```

Each physical inequality in either lift gives one nonnegative product by support duality. Choose one feasible preimage per column and one optimal dual per price, separately for each lift. The inequality multipliers times preimage slacks sum to the support deficit because equations are exact. This works with free equations, affine outputs and unbounded fibers. Zero extension to the other block gives a decomposition of length at most $a+b$. Nothing requires shared generators. All following arguments apply to any nonzero finite nonnegative matrix $M$.

Let $E$ be its positive cells. Write a decomposition $`\mathcal D`$ as $`M=\sum_k A_k`$ with nonnegative products, and set $`z_k(e)=A_k(e)/M(e)`$ on $E$. Select a joint cell $`J=(X,Y)`$ by any law $p$ there, with $X$ the row and $Y$ the entire column label. Then draw $K$ with probabilities $`z_k(J)`$. The quantity to test, in bits, is

```math
 C(M)=\inf_{\mathcal D}\max_p I_p(J;K),\qquad
 C(M)\le\log_2\mathrm{rank}_+(M)\le\log_2(a+b)
 \quad\text{for the pair}.                                      \qquad (1)
```

For a selector $G$ drawn jointly with $J$ before the term, the rule $`K\mid J,G\sim z(J)`$ gives

```math
 I(G;K)+I(J;K\mid G)=I(J;K).
```

Hence charging both differentiation between laws and the information within them is included. Extra private randomness, conditioning on samples of earlier terms and choosing each next cell adaptively still give at most $`t\max_p I_p(J;K)`$ bits about any initial signal in the transcript of $t$ fresh term draws for this decomposition. Apply the chain rule to the draws, condition on the past and use data processing through the current cell. Side information supplied to the observer must be conditioned on beforehand or charged separately. This statement does not allow repeatedly filtering draws by their term value for free.

## A single signed test

Take a nonnegative rank-one table $A$ vanishing wherever $M$ does, with no prescribed bound on height. Call $z=A/M$ on $E$ an admissible vector and include zero. Set $`m=p\cdot z`$ and use $`0\log_2 0=0`$ in

```math
 F_p(z)=\sum_{e\in E}p_e z_e\log_2 z_e-m\log_2 m .
```

Then

```math
 \boxed{C(M)=\max_{p,\lambda}\sum_{e\in E}\lambda_e,\qquad
             \lambda\cdot z\le F_p(z)\quad\text{for every admissible }z.}       \qquad (2)
```

Here $p$ is a probability and $`\lambda`$ is real. The constraint is positively homogeneous. If the sum is $h$, the *same* coefficients give the following explicit functional on tables $A$ with ratios $z$.

```math
 L(A)=2^h\left((\ln 2)\lambda+(1-h\ln 2)p\right)\cdot z .
 \qquad L(M)=2^h,\qquad L(A)\le1\quad(0\le A\le M,\ \mathrm{rank}\,A\le1).       \qquad (3)
```

Indeed for a dominated product $`z_e\le1`$, put $`s=2^h m`$. The first sum in $`F_p`$ is nonpositive. Thus $`L(A)\le s(1-\ln s)\le1`$, including zero by continuity. The last inequality follows by concavity with maximum at one. Summing over the terms charges each exactly once. In particular $`2^{C(M)}\le\tau_+(M)`$, the self-scaled bound. This comparison uses domination by the actual entry at every cell, even when cross entries are arbitrarily large.

**Cost at the target.** To reach $`a+b\ge cD^{3/2}`$ directly by (1) it suffices to get $`h=\tfrac32\log_2D+\log_2 c`$ for every pair. Equation (3) would then give a linear certificate of that same strength. Applied after the specified padding the conclusion is $`a+2b\ge cD^{3/2}`$, hence $`a+b\ge(c/2)D^{3/2}`$. A different replacement needs its own total cost. A hypothetical subcubic budget first contradicts the charge when applied to the particular decomposition in (1).

### Why the law can be fixed first

Write $`d=|E|`$. Normalize the nonzero admissible vectors to have coordinate sum one. The resulting set $B$ is compact, by the rank minors and the support constraint. It contains every coordinate unit vector. A finite probability on $B$ with barycenter $`u=\mathbf1/d`$ represents exactly a decomposition after multiplying each atom by its mass times $d$ and restoring the cell denominators. Conversely each decomposition gives such a probability. Direct expansion gives

```math
 I_p(J;K)=\sum_k F_p(z_k)=d\int_B F_p(v)\,d\mu(v).                   \qquad (4)
```

For fixed $p$ the least value is $d$ times the lower convex envelope of $`F_p`$ at $u$. The graph on $B$ has compact convex hull, with projection the whole simplex. At the relative interior point $u$ a supporting affine minorant exists by finite-dimensional separation. Its constant can be absorbed in the sum of the coordinates. The resulting $`\lambda\cdot v`$ gives the constraint and attains the value in (2) for this $p$.

For completeness, interchanging the choices needs no bound on the number of terms. First use a finite net of laws. The vector of values (4) on that net ranges over a compact convex set, by taking the convex hull of the atoms augmented with their vectors of values and slicing at barycenter $u$. If every vector has some coordinate at least $t$, separate this set from the open box of vectors strictly below $t$ in every coordinate. The normal is nonnegative and can be normalized to a probability. Thus one weighted mean of the net scores is always at least $t$. Mutual information for the fixed channel is concave in the input law, so the averaged law itself has score at least $t$ against every decomposition. Finally $`F_p(v)`$ is jointly continuous on the compact product of the law simplex and $B$, giving uniform approximation in (4) as the net radius goes to zero. A subsequence of averaged laws converges, giving a single law attaining at least $C(M)$ against every decomposition. The reverse inequality follows by summing the constraints. Mixing decompositions in this argument uses disjoint term labels. This is where a restriction to at most a given number of labels would invalidate the proof.

### A second interpretation at the level of one guess

For a fixed decomposition, let $`Z=\sum_k\max_e z_k(e)`$. With a uniform positive-cell input, the ratio of the best probability of guessing the cell after one draw to that before the draw is exactly $Z$. For any input law the ratio is at most $Z$, by bounding $`\max_e p_e z_k(e)`$ termwise. In fact

```math
 \inf_{\mathcal D}Z=\tau_+(M).
```

Divide each nonzero product by its maximum ratio. This expresses $M$ as a nonnegative weighted sum of dominated products of total weight $Z$. Conversely any such sum gives a decomposition with sum of maximum ratios at most its weight. This uses the atomic definition of the self-scaled bound. Shannon information is at most $`\log_2 Z`$ for each law, by comparing each posterior on labels to the common reference with masses $`(\max_e z_k(e))/Z`$ and averaging relative entropy. Formula (3) gives the actual signed array from an information certificate.

## What observable dependence alone misses

Allow any row and column scaling of the matrix, normalized to give a reference law $N$ positive on the desired cells. Let $P$ be any new joint law supported there, including winner-dependent choices of translations. The reference conditional law $`B_{xy}=N(y\mid x)`$ is a stochastic matrix on its nonempty rows. Denote conditional relative entropy averaged over $`P_X`$ by $`D_P`$. Then

```math
 \begin{aligned}
 I_P(X;K)&\ge I_P(X;Y)-D_P(P_{Y\mid X}\Vert B)\\[0pt]
 &=\mathbb E_P\log_2\frac{B_{XY}}{P_Y(Y)}\le\log_2\mathrm{rank}\,M .
 \end{aligned}                                                     \qquad (5)
```

**Lower-bound rule.** Under $N$ the variables $X,Y$ are independent given $K$ by separate scaling. Under $P$ use the same channel from the cell. Relative entropy of the two triples conditional on $X$, averaged under $P$, is exactly the penalty in (5). Expanding in the other order gives

```math
 D_P(P_{Y\mid X}\Vert B)
 =D_P(P_{K\mid X}\Vert N_{K\mid X}) + I_P(X;Y\mid K)
   +D_P(P_{Y\mid K}\Vert N_{Y\mid K}).
```

Here the last divergence averages over $`P_K`$. Apply the chain rule for $`I_P(X;Y,K)`$. In particular the gap between the left information and the score is the two nonnegative divergences involving the hidden term plus $`I_P(X;K\mid Y)`$. The ceiling applies only to the score.

**Ceiling.** By Jensen the score is at most $`\log_2\sum_y\max_x B_{xy}`$. For each column copy a maximizing row into the row indexed by that column of a square matrix. It is stochastic with this sum as trace and rank at most $`\mathrm{rank}\,M`$. Its eigenvalues have modulus at most one and the number of nonzero eigenvalues with multiplicity is bounded by rank. This proves (5), also after swapping the sides. The ceiling persists for weighted conditional averages, for full joint relative entropy in place of the one-sided penalty and for correlated experiments on tensor powers after dividing by the number of copies, by multiplicativity of ordinary rank.

The columns of $M$ lie in the span of the $D$ price coordinates and $`h_Q,h_R`$. For $T$ alone only $`h_R`$ is needed. The latter ceiling is sharp for **every** pair. Indeed $R$ is full dimensional since zero, singleton words and two-bit words already affinely span for $`C_n`$. A full flag of faces of $R$ from the empty face to $R$ gives a triangular positive diagonal of length $`D+1`$ in $T$. At each inclusion choose a vertex in the larger face outside the smaller and a facet containing the smaller and missing that vertex. This uses the facet intersection description, including the empty intersection of all facets as a set of points in a positive-dimensional bounded polytope. These vertices occur among the generating sums. Each row vanishes on earlier vertices. Restrict to this square, scale successive columns by $`1,\epsilon,\ldots,\epsilon^D`$ and normalize rows. As $`\epsilon\downarrow0`$ the diagonal probabilities approach one. Uniform mass on the diagonal in (5) therefore approaches $`\log_2(D+1)`$. Restrictions are zero scalings. No information about the particular lift was used.

In fact those diagonal cells have disjoint paying-label supports, since no product can pay two of them. Thus $`C(T)\ge\log_2(D+1)`$. The unresolved step is to obtain another $`\tfrac12\log_2 D-O(1)`$ bits on the full matrix, or to use a different charge on the support itself.

## Adverse tests and scope

A single term has the form $`u(w)v(x,j)`$. Reading it at $`j=j(w)`$ can have arbitrary ordinary rank across the new indices $`(w,x)`$. Nothing in (2) factorizes that reading. All products are tested on the original cells with the entire translated column label. The [earlier triple test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/reports/2026-12-31-003313-triples.md) and [all-translations control](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md), as read at `7640c81f7cd1f9186b8feccc37c0f4814f85907b`, distinguish profile rank and actual width. A restricted table already admitting quadratic width cannot yield cubic cost by any choice of laws in (1). With a point for $Q$, ordinary rank still has the same ceiling even though the hard slack table survives. The [reviewed grouped implication](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) at the same revision uses restrictions on the hidden products beyond (5).

## Verification and attribution

[Capacity.lean](Capacity.lean) checks the tangent estimate, dominated-product inequality and total count from the dual inequalities and the partition of each cell. It uses $`a=h\ln 2`$ and weights $`w=(\ln 2)\lambda`$. Lean 4.19.0 with trust zero and warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. Minimax, information identities, the trace estimate and the polytope application are hand arguments.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-entropy
(cd lean &&
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$d/Capacity.lean")
node graph/github_math.cjs "$d/capacity.md"
```

[Braun, Jain, Lee and Pokutta, ECCC TR13-158 revision 3, Proposition 5.2](https://eccc.weizmann.ac.il/report/2013/158/revision/3/download/#page=15) give a dual for common information of a fixed matrix law. Here the denominator stays fixed as the cell sampling law varies freely, including laws chosen after the decomposition. [Fawzi and Parrilo, v1, Definition 2 and equation (8)](https://arxiv.org/pdf/1404.3240v1#page=6) give the self-scaled certificate. [Issa, Wagner and Kamath, v1, Theorem 1](https://arxiv.org/pdf/1807.07878v1#page=7) give the finite channel formula for maximal leakage. The ratio here uses the channel from positive cells to terms. [Pokutta's comparison](https://lemmata.iol.berlin/common-information-hsb) concerns a different normalization, using the **largest** entry for every product. The statements above are derived here, with priority open.
