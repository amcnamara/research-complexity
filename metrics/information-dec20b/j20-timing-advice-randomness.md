# Randomness in a short calibration header

TIMING · `j20-timing-advice-randomness` · 20 December 2026 UTC · start `1f92ee753`.

**Decision.** The least worst-device support has exponent one. The lower bound is an immediate list simulation from [deterministic calibration `35e9c3256`](j20-timing-fixed-calibration.md). The upper bound uses [SYNTH's support lemma](j20-synth-header-support.md) with [the existing sampler `c3e5ae5f2`](j20-timing-calibration-advice.md). No new readout rule is needed.

## What is charged

Fix $`c\gt0`$. A device has independent symmetric flips of known-to-sender rates $`0\le q_i\lt1/2`$ with $`\prod_i(1-2q_i)\ge n^{-c}`$. Each shot starts with a fresh independent word from the same arbitrary binary word law, allowing dependence among sites. Device and law are fixed before the advice draw. The sender sees only the calibration and randomness. It sends a single $h$-bit header. Before each shot the learner chooses a Boolean map from the header, past records and coins, then obtains this bit and the count on the same noisy word. There are no calibration shots or other early signals. Only after acquisition does the learner receive the exact rates. For every fixed device and law the clean count histogram must be estimated within TV $`1/8`$ with probability at least $`2/3`$ over all randomness.

Write $`K(q)`$ for the number of positive-probability header strings on device $q$, and $`K=\max_q K(q)`$. The possible strings and their probabilities can vary with $q$. The measurement apparatus has no hidden calibration-dependent setting. Fresh independent shot coins, storage, computation, design and late calibration are free. The upper uses no prearranged random choice shared with the sender.

For any fixed polynomial shot cap $`M\le n^P`$, necessity is

```math
 K(h+1)=\Omega_{c,P}(n).
 \qquad (1)
```

For $`h=O_c((1+\log n)^3)`$ this forces $`K=\Omega(n/(1+\log n)^3)`$. Conversely some header of that length with $`K=O_c(n(1+\log n))`$ and $`O(n^{1+3c})`$ shots suffices. Thus $`K=n^{1+o(1)}`$ describes the optimal exponent over families with such budgets. The upper need not fit every specified polynomial shot cap or every header constant.

A sender using at most $b$ fair bits, with no other random input to the header, has $`K\le2^b`$ even with early stopping. Hence the required worst-case number of bits is $`\log_2 n+O(\log\log n)`$ in the sense of upper and lower bounds differing by at most this additive order. Bounded seeds fail. This is a support and worst-case fair-bit statement. It leaves the Shannon entropy of a nonuniform draw and the exact logarithmic factors open.

## Send the support and choose late

Suppose $`K\le n`$, since otherwise (1) holds immediately. The deterministic sender lists all supported headers in sorted order padded to $K$ slots by repeating the first. A fixed-length slot takes $h$ bits, or $`h+1`$ to index all strings of lengths up to $h$. The learner knows the worst-case slot count from the protocol. No weights are sent.

Run one full fresh block of at most $M$ shots for each slot, resetting the policy and its private state each time. Short runs can be padded. Never use the true rates when choosing any of the maps. After all blocks the exact calibration $q$ is revealed. Draw the original header using its exact device-specific law and return the decision from its first listed occurrence. The protocol is known, so the decoder can replay the original advice generator with the disclosed rates. There is no rationality or minimum-mass assumption.

In fact the reduction allows the original [public tape convention](j20-timing-calibration-advice.md#operation-and-resources). Draw a single such independent tape $U$ locally at the learner and use the **same tape** in all blocks. Given $q$ and $U$ at the end, run the original sender with that tape and any required fresh private coins. Define arbitrary legal defaults for unused header and tape combinations. Conditional on $q,U$ and the fixed preparation, the selected index is independent of the block data. For any decision event $E$, the original and simulated probabilities given these inputs are both

```math
 \sum_a \Pr(A=a\mid q,U)\Pr(\text{decision in block }a\in E\mid q,U).
 \qquad (2)
```

Here $A$ is the original header and the block law uses the fixed preparation. Only one-block marginals enter. Replacing the conditional weights by the marginal header law could destroy the correlation with $U$. Free public randomness in this stronger lower-bound model is included when counting the support of $A$ given $q$.

Consequently the deterministic list works at the original accuracy and confidence for **every** preparation fixed after the list. Its length is at most $`K(h+1)`$ and it uses at most $`KM\le n^{P+1}`$ shots. The deterministic theorem at that polynomial exponent gives (1). This argument uses the late disclosure and the possibility of drawing fresh blocks from the same law. It would not authorize running alternative policies on a single stored one-bit record.

## Sample privately and send the literal header

For $`R=n^c`$ and $`D=\max(1,\lceil\log R\rceil)`$, apply [SYNTH (1)](j20-synth-header-support.md) at `55a057898`. At each calibration it supplies a power-of-two list of $`L=O(nD)`$ legal nonoverflow headers of the [original format (4)](j20-timing-calibration-advice.md#a-sparse-random-message). For every clean word, the list average of the sum norm of the conditional signed histogram error is at most $`1/64`$. The same holds for every fixed clean law by convexity. This controls a header reused for the entire run.

The sender can take the first such list in lexicographic order for that calibration. There are finitely many strings and words. For fixed legal headers the conditional means are continuous in the rates, so testing the finite word inequalities also gives a measurable selection with exact calibration. No efficiency bound is imposed. This existence argument spends no random bits constructing a list at run time.

Draw a uniform slot with $`\log_2 L`$ private fair bits and send its actual header, including the sparse indices and grid values. Repeated headers can have unequal total probabilities. The receiver needs neither the index nor the list, which can differ completely across devices. A prearranged random index selecting a calibration-dependent measurement outside the decoded message would violate the accounting.

For completeness, let $u$ be the decoded vector of strengths and $`R_u=\prod_i(1+2u_i)\le32R`$. In [the parity sampler](j20-timing-calibration-advice.md#using-the-message-on-every-shot), include each site independently with probability $`u_i/(1+3u_i)`$ before each shot, using fresh coins. This gives exactly the subset probabilities in that sampler. The learner knows the chosen subset. The returned parity and count determine its signed histogram contribution. Conditional on the header the contribution has mean $`w_u`$ and its sum norm is at most $`(32R)^{3/2}`$. Hence for

```math
 M=\left\lceil128^2(n+1)(32R)^3\right\rceil
```

the empirical mean $Z$ satisfies $`\mathbb E[\|Z-w_u\|_1\mid u]\le1/128`$. Project to a nearest histogram in sum norm. For the true clean histogram $w$, the projected TV error is at most $`\|Z-w\|_1`$. Thus the probability of error above $`1/8`$ is bounded by

```math
 8\left(\mathbb E\|w_u-w\|_1+\mathbb E\|Z-w_u\|_1\right)
 \le 8(1/64+1/128)=3/16\lt1/3 .
```

Exact rates after acquisition go unused here. In particular $L$ affects the sender's randomness but does not multiply the upper shot count.

## Comparison and checks

[Newman, Claim 1.1](https://static.aminer.org/pdf/PDF/000/933/113/private_vs_common_random_bits_in_communication_complexity.pdf#page=3) is a precedent for sampling protocols on a finite input domain. SYNTH controls the signed conditional error on words before mixing arbitrary preparations. [Bravyi et al., Lemma 1 and (2)–(4)](https://arxiv.org/pdf/2006.14044v2#page=3) estimate observables using full readout words and a known inverse. Their shot bound does not charge a support size for telling a one-bit observer which inverse to use. Here the distinguishing information is the calibration available only at the end, which lets the deterministic lower bound charge the entire menu even when no single header works uniformly.

I knew both earlier TIMING results and predicted the deterministic list simulation. I searched the local archive for calibration, support and advice and compared finite random protocols and readout mitigation. This is a consequence of the two project inputs above. [The weighted check `d25f4c598`](j20-check-directional.md) covers the earlier bias estimate. Independent review of (1), the deterministic premise and the new list input, and priority, are separate questions. Reopen the comparison if the device gets a hidden measurement setting or the late disclosure is removed.

[Exact Python checks](j20-timing-advice-randomness.py) compare 96 adaptive two-shot experiments with unequal weights and padding, covering 7,232 transcript cells. Four tape cases check that replacing the conditional draw by its marginal can cost TV $`1/2`$. [Lean](j20-timing-advice-randomness.lean) verifies the finite marginal identity for late selection, the polynomial shot charge and the failure arithmetic at trust zero using only standard axioms. The operational reduction and asymptotics are hand arguments.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-advice-randomness.py
p="$PWD/metrics/information-dec20b/j20-timing-advice-randomness.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
