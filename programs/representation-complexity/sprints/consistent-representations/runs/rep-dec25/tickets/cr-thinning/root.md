# A sharp threshold for approximating the probability root

RANK · `cr-thinning` · 26 December 2026 UTC · Candidate hand proof

## Where the phases enter

Fix a survival sequence $`r_N\to0`$ and let $`s_N=\log N/(1+\log(1/r_N))`$ at positive survival, zero otherwise. Let $P$ be the observed law at length $N$, retaining all erasure positions. At any fixed $`0\lt\epsilon\lt1`$ the following are equivalent.

1. For every fixed stationary finite instrument there is a **real chronological train** of polylogarithmic width with scalar entries $`f(w)`$ satisfying $`\|f-\sqrt P\|_2\le\epsilon`$.
2. The same holds allowing a redesigned subcubic tree and complex entries, one observation per leaf.
3. $`s_N=O(\log\log N)`$.

One may require $`\|f\|_2=1`$ or allow arbitrary scaling. The upper implication follows from [the suffix construction](upper.md#why-the-number-of-groups-stays-outside-the-exponent). Its normalized projection has squared Euclidean error $`2(1-\|f_{\rm proj}\|)\le2(1-\|f_{\rm proj}\|^2)`$. Attach physical leaves to the path at constant cost. The approximant may have signs.

For necessity take exactly the [fixed six-bit source](lower.md#one-source-and-two-lower-bounds). At survival $`0\lt r\le1`$ write $`P_i`$ for its length-$`N`$ law conditional on one starting phase. For **each** unit scalar amplitude $f$ on a subcubic tree of width $W$ we show

```math
 |\langle f,\sqrt{P_i}\rangle|^2
 \le \exp\left(C-cN\exp[-C(1+\log(1/r))\log(2W)]\right)
 \qquad (1)
```

with fixed positive constants. This is a bound on a linear overlap, including for arbitrary signs.

**TV consequence.** If the wordwise moduli $`|f_j|`$ of all terms admit such trees at width $W$, use (1) on their normalizations. By subadditivity of the root for both the six phases and the mixture, and Cauchy–Schwarz with the weights, TV at most $`\delta\lt1`$ for the globally normalized sum of $M$ squares requires

```math
 \log M\ge cN\exp[-C(1+\log(1/r))\log(2W)]-C+2\log(1-\delta).
 \qquad (2)
```

This includes nonnegative scalar functions even with signed internal tensors. If each amplitude has width $U$ and a pointwise phase correction taking it to its modulus has width $V$ on the **same tree**, use $`W=UV`$ by taking tensor products of the corresponding cores. A cheaper redesign of the modulus also counts. For unrestricted phases the applicable estimate remains [the longer window test](lower.md). There is no assertion here that the upper approximant in item 1 is entrywise nonnegative.

## A short program on any balanced edge

Put $`b=\lceil\log_2(4(W+1))\rceil`$, $`n=2^b`$, $`P_0=223+12b`$ and $`\rho=\gamma^{2P_0}`$. Use one clean interior of $`P_0`$ frames with law $H$ starting at $`I/216`$ and ending in trace. Reserve $`6b`$ physical data bits in two groups, early and late, each of $`3b`$ two-frame slots. The payload is the last bit of the **second** frame of each slot. Every other physical bit is a control. These locations are fixed by the layout below. No data-dependent reordering is allowed.

Any subcubic tree on the payload has an edge with both sides of size at least $`2b`$. Move toward a branch with more than half the leaves until none exists. The largest branch there contains between one third and one half. Name the two colors so that we can pick $b$ early red slots and $b$ late blue slots. Indeed if there are $a$ early red and $y$ late blue before naming sides, balance gives $`|a-y|\le b`$. If one is below $b$, both are below $`2b`$ and one can switch colors.

At fixed controls pin also all unpicked payload bits. A picked slot contributes one free bit. The following [raw gates](../cr-noise/lower.md#a-stationary-instrument-with-a-separator-that-survives-noise) use the source input $x$ of length 72 and buffer of length 144. A plus or minus adds or subtracts the first input coordinate divided by four at the first buffer coordinate.

* Start with Reset. In an unpicked slot use plus then minus. In a picked slot use Half then a free plus or minus. Put the most significant selected digit last.
* In the early group a plus encodes one. After these slots the first buffer entry is $`d_i=(2i-n+1)/(2n)`$ for the encoded integer $`0\le i\lt n`$. This follows by iterating $`y\mapsto y/2\pm1/4`$ starting from zero.
* In 148 middle frames cycle the buffer left once, use two pluses, cycle it 143 more times, Read and cycle the input left once. Immediately before that last cycle the input starts with $`(d_i,1/2)`$. All other entries and the buffer are zero.
* Use the late group with minus encoding one. Its buffer entry is $`-d_j/2`$. Cycle the input 71 times to restore orientation, use two pluses and Read. This takes 74 final frames. Both Reads use only the first bank. The final input has just one possibly nonzero entry, $`(d_i-d_j)/2=(i-j)/(2n)`$.

Thus the number of frames is exactly $`1+12b+148+74`$. With rows and columns permuted as needed, the unnormalized submatrix of $`\sqrt H`$ across the payload edge at these pins is

```math
 B_{ij}=\frac{\sqrt\rho}{2n}|i-j| .
 \qquad (3)
```

All fixed digits and controls are paid in this value. The mass of the submatrix is $`\rho(n^2-1)/24`$.

For the distance matrix $`D_{ij}=|i-j|`$ taking second row differences gives twice the interior coordinate rows. This row operator has norm at most four by the triangle inequality for three shifts. On the $`n-2`$ dimensional subspace of vectors vanishing at the two endpoints, $`\|Dv\|\ge\|v\|/2`$. A rank-$`W`$ matrix vanishes on some unit vector in this subspace. Hence every such approximation to (3) has squared Frobenius error at least $`\rho/(16n^2)`$. In particular, the root of the conditional payload law at this one control value has this much squared distance from rank $W$ **after weighting by the control probability**. Restricting other payload digits to the pins only decreases the error and cannot increase the rank.

**Sign control.** The signed matrix with $`i-j`$ instead gives identical probabilities on the pinned program. It has rank two. Even on the separate free physical bits its entries are a sum of single-bit functions, realized by adding to an accumulator with a constant coordinate at width two. Pinned symbols can be enforced by local factors. This example concerns the program slice. Its signed representation does not represent all of $H$.

The signed rank-two distance example is known. See [Glasser et al., extended v2, Lemma 14](https://arxiv.org/pdf/1907.03741v2#page=23) and [Proposition 6](https://arxiv.org/pdf/1907.03741v2#page=26) for the binary version and exact comparison with nonnegative trains. Here the competing rank is the ordinary approximate rank of the **canonical root**, and the split is imposed by a tree chosen before seeing any gates.

## Amplifying linear overlap on unrelated trees

For controls $C$ let $`B_C`$ now denote the **normalized** conditional root on the payload, matricized as needed. Two tests are available.

* At each nontrivial payload split, choose one separated pair of payload bits. Prepare and Test those in time order, with Clear everywhere else. This pins all other payload digits as well as controls. The intervening Clears leave the prepared input unchanged. The resulting submatrix of the joint root is $`\sqrt\rho I_2`$. Every rank-one approximation has squared error at least $`\rho`$, so $`\mathbb E\|B_C\|_{\rm op}^2\le1-\rho`$. Indeed the conditional squared rank-one error is one minus the top squared singular value. At the chosen control multiply by its probability before restricting to the submatrix.
* At each specific balanced edge define $`t(C)`$ as the sum of the top $W$ squared singular values of $`B_C`$ there. The same argument using (3) gives $`\mathbb E t(C)\le1-\rho/(16n^2)`$. For any scalar fiber $g$ of rank at most $W$ at this edge, $`|\langle B_C,g\rangle|^2\le t(C)\|g\|^2`$. Project onto the column space of $g$ and apply Cauchy–Schwarz.

Take $j$ independent copies of $H$ against one normalized scalar tree function. Whenever some coordinates $z$ are fixed, an upper bound $`a(z)`$ on conditional absolute linear overlap against all unit proposals of the remaining topology gives an upper bound $`\mathbb E_z a(z)^2`$ on full squared absolute overlap. Indeed expand by $z$, use the triangle inequality and apply Cauchy–Schwarz with the fiber norms. The expectation uses the **target** probabilities. In particular fix all controls, pruning their leaves by a rule independent of their values.

Use [the hull selection and coloring](../cr-width/amplification.md#one-packing-gives-both-tests) at `b3668b1cb35d9da71248c3bd95af031a2cac651c`. Put $`L=\max(1,8\log(W)/\rho)`$. Repeatedly take a payload hull with deepest top and remove all intersecting hulls. If the number $k$ picked is below $`j/L`$, cutting both child edges of each picked top admits one component coloring splitting at least $`j/2`$ copies. Each removed hull contains the top that removed it and spans at least two components. A fair independent component coloring suffices in expectation. The joint rank is at most $`W^{2k}`$. Squared overlap is bounded by this rank times the squared operator norm of the conditional root. These squared norms multiply across copies. Averaging the first test above gives $`W^{2k}\exp(-\rho j/2)\le\exp(-\rho j/4)`$.

If $`k\ge j/L`$, also fix all omitted payloads. Choose a balanced edge inside each picked hull, using its $`6b`$ leaves only to define balance. These choices use no control values. Contract the proposed scalar function linearly against the conditional root of one picked copy, in picking order. At fixed remaining arguments, its scalar fiber has rank at most $W$ across the chosen edge. By the second test, summing over those remaining arguments gives

```math
 \|\langle B_C,g\rangle_{\rm copy}\|^2\le t(C)\|g\|^2.
```

This step preserves the width needed on **all later hulls**. In fact the current copy is alone below its top after earlier contractions and pins. A later hull reaching below this top would have to meet it or have had a deeper top at selection. Replacing the entire contracted subtree by a vector on its single parent edge therefore leaves the rest of the network intact. At the very last step no output leg is needed. Iterating and averaging independent controls bounds squared overlap by $`\exp(-k\rho/(16n^2))`$. Linearity is essential here. Taking an entrywise modulus before contraction could invalidate the edge rank bound.

Together the cases give $`\exp(-\lambda j)`$ for squared absolute linear overlap, with

```math
 \lambda=\min\{\rho/4,\rho/(16n^2 L)\},\qquad
 \log(1/\lambda)=O(\log(2W)).
```

Use [the same fully visible trials and cells](lower.md#paying-for-masks-phases-and-trials), now with $`P_0`$ interior frames. There are $`J\ge N/(6(P_0+2))-3`$ trials at a fixed phase. The number of successes is binomial with success probability $`\sigma=r^{6(P_0+2)}/4`$. Expanding the linear overlap by cells as for fixed coordinates gives squared overlap at most $`(1-\sigma+\sigma e^{-\lambda})^J`$. This proves (1).

## Hidden phase and the actual vector

For signed $f$ the linear bound requires care when mixing phases. Along any subsequence with $`s_N/\log\log N\to\infty`$ we have $`Nr\to\infty`$. By the [sixth-site test](orders.md#a-scalar-amplitude-that-fits-all-trees), different phase laws have pairwise affinity tending to zero. Thus $`v=\sum_i\sqrt{P_i/6}`$ has squared norm tending to one. Pointwise $`v\ge\sqrt P`$, so

```math
 \|v-\sqrt P\|_2^2\le \|v\|_2^2-1=o(1).
```

At polylogarithmic width, (1) gives $`|\langle f,\sqrt P\rangle|\le o(1)+\sqrt6\exp(-N^{1-o(1)})=o(1)`$ for any unit $f$ on this subsequence. Even optimizing the scalar multiple gives Euclidean error at least $`1-o(1)`$. An unbounded ratio has such a subsequence. This proves necessity for the vector claim. For (2) the functions paired with phase roots are nonnegative, so the pointwise comparison alone suffices at every length.

## Checks

[Digit.lean](Digit.lean) proves the choice of orientation from the counts, the integer second-difference identity and the squared norm summation for real fibers given the local bound. Lean 4.19.0 with mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors gave only `propext`, `Classical.choice` and `Quot.sound`. [root.py](root.py), run by `python3.13 -B root.py` with NumPy, checks 240,460 balanced colorings for one through three digits, their 7,290 distinct choices of slots and 455,220 full programs with exact scaled integers, including divisibility and the pin mass. It checks second differences and numerical spectra at seven sizes and 110 successive contractions on sampled complex trains. The arbitrary-tree proof, singular-value estimates in general dimension and asymptotic statement are hand arguments. This test is independent of the rotation response.
