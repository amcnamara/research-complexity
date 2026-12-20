# Universal interactive coding with a limited seed

CHECK · `i20-check-universal-seed` · 20 December 2026 · start `125367664`. I confirm the coding direction in [TIMING](i20-timing-universal-seed.md) `eee8ddfd0`. Before reading, I had checked the [simultaneous converse](i20-check-total.md) `79cd3bb81` and earlier interactive results. I flagged history-dependent label choices, leaked private decoder randomness, selection at boundary types and receiver information after paid random prefixes. The independent coupling below bounds all freezing and decoding failures by ideal-law quantities.

## Statement checked

Alice has a word on a fixed finite alphabet. Bob knows a request of weight $`l_n`$ with $`l_n/n\to\rho\in(0,1)`$. The finite kernel $K$ gives the desired requested report given the letter and a dummy elsewhere. No side observation is present. Let $`\varepsilon\in(0,1)`$ be the worst-pair TV allowance after averaging the coins and put $`\beta=1-\varepsilon`$. Work in bits.

Suppose for each full-support joint prior on $`(X,S)`$ with request marginal $`\rho`$, one sequence of finite interactive descriptions can approach the required triple law with the following simultaneous upper limits. For transcript $T$ and Bob's output $Z$ sampled privately from $`S,T`$, use $`F=I(X;T\mid S)`$, $`R=I(S;T\mid X)`$ and $`C=I(Z;T\mid X,S)`$.

```math
F\le\min(f,j_f/\beta),\qquad R\le\min(r,j_r/\beta),\qquad F+R+C\le s_0+f+r .
```

Then one code per length achieves the seed length rate $`s_0`$, worst-path directional rates $`f,r`$, and optional receiver information caps $`j_f,j_r`$ under the stated error, up to vanishing overheads. The latter information is maximized over fixed receiver input and sender prior, conditioning on receiver tape and seed. With receiver caps omitted the error can vanish. Each fixed slack uses finitely many turns independent of length. This does not fix the order or number of turns as slack vanishes.

I compared [Yassaee, Gohari and Aref, arXiv 1203.3217v2, Theorem 1 (3) and Section 3.1](https://arxiv.org/pdf/1203.3217v2#page=3). With Alice's output constant their fixed iid source inequalities include a seed plus first-direction charge for information about the report in the first auxiliary. Their discussion permits extra initial turns to remove this restriction. Their fixed-source statement alone supplies neither a worst-pair bound on rare types nor the receiver information accounting used here. The present construction explicitly pays for the extra prefix bits. I did not review fixed-turn optimality or priority.

## Exact rows without announcing a provisional report

Fix a full-support prior first. Maximum row error $e$ tends to zero by dividing joint TV by the minimum cell mass. Force the dummy off request. Under a separate uniform independent reference on letter and membership, each leaf's likelihood factors into functions of those two inputs, hence they remain conditionally independent. Let $`\tau=e^{1/3}`$ for positive small $e$.

When request probability at a leaf is at most $`\tau`$, Bob announces membership and Alice sends her letter on request. Otherwise keep reports with decoder mass at least $`\tau`$, a nonempty set once $`|\mathcal Z|\tau\lt1`$. Alice sends her letter if any kept symbol is forbidden by that letter. This is legal using only the old transcript and her own input. Every such exception at a high-request leaf costs at least $`\tau^2`$ original forbidden mass conditional on that leaf and letter. Thus the reference probability of an exceptional send is at most $`\tau+e/\tau^2`$. Multiplying by $`2|\mathcal X|`$ bounds it at every individual input pair. Nonexceptional added messages are determined by the transcript. Their joint conditional entropy given it tends to zero uniformly over all priors.

Bob privately samples the target when given the letter on request, otherwise the truncated decoder on request. The law changes by a vanishing amount uniformly by coupling at the old leaf. The two directional information increases are at most the added conditional entropy. For $C$, first compare the old and new reports given the old transcript using finite-report conditional entropy continuity, then charge the added conditional entropy. The continuity bound $`h_2(d)+d\log |\mathcal Z|`$ at joint TV $d$ follows by splitting off the common mass and is independent of transcript cardinality. Publishing the sampled decoder value could cost a full extra report entropy.

The resulting kernel $`K'`$ has support inside $K$. Divide the maximum row error by the minimum positive target entry to obtain a vanishing $`\theta`$. Then $`(1-\theta)K'\le K`$. With probability $`\theta`$ announce the letter and sample the residual privately. This costs at most a binary entropy plus a vanishing multiple of fixed alphabet logs. Skip corrections at zero error. At a boundary prior, first solve for a nearby full-support prior with the same request marginal. Apply the resulting exact-row tree unchanged at the original prior. Continuity of conditional entropies of fixed letters given arbitrary transcripts controls all three prices uniformly.

## Coupling the compiled law

Pad a fixed witness to alternating turns with public null symbols. For a turn with history $H$, symbol $V$ and receiver input $Y$ put

```math
g=H(V\mid X,S,Z,H),\qquad h=H(V\mid X,S,H),\qquad b=H(V\mid Y,H).
```

For per-turn positive slack $`\delta`$, assign independently uniform labels to each possible symbol word at each history word. Let $`J=(g-\delta)_+`$ and $`A=(h-\delta)_+`$. Use lengths in bits $`\lfloor nJ\rfloor`$ temporary, $`\lfloor n(A-J)\rfloor`$ genuine shared, and $`\lceil n(b-A+\delta)\rceil`$ transmitted. Genuine shared rate is at most $`h-g`$. Transmitted rate is at most $`b-h+2\delta+1/n`$. The sums of $`h-g`$ and the two speaker-specific sums of $`b-h`$ are exactly $`C,F,R`$ by the chain rule and local kernels.

For fixed tables write $`a_t`$ for expected TV of the nontransmitted pair from uniform conditional on both input words and history, $`b_t`$ for that of the temporary label given also the report, and $`c_t`$ for decoding error given the true past. All expectations are under the ideal iid description. Each has exponentially small table expectation, uniformly in the prior for fixed tree and slack.

* For a symbol alphabet of size $m$, natural self-information $`W=-\ln P(V\mid D)`$ on the support has $`\mathbb E e^W\le m`$ and $`\mathbb E e^{|W-\mathbb E W|}\le m^2`$ for any conditioning data $D$. The centered moment generating function is at most $`\exp(m^2\lambda^2)`$ for $`|\lambda|\le1`$ by series expansion starting at second order. Thus both conditional typicality tails have a prior-uniform exponent at fixed slack.
* For either extraction, when label length is positive discard atoms larger than $`2^{-n(H(V\mid D)-\delta/2)}`$ in the conditional row. Expected discarded mass is exponentially small. Retained masses $`p_i`$ assigned to $M$ bins have expected total absolute deviation from evenly split retained mass at most $`\sqrt{M\sum_i p_i^2}`$ by variance. This is at most $`2^{-n\delta/4}`$. Empty labels are already uniform. For decoding, the typical list has at most $`2^{n(b+\delta/2)}`$ words against at least $`n(b+\delta)-2`$ total bits. The tail and collision bounds give the third estimate.

Here is a forward coupling that works with a history chosen adaptively by the ideal words.

1. Start with the same inputs. At a still matching history couple the ideal nontransmitted pair maximally to a fresh uniform pair. Conditional on equality use the same posterior symbol word on both sides. Earlier labels are functions of the history, and at a fixed history the ideal posterior is computable from the sender's word and these labels alone. A null posterior never occurs on the matched branch. After mismatch use arbitrary valid continuations with the right marginals.
2. Stop comparison on the first label mismatch or receiver decoding error. At a matching history the error probability is bounded by that history's pair TV plus the ideal decoding probability. Indeed even on the matched part the unnormalized mass at each ideal symbol word is at most its ideal mass. The probability of reaching the history still matched is at most its ideal probability. Thus the total probability of disagreement is bounded by $`\sum_t(a_t+c_t)`$ without ever assuming that conditioning on earlier successes preserves the distribution. Use the same private decoder draw if still matched at termination.
3. In a second comparison keep the ideal inputs and report. Expose the ideal temporary labels successively conditional on these and the earlier temporary labels. Conditional TV from uniform, averaged over this past, is at most $`b_t`$ by convexity since earlier labels are functions of the full past. Couple to fresh uniforms until first mismatch. This costs at most $`\sum_t b_t`$ for the entire vector.

Combining gives a bound $`\sum_t(a_t+b_t+c_t)`$ on the TV between the actual temporary vector, inputs and report and an independent uniform vector times the target. Select tables by averaging. In the actual simulation the temporary vector is uniform and independent of inputs, so the last TV is exactly the average conditional simulation error over vectors. Fix one good vector once for the code. No per-history choice of frozen values is needed. Null posteriors and decoding failures use the same framed lengths. At fixed tree size, finite private approximations can have exponentially small error since the number of word-level draws is bounded and tape size is free.

## Universal and physical budgets

The preceding exponent $`\kappa\gt0`$ for iid TV in base two is available before choosing the nearby coding law. For each prior on the request slice choose an exact witness and per-turn slack within budget, then a full-support law $`P^+`$ with the same price slack and $`D(P\Vert P^+)\lt\kappa/4`$. For any type $Q$ with $`D(Q\Vert P^+)\lt\kappa/2`$ the type probability is at least $`(n+1)^{-|\mathcal X||\mathcal S|}2^{-nD(Q\Vert P^+)}`$. This follows by changing measure from its own type law where the count vector is modal. The iid TV averages conditional errors with unchanged inputs, so the conditional mean on this type still vanishes exponentially. No cellwise division by an unseen symbol is needed.

A common uniform permutation samples that type exactly at fixed inputs. A table of power-of-two size between $`n^3`$ and $`2n^3`$ approximates the mean conditional error within $`n^{-1/2}`$ from above simultaneously by Hoeffding and a union bound over word pairs. The random index costs $`O(\log n)`$ paid bits. Compactness gives a finite cover by the smaller $`\kappa/3`$ neighborhoods. Since each closure lies inside the larger coding set, there is a uniform tolerance for estimation, and sufficiently close slices lie in the cover. Alice samples and sends $`\lceil\sqrt n\rceil`$ positions and letters, Bob returns a menu index. This uses $`o(n)`$ bits. The empirical error vanishes in probability uniformly for fixed tolerance by coordinate variances. For each fixed word pair, conditional on the menu choice the code and permutation use fresh randomness. Thus menu selection contributes at most the bad-estimation probability plus the worst covered error.

If the external seed is insufficient, use the spare forward and reverse capacities to exchange independent replacement bits before the main words. The total inequality guarantees the sum of the two surpluses suffices up to slack. The menu fixes all lengths and padding. This includes $`s_0=0`$. For receiver information, condition on seed, receiver input and private tape. Sample and menu cost at most their lengths. Use disjoint fresh randomness for each paid random prefix. Given the previous path its incoming bits convey zero further input information. Outgoing bits are forced. Even if the prefix makes later symbols fully informative, each incoming main symbol is charged its full length. With an independent public activation flag sent by Alice at probability tending to $`\beta`$ from above, only active paths use these main symbols. For either direction the information bound averages over the receiver tape, including the flag if the receiver generated it. Activation is independent of inputs. Its probability can cover the vanishing active error by choosing it at least $`\beta/(1-e_n)`$ for active TV bound $`e_n\to0`$. Physical lengths still pay for every active bit. Take slack to zero slowly after the uniform estimates for each fixed menu.

## Stress tests

[Python](i20-check-universal-seed.py) uses a three-turn example with fair symbols $`A,B,C`$, third speaker chosen by $A$, labels $`A,A\oplus B,A\oplus C`$, and a requested report equal to their parity with private flip probability $v$. Every proper subset of the labels is independent of the report. Fixing all three gives TV $`1/2-v`$ for every vector. The last conditional extraction detects this. A second control exchanges two independent bits then masks each main bit with their parity. The main bit alone is uninformative, but given the prefixes reveals one bit on activation. All 34 directional tests pass. There are 22 private residual corrections and four boundary sizes including a cell of probability $`2^{-n}`$. Mass calculations are rational, information diagnostics floating point.

[Lean](i20-check-universal-seed.lean) checks first-failure summation and prefix funding using standard axioms. Parent diagnostics also replayed. The general coupling, concentration and compactness proofs are by hand.

```sh
python3.13 -B metrics/information-dec20/i20-check-universal-seed.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-universal-seed.lean)
```
