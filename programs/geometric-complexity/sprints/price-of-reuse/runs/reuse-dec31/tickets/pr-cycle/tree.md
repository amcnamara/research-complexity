# The price of all cycles on a Hamming tree

**CYCLE · author theorem on the [ENERGY stress](../pr-energy/register.md).** A single collection of legal register switches separates the optimized energy, the test using every pair constraint on one atom, and the test using all its cycles. All three prices on the collection are below the [sprint benchmark](../../../../SPRINT.md). The calculation also shows exactly why adding the separate stage prices can fail on one path.

Write $`E(A)`$ for the reciprocal of the minimum energy in (2) and $`P(A)`$ for (3). For $`P_2(A)`$ replace the attainable diagonal shares of one product in (3) by all vectors $`0\le s_i\le1`$ satisfying $`s_i s_j\le K_{ij}`$. This larger set of challenges gives $`P_2\le P`$. The [cycle criterion](cycles.md) identifies the additional restrictions. Use the ordinary $d$ data bits and $`t=\Theta(d/\log d)`$ stages.

| Compatible sample on one pair | $`E(A)`$ | $`P_2(A)`$ | $`P(A)`$ |
|---|---|---|---|
| Whole tree, far switches | $`\Theta(t)`$ | $`\Theta(t\sqrt{d/\log t})`$ | $`\Theta(t\sqrt d)`$ |
| One path of prefixes, far switches | $`\Theta(t)`$ | $`\Theta(t)`$ | $`\Theta(t)`$ |
| Same path, both sibling masks different from the path mask | $`\Theta(1)`$ | $`\Theta(\sqrt d)`$ | $`\Theta(\sqrt d)`$ |

Use the all-full path in the last two lines. The tree pools overlapping comparisons with their whole columns. No sum of disjoint-interval lower bounds or independent subproblem costs occurs. The second and third rows concern restrictions of the first. The [earlier all-pairs-compatible examples](switches.md#4-long-cycles-still-matter-inside-this-ceiling) concern a different addition. In the first row some pairs are incompatible. Its growing gap $`P/P_2`$ measures what is lost by imposing only the two-cycles, even after optimizing all weights on these comparisons.

## 1. The common paid experiment

Use [the product witnesses](payers.md) at `3bc026cf48c6c5f91a76b0115b8f59da670267d6` on any initial pair of real lifts, for one ordinary layout. Then use the high-bit segments and optional couplings of [ENERGY](../pr-energy/register.md) at `72e4b560cd85d5e006c5542876050c73a12a83a1`, with the guard from [REGISTER](../pr-register/crosses.md) at `0118ce689ba69a5a81c6c5ac2207be2afb92bfd4`. For the highest register weight $`B=2^{r-1}`$, $`T=512`$, $`R_0=Td`$ and $`J=R_0^2`$, add on each side for all ordered distinct physical bit positions $i,k$ the segments

```math
        [0,M(E_{ik}+E_k/B)],\qquad [0,\tau(E_i-JE_k)] .
```

Take $`M\ge1`$ at least the width of the preceding negative body in any elementary payload reading and strictly larger than every coordinate width of the preceding positive body. Take $`\tau\gt0`$ so small that all guards together have width at most $M$ in each such reading. This adds $`8n(n-1)`$ inequalities in total after (12), preserving the support difference at every real objective. The initial pair is arbitrary, with affine projections, free equations, unbounded fibers and any coefficients. The combined increase is $`O(n^2)`$. A hypothetical $`O(D\log D)`$ sequence stays within $`n^3`$ eventually. We do not assume the existence of that sequence or preservation of an exact finite cap.

Fix one tree of cumulative prices implementing the prescribed successive minima. Extend each old product witness by the same minimizing added coordinates on both sides at its leaf. The positive unit payers survive on all disjoint cells. Distinct leaves can still be kept separate. At a data position $i$ and highest bit $k$ of a stage, the segment $`E_{ik}+E_k/B`$ takes parameter $M$ exactly when the mask contains $i$. If absent, the reverse ordered segment $`E_{ik}+E_i/B`$ has only nonnegative elementary readings on this leaf, so choose its parameter zero. If present, its parameter is nonnegative. The two terms therefore distinguish membership by at least $M$ in that pair coordinate. No guard or other new segment affects it. This also separates translated words on different leaves. Keep all lifted preimages fixed across all prices.

At each prefix of length $`h-1`$, order masks by decreasing cardinality, with one tie order. This is allowed since the physical unit payer from (14) has multiplier one throughout its list. Include every start $X$ before every end $Y$ at Hamming distance $`\ell=H(X,Y)\ge d/4`$, and every continuation of $Y$. Take the first payload at both endpoints, empty data at the start and a singleton from $`X\setminus Y`$ at the end. This difference is nonempty by the order. Use the stipulated register counts. These are genuine demand-one switches with one common set of terminal points. This full sample is for the diagonal tests only. One column can recur many times. Such occurrences still see every row. After arbitrary lift replacement the geometric bounds below continue to hold for admissible comparisons, but the particular same-payer family is guaranteed here on the product presentation.

## 2. The needed cross estimates

Row $e$ has stage $h$, starting prefix $`\nu`$ of length $`h-1`$ and mask $`X_e`$. Column $f$ has a complete leaf $`L_f`$. Put $`Y_e=L_{e,h}`$ and $`\ell_e=H(X_e,Y_e)`$. Let $`c_e`$ be the sum of current payload coefficients and $`s_e=MBc_e/4`$ in this section and below. For any switch substeps on this fixed tree,

```math
 \begin{aligned}
 A_{ef}&\ge s_e H(X_e,L_{f,h}),\\[0pt]
 L_f\text{ extends }\nu\quad&\Longrightarrow\quad
 A_{ef}\le T s_e H(X_e,L_{f,h}),\\[0pt]
 L_{f,g}\ne\nu_g,\quad g\lt h\quad&\Longrightarrow\quad
 A_{ef}\ge s_e J^{h-g}.
 \end{aligned}                                                        \qquad (16)
```

For the first bound, the high-bit segment for data bit $i$ evaluates at $`F_j,G`$ to $`(B-1)/2-Bp,B-2Bp`$ respectively, $`p=\mathbf1_{\{i\in X_e\}}`$. Other stages vanish. A different bit costs at least $`s_e`$. The upper bound extends ENERGY's diagonal estimate to any column with the common prefix. If masks agree the column wins. Otherwise put $`l=H(X_e,L_{f,h})`$. Compare the column and a start optimizer on their common preceding face. The end minimizes its first reading there. Each start payload difference is at most the width in that reading minus the end's first reading. As in [the width calculation](../pr-energy/register.md#diagonal-cost-and-the-optimal-weights), the difference of forms has coefficient one-norm at most $`14Bl`$ by factoring the difference of the quadratic parts. Width on the high-bit segments is at most $8M$ times that norm since $`n\le8B`$ eventually. Old and guard widths together contribute at most $`4M`$. Summing with current coefficients gives at most $`128MB c_e l`$. This argument does not require the crossed column to carry a particular payer.

For the last bound write $`W_g=C_g+4G_g`$ in row $e$ with $`C_g,G_g`$ the coefficients summed over payloads and the closure coefficient at stage $g$. Thus $`W_h=c_e`$. For each adjacent pair of stages through $h$, use the guard from their weight-two bits in that order. Its coefficient is strictly positive when first tested and must stay strictly positive. A zero would admit a minimizing lift of the sum with a changed earlier endpoint, violating successive minimization. At row $e$ this gives $`W_j\gt J W_{j+1}`$. Chain the inequalities. A mismatch at $g$ costs at least $`MB W_g/4`$ on the corresponding high-bit segment.

## 3. Combining all products on one path

A one-stage group, even with many prefixes, has $`P\le O(\sqrt d)`$. For clarity, here is a parallel version of ENERGY's signed projection argument. Choose independent uniform signs on the data bits, put $`\phi(X)=\sum_{i\in X}\sigma_i`$, and choose $z$ uniformly on $`[-8\sqrt d,8\sqrt d]`$. The product

```math
     U_{ef}=2s_e\sqrt{(\phi(X_e)-z)_+}\sqrt{(z-\phi(Y_f))_+}
```

is dominated by (16) by the arithmetic-geometric mean inequality and the Lipschitz bound on $`\phi`$. For $`\Delta=\phi(X)-\phi(Y)`$ with $`l=H(X,Y)`$, $`\mathbb E\Delta_+^2=l/2`$ and $`\mathbb E\Delta^4=3l^2-2l`$ by independence. Either endpoint leaving the interval has probability at most $`1/32`$ in total. Cauchy leaves at least $`l/8`$ of the positive second moment inside. On the retained event, integrating the product over the middle half of any positive gap gives at least $`s_e\Delta_+^2/4`$ before division by the interval length. The expected diagonal share is thus $`\Omega(1/\sqrt d)`$. Average (3). Summing the resulting bounds on weights over stages by zero extension gives the full-tree upper $`O(t\sqrt d)`$.

Now restrict to siblings of one fixed path, excluding comparisons with either mask equal to that path's mask at the given stage. On this subpool

```math
           P(A)=\max_h P(A^{(h)}),                                    \qquad (17)
```

where $`A^{(h)}`$ is the stage subtable, and an empty subtable has value zero. In fact any independent choice of dominated products on the stage subtables extends to one product preserving every selected diagonal. Normalize each nonzero product to maximum column factor one, taking both factors zero for a zero product. Every row factor is at most $`R_0s_e`$ by (16) at that maximizing column. Multiply the row factors at stage $h$ by $`R_0^h`$ and its column factors by $`R_0^{-h}`$. Forward to a later stage the product is at most $`s_e`$, allowed by the forward mismatch. Backward across $j$ stages it is at most $`R_0^{j+1}s_e\le J^j s_e`$, allowed by the reverse mismatch. Within stages it is unchanged.

For feasible weights take the maximum weighted share of one product separately at each stage. The sum of these maxima is at most one by the extension just proved. Maxima exist by compactness of the dominated rank-at-most-one matrices. If a maximum is zero the corresponding weights vanish by singleton products. Otherwise divide the stage weights by that maximum to obtain feasible weights on the stage. This proves the upper half of (17), and zero-extending weights proves the lower half. In particular if all $`K_{ef}\ge\kappa\gt0`$ on this subpool then $`P=O_\kappa(1)`$. Within each stage (16) gives metric pair ratios at least $`\kappa/T^2`$. The [metric cycle bound](cycles.md#4-a-limit-on-dense-metric-tables) then supplies a constant-share product on the metric table, losing at most $T$ on passage to $A$.

The omitted comparisons cost at most $`2Tt`$ even without disjointness. In one stage each of the two classes has one common start or one common end mask. Then $`s_e H(X_e,Y_f)`$ is itself a dominated product paying at least $`1/T`$ on every diagonal in that class. With (17) this proves $`P=O(t+\sqrt d)=O(t)`$ on a single path. The full-to-empty comparisons at the all-full prefixes have forward zeros, giving $`P_2,E\ge t`$. ENERGY's [four-edge estimate](../pr-energy/weights.md) applied within stages bounds $E$ by $`O(t)`$ on the entire tree and by a constant in a stage. Off the path at both ends, cross-stage $K$ equals one by (16), so $E$ remains bounded there too.

## 4. What one product can pay across a whole tree

The following inequality on one uniform Boolean cube is useful. Write $H$ for Hamming distance. If $`a,b\ge0`$, $`b\le1`$, and $`a(X)b(Y)\le H(X,Y)`$ for every pair, then

```math
       (\mathbb E a^2)(\mathbb E b^2)\le64d(1-\mathbb E b^2).          \qquad (18)
```

Here and in the tree argument these letters denote functions, independent of the original lift costs.

**Proof.** On the cube, $`\mathrm{Var}(f)\le\frac14\sum_i\mathbb E(f(X)-f(X^{(i)}))^2`$ with $`X^{(i)}`$ obtained by flipping bit $i$. Condition on the last bit, apply induction inside the two halves and bound the squared difference of their means by the mean squared difference. For a 1-Lipschitz function center it to $g$. This gives $`\mathbb E g^2\le d/4`$. Applying the same inequality to $`g^2`$ gives $`\mathrm{Var}(g^2)\le d\mathbb E g^2`$ by factoring the differences of squares. Hence $`\mathbb E g^4\le d^2`$.

Take nonempty sets $`\{a\ge u\},\{b\ge v\}`$ of masses $p,q$ for positive thresholds. Their distance is at least $uv$. For $f$ the distance to the first set, independent uniform $X,Y$ satisfy $`pq(uv)^4\le\mathbb E(f(X)-f(Y))^4\le16d^2`$. For any nonnegative variable $Z$ one has $`\mathbb E Z\le2\sup_s s\sqrt{\Pr(Z\ge s)}`$ by integrating the smaller of one and the squared supremum divided by $`s^2`$ for $`s\gt0`$. Applying this to both squares yields $`(\mathbb E a^2)(\mathbb E b^2)\le16d`$, sufficient when $`\mathbb E b^2\le3/4`$.

Otherwise $`p=\Pr(b\lt1/2)\le4(1-\mathbb E b^2)/3\lt1/3`$. Let $f$ be distance to $`\{b\ge1/2\}`$. Then $`a\le2f`$ and $`(\mathbb E f)^2\le p\mathbb E f^2`$. Each squared flip difference has mean at most $2p$ since one endpoint must be outside the set for a change. Thus $`(1-p)\mathbb E f^2\le dp/2`$, proving (18) in this case too.

**Applying (18).** For one dominated product $`u_e v_f`$ on the whole far sample, take the maximum column factor $`V(L)`$ among occurrences of each complete leaf $L$, zero if absent. At every prefix $`\nu`$ including leaves put $`B_\nu,m_\nu`$ equal to the maximum and the mean of $V$ over its descendant leaves, with the uniform law on all continuations. Put $`r_\nu=m_\nu/B_\nu`$, interpreted as zero for a zero denominator. At an internal node $`\nu`$ and child masks $X,Y$ define

```math
 a(X)= B_\nu\max_{e\text{ starting at }(\nu,X)}\frac{u_e}{Ts_e},
 \qquad b(Y)=B_{\nu Y}/B_\nu.
```

Use zero for empty maxima and zero denominators. Equation (16) gives the hypothesis of (18), even when the maximizing column is from a different stage. This is where every cross enters. With all expectations at one node uniform over children, put

```math
 p_\nu=\Pr(a\gt0),\qquad F_\nu=\mathbb E r_{\nu Y}^2-r_\nu^2,\qquad
 z_\nu=r_\nu\mathbb E a .
```

Since $`r_\nu=\mathbb E b(Y)r_{\nu Y}`$, Cauchy gives $`r_\nu^2\le q U`$ for $`q=\mathbb E b^2`$ and $`U=\mathbb E r_{\nu Y}^2`$. In particular $`F_\nu\ge0`$. Thus

```math
 z_\nu^2\le p_\nu r_\nu^2\mathbb E a^2
       \le64d p_\nu U(1-q)\le64d p_\nu F_\nu.                       \qquad (19)
```

Weight each internal node by $`w_\nu=2^{-d|\nu|}`$, the probability a uniform path reaches it. The $F$ terms telescope, so $`\sum_\nu w_\nu F_\nu\le1`$. Also $`\sum_\nu w_\nu p_\nu\le1`$. Indeed if the sampled child $X$ has $`a(X)\gt0`$, the zero cross forces $`b(X)=0`$. All descendant maxima in that child vanish. A path can hit such a child at most once. Cauchy in (19) now gives $`\sum_\nu w_\nu z_\nu\le8\sqrt d`$.

At each stage sample a uniform full leaf $L$ and independent uniform start $X$ at its prefix, taking share zero if the comparison is absent. At a node with $`B_\nu\gt0`$, the sampled share is at most

```math
                    \frac{4T}{d}a(X)V(L)/B_\nu
```

by $`A_{ee}\ge s_e d/4`$. For zero maximum the share vanishes. Thus the sum of expected shares over stages is at most $`32T/\sqrt d`$. The sum of probabilities of included comparisons is $`\Omega(t)`$ because independent masks have distance at least $`d/4`$ with probability tending to one, and either order is equally likely on that event. Multiplying the sampling weights by $`\sqrt d/(32T)`$ is feasible in (3), proving $`P=\Omega(t\sqrt d)`$ against **every** dominated product.

## 5. How much do pairs alone see?

**Lower certificate.** Take just the antipodal comparisons $`X\to\bar X`$ with $X$ earlier, using a fixed continuation for each. For any challenge vector in $`P_2`$, a fixed prefix's starts with shares at least $`u\gt0`$ form a set $S$ of diameter at most $`d-ud/T`$. Indeed both crossed Hamming lengths are $`d-H(X,X')`$ and (16) controls both ratios. Thus $S$ is at distance at least $`ud/T`$ from its bitwise complement. Its uniform measure is at most $`\exp(-u^2d/(2T^2))`$. To see this, distance to $S$ is 1-Lipschitz. Exposing one fair bit at a time gives conditional-mean increments equally likely to be $`\pm c`$ with $`c\le1/2`$. Their conditional exponential moments at parameter $s$ are at most $`\exp(s^2/8)`$ by the series for hyperbolic cosine. Markov's inequality at $`s=4v/d`$ bounds either tail at deviation $v$ by $`\exp(-2v^2/d)`$. Use the lower or upper tail at $`ud/(2T)`$ according to the mean, since $S$ and its complement image have equal size. The empty case needs no estimate.

On a uniform path sample its own mask as start at each stage, recording zero when it is later than its complement. At most one sampled share is positive by the forward zeros. The expected sum of shares is bounded by integrating $`\min(1,t\exp(-u^2d/(2T^2)))`$ for $`0\lt u\le1`$. This is $`O(\sqrt{\log(t+1)/d})`$ by splitting at $`2T\sqrt{\ln(t+1)/d}`$ and bounding the remaining integrand by $`\exp(-u^2d/(4T^2))`$. Total sampling mass is $`t/2`$. Rescale these weights to obtain the claimed lower bound for $`P_2`$. On one first-stage group alone the same tail integral with one stage is $`O(1/\sqrt d)`$. Excluding the full and empty masks still leaves constant sampling mass, giving the last line of the table.

**Upper certificate.** Use a random challenge vector for $`P_2`$. It need not be the diagonal of an atom. Let $a$ be the smallest even integer at least $`\sqrt{d\ln t}/2`$, and set $`L=\lceil\ln t\rceil`$. For a sum $S$ of $d$ independent uniform signs put $`p=\Pr(S\ge a)`$. We need three elementary estimates, for large $d$,

```math
 p\ge1/t,\qquad \Pr(S\ge a-2L)\le2p,\qquad
                    \Pr(S\gt5a/4)=o(p).                              \qquad (20)
```

For the first, the central mass is at least $`c/\sqrt d`$ by Chebyshev and unimodality for some absolute $`c\gt0`$. At $`a=2j`$ the mass relative to the central one is
$`\prod_{i=1}^j(d/2-i+1)/(d/2+i)\ge\exp(-4j(j+1)/d)`$, using $`\ln(1-x)\ge-2x`$ for $`0\le x\le1/2`$. This suffices since $`t=\Theta(d/\log d)`$. For the second, the $L$ extra masses below $a$ are each at most $`(1+o(1))\Pr(S=a)`$ by the same ratios since $`La/d=o(1)`$. The first $2L$ masses from $a$ upward are each at least $`(1-o(1))\Pr(S=a)`$. For the third, above $a$ each two-unit increase multiplies the point mass by at most $`\exp(-a/d)`$. Shifting the entire tail by $`\lfloor a/8\rfloor`$ such steps proves the estimate.

Independently at each stage $h$ activate it with probability $`1/(4tp)`$, and draw a signed sum $`\psi_h(X)=\sum_i\sigma_{hi}(2X_i-1)`$ with independent fair signs. Keep a comparison $e$ at $h$ if all of the following hold.

1. Its stage is active and $`a\le\psi_h(X_e)\le5a/4`$.
2. Its own end satisfies $`\psi_h(Y_e)\le3a/4`$.
3. Its entire terminal leaf satisfies $`\psi_g(L_{e,g})\le a-2L`$ at every active stage $g$.

Each far comparison is kept with probability $`\Omega(1/t)`$. Indeed (20) gives this for the first condition. Given the start score $s$ in its interval, the end score has mean $`(1-2\ell_e/d)s\le5a/8`$ and variance at most $2d$ by sampling without replacement. Explicitly the signed summands at the start have common conditional variance at most one and pair covariance minus that variance divided by $`d-1`$, since their sum is fixed. Negating the differing bits gives the bound. Chebyshev gives the second condition with probability tending to one, and it implies the third at that stage. Other stages together exclude at most $`1/2`$ by (20) and a union bound.

Give each kept comparison share $`a/(8Td)`$, all others zero. Two kept indices at one stage have both current crossed distances at least $`a/8`$ because flipping a bit changes a score by at most two. For $e$ earlier than $f$, at stages $`h\lt k`$, the forward distance at $h$ is at least $L$. If $`L_e`$ disagrees with the prefix of $f$ before $k$, the reverse costs at least $`Js_f`$, so $`K_{ef}=1`$. Otherwise the forward distance is exactly $`\ell_e`$ and the reverse distance at $k$ is at least $L$. Hence $`K_{ef}\ge L/(T^2 d)`$. All these bounds suffice for the pair constraints by (16). Every share has expectation $`\Omega(\sqrt{\log t/d}/t)`$. Averaging the defining tests proves $`P_2=O(t\sqrt{d/\log t})`$, as asserted.

## 6. Scope and checks

The random signs are a proof of a deterministic bound by averaging exact products or challenge vectors. They supply no auxiliary resources to the real lifts. Neither many prefixes nor very large reverse losses justify adding isolated lower bounds. This calculation uses a single paid pair, with the full column set maintained even when the weights restrict to a smaller sample. A product witness can be extended by zero on unused labels. No decomposition of all the losses is inferred from a diagonal cover. Even the largest value here, $`\Theta(t\sqrt d)`$, is below the unrestricted benchmark. A lower proof via (3) would still have to evade the common addition on every cheap pair or pay for a transformation to a different experiment.

[ENERGY](../pr-energy/register.md#beyond-pairs-on-these-diagonals) supplies the high-bit comparison and a parallel signed threshold bound. [REGISTER](../pr-register/crosses.md) supplies the scale enforcers. The all-prefix lower bound uses the full product across prefixes and the ratio of descendant mean to maximum. [Hrubeš, Lemma 3](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=4) gives the coordinate upper bound for ordinary nonnegative rank of Hamming distance between two binary sets. The [2026 Hamming matrix record](https://doi.org/10.5281/zenodo.24580370) concerns exact nonnegative rank of the full cube matrix according to its DataCite abstract. I could not verify the full text there. Neither exact factorization nor ordinary rank computes the diagonal prices here. See [the cycle note](cycles.md#attribution-and-checks) for the main prior theorem and search coverage. Further Hamming and underapproximation searches in the same semantic and academic indexes left priority open.

[Lean](Tree.lean) verifies the local algebra of (19) given its moment inputs, the summation given the two unit budgets, and the rescaling inequalities in (17) at a given ratio $`K=R_0^j`$. Its local conclusion uses the arithmetic-geometric mean version $`2z_\nu\le8\sqrt d(p_\nu+F_\nu)`$. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The cube, concentration, tree budgets, geometry, transfer and rate conclusions are hand arguments. [Exact replay](tree.py) checks 6,561 profiles on the three-cube, 384 small trees, 3,840 selected comparisons at 256 assignments of two sign vectors, and three illustrative binomial windows. These finite checks do not verify the asymptotics. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cycle
python3 -B "$d/tree.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Tree.lean")
node graph/github_math.cjs "$d/tree.md"
```
