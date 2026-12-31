# Simultaneous slot pruning can save a vanishing fraction on every short face

**[Signed obligation](../../../../../../OBLIGATIONS.md) · author candidate · unrestricted rate open.** One supplied representation can make almost all comparisons tie on *every* eligible cone. Jointly fixing slots for the complete projected scalar still leaves almost every gate. The surviving readings are almost all linearly independent, even allowing free raw inputs. Yet replacing the scalar computation saves almost everything. This separates two deletion rules in the exact same model.

## Quantifiers and cost

Use the [sprint model](../../../../SPRINT.md) with all singles and unordered pair prices real, free signed affine operations, unlimited depth, skips and sharing. A finite uniform error bound on the whole space is handled first by dilation as in [the control](radius.md). Take any homogeneous exact graph with $M$ physical binary maxima for $`h_m`$. Fix any constant $`c\gt0`$ and put $`k_0=\lceil c\log_2 m\rceil`$.

For all sufficiently large $m$ there is one equivalent graph with $`W=m^{O_c(1)}(M+1)`$ physical maxima with the following guarantees. Choose afterwards any $`1\le k\le k_0`$, any price $q$ and any linear $P$ mapping the **whole** maximizing face $F$ of $`C_m`$ onto $`C_{m-k}`$.

* Use the directional graph with input $`P^\top u`$, taking the strict slots at $q$ and keeping the maxima at ties. Fix any subset of ties to either slot simultaneously at all consumers. Require just the final answer $`h_{m-k}(u)`$ at all real $u$. Then $`W-O(W/m^3)`$ maxima must remain. In fact the proof allows **any** simultaneous slot substitutions in the projected homogeneous graph that achieve this answer, even if some fixed choices differ from the strict signs.
* The remaining maximum readings as functions of $u$ span dimension at least $`W-O(W/m^3)`$ modulo linear functions. Thus even a new circuit required to make all these readings available by free linear maps needs this many maxima. This covers subsequent exact recovery by eliminating zero or proportional gaps and linear dependencies. It does not cover a change that discards the readings and preserves only the scalar.
* A legal redesign that keeps only the scalar returns a child with at most $M$ maxima, hence loses at least $`1-M/W`$ of the supplied graph. The parent can be chosen irreducible under all simultaneous slot fixes. It is still far from a minimum under complete redesign.

The first assertion applies to an actual derivative, since the derivative is the support of $F$ by the finite winning-vertex formula. Its projection gives the same scalar on every child price. Applying the assertion without any extra fixes bounds the original strict count too. Dead gates can be fixed for free, even if their readings are incorrect. All constants below can depend on $c$.

## The graph

Use [the sign patterns lemma](patterns.md) with $`K=2k_0`$, block length $b$, $`n=m-b`$ and $`N=2^b`$. For each first-block sign pattern $`\sigma`$ use one copy of the original graph to supply the support restricted to that pattern. This costs $M$ per copy. Freeze those bits in the score, pass the remaining singles with their induced linear shifts and all remaining pairs to the old graph, padding unused prices by zero. Add back the constant term in the remaining bits, which is linear in the prices.

There is a useful property even of a *formal* linear resolution of this copy, obtained by choosing slots arbitrarily. If its ambient coefficient vector is $Z$, then

```math
\Phi(Z)=\sigma w^\top\quad\text{for some }w\in\mathbb R^n. \qquad (8)
```

Indeed the coefficient of the cross price $`(i,b+j)`$ is the fixed bit times the coefficient of the outside single $`b+j`$. We use no other restriction on $w$. In particular no formal gradient is assumed to be a vertex or even feasible.

For each of the $N$ centers $z$ form three maxima $A,B,C$ over the corresponding nonempty classes $`\mathcal A,\mathcal B,\mathcal C`$ of pattern supports. These binary trees use $`N-3`$ new gates per center and share the pattern copies. Each resolved arm still reads just one pattern, even after arbitrary internal slot fixes.

Set $`T=m^3(M+N+m^4+1)`$. At each center form the following chain, with separate coefficients at every center. Subscripts $z$ are suppressed.

```math
\begin{aligned}
E&=\max(A,C),\qquad Y=E-A,\qquad X_0=B-A,\\[0pt]
X_i&=\max\{X_{i-1}-(t_i-1)d_iY,\ t_iX_{i-1}\}
\qquad(1\le i\le T),\\[0pt]
R&=\prod_{i=1}^T t_i,\qquad H=A+\frac{X_T-X_0}{R-1},\\[0pt]
J&=\max\{H,\ C+s(C-E)\}.
\end{aligned} \qquad (9)
```

Choose $`t_i\gt1`$, $`d_i,s\gt0`$. Call the first stage slot low and the second high. The output is $`\sum_z a_z J_z/\sum_z a_z`$ with $`a_z\gt0`$. Take all these parameters jointly algebraically independent over the field generated over the rationals by the old graph coefficients. The field is countable at every finite choice. The parameters are fixed before any face or projection is supplied.

**Identity.** If $`X_0\ge0`$, all high slots win weakly and $`H=B`$. If $`X_0\le0`$ the readings can only decrease, so $`H\le A`$ with equality when $`Y=0`$. When $`C\ge A`$ the other terminal slot equals $C$, and otherwise it is below $A$. Hence $`J=\max(A,B,C)=h_m`$ everywhere. [Tilt.lean](Tilt.lean) checks this identity for an arbitrary nonempty chain. The total cost is

```math
W=NM+N(N-3+T+2)=N(M+N-1+T). \qquad (10)
```

In particular $`N=m^{O_c(1)}`$. The construction would preserve polynomial size if the starting graph family had it. The degree overhead can be large.

## Isolating a slot without fixing the projection in advance

Select one actual vertex $`p_m(x_y)\in F`$ over each child vertex $`p_{m-k}(y)`$. This gives a set $S$ of $`2^{m-k}`$ distinct words. The rank of $P$ is $`D_{m-k}`$ since the child has full dimension, as seen using the empty word, singletons and pairs. Write

```math
\delta=\dim\ker P=D_m-D_{m-k}\le k_0m.
```

Fix any legal simultaneous pruning. For every child vertex take **all** full-dimensional open cells inside its unique winning cone and all resolutions of persistent ties there, respecting fixed slots and sharing. A finite subdivision suffices. Use one column per vertex, cell and resolution, repeating the chosen preimage as needed. Let $Z$ denote the ambient linear output vector in a column, before applying $P$. Exactness on the open cell implies

```math
P(Z-p_m(x_y))=0 .
```

Thus the matrix of all ambient differences has rank at most $`\delta`$. The resolution labels and preimages are now frozen. Every minor of order $`\delta+1`$ vanishes **identically as a rational function of the graph parameters**, since its denominator is nonzero at the chosen tuple, its coefficients after clearing denominators are in the old field and that tuple is algebraically independent. Crucially, $P$ has disappeared from the minors. The labels can depend on $P$ and on the parameters. The argument does not assert that each component of the weighted average separately projects to the correct value.

Pick a center and stage $j$. Set just that center's averaging weight to one and all others to zero. In its chain set $`t_j=2`$, $`t_i=1`$ for $`i\ne j`$, leaving the other centers' denominators nonzero. All other stages in this chain act as identities on the frozen words. Use two specializations, first $`(d_j,s)=(0,0)`$, then $`(-1,-1)`$. The resulting formal output vectors are those of the following arms on the **same** resolutions.

| Frozen terminal and stage | First | Second |
|---|---|---|
| $H$, high | $B$ | $B$ |
| $H$, low | $A$ | $E$ |
| Other terminal slot | $C$ | $E$ |

The low reading gives $`A-d_jY`$ and the other terminal slot gives $`C+s(C-E)`$. Read $E$ by its frozen choice of $A$ or $C$. These substitutions concern polynomial identities only. No feasibility of the specialized words is needed. [Block.lean](Block.lean), `isolate`, checks the product calculation for the first specialization of $H$.

Each of the two specialized error matrices still has rank at most $`\delta`$. Let $L$ be the image under $`\Phi`$ of the sum of their column spaces **and** $`\ker P`$. Then

```math
\dim L\le3\delta\le2Km. \qquad (11)
```

Every arm thus read on a cell for $y$ has cross matrix equal to $`D(x_y)`$ modulo $L$, since the arm resolutions themselves contain no new parameters. This is why we included *all* cells and compatible choices.

## What is forced to survive

Call a center good if it has the sign patterns lemma's guarantee for $S$. This excludes only $`O(N/m^4)`$ centers. At **any** stage $j$ of a good center apply the lemma to (11). Denote the child vertices of the three representatives by $`p_A,p_B,p_C`$ and their cross matrices by $`D_A,D_B,D_C`$. The vertices are distinct since their representatives belong to different classes in the section. The subspace and witnesses may depend on the stage and pruning.

For any open-cell column at one of these child vertices, both readings in the table must use its own class. A wrong class would give the forbidden representation of $`D_A,D_B`$ or $`D_C`$ by (8). Consequently the table forces the following choices on all such columns.

| Child vertex | Terminal | Stage $j$ | Choice at $E$ |
|---|---|---|---|
| $`p_A`$ | $H$ | low | $A$ |
| $`p_B`$ | $H$ | high | unrestricted |
| $`p_C`$ | other | unrestricted | $C$ |

Hence the terminal, $E$ and stage $j$ are all free. This applies to every stage of the same good center, using the uniformity in $L$. No losses from different restrictions are added. In particular **all these comparisons originally tied** when the strict slots at $q$ were fixed in forming the derivative.

## Two ends of a price path

Keep the witnesses and $L$ for $`j=1`$ from now on. The symbols $A,B,C$ now refer to the possibly pruned arms as actual functions of child price $u$. Since the chain is free, (9) still computes their maximum regardless of their meanings. On the full-dimensional open cells in the three respective winning cones of the child, the corresponding arm wins strictly among $A,B,C$.

* At $`p_A`$ one has $`E=A\gt C`$ and the low choice gives $`X_0\lt0`$ because $`Y=0`$.
* At $`p_B`$ the high choice and the terminal $H$ force $`B\gt A,C`$. Indeed if $`C\le A`$, then $`Y=0`$ and high requires $`X_0\gt0`$. If $`C\gt A`$, the terminal must beat $C$, so $`H\le\max(A,B)`$ requires $`B\gt C`$.
* At $`p_C`$, $`E=C\gt A`$ and the other terminal beats $H$, so $`B\lt C`$ since $`B\ge A`$ would give $`H=B`$.

Strictness at each forced comparison follows because either resolution of a persistent open tie was included. By continuity the corresponding weak inequalities hold on the closed cones.

Any two of the child vertices span an exposed edge. The negative product of Hamming distances to their two words vanishes exactly there among the binary words. It is a quadratic score after reducing squares and dropping a constant. In the hyperplane equating the two scores, the prices exposing just this edge therefore have relative interior of codimension one in the ambient price space.

At prices exposing the edge between $`p_A`$ and $`p_C`$ the arm readings satisfy $`A=C\ge B`$. There is a price exposing exactly that edge with $`A=C\gt B`$. For otherwise take a relatively open patch of the edge's normal cone where $B=C$, incident to a single full-dimensional cell on the $`p_C`$ side. Such a patch exists by finiteness of the polyhedral subdivision. Use the resolved ambient arm coefficients $`Z_A,Z_B,Z_C`$ from that cell. For some real $`\lambda`$,

```math
P(Z_B-Z_C)=\lambda(p_A-p_C).
```

Indeed the linear form vanishes on the patch. Here $`\Phi(Z_C)\equiv D_C\pmod L`$ by the table, and $`\Phi(\ker P)\subseteq L`$. Thus

```math
\Phi(Z_B)\equiv(1-\lambda)D_C+\lambda D_A\pmod L.
```

If $`\lambda=1`$, this contradicts protection of $`D_A`$ against the $B$ class. Otherwise solve for $`D_C`$ and use (5) from [the lemma](patterns.md), which already allows $`D_A`$ in the enlarged space. The coefficient need not be convex. Exchanging $A$ and $B$ in this edge argument gives a price exposing just the other edge with $`B=C\gt A`$.

At the first price, $`Y=0`$ and $`X_0\lt0`$. At the second, $`X_0,Y\gt0`$. For each stage $i$ the sign of high minus low is the sign of

```math
L_i=X_{i-1}+d_iY .
```

It is negative at the first price and positive at the second. Positive convex combinations of the two prices have the unique winning vertex $`p_C`$, since it is the only common winner. Thus both signs occur on open sets **inside the same** open convex cone where this vertex wins. We next rule out an explanation by pre-existing walls alone.

## A fresh change of slope

Order all arms and $E$ gates first, then all stages in any order respecting their chains, then terminals. Let $`F_0`$ be the field generated over the old field by every new parameter except the tilts $`d_i`$. Index all tilts across the graph in stage order. At each stage consider the field generated by $`F_0`$, the entries of $P$ and the earlier tilts. Call the stage exceptional if its tilt is algebraic over this field. At most $`D_mD_{m-k}\le m^4`$ stages are exceptional. Indeed all $`NT`$ tilts are algebraically independent over $`F_0`$. Adjoining $P$ contributes at most its number of entries to transcendence degree, and each later nonexceptional tilt contributes one. The final degree must be at least $`NT`$.

Fix a nonexceptional stage of a good center. Earlier functions are linear on the chambers of a finite arrangement of hyperplanes with coefficients in the current field. Use every nonzero formally resolved earlier comparison form on child prices. Earlier fixed choices are constants in this description. Dependence of the pruning decisions on later coefficients makes no new real coefficients available.

In the open cone of $`p_C`$, $`Y\gt0`$ on the full-dimensional cells. It is therefore positive throughout each open chamber there, by linearity, nonnegativity and density. The form $`L_i`$ cannot vanish identically on such a chamber, since that would express $`d_i`$ as a ratio of coefficients in the field.

Suppose $`L_i`$ never changes sign inside an earlier chamber in this cone. Connect points of opposite signs in generic chambers by a segment inside the cone avoiding the finitely many pairwise intersections of distinct hyperplanes, each intersection having codimension at least two. This is possible by perturbing the endpoints within open sets. Two adjacent chambers must have opposite signs, so $`L_i`$ vanishes on a relatively open patch of their common wall.

Use the earlier forms on the negative side. On that patch both $`Y`$ and $`X_{i-1}`$ must vanish. Otherwise restricting the equation $`X_{i-1}+d_iY=0`$ to the wall would determine $`d_i`$ in the earlier field, since a hyperplane over that field has a basis over it. With $`Y=0`$, each stage of (9) maps only zero to zero. Hence $`X_0=0`$ there as well, giving $`A=B=C`$ on the patch.

Inside the negative chamber one has $`B\lt A\lt C`$. Indeed $`X_0\ge0`$ would keep every stage nonnegative. Choose the arm forms there, restricting to an incident full-dimensional cell for the rest of the graph if necessary. The two positive forms $`C-A`$ and $`C-B`$ vanish on the wall and are unequal. Thus for some $`\lambda\ne1`$,

```math
P(Z_C-Z_B)=\lambda P(Z_C-Z_A).
```

Since $`\Phi(Z_C)\equiv D_C\pmod L`$, solving for $`D_C`$ modulo $L$ expresses it using one $A$ and one $B$ cross matrix, contradicting (5). The strict ordering on the negative side is important. Two identical forms would not give this contradiction.

So the sign does change inside some earlier chamber. The two linear slots of this maximum there differ by a sign-changing form. Its reading is nonlinear on that chamber while all preceding readings and raw inputs are linear. It increases the span dimension by one. This proof applies *after* any allowed simultaneous pruning, without assuming the formal words of the pruned arms were ever attained in the original graph.

## Prune the parent first if desired

Among all simultaneous slot substitutions preserving the parent scalar on every real price, choose one with the fewest free maxima. Such a choice exists because there are only finitely many possibilities. Call its size $`W_0`$. By composition no nonempty additional set of slot substitutions can preserve that parent. The proof above also applies with $`k=0`$, $`q=0`$, $`P=I`$ and the whole set of words. Thus $`W_0`$ already includes all stages at all but $`O(N/m^4)`$ centers.

At any eligible child price, derivative substitutions in this pruned parent need not follow the original signs. But they compose with its parent fixes into a single slot assignment of the original projected graph. Every estimate above allows just this. Hence the same claims hold relative to $`W_0`$. The witnesses are chosen anew for the actual child, with no inherited sign assumption. The original cost $M$ still gives a legal redesign for this parent and its children.

## Net deletion under the two rules

By (10) and the choice of $T$, the number of counted readings is at least

```math
(N-O(N/m^4))T-m^4=W-O(W/m^3).
```

Every new circuit reproducing them by linear readouts must have at least this many physical maxima, because each maximum can add only one scalar to the span modulo linear functions. Biases do not help by dilation, applied to each exact homogeneous readout. A zero gap uses no new dimension and proportional gaps need at most one positive part between them, since $`[-g]_+=[g]_+-g`$. The bound is for simultaneous slot fixing followed by preservation of the resulting readings. It puts no restriction on a sequence of changes that can abandon these readings.

For this supplied graph the fraction available from the tested pruning rule is $`O(m^{-3})`$ uniformly for $`1\le k\le k_0`$. This misses every constant fraction and (2) for every fixed power $`m^A`$, including every fixed integer $`A\ge4`$. It also misses cubic, near cubic and the example of a first diverging gain. Their right sides for $`k=O(\log m)`$ are respectively asymptotic to $`3k/m,3k/m,2k/m`$ by the logarithmic derivative or direct expansion.

**Allow complete redesign.** Ignore the supplied chains and trees, and use **one** copy of the original $M$-gate graph on the child price padded by zeros. Every child word extends, and all completions have the same score. This is a single exact child for all prices, with every replacement maximum paid. The net loss is at least $`W-M`$, exceeding the requested losses for this supplied graph at large sizes. Even preserving the three incoming arms of one intact chain, replacing (9) by two maxima saves $T$ gates everywhere. This is already a cheaper *parent*. No comparison rate for $`G(m)`$ follows, and none for the unrestricted two-lift minimum $`V(m)`$.
