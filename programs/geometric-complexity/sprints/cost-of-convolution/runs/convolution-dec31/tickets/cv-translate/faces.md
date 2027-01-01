# A separate group of original labels for every face

**Linear incidence test.** Fix the same correct pair $`R=C+Q`$ and the same real lifts as in [the domain test](exits.md). Both images are nonempty polytopes. Use all signed real objectives and all ties, with $`b+a`$ inequalities, free equations and possibly unbounded lift fibers. Write $`q=\dim Q`$. Keep $k$ marked physical rows $K$ of the negative lift for forming labels. Every other row still constrains feasibility.

Suppose a family $`\mathcal L`$ of feasible labels $`I\subseteq K`$ with fixed nonzero real weights satisfies

```math
 \sum_{I\in\mathcal L} w_I\,1_{T_I}=1_C,\qquad
 P_I=W(B_I),\qquad T_I=R+(-P_I).
 \qquad (16)
```

This includes the [supplied Euler formula](audit.md) for bounded lifts with $`w_I=(-1)^{\dim B+|I|}`$ on all feasible sublists, even with repeated rows. It also tests any subset of the indices or labels retaining exactness under a fixed linear combination. For unbounded lifts (16) is the hypothesis on **image** domains. No Euler formula on unbounded lift fibers is assumed.

Let $`\tau(I)`$ be the smallest face of $Q$ containing $`P_I`$, and count all nonempty faces including the whole polytope. Then for **each** such face $F$ we have

```math
 \sum_{\tau(I)=F} w_I\,1_{P_I}=(-1)^{\dim F}1_F,\qquad
 \sum_{\tau(I)=F} w_I\,1_{T_I}=(-1)^{\dim F}1_{R+(-F)} .
 \qquad (17)
```

In particular each group covers the **whole** face, including its relative boundary. The sums of weights and costs satisfy

```math
 \sum_{\tau(I)=F} w_I=(-1)^{\dim F},\qquad
 \sum_{I\in\mathcal L}|w_I|\ge N(Q),\qquad
 2^k\ge|\mathcal L|\ge N(Q)\ge 2^{q+1}-1 .
 \qquad (18)
```

Thus $`k\ge q+1`$ for $`q\gt0`$. At $`q=0`$ one label can suffice on zero rows. A point negative image causes no exception to (17). The test is insensitive to the number of copies of a label after coefficients on identical index sets are combined.

For $`C=C_n`$, $`D=n(n+1)/2`$, $`b\le n^p`$ and fixed $`p\ge1`$, the [published negative span argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/rank.md) at `5165194a19e0aab44348d9392703b0d0cb44509c` then gives for all sufficiently large $n$

```math
 k\ge D-O_p(n\log n\log\log n).
 \qquad (19)
```

This applies after every redesign meeting the hypotheses. It charges the subset needed for the linear combination, including when more inequalities than this are available in the defining system. It uses no December preprint. The dependence of (19) on the earlier author lemma is detailed below. The [facet argument](anchors.md) has a weaker conclusion under the more general hypothesis of **any** function of membership bits.

## Direct proof of the weight sums

Integrate (16) with compactly supported Euler characteristic on the halfspace $`u\cdot x\ge t`$. Each term has compact convex support, giving precisely the bit that its support value is at least $t$. Each $`h_{T_I}(u)`$ is $`h_C(u)+h_Q(u)-\min_{z\in P_I}u\cdot z`$. With $`t=h_C(u)`$ all terms contribute and the total is one. Increase $t$ by a sufficiently small positive amount, common to the finite list. The right side vanishes and precisely the terms with $`P_I\subseteq F_Q(u)`$ disappear. Consequently

```math
 \sum_{\tau(I)\subseteq F} w_I=1
 \quad\text{for every nonempty face }F\text{ of }Q .
```

Every face is exposed, using zero for the whole. The same equations hold for the masses $`(-1)^{\dim F}`$ by decomposing each closed face into its relatively open faces. Subtraction in increasing dimension gives the first equality of (18), without reconstructing any directional answer. This cap argument uses only the given identities and finite sums. It does not apply to an intersection rule or to a rule with coefficients depending on the parameter.

## Pointwise separation of the groups

By [Pukhlikov–Khovanskii, Theorem 2](https://www.math.toronto.edu/askold/1992-Alg-An-2-english.pdf#page=7) or the direct chord proof [in the audit](audit.md), the closed indicator $`1_R`$ is invertible for Euler convolution. Each $`1_{T_I}`$ is $`1_R\star 1_{-P_I}`$ by compact convexity of the decomposition fibers. Cancel $`1_R`$ from (16) using $`1_R=1_C\star 1_Q`$ and reflect the coordinates. This yields

```math
 \sum_I w_I 1_{P_I}
 =(-1)^q 1_{\mathrm{relint}(Q)}
 =\sum_{\varnothing\ne G\le Q}(-1)^{\dim G} 1_G .
 \qquad (20)
```

The last identity follows by evaluating at each point. At a point in the relative interior of a proper face $H$, the faces strictly containing $H$ are the nonempty faces of the face figure, with dimensions shifted by $`\dim H+1`$. One may take the tangent cone there, quotient by the direction space of $H$ and cut the resulting pointed cone by a strictly positive functional at level one. The Euler sum of its compact section cancels the contribution of $H$. At an interior point relative to $Q$ only $Q$ contributes.

Here is a local test on **any** equality of sums of indicators of finitely many nonempty closed polytopes $`P\subseteq Q`$. Fix a proper face $F$ exposed by $u$ and a point $`z\in F`$. Take a small closed cube about $z$ avoiding all terms missing $z$. In that cube intersect with the hyperplane

```math
 u\cdot x=h_Q(u)-\epsilon .
```

For sufficiently small $`\epsilon\gt0`$, the section of $P$ is nonempty exactly when $`z\in P`$ and $`P\not\subseteq F`$. Indeed in that case the segment from $z$ to any point of $P$ below the supporting level meets the section in the cube. Finiteness gives a common choice. Integrating on the section counts those terms with their coefficients, since each nonempty intersection is compact convex. Subtract this equality from the original equality **at** $z$. Only terms wholly contained in $F$ remain. Outside $F$ those terms vanish, and for $`F=Q`$ the original equality suffices.

Apply this to (20). For each $F$ it restricts the left sum to $`\tau(I)\subseteq F`$ and the right sum to $`G\subseteq F`$. Subtract the equalities for exact proper subfaces in increasing dimension. This proves the first identity of (17). Reflect and convolve with $`1_R`$ to obtain the second one. Conversely summing (17) recovers (16) using (20). Only scalar equalities of indicators enter, without cohomology maps.

## Counting physical rows

The nonzero group sums give the coefficient and label inequalities of (18). Any $q$-polytope has at least $`2^{q+1}-1`$ nonempty faces. For $`q=0`$ this is immediate. Otherwise take a facet and a vertex outside it. Count all nonempty faces of the facet, and separately all faces containing the vertex, including the vertex itself. Its figure has dimension $`q-1`$ and counts the latter faces except the vertex. The two counts are disjoint, so induction gives at least $`(2^q-1)+2^q`$. In particular at least $`2^q`$ faces contain **any** given vertex.

For a vertex $v$ let $`K_v`$ consist of the indices of $K$ tight **somewhere** above $v$. By (17) each incident face has a separate label with $`v\in P_I`$, so $`|K_v|\ge q`$. More is true. For each such label replace $I$ by all indices of $K$ tight throughout $`B_I`$. This gives a subset of $`K_v`$ and preserves $`B_I`$. The new sets are distinct across groups. Each is a genuine tight pattern on $K$ at some point of $`B_I`$ by averaging witnesses strict on the other rows. The latter points need not themselves project to $v$.

By [the trace argument](exits.md), at least $`q/\log_2(|K_v|+1)`$ rows within $`K_v`$ have independent normals on the direction space of the lift when $`q\gt0`$. Indeed for largest shattered size $d$, the number of patterns is at most $`\sum_{i=0}^d\binom{|K_v|}i\le(|K_v|+1)^d`$. The all-tight and single-release patterns prove independence. This forces $`\Omega(n^2/\log n)`$ independent rows within **each** such set under polynomial $k$ and (19), without adding the costs across vertices.

### Check of the earlier span input

Use the [linear cut correspondence](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/directions.md) at `be060ebd61fe5310eb9156d82b0eb2715928a859`. With $`N=n+1`$, reference edges read singles and all other cut coordinates are $`x_i+x_j-2x_{ij}`$. This invertible map preserves the sum, dimension and lift counts. The cited signed-block lemma says that for $`2\le t\le N`$,

```math
 D-q\ge16NM,\qquad M=128t\lceil\log_2(8t)\rceil
 \quad\Longrightarrow\quad b\ge(3/2)^{t-1}.
```

I checked the following points of the published hand argument.

* Quotient by the negative direction space. The block independence test concerns the images of the **cross** directions, one signed column per pair of blocks. In a dependence take the largest first index with nonzero coefficient, then the largest second index in that row. All earlier terms lie in the prohibited span at that step, since earlier block spaces use every vertex.
* With $`p_0=1/(32t)`$ the union bound in the lemma is $`1/4+t\exp(-4p_0M)+2t\exp(-p_0M/2)\lt1`$. This uses $`p_0M=4\lceil\log_2(8t)\rceil`$. Omitting the chosen vertex and discounting the existing requirements leaves at least $`M-t`$ independent coordinates for each of the two sign tests. Conditioning fixes at most one tuple on these coordinates. The new column rank is at least $`(A-1-8p_0A)/2\ge3M`$ for initial star rank $`A\ge8M`$, by subtracting the two signed choices on the same remaining vertices. Each step costs at most an $`8p_0`$ fraction and $`2N`$ further edge dimensions, or one further column dimension. After $t$ steps this leaves at least half the original edge rank and column ranks at least $M$ before the last simultaneous sign test.
* Thus a cut face on $t$ blocks has direction space meeting the negative direction space only at zero. Its relatively open exposing cone avoids any fixed negative edge tie hyperplane at some point, hence avoids all of them simultaneously somewhere. The negative winner there is a point. The positive exposed face is a translate of the cut face. Pulling back that whole face only adds an equation, so [Kaibel–Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) on $`C_{t-1}`$ applies even to an unbounded lift.

Take $`t=2+\lceil p\log_{3/2}n\rceil`$ to contradict $`b\le n^p`$ if the codimension threshold holds. This proves (19) using the cited lemma. These are author checks of a published input, outside the Lean coverage below. I make no independent-review claim.

## A separation on a supplied simplex

Let the target $C$ be the point zero, $`Q=R`$ a simplex with $`m=\binom{h}{\lfloor h/2\rfloor}`$ corners indexed by the distinct subsets $A$ of $`[h]`$ of size $`\lfloor h/2\rfloor`$, $`h\ge4`$. Each body uses the $m$ nonnegative barycentric weights with one free equation. On the negative side also include $h$ redundant rows

```math
 \sum_{A:\,j\notin A}\lambda_A\ge0,\qquad 1\le j\le h .
```

All are strict somewhere. Total cost is $`2m+h`$. Mark only these $h$ rows for sublists. The list $`I=A`$ forces the surviving weights to have codes containing $A$, hence leaves only that corner. The feasible domains therefore intersect in $C$ by [(2)](exits.md). Yet $`h=O(\log m)`$ and (18) requires at least $m$ marked rows for any exact linear combination. Marking the original $m$ simplex rows attains the linear price by the Euler formula, with all redundant inequalities still available. This also shows why deleting the unmarked simplex constraints from **feasibility** in the $h$-row test would change the test. Full redesign for the point target may take both factors to be points. This control separates the two readings on a fixed pair, without giving a smaller presentation of the sprint target.

## Evidence and boundary

[Faces.lean](Faces.lean) checks the subtraction in `isolate`, the finite order inversion with a strict dimension function in `recover` and the label count from nonzero mass in `pay`. The [replay](replay.py) with the [pinned setup](exits.md) reports only `propext`, `Classical.choice` and `Quot.sound` at `--trust=0` for these three lemmas. The slice geometry, Euler identities, minimum face count, span lemma, physical interpretations and asymptotics are hand proofs or cited inputs.

Run `python3 -B faces.py` for [integer checks](faces.py). A simplex projects onto a simplex of dimension one through five with a duplicated corner, one additional vertex at the center, a repeated row and a redundant row excluding two vertices when tight. The five cases check 1,909 feasible labels, 119 group sums and 30,304 group evaluations with multiplicity on prescribed barycentric samples. The code also checks the corner codes and the label deficit for $`4\le h\le8`$. These tests do not certify the identities for arbitrary images.

The [nearby attachment result](../cv-cohomology/attachment.md) at `f52ff430e2a6ae5ede7361bd74db54707110fe94` concerns degree and changes of lift. The [directional result](../cv-radon/result.md) at `9676285ff9568f8a63d7e8e373fd780b59b74c6f` concerns joint directional information. Here the decision is which original rows can be omitted from a **fixed scalar expansion** while keeping them for feasibility. I do not claim priority for the valuation identities. Even (19) remains below the verified total floor. The unresolved implication is a stronger price for the joint reuse of these same rows under arbitrary redesign.
