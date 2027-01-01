# What the hyperplane incidence identity charges

**RADON · Source and cost audit.** On a closed convex polytope, the hyperplane observations for a fixed normal give a closed interval with its actual location. The two ends already specify the two signed support values. Requiring the full family from one pair leaves exactly the original inequality obligation. Schapira's identity establishes an information statement. It supplies no estimate on the size of the pair.

The [brief](../../../../SPRINT.md), [literature comparison](../../../../LITERATURE.md#tomography-and-reconstruction), [coverage](../../../../SEARCH.md) and [global witness control](../../../../../../GLN.md) were read at `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54`. The [model](../../../../TRANSFER.md) was already published at `7c990686a1fd97d7e9d01037c810354f34c901fd`. This is an author audit of observations in that model.

## The incidence theorem

In Schapira, [Tomography of constructible functions](https://doi.org/10.1007/3-540-60114-7_33), LNCS 948 (1995), use the [author PDF, pp. 2–6, Definition 2.1, Theorem 2.2 and Theorem 3.1](https://perso.imj-prg.fr/pierre-schapira/wp-content/uploads/schapira-pub/TomoLN.pdf#page=5).

* The spaces $X,Y$ are real analytic manifolds. The integer-valued functions have subanalytic level sets forming a locally finite family. The relations $`S\subset X\times Y`$ and $`S'\subset Y\times X`$ are locally closed subanalytic. Conditions (3.1) and (3.2) require projection to the **second** factor to be proper on the closure of each relation in its own product. Properness of the input support for one computation is a different condition.
* For $`x,x'\in X`$ the intervening set consists of the $y$ with $`(x,y)\in S`$ and $`(y,x')\in S'`$. Its Euler integral must be constant $`\lambda`$ for distinct points and constant $`\mu\ne\lambda`$ for equal points, in that order. Use the additive Euler integral of the indicator, hence $`\chi_c`$ on locally closed pieces. For the compact incidences below this is ordinary Euler characteristic as well.
* For $`\varphi\in\mathrm{CF}(X)`$ the composition has value

```math
 (\mathcal R_{S'}\mathcal R_S\varphi)(x')
 =(\mu-\lambda)\varphi(x')+\int_X\lambda\varphi\,d\chi_c .
```

Indeed the two integrations have combined kernel $`\lambda 1_{X\times X}+(\mu-\lambda)1_{\Delta}`$. This also checks the types of the maps in the author's display across pp. 5–6. With $f,g$ and $`f',g'`$ the first and second projections on the respective relations, the middle maps to $Y$ are $g$ and $`f'`$. The outer pushforward is along $`g'`$, the pullback on the second relation is along $`f'`$ and the source map from the fiber product is $`f\circ h`$ for its projection $h$ to $S$. Some labels in that display are interchanged. The kernel argument uses the maps with these domains.

For a compact set of output points, properness first bounds the intervening pairs in a compact set, then bounds the compatible source pairs in another compact set. The composable triples in the two closures above these outputs form a closed subset of their product. This justifies composition on supports. If $`\lambda\ne0`$, fixing an output point forces every source point distinct from it to occur, so $X$ is compact. As usual the empty case is vacuous. With $`\lambda=0`$ the last integral is zero even if the input has no compact support.

Schapira's later [preprint v5, Section 5.1, (5.1)–(5.5) and Corollary 5.1](https://arxiv.org/pdf/2012.09652v5#page=29) uses constructibility up to infinity in place of some properness hypotheses. Its [Corollary 5.3](https://arxiv.org/pdf/2012.09652v5#page=31) agrees in the projective case. These are separate hypotheses and theorem numbers.

## Which space of hyperplanes?

For affine incidence on $`\mathbb R^D`$ with $`D\ge2`$, the fiber over one hyperplane is that entire unbounded hyperplane. The forward map fails (3.1). The reverse incidence over a compact set of points is compact, since unit normals are compact, offsets are bounded and incidence is closed, also after the antipodal quotient. A compact input permits support-restricted integration in the forward direction. For Theorem 3.1 itself use the [original Sections 4–5, Proposition 4.1 and Corollary 5.1](https://perso.imj-prg.fr/pierre-schapira/wp-content/uploads/schapira-pub/TomoLN.pdf#page=7).

Take $`X=\mathbb{RP}^D`$, $Y$ its projective dual, $S$ closed point-hyperplane incidence and $`S'`$ its transpose. Both products are compact. A compactly supported polyhedral function on the affine chart extends by zero, with zero observation on the hyperplane at infinity. All these inputs and relations are subanalytic. The intervening spaces are the projectivized annihilators of the spans of two distinct lines or one line respectively. There is one cell in each dimension from zero through the projective dimension.

| Dimension | Off diagonal $`\lambda=\chi(\mathbb{RP}^{D-2})`$ | On diagonal $`\mu=\chi(\mathbb{RP}^{D-1})`$ | Composition |
|---|---|---|---|
| Odd | $0$ | $1$ | $`\varphi`$ |
| Positive even | $1$ | $0$ | $`-\varphi+(\int_X\varphi\,d\chi_c)1_X`$ |

For $D=1$ the off-diagonal set is empty. The point case in dimension zero needs no hyperplane theorem. Oriented affine parameters $`(u,t),(-u,-t)`$ name the same hyperplane. Integrating over the double cover counts each twice, including the correction. It does not change the observation at one named hyperplane. In dimension two a single point as input gives zero at that point after composition and one at each other point. Dropping the constant fails this check. In even dimension the constant function on the entire projective space itself has zero transform, since each projective hyperplane has Euler characteristic zero. Distinct constants on and off the diagonal alone therefore do not imply injectivity on all inputs. Here the mass of a nonempty closed convex body is one.

## Test of the whole pair, including incorrect pairs

Let $`h_K(u)=\max_{x\in K}u\cdot x`$ denote the support of a nonempty compact polytope. No support data are given free. For a nonzero real normal $u$ the observation at real offset $t$ is the Euler integral on $`\{x:u\cdot x=t\}`$. Every nonempty closed convex section is compact and has Euler characteristic one. Thus the observation of $K$ is $`I_{[-h_K(-u),h_K(u)]}`$. Both endpoints count, regardless of how many points tie. The value alone does not state which points tie. At zero normal only offset zero has mass, and all points tie. Reversing the normal reflects the offset. Rescaling by a positive scalar rescales both ends.

For one fixed pair of images $R,Q$ denote their two projected intervals by $`[a,b],[c,d]`$. In a bounded presentation with maps $U,W$ and negative lift $B$ of dimension $e$, project the normalized signed fiber function from the [model](../../../../TRANSFER.md#model). Its mass is $`(-1)^e\chi_c(A\times\mathrm{relint}(B))=1`$ even if the pair is wrong. Its support closure is compact. The open part is treated by its indicator in the ambient space. Euler Fubini on the bounded polyhedral sets gives a closed first interval and a reflected, signed second factor. Indeed, when $`c\lt d`$, the relative interior maps onto $`(c,d)`$ and its nonempty slices are relatively open bounded convex sets of dimension $e-1$. This follows from strict interpolation between an interior point and the two extreme faces. If $c=d$ the slice is the entire relative interior of dimension $e$. The closed first fibers have mass one when present.

For $`c\lt d`$ the answer at offset $t$ is therefore $`-\chi_c((c,d)\cap[a-t,b-t])`$. A half-open interval has mass zero. For $c=d$ the answer is the translated closed first interval. In both cases let $`l=a-c`$ and $`r=b-d`$. The exact possibilities are

```math
 \begin{cases}
 I_{[l,r]} & l\le r,\\[0pt]
 -I_{(r,l)} & l\gt r .
 \end{cases}
```

The equality case is a **closed point**. The second line has mass one too. For instance a point at zero against $[0,1]$ has value $-1$ strictly between $-1$ and zero and zero at both ends. Sorting the ends and discarding the sign would give a false test.

For the virtual model apply this interval calculation to the **compact images**. Arbitrary unbounded preimages are allowed in the price, and their Euler characteristic is never substituted for that of their images. For a specified nonempty compact polytope $C$, equality to its complete directional observations is equivalent to

```math
 h_R(u)-h_Q(u)=h_C(u)\quad\text{for every }u\in\mathbb R^D.
```

Necessity compares the right endpoints, sufficiency uses the same equation at both signs. By additivity of support and strict separation of an exterior point, this is precisely $R=C+Q$. Every tied face then satisfies $`F_R(u)=F_C(u)+F_Q(u)`$, since the nonnegative support deficits add. This proof works with a single pair fixed before any direction, no randomness and zero error. It needs no inversion step.

In particular the minimum number of real inequalities for this exact observation test is **$V(C)$** with free affine equations, unrestricted fibers over the compact images and both lifts charged. If the inputs are required to be bounded as in the sprint, the same test characterizes bounded pairs satisfying the sum identity. Identifying their minimum with $M(C)$ and comparing it to $V(C)$ also uses the [separate A–B claims](../../../../TRANSFER.md#a-exact-cancellation). No cap or encoding theorem is needed for the virtual statement here. A listing of intervals would supply the signed supports themselves. Neither a finite listing charge nor a charge per normal is justified for shared inequalities.

## Missing directions and neighboring results

* For $`D\ge2`$, compare $`[0,1]^D`$ with its cut $`\sum x_i\le D-1/2`$. On **every** proper coordinate projection both are full cubes, by setting an omitted coordinate to zero. Thus all intervals agree for every normal with a zero coordinate, including both signs. At the all-ones normal the upper ends differ by $1/2$. Even for a coordinate normal the maximizing faces as sets can differ. These examples cost at most $2D$ and $2D+1$ inequalities with a free point as the other lift.
* In the plane any finite collection of unoriented normals misses an open arc. Use a triangle with one vertex whose entire closed normal arc is inside that gap, by choosing its incident sides nearly collinear. Truncate that vertex strictly before the two others. Every observed maximizing and minimizing face is untouched, yet the missed vertex's strict normal sees a change. The two lists have three and four inequalities. Dense directions are different, since support is continuous.
* Curry, Mukherjee and Turner [v3, Definitions 7.2–7.5 and Theorem 7.14](https://arxiv.org/pdf/1805.09782v3#page=31) use embedded simplicial complexes, visibility of each vertex on a ball of directions of radius $`\delta`$ and a uniform local bound $`k_\delta`$ on critical vertices. Their inquiry is an entire sublevel Euler curve or persistence diagram. Their [direction bound](https://arxiv.org/pdf/1805.09782v3#page=34) depends on dimension and those parameters. For a convex set a sublevel curve jumps at the minimum. The thin vertex above has no uniform visibility radius. Compare also [Gacías Franco v1, Lemma 3.2](https://arxiv.org/pdf/2607.28021v1#page=12) for the support relation.
* Lebovici [v2, Section 5.2, Propositions 5.5 and 5.13](https://arxiv.org/pdf/2111.07829v2#page=21) uses extra cone hypotheses and additional terms for the Euler–Laplace formula, and a restricted class and sign factors for Euler–Fourier. No multiplicativity of an ordinary integral on the present intervals is assumed.

The theorem and comparisons are prior work. The map check, interval derivation and adverse tests are hand arguments. No Lean verification of the source or general Euler calculus, priority determination or new unrestricted lower bound is claimed.
