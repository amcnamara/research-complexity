# Joint width and the two orientations of face separation

**Confirmed under the assigned hypotheses.** CHECK of [the first three conditions](https://github.com/amcnamara/research-complexity/blob/244684f083b371c33f53cc530d9a22de9fe0dc63/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/affine.md#1-three-physical-tests-and-a-cube-test) in `om-dual-losers`, at `244684f083b371c33f53cc530d9a22de9fe0dc63`, for [slack](../../../../../../OBLIGATIONS.md).

| Implication | Verdict and decisive step |
|---|---|
| (i) to (ii) | Confirmed. One finite bound on a lifted cone gives a strict support margin for the assigned vertices. |
| (ii) to (i) | Confirmed. Charge the support bounds once per index and interpolate inside the closed price cells. |
| (i) to (iii) | Confirmed. At a tied comparison, flipping just that choice in a flow forces the missing equality. On an active face one fixed witness works with every preimage. |
| (iii) to (i) | Confirmed. The affine choices extend with a common allowance proportional to the support gap. Duality charges rows of the lift and the flow equations suffice even at ties. |

Condition (i) uses a single nonnegative factorization of $`w^\top a_x+\gamma(h_H(w)-w^\top z)`$ over every actual price, word and vertex at one finite $`\gamma\ge1`$ per size. In (ii) a separate polytope inside $H$ for each index keeps the assigned vertices and misses the active faces. In (iii) it keeps the active faces and misses those vertices, with an affine section over each entire active flow face in the same lift for that index. Charge real inequalities with equations free and allow unbounded fibers. The numbers of comparisons and indices are polynomial in $n$.

Consequently (ii) and (iii) imply one another through (i). This is an equivalence of polynomial costs. It establishes neither a polynomial bound for the supplied family nor an obstruction to one. I assume the guard assignment and comparison geometry. There is no verdict here on how to obtain them, the separate cube test, or other objectives.

## Independence and first test

Before the pin I froze the test and disclosed fourteen previous reviews in this run covering mixed cuts, prices, signed rank, patterns, binary arrays, simultaneous ranks, redesign, local rank, coefficients, inheritance, lists, edges, counts and clearance. Those reviews exposed me to pair readings, comparisons, support changes, shifted slacks and grouped translations. Previous searches and reports could overlap. I had opened no source for this assignment. The linked result records the original freeze and pin. I verified all 30 file digests.

I tried to reverse the inclusion on a tied square where the two diagonal sums of lifted corner data disagree, and to make a support margin fail as a losing vertex becomes tied. I also tested multiple flows over the same point, unequal branch weights, lineality and empty lists. The pinned note also uses a square. The control below realizes the obstruction on a physical maximizing face with a redundant flow coordinate and a nonconstant gap. The tied comparison argument below uses two flow expansions in place of reasoning about an identity on an open set.

## What a common factorization controls

Use $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$ and $`d=\binom{k}{2}`$. Actual prices $w$ are the pair marginals of all real probability laws on the $r$-sets of $`[k]`$. For the [specified words](https://github.com/amcnamara/research-complexity/blob/244684f083b371c33f53cc530d9a22de9fe0dc63/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/payment.md#1-price-and-controls) $`x=(s,t,V)`$, counting pairs gives

```math
 w^\top a_x=\mathbb E\left[t(1-s)+(s-t)J+\binom{J}{2}\right],
 \qquad J=|V\cap A|
```

for a random mask $A$. The integer hit count makes all four modes nonnegative. In particular the zero word has vector zero and mode $00$ on each two-label set gives its coordinate unit. From here on $s$ denotes a flow and $T$ a height.

Write $g$ for the number of comparisons. Use the given nonnegative flow polytope $F$ with totals $`s_{a0}+s_{a1}=1+\sum_{j\gt a,b}m_{jba}s_{jb}`$, projection $`\pi(s)=\sum_{a,b}s_{ab}L_{ab}`$ and image $H$. Totals are at least one and bounded by backward induction. For epigraph data $`U=(y,u)`$ put

```math
 r_{ab}(U)=u_a-L_{ab}^{\top}y-\sum_{j\lt a}m_{abj}u_j,\qquad
 T=\sum_a u_a,\qquad
 T-y^\top\pi(s)=\sum_{a,b}s_{ab}r_{ab}(U).                    \qquad (1)
```

The last equality follows by collecting coefficients of each comparison variable. It holds on arbitrary signed auxiliary vectors too. The epigraph requires all slacks nonnegative. The coefficients $`m_{abj}\ge0`$ make each $`u_a`$ dominate its exact evaluation by forward induction. Allocating each total to any tight branch at the true evaluation gives $`h_H(y)=\sum_a u_a(y)`$. Thus equality in the height bound forces every comparison to be exact. For the maximizing face $`H^w`$ the entire preimage $`F_w=F\cap\pi^{-1}(H^w)`$ consists precisely of the flows vanishing on the strictly losing branches.

At each vertex $z$ take $`N_z`$ to be its maximizing cone and $`W_z`$ its intersection with all the word halfspaces $`y^\top a_x\ge0`$. Write $`Z_i`$ for those assigned to $i$ when $`W_z\ne N_z`$. On that cone assume $`W_z`$ is exactly the zero set of $`A_i(y,u(y))`$. Each $`A_i(U)`$ is linear and nonnegative on the true graph. An active price for $i$ is an actual price with strictly positive guard. Its face misses $`Z_i`$ since a maximizing assigned vertex would put the price in its correct-sign set.

**Empty cases.** The hypotheses force full dimension. If $y$ annihilates all differences in $H$, then $`h_H(y)+h_H(-y)=0`$. Each exact comparison function is sublinear by the nonnegative recursion, so its opposite readings sum to zero as well. Each guard therefore vanishes on both directions by linearity and nonnegativity. Both directions belong to every $`W_z`$, forcing $y=0$ by the unit words. Thus every actual price is nonzero and exposes a proper face. For empty $`Z_i`$ use an interior singleton in (ii) and $H$ with the identity flow section in (iii). With no active prices use $H$ in (ii) and an interior singleton in (iii). This avoids any reliance on a convention for empty polytopes.

## The contact criterion

Here is a direct check of the [cone argument](https://github.com/amcnamara/research-complexity/blob/244684f083b371c33f53cc530d9a22de9fe0dc63/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/contact.md#1-an-exact-contact-condition). In addition to the comparison epigraph seek a homogeneous polyhedral lift containing some witness over every actual graph point and satisfying

```math
 T=h_H(y)\quad\Longrightarrow\quad y^\top a_x\ge0
 \quad\text{for every word }x .                              \qquad (2)
```

With a factorization of width $b$ in (i), take its fixed nonnegative columns $`f_{xz}`$ and add $`c\ge0`$ and equations

```math
 c^\top f_{xz}=y^\top a_x+\gamma(T-y^\top z)
 \qquad\text{for all words and vertices}.
```

The actual row factors give witnesses. At contact take any maximizing vertex. This proves (2) at cost $`b+2g`$. Only a basis of the equations is needed.

Conversely on finitely many generators of the lifted cone, including both signs of a lineality basis, set $`G=T-y^\top z\ge0`$ for each vertex. At $G=0$ all word signs hold. For $`G\gt0`$ bound $`-y^\top a_x/G`$ above over that finite list and take $`\gamma\ge1`$ at least this large. Thus all column expressions are nonnegative on the cone. Homogeneous Farkas gives fixed nonnegative combinations of the charged inequalities modulo equations. At each actual price take their slacks at one witness for the entire row. This is one factorization with the exact loss at every tie and every loser. No compactness of the auxiliary fibers or positive minimum gap over the price continuum is needed.

## Retaining assigned vertices

**(i) to (ii).** Work on the same cone of cost $`b+2g`$. For $`z\in Z_i`$ equality $`G=0`$ gives a true graph point in $`W_z`$ by (2), so $`A_i=0`$. On the finite generators with $`A_i\gt0`$ the ratio $`G/A_i`$ is positive. Choose one $`\epsilon\gt0`$ below all such ratios over all assignments, or use one if there are none. The guard may be negative off the graph. This causes no loss since $`G\ge0`$. Intersect $H$ with the set of points $q$ satisfying

```math
 T-y^\top q\ge\epsilon A_i(U)\quad\text{on the entire lifted cone}.
```

This contains $`Z_i`$ and misses each active face by evaluation at its actual price. Dualize the single validity statement with nonnegative multipliers and coefficient equations. Membership in $H$ adds $2g$ inequalities, for at most $`b+4g`$ per index. This is the use of the [one-guard shift](https://github.com/amcnamara/research-complexity/blob/244684f083b371c33f53cc530d9a22de9fe0dc63/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/marked.md#1-the-face-of-correct-signs-is-detected-by-one-zero) that needs only the assigned zero set.

**(ii) to (i).** Given the polytopes $`R_i`$ in (ii), impose for each nonempty assignment

```math
 T-h_{R_i}(y)\ge\epsilon A_i(U)
```

on the comparison epigraph. For validity over the given lift of $`R_i`$, use one nonnegative multiplier per inequality and one scalar bound. Equality multipliers are free. The projected support is attained and finite.

The actual price polytope has a finite cover by closed polytopes where a fixed tight choice at each gate makes the graph affine. Intersect the price polytope with the branch inequalities after substitution to obtain these cells. At every cell vertex the gap on the left is positive if the guard is positive, by disjointness and compactness. It is nonnegative otherwise. Choose one positive $`\epsilon`$ by these finite ratios. Convex combinations of the lifted witnesses within a cell supply the exact graph there, including its boundaries. At contact with a winning $`z\in Z_i`$, containment in $`R_i`$ forces $`h_{R_i}(y)=T`$, hence $`A_i=0`$ on the true graph. Unassigned winners already satisfy every word sign. This proves (2).

## Retaining active faces

### From (i) to (iii)

Start with the cone for (i). The [additional tie constraints](https://github.com/amcnamara/research-complexity/blob/244684f083b371c33f53cc530d9a22de9fe0dc63/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/affine.md#3-what-must-be-forced-at-a-tied-gate) introduce one signed vector $`D_a`$ in the space of $U$ per gate, with

```math
 \begin{aligned}
 |r_{jb}(D_a)|&\le r_{jb}(U) &&(j\lt a,\ b=0,1),\\[0pt]
 r_{a0}(U)+r_{a1}(U)&\le r_{a0}(D_a)-r_{a1}(D_a).
 \end{aligned}                                                \qquad (3)
```

At a true evaluation take $`D_a=U`$ or $`-U`$ so the right side is nonnegative. One current slack is zero, giving equality. In a copy for index $i$, impose $`A_i(U)\ge1`$ and couple a flow $`s\in F`$ by

```math
 r_{ab}(U)\le K s_{a,1-b}.                                     \qquad (4)
```

Project to $`\pi(s)`$. For each distinct active face, choose one active price exposing it. Scale its cone witness, including (3), to guard one. At that witness any positive slack is on a losing branch, so the opposite branch carries at least one unit throughout the **whole** preimage face. Finitely many representatives suffice to bound the positive slacks by one $K$. At a given face hold the scaled data constant and copy the input flow. This is affine in $s$ even if many flows project to the same point. Other prices exposing the same face have exactly the same preimage set. The maps are evidence of feasibility and add no systems per face.

**Why every preimage of an assigned vertex is excluded.** Suppose $`\pi(s)=z\in Z_i`$. Choose a direction exposing only $z$ and select one winning branch per gate there. All preimages of $z$ have zero flow on strictly losing branches by (1). Hence (4) forces zero selected slack at every gate with a strict winner. For ties, induct in gate order. At gate $a$ all earlier selected slacks vanish at $U$ by induction, so also at $`D_a`$ by (3).

Make two deterministic flows using exactly the selected branches except for taking opposite choices at the tied gate. Both project to $z$ by (1) at the exposing direction. Their later flows coincide, their current total $m$ is the same and positive, and their earlier totals $`p_j,q_j`$ may differ. Apply (1) to both at $`D_a`$ and cancel their common later terms. With $`d_j`$ the earlier selected slacks at $`D_a`$ this gives

```math
 m r_{a0}(D_a)+\sum_{j\lt a}p_j d_j
 =m r_{a1}(D_a)+\sum_{j\lt a}q_j d_j.
```

All $`d_j=0`$, so the current readings agree. Now (3) forces both nonnegative current slacks at $U$ to vanish. This completes the induction even with unequal earlier totals. The selected flow gives $`T=y^\top z`$ by (1), hence contact by the epigraph. By (2) and the assignment this forces $`A_i=0`$, a contradiction.

The projection is a polyhedron contained in $H$ and therefore a polytope. The charge per index is at most $`b+2g+(2g^2-g)+1+4g`$ inequalities. The quadratic term counts the two signs on each of the two earlier branches plus one current inequality per gate. Flow membership and coupling cost $2g$ each.

### From (iii) to (i)

For each nonempty assignment use its single given lift for $`Q_i`$. Eliminate equations by parametrizing their affine solution set. Keep the projected coordinates as outputs with at most $d$ equations and write these as pairs of inequalities. The new rows have the form $`B_j q+C_j v\le b_j`$, say $`p_i`$ rows including the pairs. Existing section maps survive since affine coordinates on the solution space can be read affinely. Unused directions in the auxiliary variables can be removed by retaining only their image under the rows. These conventions work with unbounded fibers.

Take epigraph data, impose $`A_i(U)\ge0`$ and use unknown coefficients for an affine function $`V_i`$ on flow space. For each row require

```math
 B_j\big(A_i(U)\pi(s)\big)+C_j V_i(s)-b_j A_i(U)
 \le K'\big(T-y^\top\pi(s)\big)
 \qquad(s\in F).                                               \qquad (5)
```

Here $`K'`$ is fixed before defining the lift. After moving the right side to the left, the coefficients and constant term of this affine function of $s$ depend linearly on the lifted variables. Thus (5) is a homogeneous linear validity test over a fixed flow polytope. Each row costs $2g$ nonnegative multipliers and one bound by Farkas, with free multipliers for the flow equations. In total this uses at most $`2g+\sum_i(1+p_i(2g+1))`$ inequalities, counting the guards.

At a closed cell vertex with positive guard extend the given section on $`F_w`$ affinely to the ambient flow space by extending a basis of its direction space. Use its auxiliary part multiplied by the guard. For guard zero use the zero map. This makes the left side nonpositive wherever the gap is zero. At all remaining flow vertices, bound its positive part divided by the positive gap. There are finitely many cell vertices, flow vertices, indices and rows. One $`K'\ge1`$ suffices. Affinity in $s$ gives every flow. Convex interpolation of the **coefficients** and the other lift data within each closed cell gives every actual price. Equivalently the two interpolations use products of the two sets of weights. This requires no agreement between the initial sections on different faces.

At contact with a winner $`z\in Z_i`$ take any preimage $s$ of $z$. If the guard is positive, (5) divided by the guard lifts $z$ into $`Q_i`$ using $`V_i(s)/A_i(U)`$, including both signs of every output equation. This contradicts exclusion. Thus all assigned winning guards vanish. As in (ii) the contact criterion gives (i), with a single dilation across all words and vertices.

## An exact test with a changing winning face

The [control](control.py) uses $r=3$ and nine labels numbered from zero. This is one finite example. It lists all word directions and makes no asymptotic claim for that list. Let $`f=\{0,1\}`$, $`g'=\{2,3\}`$, $`h'=\{4,5\}`$ and $`\xi=y_f`$ in this example. Use one comparison $`\max(0,-b^\top y)`$ per distinct nonzero word vector $b$. At $`b=e_f`$ use the three comparisons

```math
 u=\max(0,-\xi),\qquad v=\max(2u,-2\xi),\qquad t=\max(3v,6u).
```

On the graph $v=2u$ and $t=6u$. Thus $H$ is a sum of segments $`[0,-b]`$ with the segment for $f$ enlarged to length nine. Its actual support is zero. For any vertex the joint factorization at scale seven uses the law weights and the pure readings of $`a_x-7z`$ as fixed column entries. All these entries are nonnegative. Append a coordinate equal to seven in every column and zero in every actual row. In the cone one can now raise the height by giving the added row coordinate exactly that increase.

**Guard assignment.** The uniform law on triples avoiding $f$ reads every nonzero word direction strictly positively except $`e_f`$. Decreasing just its $f$ coordinate by $`10^{-4}`$ keeps those strict signs, so $`z=-9e_f`$ is a vertex. Throughout its cone $`\xi\le0`$ and all other directions read nonnegatively, since each contributing segment endpoint must maximize. Assign it the guard $`A_1=\xi+v=|\xi|`$ on the graph. The correct-sign set is exactly $`\xi=0`$ there. Assign all other marked vertices the sum of the original single comparisons, which vanishes precisely when every word sign holds. This guard has no active prices. An unused index can take the sum of absolute pair coordinates, linear in the input and the pair comparisons.

For the distinguished assignment the singleton $`\{z\}`$ serves in (ii). In (iii) use the flow lift with the right branch at $u$ fixed to zero. If $`s_{u1},s_{v1}`$ denote right branch flows, the magnitude of the subsystem's negative coefficient is $`s_{u1}+2s_{v1}=9-s_{u0}`$. The restriction forces $`s_{u0}\ge1`$, excluding every preimage of $z$ by strict exposure. All active flow faces obey it, so copying the flow supplies a section. A free line may be appended and set to zero. In (5) the copied flow scaled by $`A_1`$ meets the extra row with allowance one since $`\xi s_{u1}\le \xi(s_{u1}+2s_{v1})`$ on actual rows.

**Boundary and affine obstruction.** Mix the uniform laws on triples avoiding $`g',h'`$ and avoiding $`f,g',h'`$ with respective weights $`\epsilon,1-\epsilon`$. Then $`\xi=\epsilon/10`$ and the assigned gap is $`9\xi`$. For positive weight only $`e_{g'},e_{h'}`$ among nonzero word vectors read zero. The maximizing face is their negative unit square, and the full preimage has an extra interval from splitting the last comparison. At zero weight $z$ joins the winners. Normalizing each price by its own positive guard could give unbounded slacks. One active representative suffices for the whole square.

Append four simplex coordinates to the lift with marginals equal to the two right branch flows for $`g',h'`$. Product weights always work pointwise. On the square these marginals are forced by the physical point. Fix the extra interval coordinate. At the four corners the simplex vector must run through four distinct unit vectors, so the two diagonal sums disagree. An affine map on the whole preimage is impossible for this augmented lift. The original lift of the same projection supplies one. This checks the distinction between an existential choice of lift and an arbitrary prescribed one.

**False contact without (3).** At the boundary take $`u=0,v=1,t=3`$ with the other comparisons exact. The extra height four is permitted by the extra factor above. The guard is one. Use all flow on the right at $u$, split equally at the next two gates and choose the zero branch on the other comparisons. This projects to $z$. The six slacks are $`(0,0,1,1,0,3)`$, so (4) holds already at $K=6$ (all other pure losses are at most six). But the earlier right slack forces $`u(D_v)+\xi(D_v)=0`$, making the two middle readings equal there. Their sum at $U$ is two, contradicting (3). Coupling alone would therefore fail for this cone.

## Verification and comparisons

* [Independent Lean checks](Flow.lean) prove the weighted flow identity from the balance equations, the flip cancellation and induction given the two flow expansions, a finite common allowance for arbitrary nonnegative weights, its use for two simultaneous interpolations, and exclusion from a violated row at zero gap. The construction of the two deterministic flows, the geometry, Farkas applications, section extensions and cost bounds are hand proofs.
* [Independent arithmetic](control.py) checks 2,048 words with 1,269 distinct nonzero directions and the three support lists of sizes 77, 70 and 63. Across five prices and five vertices it checks 31,750 entries including 11,430 strict losses, down to positive weight $`10^{-60}`$. It also checks 729 weighted flows, 250 signed flips and 729 samples over the active square. These are finite controls.
* I replayed the [pinned test](https://github.com/amcnamara/research-complexity/blob/244684f083b371c33f53cc530d9a22de9fe0dc63/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/affine.py) and [pinned Lean file](https://github.com/amcnamara/research-complexity/blob/244684f083b371c33f53cc530d9a22de9fe0dc63/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/Faces.lean). The former reports 66 genuine choices, 330 false contacts, 14,157 flow tests and 289 square points. Lean 4.19.0 with zero trust and warnings fatal reported only `propext`, `Classical.choice` and `Quot.sound` for each set of six lemmas.

The [outer sandwich](https://github.com/amcnamara/research-complexity/blob/244684f083b371c33f53cc530d9a22de9fe0dc63/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer/outer.md#1-the-exact-outer-price) converts support inequalities to a common factorization. The pinned contact and shifted-guard arguments fix the body and isolate what happens on equality. The [earlier section test](https://github.com/amcnamara/research-complexity/blob/244684f083b371c33f53cc530d9a22de9fe0dc63/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-reuse/sections.md#resource-and-quantifiers) charges additional inequalities on old optimizing faces under a different display and quantifiers. It supplies no affine section for the present projection.

Sadraddini and Tedrake, [Theorem 1, v1, pp. 4–5](https://arxiv.org/pdf/1903.05214v1#page=4), give a sufficient affine containment certificate for affine images, with a full-dimensional source parameter polytope. Here the flow equations are retained explicitly, the section is assumed only on a face, and (5) allows violation elsewhere proportional to the gap. Bogart, Contois and Gubeladze, [Proposition 2.1(1), v3, p. 5](https://arxiv.org/pdf/1111.3880v3#page=5), describe affine maps between polytopes via source vertices and target facets. Here the lifted target can be unbounded and the multiplier formulation avoids a charge per flow vertex.

I searched the program, historical and paper indexes for affine sections, face separation, containment and contact cones. For the two articles I checked references and citations under the preprints and the [conference](https://doi.org/10.1109/CDC40024.2019.9029363) and [journal](https://doi.org/10.1007/s00209-012-1053-5) identifiers. The local graph used S2AG CS v2 of November 10, 2026 with citing years from 2020, arXiv metadata through December 29, 2026 and selected Crossref links from July 2026. The containment paper had zero outgoing results, 108 S2AG citations and two Crossref citing records, sampled only. The second paper had no resolved S2AG match and two mined outgoing Crossref links under its DOI. Historical indexing warned of staleness. A current search found no correction affecting these two comparisons. Proceedings and journal texts were not collated with the preprints. Priority remains open.

The next question for the fixed body is whether the separators in (ii) admit polynomial lifts. Ordinary containment in the orientation of (iii) leaves the affine choice unverified. Failure on one prescribed extension gives no lower bound on all possible extensions.

## Replay from the checkout root

```sh
set -eo pipefail
git show 244684f083b371c33f53cc530d9a22de9fe0dc63:programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/affine.py | python3 -B -
git show 244684f083b371c33f53cc530d9a22de9fe0dc63:programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/Faces.lean | (cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-orientations/control.py
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-orientations/Flow.lean")
```
