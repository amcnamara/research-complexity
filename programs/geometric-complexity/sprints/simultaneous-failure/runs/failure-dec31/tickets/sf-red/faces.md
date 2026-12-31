# Counting removed inequalities after a change of both lifts

**RED · Structural test of the [net face charge](../../reports/2026-12-31-063034-startup.md) at `0d59c9391e62a2940e636c7e09af15873fcf95e4`.** The record-minimum inequality stands. A proposed converse that needs a **positive** net charge on every pair of comparable cost fails for every selector in the brief, even after choosing both lifts afresh. The same obstruction applies to arbitrary sequences of faces and projections retaining sufficiently many bits. The [cubic question](../../../../SPRINT.md) remains open.

## Claim

Write $`C=C_n`$ for the hull of singles and unordered pair products of $n$ bits, $`D=n(n+1)/2`$, and $V(n)$ for the minimum joint cost of real lifts of $Q$ and $R=C+Q$. Count physical inequalities, with equations free and arbitrary sharing, coefficients, affine outputs and fibers. Begin with **any** pair of total cost $s$. In particular $`s\ge V(n)`$ and $`s\ge D`$ by the full dimension of $R$ and the ordinary rank of its slack matrix.

There is a common padding at combined cost, including the starting pair, at most $13s$ with the following property. Keep both padded bodies, permitting arbitrary changes of presentation. Take any finite succession of common exposed faces and common linear images. Affine translations can be assigned consistently to the summands. Suppose the final target is a translate of $`C_{n-d}`$ and either condition holds along the sizes in question.

* $`4^d=o(n)`$, with arbitrary prices at every step.
* $d=o(n)$ and the single price exposing the final target preimage in the original space, pulled back from the whole succession as below, uses $o(D)$ pair coefficients. Here one uses the actual exposing price common to the three preimages.

For all sufficiently large sizes, **each final body has at least $`2^s`$ vertices**. Each lift of either body costs at least $s$. Let $t$ count the inequalities removed in a proposed net charge and let $e$ include the starting excess over $V(n)$ and all extra payments so the surviving total is at most $`V(n)+e-t`$. Then

```math
                 2s\le V(n)+e-t,\qquad t-e\le V(n)-2s\le -s . \qquad (1)
```

This includes changes paid along the way. It covers the [coupled padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) $`(Q+R,2R)`$ as an additional operation, since each side still has a positive multiple of the old common summand. Adding further common summands leaves the vertex conclusion intact. The cost of each additional operation must be included in the accounting. Deleting the padding by **changing the bodies** is outside this assertion.

For a selector row $`-(z-\sum_{i\in A}x_i)^2`$ the number of nonzero pair coefficients is at most $`\binom{|A|+1}{2}`$. Its zero face projects to $`C_{n-|A|}`$ by the projection in the supervisor's calculation. All panels of the brief, including the largest rows, meet the second test. In fact any restriction involving only $o(n)$ physical labels meets the sparsity condition. The first test permits even a dense choice of prices a priori.

## Proof

Pair off the $`\binom n2`$ quadratic coordinates arbitrarily, ignoring at most one. Denote the number of coordinate planes by $`M=\lfloor\binom n2/2\rfloor`$ and set $`h=\lceil2s/M\rceil`$ for $`n\ge3`$. The common summand is a Cartesian product with one regular $`2^h`$-gon in each plane. The external cost bound of $2h+2$ inequalities per polygon gives

```math
             s+4M(h+1)\le 9s+8M\le13s.
```

This estimates the price of the adversary solely from a starting cost. In particular a hypothetical subcubic sequence would stay subcubic. There is no premise on how the resulting bodies are actually lifted.

**Pullback.** Let $L$ be the composite linear map on differences. Pull each successive exposing form back by the maps preceding it. Earlier maximizing choices have priority. On the finite vertex sets of the original polytopes these choices equal maximization of one linear combination $w$ with successively small positive coefficients. To see this, each unequal score pair keeps the sign of its first nonzero difference for sufficiently small successive powers of a positive parameter. Use one parameter for all the finite lists. A face of an image is the image of the face for the pulled-back form. Faces commute with Minkowski sums since the deficits are nonnegative and add. Hence the final bodies contain, as **Minkowski summands**, images by $L$ of all polygon faces for $w$. Extra additions along the way preserve these terms by the same face identity.

**Few planes are touched.** In the first case the target preimage contains at least $`2^{n-d}`$ vertex words since its image has that many vertices. Its maximizing probability is at least $`2^{-d}`$ for independent uniform bits. Change bits to independent signs. Nonzero quadratic coefficients on distinct pairs stay nonzero. Use [Kwan and Sauermann, Theorem 1.1](https://arxiv.org/pdf/2312.13826v1#page=3) with absolute constant $`C_0`$ and integer $`m=\lfloor C_0^2 4^d\rfloor+1`$. Eventually $`m\le n`$. If no fixing of $m-1$ signs to any values determined the score, this atom would have mass at most $`C_0/\sqrt m\lt 2^{-d}`$. Thus some fixing makes the score constant. Every nonzero pair must meet the fixed set, since the coefficient of a pair outside it is unchanged by fixing and the sign monomials are independent as functions. At most $`n(m-1)=o(D)`$ pair coordinates are touched. The fixing need not give the winning value. In the second case we already have the required count.

**Few more planes need be discarded.** The dimension of the final target gives

```math
       D-\mathrm{rank}(L)\le D-(n-d)(n-d+1)/2\le dn=o(D).
```

Take a basis among the images of all coordinate vectors. Discard any plane with a touched coordinate or with a coordinate omitted from that basis. This loses at most the sum of the two counts, even if the kernel involves many blocks. On the remaining $`J\ge M/2`$ planes **jointly**, $L$ is injective. Each of these polygons was exposed in full. Their product image therefore has $`2^{hJ}\ge2^s`$ vertices.

A Minkowski sum has at least as many vertices as either summand. For each summand vertex use a price exposing it uniquely and avoiding the finitely many ties of the other term. The resulting sum vertex determines the chosen summand vertex since any decomposition must maximize both terms. This proves the count even in a larger ambient space. A lift with $b$ physical inequalities has at most $`2^b`$ exposed faces, by recording the rows tight throughout each face. Distinct output vertices have distinct preimage faces. This step allows unbounded fibers, as in the [independent face review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). This proves (1).

## What would escape

The test blocks a charge $`t-e\ge c d n^2`$ on **all** comparable-cost presentations of the padded bodies in these regimes, regardless of the choice of dual multipliers or of factor sharing. The implication in the [launch report](../../reports/2026-12-31-063034-startup.md) needs such a charge only for a suitably chosen presentation at record sizes. A proof confined to minimizing pairs could exclude this padding. A proof could also make a denser restriction with larger loss of labels, or account for the cost of removing common summands first. The argument supplies no control of $V(n)$ in those cases.

**Dependencies and checks.** The polygon inequality count is [Kaibel and Pashkovich, v1, 16 November 2010, Theorem 3 and the following paragraph](https://arxiv.org/pdf/1011.3597v1#page=8), crediting Ben-Tal and Nemirovski. The concentration input is [Kwan and Sauermann, v1, 21 December 2023](https://arxiv.org/pdf/2312.13826v1#page=3) ([journal](https://doi.org/10.1112/S0010437X25102789)). These are external published results, used at their statements. The earlier [count exposure](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/motion.md) at `af6431a02646610fb66bba03ae6e403016e486a1` already uses this atom argument to exclude many distinct nonzero coefficients. Here the small set of touched coordinates protects a large independent polygon product after the composite projection. The [coupled comparison](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) and the face review above were read at `7640c81f7cd1f9186b8feccc37c0f4814f85907b`. This is an author argument. Priority and independent review remain open.

[Faces.lean](Faces.lean) checks the deletion count, injectivity for independent projected columns and the arithmetic of (1) from the two vertex bounds. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound`. Pullback, the application of concentration, the geometry and the formulation counts remain hand proofs.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-red
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Faces.lean")
node graph/github_math.cjs "$t/faces.md"
```
