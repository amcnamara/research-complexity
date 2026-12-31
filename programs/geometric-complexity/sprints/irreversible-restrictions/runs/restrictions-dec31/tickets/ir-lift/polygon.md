# One polygon survives every short restriction of both bodies

**LIFT · author argument for [faces](../../../../../../OBLIGATIONS.md).** The [sprint](../../../../SPRINT.md) remains Open. This counterexample concerns reductions that keep the two projected faces as the new bodies. It works even if both descriptions are independently minimized before **and** after restriction. The last section gives the much cheaper child available here when the bodies themselves may change.

## Statement

Use $`p_m(x)`$ for the singles and all distinct unordered products of a binary word and $`C_m=\mathrm{conv}\{p_m(x)\}`$ in dimension $`D_m=m(m+1)/2`$. Start with **any** nonempty polytopes $Q,R$ satisfying $`R=C_m+Q`$, given by real lifts with $a,b$ inequalities, respectively. Equations are free. Fix $`1\le K\le c\log_2 m`$ for any fixed $`c\gt0`$ and take $m$ sufficiently large. Let $T$ be any polygon of ordinary extension complexity $H$.

There exists **one** polytope $W$ with a lift using at most $`H+B`$ inequalities, where $`B=O(mK\,6^{5K+3})`$ is independent of $T,a,b$. For each $`Y\in\{Q,R\}`$, set $`Y^*=Y+W`$. Then $`R^*=C_m+Q^*`$. For **every** price $q$ at which at least $`2^{m-K}`$ words maximize on $`C_m`$ and **every** linear map $P$ of rank at least $`D_{m-K}`$,

```math
 H\ \le\ \mathrm{xc}\big(P F_{Y^*}(q)\big)
 \ \le\ \mathrm{xc}(Y^*)\ \le\ \mathrm{xc}(Y)+H+B .                 \qquad (1)
```

In fact a face of $`P F_{Y^*}(q)`$ has a linear image equal to a translate of $T$. This is simultaneous for $Q,R$. Exposing prices and maps may be chosen after seeing both new bodies and lifts. Projections need not retain designated coordinates.

The hypotheses hold whenever $`P F_{C_m}(q)=C_{m-k}`$ for $`0\le k\le K`$. Each binary word is a vertex by the singles, an image cannot gain vertices, and zero, singletons and doubletons give full affine dimension. The same conclusion holds with translations and for successive common exposed faces and projections with that final target. Pull each new objective back through the preceding maps. On finitely many vertices, lexicographic maximization is a single sufficiently separated positive weighted sum, simultaneously on all three polytopes. The final map is the composition. This observes one descendant, with no addition of charges on alternative descendants.

## 1. Price forms that vanish at every large face

Put $`r=5K+3`$ and $`d=D_m-D_{m-K}`$. Take $`3(d+1)`$ sets $I$ of $r$ labels whose **pair** coordinates are disjoint. Greedy choice works. A uniform $r$-set hits any of the previously used pairs with probability at most $`3(d+1)\binom{r}{2}^2/\binom{m}{2}=o(1)`$. Split the sets into three groups indexed by $`j=0,1,2`$.

For each $I$ list all quadruples of binary strings on $I$ with $`a'+b'=c'+e'`$ coordinatewise over the integers and distinct unordered pairs of strings, allowing repetition within a pair. There are at most $`6^r`$ quadruples. For each, form the linear functional $`\ell`$ on prices with pair coefficients

```math
 a'_i a'_h+b'_i b'_h-c'_i c'_h-e'_i e'_h,\qquad i\lt h\text{ in } I,
```

and zeros elsewhere. This functional is nonzero. The common sum fixes both bits at every coordinate where it is zero or two. At the remaining coordinates each pair of words has opposite bits. The pair products summed over the two words tell which of those coordinates agree in the first word. That determines the words up to a simultaneous interchange.

For every price $q$ in (1), some setting outside $I$ leaves at least $`2^{r-K}`$ optimizing strings on $I$ by averaging. Their unordered pairs with repetition outnumber the $`3^r`$ possible sums since $`2^{2(r-K)}/2\gt 3^r`$. A collision of sums gives one of the listed forms. Adding the two optimal scores and subtracting the other two cancels the singles, the outside terms and the cross terms. Hence

```math
 f_I(w)=\min_{\ell\ \mathrm{listed\ on}\ I}|\ell(w)|,\qquad f_I(q)=0 .
```

Choose once and for all a vector $`u_I`$ supported on the internal pairs of $I$ outside all its listed kernels. Write $`U_j`$ for the span of these vectors in group $j$ and $`f_j=\sum_{I\text{ in }j}f_I`$. The three spaces have disjoint coordinate supports and dimension $`d+1`$ each. For $`v_j=\sum_{I\text{ in }j} x_I u_I`$ the right derivative is

```math
 f'_j(q;v_j)=\sum_{I\text{ in }j}|x_I|\min_{\ell\text{ on }I,\ \ell(q)=0}|\ell(u_I)| .               \qquad (2)
```

Indeed only zero forms can minimize sufficiently near $q$. Every weight is strictly positive. Thus for $`V=\mathrm{im}\,P^\top`$ we can choose $`v_j\in V\cap U_j`$ nonzero and normalize to derivative one. For all $`s=(s_0,s_1,s_2)`$ in the positive octant and $`v(s)=\sum_j s_jv_j`$, the derivatives of the three sums are precisely $s$. For fixed $s$ the values at $`q+\epsilon v(s)`$ equal $`\epsilon s`$ for all sufficiently small $`\epsilon\gt0`$. Importantly, **each** absolute value and each intermediate minimum in a group has derivative linear in its own $`s_j`$ there, including at persistent ties. This follows from positive homogeneity of the directional derivative in that one direction.

## 2. Preselect ratios for all future projections

The old support functions may still bend on this octant. Before seeing $q,P$ or the $`v_j`$, list all differences $g$ of vertices within $Q$ and within $R$, acting as linear forms. The list is finite and is used only to choose real coefficients. Set $`L=3(d+1)`$. For $`x\in\mathbb R^L`$ giving the coefficients of all three $`v_j`$ in the fixed bases, write

```math
 A_g(t)x=g(v_0)+t\,g(v_1)+t^2g(v_2).
```

There exist $L$ positive, strictly increasing numbers $`t_i`$ so that for every nonzero $x$ at least one $i$ satisfies

```math
 A_g(t_i)x=0\ \Longrightarrow\ g(v_0)=g(v_1)=g(v_2)=0\qquad\text{for every listed }g.              \qquad (3)
```

To choose the next number, consider all spans of subsets of the previously sampled **rows**, across all $g$. Include the zero span. For each such span and each curve $`A_g`$ not wholly in it, avoid the finitely many parameters at which it meets that span. A linear functional annihilating the span detects a nonzero polynomial of degree at most two. Only finitely many parameters are excluded, so even an increasing rational choice is possible.

If every sample failed (3) for a fixed $x$, select one offending row at each sample. All selected rows annihilate $x$. Each successive curve escapes the span of its predecessors since its pairing with $x$ is a nonzero polynomial. Hence the $L$ selected rows would be independent in the hyperplane annihilating $x$, a contradiction. This argument allows the projection to depend on all sampled numbers.

At a successful $i$, both functions $`s\mapsto h_{F_Y(q)}(v(s))`$ are linear on some open neighborhood of $`s^*=(1,t_i,t_i^2)`$. All vertex comparisons there are either strict or identical on the entire three-dimensional parameter space.

## 3. Use one copy of the polygon

For $`j=1,2`$, make a continuous piecewise linear function of a scalar with zeros at $`t_i^j`$. Near the $i$-th zero take the line of slope $`(-1)^i`$ through that zero. Adjacent lines meet at the midpoint of their two zeros. Join them there, extending the outer lines indefinitely. Use its homogeneous version on inputs $`(f_0,f_j)`$. Concretely multiply the constant term by $`f_0`$, use $`f_j`$ for the linear term and use a hinge $`[f_j-\mu f_0]_+`$ times the slope change for each midpoint $`\mu`$. This works also at $`f_0=0`$ by continuity.

Write $`\psi=(\psi_1,\psi_2)`$ for the resulting two outputs on the original prices. They vanish at every $q$ in (1). Near $`s^*`$ their directional derivatives along $`v(s)`$ are

```math
 J_i(s)=(-1)^i(s_1-t_i s_0,\ s_2-t_i^2s_0).                       \qquad (4)
```

All intermediate hinges have linear derivatives there. Those within a group were checked in (2), and no midpoint of either corresponding list occurs at the chosen ratios.

Here is the complete cost of coupling the outputs to $T$. Implement each absolute value as two positive parts added together, each binary minimum by subtracting one positive part from its first argument, and the two scalar functions as above. Keep all hinges once in topological order,

```math
 z_i=w\cdot u_i+\sum_{h\lt i} A_{ih} r_h,\qquad r_i=[z_i]_+,\qquad
 \psi=\sum_i c_i r_i .
```

Here $`u_i`$ are raw linear coefficients, distinct in notation from the test vectors indexed by label sets. There are no direct raw terms in the two outputs with this implementation. There are at most $`N=3L\,6^r+2(L-1)`$ hinges. The matrix is strictly lower triangular. The following is a variable right side version of the [triangular construction](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/uniform-cost/cubes.md).

Use an $H$-row lift of $`y\in T`$ and impose, in reverse order on the hinge indices,

```math
 0\le p_i\le b_i+c_i\cdot y+\sum_{h\gt i}A_{hi}p_h,
 \qquad W\text{ has output }\sum_i u_i p_i .
```

Choose the constants backwards to make every width at least one for every feasible suffix. If the absolute value of the nonconstant part is bounded by $`M_i`$ using bounded $T$ and the preceding suffix bounds, take $`b_i=1+M_i`$ and then $`p_i\le1+2M_i`$. Hidden unbounded fibers in the description of $T$ have no effect. This gives a nonempty bounded image at cost $`H+B`$ with $`B=2N`$ an upper bound on the additional rows.

Optimizing first over $`p_1`$, then $`p_2`$ and so on for fixed $y$, the coefficient at step $i$ is exactly $`z_i`$. Selecting the upper endpoint when positive and zero otherwise adds $`(b_i+c_i\cdot y)r_i`$ to the constant and supplies the displayed updates for later coefficients. Maximizing over $y$ yields

```math
 h_W(w)=b\cdot r(w)+h_T(\psi(w)).                               \qquad (5)
```

The vector $b$ of offsets here is unrelated to the original positive row count. This argument allows real coefficients and gives no generation time or bit bound.

## 4. Extract an exact polygon after projection

Fix the permitted $q,P$ and take the normalized directions in (2). Pick any $`w_j`$ with $`P^\top w_j=v_j`$ and put $`w(s)=\sum_j s_jw_j`$. For a polytope, the one-sided support derivative equals the support of the whole exposed face, since all losing vertices stay below the winners for sufficiently small steps in each fixed direction. Thus for $`Z=P F_{Y^*}(q)`$, on the neighborhood from (3) and (4),

```math
 h_Z(w(s))=\lambda_Y(s)+h_T(J_i(s)).                              \qquad (6)
```

Indeed the derivative of the old support is linear there, and so is the derivative of the first term in (5). Their sum defines $`\lambda_Y`$. The second term in (5) differentiates at input zero by positive homogeneity, using $`\psi(q)=0`$.

Now expose $Z$ at $`w(s^*)`$. Put $`e(u)=(-1)^i(0,u_1,u_2)`$. For **every** $`u\in\mathbb R^2`$, take the derivative in (6) at $`s^*`$ along $`e(u)`$. Since $`J_i(s^*)=0`$ and $`J_i(e(u))=u`$,

```math
 h_{F_Z(w(s^*))}(w(e(u)))=\lambda_Y(e(u))+h_T(u).
```

The transpose of $`u\mapsto w(e(u))`$ therefore sends this single face onto a translate of $T$, by uniqueness of support functions. The extra exposure is a test of the cost of $Z$. It is never counted as a reduction to the child. Pulling back an exposing equation and composing a projection work with **any** lift, yielding (1).

## 5. Consequences for deletion and for redesign

Polygons exist at each integer cost $`H\ge3`$. Start with a triangle and repeatedly cut off one vertex with one inequality, increasing the number of vertices by one each time. The cost starts at three, increases by at most one per step and is unbounded because an $s$-inequality lift has at most $`2^s`$ exposed faces. The latter bound follows by recording the rows tight throughout the preimage of each image face. The triangle lower bound also follows by pulling back its three edges, whose three nonempty sets of tight rows after dropping global equalities are pairwise incomparable. Thus the cost takes every indicated value even if some steps decrease it.

Let $M$ be the combined count of any lifts of $`Q^*,R^*`$ costing at most the construction budget, including minimum lifts of these bodies. Put $`E=a+b+2B`$. Then $`2H\le M\le 2H+E`$, using $q=0$ and the identity as well. Any replacement lifts for **the two projected faces** cost at least $`2H`$ together. In particular the total number of rows forced tight throughout the two lifted faces is at most $E$, since each such inequality could become a free equation. The bound still holds for any further savings that preserve the two child bodies, even via different preimages. Adding arbitrary free lines to the parent lifts does not affect it.

Take $`H\ge m^2 E`$. Then *every* such child has net fractional saving at most $`E/(2H)\le1/(2m^2)`$, simultaneously for $`1\le k\le K`$. This misses (2) of the brief even for loss $`1/m`$, hence for every fixed degree $`A\ge4`$, cubic, near cubic and any fixed positive fraction. For near cubic, $`f(x)/x=x^2/\log_2^2(2x)`$ is eventually increasing. For fixed $c$, the overhead is polynomial, so **if** a polynomial pair exists this example can be kept polynomial, with potentially higher degree. Unconditionally one may start with the point and the simplex lift over all words. No small unrestricted pair is assumed to exist for the theorem.

**Full redesign reverses the example.** For the very same $q,P$ giving the child, retain $`P F_Q(q),P F_R(q)`$ from the original pair. One exposing equation per original lift suffices. The projected sum identity holds for every child price, at cost at most $`a+b`$ together. This removes the common term in full, saving at least $`2H-a-b`$ from the displayed $M$. In fact adding $W$ was never necessary in a minimum pair for this choice of $H$. Both the counterexample and its repair are statements about representations. They leave the record test for $`V(m)`$ open.

A quantitative distinction survives for partial changes. If one keeps the identity $`Z=Z'+S`$ on each side by stripping a common summand $S$, the polygon test gives $`\mathrm{xc}(Z')\ge H-\mathrm{xc}(S)`$ by the product lift. A small ordinary description of the stripped summand can account for at most twice that cost beyond $E$. There is no fee in the model for forgetting a large summand. The construction above illustrates exactly that freedom.

**Sources and scope.** At revision `81a9c69df9ff40ecefe28213ffb707354b12f65e` compare the [earlier common addition](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md), the [packing of shadows](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/negative-winners/packing.md) and the [reviewed triangular representation](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md). The first protects geometric variation, the second counts local winners for prices leaving a subcube, and the third uses two fixed caps. Here a single polygon moves multiple right sides. The conclusion is an ordinary extension complexity lower bound for each term through arbitrary high-rank projections at all large ties. The argument is by hand, without independent review or a priority claim.
