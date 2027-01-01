# Singleton marks forced by a local signed indicator identity

**Confirmed.** For each fixed $`p\ge1`$ and all sufficiently large $n$ depending on $p$, the hypotheses with $`b\le n^p`$ imply $`|K_*|\ge c_pD`$, where $`D=n(n+1)/2`$. The proof counts only physical indices in nonzero terms with singleton negative image. It uses no upper bound on the negative cost $a$.

I checked the [statement](https://github.com/amcnamara/research-complexity/blob/5ff266b69bdede0f2c6b586213768de8e33ad682/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-one-vertex/result.md#L5-L10) and the argument for [equation (10)](https://github.com/amcnamara/research-complexity/blob/5ff266b69bdede0f2c6b586213768de8e33ad682/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-one-vertex/incidence.md#L3-L14) at `5ff266b69bdede0f2c6b586213768de8e33ad682`. The fourteen pinned files, including the [result record](https://github.com/amcnamara/research-complexity/blob/5ff266b69bdede0f2c6b586213768de8e33ad682/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/results/cv-one-vertex.json), matched their hashes. This verdict concerns the singleton union only. The freeze records exposure from six earlier reviews, including local tests, fixed negative points, edge charts, rectangle estimates and facet counts. Only the pinned parent was used as evidence here.

## Scope and first adverse test

Fix a vertex $z$ of the binary moment hull $`C=C_n`$ and one exact pair $`R=C+Q`$ for all signed prices and ties. Both compact polytopes have real affine lifts, with $b$ inequalities for $R$ and $a$ for $Q$, arbitrary free equations and possibly unbounded fibers. The proof applies separately after each redesign. For a feasible sublist $`I\subseteq K`$ impose tightness on $I$ while keeping the entire negative lift feasible. Let $`P_I`$ be the resulting image and $`T_I=R+(-P_I)`$. Assume $`\sum_I w_I 1_{T_I}=1_C`$ throughout an open neighborhood of $z$ with fixed real coefficients and closed indicators. Then $`K_*`$ is the union of the sublists with $`w_I\ne0`$ and $`P_I`$ a singleton.

I tested cancellation at the origin of $`[0,1]^2`$ with $`Q=[0,e_1]`$. A negative lift projects $`(x,y)`$ to $`(x,0)`$ with $`0\le x\le1`$, $`0\le y\le1`$, $`y\le2x`$ and $`y\le2-2x`$. Mark the two endpoint rows in $x$ and the row $`y\le1`$. The last one alone selects the midpoint because the two sloping inequalities still hold.

The translate for zero has the first quadrant as tangent cone. The other endpoint, the midpoint and the whole segment all give the closed upper half-plane. Where the first coordinate is negative and the second nonnegative, only the half-plane terms contribute, so their coefficients sum to zero. On both positive axes, in the open quadrant and at the origin, the coefficient for the endpoint zero must then be one. Below the horizontal axis all indicators vanish. A duplicate endpoint row permits signed splitting of the coefficient. Thus even different projections can have identical local indicators. Also, selecting a singleton can depend on unmarked constraints. Neither observation licenses counting every row tight at a representative.

## Necessary local identity

For [the polarity step](https://github.com/amcnamara/research-complexity/blob/5ff266b69bdede0f2c6b586213768de8e33ad682/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-one-vertex/cone.md#L43-L65), each $`P_I`$ is polyhedral by affine projection and bounded inside $Q$, hence compact even if its preimage is unbounded. Each $`T_I`$ contains $C$ since $`C+q\subseteq R`$ for any $`q\in P_I`$. At $z$ the common local identity becomes a global identity of closed tangent cone indicators. For each direction a sufficiently small positive step stays in the neighborhood and preserves all inequalities strict at $z$ for the finitely many polyhedra. Only the tight inequalities determine membership there.

Here is the sign and boundary check. With polar defined by nonpositive pairing, fix a price $u$ and intersect every cone with the cube $`[-1,1]^D`$ and $`u\cdot x\ge\delta`$. For small common $`\delta\gt0`$ the intersection is empty precisely for cones whose polar contains $u$. Indeed each failure of polarity has a witness scalable into the cube, and there are finitely many cones. Sum the restricted identity on a common polyhedral subdivision with weight $`(-1)^{\dim S}`$ on each relatively open cell $S$. Each nonempty compact convex section has Euler characteristic one, including a point. Subtract this sum from the identity at zero. This proves the necessary polar identity with closed boundaries, even for signed weights and cones containing lines.

The support deficit of $`T_I`$ at $z$ is

```math
h_C(u)-u\cdot z+h_Q(u)-\min_{q\in P_I}u\cdot q .
```

Both differences are nonnegative. A point is in the polar of a tangent cone exactly when the corresponding deficit vanishes. Hence for every $`u\in N_C(z)`$,

```math
\sum_{I:\,P_I\subseteq Q^u}w_I=1 .
```

In particular, if $`Q^u=\{q\}`$, only images equal to $`\{q\}`$ contribute, and at least one has nonzero weight. The proof needs neither the full inversion nor the converse of the local criterion.

## Fixed representatives at the edge

I checked the geometry needed for [moving off the wall](https://github.com/amcnamara/research-complexity/blob/5ff266b69bdede0f2c6b586213768de8e33ad682/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-one-vertex/incidence.md#L33-L45) directly. Write $`p(x)`$ for the singles and pair display. For an incident edge $e$, use leading bits $`s_1,s_2`$ and remaining word $x$ with endpoints $`z=p(1,0,a_0)`$ and $`z'=p(0,1,a_1)`$. Permutations and complements suffice when the endpoints differ in two or more bits. If only bit $j$ differs, first replace each other bit by its XOR with $j$. This is affine on the display. The product of two changed bits is $`x_i x_l+x_j-x_i x_j-x_l x_j`$ and their respective products with $j$ are $`x_j-x_i x_j`$. The map is involutive on the displayed words, which span affinely already at weights zero, one and two. An affine coordinate change acts on $C$ and $R$ and its linear part acts on $Q$, transporting every $`T_I`$ and preserving the marks.

Writing $`d_H`$ for Hamming distance, the score

```math
-s_1s_2-s_1 d_H(x,a_0)-s_2 d_H(x,a_1)
```

is quadratic and zero exactly on the two endpoints and the whole $`00`$ base. This gives the joining price $`w_0`$. The height $`H=1-s_1-s_2`$ and the readings $`\beta=p(x)-s_1p(a_0)-s_2p(a_1)`$ vanish on $e$ and read one and the base display on the base. Thus an affine base score extends with zero value on $e$. Price comparisons and differences ignore constant offsets.

Let $`E=(z'-z)^\perp`$. In a small open ball about $`w_0`$ take $V$ to be the vertices of the projection of $Q$ onto $E$ uniquely exposed there by prices in $E$ exposing exactly $e$ on $C$. For such a price the negative winning face is the entire fiber of $v$, a point or a segment parallel to $e$. Fix $`q_v`$ as the endpoint toward $z$, using the point itself in the degenerate case. A small perturbation strictly favoring $z$ along $e$ preserves all earlier strict losses and exposes $`z,q_v`$ uniquely. The local identity therefore forces a nonzero singleton term for each distinct $v$.

These points can be fixed **before** all subsequent tests. At any refinement near $`w_0`$ retaining $e$, decrease height slightly to leave just $e$ on the target. Then perturb generically within $E$ to avoid ties between distinct projected vertices. Both moves can preserve all strict losses on $C$ and $Q$ and stay in the ball, by finiteness. The resulting projected winner belongs to $V$. Its whole fiber has one score at every prior price in $E$, so its fixed representative wins there too. In particular all menu winners below can be selected from this one list.

## Displacement and simultaneous probability bound

For [the supplied displacement estimate](https://github.com/amcnamara/research-complexity/blob/5ff266b69bdede0f2c6b586213768de8e33ad682/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-one-vertex/incidence.md#L47-L57), choose $`g=\lceil c\log_2 n\rceil`$ with $`c=(p+1)/\log_2(3/2)`$. Then $`b(2/3)^g\le1/n\le1/8`$ for large $n$. Start with $`r=g(g+1)/2`$ inputs. Write $`\ell`$ for the current list length and $`\kappa`$ for the reciprocal density bound, initially both $r$. The real assertion concerns every input with at least $`\ell/\kappa`$ nonzero entries.

* For $`\kappa\gt256`$ the probability of sampling at least one nonzero in $`\kappa`$ uniform draws with replacement is at least $`1-(1-1/\kappa)^\kappa\ge1-\mathrm e^{-1}`$. Retain each occurrence independently with probability one half and sum the retained values. Given a sample with a nonzero, condition on all retention coins except that of the first nonzero occurrence. Its two possible sums differ, even with repetitions or cancellations. Thus a nonzero sum has probability at least $`(1-\mathrm e^{-1})/2`$.
* The bound must hold for real differences chosen **after** the equations are fixed. Among $`M\le(\ell+1)^\kappa`$ possible forms, those vanishing at a given input are exactly the available forms in the span of a basis of its vanishing forms. At most $`(M+1)^\ell=2^{O(\ell^2\log\ell)}`$ patterns occur since $`\kappa\le\ell`$. The success counts agree within each pattern. For $`\ell^3`$ independent draws and success count $S$, Markov's inequality on $`2^{-S}`$ gives

```math
\Pr(S\lt\ell^3/8)
\le\big[2^{1/8}(1-(1-\mathrm e^{-1})/4)\big]^{\ell^3}.
```

The bracket is below $`0.92`$, so the union bound over eligible patterns is below one for large $`\ell`$. Thus one list works simultaneously.

Each sum on binary inputs lies between zero and $`\kappa`$, representable with $`s=\lceil\log_2(\kappa+1)\rceil`$ binary positions. The prescribed equalities with binary place weights are homogeneous. On real solutions any nonzero sum requires a nonzero position in its own block, so at least $`\ell^3/8`$ positions are nonzero. The new length and reciprocal density are $`s\ell^3`$ and $`8s`$. For integer $`\kappa\gt256`$, $`8s\le8(1+\log_2\kappa)\le\kappa^{7/8}`$ since $`8(1+\log_2 x)/x^{7/8}`$ is decreasing for $`x\ge256`$ and below one there. The length grows at most to $`\ell^4`$. In $`O(\log\log r)`$ rounds the density reaches at least $`1/256`$, using in total $`\exp((\log r)^{O(1)})=n^{o(1)}`$ positions for fixed $p$.

With $`m=n-2`$ and $`t=u=\lfloor m/4\rfloor`$, the last list has length $`\ell\le u`$ eventually. Balanced repetition preserves at least a $`1/512`$ fraction of nonzeros since $`\lfloor u/\ell\rfloor\ge u/(2\ell)`$. Even allowing $u$ separate output copies, $`t+2u+n^{o(1)}\le m`$. Binary extendibility and the real support statement have different roles in the next step.

## Fixed readings and the negative face

For [the two refinements](https://github.com/amcnamara/research-complexity/blob/5ff266b69bdede0f2c6b586213768de8e33ad682/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-one-vertex/incidence.md#L59-L75) use the same positions, equations and readings for all $`\sigma\in\{0,1\}^{t\times u}`$. On the free base the $t$ selectors $`\xi_i`$ sum to one. Write $`Y_j`$ for the repeated output positions and $`Z_j`$ for $u$ additional bits. The list $X$ uses separate bits for the $g$ inputs and their pair products. The binary penalty $`ab-2ac-2bc+3c`$ is $ab$ for $`c=0`$ and zero only at $`a=b=1`$ for $`c=1`$, positive otherwise in that case. Squares of linear residuals are quadratic on words. The penalty $`Z_j(1-Y_j)`$ enforces $`Z_j\le Y_j`$. These conditions and unused bits set to zero are exposed on the base, retaining $e$ via $`H,\beta`$.

On that face the second penalty $`\sum_{i,j}\xi_i[\sigma_{ij}(Y_j-Z_j)+(1-\sigma_{ij})Z_j]`$ is nonnegative. In the active slot $i$ it vanishes precisely at $`Z_j=\sigma_{ij}Y_j`$ for all $j$. Every input support $`J\subseteq[g]`$ survives in each slot, by binary extendibility. Multiplying the homogeneous equalities by the selector gives linear readings on the display because the factors use separate bit positions. The input readings $`X_i`$ include the products of the selector with the separate pair bits. All slot readings vanish on $e$. Thus for the resulting target face $F$, its difference space $`L=\mathrm{span}(F-F)`$ satisfies the slot displacement equalities and $`Z_{ij}=\sigma_{ij}Y_{ij}`$.

Fix one price exposing $F$ generically within $`L^\perp`$. Strict vertex losses give a relatively open set there. For every negative vertex difference outside $L$, its tie hyperplane is proper in this space. Avoiding their finite union, still preserving earlier strict losses, gives a negative face $G$ with $`G-G\subseteq L`$. Consequently **real differences** of all its points satisfy the same slot equations. This step transfers equations on differences without asserting that a negative point has binary readings.

## Menu conditioning and the positive budget

For fixed $`\sigma`$ use one small positive step for all finite menus $`(I_i)_{i=1}^t`$ of subsets of $`[g]`$. Keep every previous strict loss. The increment $`\sum_i\eta_{I_i}(X_i)-H`$ uses $`\eta_I`$ equal to the sum of the singles in $I$ minus twice the sum of its internal pair entries. On a base support $J$ in slot $i$, writing $`h=|I_i\cap J|`$, the supplied score increment before scaling is

```math
h-2\binom h2-1=-(1-h)^2 .
```

It is zero on $e$, so $e$ still wins. For each menu fix one winning representative $`q_v\in G`$ by the refinement argument. These choices can depend on the menu. They stay fixed when forming the groups below.

**One common point.** Consider [any collection of menus](https://github.com/amcnamara/research-complexity/blob/5ff266b69bdede0f2c6b586213768de8e33ad682/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-one-vertex/incidence.md#L75-L84) with a common negative winner $q$. Fix a slot $i$. For every support $J$ fix one surviving base word and one positive lift point over its sum with $q$, independently of the row $`I_i`$. This is possible by $`R=C+Q`$. Take one menu for each row $I$ appearing in that slot. Its positive support deficit divided by the step at those fixed columns is exactly $`(1-|I\cap J|)^2`$, since the negative deficit is zero.

Finite-dimensional LP duality gives nonnegative row multipliers on the $b$ positive inequalities. The exposing value is finite and attained in the compact image with a feasible preimage. Free equations vanish on the columns, and attainment rules out an extra positive constant slack. Thus for each physical positive inequality the rows with positive multiplier crossed with the columns of positive slack form a rectangle. These rectangles cover every disjoint pair and avoid singleton intersections. The use of the same columns for all rows is essential.

**Rectangle input.** The parent cites Kaibel–Weltge v6, proof of Theorem 1, pp. 2–3, for at most $`2^g`$ disjoint entries in such a rectangle. I checked the special case directly. Project the disjoint entries by deleting the last bit, writing $`D_{00},D_{10},D_{01}`$ according to the two deleted bits. The last two sets cannot overlap, since crossing the two original entries would give a singleton intersection. The unions $`D_{00}\cup D_{10}`$ and $`D_{00}\cup D_{01}`$ are the disjoint entries of two smaller rectangles obtained by fixing the opposite bit to zero and projecting. Both still avoid singleton intersections. Their cardinalities sum to at least the original disjoint count because their overlaps with $`D_{00}`$ from the other two sets are disjoint. Induction from one entry on the empty ground set gives the estimate.

Each row $I$ has $`2^{g-|I|}`$ disjoint columns. The full disjoint count is $`3^g`$. Therefore the marginal $`\mu(I)=2^{g-|I|}/3^g`$ gives the possible rows in this slot total mass at most $`b(2/3)^g\le1/8`$.

**Which menus share a winner?** In [the grouping argument](https://github.com/amcnamara/research-complexity/blob/5ff266b69bdede0f2c6b586213768de8e33ad682/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-one-vertex/incidence.md#L86-L96) fix a reference menu and its chosen point. For each menu let $B$ be the set of slots where its chosen point differs from the reference in the $`X_i`$ readings. Fix a candidate $B$ and fix the rows in $B$. Among menus with this exact difference set and those rows, two chosen points agree in all $`X_i`$ outside $B$. Their score difference is the same at both menus. The height difference is independent of the menu, even if nonzero. Since each point wins at its own menu, both tie in both comparisons. Any one chosen point therefore serves this entire nonempty group.

Under the product law with marginal $`\mu`$, condition **only on the rows in the proposed set** $B$. The event that the actual difference set equals $B$ lies in the product of the allowed outside row sets of this group. Its conditional probability is at most $`8^{-(t-|B|)}`$, also valid for an empty group. This argument never presumes independence after conditioning on the difference set itself. Averaging over the fixed rows and summing over $`|B|\lt t/2`$ costs at most $`2^t8^{-t/2}\lt1`$.

## Incidence count through (10)

For each $`\sigma`$ there are consequently two representatives from the fixed list with different input readings in at least $`t/2`$ slots. Their difference lies in $L$. The displacement estimate gives at least $`tu/1024`$ nonzero output readings $`Y_{ij}`$. At each such position the equality $`Z_{ij}=\sigma_{ij}Y_{ij}`$ determines the corresponding bit. Although the face and the chosen pair can vary with $`\sigma`$, both readings of a given pair are fixed across arrays. Counting ordered pairs yields

```math
2^{tu}\le |V|^2\,2^{tu-tu/1024},
\qquad \log_2|V|\ge tu/2048 .
```

For each $v$ take one sublist $`I_v`$ of nonzero weight with $`P_{I_v}=\{q_v\}`$, as forced by the polar identity. Different vertices have different representatives. If $`I_v\subseteq I_{v'}`$, feasibility with all original rows in force gives $`P_{I_{v'}}\subseteq P_{I_v}`$, forcing $`v=v'`$. These sublists thus form an antichain. Let $`k_e`$ count the union of all indices in nonzero terms naming these singletons. In a uniform permutation of those indices the events of having $`I_v`$ as the initial set of its size are disjoint and have probabilities $`1/\binom{k_e}{|I_v|}`$. In particular

```math
|V|\le\binom{k_e}{\lfloor k_e/2\rfloor}\le2^{k_e},
\qquad
|K_*|\ge k_e\ge tu/2048\ge D/2^{17}
```

for all sufficiently large $n$, since $`t=u\ge n/8`$ eventually and $`D\le n^2`$. The threshold depends on $p$. The count never adds unmarked constraints or other inequalities that happen to be tight.

## Inputs and verification boundary

* The local argument uses finite polyhedral projection and Euler additivity on a common subdivision, with Euler characteristic one for nonempty compact convex polyhedra. The [pinned polarity discussion](https://github.com/amcnamara/research-complexity/blob/5ff266b69bdede0f2c6b586213768de8e33ad682/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-one-vertex/cone.md#L45-L65) cites Lawrence (1988) and Barvinok–Pommersheim (1999, Theorem 2.7). The cap argument above provides the direction needed here. No alternating-sum sufficiency theorem is used.
* The parent credits the earlier visible chains, separated locations and COVER arguments for the wall list and displacement method. I checked the chart, perturbations and estimates needed here from the pinned data. The other inputs are elementary finite-dimensional convex geometry, LP duality, finite probability and the restricted rectangle estimate checked above. I used no approximation premise and did not open linked reports or external papers.
* I replayed [OneVertex.common](https://github.com/amcnamara/research-complexity/blob/5ff266b69bdede0f2c6b586213768de8e33ad682/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-one-vertex/Incidence.lean#L11-L19) with Lean 4.19.0. The only reported axioms were `propext`, `Classical.choice` and `Quot.sound`. This lemma checks mutual optimality given equality of score differences. The scoped lines of [incidence.py](https://github.com/amcnamara/research-complexity/blob/5ff266b69bdede0f2c6b586213768de8e33ad682/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-one-vertex/incidence.py#L46-L56) checked 9,840 disjoint pairs over one through eight bits and the menu inequality for one through 100 slots. The geometry, necessary identity, uniform displacement and incidence deductions are hand checks. The finite cases do not establish the asymptotics.

Reproduction from the checkout root uses only the relevant pinned excerpts.

```sh
set -eo pipefail
rev=5ff266b69bdede0f2c6b586213768de8e33ad682
dir=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-one-vertex
{
  git show "${rev}:${dir}/incidence.py" | sed -n '1,6p;46,56p;69,70p'
  printf '%s\n' '    print(pairs, "disjoint pairs and 100 menu bounds")' 'main()'
} | python3 -B -
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" --version
git show "${rev}:${dir}/Incidence.lean" | sed -n '1,20p;79,81p' |
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
```

The stronger omitted-row estimates, tuple tests, other results and priority are outside this verdict.
