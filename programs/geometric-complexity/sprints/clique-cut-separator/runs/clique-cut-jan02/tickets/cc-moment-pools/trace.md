# Overlapping images with arbitrary old terms reduce to smaller signed tests

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate size comparison.** The [layout list](probe.md) at `1c68722221190074591cd10e46c98ad4d49a82aa` also handles the *complete* images of [the earlier enlargement](../cc-moment-superposed/limits.md#a-map-on-all-signed-fields) at `fb4841f747d14613e82612fa5ea6a9ee64165f40` at the cost of smaller grid witnesses. The old terms need no floor or rank condition. Different sources may have unrelated layouts. Even a genuine total obtained from signed old parts is covered. The comparison works by testing restrictions of the **observed total**. Calling a binary separator on a fractional old array chosen by the lift would be unsound.

Write $`R=s^3`$, $`r=s+2`$, $`k=3R`$, $`q=3r+1`$. Let $`p_j`$ denote the unrestricted price of the registered grid at mask size $j$. For a fixed number of comparably weighted images and large $s$, let $`P_R`$ be the size needed to accept the required inputs on their normalized mixture family, also accepting every encoding of zero and excluding **all** forbidden corners of the full grid. Include the single image. Allow arbitrary positive rescaling that fits the target grid, any cancellations and every relabeling. Then

```math
      p_r\le P_R+\mathrm{poly}(R),\qquad
      P_R\le\mathrm{poly}(R)(1+p_q).                                   \qquad (1)
```

For the first bound take the fixed signed embedding with one component, which retains every old encoding, including zero, and every old loss up to positive scale. Pull back any lift counted by $`P_R`$ using the charged Boolean map there. For the second bound the argument below works on an enlarged neighborhood. Its overhead in front of $`1+p_q`$ becomes quasipolynomial for polylogarithmically many comparable components. In particular allowing polynomial or quasipolynomial size on these complete images is equivalent to allowing that regime on the entire smaller grid, with polynomial changes of scale. This is a comparison of minimum sizes. No decision for the unrestricted price is inferred.

## A strict reserve outside the old labels

At a nonnegative positive-mass input use probability units and generate any list of $J$ layouts by a circuit of size $`C_0`$, with invalid slots marked. Use the three-role ideal probability columns of [the table](probe.md#the-laws-and-the-price). Test whether the measured pairs are within

```math
                          \eta=1/(4k^5)
```

in maximum entry distance of **some convex combination of these generated ideal columns**. This is a joint linear condition in mass units. It needs no determination of a nearest point. Impose the entry check and cuts of size through two directly. For every valid layout and every label $x$ outside its old block $O$, test all cuts inside $`O\cup\{x\}`$ by the smaller lift below.

Why suffices this for safety? Take a cut with at least three labels using at least two outside $O$ for each positive layout in the proposed combination. In that layout choose two such labels and any third selected label. At most one of the three is old. They can all occur with probability at least $`k^{-3}`$. Indeed fixed labels are certain, one specified old label costs $`1/(3r)`$, and up to three specified pool labels have joint probability the corresponding product of successive ratios for sampling without replacement. Each ratio is at least $`1/k`$ since $`s\ge3`$. On this event the loss of a mask is at least one. Elsewhere it is nonnegative. Thus the ideal mixture has loss at least $`k^{-3}`$ there, regardless of the number, order or relative weights of its layouts.

The singleton error on each label is at most $`(k-1)\eta/(R-1)`$. The error of the whole cut is at most $`2k^2\eta`$, so the actual loss is strictly positive. Therefore any remaining negative cut must be contained in at least one tested restriction. This implication uses one common mixture for all words. The other modes follow from entry signs. All equality tests and strict boundary signs are exact.

For coverage it is enough that a genuine input passes this one neighborhood condition, since its genuine law projects to a genuine law on each restriction. With [the probe list](probe.md#recovering-binary-roles-without-knowing-the-weights), all layouts in the asserted complete image family occur. To check the error even on signed old parts, write $B$ for the added mass, $`K=r(r-1)`$, $`M=K\binom{3r}2 2^{w_r}`$, and $`T=\binom ns`$ as in the two earlier notes. Each unnormalized old contribution to either the mass or any edge including the fixed padding has modulus at most $M$. The added mass is at least $`(1+M)(T-1/2)`$. Replacing the normalized added part by the full normalized image thus changes a reading by at most $`2M/(B-M)`$. Including the tilt gives total error at most $`6/T`$ for large $s$. Average this bound across normalized images. It is below $`\eta`$ and meets the strict separation in [the list proof](probe.md#the-laws-and-the-price) for comparable polylogarithmically many weights. For that use only (2) and (3) of the list proof are needed. The conditional-column feasibility test of that note is replaced here.

## One restriction as a genuine fixed-size input

Use unnormalized entries $Y$, mass $m$ and singletons $h$ of the full size. For a chosen list of $q$ labels make two positions per label, denoting its original bit and the complementary bit. Add $q$ unused positions. Put zero inside each complementary pair and on pairs touching unused positions. For distinct labels $`i,j`$ use, in original-original, original-complement, complement-original, complement-complement order,

```math
       Y_{ij},\qquad h_i-Y_{ij},\qquad h_j-Y_{ij},\qquad
                           m-h_i-h_j+Y_{ij}.                            \qquad (2)
```

Multiply by $`D=R(R-1)`$ and give both unsigned fields by taking positive and negative parts. These are integers. Before scaling the four numbers sum to $m$, and each other complementary pair contributes $`h_i`$ to the row at the original position $i$. The smaller mass and original singleton readings are therefore exactly $`Dm,Dh_i`$. Every cut on the retained original positions has exactly $D$ times its old homogeneous loss even for formal data.

Every genuine law sends a mask to exactly one position in each complementary pair. Its image is a law of size $q$ realizing (2), including all the unused positions. This proves inclusion simultaneously for **all** selected lists, including those coming from incorrect guesses. If a restriction has a strict violation its encoded array is forbidden, either by entry signs or the very same cut. The free case is unrestricted. This includes the exact common winner and preserves ties and every strict loss on the selected coordinates. A strict loser outside the restrictions already violates one of the outer tests. No weight or coefficient in (2) depends on which violation is tested.

## Counting every copy

Generate $q$ ordered members of each restriction by ranking its membership bits. For an invalid layout or invalid exterior choice feed the all-zero smaller string. The required smaller width is $`W=w_R+O(\log k)`$ by the formulas above, for example $`w_R+10\lceil\log_2(k+2)\rceil`$ bits per field. Write $`N'=2\binom{3q}2 W`$. Use a separator at this width of price $`p(q,W)`$ for each restriction. All input bits to all copies are forced at binary corners.

The ideal mixture test uses nonnegative weights summing to $m$, bounded by $`\binom k2 2^{w_R}`$, zero on invalid layouts. Its columns have common denominator $`3r n(n-1)`$. Gate the numerator bits with the same four inequalities per weighted bit as in [the list price](probe.md#pricing-the-choices-and-summing-the-columns). Compare their sum to the measured entries with additive tolerance $`\eta m`$ on both sides after clearing denominators. Use zero weights for zero. The membership, coefficient and sign circuits are deterministic. Thus a generous bound including the cube, wire bounds, up to four inequalities per AND, free NOT equations, weight bounds, comparisons and copies is

```math
  O\left(N+C_0+(J+1)k^8 W^2\right)+Jk\,p(q,W).                       \qquad (3)
```

Pair selection by scans, integer addition, scaling and comparisons by schoolbook arithmetic fit this bound, even scanning all large pairs for every smaller pair in every copy. The new coefficients use $`O(W)`$ bits. Enumeration and writing the rows are polynomial in the indicated sizes and the construction cost and bit lengths of any supplied smaller system. A separator on the full exterior of the neighborhood is not assumed.

For an unrestricted comparison, the [checked grid inequalities](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md#two-upper-bounds-per-signed-bit) at `0229dcfad04f55ed1f5223e97474fc43c76e6d8e` give

```math
         p(q,W)\le B(12q)+4N'\le\mathrm{poly}(q)(1+p_q)+4N' .
```

The first step simply restricts the all-mixture witness to the wider binary names. Its two upper inequalities per signed bit and the input cube use no assumption on the bit count. The second uses the registered width at $q$ in the checked transfer. This accounts for **every** smaller instance without assuming a field of width $`w_R`$ fits in a field of width $`w_q`$. This use of real witnesses is nonuniform and does not bound their coefficient lengths. The [independently reviewed bound](../cc-check/review.md) at `e4b3ae94b0f89f13b2e8c4f963af39cd30411940` consequently gives a structural price $`\exp(O(R^{1/12}\log R))`$ on this region even with the stated quasipolynomial list. The relevant point of (1) is preservation of regimes for future smaller witnesses. The proof uses the mixture price directly and does not impose a positive shift of any prescribed size.

## Checks and comparisons

[Trace.lean](Trace.lean) checks the three-hit reserve, averaging, aggregate error arithmetic, complement rows and total and the cleared loss sign. Use [the same invocation](probe.md#checks-and-comparison) with `Trace.lean`. The six axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. Run `python3 -B trace.py` here. [This check](trace.py) covers 149,025 applicable counts at two sizes, 128 parity restrictions and 462 block readings in sums of two relabeled images including the free example and strict neighbors through depth 2048. It imports the [earlier image controls](../cc-moment-superposed/image.py) at `fb4841f747d14613e82612fa5ea6a9ee64165f40`. The inclusion, signed comparison and prices are hand proofs.

[The overlapping proper centers](../cc-parabola-overlap/pools.md) at `cbc6f8608ecaf3a3d8e2aca185452776aa586649` use an observable quadratic on each cardinality slice and [one inherited lift](../cc-parabola-overlap/section.md) at `72dd088bc2b1925942626cdeb4bd0d6a0f18fd4c`. Here the center list is generated from approximate role readings and the price includes every smaller copy. [The earlier label reduction](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-escape-global/counts.md) at `93d9f9625a474059b58111d50477ce4b69d68fbd` treats equal filled columns and variable-size traces inside a cover. The present restriction uses the full measured law, triple coverage away from the small sets and a fixed-size signed encoding on the sets. Priority and independent review are open.
