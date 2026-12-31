# Which supports must vanish after taking a row minimum?

**MINIMA · Structural lower bounds · [Slack obligation](../../../../../../OBLIGATIONS.md).** The [cubic decision](../../../../SPRINT.md) is open. This note determines what two ways of counting supports can prove. The results concern necessary tests for a lower bound. No realization of abstract slots by physical inequalities is asserted. Sections 5–6 test the offset on fixed negative columns and give a criterion on the original facets alone.

Use $`C=C_n`$, the hull of bits and distinct unordered products, $`D=n(n+1)/2`$, a nonempty real polytope $Q$ in those coordinates and $`R=C+Q`$. The separate lifts of $Q,R$ cost $a,b$ inequalities, with free equations, unrestricted real coefficients, affine outputs, unbounded fibers and arbitrary sharing. The bodies and lifts are fixed before all real prices. Let $`V(n)`$ be the minimum total cost over all such choices.

* **Forward incidence.** Keep the exact two numerical slack functions after splitting each row minimum, with common coefficients, including all ties. Give each generator a distinct support from one list of slots per parent. Require one pattern of tight slots across all faces, including every overlapping exposure and image. If a row uses a generator, its support must be tight wherever the row vanishes. Even with the rank and antichain tests below, these conditions are consistent with $`a+O(D\log D)`$ positive slots. Section 3 gives the local obstruction on actual minimum pairs.
* **Both implications.** Require also that a generator vanish wherever its whole support is tight. For **each fixed pattern** the tests then hold exactly when the tight sets reflect face inclusion in reverse order. The least positive slot count is exactly the rectangle covering number of the ordinary slack of $R$. The numerical values of both summands, all smaller images and the stated rank tests add no further cost to this count.

## 1. Precise tests

For each nonempty face $X$ of $R$ write $`X=C_X+Q_X`$ for the two faces exposed by the same price. The set of decompositions of points of $X$ is exactly $`C_X\times Q_X`$, since both summands must attain their maxima. This proves uniqueness of the two faces and monotonicity under inclusion. In the negative lift let $`A(X)`$ be the indices tight on the entire preimage of $`Q_X`$. Ignore indices already tight everywhere. Then

```math
 Q_X\subseteq Q_Y \quad\Longleftrightarrow\quad A(Y)\subseteq A(X).
```

Indeed full preimages are exposed faces. The inequalities active at a relative interior point determine such a face even in an unbounded polyhedron. Project back to the negative body.

For the positive side take $m$ slots. Assign a subset $`L(X)`$ to every nonempty face, with $`L(R)=\varnothing`$ and $`L(Y)\subseteq L(X)`$ if $`X\subseteq Y`$. Thus each slot is tight on an order ideal of faces, closed under passage to smaller faces. In a lift take the same full-preimage rule, with $`m=b`$.

A parent will be any nonempty face $Y$ with any linear image $`P=\pi Y`$. Translations can be assigned to either summand consistently. This covers every sequence of common exposures and images. At each step pull back a face to its full inverse image in the previous body. This preserves strict inclusions, and a face of a face is still a face. All tests share $L$. They may use separate generator lists at different parents or maps.

At this parent, for any real price $w$, write $`H_w,S_w`$ for the support slacks on $`\pi C_Y,\pi Q_Y`$. Use all their points. Thus the sum slack at $`p+q`$ is $`T_w(p,q)=H_w(p)+S_w(q)`$ and $`S_w(q)=\min_p T_w(p,q)`$. Keep one finite list of nonzero pairs $`(H_g,S_g)`$, each given by one price for both summands. Require for all prices

```math
 (H_w,S_w)=\sum_g \lambda_{wg}(H_g,S_g), \qquad \lambda_{wg}\ge 0.  \qquad (1)
```

A pair with one zero component is permitted. Delete unused generators. Give each generator a nonempty support $`I_g`$ outside $`L(Y)`$, with no two supports equal or comparable. Set $`c_g=|I_g|`$. For all $`X\subseteq Y`$ use the following implications.

```math
\begin{aligned}
 \lambda_{wg}\gt0,\ T_w|_{\pi X}=0 &\ \Longrightarrow\ I_g\subseteq L(X)\setminus L(Y)
    &&\text{(forward)},\\[0pt]
 I_g\subseteq L(X)\setminus L(Y) &\ \Longrightarrow\ T_g|_{\pi X}=0
    &&\text{(reverse)} .
\end{aligned}                                                        \qquad (2)
```

The test in the first result uses only the first line. In the second line the generator need not be used by a given price exposing $X$.

For any family of rows let $B$ be the union of its used generator indices. For nonempty $B$ put $`c_*=\max_{g\in B}c_g`$. Use the ambient allowance $`s=m-|L(Y)|`$ and also **every** smaller $`s=|L(X)\setminus L(Y)|`$ where the rows vanish on $`\pi X`$. Require

```math
\begin{aligned}
 \left|\bigcup_{g\in B} I_g\right|&\le s,\qquad
 \sum_{g\in B}\binom{s}{c_g}^{-1}\le1,\\[0pt]
 \dim\mathop{\mathrm{span}}\nolimits\{T_g:g\in B\}+c_*&\le s+1,\\[0pt]
 |B|+c_*&\le s+1 \qquad\text{for one row}.
\end{aligned}                                                        \qquad (3)
```

Use the rank of the **pairs** in the second line as well if the rows have a common maximizer on either summand. For example, if $`p_*`$ maximizes on the first, then $`S_g(q)=T_g(p_*,q)`$ and $`H_g(p)=T_g(p,q)-T_g(p_*,q)`$ for each used term. This is a single linear map, even when the other maximizer changes.

**Necessity.** Apply [the projection cone and splitting proof](supports.md) Sections 1–2 at `42f499f666832fd9eb63b866c5e222a9e53f772d` to the full preimage of $Y$, making the slots in $`L(Y)`$ equations and using the new output. The proof there works on any generating points, or on all points at once. It gives (1), using independent rays per price. A used ray gives a nonnegative sum of physical slacks. Vanishing of the row on any point makes every used slot tight on every lift of that point. Conversely if all its slots are tight then the ray vanishes. The support sets of distinct extreme rays are incomparable, so the permutation argument gives the first line of (3). On a largest support the defining kernel matrix has rank $`c_*-1`$. Its restriction to the available $s$ slots therefore leaves dimension at most $`s+1-c_*`$ for the rays, which map linearly to the functions $`T_g`$. This gives both other lines.

Here $s$ in the rank tests is the size of the **available set**. A real lift also gives the rank test with the size of the actual union in place of $s$. We distinguish this stronger condition throughout.

## 2. One pattern that defeats the forward test

Let $`\phi(F)`$ be the number of complete flags of nonempty faces of $F$, with value one on a point. Write $`k(F)=\lfloor\log_2\phi(F)\rfloor`$. Define

```math
\begin{aligned}
 U(X)&=2(D-\dim X)+(D-\dim C_X)+k(C)-k(C_X),\\[0pt]
 m&=a+2(3D+k(C)).
\end{aligned}                                                         \qquad (4)
```

The target has dimension $D$, as witnessed by words of weight at most two. The flag count is monotone under taking faces since flags extend. Thus $U$ is nonincreasing under inclusion and zero at $R$. The [binary flag estimate](supports.md) in Section 3 gives $`\phi(C)\le D!(D+1)!`$ by triangulation on integer vertices inside the cube. In particular $`m=a+O(D\log D)`$.

Let the slots of $`L(X)`$ be a copy of $`A(X)`$ and both symbols $`0,1`$ at each level from one to $`U(X)`$. This same assignment will work for every parent.

**Choosing the functions.** At a parent use all relative facet slacks of the image $P$, split into pairs by their prices. A point needs no generators. By the normal cone formula, every row is a nonnegative combination of a linearly independent sublist of facet slacks zero on its maximizing face. Equality on both components follows by fixing a maximizing pair as in [the subtraction argument](supports.md). Thus (1) holds exactly.

**Naming the supports.** For each nonempty face $H$ of $`C_Y`$, including the whole face, put $`j=\dim C_Y-\dim H`$. Give it a binary word of length

```math
 \lambda(H)=2+j+k(C_Y)-k(H).
```

No word need be a prefix of another. Indeed for a fixed $j$ the flag extensions through different $H$ are disjoint, so

```math
 \sum_{H\text{ at }j}2^{-\lambda(H)}
 \le 2^{-j-1}\sum_{H\text{ at }j}\frac{\phi(H)}{\phi(C_Y)}
 \le 2^{-j-1}.                                                        \qquad (5)
```

The total is at most one. In order of decreasing dyadic interval size, each partial sum of previous sizes is a multiple of the next size. The successive disjoint intervals in the unit interval therefore give prefix-free words by binary subdivision.

For an image facet take its full preimage $`G\subsetneq Y`$ and set $`H=C_G`$. Denote the successive symbols of the word by $`b_i(H)`$. Use

```math
 I_g=\big(A(G)\setminus A(Y)\big)\cup
 \big\{(U(Y)+i,b_i(H)):1\le i\le\lambda(H)\big\}.
```

These levels fit by $`\lambda(H)\le U(G)-U(Y)`$, since $`\dim Y-\dim G\ge1`$. A row using this facet vanishes only on points in that facet, so (2) forward holds. Different $H$ give incomparable supports by the prefix property. For the same $H$, inclusion of the negative parts would compare the two negative faces by Section 1, and hence compare the two preimages $`G=H+Q_G`$. Distinct image facets are incomparable. This proves the required antichain, including its local permutation inequalities.

**Ambient rank.** For $`X\subsetneq Y`$ put $`e=\dim Y-\dim X`$, $`v=U(X)-U(Y)`$ and $`u=|A(X)\setminus A(Y)|`$. Here $`c_*\le u+v`$, $`s=u+2v`$ and $`v\ge2e`$. The used slacks pull back to affine functions on $Y$ vanishing on $X$, a space of dimension $e$. The same bound holds for the paired rank and the length of an independent sublist. This proves (3). Globally replace $u$ by $`a-|A(Y)|`$ and $v$ by $`3D+k(C)-U(Y)\ge2\dim Y`$. The affine rank is at most $`\dim Y+1`$, so the global bounds hold too.

For an adverse case take the target segment and a point addition. Both endpoints have the same $L$ in (4). Their two facet supports are incomparable, yet both count as tight at both endpoints. Each facet slack is positive at the other endpoint. This violates the reverse implication used in Section 4.

## 3. Overlaps and actual physical minima

With the negative slots counted separately, let $`T(X)=|A(X)|+|L(X)|=2|A(X)|+2U(X)`$ in this section. A simultaneous charge on any interval $`[X,Y]`$ has the allowance $`T(X)-T(Y)`$. For finitely many intervals and nonnegative weights $`\mu_i`$, suppose that for every order ideal $J$ of nonempty sum faces

```math
 \sum_{i:\ X_i\in J,\ Y_i\notin J}\mu_i\le1 .
```

Then $`\sum_i\mu_i(T(X_i)-T(Y_i))\le\max_i T(X_i)`$ by summing over the ideals $`\{X:T(X)\gt t\}`$ for successive nonnegative integer levels $t$. This is the reuse test of [WALL, Section 3](../sf-wall/flags.md) at `956855956ba62438e8c567841a136bcb8dd5faf2`. It permits arbitrary overlaps, including intervals pulled back from different images. Only the order ideals are tested here. No assumption that a level set comes from a real inequality is justified.

Now suppose $`\liminf V(n)/n^3=0`$. Take record lows tending to zero of the **single** ratio $`Z(n)/n^3`$, where

```math
 D_n=n(n+1)/2,\qquad Z(n)=V(n)+3D_n+k(C_n).
```

Such records exist by the flag estimate. At each such size take **any actual minimum pair of total cost** $`V(n)`$. For a restriction pulling back to $X$ that retains $`C_{n-\ell}`$ up to translation, $`1\le\ell\lt n`$, the [shared restriction argument](../../reports/2026-12-31-063034-startup.md) at `0d59c9391e62a2940e636c7e09af15873fcf95e4` gives $`|A(X)|\le V(n)-V(n-\ell)`$. Indeed all these actual negative inequalities become equations. The remaining two lifts suffice at the smaller size. Also $`\dim X\ge\dim C_X\ge D_{n-\ell}`$ and $`k(C_X)\ge k(C_{n-\ell})`$. For the latter, different image flags have incomparable faces at some common rank. Their inverse chains extend to distinct full flags upstairs. Consequently, simultaneously,

```math
 T(X)\le 2\big(Z(n)-Z(n-\ell)\big)
       \le 6\ell Z(n)/n=o(\ell n^2).                                   \qquad (6)
```

This uses $`1-(1-\ell/n)^3\le3\ell/n`$. No simultaneous record assumption on the separate terms is needed. The abstract total $`a+m=2a+2(3D_n+k(C_n))`$ is at most $`2Z(n)=o(n^3)`$ at these records. It need not equal the minimum total or have $`m\le b`$.

A proof forcing an actual loss of $`\eta\ell n^2`$ at one such restriction for a fixed $`\eta\gt0`$ would give $`Z(n)\ge\eta n^3/3`$ and a contradiction. Equations (4)–(6) preclude this inference from the forward conditions alone with an arbitrary subcubic allowance. They give no bound on a comparison that uses the exact remaining positive cost $b$, actual coefficients on the positive slots or a penalty for changing a minimum pair.

## 4. Reverse incidence gives an exact characterization

For fixed $L$ the tests (1)–(3) including reverse hold if and only if

```math
             L(G)\subseteq L(X) \quad\Longleftrightarrow\quad X\subseteq G
             \qquad\text{for all nonempty faces}.                      \qquad (7)
```

**Necessity at the root.** Choose a row exposing a facet $F$ of $R$. Every used nonzero generator has sum slack proportional to the facet slack, since it is affine and vanishes on the facet. Pick one such support $`J_F`$. By (2), $`J_F\subseteq L(X)`$ exactly when $`X\subseteq F`$. If $`X\not\subseteq G`$ choose a vertex of $X$ outside $G$ and a facet $F$ containing $G$ and missing the vertex. Then $`J_F\subseteq L(G)`$ and $`J_F\not\subseteq L(X)`$. This proves (7).

**Sufficiency for every parent.** Keep the paired facet slacks from Section 2. For an image facet with full preimage $G$ use $`I_g=L(G)\setminus L(Y)`$. Relation (7) implies incomparability and both lines of (2), since $`L(Y)\subseteq L(X)`$ for $`X\subseteq Y`$.

To see why the rank tests add no cost, suppose first that $`\pi X`$ is common to the used facets. Intersect those facets in the image, obtaining a face $E$ of codimension $r$ in $P$. The rank and the length of an independent sublist are at most $r$. For each used facet a chain from $E$ to it has $`r-1`$ strict steps if saturated. Pull it back. Along each step at least one slot disappears by (7), so

```math
 |L(X)|-|L(G)|\ge r-1,\qquad c_g+r\le |L(X)\setminus L(Y)|+1.
```

For the global tests adjoin the empty face with all $m$ slots. If $R$ has positive dimension, every vertex misses a slot by (7) applied to a different vertex. The extended inclusion is strict. A chain from the empty face to an image facet has $`\dim P`$ steps when saturated. Thus $`c_g+\dim P\le m-|L(Y)|`$, which covers the global affine rank $`\dim P+1`$ in (3). The antichain bounds follow as before. For a point the tests are empty.

**Rectangle cover.** Let $`\mathrm{rc}(R)`$ be the fewest all-positive rectangles covering the positive entries of the facet versus vertex slack matrix. Each slot $i$ gives such a rectangle with rows $F$ satisfying $`i\in J_F`$ and vertices $v$ satisfying $`i\notin L(v)`$. They cover by the root test. Conversely let the column sets in a rectangle cover be $`B_i`$, dropping empty rectangles. Set $`L(X)=\{i:B_i\cap X=\varnothing\}`$. If $`X\not\subseteq G`$, a rectangle covering the separating facet and vertex above supplies $`i\in L(G)\setminus L(X)`$. Thus (7) holds, so the minimum $m$ is exactly $`\mathrm{rc}(R)`$.

The Boolean embedding characterization is classical. See [Fiorini, Kaibel, Pashkovich and Theis, Theorem 2.12](https://arxiv.org/pdf/1111.0444v2#page=10) and [Gouveia, Parrilo and Thomas, Theorem 4.11](https://arxiv.org/pdf/1111.3164#page=15). The point here is that all the paired numerical decompositions and ambient rank constraints through images can be imposed on that **same** embedding.

The distinction is substantial already at $`Q=\{0\}`$. The supports of the valid slacks $`(1-|A\cap B|)^2`$ indexed by nonempty subsets $A$ against words $B$ are covered with the same number of rectangles by taking the union of the facet rows used in each slack. Indeed a nonnegative combination is positive precisely where some positively weighted term is positive. Including the empty row index costs at most one more rectangle. [Kaibel and Weltge, Section 2 and the observation on page 3](https://arxiv.org/pdf/1307.3543v6#page=3) bound each admissible rectangle by $`2^n`$ disjoint pairs out of $`3^n`$, so $`\mathrm{rc}(C_n)+1\ge(3/2)^n`$. This separates the tests. It does not lower-bound $`\mathrm{rc}(C_n+Q)`$ uniformly.

## 5. Keeping actual readings on the negative side

The following strengthening tests the offset itself on shared coordinates. Here $m$ counts **joint** slots. Let $`s_q\in\mathbb R^m_{\ge0}`$ be fixed negative columns at points $q$ of $Q$, with all vertices present. One may include every point and multiple representatives. Define $`N(E)`$ to contain the slots zero on every column over the nonempty face $E$ of $Q$. Require $`L(X)\subseteq N(Q_X)`$. Now $`L(X)`$ represents the slots tight on **both** retained lists.

At each parent require for each generator a vector $`v_g\ge0`$ of support exactly $`I_g`$ with

```math
             v_g^\top s_q=S_g(\pi q) \qquad(q\in Q_Y).                 \qquad (8)
```

This includes reverse incidence on the negative side. On the positive side retain (1)–(3) but still do not demand numerical readings on a fixed positive column vector. For an incidence-only variant, retain just the equivalence $`I_g\subseteq N(E)`$ if and only if $`S_g`$ vanishes on $`\pi E`$, for all nonempty faces $`E\subseteq Q_Y`$. Equality (1) on both numerical functions is kept in either variant.

**Why this tests a necessary condition.** For a joint nonnegative factorization take $`L(X)`$ from the zero coordinates on both lists over $`X,Q_X`$. Discard globally unused slots. A finite factorization on the root facet rows and vertices suffices for this argument. At a parent, a price pulls back to one exposing the intended face within $Y$. Add enough of a price exposing $Y$ to obtain exactly that face on $R$, by the finite gaps on the other vertices. The added term has zero slack on the retained lists. A nonnegative combination of root facets at the maximum gives the row on both lists by (1).

Delete $`L(Y)`$ and consider the cone of nonnegative multipliers whose readings on the retained positive and negative columns have the forms $`c-w\cdot\pi r`$ and $`d-w\cdot\pi q`$ respectively, for some common $w$ and constants $c,d$. These are linear subspace conditions on a finite number of multiplier coordinates, even for an arbitrary collection of columns. Decompose each row into independent extreme rays as in Section 1. At any maximizing pair both readings vanish term by term, so both constants are the support values. Zero readings on the positive body alone force a used term to be zero on both bodies, since the price is then constant on each summand. Thus discarding zero pairs again gives (1)–(3) and (8). When a sum face maximizes a row its negative component also maximizes it, proving forward incidence with the **joint** $L$. Reverse on the positive side holds by nonnegativity.

**Forward obstruction with the actual negative lift.** In (4) take the negative slots to carry their original slacks on all lifted points, and the extra symbols to read zero on every negative column. Thus $`N(E)`$ consists of the original slots tight throughout the full preimage of $E$ and all extra symbols. For the facet with preimage $G$ in Section 2, its slack on $`\pi Q_Y`$ can be read with strictly positive weights on exactly $`A(G)\setminus A(Y)`$ in the negative lift restricted to $`Q_Y`$. Indeed its zero face there is the preimage of $`Q_G`$. Subtract a small positive multiple of the sum of those tight slacks from the facet slack. The result remains nonnegative, by the finitely many vertex and ray generators modulo lineality of the lifted polyhedron. At each zero vertex and each ray of zero slope all those tight slacks vanish or have zero slope, respectively. For rays this follows by starting at a point of the zero face. The residual slack is still zero there, so duality expresses it using only tight inequalities modulo equations. Restore the multiple. This also covers a constant zero slack, when the difference of tight sets is empty. Assign any positive weights to the word symbols. This proves (8) for the **same** supports as before. Here the count is $m$, with joint loss $`|L(X)|\le T(X)`$ in the notation of (6). We have imposed no new freedoms on the old negative readings.

## 6. Exact root test for the joint version with reverse

Fix $L$ and the negative columns as in Section 5. For each root facet $F$ of $R$ fix one normalization of its slack, and let $`S_F`$ be its negative component. The full tests with (8) hold if and only if for every $F$ there is a nonnegative vector $`v_F`$ with support $`J_F`$ satisfying

```math
 v_F^\top s_q=S_F(q)\quad\text{on the root negative columns},\qquad
 J_F\subseteq L(X)\ \Longleftrightarrow\ X\subseteq F
     \quad\text{for every nonempty }X.                                \qquad (9)
```

In the incidence version replace the reading in (9) by $`J_F\subseteq N(E)`$ exactly when $`E\subseteq Q_F`$. If $L$ is free there is a simple way to state the separation requirement. Take $`L(X)=\bigcup_{F\supseteq X}J_F`$, the smallest permitted choice. Then for each vertex $`r\notin F`$ the support $`J_F`$ must contain an index outside the union for $r$. This suffices, since a face outside $F$ has such a vertex. The negative condition gives $`L(X)\subseteq N(Q_X)`$ automatically.

**Proof.** Necessity follows from the root argument of Section 4, scaling a used term at each facet to the fixed normalization. Proportionality of the sum slacks gives the same proportionality on both summands by evaluating at a common maximizing pair.

For sufficiency, (9) implies (7). For an image facet use a root price as in Section 5 exposing precisely its preimage $G$. Its slack on $R$ is a combination with **strictly positive** coefficients on *all* facets $F$ containing $G$ and zero coefficients elsewhere. Indeed the exposing price belongs to the relative interior of their normal cone, or subtract a small positive multiple of the sum of their slacks as before. The restrictions of these two component readings to the parent have exactly the intended values. Use these coefficients on the $`v_F`$ and delete $`L(Y)`$, where all retained negative columns are zero. The resulting support is

```math
 I_g=\left(\bigcup_{F\supseteq G}J_F\right)\setminus L(Y).
```

For $`X\subseteq Y`$ this lies in $`L(X)\setminus L(Y)`$ exactly when $X$ lies in every one of those facets, that is, when $`X\subseteq G`$. In particular the support is nonempty and the supports of distinct image facets are incomparable. For the incidence version the same union works since $`Q_G=\bigcap_{F\supseteq G}Q_F`$. To check the nontrivial inclusion, add any point of $`C_G`$ to a point of that intersection. The sum lies in $G$. In the reading version the positive combination already proves (8). The chain argument in Section 4 used only $`I_g\subseteq L(G)\setminus L(Y)`$ for its size bound. Thus (3) follows unchanged. The ordinary image facet decompositions prove (1).

**Two consequences.** Use root facet rows and two blocks of vertex columns for $Q$ and $R$.

1. If only incidence is prescribed on the slots, and both patterns are free, the least joint count is the rectangle covering number of this combined matrix. From (9) each index gives rows $F$ with $`i\in J_F`$, positive-body vertices $r$ with $`i\notin L(r)`$ and negative-body vertices $q$ with $`i\notin N(q)`$. Conversely let $`J_F`$ be the indices of all rectangles meeting row $F$. Take the minimal $L$ above and let $`N(E)`$ be the indices whose negative vertex sets avoid $E$. A rectangle covering an outside vertex separates its row from every row zero there. This proves (9) in the incidence version on both blocks.
2. Require exact negative readings and allow any choice of negative columns. Write $`m_*`$ for the least count in this **test**. Then

```math
 \max\{\mathrm{xc}(Q),\mathrm{rc}(R)\}\le m_*
             \le \mathrm{xc}(Q)+\mathrm{rc}(R).                        \qquad (10)
```

Indeed the root readings factor the full negative slack nonnegatively by (1) and (8), including its relative facets. The [nonnegative rank theorem](https://arxiv.org/pdf/1111.0444v2#page=8) applies in the affine hull, with the point case immediate. Section 4 supplies the other lower bound. To see the limitation, keep the actual minimum negative lift readings, and use disjoint, purely formal labels for the rectangles of $R$ carrying zero negative readings. For each $F$ the negative lift gives the required nonnegative reading by support duality. Include also every rectangle label meeting the row with positive weight. Those labels separate each outside vertex in (9), regardless of the negative coefficients. This proves the test bound. There is no numerical reading of the positive slack supplied by a rectangle.

In particular, up to a factor of two, a cubic lower bound by this last test after minimizing over bodies is equivalent to one for $`\mathrm{xc}(Q)+\mathrm{rc}(C_n+Q)`$ uniformly over $Q$. Neither is established here. This comparison holds for the **test** with free negative columns. For fixed columns at a minimum, (9) retains the precise compatibility constraint.

**An extra global rank test.** For joint physical slots the rank bound in (3) holds on the pairs even without a common maximizer. Both readings then come from linear maps of the ray. The root equivalence (9) was stated for (3) as written. The forward obstruction and the bounds in (10) survive even if this extra rank test is added.

Indeed for $d=\dim P\ge1$ the global paired rank is at most $`d+2`$. There are $d$ slope parameters and two constants. In Section 2 we had $`s-c_*\ge2\dim Y\ge d+1`$ globally. In the comparison for (10), use the minimal $L$ from (9). The rectangle labels alone already reflect inclusion, so at least $d$ of those labels are absent from $`L(G)`$ for each image facet with preimage $G$, by the global chain in Section 4. If $Q$ has positive dimension at least one negative slot is also absent. Otherwise every negative inequality would be tight throughout the preimage of $`Q_G`$, since each one in $`L(G)`$ occurs in a facet reading zero there. A polyhedron with every inequality tight at one point is a translated cone. Its bounded image would be a point. Thus $`s-c_*\ge d+1`$ again. If $Q$ is a point the paired rank equals the ordinary rank. This proves the stronger comparison without changing any interval count.

## 7. Scope and replay

**What is missing.** The first unsupported step in using (1) alone is to place the subtracted target slacks on the original physical coordinates. Even the full test through (10) does not impose a common numerical positive column for all readings of a slot. The rank bound for the actual union, simultaneous linear dependencies of the ray coefficients, or a bound on rectangle covers uniform over additions could change the conclusion. In particular a small negative component does not let one subtract its coordinate minima before multiplying.

The tests apply afresh to arbitrary replacements, including separate factors and the padding in [RED](../sf-red/faces.md) at `12fcbeb6a0e28400ddc758bef0b836baf10aabf8`. A paid change at excess $e$ adds $e$ to the physical loss allowance before (6). Only an actual net loss would give a contradiction. No step relies on rechoosing preimages to remove [KERNEL's deficit](../sf-kernel/deficit.md) at `fd2a8c31f284c40e7c842815fd541ad105558565`.

Section 3 uses the separate minimum only. It applies also to a separate minimizer selected at that cap by [NORMALIZE](../sf-normalize/normalization.md) at `b1c9622dd37546b3a21435f5d6c463856e921cd1` if its unreviewed selection argument is used. Its signed conditions are outside our tests. Sections 5–6 do not place that pair at a joint minimum. For the [joint restriction argument](../../reports/2026-12-31-070739-joint.md) at `d00efc6852e8091bbf832cc349ca9b4cc3a0a8e6` only two-sided zeros are counted as removable here. We do not bound the nonnegative rank of surviving submatrices on the opposite block.

**Comparison.** [DUAL](../sf-dual/charge.md) at `930a334c3e6ddb903edb4f5468681a26e28a7966` also splits both numerical functions and bounds counts by flags and negative slots. That argument tracks kernel dimension losses. Here we retain literal incomparable supports and a single pattern for all intervals, then characterize the effect of reverse incidence, including fixed negative readings. We do not impose DUAL's dimension losses. WALL's containment test, the shared record inequality and the classical Boolean embedding theorem are inputs or comparisons, with no claim of novelty for them.

Alongside the [earlier checks](supports.md), I checked the primary embedding statements, the program index and the academic graph under both preprint and journal identifiers for the two embedding papers. The arXiv window ended 29 December 2026, S2AG CS was dated 10 November 2026 with citing years from 2020, and Crossref links were dated July 2026. Neither paper had outgoing S2AG references in this search. Crossref also lacked outgoing references for the cone factorization paper. Recent editions and priority remain open.

**Formal coverage.** [Intervals.lean](Intervals.lean) checks the layer inequality (5), support arithmetic, (6) from its numerical inputs, vanishing of a supported sum, order reflection from root witnesses, its inheritance on relative slot sets, separation by cover columns and the cardinality bound along a strict chain. It also checks the union of incidence witnesses and preservation of supports and readings after positive combination and deletion in Section 6. The geometric inputs, prefix packing, cone and rectangle arguments, joint equivalence and asymptotic deductions are hand proofs. The eleven axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. No independent verdict. Replay with Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-minima
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Intervals.lean")
node graph/github_math.cjs "$d/intervals.md"
```
