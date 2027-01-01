# A test using one base and its polar

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author candidate.** The [direct mixture test](../../../../MODEL.md) has a single-polytope formulation within a factor two and three additive inequalities. The critical requirement concerns **where rays reach the boundary**. Deleting one vertex leaves exponential extension complexity even if only the pure rays pass. To pass the mixtures, the vertices violating a word inequality in any polynomial-size extension must have large affine span. In a two-level extension exponentially many such vertices must be hidden. Neither condition excludes general polynomial lifts.

## 1. The exact outer price

Take $`K=\mathrm{cone}\{u_A\}`$ with masks, words and moment vectors as in the model. The negative pure price at $`(s,t,V)`$ is $`t(1-s)+(s-t)j+\binom j2=g(s+1-t+j)`$ where $`j=|A\cap V|`$ and $`g(z)=(z-1)(z-2)/2`$. The integer argument makes this nonnegative in every mode. The zero word wins on $K$. Every nonzero test normalizes to a mixture by the coefficient of $`-y_t`$.

Fix any nonempty polytope $Q$. Then $`b=\mathrm{rank}_+(S_Q)`$ is exactly the least number of inequalities for a polyhedral image $R$ satisfying

```math
               C_n+Q\subseteq R\subseteq Q+K^\circ,\qquad
     K^\circ=\{z:u(z)\le0\ \text{for all }u\in K\}.                 \qquad (1)
```

The second inclusion means precisely $`h_R\le h_Q`$ on $K$ by separation from the closed polyhedron on the right. Containment gives the reverse support inequality. A lift of $R$ gives fixed slacks on preimages of **every** $`p(x)+q`$ with $q$ a vertex of $Q$. The support bound is attained at the zero word paired with a maximizing vertex. Its nonnegative dual multipliers factor the support losses exactly, also for unbounded fibers and free equations.

Conversely use any factorization $`S_Q(\lambda,x,q)=c_\lambda^\top f(x,q)`$. Take the image in $y$ of

```math
                 z\ge0,\qquad u_\lambda(y)+c_\lambda^\top z=h_Q(u_\lambda)
                           \quad\text{for every mixture }\lambda .
```

A finite basis of the augmented equation rows suffices. The actual $`f(x,q)`$ supply all preimages, so convexity gives every sum. This uses final nonnegative multipliers, allowing arbitrary signed corrections in the factor kernel. The model's subtraction identity follows by averaging the pure rows, then subtracting the minimum of that average, attained on the zero word. When this minimum is positive, division of the coefficient difference by it gives exactly the correction constraint in (3) there. Both costs $`\mathrm{xc}(Q)+b`$ are charged.

With $`Q=[0,e_{t v_1}-e_{t v_2}]`$, take only the hull of words winning at **some** pure price, then add $Q$. Even the entire maximizing faces agree with those of the true sum at each nonzero test, since every winning word wins on the support of the mixture. The word with $`s=0,t=1,V=\varnothing`$ and all unused bits zero loses at every mask. Its sums are absent since the single-bit coordinates force the very same word in every convex combination. In the other direction, adding $`[0,e_{v_1}]`$ to the true sum preserves (1) and adds optimizers. At a mask containing label 1 the word with $`s=t=0,V=\{1\}`$ wins. A further unit in that single coordinate takes it outside the sum. Thus (1) allows extra optimizers and gives no full-pair conclusion.

## 2. One exceptional vertex

Identify prices with vectors. Work in $`W=\mathrm{span}(K)`$ and use $P$ for orthogonal projection onto $W$. Put $`p_x=Pp(x)`$. Projection preserves every reading. The projected moment hull is full dimensional there since the singles and doubletons span the original moment space and zero belongs to it. When starting from a table project $Q$ as well, keeping all projected columns. In reverse a body in $W$ embeds in the original space, and an outer set in $W$ can be pulled back by $P$ with free equations. This includes the omitted coordinates of every sum through the unrestricted kernel.

Let $`\tau`$ be the minimum extension complexity of a polytope $H$ in $`W\times\mathbb R`$ with zero in its interior satisfying these requirements.

1. It has a vertex $`v=(0,-\beta)`$, $`\beta\gt0`$. Every other vertex $`(w,l)`$ satisfies $`l\ge w\cdot p_x`$ for **every** word $x$, hence $`l\ge0`$.
2. For each $`0\ne u\in K`$ the last point of the ray through $`(u,0)`$ in $H$ belongs to a supporting face missing $v$.

Then

```math
                         B(n)\le2\tau,\qquad \tau\le B(n)+3.       \qquad (2)
```

**From two lifts to one.** Compactify the projected $R$ of section 1 by $`\sum_i z_i\le M`$ with $M$ large enough for the finitely many column preimages. The equations recover the projected $y$ from bounded $z$ since the prices span $W$. This costs one inequality. Take

```math
              Y=\mathrm{conv}\big((R,0)\cup(PQ,1)\big)
```

where $R$ now denotes the compact projected body. Homogenize the two lifts with weights summing to one and require the weights nonnegative. A zero weight contributes only a recession direction with zero output, also with unbounded original fibers. This gives the other two inequalities in (2).

Translate an interior point $`o=(o_0,h_0)`$ to zero and take $`H=(Y-o)^\circ`$ using the unit polar bound. Polarity preserves the cost. Indeed factor the facet by vertex slack table by preimages and tight dual certificates. The transpose is a slack table of the polar with unit right sides. Its factors give a lift by the equations of section 1 for the full facet list. Interchange the polytopes for the reverse inequality.

The base at height zero is a facet and gives $`v=(0,-1/h_0)`$. Every other facet contains some top point $`(q,1)`$, because a facet contained in the base would be the base. Compare the supporting bound there with $`(q+p_x,0)`$ for every $x$. This gives requirement 1. The horizontal support of $Y$ is attained at a top point at each test. The last ray point is

```math
                z_u=(u,0)/h_{Y-o}(u,0).
```

A supporting face there is given by a point $`y-o`$ of the translated primal satisfying $`z_u\cdot(y-o)=1`$. It misses $v$ exactly when the height of $y$ is positive. This proves requirement 2, including ties.

**From one lift to two.** Put $`Y=H^\circ+(0,1/\beta)`$. Its base is at zero, and all its remaining inequalities have nonnegative height coefficient. A feasible point can be lowered to any nonnegative smaller height. By requirement 2 each test has a positive-height maximizer on $Y$, hence one at a positive-height vertex. Take $`\delta\gt0`$ to be the smallest positive vertex height. The horizontal sections at zero and $`\delta`$ have equal support at every test.

If $`(q,\delta)\in Y`$ then $`(q+\delta p_x,0)\in Y`$ for every word. For each nonbase inequality the change in its left side is $`\delta(w\cdot p_x-l)\le0`$. Divide the two horizontal sections by $`\delta`$, using the lower one for $R$ and the higher for $Q$. Both are sections of the same polytope with lift cost at most $`\tau`$ each. This proves (2) on **all** sums. If a compact ambient outer image is desired add a box in the omitted directions for at most $`2D`$ further inequalities. The common height can be arbitrarily small. There is no precision or robustness assertion.

## 3. The cost after deletion

Remove $v$ and take the hull of the remaining vertices. Its section at level zero is a face, the hull $`H_0`$ of the horizontal vertices. Requirement 2 puts every last ray point in $`H_0`$ since the witnessing face uses only vertices of nonnegative height. Already the pure ray points give

```math
       \mathrm{xc}(\mathrm{conv}(\mathrm{vert}(H)\setminus\{v\}))
                \ \ge\ \mathrm{xc}(H_0)\ \ge\ (3/2)^r-1.            \qquad (3)
```

Indeed $`l-w\cdot p_x\ge0`$ is valid on the remaining hull, for every word. At the last pure ray points this gives the pure target-only losses scaled by positive row factors. Any lift with $t$ inequalities gives nonnegative rank at most $`t+1`$ on such evaluations by duality, allowing a constant term if the inequality is loose. The same holds on any face with only equations added. For the lower bound let each subset of $r$ labels be padded to a mask by unused fillers. Set $`s=0,t_{\rm bit}=1`$ and vary the word on the same $r$ labels. Disjoint entries cost one and single intersections cost zero. Apply the [reviewed rectangle count](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md#what-the-positive-support-determines) at `495474b10c2286363154359abe58c33057adac47`.

Deleting the vertex need not be affordable. Nor is it enough for the cone of $`H_0`$ to contain $`K\times\{0\}`$. The control in section 5 tests this relaxation.

## 4. What a small lift must hide

Let $L$ be any **polytope** extension of $H$ with $t$ inequalities and affine projection. For an unbounded extension, pass first to its slack image. Equal slacks give equal outputs since lineality projects to zero. The output is affine in these slacks, and the image is an affine section of an orthant by eliminating the equations. Bound the slack sum at a level retaining lifts of all vertices of $H$. This gives a compact extension for one more inequality. The following vertex statements then concern that compact extension.

Call a vertex of $L$ bad if its projection $`(w,l)`$ has $`l\lt w\cdot p_x`$ for at least one word. All vertices over $v$ are bad. Every other bad vertex is **hidden**, meaning its projection is a nonvertex. Every lifted face projecting into a face of $H$ missing $v$ is free of bad vertices by convexity. Write $`h=1+\dim\mathrm{aff}\{\text{bad vertices of }L\}`$.

**Any compact extension.** If $t$ is polynomial in $n$, then

```math
           \log_2\sum_{j=0}^{h}\binom tj=\Omega(n^2/\log n).       \qquad (4)
```

In particular $`h=\Omega(n^2/\log^2 n)`$. At $`t=O(D\log D)`$ we have $`h=\Omega(D/(\log D\log\log D))`$. For the latter, if $`h\le t`$ use $`h\log_2(et/h)`$ as an upper bound for the log by weighting the binomial expansion by $`(h/t)^j`$. At $`h=cD/(\log D\log\log D)`$ this gives $`O(cD/\log D)`$ for fixed small $c$ and sufficiently large $D$, and the bound is increasing up to $t$. If $`h\gt t`$ use $t$ itself.

To prove (4), lift each last ray point to a point of $L$. Its minimal face excludes all bad vertices by requirement 2. Of the inequalities tight there keep just a basis of their slack functions restricted to the affine hull of the bad vertices. There are at most $h$ such functions. The enlarged face given by setting these slacks to zero still excludes every bad vertex, since any bad vertex on it would have had zero on every original tight row. Hence each inequality $`l-w\cdot p_x\ge0`$ holds on the entire enlarged face.

Group the tests by retained index set. On each such face the same duality as in section 3 gives rank at most $`t+1`$ for the target-only losses of the group, dividing each row by its positive ray scale. Apply [the independent tests, section 3](grid.md#3-a-count-for-any-grouping) at `f158d26149798ca79c0526ac674b76ca22e4c86a` with block size a sufficiently large multiple of $`\log n`$. Even separate rank $`t+1`$ per group and block requires at least $`2^{\Omega(n^2/\log n)}`$ groups. This proves (4). Equivalently, any selection of tight rows sufficient to rule out all bad vertices needs this many different index sets across the tests. For instance an extension without hidden bad vertices must have a large-dimensional fiber over $v$. Large fibers are allowed.

**Two-level extensions.** Suppose each facet slack has just two values on the vertices of $L$. Use irredundant facet inequalities in the affine hull, at most $t$ in number. If there are $m$ hidden bad vertices, then

```math
                    t\max(1,tm)(t+1)\ \ge\ (3/2)^r.               \qquad (5)
```

Thus any polynomial-size two-level extension must have exponentially many hidden bad vertices. The count is of vertices upstairs and permits repeated projections. Only the pure-ray portion of requirement 2 is used here.

Normalize each facet slack to zero or one. The resulting binary strings separate vertices by boundedness. The fiber over $v$ is a face. Every vertex outside this face has value one for some slack identically zero on the face, since the common zeros of all such slacks define it. Taking the opposite faces with that slack one gives at most $t$ faces covering the vertices outside the fiber and disjoint from it.

Independently cover all binary strings avoiding the $m$ hidden bad strings by at most $`\max(1,tm)`$ subcubes avoiding them. For $`m=0`$ use the whole cube. Otherwise read a good string up to the first bit for which the prefix admits no bad continuation. The preceding prefix agrees with some bad string and the next bit is its opposite. That bad string and the index specify a whole subcube free of bad strings. Fixing bits gives a face when nonempty because the coordinates take extremal values. Intersect the two covers to obtain at most $`t\max(1,tm)`$ faces containing no bad vertex and covering every good vertex.

Each horizontal vertex of $H$ has a vertex lift, necessarily good. On each covering face factor all the word inequalities with $`t+1`$ terms. Concatenate these factors using zeros off the chosen group for each lifted horizontal vertex. Every pure last ray point is a convex combination of horizontal vertices, so taking the same combinations of their row factors and dividing by the ray scales realizes all pure losses. This proves (5) by section 3. The use of vertices here is essential. A fractional lift of a ray point need not lie on any of the opposite faces.

## 5. A small polar passing the pure rays and failing every proper blend

Use coordinates $`z=-y_t+y_{st}`$, $`L_i=y_{tv_i}-y_{sv_i}`$ and $`L_{ij}=-y_{v_i v_j}`$. Write $`u_a=z+\sum_i a_iL_i+\sum_{i\lt j}a_{ij}L_{ij}`$. A model mixture uses the means of the singleton and pair indicators. Let $Q$ be the box image parametrized by $`B\in[0,1]^k`$ with $`y_t=k\sum_i B_i`$, $`y_{t v_i}=2k B_i`$ and zeros elsewhere. This takes $`2k`$ inequalities.

Take $R$ cut out by $`u_a(y)\le kr`$ for the following local bounds on the coefficients, intersected with a box $`[-(k^2+2),k^2+2]^D`$.

```math
        0\le a_i\le1,\qquad \sum_i a_i=r,\qquad
              a_{ij}\ge0,\quad a_{ij}\ge a_i+a_j-1 .
```

The price domain is nonempty and contains all mixture statistics. By linear duality the displayed family of bounds on $y$ takes $`2k+2\binom k2`$ nonnegative multipliers, a free multiplier and one bound on their cost, with the coefficient matching equations free. The box costs $`2D`$. All statements about support below are confined to the specified mixture family.

**Every sum fits.** Check a binary $B$ and any word. The added point's deficit to $`kr`$ is $`k\sum_i |a_i-B_i|`$. Compare the word reading with the binary coefficients $`B_i,B_iB_j`$. At the latter the word reading is nonpositive by the same identity for $g$, which holds algebraically for every cardinality. Each singleton can increase the value by at most $`|a_i-B_i|`$. On a word each pair coefficient multiplies zero or minus one. Its increase is bounded by $`|a_i-B_i|+|a_j-B_j|`$, using nonnegativity when $`B_iB_j=0`$ and the second lower bound otherwise. Summing uses exactly the available budget. The coordinate box contains every sum, and convexity gives the whole inclusion.

**Which rays pass.** With $a_i$ the singleton means of any mixture, the point having only $`y_t=-kr`$ nonzero attains the outer upper bound. Thus

```math
              h_R(u_a)=kr,\quad
              h_Q(u_a)=k\sum_i\max(0,2a_i-1),\quad
              h_R(u_a)-h_Q(u_a)=k\sum_i\min(a_i,1-a_i).
```

This is zero at pure masks and positive at every mixture with two or more distinct masks in its support. Applying the forward geometry of section 2 to these actual compact bodies gives an $H$ of cost $`O(D)`$ meeting requirement 1 and all pure tests of requirement 2. Every mixed ray is generated by $`H_0`$, yet fails requirement 2 since the only maximizing height is zero. This also realizes the large price after deletion in (3) at small original cost.

Even replacing $R$ arbitrarily with this $Q$ fixed would require $`b\ge (3/2)^r`$ on all mixtures. Fix a pure anchor, use one label of it as a pin, reserve $r$ outside labels as data and the other $r$ outside labels as padding. Take words with mode $`(0,1)`$, the pin and any subset of the data. The anchor loss vanishes. Mix weight $`0\lt\theta\lt1/2`$ on any subset mask padded outside the anchor. The box optimizer stays the anchor's unique binary point by the signs of $`2a_i-1`$. At this same point all subset losses occur at scale $`\theta`$, giving the section 3 count. The example tests the ray condition specifically. [DENSE](../om-dense/segments.md) at `ba570853c34418fbcf763174913c108e2cc76a42` and [DESCENT](../om-descent/profiles.md) at `82679b11ed95c501163d89990f42e3d558935f40` give stronger short-mixture controls with different bodies.

## 6. Scope, attribution and checks

* [MODEL](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1` compares just **one fixed order array** with the [specified padded extensions](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices). The direct $t$, $`tv_i`$ and $`v_iv_j`$ readings span the quadratic functions restricted to masks. The padded prices have quadratic dependence by their fixed coefficients and fixed extending multiplier. Their second-part word differences from the common winner give the same evaluations on all moment vertices, which span by singles and doubletons. Thus right inverses on a common image basis transport any added polytope both ways. A preimage per image vertex preserves deficits also at ties. Duplicate second-part columns as needed and in the padded direction add one factor for the first-part losses independent of the mask, using the common winner column for its offsets. This gives $`B\le\widetilde B\le B+1`$ only there. The order lower bound used here is [direct](orders.md), independent of this comparison.
* The [mixed-faces closeout](../../../../../mixed-faces/runs/mixed-faces-dec30/reports/2026-12-30-233651-closeout.md) needs complete exposed faces on its prescribed layout, with a further radius hypothesis for the numerical improvement. Neither follows from (1). [CONTROL](../../../../../../CONTROL.md) prices a full sum on all directions. Such a sum passes (1) by restriction and so $`B\le V(C_n)`$. No converse or algorithm is asserted.
* [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) treats slack factorizations for nested polyhedra. Section 1 uses attained rows and a basis to include the continuum with exact cost. The [earlier cone comparison](../../../../../universal-winner-sets/runs/winners-dec31/tickets/uw-cones/mixing.md) at `5887969c92925a40b96d28d17e6466c90a40f14f` charges classes of compatible supports and gives a common small translation. Here the polar has one exceptional vertex, both sections are paid for, and the tight-row bound uses the span of offending lifted vertices.
* [Angulo, Ahmed, Dey and Kaibel, v2, Theorem 9](https://arxiv.org/pdf/1309.2545v2#page=4) already gives exponential growth after one deletion. [Their Theorem 12 and Proposition 17](https://arxiv.org/pdf/1309.2545v2#page=6) give binary deletion and covers. Equation (5) uses the binary prefix argument **after** separating a whole exceptional fiber, and counts only hidden violations. [Pashkovich and Weltge, v2, Theorem 3.1](https://arxiv.org/pdf/1404.2752v2#page=8) force hidden vertices for minimum extensions in a different family. Here the restriction in (5) is two-level and no minimality is assumed.
* I checked the local program and semantic indexes and sampled both citation directions under the three arXiv identifiers and DOIs `10.1287/moor.2014.0694`, `10.1287/moor.2014.0673` and `10.1016/j.orl.2015.01.004`. Coverage includes arXiv 316 through 29 December 2026, S2AG CS through 10 November with citing years from 2020, July 2026 Crossref links and partial December OpenAlex updates. Several lists are empty. The FOCS DOI had no local match. Exact journal differences, priority and independent verification remain open.
* [Base.lean](Base.lean) checks the facet comparison, lowering, simultaneous inclusion, support on both sections given a positive witness, a common height from a finite list and the binary first-exit lemma. Its six axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. Polarity, factorization, counts, the geometric hypotheses of those lemmas and the box control are hand arguments. [outer.py](outer.py) tests the control on singleton grids of denominators 6 and 3 at $`r=1,2`$, at minimum pair coefficients, on all relevant words and box vertices. It checks 5,512,192 sums, 756 proper blends and 524,272 pairs of a good string and a nonempty forbidden list at four bits. These checks do not establish the asymptotic claims.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer
python3 -B "$d/outer.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Base.lean"
)
```

**Remaining question.** Can a small general extension have the required last ray points after allowing high width, a large fiber and many hidden violations? The support and deletion tests here do not settle it. A sufficient next obstruction would bound the number of different tight-row subsets needed in section 4 by $`2^{o(n^2/\log n)}`$ after any affordable redesign.
