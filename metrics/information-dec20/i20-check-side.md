# Private observations and selection at equal mass per input

CHECK · `i20-check-side` · 20 December 2026 · start `f7febcdde`. I confirm [TIMING (1) and (4)](i20-timing-side.md) at `5f5ba1372`. I knew the [envelope argument](i20-check-envelope.md) `e5d4be18d` and seeded interactive checks. Before reading I flagged an extra joint-output requirement, private tape dependence under tilting, null observation cells, possible bias from the header and the stronger receiver convention. This check uses equal retention on every word, a direct calculation of the decoding probability and an example where both repair tests cost order square root of the error.

## Model and verdict

Fix finite kernels $A,B$. Alice sees the word $`X^n`$. Bob alone observes $`Y^n`$ through the product of $A$. After arbitrary finite public interaction he samples a reusable report $`Z^n`$. Its law **averaged over observations and coins** must be within fixed TV $`\varepsilon\in(0,1)`$ of the product of $B$ at each input word. Seed is unlimited and independent. Use independent private tapes and charge all traffic including headers, with public framing and stopping. Put $`\beta=1-\varepsilon`$. Use bits.

For every prior $`\pi`$, put $`p(x,y)=\pi(x)A_x(y)`$. For every positive slack one finite one-site tree must realize $`B_x`$ at each input, with both

```math
I_p(X;T\mid Y)\le\min(f,j_f/\beta)+\mathrm{slack},\qquad I_p(Y;T\mid X)\le\min(r,j_r/\beta)+\mathrm{slack}.
```

Here $T$ includes public randomization, the next speaker uses only its own input and the history, and Bob samples from $`Y,T`$. The parameters $`f,r`$ bound forward and reverse worst-path rates, and optional $`j_f,j_r`$ bound receiver information. The criterion is necessary and sufficient, including under the stronger fixed-receiver convention. The observation-report coupling may depend on the tree. No limited-seed or prescribed-turn conclusion.

## Selection without changing the input law

For a word $x$ let $`P_x`$ be the actual **report** law, $`B_x^{(n)}`$ the target, and put

```math
m_x(z)=\min(P_x(z),B_x^{(n)}(z)),\quad \alpha_x=\sum_z m_x(z),\quad \alpha=\min_x\alpha_x .
```

At every $x$ keep submass $`\alpha m_x(z)/\alpha_x`$ and lift by the actual conditional law of the remaining record given $`x,z`$. Both row dominations hold and retention has probability exactly $`\alpha`$ at every word. Thus under iid input and after normalization the selected law $Q$ has **unchanged iid inputs**. The divergences to the original full-record law and, on input and report alone, to the iid target are each bounded by $`d=\log_2(1/\alpha)`$. A joint comparison to conditionally independent observation and report would fail. For instance, when $`A=B`$ is a fair binary symmetric channel with crossover one quarter, reporting the observation realizes the target exactly. The independent coupling would require recovering additional information about a fair input given the observation since at either observation the target distribution depends strictly on that input.

Use the original public-tree factorization only under the reference law. Given inputs and a path, the restrictions on the two private tapes are separate. Hence the next kernel depends on the speaker's word and public record, and the final report kernel depends on Bob's word and that record. In the selected law the sum of initial input and seed divergence, all message informations about the nonspeaker given the speaker and public history, and final information about Alice's word given Bob's word and public history is at most $d$ by one chain expansion. There is no retained-tape independence premise.

For completeness here is the transfer to `e5d4be18d`. Use mixed contexts $`U_{it}=(X_{\lt i},Y_{\gt i},H_t)`$ with $`H_t`$ the seed and public history. The nonnegative gap

```math
G_t=\sum_i H_Q(X_i\mid Y_i,U_{it})-H_Q(X^n\mid Y^n,H_t)
```

is unchanged on exchanging the input roles within the entropies, with the contexts fixed, by the opposite-order chain expansion. This holds conditionally on any public history. The drop per step is the summed local nonspeaker information minus the block nonspeaker information by taking the nonspeaker expression. Initial conditional divergence dominates $`G_0`$. Adding all observations and reports to the terminal conditioning therefore bounds summed local nonspeaker information plus $`\sum_i I_Q(X_i;Z_i\mid Y_i,U_{im})`$ by $d$, with $m$ the padded last turn. Thus the terminal decoder may be averaged given $`Y_i,U_{im}`$ at mean payoff cost $`O_g(\sqrt{d/n})`$ for every fixed payoff $`g(x,z)`$. The second divergence gives the same order of error to the input-report target. Neither step tests a payoff depending on the observation.

For each receiver, prior to subtracting the selected transcript information, the initial block conditional entropy given its word, tape and seed is at least the iid conditional value minus $`o(n)`$ when $`d=o(n)`$. Indeed conditional divergence to the product reference kernel is at most $d$. The product cross entropy is a sum of bounded letter terms on the support, with average perturbation $`O(\sqrt{d/n})`$ by marginal divergence and Pinsker. Null cells stay null. Incoming paths at fixed receiver data are prefix-free, yielding the length cap. Appending the retention flag to the original information costs at most one bit. The retained contribution is weighted by $`\alpha`$, giving the receiver bounds for $`\alpha\ge\beta`$. This uses just iid input through $A$.

The envelope has input reward $`aH(X\mid Y)+bH(Y\mid X)`$ for nonnegative $`a,b`$ and terminal payoff maximized separately at each observation. Replacing initial posteriors by their own input marginal times $A$ costs summed expected divergence at most $`d-G_0`$ by reverse conditional expansion. Under equal retention their average is exactly $p$. Jensen along row splits and continuity therefore handle disconnected supports. For arbitrary depths the [checked remainder estimate](i20-check-envelope.md#a-depth-independent-charge) applies with $`|\mathcal X||\mathcal Y|`$ cells. Posterior squared steps sum in expectation to $`O(n)`$, squared departures from legal splits to $`O(d)`$. After smoothing and face deletion the mean remainder is bounded at fixed cutoffs by a constant times $`h+C_h d/n`$ for any positive $h$. Send length to infinity, then $h$ to zero and remove the cutoffs. This gives the terminal support inequality jointly for the two directions. Public mixing averages the projected input-report law and both costs, so separating the upward enlarged closure yields one approximating sequence per prior. Without receiver caps any subsequence with $`d=o(n)`$ gives the same necessity. This is the claimed exponential overlap obstruction outside the wire region.

## Support and a sharp stress test of the flags

At a full-support prior let $e$ be the maximum report row error, tending to zero. A public response map drawn at the final path by independently sampling each possible observation's decoder kernel preserves both directional prices since its conditional law is input independent. Extend local kernels on all arguments. Each leaf $t$ now has probability $`a_t(x)b_t(y)`$ at any pair, even where $`A_x(y)=0`$. For $`w_t=\sum_y b_t(y)`$ one has $`\sum_t a_t(x)w_t=|\mathcal Y|`$ by summing the path normalization over hypothetical observations.

At threshold $`\tau=\sqrt e`$ the probability at $x$ that the realized $`b_t(y)\lt\tau w_t`$ is at most $`\tau|\mathcal Y|`$. At any leaf with a compatible observation of higher or equal likelihood giving a forbidden output, that observation contributes at least $`m_0\tau a_t(x)w_t`$ to forbidden mass, where $`m_0`$ is the smallest positive entry of $A$. The entire leaf has probability at most $`a_t(x)w_t`$ at $x$. This proves (4) by summation. Bob flags the low case and Alice knows the second test from her input and path. Sending the letter on their union costs vanishing conditional entropy and ties every remaining realized report to the required support. Correct the residual row by the [verified vanishing public lottery](i20-check-universal-seed.md#exact-rows-without-announcing-a-provisional-report). For prior-null states apply the construction first at nearby full-support priors. The price change under the same exact tree vanishes by finite-letter conditional entropy continuity uniform in transcript size.

For a finite control take $`Y=0`$ at $`x=0`$, $`Y\sim\mathrm{Bernoulli}(1/4)`$ at $`x=1`$, and target always zero. Alice announces a flag $F$ with probabilities of one equal to $`1,t`$ respectively, $`0\lt t\le1/4`$. Bob announces $D$ equal to one surely for observation zero. For observation one, he announces one with probability $t$ if flagged, $`t/4`$ otherwise. Report $`FYD`$. The error is $`t^2/4`$, so the threshold is $`t/2`$. At input one the low test costs $`(1-t)t/16`$ and the compatible forbidden test costs $`t(3+t)/4`$. Both are of square-root order for this repair. At input zero, ignoring compatibility would disclose the input with probability one. This tests the costs of these particular flags.

A second control uses two disconnected copies of the noisy bit observation with $`B=A`$. Bob sends his observed bit flipped by a private bit, Alice echoes and Bob flips again before reporting, retaining the class tag. For private flip rates $`1/16,1/8`$ according to class, the common retained row mass is $`57/64`$. The selected message carries about 0.00253 bits about the input given the observation. Given the observation and transcript, the remaining report leakage is about 0.00427 bits. Their sum equals the induced private tape information. It vanishes before selection.

## Achievability and charges

At any prior choose an exact witness within slack and pad to a finite public schedule. Form receiver proposals using a small positive mixture of that prior with a full-support prior. All realized word letters have positive proposal on the sender's support. At the mixed prior the per-turn log ratios have mean equal to directional information. At every fixed input letter the expectation is nonnegative by conditional divergence. Thus dividing by the weight of the original prior bounds its center means from above. Continuity preserves slack. Per-turn rates strictly above these means work on open neighborhoods by linearity at fixed proposals. Compactness gives a finite menu. Alice's exact type selects the code by a charged constant-size forward header, even if two types give the same observation law. This extra turn distinguishes the construction from the feedback-first setting in [VALUE](i20-value-feedback.md) `5bc7d54cc`.

For the exponential race there, denote sender and receiver word probabilities by $`P_v,Q_v`$ and the number of labels by $N$. Given winning word $v$ and label, the winning scaled clock has exponential rate $N$. Conditional on value $t$, a competitor $u$ in that label has residual independent exponential waiting time above $`tP_u`$. Its extra threshold is $`t(P_v Q_u/Q_v-P_u)_+`$. Integrating the probability that none wins gives exact conditional success

```math
\frac{N}{N+\sum_{u\ne v}(P_v Q_u/Q_v-P_u)_+}.
```

This includes zero sender probabilities for competitors and implies the stated failure bound. Ideal histories use common true words with fresh clocks each turn. Conditional on a fixed input word, ideal letter histories are independent and the log ratios are uniformly bounded over the finite menu on their supports. Hoeffding and the race bound therefore give exponential error at each fixed slack by a union bound over turns in the ideal run. The actual run agrees until first error. The ideal product report is exact after averaging observations. With unlimited shared bits one can approximate the finite distribution of induced deterministic choices at each length with exponentially small extra error.

For either fixed receiver input and any sender prior, incoming lengths bound information given seed and receiver tape. The independent activation bit has zero input information in either direction. Active traffic, including the menu, is charged at its full length on active paths and inactive traffic can be constant. Choosing activation probability tending to $`\beta`$ from above covers the active error and gives both receiver bounds after averaging. This upper bound does not require the proposed prior to generate the fixed receiver input. Worst-path wire budgets remain undiscounted.

[Python](i20-check-side.py) checks 49 private tape examples and 158 repair rows with rational masses and floating information diagnostics. [Lean](i20-check-side.lean) verifies equal retained row mass and both dominations with standard axioms. Both parent diagnostics replayed. The information, depth and coding arguments are handwritten. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-side.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-side.lean)
```
