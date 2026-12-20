# A stationary one-dependent source against polylogarithmic Born width

RANK · `j20-rank-homogeneous` · 20 December 2026 · start `48c797716`. Hand proof. Independent review and priority open.

## Claim

One stationary process $P$ on an eleven-letter alphabet has a real homogeneous instrument of dimension 216 and satisfies, for some $`a\gt0`$,

```math
 \inf_{\phi}\mathrm{TV}(P_{1:N},|\phi|^2)\longrightarrow 1,
 \qquad
 \mathrm{bond}(\phi)\le 2^{a(\log_2 N)^{1/7}} .
 \qquad (1)
```

Here $N$ runs through **all** sufficiently large lengths. The competitor is one normalized complex scalar open-boundary tensor train in chronological order with arbitrary precision, phases and cores depending on position and horizon. TV is half the one-norm of the difference of whole-word probabilities. In particular at TV $`1/8`$ the necessary width outgrows every polylogarithm. The source has no external clock. It is **one-dependent**. Omitting one observation makes the two sides independent. The same law arises by measuring independent maximally entangled edge pairs with the same fixed real measurement at every vertex.

The main transfer below embeds any bounded real local purification on a finite interval in a conditional distribution of a single homogeneous process. Neither the source nor its ordinary sampler needs to search for or condition on any special interval. The proof prices the rare events under the **full** law. This lets the [fixed-order block](j20-rank-fixed-puri.md) `a4489ee50`, [checked here](j20-check-fixed-puri.md) `49fb89823`, give (1).

## A stationary instrument

Fix positive integers $`D,f`$. Let $`h=D(1+f)`$ and use a real register $`(x,y)`$ with $`x\in\mathbb R^D`$ and $`y\in\mathbb R^{fD}`$, divided into $f$ consecutive buffers of size $D$. Write $u$ for the first basis vector of the whole register. A symbol with raw matrices $`K_j`$ will apply the completely positive map $`X\mapsto\gamma^2\sum_j K_j X K_j^\top`$, where the same $`\gamma\in(0,1)`$ applies to all ten symbols below. The matrix index $j$ is locally discarded. For single-matrix symbols we give its action on vectors.

* Reset has matrices $`u e_i^\top`$ over all $h$ basis vectors. Finish has one matrix $`uu^\top`$.
* Read has $f$ matrices, sending $`(x,y)`$ to $`(y_j,0)`$ for buffer $j$.
* Half sends $`(x,y)`$ to $`(x,y/2)`$. Two more symbols cyclically shift the $x$ coordinates or the entire $y$ coordinates one step to the left, leaving the other register alone.
* Plus and minus add $`x_1/2`$ or $`-x_1/2`$ to the first $y$ coordinate. Two distinct idle symbols act as identity.

Take $`\gamma`$ positive dyadic small enough that

```math
 \gamma^2 \sum_{K}\|K\|_F^2 \le \frac{1}{2h}
 \qquad (2)
```

over all these raw matrices, with multiplicity. Give the eleventh symbol the map completing the sum to $`\Delta(X)=\mathrm{tr}(X)I/h`$. Indeed flatten each matrix into a vector with input and output indices. The sum of the outer products of the scaled vectors is bounded by $`I/(2h)`$ by (2). The positive remainder to $`I/h`$ is a sum of real vector outer products, giving the required matrices by reshaping. The matrix units divided by $`\sqrt h`$ realize $`\Delta`$ and have outer-product sum $`I/h`$. Equal outer-product sums give equal maps by expanding the entries. All symbol maps have rational coefficients, though the individual remainder matrices may be real. At most $`h^2`$ remainder matrices suffice by diagonalization.

Start in $`I/h`$ and take the trace at the right endpoint. This is a single trace-preserving instrument with stationary initial state. The identical tensor of indexed real matrices gives a local purification, summing squared products with the initial and final basis labels discarded and initial factor $`1/\sqrt h`$. Those labels can be kept at the endpoints locally. Only dimension $h$ crosses a cut. Summing one intervening symbol applies $`\Delta`$, proving one-dependence.

For the edge description, let $`L_j`$ denote the actual scaled or remainder matrices of one symbol. Measure with effects $`h\sum_j|\mathrm{vec}(L_j)\rangle\langle\mathrm{vec}(L_j)|`$ in left-input, right-output order. These sum to identity. Each edge joins equal indices with amplitude $`1/\sqrt h`$. The two outer legs of a length-$`N`$ interval have maximally mixed states. Contraction for fixed discarded indices therefore gives the squared Frobenius norm of the matrix product times $`h^N h^{-(N-1)}h^{-2}=1/h`$, as required.

## Universal conditional representation

Take any real locally purified law $B$ of length $`s\ge1`$, at most $q$ letters per site, bond at most $D$ and at most $f$ discarded indices per site. Thus a unit amplitude on the visible and discarded words has such a train and $B$ sums its squares over discarded words. Allow $q$ and $s$ to vary with the desired law, keeping $`D,f`$ fixed. Fix $`0\lt \eta\le1/2`$.

**Claim.** A length-$`\ell`$ event $E$ consists of reset, one codeword from a prescribed set at each of $s$ successive sites, and finish. The codewords for each site have the same length and are distinct for its different letters. Uniformly in the incoming density matrix, for a constant $`c_{D,f}`$,

```math
 \ell\le c_{D,f}s\log_2(2sq/\eta),\qquad
 P(E)\ge \gamma^{2\ell}/4,\qquad
 \mathrm{TV}(P(\text{decoded letters}\mid E),B)\le\eta .
 \qquad (3)
```

This is a statement about subsets of observed words. The sets can depend on the law and precision. No table of codes is part of the stationary instrument.

First take a contractive gauge. At each cut choose a real orthonormal basis for the span of suffix amplitude rows after fixing both kinds of past letters. These spaces have dimension at most $D$. At cut zero use the unit amplitude itself and at the end use the scalar one. Each basis vector expands in the next site's joint labels and next basis because fixing a label sends a suffix row to a suffix row. These expansions are isometries on the incoming spaces. Pad by zeros to bond $D$ with the initial and final coordinates first. Thus each site's stacked matrix $V$ from incoming coordinates to joint label and outgoing coordinate has operator norm one and entries bounded by one. Write $`V_a`$ for the $`fD`$ by $D$ stack belonging to letter $a$.

Choose the least positive $b$ with
```math
 2^{-b}D\sqrt{q f}\le \eta/(8s).
 \qquad (4)
```
Round each entry toward zero to $b$ binary places, also clipping magnitude at $`1-2^{-b}`$. The entry error is at most $`2^{-b}`$. The operator error is at most $`\eta/(8s)`$ by Frobenius norm. Apply these stacked maps in sequence, extending by identity on earlier labels. Telescoping, the new joint amplitude differs in Euclidean norm by at most
```math
 (1+\eta/(8s))^s-1\le e^{\eta/8}-1\le\eta/4 .
```
If its norm is $r$, then $`r\ge1/2`$ and normalization costs at most another $`\eta/4`$ in Euclidean norm. Passing to squared probabilities costs no more than the normalized Euclidean distance in TV by Cauchy–Schwarz. Summing over flags cannot increase this distance.

To realize the rounded matrix for a chosen letter, ignore the common per-symbol factor temporarily. Start with $`(x,0)`$. Load digits from least to most significant. One digit matrix $`M\in\{-1,0,1\}^{fD\times D}`$ implements

```math
 y\longmapsto (y+Mx)/2.
 \qquad (5)
```

Use half once. For each row visit the $D$ input coordinates in sequence. Add the signed half of the current coordinate or use idle for a zero digit, then shift the input once. The input returns to its initial order. Shift the output once after each row so it too returns after the last row. The cost is $`1+fD(2D+1)`$ symbols per digit. Signed binary digits of each magnitude with its fixed sign now give exactly the rounded $`V_a x`$. Prefix this instruction sequence with $`\lceil\log_2 q\rceil`$ idle bits labelling $a$, so even identical rounded matrices have different codewords. End each codeword with read. Its $f$ alternatives act as precisely the discarded index, clearing $y$ for the next site. Finish tests the required final scalar.

Thus $`\ell=2+s(\lceil\log_2 q\rceil+b(1+fD(2D+1))+1)`$ has the bound in (3). Reset takes every incoming trace-one state to the same unnormalized pure state $`\gamma^2 uu^\top`$. For a full code sequence, all matrices together give the rounded word probability before normalization times $`\gamma^{2\ell}`$. The event has mass $`\gamma^{2\ell}r^2`$ regardless of prior observations. This proves (3).

## What a scalar competitor must pay

Suppose the law $B$ is at TV distance at least $`\xi\gt0`$ from every normalized squared-norm law of a complex train of width $d$ with a final vector of dimension at most $d$. Apply (3) with $`\eta=\xi/2`$. Then for any chronological scalar proposal of width $d$ denoted by $Q$ on $N$ sites,

```math
 \mathrm{TV}(P_{1:N},Q)
 \ge 1-\exp\left(-\lfloor N/\ell\rfloor\,\gamma^{2\ell}\xi^2/32\right).
 \qquad (6)
```

To prove this, condition both laws on a common positive past at a deterministic window of length $`\ell`$. For $Q$ contract that past and sum over the future after the window. The resulting terminal quadratic form is positive semidefinite on the outgoing bond. Its square root gives a vector terminal amplitude of dimension at most $d$, including for singular forms. Now restrict the window to $E$. When the conditional proposal gives it positive mass, absorb reset and finish at the boundaries and multiply the proposal matrices along each codeword to obtain one matrix per original letter. Equal lengths make the time indices independent of the preceding letter choices. A scalar normalization gives the required vector competitor on $s$ sites. This argument uses **no** separate control for the proposed decoder and makes no assertion that general many-to-one coarse graining preserves scalar width.

The conditional laws on $E$ differ by at least $`\xi/2`$. Writing $`\mathcal A=\sum\sqrt{P Q}`$ for affinity, $`\mathrm{TV}\le\sqrt{1-\mathcal A^2}`$ by Cauchy–Schwarz. Thus on $E$ the squared affinity is at most $`1-\xi^2/4`$. For the whole window use the two-cell partition into $E$ and its complement. Cauchy–Schwarz with the two square roots of the proposal masses gives
```math
 \mathcal A_{\rm window}^2
 \le P(E\mid\text{past})(1-\xi^2/4)
       +1-P(E\mid\text{past})
 \le 1-\gamma^{2\ell}\xi^2/16 .
 \qquad (7)
```
A zero proposal mass contributes zero, so the same bound holds. Summing affinities backwards over consecutive windows gives (6), using $`\mathrm{TV}\ge1-\mathcal A`$ and the trivial affinity bound one for any remainder. Null pasts make zero contribution. Independence of the windows is unnecessary.

## Application to the repeated flag block

Use the [block assertion and equations (2)–(6)](j20-rank-fixed-puri.md#binary-block-tolerance-and-repetition) prior to its repetition. With its notation,
```math
 \begin{aligned}
 T&=100000,\qquad b_0=10^7 k^5((T+1)k+2),\\[0pt]
 d&=2^{k-2},\qquad \xi=2^{-b_0},\qquad
 s=(T+2)k,\qquad q=2^{36 b_0}.
 \end{aligned}
 \qquad (8)
```

Use a whole rotation as **one letter** of the block law $B$. There are $s$ letters with alphabet size $q$. Its real purification has $`D=72,f=2`$, since the original bond suffices across rotation boundaries and only the last site of a layer uses a nontrivial discarded bit. The grouping removes a possible extra factor of $`b_0`$ in $`\ell`$.

Here one must check the premise of (6) on this **larger** alphabet. An arbitrary competitor matrix for a rotation need not split into low-width matrices for the binary digits. The proof uses only the condition isolated in [the segment argument](j20-rank-free-order.md#exact-premise-from-the-ordered-result) `af7a355fd`. Indeed treat its amplitude as a function of the original labelled bins. At each required segment of whole rotations $`g_j,\ldots,g_0`$ the functions of all remaining inputs and the output coordinate, as the segment varies, span dimension at most $`d^2`$ by expanding the two boundary indices. The terminal coordinate serves as one index at the end. The norm error averaged over the bins is unchanged by grouping. Thus [the interpolation, moment and regression proof from (6) onwards](j20-rank-fixed-puri.md#simultaneous-interpolation-on-good-inputs) applies verbatim to those functions. It does not split a rotation internally. This gives exactly the distance premise in (6) for every sufficiently large $k$. No rotation synthesis by the stationary instrument is required.

Since $`h=216`$, the instrument is now fixed. From (3), (4) and (8) there are absolute constants $`A,B'\gt0`$ such that $`\ell\le A k^7`$ and $`\gamma^{2\ell}\xi^2/32\ge2^{-B' k^7}`$. Given $N$, take
```math
 k=\left\lfloor(\log_2 N/(2 B'))^{1/7}\right\rfloor .
```
The exponent in (6) has magnitude at least $`\sqrt N/(2A k^7)`$ for large $N$. Also $`2^{k-2}\ge2^{a(\log_2 N)^{1/7}}`$ for a sufficiently small absolute $`a\gt0`$. This proves (1).

## Comparisons and scope

[Adhikary et al., AISTATS 2021, Theorem 4.2 and Corollary 4.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) compare exact finite-dimensional hidden Markov and norm-observable models, including non-terminating uniform Born machines. [Corollary 5.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=8) separates norm-observable and hidden quantum Markov models. Equation (1) uses one stationary instrument with genuine local discards and allows arbitrary nonuniform scalar trains separately at each horizon, at fixed whole-word TV. No counterexample within classical hidden Markov models is claimed here. Indeed the [stationary width-two check](j20-check-ratio.md) `321d94a86` excludes every **fixed** scalar width, while the [nonnegative-rank construction](j20-rank-born-upper.md) `e57e3ff81` gives polylogarithmic scalar width for fixed-size hidden Markov models.

[Glasser et al., extended version, Table 3 and end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=7) compare scalar and purified widths and ask about approximation. The new restriction on the source is one stationary instrument even with **exact independence across any omitted site**. The comparison is in chronological order. There is no freely shared proposal label. It does not address adaptive or permuted orders, binary output, or a polynomial width lower bound. The bounds are asymptotic with very large constants.

**Exposure.** I knew the ordered and free-order results and the suggested rare rotation word test before assignment. The loader works for arbitrary real cores. SYNTH's proposed finite rotation gate transfer is unnecessary here. The aggregation test, depolarizing completion and codeword restriction were recorded on the lease. The new implication relies on the earlier hand proof for segment spans. Independent verification of this application and priority remain open.

**Checks.** Run `python3.13 -B metrics/information-dec20b/j20-rank-homogeneous.py` with NumPy. [Python](j20-rank-homogeneous.py) checks 121 gap pairs including the completion, 36 signed digit programs through 41 places, all 27 cells of a three-site target with duplicate letter matrices from three incoming states, and 468 rational partitions including zero proposal mass. It keeps the common probability factor $`2^{-8300}`$ exact in the small instance. Matrix diagnostics use floating point. [Lean](j20-rank-homogeneous.lean) checks the signed digit identity, event mass factor, two-cell Cauchy inequality and (7) from the stated two conditional bounds. Lean 4.19.0 with the repository Mathlib path and `--trust=0 -DwarningAsError=true` reports only standard axioms for these declarations. The construction, contraction and asymptotic transfer remain hand arguments.
