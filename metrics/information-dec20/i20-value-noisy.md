# When a noisy reverse channel can replace the feedback bit

**VALUE · i20-value-noisy · 20 December 2026.** Seat 3, starting at `e3ce55937`. The [literal two-report boundary](i20-value-boundary.md) has a support criterion. A single use of a finite reverse channel with **unequal row supports** suffices for every strict one-bit saving exhibited there. With common row support, every sublinear number of uses retains the hidden-mask lower bound. For the deterministic equal-alphabet example we also give the exact reverse rate needed at the informed forward endpoint.

## Communication model

Alice has an arbitrary word of pairs. Bob independently sees each pair with probability one half and otherwise a common blank for the two symbols. Bob sends $k$ inputs over a finite memoryless reverse channel $W$. He can use his full masked word, the shared seed and private coins. The length is fixed before the block. Only Alice receives the reverse output word. Then Alice sends a noiseless message with $M$ values. Bob may want either of two reusable reports. Both parties have unlimited independent shared randomness and private coins. All channel noise is independent given the reverse inputs.

At each site a report is uniform among valid letters for the corresponding input component. In each finite incidence table the fraction of valid reports for any input and the fraction of compatible inputs for any report are both $`a_i=2^{-d_i}`$, with $`0\lt d_1\le d_2`$ and $`c=d_1+d_2`$. Targets are products across sites. Require **every** input's report TV at most $`1-\beta_i`$ for each choice separately, at every sufficiently large length. Here $`\beta_i\gt0`$ and $`\beta_1+\beta_2=1`$. Average over masks and all coins and noise before scoring. No agreement with a joint target or with the mask is required.

Use bits, with $`\log_2 M\le nR+o(n)`$, $`k\le n\rho+o(n)`$. Let $`D(t)=1-h_2(t)`$ be divergence to a fair coin. Define

```math
C_1=\max_{u,v}D_{\rm KL}(W_u\Vert W_v),\qquad A_*=D(1/3).
```

Positive mass over a zero entry gives infinity. For deterministic reports of two equal $`2^d`$-ary symbols with $`d\ge1`$, the informed forward endpoint is $`R_*=2d/3`$. At this rate the infimum of reverse uses per site is

```math
\boxed{\rho_*=\frac{A_*}{C_1}.} \qquad (1)
```

This means zero with one use sufficient if $`C_1=\infty`$, strictly positive for distinct rows with equal support, and impossible at any reverse length when $`C_1=0`$. In the last case all rows coincide, so Alice can simulate the output using independent coins. The [hidden-mask lower bound](i20-value-boundary.md#a-necessary-hidden-rate) already excludes the endpoint there. Full mask knowledge can simulate every reverse protocol using extra randomness, so no reverse rate can reduce the forward rate below the informed infimum.

## Comparing two erasure patterns

For the converse take independent uniform symbols at every site and component. Sample both alternative decoders, sharing their common information. For a fixed blank set $E$ write $`J_E`$ for both reports being valid and $`F_E`$ for neither being valid, using these symbols for the corresponding probabilities. Write $J,F$ for their fair-mask averages. Each report overlap is at most validity probability. Thus the required sum of overlaps implies $`F\le J`$. Even with an informed sender, counting missing symbols for each possible forward message gives

```math
J_E\le\min(1,M 2^{-ce}),\qquad F_E\ge1-M(2^{-d_1e}+2^{-d_2e}),\qquad e=|E|. \qquad (2)
```

Indeed fix the observation and all Bob's coins including the shared seed. His proposed outputs at a fixed message are determined before conditioning on the actual message. The missing input symbols are still uniform and independent. Union bound over the proposals.

Take nested blank sets $`E\subseteq G`$, with $`|G|=g`$. Use the same input and coins in the two hypothetical executions. Denote Bob's two reverse input words by $`u_E,u_G`$. In both cases Alice uses the same forward function given her input, coins and reverse output $w$. Let $`\mathcal B`$ be the event that **Bob with mask $G$** fails both tasks using this message. For the same underlying variables define two laws $P_E,P_G$ by drawing $w$ from the product rows of $`u_E,u_G`$, respectively. Then

```math
P_G(\mathcal B)=F_G,\qquad J_E\le P_E(\mathcal B)+M\left(2^{-d_1g-d_2e}+2^{-d_2g-d_1e}\right). \qquad (3)
```

For the inequality suppose the fine decoder succeeds on both and the coarse one succeeds on task $i$. Fix a possible common forward message and drop the constraint that Alice sends it. The output at $G$ on component $i$ costs probability at most $`2^{-d_i g}`$ conditional on symbols outside $G$. Then expose the symbols in $`G\setminus E`$. The fine output on the other component $j$ now costs at most $`2^{-d_j e}`$. Its missing symbols remain independent uniform given the first test, which used only component $i$ within $G$. After dropping the message constraint, neither output at a fixed message depends on $w$. Summation over messages and directions proves (3). The reverse input words need not depend on the masks alone.

## Sublinear uses with common support

Assume common row support, ignoring impossible outputs. Let $`B=\max_{u,v,w}\log_2(W_u(w)/W_v(w))`$. Pointwise likelihood comparison in (3) gives $`P_E(\mathcal B)\le2^{kB} F_G`$. To absorb this factor we shift the reflection used for [a hidden mask](i20-value-boundary.md#a-necessary-hidden-rate).

At sizes $`e\le g`$ average (3) over nested prefixes of a uniform random permutation, writing $`J_e,F_g`$ for the means. Fix $`0\lt\delta\lt1/4`$ and put $`l=\lfloor\delta n\rfloor`$. When $`e\le n/2-l`$ choose $`g=n-e-l`$. The binomial probability of size $e$ divided by that of $g$ is exponentially small uniformly in this range. Its denominator is the probability at $`e+l`$ by reflection. The difference $`h_2((e+l)/n)-h_2(e/n)`$ is bounded below by a positive constant for large $n$, by strict increase up to one half and compactness. Binomial type factors are only polynomial. For $`k=o(n)`$ this absorbs $`2^{kB}`$ with room to spare. Since the mapping from $e$ to $g$ is injective, the weighted contribution of these failures is $`o(1)F`$.

The remaining term in (3) is at most $`2M 2^{-d_1(n-2l)}2^{-(d_2-d_1)e}`$. For larger $e$ the raw joint bound in (2) fits the same estimate. Averaging and using $`F\le J`$ gives

```math
F\le o(1)F+2M2^{2d_1l}2^{-nH_0},\qquad H_0=d_1-\log_2\left(\frac{1+2^{-(d_2-d_1)}}2\right).
```

For $`R\lt d_1`$ fix $`R/d_1\lt t\lt1`$. At $`e=\lceil nt\rceil`$ (2) forces failure approaching one, so $`F\ge2^{-nD(t)-o(n)}`$. Let $t$ decrease to $`R/d_1`$ and $`\delta`$ decrease to zero. We recover

```math
D(R/d_1)\ge H_0-R. \qquad (4)
```

Consequently every strict exclusion by the parent hidden bound survives all sublinear uses. This does not assert equality of the optimal hidden and noisy rates at all budgets.

## A sharp reverse converse at the deterministic endpoint

Assume $`0\lt C_1\lt\infty`$ and $`d_1=d_2=d\ge1`$. At $`R=2d/3`$, (2) and the fair-mask type bounds imply

```math
2^{-nA_*-o(n)}\le F\le J\le 2^{-nA_*+o(n)}. \qquad (5)
```

For the first bound take a mask size just above $`2n/3`$ so $`de-\log_2 M`$ tends to infinity and $`e/n\to2/3`$. For the upper bound the continuous exponent for the contribution at $`e/n=t`$ is bounded below, up to vanishing errors, by $`D(t)+[2dt-2d/3]_+`$. Its unique minimum is at $`1/3`$. Indeed $D$ decreases up to a half and its derivative at one third is minus one, so the function increases strictly to the right of one third.

Some size $`e_n`$ contributes at least $`J/(n+1)`$ to the average $J$. By uniqueness and compactness $`e_n/n\to1/3`$ and $`J_{e_n}\ge2^{-o(n)}`$ after dividing by the binomial weight. Pair this size with $`g_n=\lfloor n/2\rfloor`$ by a uniform permutation. Let $P,Q$ be the two laws of (3) including this common random permutation, with the fine and coarse reverse inputs respectively. The crossed terms have sum at most $`2^{-nd/6+o(n)}`$. The probability of the central mask size is at least $`1/(n+1)`$. Thus

```math
P(\mathcal B)\ge 2^{-o(n)},\qquad Q(\mathcal B)\le(n+1)F\le2^{-nA_*+o(n)}. \qquad (6)
```

In these comparisons the input, permutation and random strategies have exactly the same distribution. Conditional on them, the log likelihood ratio under $P$ is a sum of $k$ independent variables bounded in absolute value by $B$ with total mean at most $`k C_1`$. For $`k=O(n)`$ and every fixed $`\xi\gt0`$, Hoeffding gives an exponentially small probability of exceeding $`k C_1+n\xi`$, uniformly in the conditioning. On the complement compare likelihoods directly. Hence

```math
P(\mathcal B)\le 2^{k C_1+n\xi}Q(\mathcal B)+2^{-\Omega_\xi(n)}.
```

Combined with (6) this forces $`\liminf k/n\ge A_*/C_1`$ by letting $`\xi`$ decrease to zero. The same conclusion for arbitrary lengths follows by applying the argument to any subsequence with bounded ratio. A mere average divergence bound on the event bit would lose the conclusion because the probability on the left of (6) can itself vanish.

## Operating with one-sided evidence

For any of the regular incidence tasks let

```math
Q_b(R)=\min_{0\le t\le1}\{D(t)+[R-bt]_+\}.
```

Take $`d_2/2\lt R\lt c/2`$ satisfying the [one-bit condition](i20-value-boundary.md#when-one-feedback-bit-suffices)

```math
\min_i Q_{d_i}(R)\gt D(R/c). \qquad (7)
```

Bob wants Alice to try both reports if $`e\le nR/c`$, an event of probability $`p_n=2^{-nD(R/c)+o(n)}`$. Otherwise he wants her to serve a designated primary alone. Let Alice's probability of choosing the pair be $`\gamma_n`$ on this rare event and $`\alpha_n`$ otherwise, using only a reverse test of the event with fresh noise. It suffices that

```math
\inf_n\gamma_n\gt0,\qquad \alpha_n=o(p_n). \qquad (8)
```

Alice sends **her own** decision in a forward header bit so Bob always uses the correct race. The payload has $`\lceil n^2 2^{nR}\rceil`$ possible values. By [the exponential race](i20-value-boundary.md#successes-optimized-separately-with-the-mask-hidden), conditional on a rare mask the pair rule fails to agree with its ideal product target with probability at most $`1/n^2`$. The primary rule run alone has unconditional disagreement at most $`u_n=2^{-n\min_i Q_{d_i}(R)+o(n)}=o(p_n)`$. Both are uniform in every input. In that race the ideal report is drawn before seeing the mask, and agreement compares the actual word to a target word. For each alternative one can couple to the appropriate ideal row on each chosen branch, using fresh race randomness independent of the trigger. Disagreement bounds therefore control TV after averaging.

The primary has overlap at least $`1-u_n-\gamma_n p_n/n^2-\alpha_n`$. The other has overlap at least $`\gamma_n p_n(1-1/n^2)`$. Their sum strictly exceeds one eventually. A missed trigger does not incur a separate primary failure cost since the default rule serves the primary. Mix the two primary orientations by a common coin so the lower bounds strictly exceed the desired positive floors summing to one. This is possible because the two orientation endpoints approach one and zero and have the same positive surplus. Overlap is concave under mixing. The clocks and orientation coin induce a distribution on finitely many strategy pairs at each length. Approximate with a sufficiently long uniform bit seed to keep the strict slack, even though it may be exponentially small.

**Unequal supports.** Choose $u,v$ and an output set with positive mass under $`W_u`$ and zero under $`W_v`$, switching the order if necessary. Send $u$ on rare masks and $v$ otherwise. Alice takes the pair branch only for that output set. One use gives (8). Neither zero-error transmission of a balanced bit nor repetition is needed. For instance a channel with rows $`(1,0)`$ and $`(1/2,1/2)`$ works although every finite pair of repeated codewords has intersecting support.

**Common support with distinct rows.** Choose $u,v$ maximizing $`D_{\rm KL}(W_u\Vert W_v)=C_1`$. Send $k$ copies of $u$ on a rare mask and of $v$ otherwise. Alice chooses the pair when the sum of log likelihood ratios exceeds $`k(C_1-\xi)`$. Then $`\gamma_n\to1`$ by the law of large numbers while $`\alpha_n\le2^{-k(C_1-\xi)}`$ by likelihood comparison. Thus any $`\rho\gt D(R/c)/C_1`$ suffices by choosing $`\xi\gt0`$ small and $`k=\lceil n\rho\rceil`$.

For equal deterministic reports, (7) holds for $R$ just above $`2d/3`$. In fact the minimizer for $`Q_d(2d/3)`$ is two thirds since $`2^d/(1+2^d)\ge2/3`$. Its value is $`A_*`$, and $`D(R/(2d))`$ decreases strictly as $R$ increases near this point while $`Q_d`$ is nondecreasing. Taking limits gives the upper bound in (1). More explicitly, use a sequence of rates decreasing to the forward endpoint and reverse rates tending to the claimed infimum. For each pair the literal guarantees hold at all sufficiently large lengths. Switch to the next pair only beyond its own cutoff. This gives the stated rates with sublinear overhead and keeps the literal inequalities.

## Separate-event and asymmetric controls

For the two ternary uniform-other reports let $`d=\log_2(3/2)`$. Each advance event on either report is free by answering singletons on different reveals, complementing and lifting over coordinates. At $`R=7d/10`$ the [parent inequalities](i20-value-boundary.md#controls) verify (7) and strictly violate (4). Thus one use with unequal supports works, while common-support channels need a non-sublinear number of uses. For distinct common-support rows, a linear number suffices. The same conclusions hold for the asymmetric five-bit and six-bit deterministic reports at $`R=4`$. The exact formula (1) concerns the equal deterministic endpoint only.

The separation depends on two literal marginal constraints. It is consistent with the [fixed-error single-report bound](i20-value-feedback.md#sublinear-feedback) at `5bc7d54cc`. There a sublinear noiseless feedback transcript can be guessed at subexponential loss. Here misses and false alarms enter differently because an exponentially small surplus in one validity probability can offset a deficit in the other.

## Comparisons and checks

[Berlin, Nakiboğlu, Rimoldi and Telatar, v3, equations (4)–(5) and the confirmation discussion](https://arxiv.org/pdf/cs/0610145v3#page=2) describe the maximum ordered row divergence and the Yamamoto–Itoh test in variable-length coding with feedback. Here the reverse block has fixed length, there is only one forward message, and a comparison of two mask regimes forces the likelihood requirement (6). The proof uses a direct product likelihood estimate. No claim of priority or independent review.

[Python](i20-value-noisy.py) checks 216 nested-mask instances with two reverse uses of a binary symmetric channel of crossover $`1/4`$ and observation-dependent reverse inputs. In 55 cases using reverse samples from the finer mask strictly increases coarse failure. Exact binomial arithmetic also verifies strict literal half-overlap slack at length 3,000 for binary deterministic alternatives with 2,124 forward bits. The two feedback controls use a single certifying channel use and 660 symmetric uses respectively. This checks sufficient probability inequalities, without generating the exponential forward code.

[Lean](i20-value-noisy.lean) proves the finite event likelihood transfer outside an exceptional set and the two-branch surplus arithmetic. Both results use only `propext`, `Classical.choice` and `Quot.sound`. The nested counts, concentration, rate limits and construction are handwritten. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-noisy.py
file="$PWD/metrics/information-dec20/i20-value-noisy.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

Reopen for a full tradeoff away from the deterministic informed endpoint or when reverse length may be chosen adaptively. The support classification here applies to the specified first-order separations.
