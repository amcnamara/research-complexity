# Signed amplitudes beyond the threshold for probability roots

RANK · `cr-thinning` · 26 December 2026 UTC · Candidate hand proof

## A second positive regime

Use a fixed stationary finite quantum instrument on a finite alphabet, including classical and real special cases. Stationarity of the clean output law suffices. Observe every location through independent visible erasure at survival $`r_N\to0`$. Set $`s_N=\log N/(1+\log(1/r_N))`$ at positive survival and zero otherwise. If

```math
 s_N=O\big((\log\log N)\log\log\log N\big),
 \qquad (1)
```

then the following hold in whole-word TV. Use one chronological order, with one physical site per observation. All implied exponents may depend on the instrument and the constant in (1).

* There is a normalized real **vector** train with polylogarithmic width including its terminal dimension, whose squared norm gives TV tending to zero.
* For fixed $`0\lt\delta\lt1`$, any fixed positive integer $M$ with $`c_M=\tfrac12\mathbb E|\chi^2_M/M-1|\lt\delta`$ suffices as the number of real **scalar** terms at TV at most $`\delta`$, each of polylogarithmic width. In particular $`M\gt1/(2\delta^2)`$ suffices. The external label costs $`\lceil\log_2 M\rceil`$ bits. These are globally normalized squared amplitudes, with no other randomness or local discarded indices on the target side.
* **One real scalar amplitude** suffices if $`\delta\gt c_1=\sqrt{2/(\pi e)}`$, about 0.484. For every positive tolerance one scalar already suffices under $`s_N=O(\log\log N)`$ by [the first upper bound](upper.md).

In particular take $`s_N=(\log\log N)\sqrt{\log\log\log N}`$ for large $N$ by choosing $`r_N=\exp(1-\log N/s_N)`$. On the [same six-bit source](lower.md#one-source-and-two-lower-bounds), at TV one half a single signed chronological amplitude has polylogarithmic width. By [the modulus bound (2)](root.md#where-the-phases-enter), even $`\exp(N^{1-\eta})`$ scalar terms whose **absolute values** have polylogarithmic width on individually redesigned subcubic trees have TV tending to one for every fixed $`0\lt\eta\lt1`$. For every fixed smaller positive tolerance the separation holds with a constant number of signed terms. This gives a role to signs that persists under arbitrary redesign of the competing topologies.

## Passing to a fixed number of mixing components

Here are details to avoid a primitivity assumption on the source. An instrument consists of completely positive maps labelled by the letters, with trace-preserving sum $T$. The initial state is a density matrix and final evaluation is trace. If necessary replace the initial state by a stationary state with the same word law by taking a limit point of its Cesàro averages under $T$. Decompose it as a finite convex combination of extreme invariant states, possible by finite-dimensional compact convexity.

Work on the support of one such state $`\pi`$. Every letter Kraus matrix preserves this support by positivity and invariance. Now $`\pi`$ is faithful and the whole fixed space of $T$ is one-dimensional, since a second fixed Hermitian direction after removing its trace would allow perturbations of both signs. Hence the unital dual has scalar fixed space. We recall the periodic blocking argument, compare [De las Cuevas et al., equation (6) and Lemma 5](https://arxiv.org/pdf/1708.00029#page=4).

Write $`\Phi=T^*`$ and $`\Phi(A)=V^*(A\otimes I)V`$ with isometry $V$ stacking all the letter Kraus matrices $K$. If $`\Phi(U)=\lambda U`$ with $`|\lambda|=1`$, the positive difference $`\Phi(U^*U)-\Phi(U)^*\Phi(U)`$ has zero expectation in $`\pi`$, so vanishes. Indeed it is the squared operator of $`(I-VV^*)(U\otimes I)V`$. Thus $`U^*U`$ is fixed and one can scale $U$ to be unitary. Also $`UK=\lambda KU`$ for every $K$. Products and adjoints of such unitaries give the corresponding products and inverses of peripheral eigenvalues, and taking the quotient of two at one eigenvalue gives a scalar unitary. The finite group of eigenvalues is cyclic, all eigenspaces simple. There are no peripheral Jordan blocks by power boundedness.

Take a generator $`\lambda`$ of order $p$, and scale its unitary so $`U^p=I`$. The eigenspaces at successive powers of $`\lambda`$ are cycled by the Kraus matrices. Each is nonempty since $T$ preserves trace. The invariant state commutes with $U$ by uniqueness and the intertwining relations. It splits as a mixture of the normalized restrictions to those spaces. After blocking a common multiple $a$ of the finitely many periods, each restriction is stationary for the corresponding blocked channel. For this extreme state the whole $`T^a`$ has fixed space of dimension $p$ and no other peripheral eigenvalues. The $p$ restricted states therefore account for all its fixed directions, and within each restriction convergence to trace times the restricted state is exponential by finite-dimensional spectral decomposition.

Retain the mixture weights, and fix one of these components for now. Reuse $T$ and $`\pi`$ for its blocked channel and faithful state. Write $`\Delta(X)=\mathrm{tr}(X)\pi`$ and $`\preceq`$ for the order of completely positive maps. This is the positive semidefinite order on Choi matrices, whose positive factors give Kraus matrices by reshaping columns. See [Watrous, Theorem 2.22](https://cs.uwaterloo.ca/~watrous/TQI/TQI.double.pdf#page=45). Since the Choi matrix of $`\Delta`$ is positive definite, in this order we have

```math
 (1-u)\Delta\preceq T^g\preceq(1+u)\Delta
 \qquad\text{for }g\ge C(1+\log(1/u)),\quad 0\lt u\le1/2 .
 \qquad (2)
```

The constant can be chosen over all components. This is stronger than convergence of individual output probabilities. Composing on either side by arbitrary completely positive maps preserves these inequalities, even on rare words.

## Discarding long clusters and isolating the others

Pad the final incomplete block by forced erasures, summing the missing clean letters. The padding has no survival factors and is removed by fixing it at the end. A blocked symbol is occupied when at least one of its real sites survives. Conditional on the exact mask, each occupied symbol gives the completely positive map obtained by summing compatible clean outputs. An empty symbol applies $T$. Independent mask probabilities factor site by site and will be included as square roots.

Let $`u=N^{-3}`$, $`L=\lceil C(1+\log(1/u))\rceil`$ in (2). Given a mask, separate consecutive occupied blocks whenever there are at least $L$ empties in between. Replace those long gaps by $`\Delta`$. The relative loss over all replacements is controlled by $`(1\pm u)^N`$ in (2). More precisely the true weight lies between these factors times the reset weight, including at zeros. Leading and trailing empties can be ignored within this component by stationarity and trace preservation. Thus the reset weight is a product of cluster probabilities from $`\pi`$ to trace.

Each block has occupancy probability at most $`ar_N`$, independently. The probability that any cluster has more than $m$ occupied blocks is at most

```math
 N(La r_N)^m ,
 \qquad (3)
```

by a union bound on the first location and at most $L$ possible advances between successive occupied locations. For positive survival in (1), $`\log(1/r_N)\gg\log L`$ in the sense that the ratio tends to infinity. Taking $`m=\lceil 4\log N/\log(1/(La r_N))\rceil=O(1+s_N)`$ for large $N$ makes (3) at most $`N^{-3}`$. At zero survival take the all-erased product. Give rejected masks zero amplitude. The remaining construction uses the true short gaps and all retained letters.

## A segment of variable gaps

Write a cluster as tokens $`(g,z)`$ consisting of a gap $`0\le g\lt L`$ and the next occupied symbol $z$, including its local mask. Use $`g=0`$ at the first token. Divide this sequence in order into segments of $b$ tokens, allowing a shorter last segment. A segment of length $`t\le b`$ has map $F$ obtained by composing the indicated powers of $T$ and occupied maps.

**Claim.** There is a map $`\widetilde F`$ with a fixed number of Kraus matrices, at most the square of the component dimension $D$, such that

```math
 (1-u) F\preceq \widetilde F\preceq(1+u)F.
 \qquad (4)
```

Each entry of each Kraus matrix as a function of the tokens has simultaneous chronological ranks bounded by $`\exp(O(b))(1+\log N)^{O(1)}`$. All constants depend only on the source. Counting all $`L^b`$ possible gap strings separately would be too expensive.

Choose $`g_0`$ as the constant threshold in (2) at error one half. Fix all $z$ and for each gap fix either its exact value below $`g_0`$ or the class $`g\ge g_0`$. There are at most $`\exp(O(b))`$ such patterns, with product indicators on the tokens. In this pattern let $J$ be the Choi matrix of $F$ and $`J_0`$ the constant Choi matrix obtained by replacing each varying gap by $`\Delta`$. By (2) and order preservation,

```math
 2^{-b}J_0\preceq J\preceq (3/2)^b J_0 .
```

Thus both matrices have the same support. The zero case uses zero Kraus matrices. On the common support form $`A=J_0^{-1/2}J J_0^{-1/2}`$ using the inverse there only. Put $`B=(3/2)^b`$. On $`[2^{-b},B]`$ choose one real polynomial $p$ of degree

```math
 d=O\big(3^b(b+\log N)\big)
```

with $`(1-u)x\le p(x)^2\le(1+u)x`$. For example truncate the expansion of $`\sqrt{1-y}`$ at $`y=1-x/B`$ and multiply by $`\sqrt B`$. The binomial coefficients in absolute value are at most one. Since $`0\le y\le1-3^{-b}`$, relative error to the square root is at most $`3^{3b/2}\exp(-(d+1)3^{-b})`$. Make it at most $`u/3`$.

Take the columns of $`J_0^{1/2}p(A)`$ in fixed support coordinates, padding to $`D^2`$ columns. Their outer products sum to an approximation of $J$ satisfying (4) by spectral calculus and congruence. They are vectorized Kraus matrices. Entries of $A$ across any token cut are sums of a **constant** number of products of functions on the two sides. Indeed split the transfer product on the $`D^2`$ dimensional operator space and apply the fixed linear transformations of its entries. Collect all left factors over all entries in a list of size bounded solely by $D$. Every entry of the polynomial matrix uses only left monomials of degree at most $d$ on that list, hence at most $`(1+d)^{O_D(1)}`$ of them, with arbitrary right coefficients. This counts commuting scalar entries even though the matrix products need not commute. Multiply by the pattern indicators and add the ranks over the patterns. The resulting simultaneous cut bounds for **one fixed function** give scalar trains by bases of successive suffix functions. Use direct sums for the constant number of coordinates. This proves the claim.

## Removing the cluster flags

For $`h=\lceil m/b\rceil`$, expand each kept cluster of $`t\le m`$ tokens using the approximate Kraus matrices on its at most $h$ segments. For a sequence of Kraus choices multiply the corresponding matrices onto $`\pi^{1/2}`$. Collect all entries of all these products, real and imaginary parts separately, padding unused segment choices by one fixed dummy value. The resulting real vector $v$ has length at most

```math
 H=2D^2 (D^2)^h .
 \qquad (5)
```

Its squared norm is the approximate cluster probability by the trace identity. Coordinate functions are trains from (4) joined at segment boundaries by the fixed input dimension $D$. The conversion from complex to real doubles internal dimensions using real and imaginary parts.

A separate terminal flag per cluster would multiply their costs. Use instead a single register of dimension $`R=2^H`$ with standard basis indexed by subsets of the $H$ coordinates. Let $`G_j`$ toggle membership of $j$ with sign given by the parity of the number of smaller elements present. These real symmetric signed permutations square to identity. For distinct indices they anticommute because exactly one order of toggling changes the other's sign. Consequently

```math
 U(v)=\sum_{j=1}^H v_jG_j,\qquad U(v)^\top U(v)=\|v\|^2 I.
 \qquad (6)
```

The norm composition is classical, compare [Lenzhen, Morier-Genoud and Ovsienko, pp. 1–2](https://arxiv.org/pdf/1007.2337v2#page=2) and [VALUE's use on two-state transitions](../cr-joint/train.md) at `efa1be87be07838a5b4024691bf266f7836f8a6f`. Here generators index **all coordinates of a segment expansion for one cluster**. Apply $`U(v)`$ chronologically for each cluster starting from one basis vector. Output the resulting real vector. Its squared norm is exactly the product of the approximate cluster probabilities. For a fixed token count the implementation carries the register through each coordinate train and applies its signed permutation at the end, taking the direct sum over coordinates. This costs a factor at most $`RH`$ on internal width.

Here is the conversion back to observations. Each empty block waits, counting the gap up to $L$. At an occupied block either feed the current train its next token or, after a separating gap, start a new cluster with gap zero. At the start of a cluster take parallel branches for all possible total token counts from 1 to $m$. Complete a branch only after exactly its count. The next occupied block must be within the gap limit for an unfinished branch and beyond it for a completed one. At end of input accept only completed branches or a never-started word, using identity on the register for the latter. Thus exactly one count sequence contributes on each allowed mask and none on longer clusters. These rules are finite matrix updates, using an additional factor polynomial in $`m,L`$ for the branch, gap, position and completion tests. They do not sum alternative decoded words. Multiply by the square roots of the individual mask probabilities. Expand each blocked core back into $a$ sites by storing its bounded-length prefix and applying the core on its last site. At forced padding positions absorb the fixed slices. All locations, including erasures, remain represented. Finally concatenate the finite component outputs weighted by square roots of their mixture probabilities, paying the sum of their widths.

For every kept word, (2) and (4) bound the ratio of the constructed mass to the true mass between $`((1-u)/(1+u))^N`$ and its reciprocal, with the same zero entries. This follows by comparison to the exact reset law, charging at most $N$ substitutions of each kind. The discarded mass is bounded by (3). Thus the squared output norm is within $`O(N^{-2})`$ in one-norm before a single global normalization. This also gives $`O(N^{-2})`$ whole-word TV after normalization.

Take $`b=\lceil B_0\log\log N\rceil`$ for a sufficiently large fixed $`B_0`$. Then $`m=O((\log\log N)\log\log\log N)`$, so $`h`$ can be bounded by one plus an arbitrarily small fixed positive multiple of $`\log\log\log N`$. Choose that multiple so $`H=O(\log\log N)`$ in (5), simultaneously in all components. Then $R$, the width in (4), and the parsing factors are all polylogarithmic. This proves the vector assertion.

## One normalization and the price of a scalar

If $`r_N\le N^{-1/2}`$, use [the earlier scalar bound](upper.md), padding the list by zeros if desired. Otherwise the maximum word probability is at most $`(1-r_N)^N\le e^{-\sqrt N}`$ for sufficiently large $N$, by the mask probabilities. Thus the law $Q$ of the normalized vector train $f$ just built also has maximum atom $`o(1)`$.

Fix $K$ and partition the ordered words into $K$ lexicographic intervals with masses $`q_i\le1/K+o(1)`$ under $Q$, by taking the first cumulative crossing of each multiple of $`1/K`$. Each interval predicate uses constant chronological width by comparing with its two endpoints. On each interval take $M$ independent standard real Gaussian vectors in the terminal dimension, independently across intervals. Form $M$ scalar amplitudes from the corresponding inner products with $`f(w)`$, scaled by $`1/\sqrt M`$. This uses width at most a constant times $K$ times the vector width by summing interval-restricted trains. Entries are fixed after choosing the vectors. No interval is revealed to the proposal and the normalization is over **all words and terms**.

Write $Y$ for the sum of those squares and $`Z=\sum_w Y(w)`$. At each positive atom $`Y(w)/Q(w)`$ has the law of $`\chi_M^2/M`$ and $Y$ vanishes at zero atoms. Hence

```math
 \mathbb E \tfrac12\|Y-Q\|_1=c_M,\qquad
 \mathbb E Z=1,\qquad
 \mathrm{Var}(Z)\le (2/M)\sum_i q_i^2 .
```

Indeed Cauchy–Schwarz bounds each covariance within an interval by the product of standard deviations $`(2/M)Q(w)Q(w')`$, and the interval totals are independent. Almost surely $`Z\gt0`$. The cost in half one-norm of replacing $Y$ by $`Y/Z`$ is $`|Z-1|/2`$. Some fixed draws therefore give TV to $Q$ at most $`c_M+1/\sqrt{2MK}+o(1)`$. Choose $K$ large in the strict gap to the required tolerance. By the variance of $`\chi_M^2/M`$, $`c_M\le1/\sqrt{2M}`$. For a standard real normal $G$ with density $`\varphi`$, $`c_1=\mathbb E(1-G^2)_+=2\varphi(1)`$ by integrating the derivative of $`x\varphi(x)`$.

This is a terminal projection of an already compressed vector. The [path projection from SYNTH](../cr-boundary/projections.md) also counts the internal cuts of the projected local flags. Its general width estimate was a control in [the initial receiving test](orders.md#decision-on-the-transfer-from-synth). The new input here is (4)–(6). The lexicographic partition permits a small normalization correction independently of the direction distribution of the terminal vectors. The constant $`c_1`$ is a sufficient error for this procedure, with no optimality claim.

## Verification boundaries

* [Composition.lean](Composition.lean) proves the scalar relative-error transfer from square root to square and the output energy identity from the local orthogonality equations on one arbitrary incoming vector. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors gave only `propext`, `Classical.choice` and `Quot.sound`.
* Run [segments.py](segments.py) with `python3.13 -B segments.py` and NumPy. In dimension two a phase gate with a mixed reset fails the upper order comparison at gap one. The code uses threshold two. It checks the polynomial Choi construction numerically on 585 nonzero and 40 zero segments with support dimensions zero, one, two and four. Integer checks cover 91 generator pairs and eight products at each of six sizes. A direct grouping comparison checks 19,683 short input and parser settings. The 72,000 sampled direction tests use a common terminal direction at all words, where interval mass variance attains the stated bound. These checks cover small examples and local inequalities. The general channel decomposition, rank estimates, horizon assembly and projection argument are hand proofs.

The structural statement concerns arbitrary real precision and existence. The argument gives no complexity estimate for precision or sampling, and leaves the optimal scalar TV open.
