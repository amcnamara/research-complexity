# What a fixed scalar gradient determines

**Author bounds for signed graphs.** On a single edge wall keep one record on each distinct relatively open comparison patch, continued toward **the same endpoint**. Conditioning on all other choices, an antichain costs at least its live rank in bits. In arbitrary depth one can charge new directions once, or use the signs of all backward coefficients at once. In particular, if the largest positive or negative class has size $`G-k`$ or more on each continuation then the number of these records is at most

```math
 B(G,k)=\sum_{j=0}^{k}\binom Gj .                                      \qquad (1)
```

The class and its sign can depend on the continuation. The proof uses actual feasibility. It also gives bounds for arbitrary subsets of the list and arbitrary outside conditioning. The conclusion about correlation uses the [supervisor wall estimate](../../reports/2026-12-30-060827-wall-cost.md) at `729aa48d4576ab3ba5e43497f0b6244b46152ebc` as an author premise. None of the fiber bounds needs that premise.

## From the wall to one gradient

Take any polytope in a real price space of dimension $`D`$ with an exposed edge $`e=[v,v']`$. Use one finite acyclic graph of $`G`$ binary maxima, arbitrary signed affine operations, raw skips and fan-out. A fixed finite absolute error for its scalar support on **all** real prices suffices. Dividing its output at $`tw`$ by $`t`$ as $`t\to+\infty`$ removes every bias by induction, keeps every physical label once and gives the exact support. All records and gradients below are in this homogeneous graph. Strict comparisons at finitely many prices persist far out on the corresponding rays in the biased graph. No tie or gradient transfer back to a bounded domain is required.

Write $`W=(v-v')^\perp`$ and $`U`$ for the relatively open part of $`W`$ exposing exactly $`e`$. For each ternary record occurring on an open subset of $`U`$ choose one such point away from all formal comparison hyperplanes that fail to contain $`W`$. There are only finitely many substituted forms. A sufficiently small open half-ball on the $`v`$ side has the unique true winner $`v`$ and each comparison is strict or identically tied there. This follows in topological order since every nonzero form vanishing at the chosen point has kernel $`W`$. Keep **one** binary resolution $`\sigma`$ of this full-dimensional continuation. At a tie either bit is permitted consistently across all uses. Its formal output gradient is $`v`$ by equality on an open set. Every strict entry on the wall persists next to it.

A binary word compatible on a wall patch determines its ternary record. On substitution, the forms vanishing identically on $`W`$ give exactly its ties, and the other signs are read from the word. In particular the selected list $`\mathcal L`$ has distinct words. Furthermore if any selected word agrees with the strict signs at a rival's continuation point, it agrees at that rival's wall patch, so the two records coincide. This last implication handles even full-dimensional open ties. It uses [FAN's compatibility observation](../merged-fan/reversals.md) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa`. Counting all formal tie resolutions as different patches would lose the implication.

Normalize as in [the adjacent-edge calculation](../scalar-records/adjacent.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff`. With $`[s]_+=\max(0,s)`$ write

```math
 s_i=a_i\cdot w+\sum_{j\lt i} b_{ij}z_j,\qquad
 z_i=[s_i]_+,\qquad f=\ell\cdot w+\sum_i c_i z_i .
```

This replaces each maximum by its second slot plus one hinge. In the formal evaluation $`z_i=\sigma_i s_i`$ write

```math
 d_i=a_i+\sum_{j\lt i} b_{ij}\sigma_j d_j,\qquad
 r_i=c_i+\sum_{h\gt i}b_{hi}\delta_h,\qquad
 \delta_i=\sigma_i r_i,\qquad
 g(\sigma)=\ell+\sum_i \delta_i a_i .                                    \qquad (2)
```

Here $`d_i`$ is the gap slope and $`r_i`$ is the net coefficient of the hinge **output**, even when $`\sigma_i=0`$. A zero $`r_i`$ masks the choice in this formal continuation. Both recurrences collect signed paths before any tests. $`g`$ denotes the formal output gradient. The coefficients may change with other bits.

## Fixing an outside word

Fix a set $`I`$ of $`b`$ physical labels. Condition on all outside bits. First suppose no two members of $`I`$ are joined by a directed path. For $`i\in I`$ both $`r_i,d_i`$ are now fixed. Linear substitution of the outside choices gives

```math
 g(\sigma)=g_0+\sum_{i\in I}\sigma_i r_i d_i.
```

If the columns have rank $`q`$, there are at most $`2^{b-q}`$ words in this slice with gradient $`v`$. Fix the bits outside a column basis, then at most one real tuple on the basis solves the equation. No independence of the signs as random variables was used. If $`p,n_-`$ count the strictly positive and negative $`r_i`$ in $`I`$, actual listed records in the slice satisfy the stronger bound

```math
 \#\mathcal L_{\mathrm{slice}}\le 2^{b-\max(q,p,n_-)}.                   \qquad (3)
```

Indeed, fix the bits off one strict sign class. At most one record remains by the residual argument below. A uniform lower bound on the exponent saved in (3) can be subtracted from $`G`$ by summing over the outside words. Repeating that subtraction with a different set silently changes the conditioning.

### Rank with dependencies

For **arbitrary** $`I`$ substitute the outside choices, keeping a smaller triangular system on $`I`$ with new raw rows $`\tilde a_i`$, output row $`\tilde\ell`$ and coefficients. Its $`r_i`$ and $`d_i`$ on these labels agree with the originals by substitution. The span of each prefix of its raw rows equals the span of the corresponding $`d_i`$ on any continuation, by unit triangularity. Let $`P`$ consist of labels whose raw row increases prefix rank. Define $`L(\sigma)`$ to count the labels in $`P`$ with $`r_i(\sigma)\ne0`$. Then for the given outside word

```math
 \sum_{\sigma\ \mathrm{in\ slice},\ g(\sigma)=v} 2^{L(\sigma)}
 \ \le\ 2^b .                                                           \qquad (4)
```

This even counts formal words. Process the bits of $`I`$ from last to first. At $`i`$ the later $`\delta_h`$ and hence $`r_i`$ are known. Modulo the span of earlier rows, (2) with the substituted system determines $`\delta_i`$ uniquely at a pivot, if a solution exists. A nonzero $`r_i`$ then forces the bit. At every other step allow both bits. Give each allowed branch half of the mass at a two-choice step and the full mass at a live pivot, dropping impossible branches. Each solution receives $`2^{L(\sigma)-b}`$, proving (4). Thus one can charge all incremental ranks where live, including across comparable gates. The rank budget here is at most $`D`$.

There is a useful pointwise version. If in **one** solution all $`d_i`$ in $`I`$ are independent and all its $`r_i`$ there are nonzero, no second solution has those same outside choices. Equivalently for a rival $`\tau`$ telescope in reverse topological order,

```math
 g(\tau)-g(\sigma)=\sum_{i\in I}(\tau_i-\sigma_i) r_i(\tau)d_i(\sigma).
```

The last difference has $`r_i(\tau)=r_i(\sigma)\ne0`$. Independence rules out zero. An index set chosen afresh per word must be priced. For example if it is chosen from $`M`$ specified sets of size $`b`$, this uniqueness alone gives $`M2^{G-b}`$, capped at $`2^G`$.

## A simultaneous bound using actual prices

Compare the formal word $`\sigma`$ with the true graph at a continuation price $`w`$ belonging to **any** listed word $`\tau`$. Define the local errors

```math
 e_i(w,\sigma)=[s_i(w)]_+-\sigma_i s_i(w)\ \ge 0 .
```

These use the actual gaps at $`w`$. They vanish exactly where $`\sigma`$ is compatible, including every tie. The true minus formal hinge values $`\Delta_i`$ obey $`\Delta_i=e_i+\sigma_i\sum_{j\lt i} b_{ij}\Delta_j`$. Substituting the backward recurrence into the double sum gives

```math
 0=f(w)-g(\sigma)\cdot w=\sum_i c_i\Delta_i
   =\sum_i r_i(\sigma)e_i(w,\sigma).                                     \qquad (5)
```

Both evaluations use the same winning gradient. This is a signed form of the [triangular slack identity](../uniform-cost/cubes.md) at `fd6169e7a6b0aa6d85106f11cb18bcf1adbe6b0d`. The [execution test](../scalar-records/execution.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` concerns incoming paths to a comparison, which need supply no nonzero $`r_i`$ here.

For each $`\sigma`$ partition its labels into positive, negative and zero classes of sizes $`p_\sigma,n_\sigma,z_\sigma`$ by $`r_i(\sigma)`$. Leave the larger strict sign class free and fix the remaining

```math
 k_\sigma=z_\sigma+\min(p_\sigma,n_\sigma)=G-\max(p_\sigma,n_\sigma)
```

positions to their bits in $`\sigma`$. If $`\tau`$ agrees on the fixed positions, those errors vanish. Every remaining weight has one strict sign. Equation (5) forces every remaining error to vanish as well. Thus $`\sigma`$ is compatible at the rival price, and by wall compatibility the records are identical. This proves (3) and gives a subcube with private point $`\sigma`$ even when the sign partition depends on the word. The argument restricts verbatim to any slice by keeping outside bits fixed.

For the words with $`k_\sigma\le k`$, the indicators of these subcubes are multilinear polynomials of degree at most $`k`$, products of literals. Their values on these words form the identity matrix. The dimension of the polynomial space gives (1). This is the Aharoni–Holzman argument in [Ellis, Proposition 2](https://arxiv.org/pdf/1003.2960v1#page=4). One can keep all sizes together using the double count in [Ellis, Theorems 3 and 4](https://arxiv.org/pdf/1003.2960v1#page=6),

```math
 \sum_{\sigma\in\mathcal L}\sum_{j=0}^{G-k_\sigma}
 \frac{\binom{G-k_\sigma}{j}}{\binom{k_\sigma+j}{k_\sigma}}
 \ \le\ 2^G .                                                           \qquad (6)
```

At a binary point $`x`$ consider subcubes containing it. In a uniform random permutation of coordinates require all positions where $`x`$ and $`\sigma`$ differ to precede all its fixed positions. The sets are disjoint, giving probability $`1/\binom{k_\sigma+j}{k_\sigma}`$ at distance $`j`$. The events are mutually exclusive since each private point differs from $`x`$ at a fixed position of the other cube, giving opposite required orders on two positions. Sum over $`x`$. This proof applies to unequal sizes without a uniformity assumption.

One further bound prices changing sign classes. For any specified family $`\mathcal J`$ of coordinate sets, the number of listed words for which **some** $`J\in\mathcal J`$ leaves a single strict sign outside is at most $`\sum_{J\in\mathcal J}2^{|J|}`$. For each such word, agreement on $`J`$ alone identifies it by (5). In particular, if $`s`$ or more positions have nonzero coefficient per word and there are $`M`$ distinct ternary sign patterns of the backward coefficients, then

```math
 \log_2|\mathcal L|\le G-\lceil s/2\rceil+\log_2 M .                     \qquad (7)
```

The term $`\log_2 M`$ can matter even though the output gradient never changes. Zero coefficients and changes of sign are two different ways of evading a fixed set of forced bits.

## Consequence for one correlation wall

Take $`C_n`$ to be the hull of the singles and unordered pair products of $`n`$ bits, $`D=n(n+1)/2`$. At **each** edge, conditional on the pinned wall estimate and its face-count and section inputs, the listed records satisfy

```math
 \log_2|\mathcal L| \ge \tfrac D2\log_2 D-\tfrac D2\log_2(G/D)-O(D).
                                                                            \qquad (8)
```

No sum over edges enters. Thus even on one edge a graph of size $`O(D\log D)`$ requires some continuation with $`z_\sigma+\min(p_\sigma,n_\sigma)=\Omega(D\log D)`$. In fact all but an exponentially small fraction have this property for a sufficiently small constant depending on the size bound. For $`k/G=\alpha\le1/2`$, $`B(G,k)\le 2^{G H_2(\alpha)}`$ by weighting the binomial expansion at $`\alpha`$, where $`H_2`$ is binary entropy, tending to zero with $`\alpha`$. Compare this with (8). The argument also bounds the number of patches **admitting** a small certificate of this form, since the representative may be chosen for that purpose.

At the hypothetical size $`G=(1/2+o(1))D\log_2 D`$, for every fixed $`\epsilon\gt0`$ all but a $`2^{-\Omega_\epsilon(G)}`$ fraction obey $`\max(p_\sigma,n_\sigma)\le(1/2+\epsilon)G`$ since $`H_2(1/2-\epsilon)\lt1`$ for $`0\lt\epsilon\lt1/2`$. Few masks then require nearly balanced signs. By (7), a uniform $`s=\Omega(G)`$ live count there also requires exponentially many backward sign patterns. A uniform $`k_\sigma=o(G)`$ on one edge for every putative graph of size $`O(D\log D)`$ would force a diverging gain. We have no such restriction. All bounds are deterministic, nonuniform and count original physical comparisons, with unpriced real coefficients. No bounds on bits, lift size or solving time follow.

## Verification

[Residual.lean](Residual.lean) checks (5) from the forward and backward recurrences and the one-sign implication for an arbitrary finite sum. For the negative sign negate all weights. The only printed axioms were `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0 with trust zero. Wall compatibility, the rank arguments, counting and scaling are hand proofs. No independent verdict or priority claim.
