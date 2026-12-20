# All fixed binary histogram laws under visible quadratic decoding

DEPEND · j20-depend-boundary · 20 December 2026 · start `86acc4366`. Hand proof with partial formal and finite checks. Independent review and priority open.

## Decision

The [interior criterion](j20-depend-affine-support.md) `c4a21933d` extends to **all** laws uniform within type on a fixed binary block alphabet. Use the union of its columns over quadratically exposed bulk supports and allow the exceptional letters to lie anywhere. The new lower bound is exponential even for a product with a nonfacial support, allowing off-support leakage and arbitrary interactions between positions.

Take a fixed block size $d$ and full alphabet $`\Omega=\{0,1\}^d`$. Each request specifies a probability distribution on nonnegative integer histograms of size $n$, followed by a uniform word with that histogram. There is no lower bound on any frequency, no requirement of a common support and no bound on the number of requests, taken finite at each length. Each decoder law is in the closure of Gibbs laws with arbitrary quadratic log score on all $`dn`$ bits. No extra variables are hidden inside a component. Strengths, precision, private randomness and computation are unrestricted.

A private encoder sees the request and sends one fixed-length message. A decoder sees just the message, without a shared seed or side information. Error is worst-request TV on whole words. A common menu of $K$ components converts in either direction to this simulation with $`\lceil\log_2 K\rceil`$ bits, up to unused indices, by using mixture weights as message probabilities. The conversion is exact. A menu with $`\log K=o(n)`$ suffices at tolerance $`\epsilon_n+o(1)`$ **if and only if** the LP below has vanishing combined test (1). The same condition holds even if each request can choose its own subexponential menu, with uniform bound on the log size. A fixed positive lower bound on (1) requires exponentially many labels, hence linear bits, even with a sufficiently small fixed increase in tolerance. One common menu listing all words by pinning suffices in exponential size.

The checkpoint before testing recorded this prediction, relabeling and parallel tests, prior exposure to the interior theorem and the [overlapping-cycle review](j20-check-support-hull.md) `1a6de454b`, and the potential falsifier of a cheap nonfacial limiting support. The proof has two parts. First rule out such a support without conditioning away leakage. Then split the histogram problem into disjoint records and charge all rare positions to one sublinear budget.

## The LP

Call a nonempty $`S\subseteq\Omega`$ facial if some quadratic is zero there and strictly negative off $S$. Include the whole alphabet. This is a fixed finite linear feasibility test, using an upper bound of minus one outside by scaling.

For each facial $S$ use all [interior columns](j20-depend-affine-support.md#the-finite-test) on $S$ with the following convention. At budget $b$ first reserve $`k\le b`$ letters of arbitrary histogram on $`\Omega`$. On the other $`N=n-k`$ positions use the interior LP at length $N$ and budget $`b-k`$. Add the reserved histogram to the resulting histogram. Thus, for example, the remaining random part of a column uses a quadratic grid table $p$ on $S$, an additional $`m\le b-k`$ prescribed letters on $S$, and $`N-m`$ iid letters from $p$ conditioned to the bit totals of the fixed rounding of $`(N-m)p`$. The grid uses multiplicative parameters $`j/N`$ for $`1\le j\le N^2`$ on unary and pair monomials. Include the uniform iid fallback on $S$ and, when affine totals determine histograms there, all deterministic types as in the parent. Use the empty word for $`N=0`$.

Let $`L_{n,x}(b)`$ be the histogram TV distance of row $x$ to the convex hull of these columns. Use

```math
 \max_x\min_{0\le b\le n}  \left\{b/n+(L_{n,x}(b)-\epsilon_n)_+\right\}. \qquad (1)
```

The allowed budgets are integers. The number of columns and rational encoding overhead are polynomial in $n$ for fixed $d$. Each distance is a linear program on the supplied row, also allowing arbitrary real row masses as data. Monotonicity permits taking the maximum of the individual minimizing budgets when (1) tends to zero. Listed columns are independent of the input probabilities.

At a specified placement, impose exceptional letters by pinning. Apply the parent construction on the remainder, with facial penalties for $S$ and squared affine penalties on the required totals. Uniform random placements give uniformity conditional on the full histogram, making histogram and whole-word TV equal for these fits. At $`b=o(n)`$ the additional label cost over the polynomial list is subexponential. Indeed one may choose at most $b$ locations with a letter and one of two roles at each, at most $`\sum_{j\le b}\binom n j(2|\Omega|)^j`$ possibilities. This proves the upper direction.

## Product obstruction with arbitrary leakage

Let $S$ be nonfacial, and $`P=p^{\otimes n}`$ with support $S$ and $`p_s\ge s_0\gt 0`$ there. We claim that uniformly over $p$ and all single quadratic components $Q$ on the full cube, for some $`c\gt 0`$ depending only on the fixed support and floor and all sufficiently large $n$,

```math
 \mathcal A(P,Q)=\sum_x\sqrt{P(x)Q(x)}\le e^{-cn}. \qquad (2)
```

In particular a mixture cannot retain fixed positive overlap with subexponential label count, by square-root subadditivity and Cauchy–Schwarz. The proof will use the **original** component weights on words containing missing letters.

### Circuit lists and the affine span

By [Rauh, Kahle and Ay, Lemma 7 and Proposition 8](https://arxiv.org/pdf/0906.5462#page=5) applied to the matrix of constants, bits and quadratic monomials, there are lists $`u_0,\ldots,u_{r-1}`$ in $S$ and $`v_0,\ldots,v_{r-1}`$ in $`\Omega`$ with at least one $v$ outside $S$, having the same sum of every quadratic. Indeed use the two signs of their kernel relation, choose rational coefficients on that sign pattern by rational elimination and clear denominators. The constant row gives equal lengths, and $`r\ge2`$. Repeats are allowed. Every $v$ belongs to the real affine span of the $u$ list because the square of each affine function vanishing on the list has sum zero on the other list. This argument for the **bits** is important. A missing letter need not be in the integer affine lattice generated by $S$.

Use $r$ words numbered modulo $r$. A color $a$ designates the column $`(u_{a+j})_{j=0}^{r-1}`$ with addition modulo $r$. Changing that column means replacing it by $`(v_{a+j})_j`$. At each changed position, the sum of the site scores over words is exactly preserved. The [finite comparison by SYNTH](j20-synth-face-witness.md#simultaneous-activation-under-additive-measurements) `ea1f18fe6` also establishes the affine span assertion and the deterministic common-center bound below. A mean over lists without simultaneous high weights would not prove (2).

### A large set in one measurement ball

By continuity it suffices to prove (2) on positive components. If it fails, pass to a sequence with $`\mathcal A(P,Q)\ge e^{-o(n)}`$. There are $`\lambda=e^{-o(n)}`$ and a set of words in $`S^n`$ of $P$ mass $`e^{-o(n)}`$ on which $`Q(x)\ge\lambda P(x)`$. For example take $`\lambda=\mathcal A(P,Q)^2/4`$. On the complement the affinity is at most $`\sqrt\lambda`$, and on the indicated set it is at most the square root of the set's $P$ mass.

For a slowly vanishing $`\delta\gt 0`$ the submass $`Q^{1-\delta}P^\delta`$ has total mass $`z\ge e^{-o(n)}`$ by this set, uniformly in $`\delta`$. Its normalization $R$ satisfies

```math
 \delta D(R\Vert P)+(1-\delta)D(R\Vert Q)=-\log z .
```

Choose $`\delta`$ sufficiently slowly that $`D(R\Vert P)=o(n)`$. This law is positive on $`S^n`$ with arbitrary one-letter fields and the cross-site quadratic scaled by $`1-\delta`$. No claim about (2) is being made for the restricted law.

Apply the measurement argument of [the earlier localization](j20-depend-affine-support.md#localization-without-assuming-the-letter-law-admissible), using the **full image covers** proved in [the simultaneous balance](j20-depend-cycle-law-final.md#combining-the-cuts) `2eaddf1a3`. We need exactly the following consequence. Evaluate the **original** log score by its given polynomial on the real affine span of $S$ at every position. On this domain it admits an identity

```math
 \log Q(x)=\mathrm{const}+\sum_i f_i(x_i)+    \tfrac12\langle Z(x),J Z(x)\rangle,\qquad  Z(x)=z_0+\sum_i L_i x_i,\qquad \|J\|_{\rm op}\le1,\quad J=J^\top . \qquad (3)
```

The $`f_i`$ are quadratic on bits. For each fixed finite alphabet of vectors $`a_i`$ of dimension $d$, the possible $`\sum_i L_i a_i`$ have a cover by $`\exp(o(n))`$ Euclidean balls of radius $`o(\sqrt n)`$. There is no restriction on the size of their centers.

To check this interface, restrict the original interaction **matrix** to coordinates on the span of differences of $S$. The [rank reduction](j20-depend-cycle-law-cut.md#the-reduction) and [cut factors](j20-depend-cycle-law-cover.md#factorization-on-every-prescribed-cut) apply to $R$ with no additional report, using bounded alphabet dimension, positive reference floor and spanning differences as [verified for fixed feature dimensions](j20-depend-support-hull.md#reduction-to-a-low-information-score). The balance proof gives the difference of two squared measurements plus a site diagonal as an exact matrix identity. Divide by $`1-\delta`$, scaling the measurements by a bounded factor. Use the actual original site fields plus the diagonal correction, with no extension of $`\log p`$ to outsiders. Thus the identity holds throughout the affine span and in particular at every $v$ letter. The two measurements are stacked in $Z$, with opposite signs in $J$. Their [cover property](j20-depend-cycle-law-cover.md#a-uniform-covering-lemma) on fixed finite input alphabets survives the fixed feature maps, translation and scaling. Merely having low information for one input distribution would not suffice here.

Restrict the high-weight set further to one covering ball for $Z$, retaining a set $G$ with $`P(G)=e^{-o(n)}`$ by pigeonhole. Call its center $`z_*`$ and radius $`R_n=o(\sqrt n)`$. For any $r$ words in $G$ changed at colored columns as above, put $`\Delta_j=Z(y^j)-Z(x^j)`$. If $`\max_j\|\Delta_j\|=o(\sqrt n)`$, then

```math
 \prod_j Q(y^j)\ \ge\ e^{-o(n)}\prod_j Q(x^j). \qquad (4)
```

Indeed $`\sum_j\Delta_j=0`$ by the first moments at each changed position. In the sum of linear terms of the quadratic expansion subtract the same $`z_*`$ from all starting measurements. By (3) the loss is at most $`\sum_j (R_n\|\Delta_j\|+\|\Delta_j\|^2/2)=o(n)`$, regardless of the magnitude of $`z_*`$. The on-site sums agree by the circuit.

### Choosing changed positions by a directed pair

Here is the combinatorial device. A subset of $`\{0,\ldots,r-1\}^l`$ with no distinct ordered pair $`a,b`$ satisfying $`b_i=a_i`$ or $`b_i=a_i+1\bmod r`$ for every $i$ has size at most $`(r-1)^l`$. Writing $`P_+`$ for the cyclic successor matrix, $`(I-P_+)^{\otimes l}`$ restricts to the identity on this principal submatrix and has rank at most $`(r-1)^l`$. This is also a specialization of [Alon, On the Capacity of Digraphs, Theorem 1.2](https://web.math.princeton.edu/~nalon/PDFS/sperner1.pdf#page=2), taking the loopless graph of the other directed moves, of maximum outdegree $`r-2`$.

Consequently there are fixed $`\gamma,\beta\gt 0`$ such that at all large $l$ a set of density at least $`\exp(-\gamma l)`$ contains such a pair with at least $`\beta l`$ changes. Greedily retain a set at pairwise distance at least $`\beta l`$, losing at most the volume of one Hamming ball per retained point. This has exponential rate at most $`H_2(\beta)+\beta\log(r-1)`$ for small $`\beta`$, with binary entropy in nats. Choose this rate plus $`\gamma`$ strictly below $`\log(r/(r-1))`$.

Suppose $l$ positions are active, identified with their actual locations, and the remaining columns are fixed. For each coloring $a$ on the active set, use the $u$ columns of those colors. Consider colorings for which every one of the $r$ words belongs to $G$. Partition these colorings by covering cells of **all** $`r^2`$ quantities

```math
 Z_{c,t}(a)=\sum_{i:\ a_i=c} L_i(v_t-u_t),\qquad 0\le c,t\lt r . \qquad (5)
```

The sums use active positions only. This partition has at most $`\exp(o(n))`$ cells, uniformly in the set of positions, by (3) applied with zeros elsewhere.

For $l$ at least a fixed positive fraction of $n$, if the successful density is at least $`\exp(-\gamma l/2)`$, one cell has density at least $`\exp(-\gamma l)`$ in the whole coloring space for large $n$. Choose the directed pair $`a,b`$ in it with at least $`\beta l`$ changes. Let $I$ be the changed positions and $`D_c=\sum_{i\in I:\ a_i=c} L_i`$. Then

```math
 Z_{c,t}(b)-Z_{c,t}(a)=(D_{c-1}-D_c)(v_t-u_t)=o(\sqrt n)
```

in norm, since a color gains just the moved members of its predecessor and loses its own. By telescoping, $`D_c-D_0`$ is small on each of these fixed differences. Starting with $a$, **replace** precisely the columns in $I$ by their $v$ versions with the original colors. For each word $j$ the measurement change is

```math
 \Delta_j=\sum_c (D_c-D_0)(v_{c+j}-u_{c+j})=o(\sqrt n).
```

Here the subtracted term sums to zero by the circuit. This proves (4) for the selected change. The second coloring only locates the change. All errors are uniform at fixed $r$. No bound on an individual $`L_i`$ or on a change made without balancing was used.

### Paying for leakage

Use the [random subset calculation](../information-dec20/i20-mix-support-panels.md#obtaining-simultaneous-high-scores) `ee6a6e175` with the following activation. Choose a uniform ordered sample $`J_0`$ of $`m=\lfloor\alpha n\rfloor`$ distinct sites, for a small fixed $`\alpha\gt 0`$. Generate $r$ independent $P$ words. At each sampled position independently decompose the product letter law as follows. With probability $`\tau=s_0^r/2`$ use an active column with uniform color. Otherwise use the residual law. This works because each tuple used by the active law has probability at least $`s_0^r`$ under the product, even when some rotations coincide. Elsewhere simply draw independent letters.

Reveal the locations, activation pattern and all nonactive letters. The expected successful density over the remaining $l$ uniform colors is exactly $`P(G)^r`$. The probability $`l\lt \tau m/2`$ is exponentially small in $m$ by the binomial bound. For $`l\ge\tau m/2`$ and density at least $`\exp(-\gamma l/2)`$, the preceding argument supplies a pair with $`|I|\ge\beta\tau m/2`$. The output words have fixed numbers $`d_j`$ of unsupported entries once the pair and activation pattern are fixed, all at sampled positions, with $`\sum_j d_j\ge |I|`$.

Bound existence by a union over at most $`r^{2m}`$ ordered pairs of label strings in sample order. For this bound condition just on the activation pattern, leaving the actual locations and surrounding words random. For a fixed candidate, the event of the high input weights and the product estimate (4) implies

```math
 1\le e^{o(n)}s_0^{-m}  \left(\prod_j\frac{Q(y^j)}{U_j}\right)^{1/r},\qquad  U_j=\prod_{i\notin J_0} p_{x_i^j}.
```

Indeed each input in $G$ has weight at least $`\lambda s_0^m U_j`$ and $`\lambda^{-1}=e^{o(n)}`$. This inequality need only hold on the candidate event, so the right side bounds its indicator everywhere. For each $j$ the expected ratio is at most $`(m/n)^{d_j}`$. At fixed sample and inside letters, summing over outside letters cancels $`U_j`$. The resulting mass is at most the $Q$ probability of exactly $`d_j`$ unsupported letters, all in the sample. For each word with $`d_j`$ such letters the chance the random sample contains their locations is at most $`(m/n)^{d_j}`$. This averaging uses the original full law $Q$. Hölder therefore gives

```math
 P(G)^r\le\Pr\{\mathrm{Bin}(m,\tau)\lt \tau m/2\}  +e^{-\gamma\tau m/4}  +e^{o(n)}(r^2/s_0)^m(m/n)^{\beta\tau m/(2r)} .
```

Choose $`\alpha`$ sufficiently small depending only on the fixed parameters. Each term is exponentially small in $n$, contradicting $`P(G)=e^{-o(n)}`$. This proves (2) by subsequence contradiction. In particular the argument works when every individual outsider displacement is unavailable in the input integer lattice. Approximate balance of the measured sums suffices because the argument applies to finite positive scores first.

## From product laws to arbitrary mixtures of types

Assume a sequence of single rows has fits with $`\log K=o(n)`$. We must approximate the word overlap by an LP fit without spending the same proposal mass in several support regimes. Use positive approximants before conditioning. Write $`P_n`$ for the target and $`Q_n`$ for the fitted mixture. We prove convergence of (1) for the single rows by contradiction, taking a failing subsequence and then a further one along which the distribution of the empirical frequency vector converges weakly on the compact simplex.

Fix $`\alpha\gt 0`$ arbitrarily small. For some constant $`\eta\gt 0`$, outside a set of limiting probability at most $`\alpha`$, every positive coordinate of the limit exceeds $`4\eta`$. Pass to a slowly decreasing $`\rho_n\downarrow0`$ so that except on target mass at most $`\alpha+o(1)`$ every coordinate is either at most $`\rho_n`$ or above $`3\eta`$. Indeed for each fixed $`\rho\gt 0`$ the event that some coordinate belongs to $`[\rho,3\eta]`$ is closed and has limiting-law mass at most $`\alpha`$. Apply the upper weak-limit bound then diagonalize. The constants in what follows may depend on $`\alpha`$ and the fixed alphabet.

Expose the first $`\lfloor\sqrt n\rfloor`$ letters and let $S$ consist of those letters of empirical prefix frequency greater than $`2\eta`$. Discard target words on which the prefix frequencies are farther than $`n^{-1/8}`$ in maximum norm from the full frequencies. This costs $`o(1)`$ uniformly by sampling without replacement. On the remaining good words, $S$ is exactly the set of large frequencies. Use the prefix frequencies restricted to $S$ and normalized as $p$. It has a fixed positive floor. Next record all remaining positions carrying a letter outside $S$ and their letters. The combined number of recorded letters is at most $`k_n=\lfloor\sqrt n\rfloor+|\Omega|n\rho_n=o(n)`$ on good words.

There are only $`\exp(o(n))`$ such records, including the choices of positions. For each, the remaining positions in natural order form a word $z$ of length $`N=n-k`$ on $S$. Its empirical frequencies are within $`o(1)`$ of $p$ on good words. For the full word $x$,

```math
 P_n(x)\le e^{o(n)}p^{\otimes N}(z) \qquad (6)
```

uniformly on those words. Indeed all arrangements of the remaining histogram at the fixed positions have the same target probability as $x$. Bound by the reciprocal number of arrangements and use the multinomial type bound and continuity of divergence at the chosen floor. The comparison is pointwise and does not require lower bounds on record masses.

### Nonfacial records

For one such record and one original proposal component, condition **only** on the $k$ specified positions and letters, including the prefix. Do not forbid other outside letters and do not fix residual bit totals. The resulting law $q$ on the remaining full alphabet is still quadratic. It bounds the original component's word probability from above on this record. By (6), the common mass on its good words is at most

```math
 e^{o(n)}\,\mathcal A(p^{\otimes N},q) .
```

This also bounds the contribution after multiplying by any mixture weight at most one, by $`\min(a,b)\le\sqrt{ab}`$. The estimate (2) is uniform at the fixed floor over the finite list of nonfacial supports. Sum over records and labels, using subadditivity of overlap in the second argument. This costs $`o(1)`$ in total. In particular the restriction to frequent supports did not erase the cost of leakage.

### Facial records

Now **do** require every other letter to be in the identified $S$. Also record the remaining bit totals. This polynomial refinement gives disjoint events, since the prefix determines $S$ and the external positions are now exactly all occurrences outside $S$ after the prefix. Keep the actual proposal weights $`\lambda_i`$ of label and refined record. They sum to at most one. The residual conditional laws $`q_i`$ on feasible sections are positive on the corresponding $S$ fiber and have quadratic scores. Ignore empty sections. Retain only records with the stated position budget and floor, with no further restriction on the unpinned words of the conditional laws.

For precision the [geometric interpolation step](j20-depend-affine-support.md#localization-without-assuming-the-letter-law-admissible) works here with subprobability weights. On good facial words split common mass by proposal posterior into shares $`s_i(x)`$ with $`\sum_i s_i(x)\le P_n(x)`$ and $`s_i(x)\le\lambda_i q_i(z)`$. For $`U_i=p_i^{\otimes N_i}`$, (6) has log bound $`d_n=o(n)`$ which may also dominate the log index count. The replacement $`\lambda_i q_i^{1-\delta} U_i^\delta`$ dominates each positive share times $`(\lambda_i U_i(z)/P_n(x))^\delta`$. Since $`\sum_x s_i(x)\le\lambda_i`$, the total lost share mass is at most

```math
 \delta\left(d_n+\sum_i-\lambda_i\log\lambda_i\right)=o(1)
```

for $`\delta\downarrow0`$ with $`n\delta\to\infty`$ and $`\delta(d_n+1)\to0`$. The entropy bound follows by adjoining a single unused index. If the replacement without $`\lambda_i`$ has mass $`z_i`$ and normalization $`R_i`$, then $`\delta z_i D(R_i\Vert U_i)\le -z_i\log z_i\le1`$. Thus one may discard negligible weighted mass to retain uniformly $`D(R_i\Vert U_i)=o(N_i)`$ since $`N_i/n\to1`$.

These are exactly the hypotheses at (3) in the interior proof for length $`N_i`$, including the term $`\delta\log p_i`$ in the site fields. The [translated odds](j20-depend-affine-support.md#detecting-the-missing-quadratic-directions) and [lattice comparison](j20-depend-affine-support.md#full-lattice-noise-and-placement-of-the-exceptional-letters) therefore approximate each retained histogram law within $`o(1)`$ by interior columns with a common additional $`o(n)`$ budget. For zero kernel just use the determined type. Uniformity follows by taking offending sequences, using the fixed floor, finitely many supports and comparable lengths. No assumption is made that the conditional target itself places all mass on interior types.

Add the histogram of the recorded letters, charging at most $`k_n`$ more. Projecting to histograms cannot decrease overlap. Fill any missing proposal mass by an allowed column. The result has LP error at most the original word TV plus $`\alpha+o(1)`$, at sublinear budget on the chosen subsequence. Choose $`\alpha`$ smaller than a proposed fixed failure in (1). This contradiction proves the single-row assertion. For arbitrary inputs one could select offending rows if (1) did not vanish. This proves the common-menu assertion, including the fixed-gap implication by the same subsequence argument.

## Scope, comparisons and checks

Transporting coordinates, grid and rounding order by permutations preserves the LP. Individual bit complements preserve quadratic degree and hence the asymptotic feasibility test, without requiring literal equality of finite grids. Removing requests cannot worsen (1). For a fixed number of comparable-length outputs independent given reachable tuples of requests, products multiply label counts and add at most the sum of TV errors. Joint quadratic decoders may couple all arrays. The [conditional pin argument](j20-depend-support.md#what-composes) gives a separate fit at error at most $`2\epsilon/(1+\epsilon)`$ for each reachable row from joint error $`\epsilon\lt 1`$, preserving the label bound. The common menu follows by (1) even when the selected pins depend on the input. This gives equivalence of sublinear bits for joint and separate tasks at vanishing error. It is not an additive lower bound on bits for an increasing family of outputs.

For example a product on the four even three-bit letters has an obstruction from the odd four. Their bit and pair moments agree. Every fixed TV tolerance below one needs exponential labels. In contrast the full uniform product, or any positive quadratic law repeated independently, takes one. More generally a fixed one-block distribution admits subexponential labels at any fixed error below one exactly when it lies in the single-block quadratic closure. Nonfacial support is covered by (2). On a facial support a positive law there violating the quadratic log equations gives the [interior separation](j20-depend-affine-support.md#a-repeated-move-a-missing-log-direction-and-a-necessary-budget) by concentration and the fixed grid criterion. Membership gives a single component by independent repetition in closure.

The archive and primary searches included nonfacial supports, leakage and conditional product criteria. [Rauh, Kahle and Ay, Theorem 10](https://arxiv.org/pdf/0906.5462#page=8) tests one exponential family by circuit equations. [Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204#page=6) uses facial covers for exact mixture inclusion. Neither comparison controls the number of unrestricted interacting components retaining fixed overlap on arbitrarily long products. The earlier [support divergence](../information-dec20/i20-mix-support-leak.md) proved unbounded cost. The [panel argument](../information-dec20/i20-mix-support-panels.md) achieved exponential cost under small-width hypotheses. The [width example](../information-dec20/i20-mix-support-size.md) requires unbounded width across block models. Here one directed pair plus measurement covers replaces simultaneous line selection. The directed rank estimate itself is classical. The new implication is the sublinear measurement cost of the balanced replacements despite unlimited interaction strengths, yielding (2) and the general criterion. This proof does not settle the [different proper-factor graph question](j20-mix.md), which permits higher-degree cross terms. No claim about exact rare-location rates, samples, growing block sizes, or literature priority.

[Lean](j20-depend-boundary.lean) proves the single-letter rank factorization, tensor bound for any fixed-point-free successor on any finite alphabet, the moved-class identity and common-center cancellation at trust zero with standard axioms. [Python](j20-depend-boundary.py) checks 27,306 tensor entries, 3,832 transfer identities, 48 score perturbations at list lengths four and sixteen with centers up to 200-digit input scales, 27 leakage inequalities and 1,401 disjoint records. Its two binary encodings use all one-bit or all two-bit subwords with one-hot coordinates. Any two such coordinates see fewer than the original number of bits, giving exact parity moment agreement. The general proof is handwritten. Independent review should stress extension of the original score in (3), selection before the location average, and the difference between the two conditionings after (6). Reopen if any of these or the cited measurement and interior results fail.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-boundary.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-boundary.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
