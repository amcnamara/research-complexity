# What survives a change of earlier outcomes?

**Signed obligation · author handback.** A single physical maximum can carry different output jumps on many adjacent faces. Conditional on its earlier outcomes its nonzero contribution can identify only one unordered correlation edge. The stronger size result here comes from fitting overlapping orders in a common face. The larger incidence estimate below counts ordered pairs of gates.

| Test | Finding and boundary |
|---|---|
| [Four historical claims](records.md) | All four replicate. A ternary record fixes the entire target face by directional differentiation. Rank-$`j`$ records admit at least $`2^j`$ compatible resolutions, even on degenerate cones. The [independent review](../check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` confirms the four claims in the historical file at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` only. |
| [Repeated use of the same labels](blocks.md) | One common proper face of $`C_n`$ has log face count at least $`\tfrac12 n^2\log_2 n-O(n^2)`$. This doubles the previous leading coefficient for positive lift inequalities, with any nonempty summand. It separately forces $`(1/2-o(1))n^2\log_2 n`$ physical maxima tied at a fixed nonzero price after zeroing biases in any all-real finite-error graph. |
| [Adjacent edges](adjacent.md) | Equation (1) charges a nonzero contribution after signed recombination. In polynomial size, almost every edge must use a gate with ancestral raw rank $`D-O(n\log n)`$. At minimum size on a simplex, reverse splitting gives a tree and a sharp order for peak reuse versus depth. One extra comparison allows the same two labels to serve $`\Theta(D^3)`$ switches on triangles of a simplex facet. The earlier separator can disappear in the scalar output. |
| [One face for many spaces](simultaneous.md) and [two lists of flags](pairs.md) | For fixed $`0\le\alpha\lt1`$ and $`0\lt\lambda\lt1`$, any polynomial-size graph needs at least $`((1-\alpha)\lambda-o(1))D\log_2 n`$ physical labels for which **each** strict side of the slot gap requires more than $`\exp(n^\alpha)`$ spaces of dimension at most $`(1-\lambda)D`$ to cover its realizable slopes. The first proof covers $`\alpha\lt1/2`$, then pairing flags gives the wider range. |
| [One execution](execution.md) | For polynomial $`G`$, on a common open cell at least $`\Omega(D)`$ independent comparisons each require $`\Omega(n/\log n)`$ outside ancestors with nonzero signed path sums, avoiding the other selected labels internally. Thus $`\Omega(D^{3/2}/\log D)`$ ordered ancestor pairs occur on the same execution. The Cauchy matrix control shows why counting these as physical maxima would fail even at minimum size. |

Here $`D=n(n+1)/2`$. Scalar statements use actual physical labels of one acyclic real graph on all scores, unrestricted depth, affine operations, fan-out, subtraction and redesign. The ray limit uses the same graph with biases zeroed and pointwise sublinear error along rays suffices. No ties are claimed in the original biased approximation. The lift result prices real inequalities of the positive term, with affine projection, unbounded fibers and free equations. Neither model pays a new copy for a repeated use of an earlier result. There is no transfer of the incidence estimate to arbitrary lifts or a class separation.

## Sources and coverage

The [replication](records.md#comparison-and-limits) gives the primary statements, prior closeouts, version pins and search limits. The permutation-height idea and face projection are prior techniques. The historical supervisor argument supplies one split. The change to overlapping blocks is setting the shared pair weights in reverse order. The signed network conversion of [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) bounds the total virtual price by four times their network size. Following the positive half of their proof gives a factor two loss against the direct count here.

The main additional input is [the one-space packing](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/two-round-faces/packing.md) at `6331afffdbd52899ec3df4bb5f01e85f8fa2f332` and its [review](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/blocks.md) at `3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3`. Simultaneously satisfying many spaces, then using the span of all tight comparisons on one open cell, avoids picking a different face for every charge. The earlier result on adaptive batches has its own depth hypotheses. This work makes no adaptive protocol claim.

Two contemporaneous controls warrant comparison. [WALL](../surviving-jumps/chain.md) at `15c3f3c93531aa2ee92120e5b962dd63618485ff` also uses normalized positive parts, full rank at minimum size and terminal choices. It forces a chain with particular unequal parallel gradient differences. The reverse splits here use **absence** of distinct parallel vertex differences. [REUSE](../path-overlap/chain.md) at `31334b76b48a81bc975402d7b1da71891239b2e1` challenges adding depths across disjoint faces. Our controls test triangular wall changes and simultaneous signed ancestor coefficients. The proofs here are independent of these controls.

All extensions in this ticket are hand arguments with the finite and Lean coverage stated in the linked files. No priority claim. As of the author checks the shared queue had added the Bach text. Coverage of arXiv `1511.08245`, `2601.01417`, `2312.13826` and the associated citation updates was still incomplete. OpenAlex refreshes for `2608.27247` and `10.1137/25M180130X` reported failures. The primary mathematical comparisons use the texts linked in the proofs, without assuming the correctness of a recent preprint in the derivation.

Run the checks from the repository root. The finite scripts use exact arithmetic and the Lean files cover specific algebraic steps. No exhaustive search in the dimension parameter was used.

```sh
T=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records
for f in "$T"/*.py; do python3 -B "$f" || exit 1; done
for f in "$T"/*.lean; do
  (
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f"
  ) || exit 1
done
node graph/github_math.cjs "$T"/*.md
```

## Decision

Keep the common-execution test for independent review. First attack the independence of the mixed readings modulo every space, then the passage from tight comparison rows to the stopped expansion (6). Counting target faces alone is exhausted in order. For an unconditional physical gain the missing implication is a bound on how often the **same outside ancestor** can occur across the selected rows under arbitrary redesign. Even if a two-layer Cauchy example is excluded by requiring binary slopes, a new proof must pay for the common ancestor after arbitrary depth and cancellation. In the notation of [the execution proof](execution.md), $`\mu=o(n/\log^2 n)`$ would suffice for a diverging gain. Bounding $`\mu`$ remains open.

As local research priorities on a five-point scale, I rate bare face counting at potential 1 and momentum 2 after the constant improvement. I rate the common-execution test at potential 4 and momentum 4 because it isolates the shared operation and survives single-space controls. The adverse example limits what can follow from pair count alone. These assessments guide the next test and measure neither correctness nor novelty.
