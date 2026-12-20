# Restoring report TV after sparse changes and enforcing exact support

**COINS · i20-coins-regular · 20 December 2026.** The [regularized finite test (2)–(3)](i20-coins-conversion.md#a-finite-test-charging-both-resources) at `e42652db9` can require **zero mass on all forbidden input-report pairs** without changing its vanishing-error rates when observation rows have equal or disjoint supports. This includes all strictly positive observation channels. The test still allows error in the probabilities of the allowed reports. It is the full untruncated auxiliary kernel that obeys the support constraint. Operational decoding can still err.

A separate step works for arbitrary observations. If Bob can change a vanishing fraction of letters to enforce support, knowing which changes were made, a small random sample of state letters lets him recover worst-input report TV after the changes. A bound on Hamming error alone would not do this.

## Model and criterion

Use finite state, observation and report alphabets $`\mathcal X,\mathcal Y,\mathcal Z`$. Bob has product observations from $A$ given Alice's input word. They have independent private coins and an independent shared seed. Alice sends one fixed-length message without feedback. Bob produces a reusable report before any questions. All errors are maximum over input words of TV to the product report channel $B$, averaging the observation and coins. Put $`E=\{(x,z):B_x(z)\gt0\}`$. A valid word has all pairs in $E$.

Recall the auxiliary test on length $n$. Write $x,y,z$ for **words** when indexing kernels, abbreviate the product target by $`B_x`$, and take finite kernels $`P_x(u),Q_y(u),V_{uy}(z)`$. Draw $U$ from $P$ independently of observations given the input, and let $V$ be a decoder with that auxiliary. Use

```math
D_{xu}(z)=\sum_y A_x(y)V_{uy}(z).
```

At budgets $`b,s`$ in bits choose integer allocations $`0\le a_{xu}\le b`$, and retain joint masses passing both tests

```math
P_x(u)\le2^{b-a_{xu}} Q_y(u),\qquad D_{xu}(z)\le 2^{s+a_{xu}} B_x(z). \qquad (1)
```

The required overlap of the retained report subdistribution with the target tends to one uniformly over inputs. The earlier theorem says this is equivalent to operational achievability with the same rates, allowing sublinear overhead.

**Claim.** Suppose any two observation rows have equal supports or disjoint supports. Then one may additionally require

```math
P_x(u)D_{xu}(z)=0\quad\text{whenever } B_x(z)=0 . \qquad (2)
```

The same kernels satisfy the approximate version of the information charges for each block prior,

```math
I(X^n;U\mid Y^n)\le b+o(n),\quad I(X^n;U\mid Y^n)+I(Z^n;U\mid X^n)\le b+s+o(n)
```

for the original code budgets. Here $`Z^n`$ denotes the modified report. These inequalities will be proved directly. **Exact equality of the output probabilities is a stronger question.**

## Step 1. Lists of valid letters

Start from an operational code with message length $b$, seed length $s$ and maximum error $`\epsilon_n\to0`$. Denote the message and seed together by $J$, and the original report by $O$. Under any sequence of word priors we can adjoin lists $`W=(W_1,\ldots,W_n)`$, deterministic given $`X^n,J`$, with the following properties.

- Each list is nonempty and contains only valid letters for the true input, on every supported input and auxiliary pair.
- $`H(W\mid J,Y^n)=o(n)`$.
- The expected fraction of $`i`$ for which $`O_i\notin W_i`$ tends to zero.

The last two bounds can be made uniform in the prior, with the lists chosen separately. We give the proof because a per-site estimate with no joint entropy guarantee would not suffice.

The observation support class is known from either the state or the observation. Within each class independently refine the observation as in [the full-support note](i20-coins-regular-support.md#an-observation-refinement-and-a-product-inequality) at `0d4159ffd`. Specifically, fix a small $`\delta\gt0`$, subtract $`\delta`$ times the uniform law on that row support and divide by $`1-\delta`$ to obtain $T$ given the state. Keep $T$ except with probability $`\delta`$, when a uniform letter from the same support is drawn. This produces the original observation. Use independent refinements at the sites. The conditional joint law of each refined and degraded letter given its input has full support within its class.

For a uniform independent site $i$ and fixed $z$ in the report alphabet let

```math
g_z=\Pr(O_i=z\mid i,J,Y^n),\quad D_z=\mathbb E[g_z\mid i,J,X^n],\quad H_z=\mathbb E[g_z\mid i,J,T^n].
```

These are single-site probabilities, distinguished from the word kernel by their subscripts. The degradation is input-independent given $`T^n`$. Thus $`\mathbb E[H_z\mid i,J,X^n]=D_z`$. Also for $`v\gt0`$ the [reverse product estimate](i20-coins-regular-support.md#an-observation-refinement-and-a-product-inequality) gives some fixed $`c\ge1`$ such that

```math
v\ge \mathbb E[g_z\mathbf1_{H_z\le v}] \ge\big(\mathbb E[D_z\mathbf1_{H_z\le v}]\big)^c. \qquad (3)
```

Indeed condition first on the input, site and $J$, apply the estimate to the indicator on refined observations and the function on degraded observations, then use Jensen. Only finitely many classes occur, so the exponent can be chosen uniformly. The source of the product estimate is [Mossel, Oleszkiewicz and Sen, v5, Corollary 6.4](https://arxiv.org/pdf/1108.1210v5#page=15).

Take a weak subsequential limit of the finite vectors of $D,H$ and the true input letter. In this limit $`D_z=0`$ implies $`H_z=0`$ almost surely by the conditional mean identity. The converse follows from (3) by taking open thresholds and then $`v\downarrow0`$. Moreover $`D_z=0`$ almost surely for forbidden $z$, since the original mean violation is at most $`\epsilon_n`$. Hence the limiting positive sets agree and are valid.

In finite words take letters above a small positive threshold in $D$, delete any forbidden ones and use an arbitrary valid singleton if needed. Predict the list by thresholding $H$ alone. Choose the threshold away from the atoms of the limiting coordinates and below $`1/|\mathcal Z|`$. By taking it sufficiently small the disagreement probability can be made arbitrarily small along the subsequence. The expected dropped report mass is at most the threshold times $`|\mathcal Z|`$ plus $`\epsilon_n`$. A mismatch indicator, the bounded list alphabet and conditional subadditivity now bound $`H(W\mid J,T^n)/n`$ by an arbitrarily small number. Changing back to $`Y^n`$ adds at most $`h_2(\delta)+\delta\log_2|\mathcal Y|`$ per letter by disclosing the replacement mask and overwritten values. This proves the list claims. More formally, a sequence of priors keeping the infimum of the sum of the two normalized losses bounded away from zero would contradict the subsequence argument with sufficiently small fixed $`\delta`$.

Give the lists to the auxiliary decoder, which replaces an out-of-list report letter by the first listed letter. Write $`O'`$ for this valid word. It differs from $O$ at $`o(n)`$ sites in expectation. We have not yet shown that $`O'`$ has small TV error.

## Step 2. Auditing changes and replacing a few input groups

This step uses no assumption on $A$. It uses only a coupling of the original and valid reports, both available to the decoder, and the stated mean number of changes.

For each empirical input distribution choose the lists for the uniform prior on that input type class. Introduce an independent uniform permutation $`\sigma`$ into the auxiliary. Apply the entire construction in permuted order, then undo the permutation on output. For each fixed original input this realizes the uniform type-class average. Work in the permuted order until the end of the step.

Let $`\tau n`$ bound the expected number of changes, uniformly over the original inputs, with $`\tau\to0`$. Choose $`\rho\to0`$ so slowly that $`2\tau\le \rho^4`$ and $`n\rho\to\infty`$. Set $`m=\lceil n\rho\rceil`$. All positions described next, with their true input letters, are included in the auxiliary. Their number is $`O(m)`$, so this additional description except for the permutation takes $`o(n)`$ bits, by coding the sets by cardinality and rank and then listing the letters.

- For any input letter appearing fewer than $`2m`$ times, replace all its reports by fresh independent target letters.
- For each other input letter $a$, reserve two disjoint groups of $m$ occurrences each, chosen deterministically from the input in permuted order. Call them the correction group and the smoothing group. The remaining positions are the core.
- Independently draw a uniform sample of $m$ positions without replacement from the **whole word** and disclose their input letters. Compute both reports without using this sample. On the core use $`O'`$.

For a frequent letter $a$ and an allowed report letter $z$ define

```math
d_i=\mathbf1_{\{i\text{ in core},\ X_i=a\}} (\mathbf1_{O'_i=z}-\mathbf1_{O_i=z}),\quad D=\sum_i d_i,\qquad \widehat D=\frac nm\sum_{i\text{ sampled}}d_i .
```

Only the estimate is needed by Bob. Conditional on the two reports and input it is unbiased, with variance for $`n\gt1`$

```math
\frac{n-m}{m(n-1)}\left(n\sum_i d_i^2-D^2\right)\le \frac nm\sum_i d_i^2 .
```

Thus the expected squared error is at most $`n\tau/\rho=o(m)`$. In each row round the estimates to integers on all but one allowed letter and choose the last to make the sum zero. With probability at least $`1-\epsilon_n`$ the original word was valid, so the true changes also sum to zero in every row. On that event the total absolute estimation error after rounding is $`o(\sqrt m)`$ in expectation with the event indicator included, by the finite number of cells and Cauchy-Schwarz. This statement does not condition the sample on an outcome it influenced.

Generate fresh independent target reports in each reserved group. Subtract the rounded estimated change vector from the correction group counts. If feasible, realize the new counts in any order using allowed letters. Otherwise leave that group unchanged. Failure has probability tending to zero uniformly. Indeed the true total changes have expectation at most $`n\tau=o(m)`$, the estimates differ by $`o(\sqrt m)`$ in the sense above, and each positive target cell receives linearly many counts in its group with probability tending to one. There are finitely many cells with a fixed positive probability floor. The smoothing groups are untouched and independent of everything used in this correction.

**Smoothing the remaining error.** If $C$ is a multinomial count with $m$ trials and positive probabilities $`p_j`$, then for two unit vectors

```math
\mathrm{TV}(C+e_i,C+e_j)\le\frac12\sqrt{\frac{1/p_i+1/p_j}{m+1}}\quad(i\ne j).
```

Relative to the law with one more trial, the densities are $`c_i/((m+1)p_i)`$ and $`c_j/((m+1)p_j)`$ at count vector $c$. Apply Cauchy-Schwarz and compute the variance of their difference. Translations on the integer lattice and the triangle inequality extend the bound to any zero-sum integer shift at cost proportional to its absolute size divided by $`\sqrt m`$. For one allowed letter every zero-sum shift is zero.

Compare with keeping $O$ on the core and using all the fresh letters elsewhere. These reference counts are within $`\epsilon_n`$ in TV of the target by the original guarantee and independent replacements. Conditional on all data except the smoothing counts, the actual counts differ from these reference counts, outside the exceptional events, by just the true change minus the rounded estimate. The smoothing estimate and preceding mean error bound make the TV between the count laws vanish. Count invalidity and infeasible corrections as exceptional events in this comparison only. Every realized modified word is valid, including on exceptions.

Undo the permutation. Conditional on the original input, the law is invariant under every permutation preserving that input, by uniformity of $`\sigma`$. Orbits are precisely the joint input-report count classes. The target is invariant too, so TV on words equals TV on counts. This proves vanishing maximum row TV of the modified word $`Z^n`$.

## Step 3. Paying for the information

Include in $U$ the permutation, type, original seed and message $J$, lists $W$, the sample and the extra descriptions from Step 2. This is generated without seeing the actual observation. Bob's auxiliary kernel simulates both reports and the described modifications. The support requirement (2) holds by construction, including on atypical observations with positive probability.

For any prior on the original word let $`j=H(\mathrm{message}\mid X^n,\sigma,\mathrm{seed})`$ in bits. The permutation and seed together are independent of the input and observation. All the finite descriptions outside $J,W,\sigma$ take $`o(n)`$ bits. Under any such prior, forgetting $`\sigma`$ and conditioning just on the type, $J$ and permuted observations gives the same list entropy bound as in Step 1, because the permuted input is uniform given its type. Therefore

```math
I(X^n;U\mid Y^n)\le b-j+o(n).
```

The lists are deterministic given the permuted input and $J$. To bound the other charge it suffices to show $`I(Z^n;\sigma\mid X^n)=o(n)`$, since $`H(J\mid X^n,\sigma)=s+j`$. Given each permutation and input, the original report after undoing the permutation is TV-close to the product target. Its entropy given the input therefore changes by $`o(n)`$ on conditioning also on the permutation. The modified and original reports differ in $`o(n)`$ letters in expectation even with the permutation in the joint law. Their two corresponding conditional entropies differ by $`o(n)`$ by coding the mismatch indicators and changed letters in either direction. This proves the asserted information bounds without charging the entropy of the permutation as available free seed.

These information bounds alone would not justify an operational implementation at growing block sizes. We verify the two likelihood tests as well.

## Step 4. Paying for the likelihood tests

All negligible terms below can be chosen uniformly over original input words. Use an auxiliary proposal $Q$ given the observed word as follows.

1. Draw the same uniform permutation law, and guess the type uniformly over all types.
2. Guess the original seed and message uniformly over their fixed fields. For the lists use their conditional distribution given the proposed type, $J$ and permuted observed word under the uniform prior on that type class. Use any distribution on null cells.
3. Guess the remaining descriptions from their bounded fields, counting at most $`2^{o(n)}`$ choices. Decode malformed strings arbitrarily for the proposal. One may equivalently put independent uniform mass on the full padded description alphabet.

On the true law write $p$ for the conditional probability of the realized original message given the permuted input and seed. Except on an event of vanishing probability, $`-\log_2 p\le b+o(n)`$ by counting possible messages, for instance with overhead $`\lceil\sqrt n\rceil`$. The negative log of the list proposal is $`o(n)`$ with probability tending uniformly to one by Markov's inequality and the conditional entropy bound, since averaging the permutation realizes the uniform type prior for each original word. Cancelling permutation probabilities and using the bounded fields therefore gives

```math
\log_2(P_x(U)/Q_y(U))\le b+\log_2 p+o(n)
```

with uniformly vanishing failure probability.

For the other test, first look at the law $`P^\sigma_x`$ of the **modified** report given the input and permutation only. With uniformly high probability in the full experiment,

```math
P^\sigma_x(Z^n)\le 2^{o(n)} B_x(Z^n). \qquad (3a)
```

To see this, at fixed input and permutation remove original report atoms of density greater than two relative to the target, of total original mass at most $`2\epsilon_n`$. This removes forbidden original atoms as well. In the coupling of original and modified reports also remove pairs differing in more than $`o(n)`$ letters, choosing a threshold with vanishing failure probability **averaged over the permutation** by the expected Hamming bound. At any valid modified word, there are at most $`2^{o(n)}`$ neighboring original words left. Their target probabilities are each at most $`2^{o(n)}`$ times the modified word's target probability by the fixed positive atom floor on allowed letters. Hence the retained subdistribution has density bounded by $`2^{o(n)}`$ for every permutation. Wherever the original untrimmed modified law exceeds twice this bound, at least half its mass is removed. This proves (3a).

The actual conditional mass of a realized auxiliary given $`x,\sigma`$ is at least $`2^{-s}p/\binom{n}{m}`$. Indeed the lists and reserved positions are deterministic and the independent sample is uniform. Its contribution to the modified law cannot exceed the whole of $`P^\sigma_x`$. Thus by (3a)

```math
\log_2(D_{xU}(Z^n)/B_x(Z^n))\le s-\log_2 p+o(n)
```

with uniformly vanishing failure probability. The conditioning on the permutation in (3a) is essential to avoid charging $`\log_2(n!)`$ bits.

Take a common nonnegative integer overhead $`c_n=o(n)`$ covering all the preceding negligible likelihood terms and rounding, including the message tail. Use the allocation $`\lceil-\log_2 p\rceil+c_n`$ capped at the total available message budget $`b+3c_n+2`$. On negligible or null cells any legal choice suffices. Both tests (1) now hold together with probability tending uniformly to one using the original seed budget. The modified output law is TV-close to the target, so the retained overlap tends to one as claimed.

The converse implication is immediate from the [finite test](i20-coins-conversion.md#sufficiency), which ignores the extra support condition. The auxiliary alphabet is finite at each length. The column reduction in that test also preserves (2). The permutation here is part of a hypothetical auxiliary in the test. The coding theorem uses the test to produce a paid finite design, with no permutation supplied for free.

## Scope and checks

The argument establishes the exact **support** restriction for the operational test when observation supports are equal or disjoint. Neither the audit nor the likelihood truncation enforces exact masses on the remaining allowed cells. For general observation supports the [common-atom fallback](i20-coins-regular-fallback.md) supplies a valid fallback in its setting, but need not supply lists retaining most decoder letters. The unresolved issue in Step 1 is the reverse product bound when some refined observations rule out particular degraded observations.

[Python](i20-coins-regular-audit.py) checks 4,374 audit experiments by exact variance, 180 multinomial translations by their densities, and 256 word pairs under type symmetrization. [Lean](i20-coins-regular-audit.lean) checks `SparseAudit.population`, `smoothing` and `mass` using `propext`, `Classical.choice` and `Quot.sound`. The limit, entropy, TV and likelihood arguments are handwritten and await independent review. No priority claim is made.

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-audit.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-audit.lean)
```
