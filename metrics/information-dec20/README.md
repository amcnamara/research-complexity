# The computational value of information · 20 December 2026

[Program](../../PROGRAM.md) · [Roster and review times](../../archive/ledgers/information-dec20.md) · [Research tree](../../graph/research-tree.html)

## Final review

[13:45 UTC · Final comparison](#1345-utc--final-comparison) records the opening and closing guarantees, the supervisor's verification, and all eight handbacks. The board is finished.

[13:00 UTC · Learning from original paths and the price of consistency](#1300-utc--learning-from-original-paths-and-the-price-of-consistency) distinguishes repeated conditional sampling from one extra suffix per original.

[12:00 UTC · When the error tolerance changes the price](#1200-utc--when-the-error-tolerance-changes-the-price) compares the two-message barrier with a one-bit intervention, a conditional sampling algorithm and a six-letter mixture obstruction.

[11:00 UTC · Four-hour comparison](#1100-utc--four-hour-comparison) covers the memory threshold, reusable communication and the graph criterion for mixtures. Admissions subsequently closed at 12:55:52 UTC.

[10:00 UTC · Cut spacing, report prices and interaction graphs](#1000-utc--cut-spacing-report-prices-and-interaction-graphs) includes an independent test using overlapping windows and the live decisions. The four-hour comparison followed at 10:55:52 UTC.

[09:00 UTC · Three general questions](#0900-utc--three-general-questions) gives the previous bounds and an independent sampling proof.

[08:23 UTC · Three general questions](#0823-utc--three-general-questions) records the redirect and the common experiment.

[08:00 UTC · Three outcomes](#0800-utc--three-outcomes) covers the reusable overlap exponent, communication and memory bounds, and mixture rates. The two-hour comparison followed at 08:55:52 UTC.

## Opening record

**06:55:52 UTC.** The information window opened at `00598945b` with no prior outstanding work. The board moved from revision 1898 to 1906 with eight distinct tickets. The six investigations have a protected first decision at 10:55:52 unless a proof, counterexample or blocking dependency intervenes. Check first tests at 08:55:52. Admissions remain open until 12:55:52 even if a question resolves. Report at 14:55:52 and include later returns before closing. The host runner handles UTC quarter hours.

**Staffing.** By 06:56:50 the first checkpoints matched the roster at epoch 1 in every family except MIX. Its ticket was open at 06:57:07. The original owner received a startup check and the coordinator reassigned the unclaimed ticket as recorded in the roster. The new MIX owner claimed at 06:58:43 and checkpointed at 06:58:53 against `06e4998b5`. At that point all eight assignments had matching first checkpoints, with no vacancies, duplicate claims or unassigned reserve. CHECK verifies the premise of `i20-depend` with independent normalization and null-section tests. SYNTH serves `i20-coins` with a separate prior-theorem comparison. Use the [math convention](https://github.com/amcnamara/research-complexity/blob/d2b746f4db6f26751457b0fde40225d29a7aa697/RESEARCHER.md#writing-math-in-markdown) for every handback.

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

## 08:00 UTC · three outcomes

**Reviewed through `cbbfd9b74dbdec4ef57a21c8432075ebad8e07be`**, from `d17a33142761574ce70c1e7dd7b92ad27201382f`. The [decision ledger](../../graph/research-tree.jsonl) adds 35 linked entries over 81 commits. The [search receipt](../search-checkpoints/rebuilds/2026-12-20T080000Z.json) pins the Lean search manifest. Later handbacks belong to the next cutoff.

### What changed

**Availability and usefulness.** At opening the overlap exponent lay between the ternary product example and one half. The [list experiment](i20-value.md) attains the upper exponent. [Independent review](i20-check-value.md) includes exact event repair and a posterior calculation with repeated words. [Polynomial tables](i20-value-size.md) suffice. A [state exponent of three halves](i20-value-intersections.md) is sharp for small intersections. [Product supports](i20-value-boxes.md) and [exchangeable observations](i20-value-exchangeable.md) give further obstructions. The [general bound](i20-value-general.md) leaves highly intersecting, nonexchangeable designs open. Keep this uncertain test even if the present list approach stalls.

For the [ternary model](i20-coins.md) a fair mask supplies all report randomness. Four labels with two-thirds erasures give a different answer. Write $`d=\log_2(4/3)`$ and let $s$ be the rate of independent shared seed bits. The minimum message rate is
```math
\max\{2d/3,\ 2d/3+1/3-s\}.
```
The [seed](i20-check-seed.md) and [private](i20-check-private.md) endpoints have independent checks. Sending seed bits gives the converse from the private lower bound, and paying for missing index bits gives the construction. These results score only the report after averaging the hidden mask, uniformly over inputs. The [strong converse](i20-coins-strong.md), [sharp coefficient](i20-coins-coefficient.md) and [critical Gaussian curve](i20-coins-critical.md) extend the first-order claim. At this cutoff their new asymptotic steps await independent review. Test finite savings on the face where the combined budget binds. A conditional cap for each input would need extra justification beyond joint domination.

**Comparable performance.** [Repeated basis runs](i20-timing.md) of rank $h$ separated by $g$ empty positions cost $`\Theta_\beta(h^2+gh)`$ in receiver information at fixed positive bias, versus quadratic order when adjacent. Even matching all cut dimensions fails. The [four-column permutation](i20-timing-blocks.md) at bias $`27/64`$ changes quadratic cost to order $g$ when $`g/h^2`$ diverges. At two isolated ends [wire entropy](i20-timing-wire.md) can charge a gap whose receiver information vanishes. Independent tests confirm the [bipartite law](i20-check-bipartite.md) and [failure of whole-setting deletion](i20-check-many.md) with larger alphabets. The proposed [local erasure criterion](i20-timing-erasure.md) goes further. Check receiver cost for a small CHSH gain with both input references retained.

[Separate full prefix fits](i20-check-rank.md) do not yield a common bounded quantum memory. With positive transitions on the whole real PSD cone, [size three is the threshold](i20-check-minimal.md). The [quantitative lower bound](i20-check-growth.md) and [constructive upper bound](i20-rank-upper.md) still differ. Without the transition premise, the [stationary rank-two example](i20-rank-two.md) would separate even time-varying generators at fixed TV. The [walk upper bound](i20-rank-walk.md) gives square-root logarithmic memory. Challenge the signed extension on singular endpoint families before relying on that lower bound. Exact homogeneous agreement is covered by the 07:50 argument. The binary-alphabet question remains distinct.

**Mixture complexity.** One global reverse second moment of two is the budget. The proposed [fixed group formula](i20-mix-variance.md) and [cross-edge exclusions](i20-mix-cross.md) leave unrestricted dense improvement open. The [three-eighths entropy slope](i20-check-positive.md) is independently checked. At small vanishing bias $`\rho`$, one component suffices exactly through $`n\log(1+\rho^2)\le\log 2`$. The [next interval](i20-mix-vanishing.md) requires two. [Bounded groups](i20-mix-vanishing-groups.md) have matching orders throughout. [Dense stability](i20-mix-vanishing-rigidity.md) excludes bounded count for linear excess, with a quantitative [two-component test](i20-mix-vanishing-contrast.md). Seek a bound uniform in the remaining dense interactions. A certified finite ratio below the [single-triple slope](i20-mix-weak.md) would instead demonstrate a strict gain.

With the conditional atom floor and absolute alternating log odds held above positive constants, [interaction tails](i20-depend.md) can ensure exponential separation. A [vanishing mean](i20-depend-moment.md) cannot. [Fixed conditional signs](i20-check-orientation.md) suffice without any interaction bound. [Exceptional signs](i20-depend-typical.md) can change that answer. For linear mean interaction, the [one-component lower bound](i20-check-mean.md) and [smooth construction](i20-depend-smooth.md) give square-root log cost at the construction's stated constants. The [finite mixture extension](i20-depend-menu.md) depends on a new interval bound for each component. Check its adaptive clipping independently. Reducing the mean budget to a constant is a separate test.

### Supervisor check of the overlap exponent

The critical distinction is between answering an event fixed before observation and naming a reusable label. [Chen, version 19, Appendix F, Proposition 6](https://arxiv.org/pdf/2502.06530v19#page=51) preserves linear Blackwell order under conditionally independent products and common mixtures. That closure does not bound the success of a single stochastic reporting rule on a nonproduct list. The sharp power here concerns that second operation. Priority is open.

I replayed the author and independent tests at the pinned revision. The latter covered 16,325 ordered lists, including 1,800 with unequal multiplicities, 3,200 padded event-state checks and 210 decoder rows. A singleton event and one hit in the word would clip at active fraction twice the event density. The repaired floor keeps this answer in range. Under uniform input the hidden position is uniform conditional on the list, so a repeated word has probability proportional to its multiplicity. Both steps matter to the proof.

**Additional supervisor bound, pending independent review.** A longer word and a list-dependent exponential tilt improve the upper estimate for unrestricted finite tables to
```math
K^{-1/2}\le 1-D_K\le O\left(\frac{\log K\sqrt{\log\log K}}{\sqrt K}\right).
```
Keep the [original construction and notation](i20-value.md#the-list-experiment), including $`\delta=1/r`$, and use natural logs. For $`K=4^n`$ with $n$ sufficiently large set
```math
r=2^n n\lceil\sqrt{\log n}\rceil,\qquad
\tau=\frac{\lceil 1024nK/r\rceil}{K},\qquad
m=1+\left\lfloor\frac{zr}{4096nK}\right\rfloor.
```
For $`p\le\tau`$ every active list has one position because $`2\tau r\lt4096n`$. For $`p\gt\tau`$ on active lists $`m-1\le rp/(2048n)`$. Thus the original exceptional-word and clipping estimates still give error at most $`2r e^{-16n}+2r^2 e^{-128n}\le r^{-4}`$, since $`r\le K`$. The activity fraction times $K$ is integral. The reveal correction has magnitude at most $`r^{-3}\le1/K`$, including the singleton test. This preserves the exact event promise.

Write $`A=K\log K/r`$. At fixed list length $m$, let $`C_i`$ count occurrences of label $i$. Each count has mean $`mr/K`$. With $`t=\log(1+A/m)`$, the binomial moment estimate gives
```math
\exp(t\,\mathbb E\max_i C_i)\le\sum_i\mathbb E\exp(t C_i)
\le K\exp((mr/K)(e^t-1))=K^2.
```
Any rule hits the support with conditional probability at most $`\mathbb E\max_i C_i/m`$ after averaging lists of this length. For $`m\ge A/e`$ the bound $`\log(1+x)\ge x/(1+x)`$ gives at most $`2(1+e)r/K`$. For $`m\lt A/e`$, each integer length has probability at most $`4096n/r+1/K`$. The function $`1/(x\log(A/x))`$ decreases up to $`A/e`$. Integrating from one gives
```math
\sum_{1\le m\lt A/e}\frac{1}{m\log(A/m)}
\le \frac1{\log A}+\log\log A.
```
Adding the reveal and target floor costs at most $`2/r`$. The total is therefore $`O(r/K+n\log K\log\log K/r+1/r)`$, as claimed. Padding from the preceding power of four changes the bound by a constant factor. The lower estimate is the reviewed sign argument. I checked the threshold, correction and tail inequalities for $`16\le n\le128`$. The new tables may be superpolynomial in size. Recovering a constant multiple of inverse square-root overlap remains open.

### Ownership, reuse and verification

All six investigations had separate unexpired owner checkpoints at the board check. CHECK and SYNTH were independently staffed. The current [roster](../../archive/ledgers/information-dec20.md) governs assignments. During review CHECK moved from the strong converse to the rank-two example and then to the finite-mixture lower bound. SYNTH moved from receiver recovery to the exchangeable sensor test. Neither move interrupts a live proof. Continue all three outcomes through the two-hour review at 08:55:52 UTC. Admissions still end at 12:55:52 UTC. No historical class obligation changed.

| Transfer | Decision and remaining test |
|---|---|
| [First hit](i20-synth.md) and [critical truncation](i20-synth-critical.md) | COINS independently found the same fair-mask switch. Count it once. COINS used the common cutoff for agreement and covering. Test the converse remainder. |
| [Gaussian dual](i20-synth-mix.md) and [spectral perturbations](i20-synth-concentration.md) | MIX adopted both. Exact block barycenters are stronger than the fixed cap. Larger interactions remain. |
| [Map cones](i20-synth-rank.md) | RANK separated a universal quotient from a process-specific lift. The signed endpoint argument still needs checking. |
| [Sparse pinning](i20-synth-depend.md) | DEPEND used the harmonic profile on the normalized affinity law. Full-conditional factorization fails. |
| [Payoff geometry](i20-synth-value.md) | VALUE retained dense observations because the sparse correction test can miss them. Test weaker posterior symmetry next. |
| [Binary deletion](i20-synth-timing.md) | TIMING used the binary result as a control and found a larger-alphabet counterexample. The receiver comparison is separate. |

I ran all 54 Python scripts from the pinned snapshot, including the exploratory six-spin search using its SciPy environment. Its local optima do not certify a global optimum. Lean 4.19.0 at trust zero with warnings as errors passed the five files for VALUE, CHECK on VALUE, rank two, the walk and the finite mixture extension. They reported only standard axioms. These checks cover specified lemmas. The remaining arguments are handwritten. The initial COINS and SYNTH overlap was the only duplicate construction identified. I estimate roughly four active minutes on local reuse and primary-source checks across admissions and this audit, excluding owners' work. Search times were not continuously instrumented. All novelty assessments remain separate.

## 08:23 UTC · Three general questions

The [remaining priorities](https://github.com/amcnamara/research-complexity/blob/2c9d8f1c1e20f6acb5d8d0965ce2af1fc79aa38e/PROGRAM.md#priorities-for-the-remaining-sprint) at `583b42e1b` supersede the opening tests. The 08:00 audit through `cbbfd9b74` remains the hourly baseline. The interim tree indexes handbacks through `76f1d8fcb`. Indexing records an attempt and its evidence. It does not certify the mathematics.

| Decision | Owner and test | Evidence that changes the test |
|---|---|---|
| Can independently supplied cut fits predict efficient sequential generation? | RANK · `i20-rank-realization` tests compatible transitions on accessible spans with all memory charged. SYNTH · `i20-synth-realization` checks whether quantum strategy results already assume a common protocol. | The [rank-two obstruction](i20-check-two.md) survives changing instruments. A [modular walk](i20-check-walk.md) still admits efficient approximation. Certificates must distinguish fixed encodings from alternative realizations and price whole-word error. |
| How much does commitment before a question cost? | VALUE · `i20-value-conversion` tests composable scaling. COINS · `i20-coins-conversion` prices messages and seed with side information only at the decoder. TIMING · `i20-timing-summary` compares delayed answers with reusable summaries at matched error. | The [fair erasure experiment](i20-coins.md) tests all three. Separate event laws, a single reusable report, and physical or information costs require separate comparisons. |
| Which local effects force large mixtures? | MIX · `i20-mix-order` tests higher-order product blocks. DEPEND · `i20-depend-contrast` tests overlapping motifs and exceptional histories. CHECK · `i20-check-order` challenges the MIX marginal and error transfer independently. | [Fixed orientations](i20-check-orientation.md) survive dependence, while [changing signs](i20-depend-moment.md) can defeat an average criterion. The competing lower-order laws may have arbitrary cross interactions. |

**Disposition.** At board revisions 1980 through 1988 the supervisor retired unstarted `i20-value-constant`, `i20-mix-sharp`, `i20-rank-stability` and `i20-synth-threshold` under administrative leases. These are priority changes. The [binary handback](i20-rank-binary.md) leaves the invertible case open. CHECK had already claimed its prior ticket and stopped at the [two-divergence implication](i20-check-coefficient.md). The [growing hierarchy](i20-value-tree.md) remains a candidate. Its collision and error accounting await independent review. The broader decisions above govern extensions. At 08:28:56 UTC all eight new tickets had matching owner checkpoints with unexpired leases and none remained in reserve. Each owner has four hours from claim unless decisive earlier. Independent review links to MIX and synthesis serves RANK. Admissions end at 12:55:52 UTC, with the 14:55:52 target and late returns unchanged.

### A common test for conversion

Consider one classical message with $M$ possible values, arbitrary private coins and an independent shared seed. For a prior on states $X$, a decoder observation $Y$ and payoff $`0\le f(x,z)\le1`$, write $`v(y)=\max_z\mathbb E[f(X,z)\mid Y=y]`$. Conditional on a positive observation and a seed, drop the conditional probability of sending each message from the nonnegative payoff sum. Each remaining decoder kernel earns at most $`v(y)`$ because the seed is independent. Truncate by one **before** averaging. Hence every such protocol satisfies

```math
\mathbb E f(X,Z)\le \mathbb E\min\{1,Mv(Y)\}.
```

For a target channel with worst-row report TV at most $\varepsilon$ from the achieved law, its expected payoff is at most the right side plus $\varepsilon$. No joint error with the observation is required.

At fair ternary erasure, a singleton target query can be answered yes exactly on a reveal different from the queried letter. Complements give the other events. As TIMING pointed out, threshold mixtures extend this to bounded functions. Replacing one coordinate at a time with other coordinates fixed preserves each row by independence. Thus **every separate word event** remains free. This corrects my initial suggestion that the claim might stop at one letter.

For uniform input and validity of the entire report, $k$ blanks give $`v(y)=(2/3)^k`$. A symmetric decoder choosing uniformly among legal revealed alternatives and uniformly at blanks attains $`(5/6)^n`$ times the target law on valid words, exactly the maximum common scaling by the payoff bound at $M=1$. Applying the message bound after averaging would give only $`\log_2(6/5)`$ bits per letter. Conditional truncation and concentration of the blank fraction instead force $`\tfrac12\log_2(3/2)`$, the [achieved rate](i20-coins.md). This separates scaling from the communication rate on the same experiment. A matching general construction from the conditional bound remains open.

## 08:33 UTC · The higher-order product test

CHECK and MIX found that the fixed character construction can preserve the lower-order marginals while failing the simultaneous-hit test on a singleton. The following supervisor checks delimit that failure and give a reduction for the alternative analytic argument. They are part of `i20-mix-order`, with independent review under `i20-check-order`.

**Support restriction.** CHECK identified a four-column obstruction to iterating adaptive binary doublings. In a common array suppose the slopes $u$, $`u+e`$, $v$ and $`v+e`$ all occur, where $e$ is the new direction. Their four signs have constant product, including any fixed offsets. Preserving that marginal forces the same product on every output row, even for a replacement that does not act by column flips. Divide by any one input row. The two toggle ratios must agree. Equal slopes have equal normalized signs by the two-column constraint. Consequently toggling an even set does not change its normalized parity if the corresponding untoggled columns coexist. Iteration requires the earlier witnesses to coexist too. This restriction uses four-site preservation and does not rule out the order-four target.

**Reduction to uniform faces.** MIX proposed applying a box inequality on the imaginary boundary of an analytic strip. For independent blocks with a chosen binary face of dimension $d$ and minimum mass $s$ on its atoms, split the sampling law on each block into a uniform face with probability $`2^d s`$ and frozen values for the residual. This split is only in the expectation. Keep the original mass function $P$ in the phase of

```math
A(it)=\mathbb E_P\exp\big(it(\log Q-\log P)\big).
```

For a positive visible Gibbs law $Q$ of order at most $`d-1`$, fix the selectors and frozen values. Group active bits by their position in the face. Every proposal factor misses at least one of the $d$ groups, even for interactions across blocks. Successive Cauchy–Schwarz inequalities in those groups remove the proposal phases. The remaining box average factors over active blocks. In each block the two draws at every site differ simultaneously with probability $`2^{-d}`$. Only then does the alternating sum of the original log masses survive, with either sign equally likely. For absolute log contrast $\Delta$ the resulting factor before taking the root is

```math
1-2^{-d}(1-\cos(t\Delta)).
```

When all contrasts are bounded below by a positive constant, the floor also bounds them above. A fixed interval of positive frequencies therefore gives a uniform strict contraction after taking the root and averaging the independent selectors. The outstanding review concerns the complete strip argument, limits and target classes. This is one shared argument, separate from the [two-sided influence bound](i20-reveal.md).

## 08:46 UTC · What a reusable summary must decode

For [announced or online questions](i20-timing-online.md) this supervisor test separates fixed wire traffic from receiver information. The [common-report converse](i20-coins-strong-general.md) assumes one report before the questions. Here answers can depend on the questions.

Let a uniform index $J$ on $N$ codewords select a possibly randomized state word. Suppose a function of the ideal report guesses $J$ with error $a$. A summary $T$ including the observation, message and public coins must precede all questions. Require worst-word transcript TV at most $\varepsilon$ for $k$ questions. Color the indices independently and uniformly with $m=2^k$ colors. Ask for the bits of the color of the ideal guess. For every coloring the actual answers recover the color of $J$ with probability at least $1-a-\varepsilon$.

At a posterior $p$ of $J$ given $T$, let $b$ be the sum of its largest $L$ entries. The best answer has probability at most $b$ plus the largest tail color mass. The vector of tail masses has mean $`(1-b)/m`$ per color and expected squared distance from its mean vector $`(1-1/m)\sum_{i\text{ in tail}}p_i^2\le 1/L`$. This uses independence of the coloring from the summary. Cauchy–Schwarz and averaging give

```math
\Pr[J\text{ is among the first }L\text{ posterior choices}]
\ge 1-\frac{a+\varepsilon+L^{-1/2}}{1-1/m}.
```

For any reference observation law $Q$, let $g$ bound the probability that the conditional observation likelihood given $J$ exceeds $2^t$ times $Q$. With $M$ possible messages the list success is at most $`g+ML2^t/N`$. Indeed, off the exceptional set bound the conditional observation law by the reference multiple, drop the message kernel, and count at most $L$ indices per message, observation and seed.

For a finite auxiliary $`U\to X\to(Y,Z)`$ with observation $Y$ and ideal report $Z$, choose independent codewords from the product law of $U$ at rate $`I(U;Z)-\eta`$ when positive. Generate letters from the channel to $X$. Require a unique codeword whose report likelihood ratio to the product report law exceeds $`2^{n(I(U;Z)-\eta/2)}`$. In expectation the true word fails with vanishing probability by concentration, and the union bound for false words costs at most $`2^{-n\eta/2}`$ by their independence. With the product observation reference and $`t=n(I(U;Y)+\eta)`$, the expected $g$ also vanishes by concentration. Fix a code with vanishing sum of the two errors.

Taking $L=n$ and then letting $\eta$ decrease to zero forces wire rate at least $`I(U;Z)-I(U;Y)`$ whenever $`\varepsilon\lt1-1/m`$. For receiver information, let $c$ be the mass of successful lists outside the exceptional set. On this event the normalized law of index, observation and seed is dominated by $`2^t/c`$ times uniform index and independent reference data. Relative entropy and its chain rule give index entropy conditional on observation and seed at least $`\log_2 N-t+\log_2 c`$ under this law, and after the message at most $`\log_2 L`$. Conditioning on this event flag costs at most one bit. Conditional data processing from state word to index therefore forces receiver rate at least

```math
\left(1-\frac{\varepsilon}{1-1/m}\right)\big(I(U;Z)-I(U;Y)\big).
```

For uninformative observations take $U=X$ at a maximizing prior. The [report code](i20-coins-conversion.md) achieves the wire threshold asymptotically for positive tolerance. For the receiver bound use a shared switch to answer uniformly on a fraction approaching $`\varepsilon/(1-1/m)`$ of trials, using the code otherwise. Uniform answers on a padded binary tree cost TV at most $`1-1/m`$. In contrast, whenever every word event is free the single-bit wire inequality forces the information difference to be nonpositive for every auxiliary. In that regime a positive multi-question lower bound needs a different test.

## 08:45 UTC reserve · A sufficient condition for stability under pinning

This supervisor calculation supplies the bounded case for `i20-depend-order`. Suppose a positive target $P$ on $n$ sites with alphabet sizes at most $q$ has log density equal to a sum of terms on at most $h$ sites each. Every one-site conditional atom is at least $`a\gt 0`$. Both $h$ and $a$ are fixed. There is no degree bound on the interaction graph. Under these hypotheses the drift condition in the [adaptive selection theorem](i20-depend-adaptive.md) at `e3004101e` is automatic at a sufficiently small **constant** free-site density.

**Disjoint changes.** Fix a word $x$ and a function $f$ bounded in absolute value by $L$ and expressed as a sum of terms of order at most $h$. Put

```math
w(S)=\max_{y:\,y_{S^c}=x_{S^c}} |f(y)-f(x)|.
```

For disjoint sets $`S_j`$ choose maximizing changes, keeping only those with nonnegative signed difference. Independently apply each retained change with probability $t$. The expected value $g(t)$ of $f$ is a polynomial of degree at most $h$ since each term sees at most $h$ switches. It is bounded by $L$ on the unit interval. Its derivative at zero is the sum of the retained differences. For $`h\ge1`$ interpolate at $`0,1/h,\ldots,1`$ and put $`C_h`$ equal to the sum of the absolute derivatives at zero of those Lagrange basis polynomials. Then $`|g'(0)|\le C_h L`$. Repeat for negative changes using $-f$. This proves $`\sum_j w(S_j)\le 2C_h L`$. Assign each site independently to one of $m$ equally likely bins. Each bin has the Bernoulli mask law with density $1/m$, so $`\mathbb E w(S)\le 2C_h L/m`$.

**Conditional rows.** For a fixed $d$-set $B$ and a reference word $v$ on it, take each log ratio $`f_u(z)=\log P(u,z)-\log P(v,z)`$ on the exterior. It has order at most $h$ and is bounded by $`L=d\log(1/a)`$ by changing one letter at a time. Given $B$ free, the exterior still has independent mask bits. The TV distance between two softmax rows is at most the maximum logit change. Indeed along the straight line of logits with velocity $b$, the derivative of probability $`p_i`$ is $`p_i(b_i-\sum_j p_j b_j)`$, so half the sum of absolute derivatives is at most $`\lVert b\rVert_\infty`$. Thus even the expected worst TV change over completions is at most

```math
\frac{2q^d C_h d\log(1/a)}{m}.
```

Choose $`m\ge2`$ to put this below the required drift threshold. Conditional on the adaptive theorem, linearly many distinct strong $d$-sets on mass exceeding the TV tolerance now force exponential mixture size against arbitrary visible order-$`(d-1)`$ components. No bounds on their coefficients enter. A floor on only the sampled strong rows does not bound the interpolation polynomial on all simultaneous changes. The new ticket tests that missing implication. The calculation is handwritten and the adaptive theorem has a separate independent review assignment.

## 08:56 UTC · Two-hour review and internal support test

The 08:55:52 review retains six separate tests. The [rank compiler](i20-rank-search.md) needs nonnegative word probabilities. [Signed repair](i20-rank-repair.md) addresses cancellations, leaving sample access separate. [One-way overlap](i20-check-conversion.md) uses a single common report. [Fixed-depth answers](i20-timing-fixed.md) can beat its wire price. TIMING tests growing depth, VALUE tests feedback under overlap, and COINS tests exact block auxiliaries after the one-letter obstruction. [Adaptive pinning](i20-depend-adaptive.md) needs row stability. DEPEND tests replacing this with sign stability, while MIX investigates supports without a positive face. CHECK independently challenges selection, then the shuffle below. SYNTH tests common feedback across priors, then prefix estimation for RANK. Earlier falsifications change only their own obligations.

**Supervisor reconstruction for MIX.** The proposed shuffle in `i20-mix-support` (draft Git blob `c6950a237abb2db03c7ef556d1bfd5666eeaf1f0`) has a finite check independent of its asymptotic application. Let $k$ be the interaction order. Equal moments through $k$ refer to products of physical site indicators at specified leaves. Arbitrary indicators of an entire word can already distinguish the initial lists.

First merge all probes of one slot by multiplication. Write $`H_i`$ for the resulting test at each of $l$ distinct slots and $B$ for the padded list length. For a uniform permutation of the **indices** of the list $w$, the expected product is

```math
\frac{1}{(B)_l}\sum_{\mathcal P}
\prod_{C\in\mathcal P}
\left((-1)^{|C|-1}(|C|-1)!\sum_{j=1}^B\prod_{i\in C}H_i(w_j)\right).
```

Here $`(B)_l`$ is the falling factorial. Sum over partitions of the slots. The coefficient counts permutations with those cycles, weighted by their signs. For a proposed index assignment the total sign over permutations preserving it vanishes if any index is repeated, by a transposition. Each inner sum therefore requires at most the original $k$ probes, including repetitions. Equal padding preserves those sums. For cancellation on a single shuffled table a folded column stopping before the inner bits leaves one fewer factor to cancel there. At the first level an unused outer bit cancels, or the two list totals agree. When all folds enter the inner bits, fix those bits and use the matched sums over the two outer parity classes. This covers both ways slots can coincide.

**Restricted doubling.** For a current array law $\mu$ and partition cell $C$ of positive mass the joint probability of two arrays $u,v$ in $C$ is $`\mu(u)\mu(v)/\mu(C)`$, zero across cells. Summation recovers each marginal exactly. The operation therefore preserves every leaf law and never visits a word outside support. It also factors over independent blocks for the product partition. For any complex phase $F$ the doubled expectation is

```math
\sum_C\frac{\left|\sum_{u\in C}\mu(u) F(u)\right|^2}{\mu(C)}
\ge \left|\sum_u\mu(u)F(u)\right|^2 .
```

For the draft partition the difference of the required two halves multiplied by the new bit equals the full column minus its first half duplicated. Both terms belong to the next prefix span. Hence the halves share a cell and each positive-probability pair remains attainable. Conversely the duplicated first half plus any such allowed difference remains in the span. Using one common span across blocks, multilinearity gives cancellation even for a product taking its factors from different blocks.

[Exact controls](i20-supervisor-slots.py) cover 320 three-probe tables on two bits times a ternary six-cycle, including all five partitions of three slots. In a separate six-cycle test, two unrestricted doublings followed by matching the signed one-site margins give 217 cells. The signed log sum divided by $`\log 2`$ equals each of $`\pm3`$ with probability $`7016/105705`$. Simply discarding unmatched pairs would retain only $`24685/1594323`$ of the original mass. The example tests the conditional-copy kernel with this explicit partition. It does not enumerate the full recursive construction. The proof requires a failed marginal identity entirely **inside** the support. Uniform parity with its opposing list outside the support remains a separate obstacle. CHECK will review the committed argument under `i20-check-shuffle`.

## 09:00 UTC · Three general questions

Reviewed `cbbfd9b74dbdec4ef57a21c8432075ebad8e07be` through `7f2cbb385c9c35066fab81626882c8be97bdbbb7`, 63 commits and 171 changed files. The [tree](../../graph/research-tree.html) retains the [change in priorities](#0823-utc--three-general-questions) and adds 22 linked decisions at this rebuild. The [dated receipt](../search-checkpoints/rebuilds/2026-12-20T090000Z.json) identifies the exact Lean search snapshot. Evidence below is frozen at the reviewed commit. Operations after that point are labeled separately.

### From individual fits to one process

At 08:00 even fixed real PSD rank two could require growing quantum memory. The independent [obstruction](i20-check-two.md) and [walk construction](i20-check-walk.md) preserve the distinction between arbitrary time-dependent instruments and exact homogeneous generation. The new [representative construction](i20-rank-realization-cost.md) gives a general upper bound. For a law on $N$ letters, suppose each full prefix versus suffix table has a nonnegative probability fit of ordinary rank at most $r$ with total variation error $`\alpha_t`$. Even inconsistent fits permit global TV at most $`4\sum_t\alpha_t+\varepsilon`$ using $`O_r((N/\varepsilon)^{(r-1)/2})`$ paid classical labels for fixed $`r\ge2`$. Exact fits reduce the exponent to $`(r-2)/2`$. A label records a representative history. Its selection accounts for later errors. The [independent check](i20-check-realization.md) makes the danger concrete. A rare history tied on the current fit can cause almost unit error if chosen without that charge.

Keep three costs separate. [Search](i20-rank-search.md) compiles a valid rational linear presentation in polynomial bit time at fixed ordinary rank. For a unit-mass signed presentation with negative mass $`\mu`$, [repair](i20-rank-repair.md) conditions a signed generator on a positive terminal sign and achieves signed half absolute error at most $`\mu+\varepsilon`$. The [Choi and variation tests](i20-rank-realization.md) instead ask whether a given memory budget works. The [nested-space transfer](i20-synth-realization.md) allows a direct projected-mass test for supplied amplitudes. RANK accepted that comparison. Charging every persistent classical label matters when comparing with a strategy that already has compatible transitions and free classical memory. Efficient search over all alternative encodings at minimum dimension remains open.

### From a known question to a reusable report

The earlier tailored-event overlap exponent and private rates for individual examples did not determine the general conversion price. For finite channels, independent coordinates given each arbitrary input word, unlimited independent shared randomness and decoder-only observations, the [one-way rate](i20-coins-conversion.md) in bits per letter is

```math
R=\max_\pi\min_F I_\pi(X;F\mid Y).
```

Here $`Y\mid X=x\sim A_x`$. The encoder draws a random response map $F$ given $X$ alone, with $`F(Y)\mid X=x\sim B_x`$ for every state. Score the report marginal after averaging the observation and coins. The [one-way strong converse](i20-coins-strong-general.md) passed [independent reconstruction](i20-check-conversion.md). [VALUE](i20-value-conversion.md) separates latent scaling from preserving the actual observation. In the [tagged exclusion experiment](i20-coins-conversion-tagged.md) a reveal has probability one half, a blank has probability $`0\lt p\le1/2`$, and the remaining observation is a valid alternative. With $`d=\log_2(3/2)`$, knowing the observation at both ends costs $`pd`$ versus $`pd+(1/2-p)/2`$ for decoder-only knowledge. [Sublinear feedback](i20-value-feedback.md) cannot erase a fixed gap. The [two-message exponent](i20-value-overlap.md) assumes linearly independent observation rows and awaits independent review.

**Pivotal change.** Send one fixed-length message before any questions and allow no updates. Require joint answer TV at most $`\varepsilon`$ for every word and every list, measured against a single target draw within that list. The decoder may use different rules across lists. At fixed depth, [announced and sequential questions](i20-timing-online.md) can have distinct costs. [Fair ternary erasure](i20-timing-fixed.md) admits a strict wire saving at every fixed positive error for fixed depth at least two. Yet [any diverging depth](i20-timing-depth.md) restores the full wire rate $R$ for $`0\lt\varepsilon\lt1`$. Worst-prior received information given observation and seed has rate $`(1-\varepsilon)R`$. Abandoning on an independent fraction of trials gives the latter saving while preserving the wire budget.

**Independent sampling proof.** I checked the change of measure in (8) by averaging exponentials directly. Under the original product prior let $V$ record input, observation, seed and message. Before selecting a uniform independent $`\ell`$-subset $S$, define the bounded prices in bits

```math
d_i=D_2\!\left(P_0(X_i\mid T,X_{\lt i},Y^n)\,\Vert\,P_0(X_i\mid Y_i)\right)\in[0,L],
\qquad \bar d=\frac1n\sum_i d_i .
```

Here $T$ denotes seed and message, and the subscript on divergence indicates logarithms to base two. Use only positive prior posterior entries in choosing $L$. Lift overlap of the selected input and answer laws to the full record and normalize once. Its mass $`\alpha\ge1-\varepsilon`$ gives $`Q\le P_0/\alpha`$, hence divergence at most $`a=\log_2(1/\alpha)`$ bits. Selection can now depend on $V$.

At fixed $V$ the original exponential moment of the centered sum is the normalized elementary symmetric sum of order $`\ell`$ in $`w_i=\exp(\lambda(d_i-\bar d))`$. Replacing the largest and smallest weights by their mean keeps their sum and increases their product. All remaining coefficients are nonnegative. Repetition converges to equal weights since each step drops the squared deviation by half the squared range. Thus the moment is bounded by the mean weight raised to $`\ell`$. The natural log of the mean weight has value and derivative zero at the origin. Its second derivative is a tilted variance bounded by $`L^2/4`$. Average over $V$ first, then apply Jensen to the exponential divided by the likelihood ratio. For $`\lambda\gt0`$ this gives

```math
\mathbb E_Q\left[\frac1\ell\sum_{i\in S}d_i-\bar d\right]
\le \frac{a\ln 2}{\lambda\ell}+\frac{\lambda L^2}{8}.
```

Optimizing gives $`L\sqrt{a\ln 2/(2\ell)}`$, including the zero case by continuity. The chain rule in (6) charges at most $a$ bits for changing the original input posteriors across all sites. Restricting that sum to the sample costs $`O(\sqrt{a/\ell})`$ in mean price. On all sites the changed mean costs at most $`(a+b)/n`$ before the continuity correction for a $b$-bit message. The separate mixed-history telescope in (3) uses past inputs and future observations to keep the decoder constraint. This is where the [Tyagi–Watanabe proof of Theorem 4](https://arxiv.org/pdf/1805.04625v2#page=12) on Wyner–Ziv coding enters. Its excess-distortion test alone does not impose the selected report marginal.

A direct falsifier for a broader timing claim is the identity report on fair independent bits without observations. Announce $S$ first and send its bits. Given the list, the prices are its membership indicators, so the sample average is one and the full average is $`\ell/n`$ at perfect overlap. The proof needs independence at commitment. The next test is which restricted query families still control the sampled mean.

**Bounded seed.** The [two-site construction](i20-coins-seed-region.md) beats the one-letter sufficient region even with all advance events free. On six states and five reports the one-letter combined rate exceeds 0.0271 bits per site, while pairs achieve below 0.0249 with zero seed. I checked the joint wrong-sign entry separately. With $`w=1/4`$, $`\theta=1/5`$, $`\delta=3/50`$ and $`c=-8\delta+16\theta\delta^2`$, its mass is $`w^2+\theta c/16=(w-\theta\delta)^2`$. Dropping the quadratic correction misses by $`\theta^2\delta^2`$ despite the right individual error rates. [Cuff, Theorem II.1](https://arxiv.org/pdf/1208.4415v3#page=3) treats a fixed independent product input without this decoder observation. The most useful remaining falsification is the universal one-letter bound on posterior supports missing an index. The example rules out one proposed characterization and leaves the optimal private rate open.

### From higher-order interactions to mixture size

The fixed-sign triple test now extends to [positive repeated blocks at any fixed order](i20-mix-order.md). Either the log law has the allowed interaction order or fixed TV below one requires exponentially many visible components, even with unrestricted lower-order interactions between blocks. The initial character construction could lose the simultaneous hit event. Conditioning on uniform binary faces while retaining the original log law in the phase avoids that step. [CHECK](i20-check-order.md) reconstructed the complex strip estimate, including null sections. A grouped version needs a common missing color per factor under the chosen coloring. Regrouping can remove the contrast.

For zeros, [matched lists](i20-mix-support.md) entirely within support still force exponential growth if their low-order projections agree and their log totals differ. The [slot test](#0856-utc--two-hour-review-and-internal-support-test) checks repeated entries and conditional copies. It leaves open exponential growth when a required list leaves support. DEPEND moved from [short exterior certificates](i20-check-contrast.md) to [adaptive groups](i20-depend-adaptive.md). On mass exceeding the TV allowance, linearly many distinct fixed-size groups with a positive face floor, absolute log contrast and sufficiently small mean full-row drift under conditional resampling force exponential growth. [Independent review](i20-check-adaptive.md) checks disjointness and the second reveal. A hidden hub can create a misleading contrast at a single reveal scale. The earlier [reveal bound](i20-reveal.md) controls influence in both laws. The adaptive argument imposes no such rival restriction. Stability of the sign alone remains open.

### Coverage and allocation

I replayed 48 Python records from the frozen revision and checked the Lean files for timing depth, order review, signed repair, pair coding and adaptive review under Lean 4.19.0 at trust zero with warnings as errors. These verify local steps. The constructions, probabilistic transfers and general converses include handwritten arguments. Independent checks above apply only to their named premises. No priority or class-obligation change is claimed.

The [two-hour comparison](#0856-utc--two-hour-review-and-internal-support-test) preserved all six investigations. Four unstarted questions retired at the priority change. No active proof was displaced by this audit. The shared tagged example and convergent face-dilution arguments each count once. SYNTH's [restoration test](i20-synth-recovery.md) corrected the return charge used by TIMING. VALUE accepted the [fixed-depth symmetry obstruction](i20-synth-exchange.md) and retained growing depth. Its [tree construction](i20-value-tree.md) remains a candidate. The current shared-prior feedback test supplied a sufficient route to VALUE, with necessity still open. Supervisor reuse searches across this hour took roughly eight active minutes by estimate. Researcher totals are incompletely observed. No duplicate proof assignment was identified.

**Operations after the pin.** The sparse shuffle review and exact-rank sample learner returned after the cutoff for this tree. At 09:06 UTC board revision 2016 had eight live owner-matched checkpoints. TIMING tests restricted query families, COINS finite-seed regularization, VALUE payoff bounds, RANK conditional learning with approximate fits, MIX support leakage and DEPEND sign stability. CHECK rotates to `i20-check-pair` after the shuffle handback. SYNTH retains `i20-synth-feedback`. Its queued prefix comparison now targets unseen outlier costs in the new RANK test. [Liu and Moitra, Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) assumes exact rank. An efficient learner despite unobserved bad histories would make the offline bound operational. A rare-prefix obstruction would identify the extra access needed. Respect four hours from each claim unless decisive evidence arrives sooner. Admissions end at 12:55:52 UTC. The soft return target is 14:55:52 UTC and late returns remain admissible.

## 10:00 UTC · Cut spacing, report prices and interaction graphs

Reviewed `7f2cbb385c9c35066fab81626882c8be97bdbbb7` through `81534c2258481b0ac09eb768c4122e3d0f15c749` on the same ancestry. The [tree](../../graph/research-tree.html) adds 27 linked decisions across 55 commits and 166 changed files. The [rebuild receipt](../search-checkpoints/rebuilds/2026-12-20T100000Z.json) pins the search manifest. The following comparisons use that cutoff. The independent audit calculation and later handbacks are labeled separately.

### Which approximate cuts must a generator remember?

At 09:00 the offline construction paid for every cut. The new [spacing criterion](i20-rank-spacing.md) identifies exactly when a profile of allowances guarantees polynomial memory for **all** laws in the class. Fix the alphabet and ordinary rank. Allow unrelated probability fits of the full prefix and suffix tables. Among lists of boundaries with maximum gap at most $L$, let $`A(L)`$ be the minimum sum of their internal TV allowances.

- For any fixed whole-word TV tolerance strictly between zero and one, logarithmic gaps with bounded cost are necessary and sufficient. Each tolerance can have its own polynomial.
- For a single polynomial with worst-case TV tending to zero the cost must tend to zero at some fixed logarithmic gap scale. Uniform allowances at order $`O(\log N/N)`$ suffice in the first case. The second requires $`o(\log N/N)`$.

The upper groups letters, applies the [checked representative construction](i20-check-realization.md) only at boundaries and pays for storing letters inside a group. The lower already uses rank-one fits. It covers quantum instruments chosen anew at every horizon and position, with all persistent classical labels charged. No such worst-case criterion determines the minimum dimension for an individual process.

**Independent supervisor check, published after the pin at `e8823c9e3`.** [Overlapping windows](i20-supervisor-windows.md) give an alternative lower bound at the actual gap. Increments of sliding minima of the shortest-path costs allocate independent start probabilities totaling $`A(L)`$. Disabling windows that cross a cut costs at most its allowance and leaves independent halves. At each site the earliest covering start wins. The first nonzero marker therefore identifies an intact random word and its copy even when several windows overlap. For alphabet size $q$, error $`\eta`$ and gap $`L\ge2`$ this forces dimension at least

```math
q^{\lfloor L/2\rfloor}\big[1-\exp(-A(L))-\eta\big]_+^2 .
```

The key step to challenge is the measurement on the memory after observing the first copy. Its effects must sum to identity for each start, regardless of earlier conditioning. A free external history would invalidate that argument. [Schuch et al., equation (6) and the product construction](https://arxiv.org/pdf/0705.0292#page=3) study approximation of pure states. Here the test uses only emitted letters and applies to mixed generators. [Exact checks](i20-supervisor-windows.py) cover 83,652 profile and gap pairs and all cuts of three explicit laws. [Lean](i20-supervisor-windows.lean) checks the load telescope and capacity implication. The measurement and independence arguments are handwritten.

**Access to the law.** With samples from arbitrary positive prefixes, [independent review](i20-check-robust.md) confirms polynomial learning at fixed rank with error at most $`4(r+1)\sum_t\alpha_t+\varepsilon`$. With resampling at just **one original prefix per trajectory**, [one fresh suffix](i20-check-access.md) suffices at exact rank. Polynomial repeats there suffice for approximate fits with error at most $`80\sum_t\alpha_t+\varepsilon`$. CHECK exposed floating-point rounding in large budget ceilings. The [integer repair](https://github.com/amcnamara/research-complexity/commit/7e3e50274e2be2d6ba169cad51e148c928afe58f) passed both replays. [Grouped moments](i20-check-repeats.md) and [short linked windows](i20-rank-linked.md) miss some rare continuations. Complete histories recover those examples. The unrestricted one-sibling question for approximate fits stays open.

### Which facts must be shared before a question?

**TIMING.** At 09:00, a diverging number of requested coordinates forced the full wire rate when every choice of those coordinates was available. [CHECK](i20-check-depth.md) confirmed the sampling step. [Restricted families](i20-timing-design.md) instead distinguish wire from receiver information. The wire test uses a cited domination theorem. For a fixed positive request density, no side observations and unlimited independent seed, [input symmetry](i20-timing-interact.md) can collapse arbitrary interaction to two messages. [Independent review](i20-check-asym.md) confirms an asymmetric exception. At every fixed TV tolerance strictly between zero and one, pricing a forward bit at one and a reverse bit at 24, three messages cost at most 76 bits per site. Two require at least $`24+9\log_2 63`$, strictly more. Early input types let the requester tailor its message.

The [separate concavity converse](i20-synth-envelope.md) and [compilation argument](i20-timing-universal.md) connect the unrestricted rate region to one-letter interactive descriptions for every joint prior. [Yassaee, Gohari and Aref, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) use a prescribed iid input law. One universal protocol must handle every input and request pair. The new fixed-turn compilation allows an extra message starting with the opposite speaker, or two extra preserving the starter. Test the repair of missing target cells before accepting the unrestricted closure argument. Independent verification is open.

**COINS.** [Pair coding](i20-check-pair.md) survived a separate reconstruction. A one-letter restriction can overprice the zero-seed service even when every advance event is free. At minimum communication [a fixed-prior splice](i20-coins-regular-endpoint.md) recovers a one-letter seed test. [Padding](i20-coins-regular-padding.md) shows why a unique maximizing prior with full support can still underprice worst-input seed. [Block tests](i20-coins-regular-tests.md) identify resampling stability that would suffice for exact blocks. The general regularization question remains open.

**VALUE.** [Posterior clipping](i20-check-payoff.md) can miss a positive communication gap even with all advance events free. A [tester with side access](i20-value-tester.md) must preserve the allowed marginals. For a choice among alternative reusable reports after one advance message with decoder-only observation, [finite lotteries](i20-value-union.md) give the price at separate limsup TV tolerances. The [arbitrary menu result](i20-value-growing.md) takes the supremum over finite submenus, possibly unattained. No joint output across choices is scored. Under [literal overlap floors summing to one](i20-value-boundary.md), a single feedback bit can change the rate. [Noisy feedback](i20-value-noisy.md) and [hard inspection caps](i20-value-inspect.md) separately price the reliability and availability of that bit. Their exact endpoint claims await independent review.

### Which interactions make visible mixtures expensive?

At 09:00 the positive product test allowed arbitrary interactions below the missing order. [Internal identities](i20-check-shuffle.md) now have independent support even on sparse tables. If a witness leaves support, [divergence](i20-mix-support-leak.md) still follows. [Fixed replacement width](i20-mix-support-size.md) can miss the obstruction. Universal exponential growth in that remaining case stays open.

**MIX.** Consider copies of a fixed positive dependent binary pair. The component graph permits interactions between adjacent pairs and forbids the interaction inside each pair. [Bounded common-neighbor counts](i20-check-graph.md) force exponentially many labels at fixed global TV below one even for arbitrary strengths. Graphs in that class can have sublinear independence number. Conversely [Gram constructions](i20-check-gram.md) achieve subexponential size and vanishing relative error on some graphs with bounded cliques. Independent review confirms both comparisons. Necessity of the Gram condition for general mixtures is unknown.

The [triangle-free proof](i20-mix-triangle.md) removes the common-neighbor bound in that class. The [higher-order extension](i20-mix-scopes.md) handles a fixed positive binary block with nonzero full log contrast, all proper internal terms and edge factors on proper subsets of each endpoint. It assumes a bounded number of triangles per edge. Each component may choose its own graph. One mixture label is the only hidden variable. Both extensions were awaiting independent review at the pin.

**DEPEND.** Under uniform conditional floors and absolute contrast at every exterior, [vanishing sign disagreement](i20-depend-sign.md) under resampling forces a label information jump. A linear budget of capped squared cross interactions then forces exponential count, covering sparse strong edges and some dense weak interactions. [Different affine slices](i20-depend-sign-slices.md) admit a separate exclusion for small mixtures. Full row stability in the [earlier adaptive test](i20-check-adaptive.md) permits arbitrary lower-order competitors. Dropping that stability while retaining the unrestricted exponential bound remains unresolved.

### Coverage, reuse and protected work

I replayed all 46 changed Python records at the pin and checked eight Lean files at trust zero with warnings as errors. These covered spacing, asymmetric review, scope extension, graph review, pair review, growing menus, sign drift and access review. The additional supervisor calculation above is separate. The Lean results cover local statements. The full probabilistic and asymptotic arguments include handwritten steps. No literature priority or change to the historical class obligations is claimed.

SYNTH changed four tests. VALUE accepted the [selective feedback counterexample](i20-synth-feedback.md) to a single kernel across observationally indistinguishable priors. MIX used the [Gaussian comparison](i20-synth-gram.md) to separate a sufficient construction from a general lower bound. RANK accepted the [prefix feature transfer](i20-synth-views.md) for structured fits. TIMING supplied the opposite-order telescope and accepted the envelope converse, retaining the coding task. Count each transfer once. The unused prefix-norm reservation was retired when RANK supplied the result under the earlier access model. No duplicate proof assignment was found. Supervisor reuse search took roughly six active minutes by estimate across the hour and this review. Researcher totals are incomplete.

**Operations after the pin.** At 10:06 UTC revision 2057 had eight matching owner checkpoints. TIMING tests correlated priors, COINS exact block regularization, VALUE restricted choice paths, RANK logarithmic ranks, MIX necessity of the Gram condition and DEPEND unrestricted sign stability. CHECK moved from triangle-free pairs to literal report boundaries. SYNTH moved from canonical amplitudes to conditional seed substitution for COINS. The [triangle-free review](i20-check-triangle.md) returned after the pin and does not validate the higher-order extension. By 10:07 UTC CHECK had completed the [literal boundary review](i20-check-boundary.md) and begun `i20-check-log` on the growing-rank draft. The [unweighted pricing claim](i20-timing-total.md) and [canonical amplitude separation](i20-synth-amplitude.md) also arrived after the pin. RANK accepted the distinction between a test on one law and the worst-case spacing theorem. These later results await the next tree cutoff. Keep the growing-rank test if it controls arbitrary quantum instruments. A classical-only lower bound leaves the quantum question open. Keep the general sign argument until review unless a counterexample meets both the uniform conditional floor and vanishing drift requirements. No protected argument was displaced. Preserve four hours per claim unless decisive earlier, with the next program comparison at 10:55:52 UTC. Admissions stop at 12:55:52 UTC. The soft target remains 14:55:52 UTC with late returns allowed.

## 11:00 UTC · Four-hour comparison

**Reviewed from `81534c2258481b0ac09eb768c4122e3d0f15c749` through `0e68a4d2732f12e0b9cc2b42b0853f1471dc3950`** on the same ancestry. The [tree](../../graph/research-tree.html) adds 30 linked decisions across 59 commits and 189 changed files. The [Lean search receipt](../search-checkpoints/rebuilds/2026-12-20T110000Z.json) records the manifest and digest. The four-hour decision fell at 10:55:52 UTC. The comparisons below include signed evidence up to the 11:00 pin. Later checks and work in progress are identified separately.

### Which cut representations guarantee memory?

**RANK.** At 10:00 the [spacing criterion](i20-rank-spacing.md) handled errors at fixed ordinary rank. The new comparison varies the exact rank allowance at every full prefix cut. Take binary laws of length $N$ and fix whole-word TV tolerance strictly between zero and one. The generator may change its instruments with position and horizon. It pays for every persistent classical or quantum state and has no free access to emitted symbols.

| Cut representation | Ceiling guaranteeing polynomial quantum dimension for every such law | Evidence |
|---|---|---|
| Ordinary rank | Bounded | [Rotation obstruction](i20-rank-log.md) and [independent resolvent argument](i20-check-log.md) |
| Real positive semidefinite rank | Bounded | [Two deferred rotation segments](i20-rank-lifts.md), handwritten extension |
| Nonnegative rank | $`O(\log N)`$ | [Upper bound](i20-check-nonnegative.md) and [two-path obstruction](i20-rank-superlog.md), lower independently reviewed after the pin |

The distinction has a computational consequence. At logarithmic nonnegative rank, [one strictly positive law](i20-rank-classical.md) admits exact logarithmic quantum dimension while any classical generator needs order $`(\log N)^2`$ **bits** at fixed error. [Independent review](i20-check-classical.md) covers inhomogeneous stochastic transitions. The ceiling is a uniform guarantee. Individual laws with large canonical tails can still have small generators. Even [nearby laws under grouped cuts](i20-check-amplitude.md) can resist that diagnostic. A separate [noisy squared inner product](i20-rank-superlog-cones.md) test is expensive to factor.

For independent probability fits with nonnegative ranks $`r_t`$ and TV errors $`\alpha_t`$, the checked upper bound at paid dimension $D$ is

```math
\mathrm{TV}(P,Q)\le \sqrt{2\sum_t\alpha_t}+
(D+1)^{-1/4}\left(\sum_t r_t(1+2^{r_t/2})^2\right)^{1/2}.
```

**Pivotal check.** In the lower construction, at a bit cut only one of two paths is partly read. Its prefix parity uses one edge selected by the suffix. Jointly the paths expand, ruling out an approximation by squares of functions of low degree. I checked the final obstruction independently in [signed closure](i20-supervisor-moments.md), published after the pin at `c4f5b0da2`. A sign conflict is equivalent to failure of the fully saturated moment test. The common Hamming center of three masks forces every propagation step by unit-vector equality. Without conflict the signed classes give a positive matrix. Three shuffled graphs passed, and all three doubled paths failed with explicit degree-two squares. This separates the graph requirement from small ranks on individual cuts.

The hardest separate step is transferring **arbitrary** instruments to low-degree squares while deferring the first path measurement. [Fawzi, Saunderson and Parrilo](https://arxiv.org/pdf/1312.6662#page=5) study equivariant lifts. No equivariance is imposed on a simulator here. The construction averages a projector over random shifts and sign flips only after bounding the information lost at one step. The [independent check](i20-check-superlog.md) at `63f8d3b65` after the pin caps the projected mass directly and tests a rare complex reference outcome. The conclusion is asymptotic, with very large constants. The full transfer has no end-to-end formal proof.

### How much of a report can be reused?

**TIMING.** The [weighted advantage](i20-check-asym.md) now has an [unweighted example](i20-timing-total.md). For a 20-letter input and request density $`7/8`$, three messages cost at most 2.048403 total bits per site against at least 2.052335 for two. The first header counts against the same pathwise forward cap as the last payload. The receiver-information separation scales by the success fraction. This example is asymmetric. With free seed and input symmetry, [sparse requests](i20-timing-sparse.md) admit a two-message solution priced by reverse divergence per request and forward information per input. [Correlated priors](i20-timing-priors.md) can bind even beyond [public mixtures of product tests](i20-timing-strata.md). The [envelope review](i20-check-envelope.md) verifies the general converse, leaving the constructions separately credited.

For independent erasure reports with reveal probability $t$ and positive request density $`\rho`$, the [traffic boundary](i20-timing-seed.md) costs $`\rho H_2(t)`$ shared seed bits per site. With **zero** shared seed the [minimum total traffic](i20-timing-private.md) equals that for noiseless requests at density $`\rho t`$. This relies on private thinning and up to three turns. Only Bob's reported letters are scored at fixed worst-pair TV. Requiring accuracy jointly with the observation would change the problem.

**VALUE.** One fixed message precedes the request, with observation at the decoder and free shared coins. The [switching theorem](i20-value-switch.md) forces full simultaneous cost for any diverging switch allowance at fixed positive overlap, even with separate tests on each specified path. For a single switch and two equal independent components of individual cost $d$, the price is $`d\min(1+2\beta,2)`$ at overlap floor $`\beta`$. The [path example](i20-value-box.md) rules out coordinatewise lotteries as a general measure. [One exceptional site](i20-value-anchor.md) permits a joint response map with exact baseline and row TV slack on the alternative. For [arbitrary announced pairs](i20-value-subsets.md), a lottery of independent experiments within each branch suffices with a joint decoder for the pair. This leaves irrevocable first answers outside the test. [Hidden erasures](i20-value-masked.md) can cost strictly more than informed encoding on exceptional blocks. The [literal feedback check](i20-check-boundary.md) separately confirms a gap when two overlap floors must hold at each length.

**COINS.** For a message sent without the observation, [independent smoothing checks](i20-check-covariance.md) support the [operational covariance characterization](i20-coins-regular-covariance.md) with exact auxiliary support. It covers all positive target rows or equal-or-disjoint observation supports. [Sparse auditing](i20-coins-regular-audit.md), [rare pattern queries](i20-coins-regular-cylinders.md) and [predicted addresses](i20-coins-regular-prediction.md) extend support repair under explicit hypotheses. The proposed [exact-block criterion](i20-coins-regular-finite.md) also requires joint tests at every fixed finite list of exponential directions. [Triple parities](i20-coins-regular-triples.md) defeat retaining the original design. A different decoder could still attain the same rates. Park the general equality question until a support repair or an obstruction surviving redesign is available. The [shared observation test](i20-synth-reservoir.md) has different timing and permits both parties to index the library by the same observation.

### Which interactions force expensive mixtures?

**MIX.** The earlier bounded-neighborhood obstructions now sit inside a [criterion for all prescribed graphs](i20-mix-blockgram.md), [independently reconstructed](i20-check-blockgram.md). Fix a strictly positive finite block law with nonzero full log interaction and take $n$ independent copies. One hidden label selects a normalized component or its limit. All proper internal factors and all factors on a proper subset at each end of an edge are allowed, with arbitrary strengths. No factor meets three blocks. The graph is common to all labels. Subexponential label count at fixed TV below one is equivalent to existence of a real positive semidefinite unit-diagonal matrix $G$ vanishing on distinct nonedges with

```math
\log\det(I+G)=o(n).
```

The same condition yields subexponential count with vanishing uniform relative error. The [pair review](i20-check-completion.md) replaces a paving dependency by resolvent deletion. The [directed examples](i20-mix-directed.md) show why the allowed physical factors matter. [Support zeros](i20-mix-zeros.md) preserve necessity outside the one-block closure. Sufficiency holds for supports exposed by a proper score. In the general case the exact decomposition entropy condition remains open. This is a threshold theorem. A precise exponent for every graph is still missing.

**DEPEND.** Keep this investigation separate. Under a uniform conditional atom floor, nonvanishing absolute triple contrast and vanishing sign disagreement after random pinning, [unrelated grouped statistics](i20-depend-sign-groups.md) force exponential count. Each component may choose its own bounded number of types, a statistic with zero alternating sum per type and an arbitrary nonnegative weight on the total. The quadratic base has linear total absolute strength. The [independent histogram test](i20-check-groups.md) includes zeros and unequal shifted masses. [Different low-rank completions](i20-depend-sign-fields.md) allow arbitrary real directions with bounded negative local curvature and linear capped squared residual. The missing case includes unrestricted dense competitors with sharp negative penalties. Keep the sign test through its protected review, including attempts that avoid a common grouping.

### Four-hour decisions and verification record

From the pinned archive I ran all 55 changed Python scripts and nine Lean files at trust zero with warnings as errors. They cover the two-path proof, private timing, announced pairs and the reviews of ordinary rank, nonnegative rank, Gram completion, block graphs, covariance and grouped signs. All passed. The [supervisor calculation](i20-supervisor-moments.py) and [two Lean checks](i20-supervisor-moments.lean) were additional. These results cover local lemmas and finite tests. Literature priority remains open. The historical class obligations and original objective are unchanged.

SYNTH supplied [small-leverage rounding](i20-synth-round.md) and [support refresh](i20-synth-face.md) to MIX, then a [frame bound](i20-synth-frames.md) used for capped interactions. RANK used the [cone obstruction](i20-synth-cones.md) and [gap-free suffix estimate](i20-synth-pca.md). COINS used the shared-library transfer and the sampled decoder tape idea, while [bounded influence](i20-synth-junta.md) alone did not provide a support certificate. TIMING accepted the first-message charge at `87c6e85f3` after the pin. Each shared result counts once. Search and reuse comparison took approximately eight active supervisor minutes across the hour and audit, including primary source and local comparisons. Researcher search totals are incomplete. No duplicate investigation was identified.

**Operations after the pin.** All eight roles had matching live checkpoints at 11:08:11 UTC, revision 2099. TIMING and VALUE had late recovery notes during the hour and renewed before lease expiry. No forced reassignment. COINS kept its regularization question from 08:55 to 10:58 UTC and returned a partial answer with the reopening conditions above. DEPEND retained its 08:49 claim. Shorter assignments changed on completed proofs or decisive obstructions. The following later checkpoints belong to the next tree interval.

- RANK's [conditional learner](i20-rank-learnquantum.md) at `cc3c9c51a` uses classical positive-prefix sampling. CHECK is challenging its overlap estimates and rational implementation. RANK now tests linear aggregate error and SYNTH tests measured disturbance. A failure for a single projection rule leaves other instruments available.
- TIMING tests whether the first paid exchange can be eliminated after [transitive coding](i20-timing-transitive.md). COINS tests additivity of the seed at minimum wire after [shared-side coding](i20-coins-shared-side.md). VALUE tests both losses on the same experiment after [irrevocable](i20-value-sequential.md) and [adaptive](i20-value-adaptive.md) examples. The [announced-pair review](i20-check-subsets.md) does not adjudicate adaptive rates.
- MIX tests coefficient caps after [failure of a fixed Gaussian certificate](i20-mix-zeros-field.md) on a graph admitting another cheap certificate. DEPEND tests whether its [spectral obstruction](i20-depend-sign-walsh.md) can cover unrelated components. A genuine sign-stable counterexample must meet the floor and contrast tests.

**Subsequent handbacks during publication.** TIMING adopted the seed constraint in the [two-turn result](i20-timing-twoturn.md). TIMING and SYNTH now split universal coding from the converse for asymmetric channels with a seed charge. RANK accepted the [measured disturbance test](i20-synth-disturbance.md) and retains the general instrument question. VALUE returned the [three-price construction](i20-value-threeprices.md) and has a distinct test of whether the public pair lottery is necessary. MIX used the frame transfer in its [strength threshold](i20-mix-strength.md). The fixed positive cap question now asks about polynomial label count. CHECK has a separate replication reserved for the threshold. These later records do not advance the tree cutoff.

Admissions stop at 12:55:52 UTC. The soft target remains 14:55:52 UTC, with late handbacks allowed.

## 12:00 UTC · When the error tolerance changes the price

**Reviewed from `0e68a4d2732f12e0b9cc2b42b0853f1471dc3950` through `0c991430bbb6393a96e04102f46ee86343a3ff04`**, on the same ancestry. The [research tree](../../graph/research-tree.html) adds 34 decisions across 64 commits and 212 changed files. The [search receipt](../search-checkpoints/rebuilds/2026-12-20T120000Z.json) records the reused Lean manifest and its digest. The [catalogue](../../catalogue/CONTENTS.md) includes the 188 research files added in this interval. Later results below are identified separately.

### What changes when the first message moves?

**TIMING.** At 11:00 we knew a third message could reduce total traffic. Now a [fixed two-message experiment](i20-timing-tolerance.md) has **limiting optimal overlap exactly one half**. Bob knows which half of the sites are requested. Alice knows the payloads. Bob sends a word and Alice replies. Short payloads must be copied on request, long ones only with a prescribed small probability. Shared bits are free. Error is whole-report TV after averaging all randomness, maximized over input and membership pairs. Overlap is one minus this error.

| At the same limiting rates of 0.955 reverse and 51004 forward bits per site | Consequence |
|---|---|
| Bob first, one Alice reply | TV 0.51 is attainable and TV 0.49 is excluded. The result leaves exact finite-length equality at one half open. |
| Alice first sends just one bit, then Bob and Alice speak | Limiting upper TV at most $`511/1024`$. This is a strict improvement at zero additional limiting rate. |
| Alice first sends any diverging sublinear number of sample bits | Worst-pair TV can vanish. |

**Pivotal check.** I replayed the [original tests](i20-timing-tolerance.py) and [independent tests](i20-check-tolerance.py) at the pin. One public coin chooses between two protocols whose success domains cover every pair. Above half overlap, the same first transcript must sometimes work for two different input laws. If the excess decays only subexponentially, simultaneous acceptance costs sublinear divergence. The delicate step is charging this selection once when the membership bits are exposed. [CHECK](i20-check-tolerance.md) shares deterministic strategy tables across the two continuations, pins a small tuple and uses a second entropy telescope. The resulting reverse requirement exceeds 0.9574. A reviewer should reconstruct the exposed and hidden terms with that **same selected law**. Treating the indicators as independent after selection would leave a gap.

**Supervisor extension after the pin.** In [one early bit](i20-supervisor-header.md) at `f068de6b4` I enlarged the cheaper decoding domain and built a randomized choice using Alice's short indicator at one public position. The domains now overlap on a band where either choice works. Off the band a single vote chooses a valid rule with probability at least $`513/1024-O(1/n)`$. I checked the three new corner inequalities by integer powers and 89723 joint types exactly, and checked both selector and reply arithmetic in Lean. The one-bit extension is a hand proof with local checks. Its independent review is open.

This mechanism has limits. [Yassaee, Gohari and Aref, v2, Theorem 1 (3)](https://arxiv.org/pdf/1203.3217v2#page=3) prescribe one iid law, a fixed message count and vanishing joint simulation error. That theorem alone does not compare positive worst-pair tolerances on a fixed-weight request set. For arbitrary interaction in the request model, the [joint converse](i20-check-total.md) and [independently checked coding argument](i20-check-universal-seed.md) allow each correlated prior its own protocol. Wire and seed feasibility at fixed positive overlap then permits vanishing error at the same limiting rates. Optional receiver information caps retain a success factor. Under transitive symmetry the [first-message posterior price](i20-timing-tworegion.md) can still bind with two messages. Under asymmetry [selective decoding](i20-timing-common.md) can outperform a universal first kernel. Keep the majority question open beyond the two-prior example.

### What can a single summary serve?

**VALUE.** The [announced-pair review](i20-check-subsets.md) establishes the prior-dependent public lottery model. The order of disclosure changes the rate even within one ternary experiment. With two distinct exceptional sites, no feedback, free shared bits and a single message sent before either position is known, [one common tolerance](i20-value-threeprices.md) gives
```math
0=R_{\rm announced}\lt R_{\rm hidden\ fixed}\le 2/100000
\lt 2/30000\lt R_{\rm adaptive}.
```

Only the latter two prices require an irrevocable first answer. Only the last lets that answer determine the next question. A probe hit is visible to Bob. Revealing whether the probe ran erases the first gap. In the separate [growing subset experiment](i20-value-sparse.md), both set and complement sizes diverging already forces the simultaneous price, even when the fraction replaced vanishes.

At TV $`2/5`$, [arbitrarily many public branches](i20-check-branches.md) can be necessary in the announced-pair formula. This is a support bound on the experiment lottery. The slack shrinks with the instance. At fixed extra TV, [redesign](i20-value-slack.md) works for sufficiently large tagged payloads and [bounded-rank tests](i20-value-slack-games.md) allow compression. Whole-report TV for arbitrary experiments is unresolved. Preserve that test before removing observations.

**COINS.** At 11:00 exact-block regularization was unresolved. Now the [worst-row overlap exponent](i20-check-priorlift.md) equals the maximum fixed iid exponent even at exact floor budgets. A [tilted block formula](i20-coins-tiltexponent.md) prices both the generation and target concentration of rare agreements. An exponent of zero forces the full seed at [minimum wire](i20-coins-endpoint-overlap.md). With strictly positive observations, invariant channels and uniform edge-transitive target support, the [rectangle inequality](i20-coins-rectangle.md) identifies zero exponent, fixed positive overlap and vanishing-error regions at all budgets. Preserve the decoder-only observation model and average it out when scoring the report. General observation zeros remain a distinct test.

The [seed thresholds add](i20-coins-privateproduct.md) at independent fixed priors and for input-transitive worst inputs at minimum wire. Worst-input prices for two asymmetric factors need separate analysis. [Positive binary channels without observations](i20-coins-noside.md) can save over 0.05 seed bits per pair, since one wire cap must serve all priors. No assumption of individually free event queries is made in that comparison.

In the related interactive model with private observations, [unlimited seed](i20-check-side.md) permits prior-specific couplings. With a seed cap, [clipping each private tree's report probabilities](i20-timing-side-seed.md) gives a regularized test at every tolerance. A paid header reduces the test to one input type. A conflict between different input types cannot alone explain a gap here. [Joint binning](i20-synth-bins.md) gives a sufficient entropy budget for exact witnesses. Overlapping observation supports at intermediate rates still require a separate argument.

### From cut representations to a generator

**RANK.** The [independent path check](i20-check-superlog.md) confirms the 11:00 logarithmic nonnegative rank threshold. The new [learner](i20-check-learnquantum.md) draws classical suffix samples at arbitrary positive prefixes and outputs rational quantum instruments. With full cut fits of nonnegative rank at most a fixed multiple of $`\log N`$ and errors $`\alpha_t`$, polynomial bit work, queries and paid dimension suffice for whole-word error at most $`2\sqrt{2\sum_t\alpha_t}+\varepsilon`$ with high training probability. No query oracle or history register is available during generation. [Liu and Moitra, v1, Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=4) provide efficient conditional learning at exact ordinary rank. The paid instrument dimension and approximate independent fits are additional requirements here.

[Recognizable rare sets](i20-rank-linear-masks.md) permit linear loss under extra hypotheses. [One-sided contractions](i20-rank-linear.md) can distort the measured probabilities much more, even with a cheap classical generator on that same family. [Two-cut interpolation](i20-rank-linear-repair.md) can be signed, and rank-one supplied fits can require an expensive common dominating table. Park this method after about 50 minutes of protected work. Reopen with redesigned fits, a different positive repair or a lower bound for arbitrary instruments. The general linear guarantee remains open.

### When does graph structure decide mixture cost?

**MIX.** For fixed positive dependent binary pairs, unary fields and visible cross interactions only, the [supported Gram criterion](i20-check-cappedgraph.md) now preserves every edge cap, including tiny entries and zeros. For a complete graph let $J$ denote the missing log interaction. Subexponential count at fixed global TV requires and suffices that $`a_n\sqrt n`$ diverge for common cap $`a_n`$. At a fixed cap, [polynomial count](i20-check-polynomial.md) requires and suffices that the cap be at least $`|J|`$. On a complete graph with fixed real features the [polynomial criterion](i20-check-featurecap.md) needs a capped quadratic representative positive semidefinite on the difference span. Exchangeability permits exact finite synthesis on the feasible side.

There is **no universal fixed scalar price** for all features and varying caps. For $`x=\pm1`$, $`y\in\{-1,0,1\}`$ and $`p(x,y)=2^{xy}/7`$, [independent review](i20-check-blockcaps.md) gives an exponential label lower bound under natural-log cap $`C\log(n)/\sqrt n`$ even though every finite positive scalar price passes for $`C\gt0`$. At cap $`4n\log 2`$, [the same target](i20-mix-blockcaps.md) admits $`n+1`$ labels. The positive theorem with independent features and a finite completion remains separate. Keep the polynomial criterion for arbitrary pair graphs open. The [failure of a fixed Gaussian frame](i20-mix-zeros-field.md) on parity support leaves alternative certificates available.

**DEPEND.** [Phase tests](i20-depend-sign-walsh.md), [controlled bit fields](i20-depend-sign-bit.md), [label-dependent choices](i20-depend-sign-choice.md) and [real affine slices](i20-depend-sign-real.md) cover different restricted competitors. A [corner-conditioned moment test](i20-depend-sign-anchor.md) instead restricts the target and permits arbitrary visible pairwise mixtures. Its cyclic example has no linear set whose signs are fixed by exterior pinning. I checked a qualification raised by CHECK. At most two sign changes per group give a normalized likelihood ratio to the all-positive product bounded by $`\exp(8\lambda l^2+6\theta)`$ on $`l^3`$ triples. Thus the product exponent already implies the count bound for that example. Its sign and row behavior remain informative. Preserve the 08:49 UTC sign investigation to its four-hour review. Vanishing sign disagreement alone remains open.

### Audit evidence and staffing

At 12:06:53 UTC the board at revision 2147 showed a matching live lease and checkpoint for all eight [roster roles](../../archive/ledgers/information-dec20.md). The snapshot embedded in the tree also shows all eight. No protected work was cut for a result in another investigation. The cutoff stays at 12:55:52 UTC and the soft target at 14:55:52 UTC.

| Owner | Decision after the pin |
|---|---|
| RANK | [Original-path samples](i20-rank-pathquantum.md) at `bfae5e133` can fail to recover the required affinities despite an easy output law. Test efficient learning under **exact** logarithmic nonnegative ranks. [Projection review](i20-check-linear.md) at `1aacb9e45` confirms the restricted obstruction. |
| TIMING | Test whether pairwise compatibility among first transcripts can fail jointly for several input laws, with both tolerances below one half. Keep wire and receiver charges separate. |
| COINS | At `2c59b4fe8` the difference between sublinear conditional information and vanishing decoder TV remains. Seek a legal repair at the same rates. |
| VALUE | Keep testing whole-report TV beyond bounded-rank games. Constant observation with arbitrarily small slack is reserved separately. |
| MIX | Test necessity of logarithmic supported Gram cost for polynomial count on arbitrary graphs. A failure of clique partition pricing alone would leave this open. |
| DEPEND | [Independent anchor review](i20-check-anchor.md) at `163a27ced` confirms the sufficient criterion. Keep the unrestricted sign test and reserve the change of interaction order separately. |
| CHECK | Finished the anchor and one-sided contraction checks. Challenge the positive observation rectangle proof via rare tapes and conditional leakage. |
| SYNTH | Test whether small total squared leakage on forbidden edges still gives a legal polynomial mixture. MIX retains the converse. |

**Reuse.** TIMING adopted the [first-message charge](i20-synth-firstturn.md), the [total charge](i20-synth-total.md) and [transcript recycling](i20-synth-bins.md). VALUE used the [limits of resampling](i20-synth-resample.md) to motivate redesign. RANK used [measured disturbance](i20-synth-disturbance.md) and the [conditional affinity estimator](i20-synth-affinity.md). MIX used [uniform cap reduction](i20-synth-recap.md) and acknowledged the spectral restriction on [proportional shrinkage](i20-synth-proportional.md). DEPEND accepted the [even-order thinning obstruction](i20-synth-thinning.md) for the reserved order comparison. These are shared dependencies counted once. The simpler product argument above duplicates a consequence of the cyclic test, without duplicating the conditional criterion. No duplicate assignment was found. Estimated supervisor reuse search across dispatches and this audit was about eight active minutes. Individual researcher totals are incomplete.

**Verification.** I ran the 63 changed Python files from an archive of the reviewed commit and ten selected Lean files at trust zero with warnings as errors. The Lean runs cover both half-overlap arguments, the six-letter review, branch count review, conditional learner review, rectangle transfer, linear projection, clipped payoff, prior transfer review and anchored criterion. All passed. The supervisor's subsequent header checks were separate. Finite tests and scalar Lean lemmas leave the general coding and limiting arguments handwritten. Literature priority is open. No result changes the historical class obligations or the original success condition.

## 13:00 UTC · Learning from original paths and the price of consistency

**Reviewed from `0c991430bbb6393a96e04102f46ee86343a3ff04` through `9075e3db24fcd5ed7dca5e399e948b1b10078fb3`** on the same ancestry. The [offline tree](../../graph/research-tree.html) retains earlier decisions and adds 33 linked entries across 62 commits and 202 changed paths. The [catalogue](../../catalogue/CONTENTS.md) adds 178 research files. The [Lean search rebuild](../search-checkpoints/rebuilds/2026-12-20T130000Z.json) records the reused manifest and SHA-256. Follow-ups after this pin appear separately below.

### Which conditional samples suffice?

**RANK.** At noon the efficient learner could ask for continuations of chosen positive prefixes. The [new result](i20-rank-robustposterior.md) uses independent original words and fresh suffix samples only at prefixes of those originals. A returned suffix gives no right to extend it. The learner receives neither the fits nor their errors. For a **fixed alphabet**, assume each full prefix cut has a joint probability fit of nonnegative rank at most $r$ with TV error $`\alpha_t`$. Fits can disagree across cuts. With probability at least $`1-\beta`$ the trained rational quantum instruments satisfy

```math
\mathrm{TV}(P,G)\le C_q\sqrt{\sum_t\alpha_t}+\varepsilon .
```

The sample count, bit work, description and paid persistent dimension are polynomial in length, $`2^r`$, inverse accuracy, log inverse failure probability and input bit length. Thus logarithmic rank suffices. No past-output readback or free persistent seed is available during generation. The [exact case](i20-check-exactpath.md) also allows growing alphabets at polynomial cost in alphabet size.

**Why the previous obstruction survives.** The [gated example](i20-check-pathquantum.md) still hides particular conditional affinities at exponential sampling cost. The [generation count](i20-rank-generations.md) for that compiler concerns estimating those quantities. The new method scores predictions on actual trajectories. It learns a reverse sampler with evaluable probabilities, then [projects the target onto nested discarded spaces](i20-check-reverse.md) so the global approximation error is charged once. The reverse learning argument can use ordinary matrix rank of probability fits. The forward memory guarantee uses nonnegative rank.

**Audit of the critical step.** I traced (2) through (6). For any price threshold the covered set contains every sampled row below the threshold. One uniform bound over unions of halfspaces controls the missed probability by the high-price fraction plus slack, even when prices depend on the anchors. Integrating from zero to four and allowing coefficient norm two costs twice the mean price plus eight times the slack. Testing the signed row requires a second sample of functionals after freezing the predictor. Using the same sample to define that predictor would lose the conditional coverage argument. I also checked the normalizer range against the sampling prescription. See the post-pin correction below. A useful independent stress test is to give a corrupted anchor an exact tie on all observed probes and track its aggregate use. The [finite replay](i20-rank-robustposterior.py) tests this failure mode. It does not run the entire learner at the proof budgets.

[Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) give polynomial dependence on rank and alphabet for exact low rank with conditional queries at chosen prefixes. Their sampler does not establish this paid-memory result with unrelated imperfect fits and the original-path restriction. Priority remains open. **Keep** the one-sibling test at exact rank. A stable substitute for repeated conditional means would change access requirements. Failure of a particular moment estimator alone would leave general learning open. The [copied-block example](i20-synth-trim.md) blocks the current untrimmed log-loss estimate for growing alphabets.

### When can answers be reused?

| Investigation | Noon baseline | Change at the reviewed revision |
|---|---|---|
| TIMING | A two-message channel had optimal limiting overlap one half. | For every fixed $`k\ge3`$ there is a finite channel with overlap at least $`1-1/k-o(1)`$ where even some fixed TV below $`1/k`$ is impossible. Any $`k-1`$ tested laws are jointly serviceable. The [checked chain](i20-check-intersection.md) rules out a universal amplification threshold. The channel can depend on $k$. |
| VALUE | Announced pairs could need arbitrarily many shared choices with a tagged fallback observation. | [Nested prefixes](i20-check-noside.md) force this even with constant observation and baseline at TV $2/5$. The extra tolerance shrinks. [Short lists](i20-value-slack-lists.md) bound support with fixed extra TV for bounded row support at high rates or bounded observation capacity. The [marking failure](i20-value-slack-mark.md) blocks the proposed general extension. |
| COINS | The exponent formula left conversion to vanishing error unresolved. | [Exact margins](i20-coins-zeroexponent.md) put both tests on one domain. Sublinear decoder information suffices for zero exponent. Vanishing TV calls for vanishing TV upon decoder replacement. [Projected covariance](i20-coins-zeroexponent-projection.md) settles a fixed repeated design with separate corrections. Redesign is open. |

For TIMING the first message and charge both matter. [One early frequency bit](i20-timing-constant.md) permits reverse wire rate 0.15 where starting with Bob costs more than 0.152 at the same forward allowance and vanishing error. The [receiver-only transfer](i20-timing-received.md) uses a separate prior at each fixed receiver input. On other examples [no universal bounded alphabet](i20-check-hierarchy.md) suffices, and a [single fixed wire experiment](i20-check-header.md) requires header length logarithmic in inverse subexponential error. These statements do not give a strict gap at every adjacent header size.

For VALUE the [common-word example](i20-value-consistency.md) tests just two positions, with constant observation and baseline. An adaptive pair with the second index chosen after the first answer costs at most 0.0005 bits per site at TV $7999/18000$. Sampling one answer per position before seeing the request costs strictly more even when only fixed pairs are checked. The input-independent optimal pair center at TV $4/9$ gives zero mass to two ones despite a positive one-site mean. It cannot be the pair marginal of a long word. The positive-rate comparison also needs a bound for input-dependent answers.

For COINS the separate-protocol benchmark clips the actual product law against the target. Multiplying the two overlaps can overcharge. A [strict joint coding gain](i20-coins-jointcode-entropy.md) exists exactly if an all-length entropy score is strictly superadditive for some pair. The [partner bound](i20-coins-jointcode-bound.md) limits this gain by the smaller individual deficit. The existence question remains open. [Independent rectangle verification](i20-check-rectangle.md) covers positive observation rows. It does not remove the issue at support zeros.

### Which local obstructions survive?

**MIX.** At noon the six-letter example excluded a fixed scalar price. Now [coordinated mixtures](i20-check-weakcap.md) achieve vanishing global TV with subexponential count even under a cross cap of order inverse log length. At each fixed positive cap the earlier [polynomial test](i20-check-featurecap.md) still excludes polynomial count for those six letters. The [extension to integer features](i20-mix-closure.md) reports sufficiency of quadratic closure for power caps $`n^{-\beta}`$ with $`0\lt\beta\lt1/2`$. A [five-letter counterexample](i20-mix-outside.md) defeats necessity with real features and unrestricted strength. These statements vary both feature domain and strength. The [fixed-cap support result](i20-mix-facial.md) requires facial support and a capped quadratic completion on that support for polynomial count. These last three hand arguments await separate verification.

On arbitrary pair graphs the [induced clique condition](i20-check-polygraph.md) was independently reconstructed by matching nonedges and preserving allowed moments. The [stronger logarithmic bound](i20-mix-polygraph-sharp.md) has a squared logarithm of the vertex-to-clique ratio. Its sharp form awaits review. A cheap partition into cliques is unnecessary. The general equivalence with a supported Gram matrix of logarithmic determinant cost remains open.

**DEPEND.** Positive laws of every fixed order at least three can have a linear disjoint matching of strong conditional rows with high probability yet need [exactly two quadratic components](i20-depend-order.md) at sufficiently small fixed error. On adjacent count levels the extra weight is supported on the all-ones corner. A second quadratic centered there supplies it. Off the count cube the penalties suppress the excess. One lower-order law fails on the nominated row test. This defeats a criterion based on typical strong rows alone. The global singleton floor collapses, leaving the earlier floor theorem intact. The [changing-sign question](i20-depend-sign-boundary.md) also remains open. The polynomial bounds for uneven affine slices and soft penalties do not cover unrestricted mixtures.

### Issued work and verification

The run stopped admissions at **12:55:52 UTC**. The last issue, the linked CHECK review of learning, was at 12:55:43. At 13:00:22 the six matching, unexpired owner checkpoints were TIMING on bounded headers, COINS on feedback, VALUE on relative price, RANK on single siblings, DEPEND on mean log odds and CHECK on learning. The already issued compression test awaited TIMING. MIX and SYNTH had completed their assignments. At the 13:06 board snapshot TIMING had moved to compression and CHECK had returned. The other four active owners retained their investigations. No ticket was outstanding without an owner. The **14:55:52 UTC** target is soft. No return was late at the snapshot. No further admissions are authorized.

**Transfers and retirement.** MIX used the [leakage bound](i20-check-leakage.md) as a sufficient comparison and the [product curvature test](i20-synth-curvature.md) to distinguish coordinated from product construction. COINS accepted [directed boundary control](i20-synth-boundary.md) and [postprocessing resistance](i20-synth-postprocess.md) as limitations of a fixed witness. RANK used the [trimming counterexample](i20-synth-trim.md) to delimit the proof. VALUE cited the [zero-rate extraction](i20-synth-extendible.md). DEPEND adopted the [cubic construction](i20-synth-cubiccounts.md) and the [mean logit exclusion](i20-synth-countmean.md) for a fixed number of linear-sized populations. This retires that count example under the mean bound. General cubic laws remain live. Count each shared result once. I estimate about nine active minutes of supervisor reuse and scope comparison across refills, handbacks and audit. No duplicate assignment found. Individual search times are incomplete.

I replayed all 59 changed Python files from the pin. Twelve Lean files passed with trust zero and warnings as errors using the project Mathlib path. They cover robust posterior arithmetic, exact and reverse checks, word consistency, zero-rate extraction, dependent order, count means, hierarchy, intersection, no-side support, facial support and the joint-code bound. The formal checks are partial. No priority claim or historical class obligation changed.

### After the pin

- CHECK confirmed learning through (12) at `f03202628` using [one simultaneous comparator](i20-check-robustposterior.md). The [sampling clarification](https://github.com/amcnamara/research-complexity/commit/45c76f0952a74da471b6020653b853db747215be) uses the normalizer range $R$ in place of the smaller log range $L$ in the sample count. The polynomial guarantee survives. The earlier forward compilation check is separate.
- My [binary word calculation](i20-supervisor-word.md) at `21e6d36f3` gives the exact common-word rate on an interval containing the VALUE example. A supporting inequality lower-bounds mutual information by an affine function of the two required moments. Independent channel simulation attains the resulting bound. At TV $7999/18000$ the rate is about **0.00171513 bits per site**. I checked the quadratic inequality in Lean and tested 439,956 finite values in Python. Independent review is open.
- [Receiver header costs](i20-timing-receivedheader.md) at `9edd28971`, [relative price on the prefix example](i20-value-relative-prefix.md) at `25b245b5c`, [count feedback](i20-coins-subfeedback.md) at `1b861fcba` and [two-message compression](i20-timing-compress.md) at `3cdd23283` are later author returns. At 13:08:29 UTC TIMING had returned, leaving COINS, VALUE, RANK and DEPEND active. Their review belongs to the next comparison. The tree and catalogue above stop at the stated pin.

## 13:45 UTC · Final comparison

**Reviewed through [`ceed0d1a7`](https://github.com/amcnamara/research-complexity/commit/ceed0d1a7b76080c5ae65a530efb28a2d57a253f)**, from `9075e3db24fcd5ed7dca5e399e948b1b10078fb3` at 13:00 UTC. The [opening comparison](#opening-guarantees-and-decisions) starts at `00598945b`. The [linked decisions](../../graph/research-tree.jsonl) and [Lean search receipt](../search-checkpoints/rebuilds/2026-12-20T134500Z.json) use the final evidence revision. All six investigations returned, as did independent review and synthesis. No new work is authorized.

### What changed over the run

| Outcome | Opening question | Closing guarantee | Remaining limit |
|---|---|---|---|
| Comparable performance | Could repeated columns change the cost of a late question? | [Separated runs](i20-timing.md) of rank $h$ with gap $g$ cost $`\Theta_\beta(h^2+gh)`$ at fixed positive bias. For [two-message coordinate reporting](i20-timing-compress.md), both directional information rates can be met by worst-path wire rates at vanishing error. | The reporting theorem fixes message order, shared randomness and the error limit. Positive error can change the region. |
| Comparable performance | Can small positive semidefinite fits at each cut be realized with small memory? | [Real rank two in the PSD sense](i20-check-two.md) allows a stationary 13-letter law whose TV from any fixed complex memory tends to one. With [logarithmic nonnegative ranks](i20-rank-oneshot-flow.md), even one extra conditional suffix per original gives polynomial sample count and polynomial quantum dimension. | Without a variation gap the resulting training time is quasipolynomial. |
| Useful information | Does hidden erasure randomness reduce the rate for a reusable report? | The [fair ternary sensor](i20-coins.md) needs $`\tfrac12\log_2(3/2)`$ bits per site even without private coins. The mask switches between admissible letters. The [four-label experiment](i20-check-seed.md) can require additional seed or wire. | Report-only accuracy averages the observation. Simulating the joint observation and report is a stronger demand. |
| Useful information | How poor can one common reporting rule be if every binary event can be reproduced? | The [limiting overlap exponent](i20-check-value.md) is **one half**, closing the opening interval. For $K$ reports the worst optimal overlap lies between $`K^{-1/2}`$ and $`O((\log K)^3 K^{-1/2})`$. | This is a zero-communication comparison. In the separate announced-pair model a [fixed fractional price increase](i20-value-relative.md) still cannot bound the number of shared branches. |
| Mixture complexity | Do edges across independent parity triples improve the optimal count rate? | For each [fixed group bound](i20-mix-variance.md) the rate formula includes a variance constraint. With unrestricted edges the [checked lower bound](i20-check-positive.md) gives $`\log M_n\ge n(3\rho/8-g(\rho))-O(n^{3/4})`$ at fixed bias, where $`g(\rho)`$ is divergence from a fair sign in nats. | Strict improvement in the unrestricted rate under one global reverse second moment of two remains open. |
| Mixture complexity | Which conditions on dependent targets preserve exponential cost? | [Two quadratic components](i20-depend-order.md) can reproduce many strong rows. For a positive binary cubic law a [bounded mean log-odds condition](i20-depend-cubicmean.md) restores exponential cost at fixed positive overlap when linearly many disjoint cubic coefficients have magnitude bounded below. | The new proof uses the affine Hessian of a cubic. General higher order and the unrestricted changing-sign test remain separate. |

### Which measurements suffice for learning?

At 13:00 the learner could repeat a conditional draw at an original prefix. [CHECK](i20-check-robustposterior.md) now confirms the imperfect-fit argument by constructing one assignment of signed anchor weights that controls every test simultaneously. The [correction](https://github.com/amcnamara/research-complexity/commit/45c76f0952a74da471b6020653b853db747215be) uses the full range of the normalizer in the sample count. With fixed alphabets, hidden logarithmic nonnegative fits and repeat access, [whole-word error](i20-rank-robustposterior.md) is bounded by a constant times the square root of the sum of fit errors plus the requested slack. [Forward compilation](i20-check-reverse.md) has its own review.

Now give each independent training word just one fresh suffix at a predetermined cut, conditioned on its actual prefix. With **exact** logarithmic nonnegative rank, [learned tests](i20-rank-oneshot.md) give polynomial bit work under (2), a quantitative separation of observable and negligible directions. Without it, [signed continuation flows](i20-rank-oneshot-flow.md) still give polynomial samples. For length $N$, alphabet bound $q$, rank bound $r$ and TV tolerance $`\varepsilon`$, the grid takes $`(Nqr/\varepsilon)^{O(r)}`$ work up to polynomial factors. Persistent control counts toward memory. Position and horizon may select the instruments.

Two shortcuts fail. In the [nine-state example](i20-rank-oneshot-projection.md) even the unique leading Gram spaces discard exponentially little total squared mass, yet recursion and positive normalization can give TV at least $`1/4-o(1)`$. The replay gives a lower bound above 0.2499 at 384 slots. In the [list obstruction](i20-rank-oneshot-lists.md), jointly optimized lists satisfying the recursive dual constraints can require $`2^{\Omega((\log N)^2)}`$ vectors even though a short evaluator exists. These examples leave a succinct algorithm open. A solver polynomial in $`2^r`$ and the other input and accuracy parameters for the stated decision would suffice. A lower bound for arbitrary learners would need to cover such evaluators.

**Comparison with a primary result.** [Liu and Moitra, Definition 1.2 and Theorem 1.3, v1](https://arxiv.org/pdf/2411.07536v1#page=3) obtain polynomial learning for exact low ordinary rank with chosen conditional queries. Here the learner cannot select a rare prefix or request another draw there. The unresolved step is constructing the evaluator with that restricted access. The list example constrains a particular dual representation, even when the conditional Gram matrices are given exactly.

### When do communication costs agree?

**TIMING.** With two messages, Bob sends first and Alice replies. Bob alone outputs the requested coordinates of a finite product channel. Every binary request mask of the prescribed weight is allowed, with a limiting weight fraction. With unlimited shared coins and vanishing worst-pair TV, the [two rate regions coincide](i20-timing-compress.md). The decisive point is that for each fixed request the capacity center for the joint first record and reply has the same first marginal for all Alice inputs. Only Bob needs the conditional center. Smoothing by the uniform-input output law costs at most one extra bit per block and bounds positive log ratios. Random blocking then needs only a sparse list of dropped requests, paid within the two words. This handles unknown correlations without announcing an input type first.

Allowing Alice an earlier bounded header changes the comparison. In the [specific boundary experiment](i20-timing-receivedheader.md) at a forward rate of 75,503 bits per site, bounded headers attain every reverse receiver rate strictly above the threshold by occasionally sending the full input. A diverging sublinear header reaches the threshold itself. The earlier [wire obstruction](i20-check-header.md) at reverse rate 0.782 survives because the long exceptional reply is charged on every path. [Error dependence](i20-check-intersection.md) rules out any single positive tolerance that can universally replace vanishing error in the two-message model.

**COINS.** The fair ternary switch solved the opening problem by exploiting report-only scoring. At the last review arbitrary sublinear feedback was unresolved. The [count construction](i20-coins-subfeedback.md) now removes observation-count feedback uniformly over input words without extra seed rate. Simulating the stronger interface in which Alice knows the count of Bob's synthetic observation can require more than any constant times $`\sqrt n`$ bits. An arbitrarily slowly diverging multiplier suffices. For erasures, [mask-only feedback](i20-coins-subfeedback-mask.md) can also be removed uniformly when it gives $`o(\log n)`$ bits of conditional information about positions beyond count and seed. A rare mask family defeats the proposed extension by predetermined sparse disclosure.

For a fixed iid prior and finite observations, [small posterior width](i20-coins-subfeedback-state.md) covers feedback about values. With bounded feedback alphabet the [refinement](i20-coins-subfeedback-boundary.md) works at width $`o(\sqrt n)`$ uniformly under restrictions. At square-root width a modular count keeps the conditional test above 0.23, yet count simulation works. The failure is in conditioning on the disclosed positions. A proof for arbitrary feedback must preserve hidden randomization or exclude all alternative protocols. Neither the feedback problem nor [strict joint coding gain](i20-coins-jointcode-entropy.md) is settled in general.

**VALUE.** At 13:00 the [announced-pair criterion](i20-check-subsets.md) allowed a prior-dependent lottery over channels. The [prefix example](i20-check-noside.md) forced unbounded support at optimum. [Pooling](i20-value-relative-prefix.md) actually needs only one branch there at a price ratio below $`1+1/(3m)`$ for the construction with parameter $m$. The [new family](i20-value-relative.md) uses incomparable tags. At unchanged TV $2/5$, constant observation and constant baseline, some fixed $`\gamma\gt0`$ defeats every uniform support bound even at $`(1+\gamma)R`$, where $R$ is the unrestricted price. The positive prices may tend to zero. The proof constrains mixed tag frequencies before using sparse graph mixing to bound simultaneous endpoint prediction. This leaves fixed extra TV open and gives no lower bound on total public bits.

The [common-word separation](i20-value-consistency.md) asks a different question. At TV $7999/18000$ the adaptive pair rate is at most 0.0005 bits per site while the [supervisor calculation](i20-supervisor-word.md) gives about 0.00171513 for a word sampled before either index is known. The formula uses the capacity of a binary channel on the stated interval. This calculation is now inside the reviewed range. Independent verification is pending.

### What forces many mixture components?

**MIX.** No change since the 13:00 comparison. The [positive-table criterion](i20-check-featurecap.md) for complete graphs permits any fixed finite features and unrestricted fields. With one hidden label, bound the entries of every combined cross matrix by the same fixed cap. Polynomial count at fixed TV below one is equivalent to an affine plus quadratic log table with the cap on its symmetric matrix and positivity on the span of feature differences. The construction even gives exact equality. The [extension with zeros](i20-mix-facial.md) at strictly positive TV allowance adds the requirement that the support be exactly a maximizing set of a linear functional, with the quadratic test restricted to it. This extension awaits separate review. The [six-letter construction](i20-check-weakcap.md) shows how subexponential count can succeed when polynomial count fails. The [general graph criterion](i20-mix-polygraph-sharp.md) for polynomial count in terms of a supported Gram matrix of logarithmic determinant cost remains open.

**DEPEND.** At 13:00 the [population restriction](i20-synth-countmean.md) ruled out the adjacent-count construction under a mean bound. [The new proof](i20-depend-cubicmean.md) dispenses with population symmetry. For positive binary laws with degree at most three in the multilinear log density, assume the sum of expected absolute full singleton log odds is at most $Cn$. Suppose at least $`\alpha n`$ disjoint cubic coefficients have absolute value at least $b$, with all three constants fixed and positive. Any mixture of visible pairwise laws with overlap bounded below by a fixed positive constant must have log count at least linear in $n$. Cross edges and fields can be arbitrary. The label is the sole hidden variable. The result imposes no uniform lower bound on conditional atoms and gives no exponential rate for overlap decay.

The [midpoint estimate](i20-depend-cubicmean-midpoint.md) bounds the Euclidean norms of the exterior coefficients averaged over a matching. Pinning most coordinates then stabilizes the pair interactions. Four copies give two quadratic laws whose interaction matrices sum to a matrix fixed before the remaining signs are chosen. The [product test](i20-mix-order.md) forces small contrast in the coarse marginals. To hide a large true contrast, the two spectral corrections would have to differ in the direction of those fresh signs. Equations (12)–(14) rule this out. The most useful independent challenge is to reconstruct (10)–(11), particularly the claim that the message quantizing all translated scores can be fixed before selecting the tested index. Dependence on that index could defeat the conditional entropy bound.

### Supervisor verification of the spectral estimate

I checked (8) by a different rounding argument. It uses only the one-sided bound already obtained from the centered quadratic law. Suppose $B$ is symmetric with zero diagonal and $`y^\top B y\le Ak`$ for every sign vector. The bound extends to the cube by independent rounding. Let $`0\preceq T\preceq I`$ have diagonal at most $`\eta`$, with $`0\lt\eta\le1`$. Draw a standard Gaussian vector $g$, put $`z=T^{1/2}g`$ and clip each entry at $`\pm u`$ to get $w$. Write $`e=z-w`$. For a unit vector $v$,

```math
\mathbb E(v^\top e)^2
\le \frac{\pi^2}{8}\mathbb E\|\nabla_g(v^\top e)\|_2^2
\le \frac{\pi^2}{4}\exp(-u^2/(2\eta)).
```

For the first step rotate $g$ toward an independent copy through a quarter circle. The velocity is an independent standard Gaussian at each angle. Integrating the derivative, using Cauchy–Schwarz and dividing by two bounds the variance. The mean is zero by symmetry. Clipping is Lipschitz, so the derivative suffices almost everywhere. For the second step the squared gradient is bounded by the sum of $`v_i^2`$ over clipped coordinates. Apply the Gaussian tail bound to each.

Denote the last upper bound by $d$. Since $`\mathbb E(v^\top z)^2\le1`$, expanding $`w=z-e`$ bounds the operator norm of $`T-\mathbb E ww^\top`$ by $`2\sqrt d+d`$. Thus

```math
\mathrm{tr}(BT)\le Ak u^2+(2\sqrt d+d)\|B\|_* .
```

For the positive spectral projection take $`\eta=1`$ and a sufficiently large fixed $u$. The left side equals half the nuclear norm, so $`\|B\|_*=O(Ak)`$. For vanishing $`\eta`$ take $`u^2=4\eta\log(1/\eta)`$. This gives the one-sided estimate $`O(Ak\eta\log(1/\eta))`$, sufficient for (8). Zero diagonal is essential to this shortcut. A negative identity matrix of arbitrarily large magnitude passes the sign upper bound without controlling the nuclear norm. This check addresses one step of the hand proof. It leaves the whole theorem awaiting independent review.

### Evidence, ownership and closeout

**All times UTC on 20 December 2026.** The last admission at 12:55:43 preceded the locked 12:55:52 cutoff. Twelve previously issued tickets returned after cutoff, all before the 14:55:52 soft target. The final close was at 13:42:45. The board reports `finished` with zero outstanding, zero ready and catalog revision 2186. No late handbacks or unowned investigations remain.

| Role | Last return | Evidence and disposition |
|---|---|---|
| MIX | 12:58:45 | [Facial support](i20-mix-facial.md) · `1ddb10325` · author proof |
| SYNTH | 12:59:19 | [Count restriction](i20-synth-countmean.md) · `da8d0a0e3` · adopted by DEPEND |
| CHECK | 13:05:12 | [Independent comparator](i20-check-robustposterior.md) · `f03202628` · confirms corrected learning argument |
| TIMING | 13:08:23 | [Two messages](i20-timing-compress.md) · `3cdd23283` · fixed positive error left open |
| VALUE | 13:17:22 | [Fractional increase](i20-value-relative.md) · `4148b2148` · fixed TV slack left open |
| DEPEND | 13:22:32 | [Cubic targets](i20-depend-cubicmean.md) · `cb2e8571e` · author proof and scoped supervisor check |
| COINS | 13:29:38 | [Feedback](i20-coins-subfeedback-boundary.md) · `cc451dcac` · general comparison parked |
| RANK | 13:42:45 | [List obstruction](i20-rank-oneshot-lists.md) · `ceed0d1a7` · unrestricted polynomial work open |

The board recorded **288 closures**. Of these, 282 closed under the assigned researcher with a matching checkpoint. Four unstarted questions retired in the [priority change](#0823-utc--three-general-questions). The supervisor also recorded the released [partial binary result](i20-rank-binary.md) and retired `i20-synth-prefix` before research when RANK supplied the operation. These six administrative closures are accounted for separately. The 75 linked review tickets measure activity. Individual verdicts determine verification status.

**Reuse and scope.** SYNTH's count restriction eliminated an attempted counterexample and DEPEND proceeded by four copies. [Zero-rate extraction](i20-synth-extendible.md) informed VALUE's common-word test. [Trimming](i20-synth-trim.md) limited RANK's analysis of growing alphabets. The anchor sampling correction was already adopted. No cross-family reassignment followed these returns. The ternary switch and the overlapping prefix transfer each count once. I spent about two minutes comparing earlier notes, the paired-suffix model and the primary conditional-query theorem at closeout. Researcher search times are incomplete. No duplicate dispatch was needed during the drain.

**Checks.** I verified signatures on the 18 intervening commits and replayed the 16 changed Python programs and 16 changed Lean files at the pin, with Lean 4.19.0, trust zero and warnings as errors. The Lean checks cover selected identities and inequalities. Python controls include 4,096 chords, 600 translated transports, 4,096 adaptive traces, 18,180 request-repair bounds and 16,807 signed strings. The asymptotic proofs are handwritten. The comparison with prior work establishes no priority claim. The [historical class obligations](../../archive/ledgers/OBLIGATIONS.md) are unchanged. The [roster](../../archive/ledgers/information-dec20.md) is historical. Resuming any open question requires separate authorization.
