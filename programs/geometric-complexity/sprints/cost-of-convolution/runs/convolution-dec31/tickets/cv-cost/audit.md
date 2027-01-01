# Which convolution costs bound the original rows?

**Decision.** The tested toric counts have dimension-independent logarithmic charges, but their growth on the target stops at the [verified order](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). Basu's total Betti number is already one on a compact convolution unit. Neither cost gives the requested improvement or a new consequential transfer. The unrestricted minimum remains open.

This addresses [scale](../../../../../../OBLIGATIONS.md) through the [section 5 test](../../../../LITERATURE.md#5-decision-tests). No residual-zero witness for **slack** is inferred. The starting revision for the [brief](../../../../SPRINT.md), [literature](../../../../LITERATURE.md), [search record](../../../../SEARCH.md) and counting review above is `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54`.

## Quantifiers and findings

Use one pair $`R=P+Q`$ fixed for all signed real objectives, including the zero objective and every tie. Each body is the nonempty compact affine image of its own real polyhedron, with free equations, arbitrary unbounded fibers and $b,a$ inequalities respectively. Redesign both lifts and the summand arbitrarily. For $`P=C_n`$, the hull of all binary singles and pair products, $`D=n(n+1)/2`$. A first improvement must exceed $`D\log D`$ in order at all sufficiently large sizes. Excluding **every** polynomial requires more still.

| Tested quantity | Cost against original rows | Result on the target |
|---|---|---|
| [Logarithm of the minimum number of shards above a height threshold](shards.md) | All three inequalities hold with constant one for the real cover convention. | Exactly $n$ at top height. Counting every height gives $`\Theta(D\log D)`$. |
| [All weak inclusion diagrams on one fan](diagrams.md) | The same three bounds, even with the worst normalized count over all finite test posets. | $`\Theta(D\log D)`$ by a rank and chain argument. |
| [Monotone functions of flag, cd-index and normal-fan toric data](counts.md) | A single smooth integral comparison uses $`O(D\log D)`$ rows. | The affine image axiom alone caps this class at that order. |
| [Charges for weighted covers of singular support](shards.md#a-limit-even-for-weighted-covers) | Requires the additional inequality for unions on the exponential scale. | At most $`\log_2 N(P)+c(D+1)`$, where $N$ counts nonempty faces. |
| Expanded toric charts, rays or lattice sections | Fail the uniform row estimate. | Counting these cannot justify a charge by themselves. |
| Logarithm of total compactly supported cohomology rank | Zero on compact sheaf units over a field. | Zero. |

For the first two costs $`J(I_P)\le b+a`$ directly on the supplied images. For an instrument satisfying only the bounded version with constant $c$, the [historical cap argument, B](../../../../TRANSFER.md#b-count-the-descriptions) at `7c990686a1fd97d7e9d01037c810354f34c901fd` gives $`J(I_P)\le c(a+b+2)`$. The one extra inequality per side bounds the sum of the nonnegative slacks. A line killed by the slack map must be killed by the bounded image map. A finite set of preimages of image vertices suffices for existence of a cap. On the supplied rational description with $r$ slack variables, cleared integral equations of height $H\ge1$ including right sides, a basic coordinate has magnitude at most $`r!H^r`$ by the nonzero integral minor and determinant expansion. For $`r\ge1`$ the sum cap $`r\,r!H^r`$ needs $`O(r\log(r+1)+r\log(H+1))`$ bits. At zero rows the image is a point. This audits that historical accounting only. Real row counts impose no coefficient-bit or uniformity bound.

## What the toric correspondence supplies

[FLTZ, *A categorification of Morelli's theorem*, v2, 7 February 2011](https://arxiv.org/abs/1007.0053v2) ([journal](https://doi.org/10.1007/s00222-011-0315-x)) is a published input. Its [Main Theorem and section 2](https://arxiv.org/pdf/1007.0053v2#page=2) work over a commutative Noetherian base ring. We use the field $`\mathbb Q`$ when taking dimensions. The proper toric variety has a complete rational fan $`\Sigma`$ in the real cocharacter space, with character lattice $M$. Equivariant perfect complexes correspond to compactly supported constructible sheaves on $`M_{\mathbb R}`$ with singular support in

```math
\Lambda_\Sigma=\bigcup_{\tau\in\Sigma}(\tau^\perp+M)\times(-\tau).
```

The [formula in section 5.5](https://arxiv.org/pdf/1007.0053v2#page=15) retains the lattice translates. A real coefficient field does not make arbitrary geometric slopes integral. Forgetting equivariance also loses the ability to distinguish character translations of the same underlying line bundle.

**Open versus closed.** For a full-dimensional lattice polytope $P$ use the ample equivariant line bundle with moment polytope $`-P`$ on its toric variety, with the inward convention for $`-P`$. [Theorem 3.7](https://arxiv.org/pdf/1007.0053v2#page=7) gives extension by zero of the orientation sheaf on $`(-P)^\circ`$ shifted by $D$. Its Euler function is $`(-1)^D I_{(-P)^\circ}`$, the inverse of $`I_P`$. [Theorem 7.3](https://arxiv.org/pdf/1007.0053v2#page=19) sends the dual bundle to the reflected Verdier dual, namely the closed sheaf on $P$. This uses local contractibility at the polyhedral boundary. For lower-dimensional bodies use relative interiors and the intrinsic shift in the [real calculation](shards.md#why-this-is-a-convolution-cost). Ampleness in a larger ambient dimension does not follow.

**Common fan and maps.** [Theorem 3.8](https://arxiv.org/pdf/1007.0053v2#page=8) requires an injective fan-preserving lattice map with inverse images of cones unions of cones. Its coherent pullback corresponds to proper-support pushforward on the dual real side. [Examples 3.11–3.12 and Corollary 3.13](https://arxiv.org/pdf/1007.0053v2#page=10) allow pullback to a common refinement and identify tensor product with convolution. A pulled-back bundle need no longer be ample. Apply the ample calculation before pullback. The statements do not bound the refinement cost or apply automatically to an arbitrary real affine projection between lifts. A free translation in the latter model need not be a lattice character.

**Two separate real failures.** The one-dimensional pair $`P=[0,1],\,Q=[0,\sqrt2],\,R=P+Q`$ has four displayed rows total. The fans are rational but no common rank-one lattice contains both lengths. For a fan obstruction take the image of a four-cube generated by $`e_1,e_2,e_1+e_2,e_1+\sqrt2e_2`$. Its four edge lines admit no simultaneous rational directions in any lattice. Rational representatives of the first two lines give a rational basis. Rationality of the third direction makes their scale ratio rational, contradicting rationality of the fourth. The perpendicular walls must be retained in any planar refinement. This example costs eight rows and can itself be added to both sides of a fixed square example.

**Dilation.** On the projective line the sections of $`\mathcal O(k)`$ have $`k+1`$ monomial weights from the monomials of degree $k$ in two variables. The interval still has two inequalities. Even a logarithm of the section count is unbounded at that fixed row price. The same example warns against charging coordinate bit lengths to real inequalities. In general, if a scalar statistic $A$ is bounded in absolute value by $cm$ on images and has additive defect at most $`\delta`$ on products of closed indicators, then

```math
k|A(I_P)|\le |A(I_{kP})|+(k-1)\delta\le cm+(k-1)\delta .
```

The same lift with scaled output represents the dilation. Thus $`|A(I_P)|\le\delta`$. Exact additivity forces zero, and even a uniform two-sided defect only permits a bounded statistic. The one-sided logarithmic costs above avoid this premise.

**Rays and charts.** Project a $`2d`$-cube by the integer columns $`v_i=(1,i,\ldots,i^{d-1})`$, $`1\le i\le2d`$, for $`d\ge2`$. Every $d$ columns are independent by Vandermonde. Each set of $`d-1`$ spans a different hyperplane with two opposite facet normals. The zero-price segments on that hyperplane give the facet and all remaining segments have strict endpoint choices. There are at least $`2\binom{2d}{d-1}`$ rays for $`4d`$ rows. The first $d$ segments alone form a parallelotope, so the sum fan refines one with $`2^d`$ maximal cones. A common refinement retains the rays and cannot reduce the number of maximal cones. This tests explicit enumeration even for integral data. It gives no cost lower bound on other representations of the fan.

**Cancellation and hidden coordinates.** Add this zonotope $Z$ on both sides of the point identity to get $`Q=R=Z`$ at $`8d`$ rows. The target costs zero after redesign. More generally adding $Z$ to both factors of any pair by products adds $`8d`$ displayed rows in this dimension and cancels for every price. Separately, appending an invisible cube of dimension $h$ to the negative lift costs $`2h`$ rows, leaves both images unchanged and multiplies the relatively open fiber by $`(0,1)^h`$. Its compactly supported cohomology degree increases by $h$, canceled by the normalizing shift. The closed-image charges above are unaffected.

## Basu's bounds and their direction

**Published statements.** Use [Basu, v6, 6 October 2017](https://arxiv.org/abs/1309.5905v6) ([journal record](https://doi.org/10.1007/s10208-014-9222-z)). These locators refer to v6. [Definition 3.63](https://arxiv.org/pdf/1309.5905v6#page=43) starts with sequences of bounded rational constructible complexes on spheres of polynomially bounded dimension. It controls a subordinate semialgebraic partition and stalk dimensions singly exponentially, bounds the cohomological range polynomially and requires polynomial-time real BSS access to the partition label and stalk Poincaré polynomial. Arbitrary unrelated real descriptions at each size do not come with such access. [Definition 3.79](https://arxiv.org/pdf/1309.5905v6#page=51) forms a hierarchy by derived direct images under projection from products of spheres and the specified closures under sums, tensor products, truncations and pullbacks. Membership uses a fixed level.

[Definition 4.4 and Theorem 4.5](https://arxiv.org/pdf/1309.5905v6#page=55) bound the sum of rational hypercohomology dimensions by $`2^{q(n)}`$ for sequences in the hierarchy, with polynomial $q$ depending on the sequence. This gives no universal linear coefficient in the number of inequalities. [Theorem 4.21 and Remark 4.22](https://arxiv.org/pdf/1309.5905v6#page=65) give a more explicit comparison. For the projection from $`S^u\times S^v`$ to $`S^v`$, a subordinate input partition with $s$ polynomials of degree at most $d$ leads to a subordinate output partition with polynomial count and degrees bounded by $`(sd)^{(u+v)^{O(1)}}`$. I read the input symbol $`\mathcal P`$ in the partition hypothesis as the given $`\mathcal Q`$, as suggested by the rest of that statement. Even this reading leaves dimension in the exponent, a partition as output and properness from compact domains. The remark explicitly leaves noncompact Euclidean projections with proper-support image untreated. No implementation of a projection is assumed here.

**Application test.** Even granting membership, $`K_P`$ for a nonempty closed compact convex polytope has one class by contractibility. More strongly, on compactly supported constructible complexes over a field with finite total cohomology, compact-support pushforward to a point and Künneth give

```math
R\Gamma_c(E,K\star L)\simeq
R\Gamma_c(E,K)\otimes^{L} R\Gamma_c(E,L).
```

If $L$ is the inverse, the total ranks multiply to one, so each equals one. Ordinary and compactly supported global cohomology agree for compact supports. This tests the statistic itself without asserting membership in Basu's sphere hierarchy. A real analogue taking the maximum of the total ranks of affine slices of $`K_P`$ also gives one. Every slice is empty or compact convex, and the whole space is allowed. For the reflected open inverse each nonempty slice is relatively open bounded convex with one compactly supported class. A shift changes the degree only.

**Different coefficients and dimensions.** [Sawin, Forey, Fresán and Kowalski, v4, Theorem 1.1, 27 April 2022](https://arxiv.org/pdf/2101.00635v4#page=2) ([journal](https://doi.org/10.1090/jams/1008)) use bounded constructible $`\ell`$-adic complexes over an algebraically closed field of characteristic different from $`\ell`$, with geometric base change in general. They use generic projective linear sections after extension by zero. Their pushforward bound charges the morphism as well as the input sheaf, with effective constants depending on both ambient dimensions. These are distinct from the real slice test just given. Neither a uniform row price nor a comparison between those two categories is provided by that theorem.

## Image cost and two corrected counts

[Basu and Isik, section 6.5.1, Lemma 6.15 and Proposition 6.16, v4, 10 December 2019](https://arxiv.org/pdf/1610.07737v4#page=42) ([journal text](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FB2CAC644C697FEF1092C285D784CAB4/S2050509420000262a.pdf/categorical-complexity.pdf#page=55)) use embedded semilinear sets and affine restrictions. The limit computation has the specified scalar multiplications, addition, nonnegative half-line inclusion and map to zero. The facet count is bounded by the square of the object's limit complexity in this model. They exhibit a polynomial-cost arrow with exponentially expensive image. This is a warning against pricing an explicit image object as cheaply as an arrow. Our row model accepts the arrow as a lift.

**Arithmetic audit.** Both texts print two incorrect specializations immediately before Proposition 6.16. In their notation $`\mathrm{Cyl}(N,r)`$ has dimension $`2r`$ and $N$ vertices. The correct pair of facet counts for the projection keeping the first $`2m`$ moment coordinates is

```math
\begin{aligned}
\mathrm{Cyl}(4m+1,2m)&:\quad 4m+1,\\[0pt]
\mathrm{Cyl}(4m+1,m)&:\quad \binom{3m+1}{m}+\binom{3m}{m-1}.
\end{aligned}
```

The printed source count is $`4m`$ and the printed second binomial on the image side uses $`4m`$ on top. The general formula just above these substitutions is correct. The source is a simplex. For the image, the hyperplane polynomial has $`2m`$ selected roots by affine independence. The remaining sample points are on one side precisely when every internal run of selected indices between unselected ones has even length. The two endpoint runs then have the same parity. Pair consecutive selected indices. If both end runs are even, choose $m$ disjoint adjacent pairs on the path of $`4m+1`$ positions, giving $`\binom{3m+1}{m}`$ choices after contracting the pairs. If both are odd, pair the two endpoints across the wrap and choose $`m-1`$ path pairs on the remaining $`4m-1`$ positions. This gives the second term. The first term alone exceeds $`2^m`$. The qualitative conclusion of the proposition survives. The image still has the ordinary $`4m+1`$-row simplex lift.

**Odd-component control.** [Black, Hertrich, Kober and Loho, Theorem 1.1, v1, 11 October 2026](https://arxiv.org/pdf/2610.15909v1#page=2) report exponential ordinary extension complexity and $`O(n^8)`$ total virtual complexity for the hull of edge sets of the complete graph on even $`n\ge4`$ vertices whose spanning subgraph has an odd-order component. This is an external preprint comparison. On its stated premise, every section 5 charge is polynomial there, and a uniform ordinary lift recovery at polynomial cost would contradict the separation. In fact the binary count ceilings apply in its edge coordinates regardless of this preprint. If a bounded binary family is lower-dimensional, project to independent coordinates for the intrinsic flag estimate. No ordinary extraction is used.

## Reproducibility and priority

The three candidate deductions are [counts](counts.md) at `b92657a4b6147bbcee4cfbf11e228b07f680a345`, [diagrams](diagrams.md) at `6527f80100f7308fd40ec3933f33b8b91f21dba1` and [shards](shards.md) at `e726359b010586a4fccb6826d765b649c796003d`. Each names its inputs and formal boundary. The verified floor and prior flag bound are earlier work. No independent verdict on these new deductions is claimed.

* The price arguments, source comparisons, shifts, conormal geometry and corrections here are hand checks. Published structure theorems are external inputs, not newly verified theorems. The corrected counts are independent of the categorical complexity proof.
* [Prism.lean](Prism.lean), [Diagrams.lean](Diagrams.lean) and [Shards.lean](Shards.lean) check 11 statements on multiplicities, finite maps and elementary cover implications with Lean 4.19.0. Each file prints axioms. No theorem about a toric equivalence or general extension complexity has been formalized here.
* [checks.py](checks.py) tests only the numerical controls described in [counts](counts.md#checks-comparisons-and-limits). The [sprint controls](../../../../controls.py) passed 2,166 planar and 1,125 interval and hidden-cube comparisons, as well as the direction counts through seven bits. Separately, the following sign test gave source and image counts $`(5,5),(9,27),(13,156),(17,935)`$ for $`m=1,2,3,4`$. The last column is the printed image expression.

```python
from itertools import combinations
from math import comb

def one_side(n, d):
    def sign_set(roots):
        return {sum(i > x for i in roots) % 2 for x in range(n) if x not in roots}
    return sum(len(sign_set(s)) == 1 for s in combinations(range(n), d))

for m in range(1, 5):
    n = 4*m + 1
    before, after = one_side(n, 4*m), one_side(n, 2*m)
    assert before == n
    assert after == comb(3*m + 1, m) + comb(3*m, m - 1)
    print(m, before, after, comb(3*m + 1, m) + comb(4*m, m - 1))
```

I compared the published [search record](../../../../SEARCH.md) with the program and history indexes using toric convolution, virtual extension complexity, flag vectors, weak chains, order ideals, poset homomorphisms and shard covers. The lexical and semantic searches included a locally flagged stale historical shard. I checked published files at the revisions above. The offline academic graph reported arXiv 316 with changes through 29 December 2026, S2AG CS through 10 November 2026 with citing years from 2020, and Crossref links from July 2026. Both citation directions were checked for the named preprints and available journal identifiers, including the polygon, prism, fan, sheaf and image papers. The CS index lacked usable links for several pure mathematics papers. The live comparison used the named primary editions and looked for revisions and corrections. Published and preprint texts were not exhaustively collated. Priority remains open.

**Decision boundary.** The negative tests settle the specified costs, so this decision can close before route review. To reopen it, require an explicit bound in original inequalities that remains sensitive to which cones and incidences one pair realizes together. The separate union axiom would have to fail or be weakened. The cited operations and the counts audited here do not yield such a distinction, an improvement above the floor, a separately reviewed new consequence or an exclusion of all polynomials.
