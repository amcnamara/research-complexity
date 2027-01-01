# Which faces must a chart subdivision distinguish?

**Restricted lower bound, author argument.** Even with arbitrary chart order and overlap, the endpoint triangulations in [Benchoufi v3, pp. 21–23](https://arxiv.org/pdf/2604.23872v3#page=21) require exponentially many active simplex occurrences on a cube. Counting all exposed faces strengthens the estimate on the sprint target. The result prices the displayed subdivisions only. The proof works before Lemma 5.12 expands any intersections.

## The quantity being counted

Let $P$ be a positive-dimensional polytope in $`\mathbb R^D`$, $`D\ge 2`$. For a polytope $K$, let $`h_K(u)`$ and $`F_K(u)`$ denote the support value and the full maximizing face. Write $L$ for the polyhedral regularizing ball, or the origin if unnecessary. Start with $`I_P`$, so after normalization the upper endpoint at a signed covector $u$ is $`f(u)=h_{P+L}(u)\ge 0`$. Assume the normalized intervals contain zero, as in [Section 5.4.1](https://arxiv.org/pdf/2604.23872v3#page=18). Put $`\delta=1`$ if zero is a vertex of $`P+L`$ and $`\delta=0`$ otherwise. Write $`f_0(P)`$ for the number of vertices and $`N(P)`$ for the number of nonempty faces including $P$.

In each successive chart $j$, count a maximal simplex $`\sigma`$ once per side on which at least one of its vertices contributes a selected nonzero hat. Include the **whole closed star** of each such vertex, even beyond the compact patch used to select it. Let $T$ count these triples of chart, side and simplex. Geometric simplices used by both sides can be stored once, leaving at least $`T/2`$ chart simplices. The bounds are

```math
T\ge f_0(P)-\delta,\qquad (2^D-1)T\ge N(P)-1-\delta .
```

A chart affine section can be written $`s\mapsto u_s`$ with $`\ell(u_s)=1`$. Indeed its hyperplane at infinity contains the exceptional projective point, so the normalizing form uses only the covector coordinates. The transverse coordinate is the level of $`u_s`$, up to a fixed scale. Let $`f_j`$ be the current upper endpoint **before** the subtraction at step $j$. The two nonnegative endpoint magnitudes at $s$ are $`f_j(u_s)=b_j(s)`$ and $`f_j(-u_s)=-a_j(s)`$. Both are affine on each simplex of the adapted triangulation. Homogeneity therefore makes $`f_j`$ linear on each associated signed cone

```math
\{\lambda\varepsilon u_s:\lambda\gt0,\ s\in\sigma\},\qquad \varepsilon\in\{1,-1\}.
```

A selected hat changes its own side only on its closed star. The finitely many counted cones are closed away from zero since their bases are compact in affine sections. A point on the excluded hyperplane of a chart has a neighborhood disjoint from that chart's counted cones. The residual after all subtractions is zero. These are the only features of the chart process used below.

## First contact, including ties

Take any nonzero exposing direction $u$ of a nonempty proper face. If it misses every counted cone then $f$ vanishes in a neighborhood of $u$. Every maximizing point of $`P+L`$ at $u$ must be zero, since a nonzero point would have strictly positive score after a small perturbation. Thus zero is a vertex. Fix any decomposition $`0=p+l`$ in that sum. The exposed face of $P$ is necessarily $`\{p\}`$ since every other maximizer added to $l$ would also maximize on the sum. This accounts for at most $`\delta`$ exceptions.

Otherwise take the earliest chart with a counted cone containing $u$. Pick one such cone, and label $u$ by its triple and the smallest face of the simplex containing the normalized direction. All earlier counted cones miss a neighborhood of $u$. Consequently $`f=f_j`$ there, **including** when the new hat vanishes at $u$. On the chosen cone let $H$ be the linear piece of $`f_j`$.

Suppose $u,w$ have the same label. They are relatively interior to the same conical face. For sufficiently small $`t\gt0`$ the point $`z=(1+t)u-tw`$ stays in that face and in the neighborhood of equality at $u$. For any $`p\in F_P(u)`$ and $`l\in F_L(u)`$, put

```math
s(v)=H(v)-\langle v,p+l\rangle .
```

At $u,w,z$ the support of the sum equals $H$. Thus $`s(u)=0`$, $`s(w)\ge 0`$ and $`0\le s(z)=-t s(w)`$. Equality at $w$ forces both summands to maximize there. Reversing the roles proves $`F_P(u)=F_P(w)`$. Each maximal simplex has $D$ vertices and $`2^D-1`$ nonempty faces, giving the second bound. For a vertex of $P$, the direction can be taken in an open set exposing that vertex alone. Move slightly into the interior of the chosen cone, still missing all earlier cones and still in that open set. Only the full simplex label is needed, giving the first bound.

This argument uses neighborhoods on the appropriate sides of the origin. Taking just the first *positive value* of a hat could miss earlier changes arbitrarily close to a tie. Counting the original fan again in each residual would also be unjustified.

## Consequences for the displayed proof

* For $`P=[-1,1]^D`$ the initial support is strictly positive off zero, so $`T\ge 2^D`$. Yet one pair with the cube and a point uses $`2D`$ inequalities in total. For every signed price the nonzero coordinates fix signs and all zero coordinates are free, including the all-zero price.
* For the [sprint target](../../../../SPRINT.md), $`D=n(n+1)/2`$, $`t=\lfloor n/2\rfloor`$ and $`m=n-t`$. The [published counting review, sections 1–2](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) gives $`N(C_n)\ge (m!)^t`$. Hence $`T\ge ((m!)^t-2)/(2^D-1)=2^{\Omega(D\log D)}`$ for large $n$. The face count is a prior result pinned at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. Its unrestricted row conclusion remains $`\Omega(D\log D)`$.

For each nonzero selected hat indexed by chart, side and vertex, let $r$ be the number of incident maximal simplices. Then $`T\le\sum r\le DT`$. Also $`r\ge D`$. One simplex through the vertex has $`D-1`$ facets through it, each with a distinct neighbor because the triangulation covers the entire affine chart. If these same hats are expanded by the inclusion–exclusion display in [Lemma 5.12](https://arxiv.org/pdf/2604.23872v3#page=22), the literal number of nonempty subset terms satisfies

```math
\sum (2^r-1)\ \ge\ \frac{2^D-1}{D}\,T .
```

Indeed $`(2^r-1)/r`$ increases for positive integer $r$. This counts occurrences before identifying equal terms. If the compact endpoint sums are triangulated anew, use the new valences for this expansion. The first subdivision bound concerns the original adapted stars. In dimension two the preprint also gives a single triangle per hat.

For a more extreme **choice** on the cube, take first chart $`u_s=(1,s)`$ with the origin of the chart in its patch and a cubical regularizer. Both magnitudes are a positive multiple of $`1+\lVert s\rVert_1`$. The strict minimum makes $`s=0`$ a selected vertex. No simplex there can meet two different open orthants, by strict failure of affinity across a sign change. Local finiteness gives $`r\ge 2^{D-1}`$ there, hence at least $`2^{2^{D-1}}-1`$ literal subset terms at this vertex on one side. This last bound depends on the chart choice.

## Verification

[Contact.lean](Contact.lean) proves propagation of all ties and the injection count for finite representatives and labels under the linear domination, attainment and short extension hypotheses. Real score functions are linear in the direction. The proof allows an arbitrary non-unique maximizing pair. Both `#print axioms` reports contain only `propext`, `Classical.choice` and `Quot.sound`. The geometric hypotheses, the count of labels, the chart process, the published face bound and the examples are outside Lean.

Replay with the pinned Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` from the repository root.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-invert
file="$PWD/$d/Contact.lean"
test "$(cat lean/lean-toolchain)" = "$(cat ../math/lean-toolchain)" &&
  (cd ../math && "$HOME/.elan/bin/lake" env lean -j 2 --trust=0 -DwarningAsError=true "$file")
```

The first-contact deduction is an author claim about the specified triangulation process. The cube comparison itself is in the [sprint literature](../../../../LITERATURE.md). Priority remains open. No bound here prices arbitrary pairs after redesign.
