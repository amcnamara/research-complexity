# Fixed fields after signed cancellation

**SPIN · transfer · author candidate.** For the correlation support, even a signed sum of responses with arbitrary fixed finite penalties and affine single-spin fields fails on all real scores. On a bounded box the cost ranges must grow at least quadratically in the number of labels times the radius, with the normalization below. Allow the model to read some prices separately and to change all interactions based on the answers. On **every** transcript the rank of those readings must be at least $`\binom n2`$ if the remaining dependence is by single-spin fields. There is no charge here for the number of such fields.

See the [one-field counterexample](threshold.md) for direct face preservation and the [separate projection bound](projection.md) for a necessary cost inside **one** connected component. The rank below counts independent directions across components, so the two conclusions have different quantifiers.

## The model

Keep a finite full cube of unconstrained spins $`\sigma_j\in\{-1,1\}`$ for each response. Allow arbitrary finite costs $`c(\sigma)`$, including fixed interactions of any order. The field part has the form

```math
g(w)=\max_\sigma \left[\sum_j \sigma_j(u_j\cdot w)-c(\sigma)\right].
```

Use one signed affine combination $`f(w)=\ell(w)+\sum_i\alpha_i g_i(w)`$, with arbitrary real coefficients and affine $`\ell`$. Binary zero-one fields give the same model after an affine correction. The costs include bias fields. All responses see the same input. Identical responses can be collected first. There are no random choices, timing costs or bit bounds. Within a fixed model, the finite number of responses, spins and linear maps can be arbitrarily large. The model only charges the stated resources. Taking an additional nonlinear function of their answers is outside this test.

## Six bounded prices

Write $`\Delta_i=\max c_i-\min c_i`$ and $`\Lambda=\sum_i|\alpha_i|\Delta_i`$. This normalization accounts for output scaling. Fixed biases with large variation count too. Removing the costs gives the response $`\sum_j |u_j\cdot w|`$, which is even. The deviation of the original response from this lies between $`-\max c_i`$ and $`-\min c_i`$ for every $w$. Thus $`f(w)-f(-w)`$ differs from the linear form $`\ell(w)-\ell(-w)`$ by at most $`\Lambda`$.

If $f$ approximates $`h=h_{C_n}`$ within $E$ on the real box of maximum norm $R$, then $`H(w)=h(w)-h(-w)`$ differs from that same linear form by at most $`\Lambda+2E`$. Choose two disjoint blocks of $`k=\lfloor n/2\rfloor`$ labels. Let $`a,b`$ count the selected bits on those blocks. Take prices $`u,v`$ whose scores on the generators are $`a^2/2`$ and $`-ab`$. These use half on the first block's singles, one on its internal pairs and minus one on cross pairs. The prices $`u,v,u+v`$ have maximum norm at most one. The extrema of $`a^2/2-ab`$ are $`\pm k^2/2`$, attained at $`(k,0)`$ and $`(k,k)`$ by completing the square. Therefore

```math
H(u)=k^2/2,\qquad H(v)=-k^2,\qquad H(u+v)=0 .
```

Use both signs of the three prices multiplied by $R$. The linear form cancels and the three deviations must cover $`Rk^2/2`$. Consequently

```math
\Lambda+2E\ \ge\ R\lfloor n/2\rfloor^2/6 .
\qquad (1)
```

The same test works on integer prices at even integral radius. For Ising energies written as a sum of fixed signs times coefficients, each cost range is at most twice the sum of the absolute coefficients. Thus (1) charges energy scale. It gives no inequality count. On all real scores even a huge fixed scale fails for $`n\ge2`$. For the old and new sparse displays the projection onto one bit, its own first flag and their product gives $`C_2`$ already. The same three directions with $`k=1`$ suffice there. A cheap matching representation of the old display is fully consistent with this failure of field-only responses.

## Allow adaptive access to prices

Let $P$ be any full-dimensional polytope in $d$ coordinates with $V$ vertices. A deterministic procedure may read exact affine functions of $w$, each chosen using all earlier replies. It must terminate on every real price. After that transcript it may choose **all** data of the previous model arbitrarily, even the number of spins, interactions, coefficients, offsets and output weights. The only further direct access to $w$ is through the affine term and the single-spin fields, with no feedback from their evaluations. Suppose the output has a fixed finite absolute error bound on all real prices.

**Claim.** On every realized transcript the rank $r$ of the linear parts of the readings satisfies

```math
r\ge d-\lfloor\log_2 V\rfloor .
\qquad (2)
```

Fix a realizing price $`w_0`$. Let $S$ be the common kernel of its readings, of dimension $`d-r`$. Every $`w_0+z`$ with $`z\in S`$ induces that same transcript by induction, including termination. For $`z\in S`$ take $`w=w_0+tz`$ and divide by $t$ as $t$ tends to positive infinity. At a fixed transcript all cost ranges, offsets and errors divided by $t$ vanish. The limit of a finite maximum of affine functions is its maximum slope after division. We obtain

```math
h_P(z)=\ell_{\rm lin}(z)+\sum_{i,j}\alpha_i |u_{ij}\cdot z|
\qquad (z\in S).
```

This is the support of the orthogonal projection of $P$ onto $S$. Delete zero forms and collect proportional forms on $S$, accounting for their absolute scales. Every surviving coefficient is positive. Indeed at a point of its kernel avoiding the other kernels, a small transverse symmetric second difference isolates just this coefficient times a positive number. Convexity forces nonnegativity. A finite union of proper linear subspaces cannot cover the kernel over the reals, and in one dimension only one group remains. Dimension zero needs no test.

The projection is thus a translate of a sum of segments, a zonotope. Its generators span $S$ by full dimension. Choose a basis among them. Every assignment of strict signs on that basis can be realized by a normal avoiding all the other generator hyperplanes. The resulting maximizing vertices are distinct. Changing any chosen sign loses strictly for the old normal on that segment and cannot improve on another segment. Thus there are at least $`2^{d-r}`$ vertices. Projection cannot create more than $V$, proving (2).

For $`C_n`$ the origin, singletons and pairs certify full dimension $`D=n(n+1)/2`$, and the $`2^n`$ binary generators are distinct vertices. Hence $`r\ge D-n`$. This is sharp for the dimension of a possible zonotope projection alone, since the singles project to an $n$-cube. At equality every generator projects to a different vertex and the image is a parallelotope. Indeed any further nonparallel generator hyperplane would split one open basis sign chamber, creating another vertex. No assertion of efficient evaluation follows.

For the enlarged [sparse mask](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/mask.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`, there are $N$ bits, $`3N/2`$ free spare flags and $`3N/2`$ independent five-state links. The remaining coordinates, including the aggregate, are determined. The retained binary coordinates make each record extreme. With the cited dimension $`9N+1`$, (2) gives

```math
r\ge 9N+1-\left\lfloor 5N/2+(3N/2)\log_2 5\right\rfloor .
```

The old display loses one from this estimate. The rank estimate concerns this spin model. It leaves the cost of appending the sum in a lift open.

**Specialization to changing interactions.** For nonadaptive affine pricing of arbitrary additional spin monomials, use as readings all price rows on monomials of degree at least two across all responses. After reading a basis, their coefficients are fixed and can be incorporated into the costs. Thus on $`C_n`$ these rows together must span at least $`\binom n2`$ directions, even under arbitrary linear price mixing and reuse. For pair couplings this lower-bounds the number of independently priced edges. It does not bound the number of ordinary binary maxima in an implementation or the size of a lift. With arbitrary adaptive queries (2) charges rank, even if one reply is reused on many edges.

## Scope and comparisons

The signed sum can include a common addition on both sides or a completely redesigned collection satisfying the model. The single-price choice of states never enters the proof. The [direct criterion](threshold.md#what-the-field-observes) implies the obstruction for all exposed faces of a single response when the observed vectors are the score coefficients. For a difference of values there is no canonical difference of winner sets. An external decoder of spin configurations could ask a different question.

The zonotope observation is standard. Compare [Valerdi, v6, 22 September 2026, p. 3](https://arxiv.org/pdf/2402.15315v6#page=3) on depth-one polytopes. The proof above handles signed coefficients on the restricted price space directly. The [earlier two-batch review](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/review.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` concerns incremental rank, shallow ordinary comparison layers and a worst execution. Here queries may be arbitrarily adaptive, but all residual dependence is through a signed sum of fields without feedback. The new proposed deductions are the finite energy-scale test and the every-transcript bound under this restriction. Neither implies the general program's scalar or lift targets.

[sweep.py](sweep.py) verifies the block extrema through $`k=40`$. The scalar limiting argument appears in [Fields.lean](Fields.lean) under the two bounded-deviation hypotheses. The six-direction and rank proofs are hand arguments. No independent review or priority claim.
