# One more sum raises the positive cost on a fixed sparse display

**Author candidate for third and locality.** On the mixed host keep one flag per matching row, a fixed matching of designated row pairs, the label bits and two products per bit. All underlying row choices remain feasible. With $n=t+m$, $t,m\ge2$, put $N=4\lceil n(n-3)/4\rceil$ and $s=9N/2$. The [mask](mask.md) has $9N$ independent coordinates. Its whole two-port hull has a $20N$-inequality ordinary lift. Append only $`U=\sum_{b=1}^N x_b y_{b3}`$, where $`y_{b3}`$ records the third port exiting to its own label. The enlarged hull $P$ has dimension $9N+1$.

For **every** pair of nonempty real polytopes $P+Q=R$, let $b$ count the inequalities of any fixed real polyhedral lift of $R$. Equations and auxiliary variables are free. Write $K=tm$ and $\varphi=(1+\sqrt5)/2$. Two bounds hold simultaneously.

```math
 (m!)^t\le\min\left\{\binom b{\lfloor b/2\rfloor},
                        2\varphi^{b+1}\binom bK\right\}.
```

The first already gives the requested order. The second gives $`b\ge(1/(4\log_2\varphi)-o(1))n^2\log_2 n`$ for a balanced split. The leading constant is about $0.3601$. There is no restriction on $Q$ or the choice of common summand. Any fixed affine recoding supplying the target allows the same lower bound by composition. The price is on the positive side. A lower bound on the negative side alone would fail for $`Q=\{0\}`$.

## What the mask preserves

* **Control before adding the sum.** The [path partition](mask.md#why-the-old-display-has-a-linear-ordinary-lift) gives exact joint tables along trees. Separately, one simple bipartite graph with $32N$ vertices and $39N$ edges gives one perfect matching per displayed generator. The path evaluation uses at most $9N$ binary maxima. The [fiber count](mask.md#exact-fibers-without-prices) restores every erased matching and exit choice, including at zero price. No odd-set inequality budget is hidden in the ordinary lift.
* **Witness after adding the sum.** The [primary price](count.md#exposure-and-every-erased-coordinate) counts observed rows and penalizes bound disagreements. It exposes an affine copy of the correlation polytope. All erased entries are recovered there, with one mixed assignment per input. Pull back the supervisor's order prices with $`p=m^2+1`$. Weighting the primary price by $p+1$ gives integer magnitude at most $3(p+1)$, sum coefficient $2(p+1)$, maximum $(p+1)s+p$ and gap at least one on losing generators. Precisely $t(m+1)$ inputs win for each list. Weight $p$ admits a false tie. The mask and any one price use $O(N\log(2N))$ indexed bits. Computing $U$ from individual readings takes $N$ products or the corresponding XORs and a linear sum.
* **Why cancellation still pays.** The [exact proof](count.md#incomparable-tight-sets) averages each full tied list. Every other average loses strictly. Adding a maximizing point of $Q$ for each list keeps these strict comparisons. The lifted witnesses have incomparable tight sets. This deduction uses the actual polytope identity. A single common winning point reproduces every central value, so those values alone certify no lower bound.
* **Smaller projection and bounded error.** Keep just the $K$ cross readers, a fixed scalar from old entries, and $U$. Vary only the $K$ reader prices. In the [real test](shell.md) multiply the order prices by $6(K+1)$ and use boxes of radius $3(K+1)$ in maximum norm. Unit absolute error at centers and boundaries suffices for both bounds when one fixed positive polyhedron has affine objective dependence. The subtracted function can even be convex separately near each box. A signed affine network needs at least $`(1/4-o(1))n^2\log_2 n`$ physical binary maxima with unrestricted reuse. This last count is separate from the inequality bound.
* **Sharper positive constant.** The [region argument](regions.md) caps slacks and perturbs the right sides to index a cover. It evaluates each selected basis at the original right sides. At most $`2\varphi^{b+1}`$ affine regions suffice, with at most $b$ comparisons each. Each box forces a vertex in one region. For unit error on a polynomial **integer** box with arbitrary real lift coefficients, the same leading constant uses [RED's section lemma](../grid-faces/slices.md) at `b37d31479d0fbc27503e867c00a34bcfa20c00ab` and replaces the second binomial by $`\max_{0\le j\le K}\binom bj`$. That input awaits independent review. The real and exact bounds are independent of it.

## Where the transfer fails

The [three comparisons](raw.md#three-different-size-comparisons) depend on when the mixed equalities are imposed. The dense mixed display already costs $`\Omega(n^4)`$ inequalities by dimension. Deleting entries on the unrestricted triangular assignments **before** imposing the equalities admits $70N$ inequalities even after appending the sum. Different positions of a bit row can vary independently.

A [fixed affine replacement](raw.md#a-replacement-for-a-pair-entry) of just the pair entries agrees on the entire mixed face and restores the lower bound before restriction. The old side uses $39N$ inequalities. For $T=N+s$, $B=T(2T-1)$ and total path length $\ell$, there are $`2^{B-4N-\ell}`$ raw completions per winning input at the order prices. Expanding the map costs $`\Theta(n^3)`$ path edges with an interleaved layout and $`\Theta(n^4)`$ with bit rows first. The cubic lower bound concerns this path construction only. A short physical measurement of the sum is a [separate question](../aggregate-cost/result.md) at `c312c680337d40247466c4af8a0bb7f2b7b9d88f`.

## Evidence and attribution

The [supervisor](../../reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` supplied independent prefix orders and the factorial face count. [FACE's cycle](../face-reuse/cycle.md) at `7f24f46ff716df168d93e54bf2dcaf48dfe675cb` supplies the copy layout. The [earlier aggregate test](../aggregate-ports/result.md) at `621726a747a523425510675e5e3ef6ab1d2f2e80` and its [review](../check-span/review.md) at `a208d6b6ea7b374b8d36865b1b12ebb089c6746e` concern alignment. The [individual-product review](../check-transfer/review.md) at `5b4c4a34c3cb5082261f5b9682efb0351b181f14` concerns face projections. Neither review evaluates this positive price. Here the additions are the common sparse projection and its full control, sharp price multiplier, robust tests, sharper count and unrestricted comparison.

The combinatorial argument is self-contained given the standard polyhedral results cited with the proofs. Its geometric interpretation uses [the common host](../one-host/faces.md) at `8e1ef549228e75845525898c0b52a5d73d57f770` and [the reading review](../check-host/review.md) at `bd8ae21306fee3b65393bfeaf35a3c0badacad3c`. Converting raw counts to cover classes requires the additional [class identification](../local-classes/geometry.md) at `3e41f01adc2976ee238afe5efc01905a7b016b00`.

**Prior work.** [Wainwright and Jordan, Proposition 4.1](https://www.cs.columbia.edu/~blei/fogm/2025F/readings/WainwrightJordan2008.pdf#page=78) give the tree marginal principle. [Hertrich and Loho, Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=14) give the summand face identity. [McMullen](https://doi.org/10.1112/S0025579300002850) and [Burton, Theorem 2.3](https://arxiv.org/pdf/1004.2605#page=9) supply the vertex ceiling. [Goucha, Gouveia and Silva, §2 and Corollary 2.7](https://arxiv.org/pdf/1610.09868v2#page=6) already use golden-ratio estimates for lift vertices. The additional charge here is for vertices inside a low-dimensional slice of objective space, allowing arbitrary convex subtraction.

Program and historical searches used terminology and semantic matches. The offline search covered arXiv release 316 through 2026-12-29, the 2026-11-10 S2AG computer-science citation subset with citing papers since 2020 and abstracts since 2018, and July 2026 Crossref links. Reference and citation coverage was partial. The Hertrich and Loho preprint yielded 12 incoming and 45 outgoing records in the subset, with journal DOI `10.1137/25M180130X` unresolved locally. The lookup for `1610.09868` and `10.1137/16M1105608` yielded three incoming and no outgoing records. DOI `10.1561/2200000001` had incoming coverage only and McMullen's DOI was unresolved locally. The linked primary statements were checked separately. Priority is open.

**Verification.** All five local scripts passed. These include all $500$ states per old path, four probes of $250000$ joint states each at $n=4$, $46210$ directions, $4088$ binary path patterns and $1331$ prices on a nonsimple pyramid. Each proof note gives the exact checks and limits. The [prefix script](../../reports/prefix_faces.py), [prefix lemmas](../../reports/PrefixFaces.lean) and [grid probes](../grid-faces/probes.py) were also replayed. These are author checks. The four local Lean files verify 14 supporting lemmas. Their axiom reports use subsets of `propext`, `Classical.choice` and `Quot.sound`. The end-to-end geometric, polyhedral and counting arguments remain hand proofs.

```sh
set -e
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count
for test in mask prices shell raw regions; do
  python3 -B "$d/$test.py"
done
for proof in Tight Shell Raw Regions; do
  (cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
    "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/$proof.lean")
done
```

**Next decision.** The [statement alone](statement.md) isolates the real bound for independent review. To apply it, reverse the varying prices and subtract the fixed constant $6(K+1)((p+1)s+p)$ from the objective using [the value formula](regions.md#transfer-of-the-finite-integer-test), whose identity holds for real prices throughout that range. The separate finite variant needs review of the section lemma. Neither argument decides whether a different affine reading of linear total length can restore the separation before restriction.
