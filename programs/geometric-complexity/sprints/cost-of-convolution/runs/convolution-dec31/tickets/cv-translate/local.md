# Exactly what the sublists say near the target

**Local decision for the same pair.** Keep the notation of [the face grouping](faces.md), including (16) for the candidate fixed linear combination. Assume $`R=C+Q`$, both lifts priced, free equations and all signed real objectives including ties. Use compact images of the tight faces, so unbounded fibers are allowed. Here “near” means on some open neighborhood of **all** of $C$ chosen after the presentation is fixed. There is no numerical tolerance in the indicator values.

Two facts characterize this restricted test.

* The entire family of local domain memberships is determined by the normal cones of the two summands $`C,Q`$ and the smallest containing face $`\tau(I)`$ of each negative image $`P_I`$. There is an exact criterion for all implications from intersections below.
* A fixed linear combination of the $`1_{T_I}`$ equals $`1_C`$ near $C$ **if and only if**

```math
 \sum_{\tau(I)=F}w_I=(-1)^{\dim F}
 \qquad\text{for every nonempty face }F\le Q .
 \qquad (21)
```

Hence all the size bounds in [(18)–(19)](faces.md) already hold locally. The pointwise identity (17) for each group on all of space is stronger. A partial Euler sum can pass (21) and fail (16). This distinction persists with a single common addition to an interval. The two tests do not assess whether a proposed pair is correct in the first place.

## Exactly which local implications hold?

Write $`N_X(z)`$ for the outward normal cone at a point of a polytope $X$, and $`N_X(F)`$ for normals maximized on the **whole** face $F$, possibly also elsewhere. No quotient by the normal space of the affine hull is needed. Define for each $`z\in C`$

```math
 H_I(z)=N_C(z)\cap N_Q(\tau(I)).
```

This is the normal cone of $`T_I`$ at $z$. In fact $`C\subseteq T_I`$, and equality of the support with $`u\cdot z`$ requires both $`u\in N_C(z)`$ and $`\min_{p\in P_I}u\cdot p=h_Q(u)`$. The latter condition says precisely that the maximizing face of $Q$ contains $`\tau(I)`$. Conversely these conditions give equality. In particular $`T_I`$ and $`R+(-\tau(I))`$ have the same tangent cone at $z$. The local sets coincide, since the inequalities strict at a point of a polyhedron stay strict in a neighborhood of it. This holds simultaneously on a neighborhood of $C$ by taking local intersections for finitely many labels and the union over points $z$.

For any subfamily $`\mathcal A`$ and any consequent label $J$, we therefore have

```math
 \bigcap_{I\in\mathcal A}T_I\ \subseteq\ T_J\ \text{near }C
 \quad\Longleftrightarrow\quad
 H_J(z)\subseteq\sum_{I\in\mathcal A}H_I(z)
 \quad\text{at every vertex }z\text{ of }C .
 \qquad (22)
```

An empty sum is $`\{0\}`$. Indeed at a point of $C$ the active inequalities of the intersection are the pooled active inequalities. The normal cone is their conic hull by Farkas, also when equalities are represented by opposite inequalities. This gives the sum. Inclusion of the local sets reverses the normal cones by polarity, with the converse by the same local description. It suffices to test vertices. For any $`x\in C`$ choose a vertex $z$ of its smallest containing face. Then $`N_C(x)`$ is the face of $`N_C(z)`$ cut by $`u\cdot(x-z)=0`$. If a vector of this face is a sum of vectors in $`N_C(z)`$, all summands are in the face. Thus (22) at $z$ gives the required inclusion at $x$.

For a consequent equal to $C$, replace $`H_J(z)`$ by $`N_C(z)`$. In that case local inclusion implies global equality, since a point of the convex intersection outside $C$ would give outside points arbitrarily close by a segment from $C$. For general consequents this inference fails. For example in the interval test below the domain of the empty list agrees locally with a smaller domain tagged by the same whole face, yet is strictly larger globally.

## Local fixed weights

For necessity of (21), the [cap proof](faces.md) works in an arbitrarily small neighborhood. For each $u$ choose $`z\in F_C(u)`$ and intersect the cap with a small closed cube around $z$ contained in the neighborhood. At level $`h_C(u)`$ all domains contain $z$. At level $`h_C(u)+\epsilon`$ any domain reaching strictly higher meets the clipped cap, by a segment from $z$ to a higher point for sufficiently small common $`\epsilon`$. Thus the identical sums over $`\tau(I)\subseteq F`$ and the same order inversion apply. This proof even works from neighborhoods of just the vertices of $C$ with **common coefficients**, choosing one vertex on each exposed face.

For sufficiency replace every domain locally by $`R+(-\tau(I))`$, as justified above. Grouping gives $`\sum_F(-1)^{\dim F}1_{R+(-F)}`$, which equals $`1_C`$ by [(20)](faces.md) reflected and convolved with $`1_R`$. Integration only forces group **totals** for this local test. The whole-space linear test forces a separate indicator identity on each group.

### A partial Euler sum passing locally but failing globally

Start with $`C=[0,4]`$ and add $`Q=[0,4]`$, giving $`R=[0,8]`$. Use two positive inequalities and a negative simplex of dimension five with six weights. Its vertex images are $`0,4,1,2,3,2`$ in order. Add five redundant rows, each the nonnegative sum of weights **outside** a specified set of vertices. Use these sets, with vertices numbered from zero.

```math
 \{0\},\quad\{1\},\quad\{2,3\},\quad\{3,4\},\quad\{2,4\}.
```

The total cost is $`2+6+5=13`$. For marking use only the five added rows, keeping the other six for feasibility. The nine feasible labels have signs $`(-1)^{5+|I|}`$. The two endpoint groups each carry $`+1`$. The group tagged by $Q$ carries $`-1+3-3=-1`$ from the empty list, three edges, and their three pairwise intersections. This passes (21). Globally at $`x=-3`$ the empty list contributes $`-1`$ and the endpoint at four gives $`+1`$. Two edges reach the vertex with image three, adding two, and their common vertex subtracts one. The total is one outside $C$. For (22) compare the empty-list domain $`[-4,8]`$ and the domain $`[-2,6]`$ at the vertex with index three. Both contain a neighborhood of $C$.

The [integer check](faces.py) visits all endpoints and intervening half-integers after this marking. The discrepancy sets are $`[-3,-1)`$ and $`(5,7]`$. This concerns a **partial** sum. With the complete original incidence formula [A–C](audit.md) apply.

## Even a rule chosen for one point pays

The following strengthening of [the anchor bound](anchors.md) uses **arbitrary** functions of the membership bits. For $`z\in C_n`$ let $`M(z)`$ be the $`(n+1)`$-square symmetric matrix with top left entry one, first row and column after that the singles, remaining diagonal the singles, and remaining off-diagonal the pair coordinates. At a binary column $`p(x)`$ it equals $`(1,x)(1,x)^\mathsf{T}`$. Set $`m=\mathrm{rank}\,M(z)-1`$.

Fix $`p\ge1`$, $`b\le n^p`$ and $n$ sufficiently large. For **each** point $`z\in C_n`$ satisfying

```math
 m\log_2(n+1)\le n/2,
 \qquad (23)
```

suppose some function of memberships of feasible sublists on $k$ original marked rows gives $`1_{C_n}`$ on any open neighborhood of $z$. Then

```math
 k=\Omega_p(n^2/\log\log n).
 \qquad (24)
```

The neighborhood, the subset and the function can all be chosen **after** $z$. The bound even applies separately to a new correct pair at each such point under the same budget, provided each pair is still correct on all objectives. Condition (23) includes every vertex, every convex combination of at most $`1+n/(2\log_2(n+1))`$ binary columns, and every point of every face of dimension at most $`n/(2\log_2(n+1))`$. The conditional quadratic version from [the preprint input](anchors.md) has the same localization. These are uniform lower bounds for the indicated points. They do not add costs across points. For an interior point a constant local rule would suffice.

### A common face over the empty word

Use any expression of $z$ as a convex combination of binary columns, keeping its positive coefficients. The augmented words $`(1,x)`$ span a space of dimension $`m+1`$, since the kernel of the positive combination of their outer products is precisely their common orthogonal complement. The underlying words therefore have affine span of dimension $m$. This also proves the face-dimension assertion by projection onto singles. Complement the coordinates of one word to make that word zero. The change is an affine automorphism on singles and products, by expansion, and is its own inverse. Apply its linear part to the added body and the affine map to the positive body and target. All domains transform by the same affine map and the inequalities are unchanged. The transformed words now have linear span of dimension $m$.

Take $m$ words forming a basis of that span. Look at the $n$ bit **columns** on them, in $`\{0,1\}^m`$. Choose an inclusion-maximal set $J$ of indices with distinct subset sums of the corresponding columns. For $`d=|J|`$,

```math
 2^d\le(d+1)^m,\qquad d\le m\log_2(n+1)\le n/2 .
```

Every other column is a combination of the selected ones with coefficients $`a_{ij}\in\{-1,0,1\}`$. Indeed adjoining it gives a collision between two subset sums, and it must occur on exactly one side. This is the standard dissociation observation in [Lev and Yuster, v1, p. 1](https://arxiv.org/pdf/1005.0155v1#page=1). Zero and repeated columns cause no problem. The relations hold on every word in the chosen span.

For each $`i\notin J`$ put $`L_i(x)=x_i-\sum_{j\in J} a_{ij}x_j`$. On binary words the following is a sum of nonnegative integers and it is affine on the lifted columns after reducing bit squares.

```math
 \sum_{i\notin J} L_i(x)(L_i(x)-1).
 \qquad (25)
```

The zero face $E$ of this form consists of convex combinations of words on which every residual is zero or one. The singles $`L_i`$ and pair products $`L_i L_j`$ thus define an affine map $`\pi`$ of $E$ onto $`C_s`$, where $`s=n-d\ge n/2`$. Surjectivity holds by the section setting the selected bits to zero and allowing the other bits to vary freely. This section extends affinely to $`C_s`$ by padding its singles and pairs with zeros. Every original supporting word after the coordinate flips lies on $E$ and maps to the empty word. Hence so does the transformed point $z$. This includes $`m=0`$, with the whole target as the face.

### Returning the tests to the original ambient space

The facets of $`C_s`$ selected in [(14) of the anchor proof](anchors.md) **all contain the empty word**. The slack there vanishes at zero and the passage to ambient facets preserves that tie. Let $G$ be one such facet. The pullback $`E\cap\pi^{-1}(G)`$ is a face of a face of $`C_n`$, hence a face of $`C_n`$. It contains $z$. It cuts the affine section precisely in $G$ under the identification with $`C_s`$.

Choose an ambient facet containing the pullback but missing part of the section. Such a facet exists since the pullback is the intersection of its containing facets inside $`C_n`$ and the section is not contained in it. Its restriction to the section cuts exactly $G$ by maximality, with a positive multiple of the facet slack. This argument permits a pullback of codimension greater than one. Distinct $G$ require distinct ambient facets. Consequently on the section the same columns as in [(15)](anchors.md) give the same local table up to positive row scalings. All corresponding positive preimages exist by the original sum identity. Neither the lifts nor the negative optimizer points have to descend under $`\pi`$.

For each chosen ambient facet, a relative interior point can be taken arbitrarily close to $z$, by a segment in that facet. A sufficiently small outward step remains in the designated neighborhood. By [the exit criterion (3)](exits.md), detecting that step requires a disappearing label whose entire negative image maximizes the facet normal. Apply [(12) of the anchor proof](anchors.md) on the section, since the common-column and coverage arguments use only these facet slacks. The positive price satisfies $`b\le n^p\le s^{2p}`$ for large $n$. This proves (24).

### Scope and checks

[Local.lean](Local.lean) checks the subset-sum count given injectivity, the integer sign and zero criterion, and the vanishing and free-coordinate cases of the residuals. The five new axiom reports in [replay](replay.py) use only `propext`, `Classical.choice` and `Quot.sound` at `--trust=0`. The dissociated family, affine interpretation, common section, containing facet, local geometry, rank premise and asymptotics are hand proofs or the cited external inputs. No local implementation or unknown optimum is needed.

[The fixed seven-bit check](anchors.py) uses three basis words and zero. On their first three bits $`x,y,z`$ the dependent bits are $`x+y-z,y-z,x-z,z`$. All 16 residual words occur on the section. The zero fiber has four binary words. The augmented column ranks of the whole polytope, the face (25) and the pullback of the first pair nonnegativity facet are 29, 25 and 22 respectively. Thus taking the pullback itself as a facet of $E$ would be wrong here. This example checks the need for the separate containing-facet argument.

The [earlier affine-fiber comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/affine-fibers/comparison.md) at `5cd4bc63d7356a92739a1fa9456a6357c2a0cd88` cites Lev–Yuster for a large dissociated family. Here we use the elementary upper count and signed span. For ordinary coordinate deletion compare [the classical zero-lifting discussion, Section 2.2.3 of Avis, Imai and Ito](https://arxiv.org/pdf/math/0601375v2#page=6). Our section argument does not assume that arbitrary projected facets lift unchanged. The present statements are author deductions. No priority or independent check is asserted.
