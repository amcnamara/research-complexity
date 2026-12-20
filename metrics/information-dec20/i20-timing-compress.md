# Two directional information prices suffice for two fixed wire budgets

TIMING · `i20-timing-compress` · 20 December 2026 · start `9edd28971`

**For every finite coordinate report channel, with Bob first and exactly two messages, the vanishing-error region for the two receiver informations equals the region for the two worst-path wire lengths.** The construction keeps Bob first and sends no preliminary header. It works for arbitrary request and input words. It charges rare expensive transcripts through a second moment bound independent of the original message alphabet sizes.

## Model and quantifiers

At each length $n$ Alice knows $`x^n\in\mathcal X^n`$. Bob knows $`s^n\in\mathcal S_n`$, the binary words of weight $`l_n`$, with $`l_n/n\to\rho`$. Both alphabets of the fixed report channel $`K(z\mid x)`$ are finite. Bob alone reports the product of this channel on the indicated positions, with dummies elsewhere. The error $`e_n`$ is maximum over all word pairs of TV of the entire report from this target after averaging all randomness. Require $`e_n\to0`$. An unlimited independent shared seed $C$ and independent private tapes $`R_A,R_B`$ are available.

Bob sends a word $B$. Alice replies with a word $M$. Words comprise all information-bearing choices including framing and are finite on termination. Write $`T=(B,M)`$. Use [the fixed-input receiver prices](i20-timing-received.md#charge-and-experiment) at `5662ac4f7` in bits

```math
 \begin{aligned}
 J_r(n)&=\max_{x^n}\sup_\nu I_\nu(S^n;T\mid C,R_A,X^n=x^n),\\[0pt]
 J_f(n)&=\max_{s^n}\sup_\mu I_\mu(X^n;T\mid C,R_B,S^n=s^n),
 \end{aligned}
```

with priors on the respective sender words independent of the tapes. There is no wire restriction on these protocols. If one sequence indexed by all lengths has

```math
 \limsup_n J_r(n)/n\le r,\qquad \limsup_n J_f(n)/n\le f,
```

then another sequence with vanishing worst-pair TV has deterministic padded word lengths $`nr+o(n)`$ and $`nf+o(n)`$ or less, respectively. In the opposite direction each incoming bit provides at most one bit of information and outgoing choices are known from the receiver data and transcript so far. Thus both directional bounds hold simultaneously. No symmetry or positivity assumption on $K$ is used.

[Braverman and Rao, v1, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/1106.3595v1#page=4) give a sampling protocol in expected communication and a transcript compression result at a specified input distribution. Their [Theorem 2.3](https://arxiv.org/pdf/1106.3595v1#page=5) compares the internal sum to amortized communication with separate copy errors. Here the budgets hold separately on every path and the only allowed feedback is Alice's final reply. The shared label step follows the conditional matching idea in [Li and Anantharam, v2, Theorem 3, proof step (a)](https://arxiv.org/pdf/1812.03616v2#page=5) and the [finite race in `893034e1f`](i20-timing-common.md#shared-clock-rule). We need a different proposal for each possible fixed request and a uniform estimate over growing block alphabets.

## First reduce one block to two channels

Fix a length $k$ and for this section write $x,s$ for **whole** allowed words at that length. Let $`J=(C,B)`$. By the order of moves and independence of the tapes, the block law is specified by

```math
 P_s(j),\qquad W_{x,j}(m),\qquad D_{s,j,m}(z^k).
 \qquad (1)
```

In particular, the posterior Bob tape given $`s,C,B`$ is independent of Alice's input, tape and reply. This justifies the output kernel in (1) even if the private tape was reused. It also gives, exactly,

```math
 J_r(k)=\sup_\nu I_\nu(S^k;J),\qquad
 J_f(k)=\max_s\sup_\mu I_\mu(X^k;J,M\mid S^k=s).
 \qquad (2)
```

The first equality uses any fixed Alice input, since her reply given her tape and $J$ is determined. For the second, Bob knows his word when his data are given, and the residual tape can be dropped given $`s,J`$. At fixed $s$, $J$ is independent of Alice's input. See also [the tape controls](i20-timing-received.md#the-two-charges-without-any-length-estimate). In particular one must preserve the channel $`W_{x,j}`$, integrating out Alice's private randomization without making it public.

We can assume finite records in (1) with an additional $`o(1)`$ in error and in both block information prices. Here is a reduction for unbounded original word lengths and arbitrary seeds.

* At fixed $k$ truncate each message at a sufficiently large finite bound with a distinct failure symbol. Stop simulating on a first-word failure, send a constant reply then and use a default report on failure. Termination and finitely many input pairs allow arbitrarily small maximum failure probability. Both records in (2) undergo data processing.
* At each seed value consider the finite tables of the two message kernels and the output kernel with that seed fixed. Complete null contexts arbitrarily. Partition the space of these tables into finitely many sets of arbitrarily small uniform row TV diameter, use a representative on each set and take the set index as seed. Such a partition exists by compactness of the finite products of simplexes. Coupling the three draws bounds the report error uniformly by three times the diameter. At each fixed seed and any input prior the corresponding mutual informations change uniformly little by finite-alphabet entropy continuity. Average over the old seed, since it was independent of inputs. Averaging the representative costs gives exactly the prices before taking the suprema for the new seed. Thus the changes can be taken below $`1/k`$, say.

Below $`a_r(k),a_f(k)`$ are bounds in (2) for the finite replacement, and $`\epsilon_k`$ its worst-pair TV error. They satisfy the same asymptotic hypotheses. Huge finite alphabets cause no difficulty.

## Proposals simultaneous over input pairs

For a finite channel $`P_i`$ with input set of size $d$, maximize mutual information over the input prior. If $Q$ is the output law at a maximizer and $A$ is that maximum, then

```math
 D_{\rm KL}(P_i\Vert Q)\le A\qquad\text{for every }i .
```

For a direct proof mix the maximizing prior with mass $`\tau`$ at $i$. Its information is at least $`(1-\tau)A+\tau D_{\rm KL}(P_i\Vert(1-\tau)Q+\tau P_i)`$, by expanding the divergence of the old rows around $Q$. It is at most $A$. Letting $`\tau`$ decrease to zero gives the inequality, including support containment. Smooth the proposal by averaging it equally with the output distribution under a uniform input. This increases each bound by at most one bit and puts at least $`P_i/(2d)`$ mass pointwise.

Apply this first to $`s\mapsto J`$ to obtain a proposal $Q$ after smoothing. For each $s$ separately apply it to $`x\mapsto(J,M)`$ at that request. Since $`P_s`$ is the same first marginal for every $x$, the smoothed output center is $`P_s(j)Q_{s,j}(m)`$. Thus for **every** pair $`s,x`$ and ideal block records from (1),

```math
 \begin{aligned}
 L_r&=\log_2\frac{P_s(J)}{Q(J)},&
 \mathbb E L_r&\le a_r(k)+1,& L_r&\le1+\log_2|\mathcal S_k|,\\[0pt]
 L_f&=\log_2\frac{W_{x,J}(M)}{Q_{s,J}(M)},&
 \mathbb E L_f&\le a_f(k)+1,& L_f&\le1+k\log_2|\mathcal X|.
 \end{aligned}
 \qquad (3)
```

Only the decoder uses $`Q_{s,j}`$. Alice draws using her own $`W_{x,j}`$, with no access to $s$. The forward bound averages over the first record **before** maximizing over the input. A sum of channel capacities optimized separately after seeing each $j$ could be larger.

For either log ratio $L$ the probability of $`L\le-u`$ for $`u\ge0`$ is at most $`2^{-u}`$, by summing the denominator probabilities on that event. The same argument works conditionally on the ideal $J$ for the forward lower tail. Consequently the negative part has second moment at most $`\sum_{i\ge0}(i+1)^2 2^{-i}=12`$. By (3) both variances are at most $`A_0 k^2`$ for a constant depending only on $`|\mathcal X|`$. This covers a record disclosing a whole word on a rare event and arbitrarily small positive message probabilities. It also allows the two prices to be strongly correlated within a block.

## Compress many blocks into one send each

Take $l$ blocks of length $k$ and fix any vector of input pairs with the prescribed weight in each block. Use independent ideal block laws. For either direction $`d\in\{r,f\}`$ choose the label length

```math
 b_d=\left\lceil l(a_d(k)+1)+2k l^{3/4}\right\rceil .
 \qquad (4)
```

The ideal sum of log ratios in that direction exceeds $`b_d-k l^{3/4}`$ with probability at most $`A_0/\sqrt l`$ by Chebyshev. This uses independence across blocks conditional on the fixed word pairs. There is no assumption of a common type or a random source.

For a word law $P$ at a sender, proposal $D$ at the receiver and $`2^{b_d}`$ labels, use independent shared unit-rate exponential clocks for all word-label pairs. The sender minimizes clock divided by $P$ of the word and sends just the winning label. The winning word $v$ has law $P$. Within that label the receiver minimizes clock divided by $D$, ignoring zero probabilities. Conditional on the winning pair, the minimum scaled time has mean $`2^{-b_d}`$. At scaled time $u$ the competing clocks have independent exponential residuals above their sender thresholds. Each competitor $w$ beats the winner for the receiver with probability at most $`u P(v)D(w)/D(v)`$. By a union bound, the conditional failure probability given $v$ is at most

```math
 \min\{1,2^{-b_d}P(v)/D(v)\}.
```

Bob uses one race for the vector of first records with the product sender law and product of the reverse proposals in (3). Alice uses a fresh race for the vector of replies conditional on the decoded records. Bob decodes using his true records and the product of the corresponding $`Q_{s,j}`$. A zero-mass exceptional context can use a fixed fallback. Bob runs the output kernel (1) at each recovered block. The sampled seed inside an ideal record is just one component of that record. The new shared coins used to couple records are independent of the old protocol's randomization.

Compare with an ideal second race in which Alice always has the true first records. The two races in this ideal comparison generate the original product law for the sender draws. Thus (3)–(4) give a coupling with the target reports except with probability at most

```math
 l\epsilon_k+2A_0/\sqrt l+2^{1-k l^{3/4}} .
 \qquad (5)
```

The first term sums the original report errors and the other terms bound two disagreements. There is no conditioning on success of the first race, which could bias the second information density. Continuous shared clocks induce a distribution on finitely many deterministic tables for the new finite inputs and labels. Approximation by shared fair bits to any desired TV accuracy is allowed, with no extra send.

## Arbitrary fixed-weight requests

Choose $`l=l(n)`$ growing sufficiently slowly to infinity that $`k=\lfloor n/l\rfloor`$ tends to infinity and $`l\epsilon_k\to0`$. For example, take increasing thresholds $`N_j\ge j`$ beyond which $`\epsilon_k\le1/j^2`$. Use the largest $j$ with $`jN_j\le n`$ as $l$ for sufficiently large $n$. This choice handles the case where the starting sequence can have arbitrarily slow error decay.

Permute coordinates uniformly with public coins and form $l$ complete blocks and a tail of length less than $l$. Bob changes the membership separately in each block to weight $`l_k`$. If there are too many requests he drops the excess, otherwise he adds unused sites. Choose any deterministic ordering for the edits. Bob keeps the edited masks locally. He will discard the reports of added sites. Only dropped requests need separate recovery.

For each original mask the request count $Y$ in one block has hypergeometric mean $`k\rho_n`$ and variance at most $k$, with $`\rho_n=l_n/n`$. Thus the expected total number of dropped sites is at most

```math
 l\big[\sqrt k+k|\rho_n-\rho_k|\big]\le n\delta_n,
 \qquad\delta_n=k^{-1/2}+|\rho_n-\rho_k|\to0 .
```

Mark a failure and use fixed padded words if more than $`n\sqrt{\delta_n}`$ sites are dropped. Its probability is at most $`\sqrt{\delta_n}`$ uniformly in the mask, without needing independence of the block counts. Otherwise the list of dropped sites costs $`o(n)`$ bits by indexing the subsets of that size or smaller. For example the number of possible lists is at most $`(n+1)2^{n h(\sqrt{\delta_n})}`$ eventually, by the binomial entropy bound. The tail positions are public.

Bob's **one word** consists of the failure bit, padded list index and reverse label of (4). Alice's **one reply** consists of the forward label, the literal input letters for the dropped sites in index order and the literal tail, padded to their bounds. This costs $`o(n)`$ extra forward bits for fixed alphabet. Bob samples fresh independent requested reports at those repaired positions and ignores unrequested ones. No acknowledgment, type exchange or preliminary announcement by Alice occurs.

Condition on any nonfailing permutation. The edited word pairs can be arbitrary and correlated. Use fresh race coins after the edit. The error bound (5) is uniform for these pairs. Discarding added outputs and adjoining the independently sampled repairs preserves the desired target on the original mask. The total error adds at most $`\sqrt{\delta_n}`$ and a vanishing coin approximation error. It tends to zero. Finally $`lk/n\to1`$ and the overhead per complete site in (4) is at most $`1/k+2l^{-1/4}+1/(lk)`$. All paths meet the asserted directional rates.

## Stress tests and scope

For an example illustrating the order of averaging in (3), use a four-letter input. There are two requests. The first record is uniform on $`\{0,1,2\}`$ or $`\{0,3,4\}`$ respectively. The reply tests membership of the input in one of the following sets in record order starting at zero,

```math
 \{0,1\},\quad \{2\},\quad \{3\},\quad \{0\},\quad \{1\}.
```

At each request these are three disjoint classes after complementing the test at record zero for the second request. A prior uniform over classes yields forward capacity $`h(1/3)`$ by entropy concavity. Each individual test has capacity one. The optimal reply proposals at the shared record zero have one probabilities $`1/3`$ and $`2/3`$. They differ even though Alice has the same sender rule. Smoothing changes both and costs at most the one bit already charged.

[Python](i20-timing-compress.py) checks 26 conditional proposal cases and 117 product races with exact failure probabilities by integrating residuals. It tests a rare whole-word reveal, tiny atoms down to $`2^{-4096}`$ and 18,180 hypergeometric bounds. The race, binomial and hypergeometric calculations are rational, with numerical entropy diagnostics. [Lean](i20-timing-compress.lean) checks the radius perturbation arithmetic, uniform-input domination, residual averaging and one-sided count repair. All four declarations report only propext, Classical.choice and Quot.sound at trust zero.

```sh
p="$PWD/metrics/information-dec20/i20-timing-compress"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The coding, information and limit arguments are hand proofs. Independent verification and priority remain open. The result is asymptotic and places no restriction on computation, memory or shared seed size. It makes no fixed-positive-error claim because the first term of (5) would no longer vanish. The initial-header model in [`9edd28971`](i20-timing-receivedheader.md) allows the first record to depend on Alice's input, so the hypotheses used in (1)–(3) need not hold there.
