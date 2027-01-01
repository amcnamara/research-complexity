# How many positive rows must one incident facet use?

**Candidate for [faces](../../../../../../OBLIGATIONS.md).** At every edge the larger rank in the question is forced at full counting scale at the counting budget. A smaller rank survives on mixed differences alone, inside the **same** paying part of the certificate. Even a common independent subset of the physical rows has to recur for exponentially many mutually excluding choices of endpoints. This is a lower bound on necessary reuse. The unrestricted lower bound for total cost remains $`\Omega(D\log D)`$.

## Claim and quantifiers

Let $`C_n`$ be the full binary moment hull of singles and pair products, $`D=n(n+1)/2`$. Use one exact real pair $`R=C_n+Q`$ for all signed real prices and all ties. Charge $a+b$ inequalities for the negative and positive lifts respectively. Equations are free, fibers may be unbounded and both lifts and the common summand can be redesigned before the test. For every target and negative vertex pair fix an arbitrary positive preimage $`z(x,q)`$ of $`x+q`$. Choices over equal sums may differ. No randomization or approximate contact is used.

Let $W$ span all four-corner differences of this table in $x$ and $q$. Add the images of the affine dependencies among target vertices at any one fixed $q$ to obtain $G$. Equivalently $G$ is the hidden kernel on the span of differences taken **within** negative slices. At a price take any positive support certificate. Charge the rank of the original inequality rows with strictly positive multipliers, restricted to the indicated space.

For each prescribed edge there are $`2^{\Omega(D\log D)}`$ actual target facets through it. The logarithmic order is sharp even among full-dimensional binary targets. Their prices expose actual positive facets too. The same labels work on relative facets near the joining price, on the **closed** edge wall. An ambient normal itself need not be nearby. For all sufficiently large $n$, on all but a vanishing fraction of the indicated labels the following bounds hold for **every** permitted extension and certificate.

| Budget, fixed constants | Rank on $G$ | Rank on $W$ |
|---|---|---|
| $`a+b\le n^p`$, $`p\gt2`$ | $`\Omega_p(D)`$ | $`\Omega_p(n/\log n)`$ |
| $`a+b\le C_1D\log D`$ | $`\Omega_{C_1}(D\log D)`$ | $`\Omega_{C_1}(n/\log n)`$ |

A bound on $b$ alone suffices in either line. Exceptions may depend on the fixed table. They can be confined to an exponentially small fraction of order arrays and an exponentially small fraction of subset labels separately. No claim is made for every facet of the body.

1. [Actual facets](facets.md), `ae2c9246d6d60307655c69bc14a2c20aab6e7327`. Six orders of any triple force equality of incident pair coefficients in a quadratic vanishing on the tight chains. A sparse set of position coordinates suffices for all triples. This turns the projected prefix count into relative facets of one face and then actual facets through the edge.
2. [Nested ranks, (4)–(7)](rows.md), `ff430f959d0ae12418dff0878c044d5e1e95c549`. Two shared bits force a single facet scale across a prefix test and a two-level slack test. A minimal positive dependence on the restricted rows that pays any target deficit must pay this entire facet up to scale. It determines the label. Inside **every** such dependence, every decomposition on the mixed space must pay uncovered disjoint entries with a large mixed dependence. This is a claim about rows within one certificate.
3. [Shared rows, (9)–(10)](sharing.md), `e0c7edf209c956fb9fe8e5d9f7e320d7a73dbca5`. After any choices of certificates and paying dependences, a fixed set of $`\Omega_p(n/\log n)`$ independent mixed rows recurs together with a disjoint set of the same order independent on the prefix space modulo the first. At counting cost the latter set can have $`\Omega_{C_1}(n)`$ rows. This holds across $`2^{\Omega(n)}`$ auxiliary marked edges, both endpoints of each losing at the tests of every other marker. Each retained edge still has $`2^{\Omega(D\log D)}`$ order choices, each requiring $`2^{\Omega(n)}`$ negative witnesses over its retained subset tests. Independence is measured on the fixed lists at each edge, before thinning.

For example, let $r$ bound the active rank on **one** freely chosen certificate and extension per label, after fixing the table. With binary logarithms the two separate implications are

```math
 \begin{aligned}
  \text{on }G:\qquad (1+r)\log(1+b)&=\Omega(D\log D),\\[0pt]
  \text{on }W:\qquad (1+r)\log(1+b)&=\Omega(n).
 \end{aligned}
```

The first follows from (6) and the second from (7), using $`B(b,r+1)\le(1+b)^{r+1}`$. Hence a uniform cap $`o(D)`$ on the first rank or $`o(n/\log n)`$ on the second excludes every polynomial. Neither cap is a premise of unrestricted cancellation.

## First failure test and decision

The [supplied binary join](../cv-edge-control/joins.md) at `e4f1c43a39c87f716c5831f360959bda307934ae` permits $`W=0`$ on a separate product table. In this case the reference slice pays everything. An **affine section** in the target coordinates would kill the slice dependencies as well and cannot do it. [The general tie estimate (8)](control.md) counts even nonfacets with a codimension allowance and no charge for specifying a negative winner. It covers arbitrary changes of chosen columns, additional common summands and redesigned lifts at their new costs.

[The sharper binary control](binary.md), `f05c409f01bfd78835ec27fcf4aaf89fe6b56524`, keeps factorially many **actual** facets through every edge, nearby codimension-two ties, and independent rows shared across incompatible markers. Yet the total cost has counting order, the mixed space can vanish, and one negative point suffices on the marked tests. This separates facet counts and the larger rank from the mixed and negative witness conclusions.

**First missing implication.** No upper bound on concurrent use of those rows prevents the required sharing under arbitrary redesign. A decisive next structural test would have to restrict the simultaneous mixed and prefix incidences at the same facets, surviving changes of the negative winners. Counting the required incidences alone cannot do so. No stronger all-large-size unrestricted cost order or independently reviewed transfer follows here.

## Prior exposure and precise comparisons

This is author work. I had written the [earlier MICRO result](../cv-micro/result.md) at `818a7b2b4290e21e407b4fead4c8ea82230b19ee` and seen related program work on chains and joint variation. No independent replication of that ticket or its review is claimed. The comparison revision is `73f31f4dfa139370a07ddc454445ca644e714b5d` for the following older evidence unless a different revision is given.

* The earlier result charged **which negative points win**, using their own lift and preimages translated by a fixed point of an edge. Arbitrary additive motion in the negative point can carry that charge. It disappears in $G$. Here a label is determined from **which target words win**, and the active inequalities all come from the positive lift.
* [The projected prefix count](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/count-prior/prior.md) and [review of the earlier face argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) already supply the counting order. Projection can conceal many independent losing directions. The six-order test forces codimension one before extension. [Weighted facets](../cv-translate/weighted.md) at `c726b73d0f77bfc00c22ff65771cd740a21dffe6` use different weights and tight layers to charge marked negative tests. [Boolean fan order](../cv-fan-order/order.md) at `ea797bce1c1bb363a442d403aa1788f7aaf92a90` allows abstract order embeddings. Our simultaneous indices must come from the given support certificates.
* [Joint features, exact comparison (1)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/joint-feature/span.md#exact-comparison) already bounds ordinary nonnegative rank by a binomial sum in the global mixed dimension, with one extra term if a row has no zero. Its error results are separate. [Paired columns](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/redesign.md) compares additive sections with low nonnegative rank on a **retained** table under its redesign hypotheses. Neither a new global cone count nor a restriction on how redesign chooses that table is claimed here. We count the labels paid by a minimal dependence inside an arbitrary active support, then restrict that same dependence again.
* [Common zero columns](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-zero-columns/result.md) already forces high loads and large independent sets, using length and free word as two target coordinates. Here the mixed coordinates vary **target and negative point**, even if equal sums have different preimages. [The sparse combination test](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-073034-variation.md) already charges active mixed variation of two-level slacks, including signed combinations and errors in its range. The distinction is the simultaneous facet, the nested support and the fixed independent indices across mutually excluding endpoint pairs.
* The [sprint comparison](../../../../LITERATURE.md) and [search](../../../../SEARCH.md) separate qualitative PL convolution from a row bound. The [apex wall check](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md) uses an integral jump for exact coverage, and [the supplier example](../../../../../exact-apex-coverage/runs/apex-dec31/reports/caps.md) depends on presentation. Here the relevant equality is the product of the full maximizing sets in the preimage of the sum face. No PL upper inclusion, integral jump or fixed supplier presentation is used to infer active rank.

## External inputs and search coverage

* The mixed estimate uses [Kaibel and Weltge, v6, proof of Theorem 1, pp. 2–3](https://arxiv.org/pdf/1307.3543v6#page=2). The [version note](https://arxiv.org/abs/1307.3543) records a correction to the [journal version](https://doi.org/10.1007/s00454-014-9655-9) concerning the definition in Lemma 2. The application is only to the disjoint pairs in a rectangle avoiding singleton intersections. The other rank inputs are finite-dimensional LP duality and elementary face and linear algebra. See [projection cones, Theorem 2.1 and Section 4](https://personal.lse.ac.uk/Zambelli/papers/surveyextended%20formulations-Feb2010.pdf#page=3).
* [Xu, Adams and Gupte, v2, Theorem 5.1 and Corollary 5.3](https://arxiv.org/pdf/2012.06394v2#page=18) give the classical symmetric chain comparison. Use the quadratic elementary symmetric polynomial on the cube and change height on binary words. [Pashkovich, v3, p. 3](https://arxiv.org/pdf/0912.3446v3#page=3) already counts factorially many prefix faces. [Castillo and Ferroni, v1, Section 3](https://arxiv.org/pdf/2608.27247v1#page=6) give actual facets on a different binary hull. The last source supplies the block in the new control. The external network size in both controls is [Ajtai, Komlós and Szemerédi](https://doi.org/10.1007/BF02579338), using the [Goemans comparison count](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4). These size inputs are unnecessary for the correlation lower bounds.
* Search on 1 January 2027 UTC included published program records, semantic and text queries, academic titles and citation links for prefix and cardinality faces, correlation, Boolean quadric and cut facets, positive projection cones, mixed variation and rectangle bounds. The offline arXiv snapshot 316 runs through 29 December 2026. The S2AG CS snapshot is dated 10 November 2026 with restrictions on citing years from 2020. Crossref is from July 2026. Checks used preprint and DOI records where available, including [Pashkovich](https://doi.org/10.1287/moor.2014.0659), [Conforti, Cornuéjols and Zambelli](https://doi.org/10.1007/s10288-010-0122-z) and [Goemans](https://doi.org/10.1007/s10107-014-0757-1). S2AG had incoming links but no useful outgoing lists for several older records, and no useful match for the recent binary paper. Public title, citation and primary text checks supplemented this. The network depth check used the publisher abstract. Edition matching, corrections and citation coverage are incomplete. **Priority remains open.**

## Verification boundary

[Rows.lean](Rows.lean) at `5be68b4f17860c5e4d44f05d322b809604839611` checks seven local lemmas with Lean 4.19.0, trust zero and warnings as errors. The reported axioms are confined to `propext`, `Classical.choice` and `Quot.sound`. The lemmas check the six equalities, common scale, facet extension given intersection and maximality, kernel and rank of a minimal positive dependence, normalized splitting at a zero, and incidence averaging. The geometric hypotheses, LP application, asymptotic substitutions, rectangle theorem and full deductions remain hand arguments.

[controls.py](controls.py) uses integer evaluations of supplied patterns and exact row operations. It checked 1,980 signed triple tests, 45,100 endpoint tests, all 32,768 row subsets for six-bit rectangles and all indicated orders of the tagged blocks in dimensions nine and eleven. With three, four and five payloads the augmented ranks before and after imposing the prefix ties were respectively $`(32,31)`$, $`(79,78)`$ and $`(156,155)`$. Without the auxiliary modes the drops were three, six and ten. With three or six subset bits the combined drop was one with the two shared bits and two with detached bits. These checks cover small instances only. The supplied sprint controls also passed.

From the checkout root, using the local mathlib build, the checks are reproducible with

```sh
S=programs/geometric-complexity/sprints/cost-of-convolution
T=$S/runs/convolution-dec31/tickets/cv-target-rows
python3 -B "$T/controls.py"
python3 -B "$S/controls.py"
node graph/github_math.cjs "$T"/*.md
node --test graph/test_markdown_math.cjs
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Rows.lean")
```

This is an author candidate awaiting independent review.
