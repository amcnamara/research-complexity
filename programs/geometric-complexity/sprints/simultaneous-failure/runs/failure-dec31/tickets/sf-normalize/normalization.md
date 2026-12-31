# What prevents removal at the minimum cost?

**NORMALIZE · structural lower bounds · author argument for [pin](../../../../../../OBLIGATIONS.md).** The [cubic question](../../../../SPRINT.md) stays open. On a hypothetical subcubic sequence I obtain an exact balance between two families of tight multipliers. It holds after choosing the bodies once and then allowing **every** factorization within the indicated budget. The two families test opposite changes of support at the same prices as their respective comparison multipliers. Neither the prices nor the multipliers need coincide between families.

## 1. Two minimizations

Write $`C=C_n`$ for the convex hull of the $n$ bits and their distinct unordered pair products, $D=n(n+1)/2$, $R=C+Q$, and $`h_X(w)`$ for the support of $X$ at $w$. Allow all nonempty real polytopes $Q$ in these coordinates. The two lifts are fixed for every objective, count each physical inequality once per lift and allow free equations, arbitrary sharing, affine outputs and unbounded fibers. Use the following hypotheses at a large size, with the same integer $s$ throughout.

```math
 V(n)\le s,\qquad s+1\lt D^{3/2}.                                             \qquad (1)
```

There are two conclusions, possibly at different pairs.

* **Separate lifts.** Minimize the functional below over all pairs of total cost at most $s$. If desired take $s=V(n)$. Every replacement with widths $a,b$ summing to at most $s$ satisfies the balance in Section 3.
* **Joint factors.** Minimize it over all pairs with joint nonnegative rank at most $s$ on the two complete slack blocks. Every common left factor $U$ of width at most $s$ satisfies the stronger balance in Section 4. The two lifts together cost at most $2s$. This conclusion also permits a common factor formed from separate blocks with total width at most $s$ if one exists at this minimizer.

The [full matrix](../sf-matrix/proof.md) and [review](../sf-check/review.md) justify both budgets. In particular (1) makes both classes nonempty. If the desired lower bound fails, take $`s=V(n)=o(D^{3/2})`$ along a subsequence. Ruling out either of these necessary balances at those budgets would suffice for the lower bound.

## 2. A minimum attained without a diameter bound

For a finite price law $P$ define the linear functional

```math
 L_P(h)=\sum_w P(w)h(w)-h\left(\sum_w P(w)w\right).
```

All support functions give nonnegative values by convexity. Use the uniform panel laws $P$ from the [brief](../../../../SPRINT.md) with $`k=\lceil24\log_2 D\rceil`$, $m=4k$ and a separate selector $z$. Their scores are $`-(z-\sum_{i\in A}x_i)^2`$ for nonempty data subsets $A$. For each vertex $c$ of $C$, let $`P_c`$ be uniform on one outward normal for every incident facet of $C$, using a fixed normalization. Put

```math
 J(h)=\mathop{\mathrm{avg}}_{P\ \mathrm{panel}} L_P(h)
       +\mathop{\mathrm{avg}}_{c\ \mathrm{vertex}} L_{P_c}(h).
 \qquad J(X)=J(h_X).                                                           \qquad (2)
```

This ignores translations. Each law has a common maximizer in $C$, the origin for the panels, so $J(C)=0$ and $J(R)=J(Q)$. For each panel take one $`q\in Q`$ maximizing its mean price. In the common offset test use the translated columns with this same $q$. Their average offset is exactly $`L_P(h_Q)`$. The reviewed test implies

```math
                         J(Q)\gt 1-1/D.                                        \qquad (3)
```

In fact only a positive block of width at most $s$ is needed here. Its slacks on those columns are $`h_Q(w)-w\cdot q+H(c_B)(w)`$, with $`H(y)(w)=h_C(w)-w\cdot y`$. A smaller or equal mean would supply the successful rows and columns in [Section 2 of the proof](../sf-matrix/proof.md#2-a-sufficient-panel-for-the-lower-bound). In particular $`\mathrm{xc}(C)\gt s`$.

**Why control the other laws?** If $J(X)=0$, every $`P_c`$ has a common maximizer $`x_c`$ in $X$. Indeed a maximizer at the mean has zero average nonnegative deficit. The incident normals generate the normal cone, so $`x_c`$ maximizes throughout it and $`X=\mathrm{conv}\{x_c\}`$. For an edge $[c,d]$, the common wall spans $`(c-d)^\perp`$. Hence $`x_c-x_d=\lambda_{cd}(c-d)`$ with $`\lambda_{cd}\ge0`$, using the winning side for the sign.

Every two distinct binary words form an edge of $C$. Penalize wrong bits where they agree and penalize squared differences of the varying literals, complemented to agree at the first word. The resulting linear price up to a constant has just the two words as maximizers. No three vertices are collinear. Summing the three displacement equations around any triple makes all three ratios equal. Thus $X$ is a translate of $`\lambda C`$ for one $`\lambda\ge0`$. The converse follows from (2).

**Compactness with the lift cost retained.** A projected polytope with $s$ inequalities has at most $`2^s`$ vertices. Their full exposed preimages have different sets of always tight rows, also for unbounded fibers. Translate $Q$ to contain zero and list its vertices with repetitions to that bound. From any bounded sequence pass to entrywise limits. The limiting list generates the limiting hull and the sums with all target words generate its sum with $C$. Against any fixed finite prices these slack matrices converge. Nonnegative rank at most a fixed width is closed. Normalize the nonzero left columns to have sum one and put zero coefficients on unused terms. The right entries are bounded by the corresponding column sums, so a converging subsequence suffices. For separate costs pass first to fixed integer budgets. Choose the finite prices to include the **limit** relative facet normals, and impose the limit affine hulls. The factorization argument gives the claimed cost caps at the limit.

If diameters diverged at bounded $J$, divide by diameter and repeat this argument on the negative bodies alone. The limit has diameter one and $J=0$, hence is a translate of a positive multiple of $C$. Its cost at most $s$ contradicts (3) applied to the point addition. This proves boundedness on each sublevel at the fixed size. Continuity of the finitely many supports now gives a minimum in both classes. Among minima choose least sum of the coordinate widths. This second choice also attains its minimum.

Any nonpoint common Minkowski summand removed in either class must violate its cost cap. Otherwise $J$ decreases, or stays fixed while the secondary width strictly decreases. The point of (2) is that a copy of $C$ has zero primary cost, so the next identity measures only the remaining variation.

## 3. Two signed lists with exact price balance

Fix a selected minimum and a finite row set $W$ containing the facet normals of $R$, the relative facet normals of $Q,C$ and all prices and means in (2). Other rows are arbitrary. Use $W$ also for the matrix with these rows. Write $`\ell`$ for the coefficients of $J$ on $W$. For each vertex $`r_i`$ of $R$, write $`r_i=q_i+c_i`$ with $`q_i\in Q,c_i\in C`$. The summand points are unique by exposure. Each maximizes every price maximizing at $`r_i`$. In particular the lists generate the summands. Let $`I_i`$ denote the rows maximizing at $`r_i`$.

For $X=Q,R$ set $`x_i^Q=q_i`$, $`x_i^R=r_i`$. Choose **any** nonnegative left factors $`U_X`$ at the applicable cap on the columns $`h_X-Wx_i^X`$. These columns suffice since other points give convex combinations. In the joint case take $`U_Q=U_R=U`$. All products and equalities below are exact over the reals.

There exist signed row vectors $`f_i^X`$ written as columns, and nonnegative $`\gamma_i^X`$ supported on $`I_i`$, satisfying

```math
 \begin{aligned}
 U_X^\top f_i^X&\ge0,\qquad
 W^\top f_i^X=W^\top\gamma_i^X=p_i^X,\\[0pt]
 (f_i^X)^\top h_X&=(\gamma_i^X)^\top h_X=h_X(p_i^X),\\[0pt]
 d_i^X&=f_i^X-\gamma_i^X,\qquad
 \sum_i(d_i^Q+d_i^R)=\ell.
 \end{aligned}                                                               \qquad (4)
```

In particular the following two signed differences have **equal magnitude**.

```math
 \sum_i(d_i^Q)^\top h_C=J(Q),\qquad
 \sum_i(d_i^R)^\top h_C=-J(Q).                                                \qquad (5)
```

For any one-body factorization in the separate model, the other side may use its minimum cost if the sum fits. Thus a positive lift alone at the allowed cost must have a signed $f$ that is tight on $R$ and strictly overestimates $`h_Q`$ at its own price. This $f$ has a negative entry, since $`f^\top h_C\lt h_C(W^\top f)`$ is impossible for nonnegative $f$. The opposite sign is required somewhere on the negative lift. The individual terms in a separate list need not all have its aggregate sign.

**Proof.** Vary a common support vector by $`h\in\mathbb R^W`$ and both summand and sum vertices by the same $`y_i\in\mathbb R^D`$, leaving the target points fixed. Impose

```math
 \begin{aligned}
 (h-Wy_i)_w&=0 &&(w\in I_i),\\[0pt]
 h_X-Wx_i^X+h-Wy_i&\in K_X=U_X\mathbb R_+^{\,\mathrm{width}(U_X)}
                  &&(X=Q,R).
 \end{aligned}                                                               \qquad (6)
```

Every feasible change still gives an exact pair. At any price choose an old maximizing vertex $`r_i`$ and write the price as a nonnegative combination of its incident facet normals. Those rows still select $`q_i+y_i`$ and $`r_i+y_i`$ by (6). They also select $`c_i`$. So the two new hulls have exactly the required support difference everywhere, including ties. Conversely the row inequalities suffice to describe each new hull, since the same combination bounds every price with equality at a listed point. The two block widths therefore still pay for the full lifts via the slack equations. This argument also handles new coincidences, changes of affine dimension and all cross sums. No matching of physical inequalities between separate systems is assumed.

At zero change $`\ell^\top h`$ is minimal. Each finitely generated cone $`K_X`$ is polyhedral. Its dual consists of $f$ with $`U_X^\top f\ge0`$. By the normal cone formula for a polyhedron, the objective is a nonnegative combination of the active inequality forms in (6) plus unrestricted equality forms. Equivalently, for all $`h,y_i`$,

```math
 \ell^\top h=\sum_i(f_i^Q+f_i^R-\gamma_i)^\top(h-Wy_i),
 \qquad (f_i^X)^\top(h_X-Wx_i^X)=0,
```

where $`\gamma_i`$ is initially signed on $`I_i`$. This includes both signs for any linear equations in a cone description. Coefficient comparison gives the sum in (4) and price balance at each $i$ for the two lists together. Since $R$ is full dimensional, the normals in $`I_i`$ span the price space. Split $`\gamma_i`$ into two signed vectors there matching the prices separately, choosing the first and taking the remainder. For each list add the negative part of its comparison vector to **both** that vector and $`f_i^X`$. The added rows are active and $`U_X`$ is nonnegative. This preserves the difference and tightness and makes $`\gamma_i^X`$ nonnegative. Its price maximizes at both summand points. This proves (4). Evaluating the sum on $`h_Q`$ and $`h_R`$ separately proves (5) by $`h_R=h_Q+h_C`$.

## 4. What the same generators add

With a joint cap, every $`f_i^X`$ is nonnegative on **both** blocks. Each $`d_i^X`$ therefore evaluates nonnegatively on both supports, and vanishes on its own. The signs in (5) now hold term by term. The two total payments in (5) still exceed $1-1/D$ in magnitude.

There is also a version using only physical multiplier coordinates. The differences $`U^\top d_i^X`$ sum to $`U^\top\ell`$. They lie in a space of dimension at most $`\mathrm{rank}(U)-D`$. Indeed $W$ lies in the column space of $U$ by subtracting positive columns, since $R$ is full dimensional. Thus $`U^\top f\mapsto W^\top f`$ is a well-defined surjection from the image of $`U^\top`$, and every difference maps to zero. Both supports also belong to the column space. Conic elimination leaves at most $`\mathrm{rank}(U)-D`$ linearly independent differences with positive weights giving the same physical total. Absorb each weight in its two multipliers. This preserves (5), but only the equality **after** applying $`U^\top`$ in the last line of (4). Elimination follows by subtracting a multiple of a dependence until one coefficient vanishes, reversing its sign first if needed.

An input to a possible charge is therefore a pair of lists of **equal-price** changes with complementary tightness, and an exact prescribed total. There is no bound here on the amount one coordinate can carry. A proof that this balance is impossible at the cap in (1) must control reuse even when many prices select the same physical coordinate. The [panel dual](../sf-matrix/proof.md#3-exact-dual) alone does not impose the two equalities in (5).

## 5. Scope

Both minima range over arbitrary replacements **before** the challenge. A change to another minimum requires fresh lists. Claims about a designated factorization of a nonminimal pair do not follow. No improvement of the unrestricted asymptotic inequality count or priority claim is made.

**Checks and sources.** [Balance.lean](Balance.lean) checks the active-row correction in (4), the two signed sums (5) from the balance and tightness, and the individual sign given the paired slack test. Each declaration prints only `propext`, `Classical.choice` and `Quot.sound`. Attainment, incidence, the deformation, LP duality and conic elimination are hand arguments. Replay with Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-normalize
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Balance.lean")
node graph/github_math.cjs "$d/normalization.md"
```

* The rank inputs are [MATRIX](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a`, independently reviewed [here](../sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85`, and its external published input [Braun and Pokutta, revision 5, 23 June 2016, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14). That input gives rank at least $`2^{k/(8\rho)}`$ for every nonnegative subset table with disjoint and one-hit values $`\rho,\rho-1`$ for $`\rho\ge1`$. The application here uses $`\rho=2`$. The review covers the opening result only.
* [Brandenburg, Grillo and Hertrich, v2, 4 June 2026, Corollaries 5.2–5.5](https://arxiv.org/pdf/2410.04907v2#page=20) describe representatives on a fixed fan, minimality by vertex count and geometric irreducibility. [Shephard's criterion in Ardila et al., v2, Theorem 2.4](https://arxiv.org/pdf/1904.11029v2#page=5) relates fan coarsening to weak summands. Here $Q$ itself is always a geometric common summand. The restriction to paid lifts in (6) and the two signed sums in (5) concern a different resource.
* [Earlier balanced decompositions](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/finite-diameter/balance.md) at `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79` test a menu with prescribed row factors. The [selector test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/selector.md) at `86e6345adaa72ef9607c703d3154ba84b74c1f48` redistributes a total on the positive side. Equations (4)–(5) use the complete bodies at a global minimum and require a price-preserving comparison on each side.
