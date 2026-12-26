# Signed laws with small errors on entire rows

Call a row the comparisons incident to a vertex. For a set $A$ let $`\lambda_A`$ be the marginal of a signed law on the union of these rows. A pattern is bad if the observed edges contain a directed triangle. Put

```math
e_j(\lambda)=\max_{|A|\le j}
\sum_{\text{bad patterns }z}|\lambda_A(z)|.
```

The absolute values are **after** taking the marginal. For nonnegative laws this is the probability of seeing a cycle in the worst such observation. In a tournament the observations on whole rows that show no triangle are exactly the observations extendible to a transitive order. Indeed the marked vertices have a total order and every other label must lie in one of its gaps. An inconsistent placement would already exhibit a triangle.

**Lemma.** Fix integers $`1\le j\le J`$ and a real $`\delta\gt 0`$. There exists $`0\lt \alpha_j\lt 1`$, independent of the precision requested below, such that for every $`P\gt 0`$ and all sufficiently large $m$ there is a relabeling-invariant signed law $`\lambda`$ on $m$ vertices with

```math
\lambda(1)=1,\qquad \|\lambda\|_1\le1+\delta,\qquad
e_j(\lambda)\le m^{-P}. \qquad (7)
```

Every tournament in its support has at least $`m^{\alpha_j}`$ common dominators of **every** set of at most $J$ vertices. In particular it has no winner. All orders of magnitude allow dependence on the fixed parameters. Uniformity in growing $j$ is not needed.

## Starting law and scales

For $`j=1`$ no triangle can be observed on a single row. In a uniform random tournament the number of common dominators of any fixed $t$ vertices has distribution $`\mathrm{Bin}(m-t,2^{-t})`$. For $`t\le J`$ this exceeds $`\sqrt m`$ simultaneously with high probability, by [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound. Use a uniform relabeling of one such tournament. This also supplies a fixed good replacement later.

For the induction from $`j-1`$ to $j$ choose an integer $`l\ge2`$ so large that $`(l+1)/(l-1)\lt 1+\delta`$. Choose $`0\lt \eta\lt 1`$ so small that, with $`C=(1+\eta)^2`$,

```math
\frac{l C+C^l}{l-1}\le1+\delta.
```

Apply the induction hypothesis with parameters $`j-1,J,\eta`$ and denote its exponent by $`\alpha`$. Set

```math
\beta_l=1/2,\qquad
\beta_{i-1}=\alpha\beta_i/24\quad (2\le i\le l),\qquad
M_i=\lceil m^{\beta_i}\rceil,\qquad
\alpha_j=\alpha\beta_1/2 .
```

These choices precede $P$. Take $H$ with $`\beta_1 H\gt P+2`$. For each $`M_i`$ choose an independent copy of the previous-level **law** on that many vertices with precision exponent $H$. All such signed products mean finite iterated sums. Take mutually independent endpoints $`s_i`$ with the [signed interpolation laws (4)](sampling.md#signed-sizes) at $`Q=M_i`$, norm at most $`1+\eta`$ and common moment order from (5) for $`H,\alpha`$. Put $`s_0=0`$. Uniformly over their supports for large $m$,

```math
\rho M_i\le s_i\le M_i/2,\qquad
s_{i-1}\le M_i^{\alpha/12},\qquad
s_i-s_{i-1}\ge \rho M_i/2 .
```

Here $`\rho\gt 0`$ is fixed once $`H,\eta`$ are fixed. All sample lengths and endpoint positions are integers.

## One component at a time and all together

In each construction orient cross comparisons from earlier components to later ones and use an ordered transitive tail up to position $m$. Apply a final independent uniform relabeling.

* In $`\lambda^{(i)}`$, use a single initial component of length $`s_i`$. Sample its vertices without replacement from the tournament at scale $`M_i`$ and take the induced tournament.
* In $`\lambda^{(*)}`$, use $l$ consecutive components. Component $i$ uses the positions $`s_{i-1}+1,\ldots,s_i`$, sampling $`s_i-s_{i-1}`$ vertices of its scale-$`M_i`$ tournament without replacement. Conditional on endpoints the tournaments and samples at different scales are independent.

Each law has total mass one. Define

```math
\lambda'=\frac{\sum_{i=1}^l\lambda^{(i)}-\lambda^{(*)}}{l-1}. \qquad (8)
```

Its total mass is one, and its absolute mass is at most $`(lC+C^l)/(l-1)`$. Conditional wording here and below means fixing the indicated indices in a finite signed sum and then integrating against the specified weights. There is no conditioning on a signed event of possibly zero mass.

## Cancellation on the rows

Fix up to $j$ labels. In any construction, a visible triangle must lie wholly in one component and must contain at least two marked labels, since the tail is transitive and cuts point forward.

First consider placements with at most $`j-1`$ marks in each component. Fix the endpoints, the allocation of names, and the sampling injections. A component with $`a\le j-1`$ marks supplies the projection of $a$ full rows of its previous-level law onto the sampled labels. Any bad outcome in the projection was already bad in the full observation. Its restricted marginal therefore has norm at most $`M_i^{-H}`$ by induction and the triangle inequality. The other independent factors have norm at most $`1+\eta`$ each. Cross edges are prescribed. Sum over the possible bad component and integrate the assignments of labels and endpoints. The absolute sum on bad patterns from all such placements is $`O(m^{-\beta_1 H})`$. This argument also covers any observation hitting the transitive tail. No small error is required for the probability of a particular rank in that tail.

Only placements with exactly $j$ marks **all inside the same component** remain. For component $i$ compare its contribution in $`\lambda^{(i)}`$ with its contribution in $`\lambda^{(*)}`$. Use the same law for the endpoint $`s_i`$ and for the original tournament at scale $`M_i`$. Fix their values for this comparison. All other tournament laws have total mass one and do not affect any of these rows. The earlier components together contribute exactly $`s_{i-1}`$ common dominators. All $`m-s_i`$ later vertices lose to every mark. The uniform labeling makes the comparison precisely [the two subprobabilities in (5)](sampling.md#conditional-comparison), including the chances of landing in component $i$. The previous endpoint is independent of $`s_i`$ and the scale-$`M_i`$ tournament. It obeys the moment prescription and the size bound in (5). For $`i=1`$ the two contributions agree exactly. For the others (5) bounds their entire marginal difference in norm by $`O(M_i^{-H})`$, still valid after integrating the fixed factors of bounded norm. The minus sign in (8) cancels these terms to the required precision. Summing over $i$ proves $`e_j(\lambda')=O(m^{-\beta_1 H})`$.

## Maintaining common dominators

For each term of (8) it suffices that the first sampled component have at least $`m^{\alpha_j}`$ common dominators for every one of its subsets of at most $J$ vertices. They then also dominate any additional marked vertices outside it. If there are no marks in that component every vertex there is available.

In a fixed original tournament at this first scale $`M_i`$, a given set of at most $J$ names has at least $`M_i^\alpha`$ common dominators. A sample of size at least $`\rho M_i/2`$ retains in expectation at least a $`\rho/2`$ fraction of those dominators. Apply the same [hypergeometric estimate](https://arxiv.org/pdf/1309.4029#page=2) as in (5), using the number of dominators as the number of draws. The probability of retaining less than a $`\rho/4`$ fraction is at most $`2\exp(-\Omega_\rho(M_i^\alpha))`$. This bound holds before requiring the given names to be retained. Union bound over all the original subsets, of which there are only $`O_J(M_i^J)`$. The retained number suffices for large $m$ by the choice of $`\alpha_j`$.

Consequently the absolute mass in (8) on bad tournaments for this domination condition is smaller than every inverse power of $m$. This uses the norm bounds on the signed factors **before** cancellation. Replace each such atom by its same signed weight on a uniformly relabeled fixed good tournament. This linear redistribution preserves total mass, cannot increase norm, and changes every marginal in norm by at most twice the discarded absolute mass. Since $`\beta_1 H\gt P+2`$, the resulting $`\lambda`$ satisfies (7). This closes the induction.

For support bounds one cannot discard even polynomially tiny errors by multiplying by an unknown coefficient. The remaining step is to obtain exact vanishing on a smaller, still arbitrary, number of rows.
