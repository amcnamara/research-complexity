# The cost of a replacement that permits tightening

**RED · [slack](../../../../../../OBLIGATIONS.md) · author argument.** [Brief](../../../../SPRINT.md) · [Supplied lift](tightening.md) at `6815dddb37278f9dce33f2a06eb1cffd5ea2aed7`.

There is an exact matrix test for one replacement lift supporting several different tightenings. A simpler sufficient test gives a concrete change at fixed cost. On the same bodies and at most the same count as the supplied example, a replacement permits zero residual in $`O(2^k/k^2)`$ groups on every coordinate cube. The supplied lift needs $`\Omega(2^k/\sqrt{k})`$ groups on cubes retaining all free singles, even at unit residual. This separation prices the replacement. Both group counts are exponential. Neither reaches the [sprint's rank threshold](../ud-extract/transfer.md).

## 1. Exact test, including cross-group constraints

Fix a polytope $R$ and a finite list of groups. For each group $j$, fix a face $`F_j`$ of $R$, a linear projection $`P_j`$, and a nonempty finite list of desired points $`z_{jB}\in P_j F_j`$. For each row $i$ assigned to this group require support at most $`H_i`$ at price $`w_i`$ **after tightening**. This includes the brief by taking the translated columns and the support of the first body plus the translation score and the allowed scaled loss. Coincident projected columns in a group can be merged. Membership in the negative body and the prescribed first-body slacks are checked separately. The negative lift is unchanged throughout.

Choose one lift of $R$ before all the indicated group operations. Restrict to each face by equations, compose the output map and choose one lift per projected column within the group. Tighten all inequality right sides to the maxima on these choices, separately for each group. Test the actual supports. The minimum inequality count permitting all these operations equals the minimum nonnegative rank of the following matrix.

* Choose $`x_{jB}\in F_j`$ with $`P_jx_{jB}=z_{jB}`$. Use the same $`x_{jB}`$ in all rows.
* For the top rows take the facet slacks $`f_i(x)`$ of $R$ in its affine hull. For each test row take an affine function $`f_i`$ nonnegative on $R$ and agreeing on its own face $`F_j`$ with $`d_i-w_i\cdot P_jx`$ for some scalar $`d_i`$.
* Choose numbers $`e_{ij}\ge0`$ for **all** row and group pairs. For test rows in their own group require $`d_i-e_{ij}\le H_i`$. Require all entries below nonnegative. Use one column per vertex $v$ of $R$, one per group and one per desired point, respectively.

```math
 \mathcal M=\left[\ \big(f_i(v)\big)_{i,v}\quad
                   \big(e_{ij}\big)_{i,j}\quad
                   \big(f_i(x_{jB})-e_{ij}\big)_{i,jB}\ \right].
 \qquad (1)
```

Take the minimum over the stated choices. An impossible instance has value infinity. Faces can be the whole body. With independent replacements per group use the test separately and charge those choices as stipulated by the model.

**Necessity.** Write $`s(y)`$ for the vector of original inequality slacks in a lift with output $x$. In group $j$ write $`m_j`$ for their coordinatewise minimum on the selected preimages, so tightening imposes $`s(y)\ge m_j`$. For each facet, LP duality at its attained support gives a nonnegative row $`u_i`$ with $`f_i(x)=u_i s(y)`$ modulo the original equations. For a test row take optimal dual multipliers $`u_i\ge0`$ on the tightened inequalities and free multipliers on the equations. Thus on the face equations the achieved support minus the test score equals $`u_i(s(y)-m_j)`$. Before imposing the face equations $`u_i s(y)`$ is still affine in $x$ modulo the original equations, because the only new equations are affine in $x$. This supplies $`f_i`$, with $`d_i`$ equal to the achieved support plus $`u_i m_j`$. It is nonnegative on $R$. Set $`e_{ij}=u_i m_j`$ across all groups. The right factors of (1) are original vertex preimage slacks, the $`m_j`$, and selected preimage slacks less the corresponding $`m_j`$. Bounded projections and finite attained supports suffice even with unbounded fibers.

**Sufficiency.** Write a nonnegative factorization as $`\mathcal M=U[V\ M\ Y]`$. Use the lift

```math
 x\in\mathrm{aff}(R),\qquad s\ge0,\qquad Us=f(x).
```

It contains every vertex by $V$, and the facet rows force containment in $R$. For point $`x_{jB}`$ choose $`s=M_j+Y_{jB}`$ using the indicated columns. Tightening gives $`s\ge M_j`$, possibly a stronger inequality. Thus $`f_i(x)\ge e_{ij}`$ throughout the tightened lift. The own-face equations give every requested upper bound. All constraints except nonnegativity are free. This proves equality at the original budget, including the case where tighter-than-requested support is achieved.

A rank bound on just the bottom right diagonal blocks need not furnish the vertex columns, the offsets or the cross entries in (1). For example even with one trivial test, the vertex block must still pay the full extension complexity of $R$.

## 2. An additive construction with no change to either body

Given any lift of $R$, let $`S_i(x)=a_i+L_i x`$ be a family of affine functions on the physical output space. Here is a useful way to append $m$ inequalities **once**. Let $U$ be an entrywise nonnegative array with $m$ columns and rows indexed by this family. Suppose the following hold.

1. There is an affine map $J$ with $`UJ(x)=S(x)`$ everywhere. Write $`J_{\rm lin}`$ for its linear part.
2. For each group choose a vector $`t_j`$ such that every unshifted word point $p$ used in it has a vector $`V_{jp}\ge0`$ satisfying
```math
 U V_{jp}=S(p)+U t_j .
 \qquad (2)
```
3. On desired rows for this group, $`(Ut_j)_i=0`$. The vectors in (2) and the possible translations $q$ can be chosen bounded for the fixed instance.

Append free variables $z$ and constraints $`Uz=S(x),\ z\ge-M\mathbf1`$. Take $M$ large enough to allow $`z=J(x)`$ on all of $R$, and the following choices on all selected sums.

```math
 z=V_{jp}-t_j+J_{\rm lin}(q),\qquad x=p+q .
 \qquad (3)
```

The equations hold by (2). Infinitely many row indices still require only a basis of equations in the finite variables. Tightening implies $`z\ge-t_j+J_{\rm lin}(q)`$, hence $`S_i(x-q)\ge0`$ on each desired row. The old lift still describes $R$ before tightening. With a common exposed face and projection choose one lift of the translation to the corresponding negative face. Use the displayed physical sums. At a collision choose one representative. Removing duplicates only strengthens the new lower bounds. Group choices of $z$ need not coincide across groups. Each is fixed on its own column across every row of that group.

We now build (2) with $`m=O(n^2)`$ for a collection fixed before choosing coordinates, signs, group sizes, invisible prices and translations.

## 3. One list of factors for all centers

Use $`N=2n+2`$ labels, the two literals of each physical bit and two dummy labels always false. On a word let $B$ be the set of true labels. Their indicators $`b_i`$ and products $`b_i b_j`$ extend affinely to the correlation coordinates by ordinary expansion, taking opposite-literal products as zero. In this section the row index is a set $A$ of labels and pair coefficients $`d_{ij}\ge a_i a_j`$ with $`a_i={\bf1}_{i\in A}`$. Write $`s=|A|`$ and $`F(t)=1-t+t(t-1)/2`$. Use the following affine slack functions

```math
 S_{A,d}(p)=1-\sum_i a_i b_i+\sum_{i\lt j}d_{ij} b_i b_j
 =F(|A\cap B|)+\sum_{i\lt j}(d_{ij}-a_i a_j)b_i b_j .
 \qquad (4)
```

The last equality is on words. At general outputs the first expression means the affine extension. We require one group to have rows obtained from a fixed center $G$ by adjoining exactly two new labels. The pairs and the coefficients may vary over the group.

For **every** $A$, including off-group rows, write

```math
 \begin{aligned}
 g&=|G|,\quad m=s-g,\quad E=|G\setminus A|,\quad h=|A\setminus G|=m+E,\\[0pt]
 b&=|G\cap B|,\quad v=|(A\setminus G)\cap B|,\quad l=|(G\setminus A)\cap B|.
 \end{aligned}
```

Here $m$ is a signed integer local to the identity, unrelated to the preceding factor count. The nonnegative sum

```math
 P=\sum_{\{i,j\}\subseteq A\setminus G} F(b+b_i+b_j)
   =\binom h2 F(b)+(h-1)(b-1)v+\binom v2
```

uses one row function $`a_i a_j`$ per unordered pair. Restriction to pairs outside $G$ is on the column side. Expanding $`F(b+v-l)`$ gives, with $`C(t)=t(t-1)/2`$ even for negative arguments,

```math
 \begin{aligned}
 F(|A\cap B|)-P
 &= (1-C(m))F(b)+(2-m)(b-1)v\\[0pt]
 &\quad -m E F(b)-C(E) F(b)-E(b-1)v\\[0pt]
 &\quad +(2-b)l-vl+C(l).
 \end{aligned}
 \qquad (5)
```

Each correction is a sum of **signed column coefficients times nonnegative row functions**. Use the following fixed list. In the first line include both positive and negative parts, denoted by $`[x]_+=\max(x,0)`$ and $`[x]_-=\max(-x,0)`$.

* For each $`0\le j\le N`$ use $`[1-C(s-j)]_\pm`$ and $`[2-(s-j)]_\pm a_i`$ for each label $i$. In (5) take only $j=g$.
* Use $`1-a_i`$, $`s(1-a_i)`$, $`(1-a_i)(1-a_j)`$ for distinct labels, and $`(1-a_i)a_j`$ for distinct labels. Indeed expand $`-m E=g E-s E`$. The factors in $E,l$ use missing labels in $G$, the factors in $v$ use present labels outside, and each of the two binomials involving $E$ or $l$ counts pairs of missing labels.
* Add the $`a_i a_j`$ for $P$ and $`d_{ij}-a_i a_j`$ for the last sum in (4). Only these two families need not vanish on the desired rows.

The first two lines used for a center vanish whenever $`G\subseteq A`$ and $`s=g+2`$. On each of those correction slots add to **all** column coefficients for this center the maximum of zero and the negative of the least coefficient over the finite word list. Set the remaining offsets to zero. This is precisely a vector $`t_G`$ as required in (2)–(3). It does not depend on the word. The resulting column vectors are nonnegative and valid simultaneously on *all* rows. In particular no cap on $`d_{ij}`$ was used.

To check the affine map condition, take any one center. Subtract $`t_G`$ from its column vectors. They realize $S$ at the zero, singleton and two-bit words, which are an affine basis of the physical display (subtract singles to get each pair unit). Affine interpolation gives the required $J$. The number of slots is at most

```math
 2(N+1)^2+2N+5\binom N2 .
 \qquad (6)
```

## 4. All coordinate cubes with arbitrary legal prices

Start with any lift of $`R=C_n+Q`$. Append (6) once. Also append loose upper and lower bounds on the physical singles, all pairs and each difference of a pair from either incident single. This costs $`2n+6\binom n2`$ further inequalities. The lower and upper bounds initially contain $R$. These are all the changes to the positive lift. The negative lift remains unchanged.

Choose any coordinate cube as in [the coordinate tests](pairs.md#which-rows-are-permitted), including arbitrary complements. Allow a common exposed face retaining it and a common projection, **without any single-readout condition**. Take any point $q$ on the exposed negative face. On each required column use its physical sum as in (3), before projection. After tightening, every possible physical output $x$ has $x-q$ in the affine hull of the chosen cube. Indeed all pinned singles are fixed. A pair to a pinned zero is zero there, and a pair to a pinned one equals its other single. These are exactly the needed affine equations since the free singles and pairs affinely span their dictionary. A larger initial face causes no problem.

Pull back any test price and normalize by its prescribed scale. On this affine hull its support slack for the first body is (4), by [equation (2) of the coordinate calculation](pairs.md#which-rows-are-permitted). Represent a free bit by the literal that is true for its logical one. Put $`d_{ij}=0`$ off active pairs. This uses the true first-body support as required in the brief. Agreement on the binary cube implies agreement on the entire affine hull. Thus $`S_{A,d}(x-q)\ge0`$ gives the exact bound at the translated price. A retained column with a single hit gives equality. All fresh residuals are zero, including after projection. Within a group these preimages work for all legal coefficients.

**Grouping.** Cooper, Ellis and Kahng, [Theorem 9, v1](https://arxiv.org/pdf/math/0309081v1#page=8) ([JCTA, November 2002](https://doi.org/10.1006/jcta.2002.3290)), give an asymmetric covering by $`O(2^k/k^2)`$ centers at radius two. This established result covers every binary word by removing at most two ones from some center. Complement both sides to get sets $G$ such that every target row set contains a center and adds at most two labels. Assign each row to one such center and split by the number $`j\in\{0,1,2\}`$ added. The number of groups grows by at most three. In each group add both dummy labels to the row and $j$ of them to its center. The difference now has size exactly two. Dummy labels do not affect (4), taking their pair coefficients equal to $`a_i a_j`$. Discard the empty row. The physical cube, permutation, complements, primary face, projection and common translation may all be chosen **per group**, since the same list includes every center. Across groups the lift is fixed but the preimages can change. The construction is existential and deterministic once the cover is chosen.

## 5. Comparison at the exact supplied budget

In [the coupled example](tightening.md#statement), keep the same negative formulation and spend $`b_0+2ng`$ positive inequalities using the initial lift and one independent mass-one copy on each star. This saves $`2ng`$ positive inequalities. Sorting $`2(n-1)`$ unrestricted numbers requires at least $`\log_2((2n-2)!)`$ comparisons by counting strict orders. Hence for all sufficiently large $n$ the saving exceeds (6) plus the loose physical bounds. We can make the replacement above **within the original positive budget**, regardless of the starting costs or scales. The upper bound applies even when the initial pair itself had no known successful extraction.

For any growing $`k\le n`$, full retention in the supplied lift costs at least $`\binom{k}{\lfloor k/2\rfloor+1}=\Omega(2^k/\sqrt k)`$ groups at unit residual. The replacement reaches zero in $`O(2^k/k^2)`$. A change of formulation can thus save a factor of order at least $`k^{3/2}`$ in this test with no change in bodies or budget. This also disproves extending the supplied group bound to every lift of that size. The order of groups achieved is still much too large for the sprint target. The construction gives no automatic slack in an arbitrary initial budget for the extra inequalities. The matrix test (1) remains exact without slack.

## 6. Evidence and comparison

* Braun, Fiorini, Pokutta and Steurer [v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) ([journal](https://doi.org/10.1287/moor.2014.0694)) compare a nested pair with a nonnegative factorization, with a possible extra constant. Here one must realize the original body before every tightening. Attained supports, the offset columns and the choice of row extensions to $R$ give the exact simultaneous test (1). The [additive section construction](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/redesign.md) at `7b0e4181d64aec78125aee2b67a7b63e2d7b6580` permits changing the bodies by common addition. Here (2)–(3) keep both bodies fixed and pay for inequalities in one lift. The [grouped transfer](../ud-extract/transfer.md) at `3f81e3e52cf1cf61413d3e04a93af16e00b6c814` uses the resulting rows conditional on the group count.
* The asymmetric covering estimate is a published input. The shared factors on all rows, the recentering by column offsets and the comparison of presentations here are author arguments. Priority is open.
* [Integer replay](replacement.py) checks (2) on all 32,768 triples of sets on five labels including 2,560 own-group triples, with varying excess pair costs. It also checks the attained minima on the desired rows for 3,200 padded literal cases with three free bits and a pin. [Lean](Replacement.lean) checks the pair expansion, identity (5), the achieved upper bound from (1) and the tightened inequality in (3). Lean 4.19 at trust zero with fatal warnings reports only `propext`, `Classical.choice` and `Quot.sound`. The duality, assembly, counting, covering application and quantifiers remain hand proofs.

```sh
t=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-red
python3 -B "$t/replacement.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Replacement.lean")
node graph/github_math.cjs "$t/replacement.md"
node --test graph/test_markdown_math.cjs
```
