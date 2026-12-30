# Indispensability on the interleaving tests themselves

The [fixed open regions](prices.md) include prices well away from the tests. A label might be needed only there. One can instead make the shared graph minimum for the **ambient responses at the actual finite collection of centers**, at the cost of another $`O(D\log D)`$ maxima. It matters when the additional comparisons are made.

## The statement

Use the near-equal family with $`p\ne q`$ or the distinguished-column family with $`p=q`$. The same argument works on one orientation of the near-equal square family. For each canonical order take the central price $`w^u`$ of (11) with entries of $`X`$ exactly one, or exactly three in the named column. Fix these centers before the graph. Define $`h_*`$ as the least number of physical maxima of a single homogeneous signed graph that agrees with the scalar on an ambient neighborhood of **each** $`w^u`$. The radii are free. Equivalently it must give the right values and the right directional derivatives at all these centers in every ambient direction. Indeed, for two finite piecewise linear functions, in a sufficiently small ball at a point their changes equal their directional derivatives on the increments. This follows directly by retaining strict slots and subtracting the common base values on tied slots, with a uniform ball by finiteness.

There is an all-price representation of cost at most

```math
        g+h_*+O(D\log n)=O(g),\qquad
        \log_3((q+1)^a)\le h_*\le g,                                     \qquad (14)
```

with one common subgraph of size $`h_*`$ serving **every** such relabelled family. Here $`g`$ is the unknown global minimum. The lower estimate is the directional record count in [the price argument](prices.md). The remaining claims are as follows.

* For each split separately every maximum of the common subgraph is necessary against a slot fix, deletion or affine replacement inside that subgraph. Even a simultaneous redesign of that subgraph at smaller cost must change an incident response on at least one of the specified centers of **each split**, with the interfaces held fixed.
* For any fixed replacement using just the common input, a single failing center and direction in canonical coordinates give failures after transport to all splits. Different replacements can require different centers or directions.
* Before any replacement the full function is exact on every price. Every actual open gradient on the winning faces belongs to a binary vertex with the correct attached pair coordinates. All additional winners and mixed variations on sufficiently small open boxes are preserved. This is stronger than matching a separate table of numerical values.

No claim of individual necessity in a globally minimum unrestricted graph is made. Neither $`g`$ nor $`h_*`$ is assumed to be at counting cost.

## A small test for being near a genuine center

The auxiliary task is just to recognize the arrays of an ordered histogram with separated integer levels. It requires no choice of a winning word. Use the common coordinate map $`U`$ and the first guard $`T`$ from [equation (13)](prices.md). Compute the common subgraph $`B`$, chosen to attain $`h_*`$, on $`U`$ **before** making the finer tests below. The new tests use only $`U`$ and the scale, with no edge back into $`B`$.

On $`T\gt0`$ put $`e=s/P`$ with $`P=8pq`$. The normalized price $`U/e`$ has the same scale as $`w^u`$. Choose $`\rho\in(0,1/8)`$ so small that throughout the infinity norm balls of radius $`\rho`$ about all $`w^u`$ the graph $`B`$ is exact. These balls can also be taken inside $`K_{r_-}`$ and where the original guard has $`T=s`$ in canonical coordinates. Put $`\eta=\rho/8`$. We build a nonnegative sum $`Z_1`$ of violations such that on $`T\gt0`$

```math
 Z_1\lt\eta e\ \Longrightarrow \min_u\lVert U/e-w^u\rVert_\infty\lt\rho.                    \qquad (15)
```

At each tested center, $`Z_1`$ is identically zero on an ambient neighborhood and all new comparisons are strict. A term testing that $`z`$ is close to an expected value $`v`$ is the sum of $`[\pm(z-v)-\eta e]_+`$ for both signs. Test all fixed coordinates this way against their prescribed integer multiples of $`e`$. These include the entire weight rectangle. Two types of variable coordinates remain.

In a selector row write $`u_l`$ for its positions. Let $`d_j=1`$ except that $`d_1=3`$ in the distinguished-column case, numbering that column first. Write $`b(v)=\sum_{j\le v}d_j`$ for $`0\le v\le q`$. Up to sign the variable entries in normalized units are exactly

```math
   b_l=b(u_l),\qquad d_j c_j,\qquad c_j=\#\{l:u_l\lt j\},\quad c_0=0,\quad c_{q+1}=p.                    \qquad (16)
```

Apply the following checks independently to all selector rows. All operations use signed linear maps and hinges. The normalized notation does not require dividing a signal by another signal.

1. **Integer levels.** Decode the negative selector-left prices and negative selector-right prices divided by the fixed $`d_j`$ as integer multiples of $`e`$ in the ranges $`[0,b(q)]`$ and $`[0,p]`$. For range $`[0,R]`$ process powers $`a=2^h`$ in decreasing order from the largest power at most $`R`$. On remainder $`z`$ take $`v=z-(a-1/2)e`$. The digit is $`\min(e,[4(v+e/8)]_+)`$ in units of $`e`$. Charge $`\min([v+e/4]_+,[e/4-v]_+)`$ to $`Z_1`$. Subtract $`a`$ times the digit from the remainder. At the end test the remainder against zero and charge $`[\widehat z-(R+1/2)e]_+`$ for the sum $`\widehat z`$ of the weighted digits. At an exact level every $`|v|\ge e/2`$, the digits are the usual binary digits scaled by $`e`$, and all comparisons are strict. Conversely $`Z_1\lt\eta e`$ makes every digit exactly zero or $`e`$ with strict comparisons. The resulting integer lies in range and the input differs from its reconstruction by less than $`2\eta e`$.
2. **Cumulative counts.** For the reconstructed $`e c_j`$ enforce monotonicity by including $`[e c_j-e c_{j+1}-e/2]_+`$ from $`j=0`$ through $`q`$. On the small-violation event each count difference $`c_{j+1}-c_j`$ is a nonnegative integer and the differences sum to $`p`$.
3. **One equality across all positions.** Take $`K=p+1`$. Check the identity

```math
         \sum_l eK^{b_l} =\sum_{v=0}^q K^{b(v)} e(c_{v+1}-c_v) .                      \qquad (17)
```

The check uses both positive parts of the signed difference minus $`e/2`$. Both sides are integer multiples of $`e`$ on the small-violation event. To obtain each term on the left, start at $`e`$ and for the digit of power $`a`$ add $`K^a-1`$ times the current value selected by that digit. The separated transfer (9) applies with $`s=e`$ and constant $`4`$ replaced by a number larger than $`K^{2^{1+\lfloor\log_2 R\rfloor}}`$. Thus a digit one multiplies the value by $`K^a`$, and a digit zero leaves it unchanged. The right side uses only linear combinations of reconstructed counts. The constants can be large, appropriate here for unrestricted real coefficients. No variable multiplication is assumed.

Every coefficient of a power of $`K`$ on either side after collecting terms and dividing by $`e`$ lies between zero and $`p`$. Successive reduction modulo $`K`$ and division therefore give identical coefficients. Since $`b(v)`$ is strictly increasing, this also rejects missing levels such as one and two when $`d_1=3`$. Each $`b_l`$ determines its position and all counts then agree with (16). The maximum coordinate error in normalized units is less than $`6\eta`$ since $`d_j\le3`$. This proves (15). The comparisons on integer equalities use slack $`e/2`$, so at true centers they too are strict. The total cost is $`O(D\log n)`$, with no dependence in the gate count on $`\rho`$.

## Why the whole scalar stays correct

Replace $`T`$ in (6) by

```math
                         T_*=[T-(P/\eta) Z_1]_+ .                        \qquad (18)
```

If $`T_*\gt0`$, then $`T\gt0`$ and $`T\le s`$, so (15) applies. Homogeneity implies $`B(U)=f(w)`$. At every designated center and near it, $`T_*=s`$ and the input to the exterior graph vanishes with a strict margin. Use (6) with a minimum exterior graph for this new zero set. The finite-cone estimate there applies to these new homogeneous comparison maps as well. This proves global equality, with (14) charging all tests and both graphs.

A replacement inside the common subgraph preserving the scalar near each center of one split must itself reproduce the scalar under the relabelling near each canonical center by [interior recovery](regions.md#what-is-indispensable). The original preprocessing before $`B`$ has a fixed linear word for the whole split. Hence even reading any of those earlier signals is just an affine skip on the split. The later integer tests cannot be treated as advice to a replacement. A smaller such replacement contradicts $`h_*`$. For an individual slot fix, disagreement at points approaching some center gives an incident open region of disagreement by continuity and finiteness. On that region the original comparison must strictly choose the opposite slot, since otherwise a single slot fix could not have changed the answer. The homogeneous gradients there differ. This works for both fixes, possibly in different regions. A wrong assignment of true vertices to directions is itself a failure, even if the unordered set of gradients is unchanged.

The center or region of this necessity test can depend on the comparison. It need not be where the label is chosen in a source set in (2). The added integer tests are downstream of every such choice. At test points they are strict and have no edge into $`B`$. Their number does not count towards its local minimality.

## What the extra cost pays for

For a standalone continuous signed guard positive at all canonical centers and zero outside these separated normalized neighborhoods, at least $`a\log_2(q+1)`$ binary maxima are necessary. Indeed fix any compatible binary word at each center. A fixed word defines a convex system of weak linear inequalities with a linear output. If two distinct centers have the same word, the whole segment between them has positive guard. The scale is constant on this segment. Distinct integer arrays have distance at least one, so balls of radius $`\rho\lt1/8`$ around them are disjoint. No connected segment linking two centers lies in the union. Thus the binary words are distinct. This price is for the isolating test alone. One cannot add it to the cost of the true answer in a graph with arbitrary sharing.

## Verification

[Histogram.lean](Histogram.lean) checks strict digit saturation under the violation bound in `saturation`, and uniqueness of padded base-$`K`$ digits in `sameHistogram`. [histogram.py](histogram.py) tests all 4,096 arrays with three positions and three reported counts in their integer ranges for an ordinary row, and 13,824 for a marked row. Exactly the expected 64 in each family pass. It also checks 5,376 near-boundary changes and 33,792 scaled inputs to the single-level test. These checks address the histogram calculation. They do not verify the neighborhood and minimality arguments.
