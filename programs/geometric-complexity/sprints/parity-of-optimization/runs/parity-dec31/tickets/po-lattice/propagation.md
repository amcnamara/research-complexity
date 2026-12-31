# How many independent tests remain after the required zeros?

**Structural result for the [signed obligation](../../../../../../OBLIGATIONS.md).** Fix the entire graph. Record one bit per physical maximum for every projected-volume test. Over $`\mathbb F_2`$, after quotienting by the rows for which the target requires zero, the remaining rows have rank **at most one**. This holds simultaneously for all power-of-two dimensions. Even using only the zero rows at order one suffices. With order one discarded it holds again starting at two, and again starting at four.

For a valid graph the rank in each such quotient is exactly one when the relevant order occurs. At order one at least $`D-1`$ independent rows occur **where the target has a unique winner**. These can be assigned to distinct physical maxima. The new issue for a size bound is whether one required nonzero row belongs to the span of such zero rows in every small graph. Merely adding positive tests or treating their ranks independently cannot establish this.

## Measurements and the common fan

Use $`n\ge3`$, $`D=n(n+1)/2`$, and $`C=C_n`$ on all singles and unordered distinct products. For any lattice polytope $X$ and $`q=2^j\le D`$, let

```math
 b_q(X;u,L)=q!\,\mathrm{vol}_q(L F_u(X))\bmod 2 .
```

The face $`F_u`$ uses **all** ties. The map $L$ is any integral linear map into $q$ coordinates, and rank loss gives zero. Expose before projecting. Full-dimensional volumes use the ambient integer lattice. By the [mixed expansion](volume.md#what-survives-the-even-summand), $`b_q`$ is additive under Minkowski sum, and $`b_q(C+2Q)=b_q(C)`$ for arbitrary lattice $Q$. For $q=1$ the test reads the parity of a projected length.

Take finitely many lattice polytopes including $C$ and all wire polytopes of interest. Let $`\Sigma`$ be their common normal fan, the normal fan of their sum. All references below to a generic cone mean a relative interior in this fan. It is rational, so integer prices suffice. The sum is full-dimensional since $C$ contains zero, the singletons and all pairs, which together span affinely. For $`\sigma\in\Sigma`$ of codimension $k$, its annihilator lattice $`M_\sigma=\mathbb Z^D\cap\sigma^\perp`$ is saturated of rank $k$. At prices on this cone each exposed summand face is parallel to its real span. Record

```math
 w_X(\sigma)=
 \begin{cases}
 \text{intrinsic normalized volume modulo two}, & \dim F_u(X)=k,\\[0pt]
 0,&\dim F_u(X)\lt k .
 \end{cases}
```

Intrinsic means in the translate of $`M_\sigma`$. These are actual probe bits. A basis of the saturated lattice extends to an integral basis, so some $`k`$-coordinate minor is odd. Projecting to such a minor reads $`w_X(\sigma)`$ for **all** summands at once. For any other integral $L$ the bit is multiplied by the determinant modulo two on that same basis. We can use the same fan for a sum of any selection of the polytopes, allowing the empty sum to be a point. Its normal fan is coarser.

## Why larger faces and projections add no missing conditions

**Vanishing lemma.** Let $k$ be a power of two. For any such $X$ the following are equivalent.

1. All $`w_X(\sigma)`$ at codimension $k$ vanish.
2. Every $`k`$-face of $X$ has even intrinsic volume.
3. Every probe on $X$ in every dimension $`q\ge k`$ vanishes (including nonpowers here).

Every $`k`$-face normal cone contains a full-dimensional piece of its own dimension in the refinement, so 1 and 2 agree. To see that 2 implies 3, first pass to larger intrinsic dimensions by pyramids. Cone from a vertex over the opposite facets. Each pyramid has normalized volume equal to the facet's normalized volume times an integral lattice height, since the primitive integral facet covector measures the height in lattice layers. Induct on dimension. This is [Averkov–Hojny–Merkert, Proposition 19](https://proceedings.iclr.cc/paper_files/paper/2025/file/a961dea42c23c3c0d01b79918701fb6e-Paper-Conference.pdf#page=14).

For the projection, let $`G=F_u(X)`$ have a full-dimensional image in $q$ coordinates. Give its points a generic extra linear height $`a\cdot x`$ and project the upper envelope over $`L G`$. The upper cells over full-dimensional regions are images of $q$-faces of $G$, possibly $G$ itself. Indeed a supporting graph of slope $z$ lifts to the face exposed on $G$ by $`a-L^\top z`$. For each face on which $L$ has a nonzero kernel in its direction space choose $a$ nonzero on some such kernel vector. There are finitely many conditions, and none of those faces can be a lifting face. The other faces map injectively. The upper envelope is the graph of a piecewise affine function, so the maximal projected cells have disjoint interiors after taking distinct supporting pieces and cover the image. This includes a graph with one affine piece. Each full cell has even normalized volume by the integral determinant on its face lattice. The cases of a lower-dimensional image and 3 implying 1 are immediate.

Consequently for two lattice bodies $X,Y$, agreement of the generic $`k`$-weights is equivalent to agreement of **all** their dyadic probes of orders $`q\ge k`$. Apply the lemma to $`X+Y`$ and use additivity at powers of two. No binomial cancellation at other orders is assumed for comparing $X$ with $Y$.

## Propagation when $`k=1,2,4`$

Call a codimension-$`k`$ cone *marked* if $`w_C(\sigma)=1`$. For these three orders this just says the target face has dimension $k$.

**Support theorem.** If $`w_X`$ is zero on every unmarked cone, then it is identically zero or equals $`w_C`$ everywhere at order $k$. In the second case every dyadic probe at order $k$ and above agrees with $C$. The statement allows arbitrary fan refinement by the other bodies.

**Small faces.** Any at most seven distinct columns $`(1,p(x))`$ are independent modulo two. A nonempty binary set annihilating all squarefree monomials through degree $d$ has size at least $`2^{d+1}`$. At $d=0$ it has even size. For larger $d$ split at a varying bit. Both nonempty parts annihilate all monomials through degree $`d-1`$ on the remaining bits by multiplication with that bit or its complement. Apply this at $d=2$. Thus any face of dimension $`r\le5`$ has exactly $`r+1`$ vertices, since an extra vertex would give dependence even over the reals and hence modulo two by the vanishing minors. Their differences have full rank modulo two, so the simplex has odd intrinsic volume.

**Balance.** Fix a cone $`\tau`$ of codimension $`k+1`$. For the incident codimension-$`k`$ cones $`\sigma\supset\tau`$ write $`\nu_\sigma`$ for the primitive ray vectors modulo the span of $`\tau`$, viewed in the lattice dual to $`M_\tau`$. Then

```math
 \sum_{\sigma\supset\tau}w_X(\sigma)\nu_\sigma=0
       \quad\text{modulo two}. \qquad (1)
```

Indeed, work in the $`(k+1)`$-space of the sum's face at $`\tau`$. Small perturbations expose faces of this face, giving its normal fan in the quotient. For a full-dimensional summand face, the contributing rays are its facet normals, retained in the refinement. Their integral balance before reduction follows from the zero sum of outward unit normals weighted by Euclidean facet areas (integrate a constant vector field). In lattice coordinates the covolume of the primitive normal's kernel lattice equals its Euclidean length, by adjoining a vector of pairing one. Hence the normalized facet volumes give exactly the primitive-normal balance up to a common factor. For dimension $k$ only the two opposite normal rays contribute and they carry equal weights. For lower dimension all contributions vanish.

**Local consequence.** At $`\tau`$ incident to a marked cone, the face of $C$ has dimension $k$ or $`k+1`$. In the first case the two marked rays are opposite and their common reduction is nonzero. In the second case the face is an odd simplex. Its $`k+1`$ differences from a chosen vertex are a basis modulo two in $`M_\tau`$. The primitive facet normals opposite the other vertices reduce to its dual basis. Each annihilates the other differences and is nonzero by primitivity. The last normal reduces to their sum, since it pairs equally with every difference and is nonzero. Thus the only relation among the marked rays is the all-ones relation. With the unmarked weights zero, (1) forces equal weights on every incident marked piece.

**Connectivity.** Within each true $`k`$-face cone its full-dimensional refined pieces are connected through their facets by generic line segments in relative interior. Two $`k`$-faces bounding the same $`(k+1)`$-face meet through a refined piece filling the latter's normal cone, where the local consequence applies. The graph of $`k`$-faces linked this way is connected. One proof is induction on ambient dimension. At facet level use the connected graph of the polar after translating an interior point to zero. For smaller $k$ connect inside each facet by induction, then pass between adjacent facets using a $`k`$-face in their common ridge. This proves propagation and the support theorem.

```math
 \text{no stray odd faces} + \text{one marked witness}
 \quad\Longrightarrow\quad \text{all required dyadic responses from order }k.
```

At order one equality of profiles means all edges of $`X+C`$ have even lattice length. By connectedness its vertices have a common residue $t$, so $`h_X(w)-h_C(w)\equiv t\cdot w\pmod 2`$ at every signed integral price, ties included. Conversely this congruence forces that common residue, by taking coordinate shifts of large integer prices inside each full-dimensional normal cone. Exact output parity needs $t=0$. Higher orders alone cannot recover even the edge data. Adding a segment leaves every dyadic order from two unchanged. More sharply, add a segment in every primitive target edge direction. Each target edge has lattice length one. At a generic price on its wall only the parallel added segment ties, so the resulting length is two. Distinct target pairs have distinct residues by [the pair reading](../../../../TRANSFER.md#3-which-physical-gates-can-contribute-an-odd-change), hence different directions. This example may be expensive and makes no size claim.

## Rows across physical maxima

Fix **any** graph, valid or otherwise, with $s$ physical binary maxima and any number of additions. Use a common fan as above. Define the row $`R(q,u,L)\in\mathbb F_2^s`$ by taking $`b_q`$ for the outputs of those maxima. There is one column per physical maximum even when its output is used many times. For $`k\in\{1,2,4\}`$ take $`U_k`$ to be the span of the generic codimension-$`k`$ rows on **unmarked** cones. Each generic row uses one coordinate minor odd on the common lattice as above. Take $`R_*`$ from any marked cone at order $k$. Such cones exist since $`D\ge6`$.

**Rank identity.** For every dyadic $`q\ge k`$, every $u$ and every integral projection $L$,

```math
 R(q,u,L) \ \equiv\ b_q(C;u,L)\, R_*
       \quad\pmod {U_k}. \qquad (2)
```

Indeed let $`\lambda`$ be any linear functional vanishing on $`U_k`$. Its coefficients select a subset of physical maxima. Their Minkowski sum $X$ has bit $`\lambda(R)`$ at every probe by additivity. By propagation its $`k`$-weights are all zero or the target's, according to $`\lambda(R_*)`$. The vanishing lemma gives the same choice simultaneously at higher dyadic orders. Thus every such functional kills the difference in (2), proving membership in $`U_k`$. In particular allowing all zero-answer probes at all these orders in the definition of $`U_k`$ gives exactly the same span.

A valid graph has $`R_*\notin U_k`$. Trace its output backwards **only through sums**, stopping at maxima or inputs. Each physical maximum gets a single coefficient, the parity of its path count in this expansion. Points contribute zero, so this fixed functional evaluates every row to its target bit. Consequently all probes together add exactly one dimension over $`U_k`$. The rank across prices in [the first failure](volume.md) and [the disjoint failure](selectors.md) used projection columns. Formula (2) instead uses physical maxima as columns and preserves the zero requirements.

For a minimal subset of these physical columns whose sum has target profile at order $k$, their restrictions to unmarked rows have rank exactly one less than the subset size. A proper nonempty relation would split the subset into two parts with no unmarked response. The part with bit one at the marked witness would suffice alone by (2), contradicting minimality. This does not force a large minimal subset. A single maximum can be the output.

## A price for extraneous walls at order one

**Pivot bound.** In a valid graph, $`\dim U_1\ge D-1`$. The proof works whenever winning slopes have the prescribed residues up to one common translation. Every independent row below is located at a generic wall where the target has a unique winner. These are wall tests on the physical wire polytopes, including wires that may be bypassed at that price.

Order the maxima topologically. For $`0\le t\le s`$, let $`W_t\subseteq\mathbb F_2^D`$ be the span of all slope changes modulo two of the first $t$ maxima across the unmarked walls of the common fan. Use slopes on the adjacent full-dimensional chambers. Here $`W_0=0`$. At a common wall the change of any wire is an integral multiple of the same primitive direction. Its reduction is nonzero exactly for a one in the wall's generic row.

Fix a prefix with $`\dim W_t\le D-2`$ and take all slope residues modulo $`W_t`$. They are constant within each open target vertex cone, since the refined chambers there connect across unmarked walls. Sums of preceding wires inherit this property. In fact every prefix wire now has just one label **globally**. Otherwise the first varying wire would be a maximum with two globally constant input labels. If its output labels on words $x,y$ differ, their difference must be the projected difference $`p(x)-p(y)`$. Indeed every pair is an edge, exposed by the negative product of the Hamming distances from $x$ and $y$. Cross a generic wall piece of that edge. A nonzero difference must be an odd multiple of the primitive edge vector modulo $`W_t`$.

Thus every word on one side of the two-label partition has the same projected target label, by comparison with any fixed word on the other side. This leaves at most two target labels in the quotient. But the original target differences span $`\mathbb F_2^D`$ by singleton and pair words, so a quotient of dimension at least two cannot have only two affinely spanning labels.

Apply this first to the entire graph. Validity precludes $`\dim W_s\le D-2`$ because the output must vary in that quotient. Apply it next before each step while $`\dim W_t\le D-2`$. The next maximum can introduce **at most one new direction** modulo $`W_t`$, the difference of its two input labels. At each strict increase choose a wall witnessing a change outside $`W_t`$. On that wall every preceding maximum has even length, since otherwise it already supplies that same direction. This row has a one at the new maximum and zeros throughout the previous prefix. The first $`D-1`$ such rows form a triangular minor on distinct gates. This proves the bound without charging reconvergence or supposing fixed slopes at one gate. In particular at least $D$ maxima are required by the extra dimension in (2). The numerical count is weaker than known counting arguments. The information here is the location and independence of the pivots.

## What remains open

To exclude graphs of size below $`2^{c n^\delta}`$ by this route it suffices to show that for every such graph the chosen $`R_*`$ at one of these orders lies in $`U_k`$. Equivalently at most $s$ unmarked rows should XOR to that one row **on all physical maxima at once**. At any fixed order this asks for a rank equality that remains open. A falsifier is a single binary coefficient vector annihilating the unmarked rows and taking value one on that witness. For the superpolynomial conclusion one needs the exclusion at unbounded lengths against every polynomial. A falsifier at a small length tests an instance only.

The first place to attack it is the earliest prefix where the marked row leaves the unmarked span. Every previous explanation by unmarked rows fails at that very comparison, and its two children use only the old graph. A local explanation restricted to the selected cones is inadequate by [the two prices on the same cone](selectors.md#a-failure-within-the-same-true-cone). Conversely the pivot bound alone allows $`U_1`$ to have codimension one in a polynomial graph. A superpolynomial lower bound on the index of that failure under unrestricted depth remains open.

## A sharp small control

For a unimodular simplex on $N$ vertices, take all nonempty subfaces as columns. At order $`1\le k\lt N`$ fix a group $T$ of $`k+1`$ vertices and a set $B$ disjoint from it. Tie precisely the scores on $T$, with $B$ strictly above in some strict order and the rest strictly below in some strict order. The intrinsic row at subface $A$ is

```math
 [T\subseteq A]\,[B\cap A=\varnothing].
```

The unmarked rows span every coordinate for a **proper** $A$ of size at least $`k+1`$. Take $`B=V\setminus A`$, with $V$ the vertex set, and $`T\subseteq A`$. Then subtract the proper subfaces of $A$ inductively. These rows vanish on the full column. Thus deleting that column leaves no extra dimension, and retaining it adds exactly one. For nested prefixes on $N$ vertices, the unmarked rank at order one is $`N-2`$ after restricting to the $`N-1`$ nonsingleton prefix columns. This attains the pivot bound for the simplex in dimension $`N-1`$. No general validity assumption for correlation polytopes is tested by this control.

## Comparison and verification

The local-to-global argument follows the irreducibility criterion of [Gathmann and Schroeter, Lemma 2.23, v2, 11 September 2013](https://arxiv.org/pdf/1104.3307v2#page=10), [Electronic Journal of Combinatorics 2012](https://doi.org/10.37236/2862). The characteristic-two dependence is checked here since integer irreducibility alone need not survive reduction. For normalized volumes as tropical intersection multiplicities compare [Jensen and Yu, Theorem 4.3, v3, 17 August 2015](https://arxiv.org/pdf/1309.7064v3#page=17). No intersection product is needed in this proof. The minimum support argument for seven words is already in [the scalar record](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/adjacent.md#when-an-earlier-separator-disappears) at `c691460ccd4b460f8770211cf61912e67aab2ca0`. The rank and pivot statements are author deductions. Priority and independent review are open.

[Lean](Balance.lean) checks the local equal-weight implication from the given primitive ray pattern, propagation with connectedness supplied, the resulting row congruence by duality, the two-label argument from the complete edge law, and independence of the pivot rows from their triangular pattern. It also checks the diagonal identity of [the selector example](selectors.md). Only `propext`, `Classical.choice` and `Quot.sound` occur under `#print axioms`. The convex geometry, lattice hypotheses, connectivity, substitution of the actual rows, reduction from graphs and asymptotic scope are on paper.

[Exact checks](fan.py) cover binary independence through seven vertices for $`n=3,4,5,6`$, all possible binary weights on the stated local ray patterns, and the nonzero row types on the simplex with six vertices. Multiple smaller tied blocks at total codimension $k$ give only zero rows because no $`(k+1)`$-block then occurs. The ranks for all subfaces at orders $`1,2,4`$ grow respectively from $`56,41,6`$ by one, vanish in the quotient after deleting the full face, and grow from $`4,3,1`$ by one for the prefix chain. The script also checks that the same coset works at higher orders.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-lattice
python3 -B "$d/fan.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Balance.lean")
node graph/github_math.cjs "$d/propagation.md"
```
