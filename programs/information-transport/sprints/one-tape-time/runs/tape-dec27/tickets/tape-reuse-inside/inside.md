# Forecasting before a selector inside each block

**Claim.** The expected movement lower bound holds for every fixed $`0\lt \lambda\le1`$, including the case $`\lambda=1`$ in which the selector still precedes every target. The posterior guessing assumption of the question suffices. A more precise bound uses a tree of predictions.

## Law and charged resource

Use $`k`$ blocks on $`p=k^2`$ vertices with the [forecast grid](../tape-reuse-forecast/forecast.md) of `0287adade6b4d6b149edc7a4a756ca2f7bfaa4ad`. The header is $`1^p0`$. The five bits $`z_{i,0},\ldots,z_{i,4}`$ at each vertex of block $`i`$ form a bundle. After the first $`q=\lfloor\lambda p\rfloor`$ bundles in row-major order insert the bit $`b_i`$. Finish the bundles, then read the array $`y_i`$ in row-major order. No bits are deferred to a final list. Write $`T_0`$ for the identity, $`T_{1+j}=V_j`$, $`T_{3+j}=H_j`$ for $`j=0,1`$ as in [the strip lemma](strip.md), and $`J_0=\{0,1,2\}`$, $`J_1=\{0,3,4\}`$. Return one bit

```math
Q=\bigoplus_{i=1}^k\ \bigoplus_{v}\ \bigoplus_{j\in J_{b_i}}
 z_{i,j}(v)y_i(T_jv).
```

All $`6kp`$ physical data bits $`D`$ are independent and fair. The joint pair of preparation $`P`$ and selector vector $`b`$ is independent of $`D`$. Its law may vary with size. Preparation supplies one common configuration at the delimiter before the data. Use one fixed finite control with one two-way work tape of fixed finite alphabet and one local head, one pausable forward input with permanent marker, and fresh independent coins. Each step reads the current cells, can write at the old work position, and moves each head by at most one. There is no clock, position query, reset or interim answer. Count every work displacement $`M`$ through the sole answer $`A`$ at almost sure halt. Normalize an early answer by draining to the marker with the work head stationary and no new draws. The lower bound needs no algorithm for computing $`q`$.

## A posterior bound with feedback

For $`0\le r\lt k`$ put $`d=r+1`$, $`L=\log_2(2k/d)`$. A deterministic tree $`f`$ predicts bit $`i`$ from the true earlier bits $`b_{\lt i}`$. Let $`e_f(b)`$ count errors and put

```math
B_r=\mathbb E_P\max_f\Pr[e_f(b)\le r\mid P],\qquad
G_0=\mathbb E_P\max_v\Pr[b=v\mid P].
```

The maximum is over a finite set. For any tree, the subset of error indices recovers the word successively. Follow the prediction or its complement as prescribed, then use the recovered bit in the next prediction. In particular

```math
B_0=G_0,\qquad B_r\le G_0\sum_{j=0}^r\binom{k}{j}. \qquad (1)
```

There are constants $`a,\beta\gt 0`$ depending only on the fixed machine and $`\lambda`$ such that for all large $`k`$, uniformly in $`r`$ and the law, for $`Z=(-1)^{A+Q}`$ and every measurable real weight $`|w(P,b,M,A)|\le1`$,

```math
T_r=a d p^2/L,\qquad
\left|\mathbb E[Z w(P,b,M,A)\mathbf1_{\{M\le T_r\}}]\right|
\le B_r+2^{-\beta dp}. \qquad (2)
```

This controls unnormalized signed mass. For fixed $`0\lt \epsilon\lt 1`$ with $`G_0\le2^{-\epsilon k}`$, take $`r=\lfloor\xi k\rfloor`$ for $`0\lt \xi\lt 1/2`$ with $`H_2(\xi)\le\epsilon/2`$, using binary entropy. Each pattern of at most $`r`$ errors has probability at least $`2^{-kH_2(\xi)}`$ under independent bias $`\xi`$. Thus $`B_r\le2^{-\epsilon k/2}`$. For this $`r`$, $`T_r=\Theta(kp^2)`$ and the right side of (2) is $`2^{-\Omega(k)}`$. Success $`1/2+\eta`$ therefore entails

```math
\Pr[M\gt T_r]\ge 2\eta-2^{-\Omega(k)},\qquad
\mathbb E M\ge (2\eta-2^{-\Omega(k)})T_r .
```

## What is already visible

At $`\lambda=1`$ use the entire grid. A nonidentity source and the identity source at its destination are both visible, although the target bit has not appeared. A long separation between the two source positions forces a split regardless of the later target position.

In general use just the first $`R=\lfloor q/k\rfloor`$ complete rows $`S`$, so $`R\ge(\lambda/2)k`$ eventually. Ignore any additional early sources in the geometric count. Apply [the strip lemma](strip.md) at `7e0c638d462383e168bbaed551772f12dc60e9b2` with $`\alpha=\lambda/2`$, $`\theta=2/3`$, obtaining $`0\lt \sigma\le1`$ after decreasing it if needed. Put $`\delta=\sigma/48`$. With $`g\ge1`$ bits per work symbol put

```math
W=\lfloor\delta p/(8g)\rfloor.
```

Write $`x_i(v,j)`$ for the work position at the **start** of the step advancing past $`z_{i,j}(v)`$. Count in $`u_i(e)`$ the directed arcs $`v\to T_jv`$ of $`j\in J_e\setminus\{0\}`$ with both ends in $`S`$ and

```math
|x_i(v,j)-x_i(T_jv,0)|\ge W.
```

Predict the orientation minimizing $`u_i(e)`$, ties zero. These counts use no $`y_i`$ positions. The advance through the last early port cannot read the bit exposed by that advance.

For this probability calculation fix $`P,D`$ and one chronological sequence of independent draws across all possible selectors. For almost every such fixing, every word of positive posterior probability halts since the test set is finite given $`P`$. At each common selector prefix the histories coincide up to exposure of the next bit. Hence the forecasts define a tree, extended arbitrarily at unsupported prefixes. Conditioning on $`D`$ and the draws leaves the posterior given $`P`$ unchanged. The unfiltered chance of at most $`r`$ errors is at most $`B_r`$. We later use a different coupling for fixed $`P,b`$ and varying data, returning to the same actual path law.

## Charging a wrong prediction at every offset

Tile the work tape into length-$`W`$ intervals at any one offset from the prepared head. A bit belongs to the tile of its advance, including the departing cell on a crossing. If a tile owns **more than** $`\delta p`$ zeroth ports of $`S`$ in block $`i`$, call that block heavy and choose the most populated such tile, ties leftmost. Split its label just after advancing past the last early bundle in this block, before processing $`b_i`$. A label consists of a tile and the number of its preceding splits. Insert a visit boundary at that cut in every block. At a heavy cut keep the chosen tile's contents just after the write, even when the head is elsewhere.

Count in $`t_i`$ the **distinct** $`w\in S`$ where the label of $`y_i(w)`$ differs from at least one selected source mapping to $`w`$ from $`S`$, identity included. Put $`t=\sum_i t_i`$. Each long selected arc separates its two source tiles. Thus at least one source differs in label from the later target, and there are only two incoming nonidentity arcs per target for this orientation. This gives $`u_i(b_i)\le2t_i`$. In a heavy block $`t_i\gt \delta p`$ by the identity ports. Its snapshot costs $`gW\le t_i/8`$ bits.

Let $`M_i`$ count work movements inside the early bundles of $`S`$, from each advancing step on port zero up to but excluding the advancing step on port four. These disjoint intervals include all holds in between. We claim for this offset

```math
\delta p W\cdot\#\{\text{wrong predictions}\}\le Wt+\sum_i M_i\le Wt+M. \qquad (3)
```

The heavy case was just shown. In a light block sort the vertices of $`S`$ by $`x_i(v,0)`$, breaking ties by input order. Give the first $`\lfloor |S|/2\rfloor`$ one color and the rest another. There are at least $`\sigma p`$ differently colored arcs. Let $`x`$ be the largest work position in the first part.

* The interval $`[x-W,x+W]`$ meets at most three tiles, accounting for at most $`3\delta p`$ zeroth ports. At most $`24\delta p`$ arcs touch these vertices by the degree bound eight.
* On a surviving differently colored arc the two zeroth positions are more than $`2W`$ apart. Unless the arc was counted as long, its bundle has used at least $`W`$ movements between port zero and the relevant port. Discard at most $`4M_i/W`$ arcs this way since every bundle has at most four outgoing arcs.

Consequently $`\sigma p\le24\delta p+4M_i/W+u_i(0)+u_i(1)`$. If the prediction was wrong, $`u_i(0)+u_i(1)\le 2u_i(b_i)\le4t_i`$. Since $`\sigma=48\delta`$, this implies the light charge in (3). The median can be chosen anew in each block. There is a single prediction per block valid for all tile offsets.

## Signed sum on the actual cap

Here are the details transferring the [forecast record](../tape-reuse-forecast/forecast.md#the-complete-record-and-fresh-coins) and [offset selection](../tape-reuse-forecast/distance.md#selecting-an-offset-without-discarding-the-selection-event). Choose small fixed $`0\lt \rho\le\delta/2`$ and set $`c=\lfloor\rho dp/L\rfloor`$, $`a=\rho\delta/(16g)`$. Eventually $`T_r\le \rho Wdp/L`$. On any path with $`M\le T_r`$ and $`t\lt \delta dp/2`$, (3) forces at most $`r`$ errors.

For each actual path, the crossing counts over the $`W`$ offsets sum to $`M`$. Bisect the ordered offset list into halves differing by at most one, smaller half first, retaining the half of smaller **mean** crossing count, ties first. Continue to one offset. This unique choice has count $`C\le M/W`$, hence $`C\le c`$ on the cap. We bound the large-$`t`$ contribution at a fixed candidate offset **including** the event of selecting it.

Fix $`P,b`$ and use a fresh array of random draws for each visit number, indexed also by local draw number. Visits start on entry to the data, after tile crossings and just after the $`k`$ prescribed cuts, merging ties. On each input no draw address repeats and each address is determined before the draw. Thus every path has its true law including all offset counts. Fix these arrays, almost surely giving halting paths for every data string at supported parameters.

Record the answer and ordered crossing directions, post-states, cumulative input advances and newly exposed symbols through halt. At each cut record its placement among crossings including ties, state, position in the current tile and exposed symbol. The heavy choice follows from the ownership of the early bits, known from these cursors and tile sequence. Include the corresponding snapshot. The record determines all labels and $`t`$. It need not determine the predictions.

The entire data class of a record is a product over labels. Choose a realizing input for each label and combine their bits according to ownership. A visit consumes its donor's bits and sees at most the following symbol beyond them, recorded at exit or fixed by the marker. This also handles empty visits, input holds, and selectors, which are already fixed. Entry state, cursor, work position and visit number match. Tile contents follow the same donor through returns, and a donor change at a split is justified by the common snapshot, reproduced after the write. Induction on visits therefore reproduces the record with the specified arrays, even when a visit changes duration. In particular work spent rearranging sources after $`b_i`$ is included in the same record.

For each counted target keep one differently labeled source. All source bits are distinct. Choose a bipartition of labels separating at least $`l\ge t/2`$ pairs, by averaging and a fixed tie rule. This gives a rectangle. To test the chosen offset, take both child intervals at each ancestor of that candidate in the bisection. Record on **each side separately** its subtotals of moves and of crossings at offsets in each of these intervals, charging steps at departure. Inside the rectangle each side determines all its visits including internal work positions. Fixing the subtotals thus leaves a rectangle, on which $`M`$, the selection tests, the cap and the weight are fixed. On filtered paths they cost $`O(\log^2 p)`$ bits.

Fix all data except the $`2l`$ endpoints. Other products at a free target use fixed sources, including any read after the selector. Each free source occurs only once. The remaining target sign is the inner-product sign times a sign on each side. As in [the rectangle estimate](../tape-reuse-forecast/forecast.md#cancellation-with-shared-targets), the sign matrix of order $`2^l`$ has orthogonal columns of squared norm $`2^l`$. Cauchy–Schwarz bounds the normalized absolute sum by $`2^{-l/2}`$, hence $`2^{-t/4}`$ after averaging over the fixed bits. This is relative to the full uniform data cube.

For $`s`$ normalized states there are at most

```math
(c+1)(6s)^c\binom{7kp+c}{c}
```

crossing lists by monotonicity of the cursors, since there are $`6kp+k`$ ordinary input positions after preparation. The log cost is $`O_s(\rho(1+\log(1/\rho)))dp+O(\log p)`$ by the binomial bound and $`L=\log_2(2k/d)`$. Indeed at $`x=\rho dp/L`$, $`\log_2(e(7kp+x)/x)\le O(1)+L+\log_2 L+\log_2(1/\rho)`$ and $`x\log_2(e(7kp+x)/x)`$ is increasing. The cuts, answer, $`t`$, side counts and summation over candidate offsets add $`O_s(k\log p+\log^2 p)=o(p)`$ bits. Choose $`\rho`$ small enough that all these nonsnapshot costs combined are at most $`\delta dp/32`$ eventually. Snapshots cost at most $`t/8`$. Summing the absolute bounds on classes with $`t\ge\delta dp/2`$ yields at most $`2^{-\delta dp/32}`$.

Integrate arrays and $`P,b`$ for each fixed candidate and sum the certified contributions. In the actual law every filtered path selects exactly one offset. The small-$`t`$ paths together lie in the unfiltered tree event by (3), hence contribute at most $`B_r`$. This proves (2).

## Verification boundary

[Predict.lean](Predict.lean) proves `Inside.decode`, `Inside.weighted` and `Inside.charge`. In the last lemma take the common unit $`Q`$ there to be $`\delta pW`$, scale $`u_i,t_i`$ by $`W`$ and use $`M_i`$ directly. The conditional probability argument, the median and incidence counting, tape coupling, geometry beyond the two [cone lemmas](Cones.lean), and analytic bounds are by hand. Run `python3 -B formal.py` with Lean 4.19.0 and the pinned sibling mathlib. The five checked theorems use `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B attacks.py` for all 525,348 tree and word pairs through depth four, and 1,535 heavy and 733 light offset cases including ties, jumps within bundles and free late placement of each target. To exercise both cases the script uses the actual median cut in place of its asymptotic lower bound. This tests the deterministic charge independently of that bound.
