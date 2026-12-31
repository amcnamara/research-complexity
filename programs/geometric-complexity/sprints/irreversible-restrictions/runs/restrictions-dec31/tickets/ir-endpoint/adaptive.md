# A common summand that one inherited reweighting cannot erase

**LIFT · author counterexample to a universal deletion rule.** The exposing prices, projections, LP multipliers and preimages may all be chosen after seeing the lifts. The conclusion concerns one simultaneous change in [the endpoint test](endpoint.md) at `e1229508505ac236489668106367492f88d2978b`, after an arbitrary path of exposures and projections. The same bodies have other presentations where one change does erase the summand. The [unrestricted rate](../../../../SPRINT.md) remains Open.

## Statement

Let $`C_m`$ display binary words by all singles and distinct pair products, taking their convex hull in $`D_m=m(m+1)/2`$ coordinates. Take **any** nonempty $Q$ with $`R=C_m+Q`$ and respective real lift counts $a,b$. Fix $`1\le l\le c\log_2 m`$ for fixed $`c\gt0`$, with $m$ sufficiently large. Let $T$ be any polygon of ordinary extension complexity $H$. Put

```math
 d=D_m-D_{m-l},\quad r=5l+3,\quad L=4(d+1),\quad
 N=3L\,6^r+3(L-1),\quad E=a+2b+6N+3 .
```

There is one polytope $U$ and a pair of lifts of $`Q+U,R+U`$ of total cost $`M_*\le 2H+E`$ with the following property.

1. Choose any path of whole common exposed faces and linear projections leaving $`C_n`$ for $`n=m-k`$, $`0\le k\le l`$. Carry the two formulations along. Turn all $f$ forced inequalities into equations, including any forced on an earlier step. They are counted only once.
2. On the inherited systems choose **any** table in (1) of the endpoint test. Optimize over all nonnegative joint reweightings, including every coincident coordinate and every zero product.

Every resulting pair needs at least $H$ inequalities on **each side**, even with fresh lifts of those resulting bodies. In particular

```math
 f+\tau\le M_*-2H\le E .                                             \qquad (5)
```

Thus the obstruction addresses endpoint multiplicity itself. It applies without any bound on the dimension of the reweighting space. The amplification parameter $H$ does not enter $E$.

## 1. A three-dimensional price calculation

We give the details extending the [previous polygon construction](../ir-lift/polygon.md) at `19cd08a93472671078e63a78225439d24f1a0d5f`. This time use the pyramid
```math
 \Pi=\mathrm{conv}\big(\{(0,y):y\in T\}\cup\{(1,0,0)\}\big).
```
Write $`\xi=(t,z)\in\Pi`$ with $`z\in(1-t)T`$. The coordinate $t$ is the apex mass.

On a finite path each new price pulls back through previous linear maps. The nested optimizers correspond to lexicographic maximization. A single positive sum of the pulled-back prices with sufficiently separated weights gives the same terminal faces, by finiteness of the three lists of projected vertices in the **original** spaces. This works simultaneously on $`C_m,Q+U,R+U`$. Pullback equations enforce the whole terminal preimages. Denote the combined price by $q$ and final map by $P$. Then $`P F_{C_m}(q)=C_n`$. The number of winning words is at least $`2^{m-l}`$, since each displayed word is a vertex by its singles and projection cannot increase the number of vertices. The rank of $P$ is at least $`D_{m-l}`$, since zero, singletons and doubletons give the full affine dimension. We will use only these two bounds to construct a price region. Everything defining $U$ is chosen before $q,P$.

**Zero forms.** Greedily choose $L$ sets $I$ of $r$ labels whose internal pairs are disjoint. A random next set meets an earlier pair with probability at most $`L\binom r2^2/\binom m2=o(1)`$. Partition the sets equally among four groups indexed by $`j=0,1,2,3`$. For each $I$ take all differences of two distinct unordered pairs of strings on $I$ with identical coordinatewise integer sum. Use as price form the difference of their summed pair products, zero off the internal pairs. There are at most $`6^r`$ such forms. Each is nonzero. Among positions with sum one, the summed products record which bits of the first string agree, determining it up to interchange. The other bits are fixed.

One outside assignment leaves at least $`2^{r-l}`$ optimizing strings by averaging. Since $`2^{2(r-l)}/2\gt3^r`$, two different pairs have equal sum. The outside and cross terms cancel on subtracting the two pairs of scores. Some listed form $a$ therefore vanishes at $q$ on each set. Form the functions
```math
 f_I(w)=\min_a |a(w)|,\qquad f_j(w)=\sum_{I\text{ in group }j} f_I(w).
```
Fix vectors $`u_I`$ supported on their internal pairs and avoiding all listed kernels there. Each group span has dimension $`d+1`$ and so contains a nonzero $`v_j\in\mathrm{im}\,P^\top`$. For $`v_j=\sum x_Iu_I`$ the right derivative of $`f_j`$ at $q$ is
```math
 \sum_I |x_I|\min_{a(q)=0}|a(u_I)|\gt0 .
```
Normalize it to one. For $`v(s)=\sum_{j=0}^3s_jv_j`$ with all $`s_j\gt0`$, $`f_j(q+\epsilon v(s))=\epsilon s_j`$ for sufficiently small $`\epsilon\gt0`$ at each fixed $s$. Every internal comparison on a group has constant sign or a persistent tie as $s$ varies there, for sufficiently small steps. Its only varying argument is a positive multiple of that one group direction.

**Preselect the centers.** Include all vertex differences $g$ within $Q$ and within $R$. With $x$ the vector of all $L$ coefficients of the $`v_j`$, the rows $`A_g(t)`$ are defined by
```math
 A_g(t)x=\sum_{j=0}^3 t^j g(v_j).
```
Choose $L$ increasing positive numbers $`t_i`$ so that for every nonzero $x$ at least one $i$ has
```math
 A_g(t_i)x=0\quad\Longrightarrow\quad g(v_j)=0\text{ for every }j
 \qquad\text{for all }g.                                             \qquad (6)
```
To choose each next number, consider every span of subsets of previously sampled rows, including the zero span. For each curve not contained in the span avoid its finitely many intersections, by a linear functional annihilating the span and giving a nonzero polynomial of degree at most three. If every sample failed for one $x$, the offending rows chosen in order would be independent, since each new curve has a nonzero pairing polynomial with $x$ while all earlier selected rows annihilate $x$. This would put $L$ independent rows in a hyperplane. Only the parameter choice depends on the original vertices. No generation time or bit bound is needed.

**Hinge outputs.** For $`j=1,2,3`$, define a scalar piecewise linear function with zeros $`t_i^j`$ and slopes $`(-1)^i`$ there. Join successive lines at the midpoint of their two zeros, extending the end lines. Homogenize on $`(f_0,f_j)`$ by multiplying the intercept of the first line by $`f_0`$, using its slope times $`f_j`$ and adding slope changes at the midpoints $\mu$ times $`[f_j-\mu f_0]_+`$. Call the three outputs $`\psi`$. They are zero at $q$. Near a successful center $`s^*=(1,t_i,t_i^2,t_i^3)`$ the one-sided derivative is
```math
 \psi'(q;v(s))=J(s)=(-1)^i(s_1-t_i s_0,\ s_2-t_i^2s_0,\ s_3-t_i^3s_0).
```

Use two positive parts for each absolute value and one for a binary minimum. There are at most $N$ hinges including the midpoints. List them in topological order
```math
 z_i(w)=w\cdot u_i+\sum_{h\lt i}A_{ih}r_h(w),\qquad
 r_i(w)=[z_i(w)]_+,\qquad \psi(w)=\sum_i c_i r_i(w).
```
Here $`z_i`$ are scalar gaps, distinct from the plane coordinate $z$, and $`u_i`$ denote raw coefficient vectors. On a neighborhood of $`s^*`$ the signs of **all** gaps at $`q+\epsilon v(s)`$ are fixed, including persistent zeros, for sufficiently small positive $\epsilon$ for each $s$. This follows from the group comparison property and the strict separation of the ratios from the midpoints. The maximizing vertices of $Q$ and $R$ there are likewise fixed by (6) and finiteness. In particular the derivatives of their supports and of all hinge values are linear functions of $s$ locally. Persistent ties are allowed.

## 2. A lift in which every apex slack can be tested

Use the variable right sides of the earlier construction. For fixed $`\xi\in\Pi`$ let
```math
 0\le p_i\le B_i(\xi,p)=b_i+c_i\cdot\xi+\sum_{h\gt i}A_{hi}p_h,\qquad
 U\text{ has output }\sum_i u_i p_i.                               \qquad (7)
```
Choose offsets $`b_i`$ backwards so that every width is at least one on every feasible suffix for every $\xi$. Compactness at each step gives this and bounds all variables. Allowing $\xi$ to range over the pyramid gives a polytope $U$. Eliminating $`p_1,p_2,\ldots`$ in order updates the next coefficients precisely by the gap rule. The support at fixed $\xi$ is $`b\cdot r(w)+\xi\cdot\psi(w)`$. Each maximizer chooses fraction $`p_i/B_i`$ equal to one for a positive gap, zero for a negative gap and arbitrary in $`[0,1]`$ at a tie. Conversely those choices give the whole optimum. The common output support is
```math
 h_U(w)=b\cdot r(w)+h_\Pi(\psi(w)).
```

Select bounded lifts for $Q,R,T$ within the stated counts. One may use the support-slack formulations on relative facets with all unused multiplier columns dropped, as in [the endpoint example](endpoint.md#making-4-an-inherited-table). Use a homogenized $H$-row lift of $T$ at mass $`1-t`$ for $z$. At mass zero the lifted variables and all $H$ slacks vanish. The negative system is the product of the $Q$ lift and (7) with that polygon lift and $`t\ge0`$. Nonnegativity of $`1-t`$ follows from the bounded nonconstant polygon lift by the same mass argument as in the example. This costs at most $`a+2N+H+1`$.

For the positive system start with the $R$ lift and (7). Denote the combined list of at most $`b+2N`$ slacks by $`s_i`$ after dividing them by a fixed constant large enough that their sum is strictly below one on the whole feasible set. Append the complementary slack $`s_0=1-\sum_i s_i`$. Replace all of their nonnegativity constraints by
```math
 \alpha_i,\beta_i\ge0,\qquad \alpha_i+\beta_i=s_i,\qquad
 \sum_i\alpha_i=t,\qquad \sum_i\beta_i=1-t,                           \qquad (8)
```
including index zero. Keep (7)'s output and the original $R$ output added together. Keep the polygon lift at mass $`1-t`$. Every old point has a split by taking $`\alpha_i=t s_i`$. Conversely (8) enforces all old inequalities and both mass signs. There is no separate inequality for $t$. Thus the cost is at most $`2(b+2N+1)+H`$, giving the stated total. Free hidden lines can be added to either formulation.

## 3. An exposed pyramid after an arbitrary projection

On the chosen child write
```math
 Y=P F_{Q+U}(q),\qquad X=P F_{R+U}(q)=C_n+Y .
```
Lift the normalized directions to $`P^\top w_j=v_j`$ and put $`w(s)=\sum s_jw_j`$, $`w_*=w(s^*)`$. The support of a projected face is the right derivative of the old support along the pulled-back price. This holds even at ties, since at any fixed direction all losing vertices stay below the winners for sufficiently small steps. Near $`s^*`$ the support formulas give
```math
 h_X(w(s))=\ell_X(s)+h_\Pi(J(s)),\qquad
 h_Y(w(s))=\ell_Y(s)+h_\Pi(J(s)),                                   \qquad (9)
```
where both $\ell$ terms are linear. In particular the target support is linear on this neighborhood. The offsets in $`b\cdot r`$ are the vector of offsets of (7), independent of the old row count $b$.

For $`u\in\mathbb R^3`$ put $`e(u)=(-1)^i(0,u_1,u_2,u_3)`$ for the successful sample index $i$, and define $D$ by $`D^\top u=w(e(u))`$. Take the right derivative in (9) at $`s^*`$ along $`e(u)`$. Since $`J(s^*)=0`$ and $`J(e(u))=u`$,
```math
 D F_X(w_*)=a_X+\Pi,\qquad D F_Y(w_*)=a_Y+\Pi ,                       \qquad (10)
```
with translations from the two linear forms. These are tests of the child costs. They incur no additional reduction of the target.

Take any permitted reweighting. Denote the new pair by $`Y',X'`$ and the primed point corresponding to an old positive vertex $`x_j`$ by $`x'_j`$. Every old price selecting $`x_j`$ still selects $`x'_j`$, by the incident cone argument for (1). Consequently $`D F_{X'}(w_*)`$ has support linear on every vertex cone of $\Pi$. To see this, for any vertex of the first image in (10) choose an old vertex over it in $`F_X(w_*)`$. For each $u$ in that vertex cone, $`w_*+\delta D^\top u`$ selects the same old vertex for all sufficiently small $`\delta\gt0`$. Hence its primed point wins there and at $`w_*`$. Taking the derivative proves the assertion on the **whole** cone. It does not require the projection to be injective on the old face.

By the [triangle argument](../ir-contraction/pyramid.md#what-every-endpoint-costs) the new positive image is a translate of $`\lambda\Pi`$ with $`\lambda\ge0`$. The new negative image has the same scale, since $`h_{X'}-h_{Y'}=h_{C_n}`$ and the derivative of this difference on the test space is linear by (9). If $`\lambda\gt0`$, both bodies cost at least $H$ by taking the exposed face, projecting and taking the base. These operations use only equations and output maps. We must rule out $`\lambda=0`$.

## 4. Testing every slot of an apex column

Use $`u_A=(1,0,0)`$ and $`u_B=(-1,0,0)`$ in the three price coordinates. The first exposes only the apex in $\Pi$, the second the **whole** base. Take prices
```math
 w_A=w_*+\delta D^\top u_A,\qquad w_B=w_*+\delta D^\top u_B
```
for sufficiently small $`\delta\gt0`$ so that (9) applies and ordinary one-sided face selection at $`w_*`$ holds for the old and new bodies. Choose any vertex $`x_j`$ of $X$ optimal at $`w_A`$ and the preimage used by the table. Under the putative collapse $`\lambda=0`$, the primed point $`x'_j`$ maximizes at $`w_B`$. Indeed it lies on the new face at $`w_*`$ and all points of that face have the same $D$ image.

For sufficiently small positive $\epsilon$, every feasible preimage at this column maximizes on the parent at $`q+\epsilon P^\top w_A`$. The maximization is over the whole parent lift by lexicographic selection on its bounded image. At that price the pyramid coefficient in (7) is exactly $`\epsilon\delta u_A`$ by the linear region calculation. Thus $`t=1`$ at every such preimage. Its only possibly positive slacks in the **entire** positive system are the $`\alpha_i`$ in (8). This also holds after stripping the forced rows. Fix any $i$ positive there.

**Build a base optimizer.** Keep the selected point of the original $R$ lift. Keep every fraction $`p_h/B_h`$ of the selected point, including those at persistent ties. Change the pyramid coordinate to $`(0,y)`$ with any $`y\in T`$, choose a polygon preimage and recompute the $p$ variables backwards at those fractions. Take all $`\alpha`$ zero. The $R$ maximizers and hinge signs are unchanged between the two nearby directions by Section 1. The new pyramid coefficient at $`q+\epsilon P^\top w_B`$ is $`\epsilon\delta u_B`$. The resulting point is optimal there. It is feasible for the restricted system at $q$, since the old $R$ point is optimal at $q$, every strict hinge at $q$ retains its sign, and $`\psi(q)=0`$. In particular this is a child optimizer for $`w_B`$.

**Move just one apex slot.** Now set $`\xi=(t,(1-t)y)`$ with small $`t\gt0`$, use the same $R$ point and hinge fractions and scale the same lifted polygon point by $`1-t`$. The normalized cheap slacks $`s_h(t)`$ have constant zero pattern for $`0\le t\le1`$. Those of $R$ are unchanged. Each of the two slacks of a hinge is its width times its fixed fraction or complementary fraction, up to the normalization. Every width is strictly positive. The complementary slack $`s_0`$ stays strictly positive. In particular $`s_i(0)\gt0`$ because $`s_i(1)\gt0`$, and the backward computation is continuous. Choose $`0\lt t\lt s_i(t)`$ and set
```math
 \alpha_i=t,\qquad \alpha_h=0\ (h\ne i),\qquad
 \beta_h=s_h(t)-\alpha_h .
```
This is feasible at $q$ for the same reasons. Relative to the base optimizer the only newly positive slack is $`\alpha_i`$. The gap at the perturbed parent price is exactly $`\epsilon\delta t`$ by the conditional support formula. Both points maximize at $q$, hence the gap at the child price $`w_B`$ is $`\delta t\gt0`$.

**Convert the price to old rows.** Write $`w_B`$ as a nonnegative combination of the old normals $W$ incident at any old positive vertex maximizing it. Use the same combination of the table's positive LP multipliers. It gives a nonnegative vector $\mu$ representing the $`w_B`$ slack on the whole restricted lift. Indeed the individual slack equalities add and the incident vertex gives equality of the support values in this combination. Every slot positive at the base optimizer has multiplier zero. The preceding point with just one new positive slot then forces
```math
 \mu_{\alpha_i}t=\delta t,\qquad \mu_{\alpha_i}=\delta .               \qquad (11)
```
This holds for **every** positive slot of the chosen apex column, with the same multiplier vector. Each test point was used only to prove a multiplier identity. They do not give separate deletion credits.

In the new table the same price combination still computes the full support because the old incident vertex remains a winner in its primed form. Thus if the primed apex point wins there, with $`S_{hj}`$ its old positive lift slacks,
```math
 0=\sum_h\mu_h\theta_h S_{hj}
   =\delta\sum_h\theta_h S_{hj}.
```
Nonnegativity kills the entire reweighted positive column at **every** table price. This is impossible. Its difference with the nonnegative negative column must be the target slack of $`c_j`$. That slack is positive somewhere on $W$, as these normals positively span the price space and the target is not a point. This excludes collapse and proves (5).

The proof in fact allows arbitrary nonnegative replacement slack coefficients **per positive column** on its old support, with the original multiplier matrix, if the result is a valid primed table with the old incidence and target difference. It even allows the union of possible old supports for that column. Each slot in the union has its own apex preimage in the test for (11), and every feasible multiplier vector obeys (11). No requirement ties the negative lift to a particular choice of preimages.

## 5. Rate, budgets and a countertest at the same cost

Take $`a+b=V(m)`$ and $`H\ge m^2E`$ with $H$ polynomial in $m,E$, using the integer costs in the [polygon argument](../ir-lift/polygon.md#5-consequences-for-deletion-and-for-redesign). Applying (10) at zero with the identity map gives $`M_*\ge2H`$. The excess over a genuine minimum lies between $`2H-V(m)`$ and $`2H+E-V(m)`$. In every tested reduction the fraction lost is at most
```math
 \frac{f+\tau}{M_*}\le\frac{E}{2H}\le\frac1{2m^2}.
```
For fixed $c$ the overhead $E$ is polynomial in $m$ and the input cost. Consequently at every size with a polynomial pair this example can also be polynomial, possibly of higher degree. No such sequence is presumed to exist. With an unrestricted cost one can always take the vertex simplex and a point as the original pair. The fraction misses even $`1/m`$ and thus the [record threshold](../../../../SPRINT.md#the-test-at-a-hard-length) for $`1\le k\le l`$ and every fixed $`A\ge4`$, cubic, near cubic and any fixed positive fraction. Each listed polynomial or near-cubic function divided by $m$ is eventually increasing. Against the actual minimum the protected endpoint has already overspent.

**Same bodies, different positive lift.** Keep the negative system and use the ordinary product of the original $R$ and the exact same $U$ lift as on the negative side. The positive cost is now at most $`b+2N+H+1`$, using just the hinges actually present. This product costs no more than (8). At every legal child choose the two common projected $U$ factors identically on matched columns with identical duals. They can be chosen this way because each vertex of the positive sum selects a unique summand vertex in each projected factor. The negative summand point is the sum of the corresponding original negative point and that same $U$ point. Separate support multipliers on restricted factors add, using the common optimal-value equation or, equivalently, the separate factor optimal-value equations. On the original product the latter hold throughout the joint optimal face. If only the joint equation was imposed, dualize on that face as explained below.

Deleting all remaining $U$ products jointly then gives the original projected child at cost at most $`a+b`$. Complete redesign can also take that original child directly for the very same $q,P$. Thus a different allowed presentation breaks the obstruction even though adaptive choice of prices and preimages in (8) did not.

For the multiplier detail, express each restricted factor support on the original system by adding a sufficiently large multiple of the pulled-back exposing price to the desired objective. The same large coefficient works on each factor by finiteness, including the common $U$ on both sides. Use original LP duals for these prices and subtract the large multiple via the joint equality. For a nested path take the analogous lexicographic combination. Inequalities tight throughout have become equations and do not enter the surviving products. This realizes the stated common columns and multipliers in the inherited product system.

The example concerns **one** simultaneous endpoint in the inherited pair. It does not rule out a change of lifts between steps, a new multiplier cone after reweighting, or a theorem for true minimum parents. The price interpolation uses triangular hinges as a tool. The mass splitting uses general affine lifts and does not establish the same obstruction for strict triangular lifts of one signed circuit.
