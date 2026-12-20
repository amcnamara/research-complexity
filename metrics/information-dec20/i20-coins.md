# A fair erasure mask supplies the ternary report randomness

**COINS · i20-coins · seat 2 · 20 December 2026.** Based on the [one-message problem](../2026-12-20-report-communication.md#one-message-to-repair-the-product-experiment) at `00598945b`. The private and shared rates for report-only simulation coincide. In fact deterministic encoders and decoders attain the shared normal approximation. The decoder still receives the random sensor observation.

## Statement

Fix any word $`x\in\{0,1,2\}^n`$ with $`n\ge1`$. Alice sees the whole word. Only Bob sees its independently erased copy, with fair erasures. Alice sends one fixed-length message. A valid report differs from $x$ everywhere. The target is uniform on the $`2^n`$ valid reports. For each input take TV **after** averaging over masks and any coins, then maximize over inputs. No local storage or search cost is charged.

Write $`S_{\rm det}(M),S_{\rm priv}(M),S_{\rm pub}(M)`$ for the respective optimal values of one minus this error with at most $M$ messages. Put $`a=2/3`$, $`d=\log_2(3/2)`$, and let $`R\sim\mathrm{Binom}(n,1/2)`$ count erasures. Define

```math
B_n(m)=\mathbb E\frac{m a^R}{1+(m-1)a^R}, \qquad C_n(m)=\mathbb E\min(1,m a^R).
```

With $`L=3n^2`$, for each positive integer $m$,

```math
1-S_{\rm det}(Lm)\le (1+1/n)(1-B_n(m)), \qquad S_{\rm det}(M)\le S_{\rm priv}(M)\le S_{\rm pub}(M)\le C_n(M).
```

In particular all three success probabilities converge to $`\Phi(t)`$, the standard normal CDF, whenever

```math
\log_2 M=nd/2+t d\sqrt n/2+o(\sqrt n).
```

They tend to zero below rate $`d/2`$ and to one above it. Thus the infimum rate for vanishing worst-input error is $`\log_2(3/2)/2`$ bits per position even with zero shared seed. Any intermediate shared seed budget gives the same first and second orders.

## How to sample the report

Fix a valid auxiliary word $u$ chosen from $x$ before seeing the mask. At each erasure output $`u_i`$. At each reveal output the unique letter different from both $`x_i`$ and $`u_i`$. Bob can implement this with a decoded auxiliary. For the ideal auxiliary these two choices give precisely the two permitted letters at each site. Thus the map from masks to valid reports is a bijection and the ideal report has the target law for every input.

This argument runs over **all** masks. Conditioning on successful decoding could bias the mask. Instead use the same mask to couple actual and ideal outputs, so TV is at most the probability of decoding disagreement.

## A finite code with no shared coins

Take a permutation of all pairs consisting of a ternary word and a label from $`[m]`$. Alice selects the first pair whose word is valid for $x$ and sends its label. Bob takes the first pair of this label whose word avoids the revealed letters, then applies the rule above. Alice's pair passes his test. If Bob selects an earlier pair, it must match $x$ somewhere, necessarily at an erasure. The actual output there is invalid. Hence the invalid mass equals the disagreement probability, giving the reverse TV inequality as well.

For the existence proof draw the permutation uniformly. Fix $x$ and a mask with $r$ erasures. There are $`m2^n`$ fully valid pairs. For each label there are $`3^r2^{n-r}-2^n`$ further pairs passing Bob's test. For a given label $j$, agreement with winning label $j$ occurs precisely when the earliest among all valid pairs and those further pairs of label $j$ is a valid pair of label $j$. Sum over the disjoint choices of $j$ to obtain

```math
\frac{m2^n}{m2^n+3^r2^{n-r}-2^n}=\frac{m a^r}{1+(m-1)a^r}.
```

For each fixed $x$, the permutation's error averaged over masks therefore has mean $`f=1-B_n(m)`$ across permutations. Draw $L$ independent permutations. By Markov's inequality the probability that **all** have error exceeding $`(1+1/n)f`$ at this input is at most $`(1+1/n)^{-L}`$ (zero if $`f=0`$). A union bound over inputs costs at most $`3^n 2^{-3n}\lt1`$ since $`(1+1/n)^n\ge2`$.

Fix one successful list as part of the code. Alice chooses a minimum-error permutation for her input, breaking ties by index. She can compute this choice by averaging over possible masks without learning the realized mask. Send the index together with the label, for a total of $`Lm`$ possible messages or $`\lceil\log_2(Lm)\rceil`$ bits. The fixed menu and input-dependent index require no common random seed.

## Converse and limits

For a uniform input condition on the observation and all decoder and public coins. Each possible message determines a word. The missing letters are still uniform and independent before conditioning on the message. Each of the at most $M$ words is valid with probability at most $`a^R`$. A union bound gives $`C_n(M)`$ even if Alice randomizes. Overlap with the target is bounded by validity, and the worst input has overlap at most the average.

For the lower bound take $`m=\lfloor M/L\rfloor`$ in the normal regime. Its logarithm differs from $`\log_2 M`$ by $`O(\log n)`$. Outside a strip of width $`2n^{1/4}`$ centered at $`(\log_2 m)/d`$, the integrand of $`B_n(m)`$ differs from the indicator of being below this threshold by at most $`2^{-dn^{1/4}}`$. The same holds for $`C_n(M)`$ at its own threshold. The binomial central limit theorem sends both strip probabilities to zero and both threshold probabilities to $`\Phi(t)`$. For fixed rates on either side, concentration gives the asserted limits.

## Why the joint criterion costs more

For a fixed input our actual report is deterministic given the mask. Its joint overlap with a fair mask and independent valid report is exactly $`2^{-n}`$ times its validity probability. Consequently joint TV is at least $`1-2^{-n}`$, even as marginal TV vanishes. At vanishing marginal error the report carries $`n-o(n)`$ bits about the mask given the input, by entropy continuity and determinism.

The [opening private joint bound](../2026-12-20-report-communication.md#a-private-randomness-comparison-with-a-stronger-test) uses conditional independence of input and report given the observation and message. That independence still holds. What fails is the replacement of conditional joint entropy by the ideal value. With uniform input $X$, observation $Y$ and report $Z$, our protocol has $`H(X,Z\mid Y)=H(X\mid Y)=n\log_2(3)/2`$ since the message is determined by $X$. The ideal joint law adds exactly $n$ bits.

For comparison, under joint accuracy the ideal entropy holds up to $`o(n)`$. Given observation and private message, each site's input and output distributions have expected dot product at most the vanishing block invalidity. At zero dot product the supports are disjoint and their size product is at most two. Compactness and Markov's inequality therefore give conditional entropy sum at most $`1+o(1)`$ per site on average. Subadditivity and subtraction force message rate at least $`\log_2(3)/2`$. Sending a ternary linear sketch of slightly more than half the input length attains this by recovering all missing letters with high probability, as in the opening argument. The extra half bit in that comparison depends on scoring the actual mask jointly.

## Provenance and verification

[Li and Anantharam, v2, Section V, Theorem 3 and its proof](https://arxiv.org/pdf/1812.03616v2#page=5) give one-shot lossy source coding with decoder side information. For uniform input and a uniform valid auxiliary, the information density difference is $`Rd`$. The proof controls disagreement with the selected auxiliary prior to fixing the code. The theorem statement alone controls source-averaged distortion. Worst-input report TV needs both the mask transformation and uniform control across inputs. The proof here uses finite permutations directly. The COINS owner sent the mask switch to the supervisor before receiving SYNTH's independent suggestion of the same switch. SYNTH confirmed the coding comparison. No literature priority claim is made.

[Lean](i20-coins.lean) verifies the mask bijection for every length and valid auxiliary. `Coins.maskBijection` uses `propext` and `Quot.sound`. The permutation argument, worst-input selection, entropy comparison and limits are handwritten. The [Python check](i20-coins.py) enumerates all 720 orders at length one with two labels, and checks fixed menus through length four including decoding failures. It compares TV against exact mismatch counts over every input and mask in those menus. Menu indices count as communication even when the best table gives zero error.

```sh
python3.13 -B metrics/information-dec20/i20-coins.py
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins.lean)
```

The proof uses two allowed letters and a fair mask. A larger alphabet requires a new argument. No historical class claim changes.
