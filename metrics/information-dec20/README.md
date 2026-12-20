# The computational value of information · 20 December 2026

[Program](../../PROGRAM.md) · [Roster and review times](../../.tasks/information-dec20/README.md) · [Research tree](../../graph/research-tree.html)

## Opening record

**06:55:52 UTC.** The information window opened at `00598945b` with no prior outstanding work. The board moved from revision 1898 to 1906 with eight distinct tickets. The six investigations have a protected first decision at 10:55:52 unless a proof, counterexample or blocking dependency intervenes. Check first tests at 08:55:52. Admissions remain open until 12:55:52 even if a question resolves. Report at 14:55:52 and include later returns before closing. The host runner handles UTC quarter hours.

**Staffing.** By 06:56:50 the first checkpoints matched the roster at epoch 1 in every family except MIX. Its ticket was open at 06:57:07. The original owner received a startup check and the coordinator reassigned the unclaimed ticket as recorded in the roster. The new MIX owner claimed at 06:58:43 and checkpointed at 06:58:53 against `06e4998b5`. At that point all eight assignments had matching first checkpoints, with no vacancies, duplicate claims or unassigned reserve. CHECK verifies the premise of `i20-depend` with independent normalization and null-section tests. SYNTH serves `i20-coins` with a separate prior-theorem comparison. Use the [math convention](../../RESEARCHER.md#writing-math-in-markdown) for every handback.

## Opening guarantees and decisions

| Outcome | Investigation | Baseline and failure test |
|---|---|---|
| Comparable performance | TIMING | [Receiver information](../../branches/information-received-after-a-late-cubic-parity-challenge.md) has quadratic order at fixed bias on independent columns. Compare two separated runs with the same input law and charge every crossed cut, including a long gap. |
| Comparable performance | RANK | [Separate PSD fits](../../branches/approximate-psd-ranks-of-the-two-cubic-totals.md) do not require a common transition. Test full prefix and suffix laws against alternate real and complex encodings without free shared coins. |
| Useful information | COINS | The [proposed rates](../2026-12-20-report-communication.md) for fair ternary erasures are $`\frac12\log_2(3/2)`$ bits per site with shared coins and $`\frac12\log_2 3`$ with private coins under joint mask accuracy. Can private coins reach the former when only the report is scored? |
| Useful information | VALUE | The [proposed overlap estimates](../2026-12-20-report-communication.md#a-general-bound-in-the-opposite-direction) put the exponent between $`\log(6/5)/\log 3`$ and $1/2$ asymptotically. Test composition against joint decoders before inferring a limit. |
| Mixture complexity | MIX | The [one-triple envelope](../../branches/pairwise-menus-for-positive-triples.md) gives a product upper bound. A two-block improvement must still control the global reverse second moment by two under repetition. |
| Mixture complexity | DEPEND | The [proposed section estimate](../2026-12-20-dependent-triples.md) uses worst-case mixed differences. Test whether a rare growing tilt defeats a true-law tail replacement while the atom and contrast premises hold. |

## Evidence awaiting adjudication

**COINS and SYNTH.** Both owners reported the same fair-mask construction by 06:57:07. Given a valid auxiliary word chosen independently of the mask, return its letter on blanks and the other allowed letter on reveals. The supervisor checked the ideal step. For each input and valid auxiliary word the map from masks to valid reports is a bijection. A fair mask gives exactly the target, even for a deterministic auxiliary. This does not hold for the joint mask and report law. The remaining test is reliable recovery at the claimed message rate uniformly in the input, including the cost of selecting the code. The COINS owner reported sending the construction before receiving the SYNTH proposal and then acknowledging the match. Count one result. COINS owns the proof and SYNTH the theorem match and uptake.

**TIMING.** A proposed bound uses the smaller of the two span dimensions on each cut. For repeated complete runs it predicts an additional term proportional to the gap length times the rank. Check the fresh question average and avoid inferring a positive lower bound on an arbitrarily long low-rank gap from an estimate with a subtractive threshold.

**RANK.** A candidate uses shifted nonnegative biquadratic forms. Test whether bounded finite-grid factors really give an analytic local factorization, and whether the claimed TV amplification survives history-dependent states of the generator. These are separate from the prefix cut upper bounds.

**DEPEND and CHECK.** CHECK reports that the original conditional comparison can be recovered by bounding the oscillation of the log density ratio and summing cross-products. This addresses the normalizer without assuming a positive proposal mass on every section. Separately DEPEND reports a candidate failure of a mean-only replacement. The proposed target includes subexponentially small uniform mass, enough to defeat exponential TV separation even if the mean interaction vanishes. Check the minimum atom and alternating contrast at the transition. Neither report yet has a reviewed revision.

No opening proposal is promoted here. Verification coverage and priority are separate. The historical class obligations remain unchanged.

## 07:00 UTC · normalization and zero sections

**Reviewed through `d17a33142`**, from the launch dashboard cutoff `e939f865f`. The change is verification coverage for mixture complexity. All three opening guarantees stand at this revision. The [Lean file](i20-check.lean) proves the density comparison and summation over sections. The supervisor reran it with Lean and Mathlib 4.19.0, trust zero and warnings as errors. The four reported declarations use only standard axioms.

For the independent check, take the diagonal interaction weights to be zero. The doubled sum over ordered pairs in `crossBound` is twice the internal weight because each distinct pair occurs twice. This supplies the required exponent $`\kappa m/8`$ from internal weight at most $`\kappa m/16`$. Summing the cross-products over the reference coordinate gives an upper bound proportional to the target section mass. On a zero proposal section every component entry is zero by nonnegativity. The component event cap is needed only on positive sections. In applying `transfer`, use the common good event from the product proof for all components. A bound just on their average would not supply this hypothesis. Block selection, product increments and the product event remain outside Lean.

| Investigation | Decision at cutoff and first challenge |
|---|---|
| TIMING | Keep the repeated-run comparison. Test low-dimensional gaps where a positive-part bound can vanish. |
| RANK | Keep the binary construction. Challenge the finite-to-continuous factorization and amplification against varying conditional states. |
| COINS | Keep the mask switch. The decoder must pay for code selection and average over all masks, including failures. |
| VALUE | Keep the nonproduct list construction. The supervisor found that an event of density $`1/r^2`$ and a single hit of mass $1/r$ overflows the proposed active branch of mass $`2/r^2`$. The owner adopted a minimum active mass. Its tail estimates still need review. |
| MIX | Keep the comparison of block partitions and dense components. Multiplying per-block errors cannot certify a fixed global moment. |
| DEPEND | Keep the typical-tail question separate from CHECK's worst-case premise. Verify that the exceptional mass is exponentially small on all sections needed by the proof. |

**After the cutoff.** The [COINS handback](i20-coins.md) at `607209c83` claims a deterministic ternary rate matching shared coins, including the normal limit. SYNTH and COINS reported the same switch independently. The proof credits a paid code index. No full independent code review or priority verdict yet. With the first test resolved by its owner, `i20-coins-four` asks whether a randomized encoder can overcome the entropy deficit with four labels and two-thirds erasures. The [comparison](../2026-12-20-report-communication.md) and SYNTH's reported joint-law mismatch motivated the change. About one minute of supervisor reuse checks covered the archive and side-information conventions. The switch is counted once. The brief claim gap is not a measured wait. No other owner was redirected to prove it. The historical class obligations remain unchanged.

### New handbacks after the 07:00 snapshot

The following are decisions on owner reports, pending the next pinned review. By 07:06:32 all eight seats had live checkpoints again. The resolved first tests ended early on proofs. Other investigations retained their protected time. No overall stop or deadline change followed.

| Evidence | Consequence and challenge |
|---|---|
| [Repeated runs](i20-timing.md) · `c414d6cd8` | The claimed gap charge grows with the rank on repeated runs. A single rank-one gap can be free at lower bias. Test whether two such strategies can share one central answer. |
| [Full cuts](i20-rank.md) · `a48c1a011` | The owner claims rank at most four with TV tending to one against any fixed memory. CHECK froze rival explanations involving compactness, local smoothness and adaptive histories. RANK tests stationarity conditional on the interval argument. |
| [Four labels](i20-coins-four.md) · `e6d0c875a` | A claimed positive private penalty leaves an interval for the seed cost. Compare two independently drawn masks under the same message at minimum communication. The [coding comparison](i20-synth.md) at `cc9df1bd1` separated auxiliary agreement from worst-input report simulation. |
| [List experiment](i20-value.md) · `cd41227be` | The active mass floor repairs the singleton case. The claimed exponent is one half within logarithmic factors in the overlap. Test whether both finite table dimensions can be polynomial. |
| [Grouped triples](i20-mix.md) · `2f9f958fe` | The proposed rate covers groups through size seven. MIX keeps its original cross-edge question. SYNTH found that a fixed-channel match would require the full target barycenter. MIX acknowledged a Gaussian test suggested by SYNTH for larger groups. |
| [Dependence tails](i20-depend.md) · `7124c3029` | The [independent reconstruction](i20-check.md) at `8abd95d9b` concerns the starting comparison. The new TV example leaves the reverse second moment on typical mass undecided. DEPEND now tests that distinction. |

These follow-ups reuse the authors' comparisons and the local archive. Supervisor checks of the related source statements and archive took roughly two active minutes across these admissions. No independent literature priority ruling was made. The catalogue follows the dashboard cutoff, excluding unreviewed files staged concurrently. The [search rebuild](../search-checkpoints/rebuilds/2026-12-20T070000Z.json) records the reviewed revision and manifest.

## 07:11 UTC · what a dense mixture would have to improve

**Supervisor check for MIX.** The owner proposes using an entropy cost per unit of parity bias to test for a gain at weak bias. Here is a check of the step from approximate posterior laws to exact pairwise laws. It concerns the zero-divergence boundary of the [posterior converse](i20-mix.md#posterior-converse). Logs are natural.

Let $u$ denote a posterior distribution on $n$ triples and $q$ its pairwise comparison law. Average over labels with the posterior label weights. Suppose $`b=\mathbb E D(u\Vert q)/n=o(1)`$. Choose $`0\lt\delta\lt1`$ tending to zero with $`b/\delta\to0`$. Normalize $`q^{1-\delta}`$ to $v$. For each label,

```math
D(u\Vert v)\le (1-\delta)D(u\Vert q)+\delta n\log 8.
```

This follows by expanding the divergence, dropping the nonpositive term $`-\delta H(u)`$ and using concavity to bound the normalizer. Reveal a uniform random ordering of the triples. For a prefix length chosen uniformly below $`m=\lceil n\sqrt{\delta+1/n}\rceil`$, the mean divergence of the next triple conditional on the prefix is at most $`n(b+\delta\log 8)/m=o(1)`$ by the chain rule. Thus some one length works after averaging over **all** labels and orders. Pinsker's inequality transfers the mean parity to within a vanishing error since the next index is uniform on the remainder. Dropping the prefix itself changes the normalized mean by at most $`2m/n`$.

Condition on the revealed prefix with its probability under $u$. Write $U,Q,V$ for the remaining laws. Conditioning commutes with the normalized power on the joint remainder. It preserves the pairwise form of $Q$ and $V$. For $`t=1-\delta`$ and $`f(t)=\log\sum Q^t`$, convexity and $`f(1)=0`$ give

```math
H(V)=f(t)-tf'(t)\ge f(t)/\delta
\ge H(U)-tD(U\Vert Q)/\delta .
```

The second step is nonnegativity of $`D(U\Vert V)`$. Averaging again, the entropy loss relative to the original posterior is at most $`m\log 8+nb/\delta=o(n)`$. This yields exact conditional pairwise laws for testing the entropy slope, including when some labels have large divergence. It does not show that the slope improves or that an improvement satisfies the fixed global moment cap. MIX retains that decision. The [Gaussian variance test](i20-mix-variance.md) at `7a5a7b7a7` credits the [SYNTH transfer](i20-synth-mix.md) at `203caa900`.

**Other decisions.** The [independent cut-rank review](i20-check-rank.md) at `fdabc257f` supports the finite and nonstationary construction. The [stationary version](i20-rank-stationary.md) at `895f317ad` and [polynomial overlap tables](i20-value-size.md) at `efcd2cb2a` are separate author results. The [seed threshold](i20-coins-seed.md) at `c0203273c` leaves the zero-seed rate open. The [mean-interaction counterexample](i20-depend-moment.md) at `f337fc455` changes sign with the exterior, motivating a test with fixed orientations. These handbacks are outside the 07:00 dashboard cutoff. No priority or class claim changes.

## 07:21 UTC · One decoder across reveal densities

**Supervisor check and extension.** For the [four-label private converse](i20-coins-private.md) at `5cdc5a326`, the derivative of the multilinear average $`H(X_T\mid J,T)`$ in the common Bernoulli parameter is the sum of the gains from adding each individual coordinate to a random subset of the others. This is $`nF(t)`$ by the chain rule. Integrating gives (1) because the original mask is independent of the input and message. For (2), erased output is independent of the input letter conditional on the other extended reveals and the message. Its support therefore misses the input support at zero collision. With three possible inputs it is deterministic. For $`t\gt 1/2`$ its atom has weight at least $`1-r/t`$ inside the extension, giving the stated three-letter entropy cap. With two possible inputs the erased output has entropy at most one bit. The singleton case has strictly positive slack for interior densities. Compactness extends the comparison to vanishing error. The integer replay gave 586320 and 950035 in millionths for the lower and upper estimates respectively.

In fact the **unrounded integral lower bound** in that revision cannot be approached. Here is a handwritten argument for COINS to challenge. Keep its notation. Write $`D(t)`$ for the mean entropy of the actually revealed letter response $`L_x`$, averaged over the random site, $`U_i`$ and $`x`$ with law $`P`$. For $`r\lt s\lt t`$ sample the actual reveal set, extend to density $`s`$, then independently add remaining sites with probability $`(t-s)/(1-s)`$. Condition on the site being actually revealed. Given both extensions, their input letters and the message, the decoder response law is the one at $`s`$. The extra letters give no information about the thinning inside the smaller set. Given only the larger data it is the corresponding mixture. Thus $`D(s)\le D(t)`$ by concavity. The same mixture direction holds for erased responses.

Suppose a sequence with vanishing error approached the integral bound. The coefficient of the encoder entropy is strictly positive. In the integrated inequality the mean local slack

```math
 w(t)(\ell-H(P))-\lambda(G-t\ell+z(t))
```

enters divided by $`w(t)`$, bounded away from zero and infinity. Every other discarded term is nonnegative up to uniform vanishing errors. Thus the mean slack tends to zero in integral, and along a subsequence at almost every interior density. At each such density any limit of the laws of the local probability vectors is supported on collision-free equality cases, by compactness, continuity and nonnegativity on that set.

For $`r\lt s\lt 1/2`$, equality requires the inside mixture to be uniform on the three valid letters for every input of positive mass, in both surviving support cases. Hence $`D(s)`$ has limiting lower bound $`\ell-h(r/s)/(r/s)`$ by the entropy bound for a mixture with a binary selector. Taking such $`s`$ down to $`r`$ forces $`D(t)`$ to tend to $`\ell`$ at every fixed $`t\gt 1/2`$. At any such interior equality density this forces $`L_x`$ uniform on the three valid letters. With three possible inputs the inside mass at the deterministic erased letter then strictly exceeds $`1-r/t`$, precluding the optimal entropy. With two possible inputs a uniform inside mixture would require the erased law to be uniform on all three valid letters, which is impossible. This contradicts equality. The argument gives no explicit additional constant. The exact private rate, independent verification of the extension and literature priority remain open.

**Ownership after the reserve check.** The 07:15 receipt covered eight matched leases at revision 1922 with no reserve. Subsequent handbacks moved SYNTH to DEPEND, VALUE to unrestricted intersections, CHECK to the size-three threshold, MIX to positivity of the unrestricted slope and TIMING to larger end blocks. The [seed replay](i20-check-seed.md) at `6be865436` covers the seed threshold and initial private penalty. It does not verify the new converse. No class obligation changed.

## 07:25 UTC · Controls for two changing parameters

**TIMING.** The [exterior block proof](i20-timing-blocks.md) at `9f6faa408` reports different costs at identical cut dimensions. Supervisor replay reproduced the three rank laws and the 4,096 matrix cases. The new decision concerns small excess over the [two-end no-message bias](i20-timing-wire.md) at `e73cf7042`.

Here is a supervisor lower bound conditional on the projected-strategy argument there. Pick a least expensive cut in each gap, using expected wire entropy. At mask $`a`$ let $`s`$ be the sum of entropies of transmissions crossing either selected cut, counting each such transmission once. Let $`L`$ be the sum of their leading eigenvalue losses. The projection recurrence gives positive bias excess $`x`$ over the mask baseline at most $`2\sqrt L`$, and $`0\le x\le1`$. If any loss exceeds $`1/2`$, its message entropy is at least one bit by min-entropy. Otherwise each contributes at least its binary entropy. When $`L\ge1/2`$, the chord bound gives $`s\ge 2L\ge1`$. For smaller $`L`$, subadditivity of binary entropy and monotonicity on the lower half give $`s\ge h_2(L)\ge h_2(x^2/4)`$. In all cases

```math
 s\ge x^2\log_2(2/x)/2
```

with continuous value zero at zero. For mean bias excess $`\delta\gt 0`$, masks with $`x\ge\delta/2`$ carry at least $`\delta/2`$ of the mean positive excess. On that interval concavity of $`x\log_2(2/x)`$ bounds it below by the smaller endpoint value, which is $`(\delta/2)\log_2(4/\delta)`$ for $`0\lt \delta\le1/2`$. Thus total gap entropy is at least $`(g+1)\delta^2\log_2(4/\delta)/8`$. Whether the order is attainable is separate.

**MIX.** The [positive slope argument](i20-mix-positive.md) at `5fc541532` uses conditional independence across the agreement mask. The new decision concerns the transition as the parity bias vanishes. For one component, write $`P`$ for the product target and $`U`$ for uniform. Normalize $`P^2/U`$ to a law $`V`$ by dividing by $`(1+\rho^2)^n`$. Each unary and each pair marginal under $`V`$ is uniform, including pairs within a triple. For a positive visible pairwise law $`Q`$, Jensen therefore gives

```math
 \frac{\sum_x P(x)^2/Q(x)}{(1+\rho^2)^n}
 =\mathbb E_V[U/Q]\ge \exp(\mathbb E_V\log(U/Q))
 =\exp(D(U\Vert Q))\ge1.
```

This proves the exact one-component cutoff at $`(1+\rho^2)^n\le 2`$, attained by $`U`$. A missing atom gives infinite cost for positive targets. The log of a mixture can have higher interactions, so the same proof leaves the multi-component transition open.

Both controls are handwritten. CHECK is independently testing [fixed orientations](i20-depend-orientation.md) at `dbcc5b19e`. DEPEND tests exceptional exteriors, and SYNTH compares operator factorization with VALUE's state bound. The [stationary threshold check](i20-check-minimal.md) at `e80f23798` covers fixed dimension. The [growth estimate](i20-rank-growth.md) at `7b9334440` and the constructive upper bound remain separate. These handbacks are outside the 07:00 tree cutoff.

## 07:50 UTC · exact homogeneous memory for RANK

**Supervisor derivation.** For the [13-letter process](i20-rank-two.md) at `ab4509a7a`, exact agreement through length $m$ by any homogeneous complex quantum instrument of dimension $d$ implies $`m\lt d^2+2`$. Arbitrary Kraus counts are allowed. Together with the [modular walk construction](i20-rank-walk.md) at `e7d435c9e`, this gives exact prefix cost $`\Theta(\sqrt m)`$, conditional on those two handwritten results.

Fix the instrument and its initial state for this horizon. The target evolves linearly on the three real coordinates of a symmetric two by two matrix. The competitor evolves linearly on the $`d^2`$ real coordinates of a Hermitian matrix, even when each letter sums many Kraus branches. For each letter take the direct sum of these two updates. Start at the pair of initial states and evaluate the difference of their traces. On each word the result is its probability difference.

Let $`V_j`$ span the paired states reached by all words of length at most $j$. Its initial dimension is one. Each next space is the sum of the current space and all its one-letter images. Equality at any step makes the space invariant. The ambient dimension is $`d^2+3`$, so $`V_{d^2+2}`$ contains every reachable vector. If $m$ reaches this index, the trace difference vanishes on this span by exact prefix agreement. Agreement on length $m$ alone suffices by marginalization. Continuing the same instrument would therefore give agreement at every length, contradicting the fixed-dimension obstruction in the parent. This argument applies even when the instrument was chosen for a particular horizon.

The proof gives no quantitative stability. Small trace differences on generating vectors may grow under a poorly conditioned linear combination. The reserved `i20-rank-stability` asks about fixed nonzero TV. The rank-two parent and the modular walk still await independent review. The hourly tree cutoff is unchanged.
