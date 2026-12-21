# The cost of instructions shared within fixed groups

TIMING · `j20-timing-multicast` · 21 December 2026 UTC · start `288653964`. Hand proof with three Lean lemmas and finite controls. Priority and independent verification open.

**Full interactive Shannon accuracy costs order $`d(G+\log d)`$ downlink bits.** The $G$ groups need not each receive a precise gradient. Give the most significant digit to many users, the less significant digits to successively smaller batches and each digit only to the groups containing its batch. The leading broadcast cost is unchanged when $`G=o(\log d)`$.

## Experiment and bounds

Use [the hybrid experiment `0365f68c4`](j20-timing-hybrid-downlink.md), [checked at `e61370125`](j20-check-hybrid-downlink.md), with the following change of access. There are $n$ fresh users and $G$ equal groups fixed in advance, where $G$ divides $n$. Only announcements to a **single** group are available. Predetermined slots specify the recipient group, time and bit positions. The server uses the replies received so far. The hard budget $H$ counts each bit once per group including framing. Each user's available downlink is the prefix sent to its own group before it replies. No timing, participation, ordering or silence carries additional information. Optimize the slots subject to this budget. The user order can be any fixed order.

Users have independent samples from an unknown law $p$ on $`S=d+1`$ letters numbered from zero. A user replies once, using its sample, identity, group prefix, data-independent shared tape and private coins. Conditional on each setting, the probabilities of any event on any two input letters differ by a factor at most $`e^\alpha`$, with $`\alpha=1/2`$. The server sees all replies. Their lengths, randomness and computation are free. Put $`N=n\alpha^2`$ and fix $`A_0 S\le\log N\le B_0 S`$ with positive constants. Logs are natural unless marked. Estimate Shannon entropy $`-\sum_i p_i\log p_i`$ in nats, with zero terms defined by continuity.

Let $`\mathcal R_{H,G}`$ denote minimax mean squared error. Write $`R_*=\log^2 N/N`$ for the order of the [unrestricted interactive risk](j20-value-entropy-interaction.md). Uniformly in $G$ for large $d$,

```math
 \frac{\mathcal R_{H,G}}{R_*}
 \gtrsim 1+\max\left\{d\,2^{-2H/d},\frac{d}{1+H/G}\right\},
 \qquad
 \mathcal R_{H,G}\lesssim R_*
 \quad\text{if}\quad H\ge d(G+L-1),
 \qquad L=\left\lceil\tfrac12\log_2 d\right\rceil .
 \qquad (1)
```

Consequently any sequence attaining a fixed constant times $`R_*`$ requires $`H\ge(d/2)\log_2 d-O(d)`$ and $`H=\Omega(dG)`$. The constants can depend on the risk multiple and the fixed regime. Equation (1) matches the order of the required budget at every group count, including $`G=1`$ and $`G=n`$. It does not determine risk at all intermediate budgets or the best constant for the linear group cost.

## Two direct comparisons

A common broadcast of the whole instruction stream costs at most $H$. Every user can ignore the positions intended for other groups. Conversely, in a separate experiment with only individual instructions, just before each user replies the server can send it the entire prefix it would have seen. All positions and boundaries are prescribed. One original bit is copied at most $`n/G`$ times, so the second simulation costs at most $`Hn/G`$ individual bits. Neither simulation needs a future reply. Conditioning on unused public bits is harmless since the simulated channel uses only the intended group prefix and the sample is fresh.

Apply [the hybrid rate, (1)](j20-timing-hybrid-downlink.md#two-budgets) in these two relaxed models at budget pairs $`(H,0)`$ and $`(0,Hn/G)`$, respectively. The original risk is bounded below by both. This gives the first part of (1) directly, even when the announcements respond to private reports from many other groups.

## One packet for each occupied group and digit

Use [VALUE's fixed reports and pilot](j20-value-entropy-interaction.md#upper-bound-by-querying-one-linear-term) just as in [the common announcement estimator](j20-value-entropy-broadcast.md#upper-bound-by-rounding-differences). For clarity the imported estimates are these.

* The pilot determines coefficients $`|c_i|\le D=O(\log N)`$. Fixed reports give the corrections for entropy minus $`\sum_i p_i c_i`$ to root mean squared error $`O(S/(\sqrt N(\log S)^{3/2}))=O(\sqrt{R_*})`$.
* Independently of the pilot the vector $`V_1`$ has mean $p$ and covariance at most $`320I/N`$. It may share reports with the corrections.
* Reserve the last $`\lfloor n/10\rfloor`$ fresh users. All pilot and correction reports are obtained before this tail, without downlink traffic. The required $`N\ge S^2\log S`$ holds eventually.

For $`1\le i\le d`$ start with $`e_{i,0}=c_i-c_0`$. At digit $`j=1,\ldots,L`$, take $`z_{i,j}=1`$ for nonnegative current residual, and $`-1`$ otherwise. With $`w_j=2^{-j}`$ put

```math
 e_{i,j}=e_{i,j-1}-2D w_j z_{i,j},\qquad |e_{i,j}|\le 2D w_j.
```

The inequality follows by halving the previous interval. Set all signs and residuals for letter zero to zero. The packet for digit $j$ consists of the $d$ bits encoding the nonreference signs for just that digit. A recipient can use it without any preceding digit.

Allocate $`m_j=\lfloor n w_j/10\rfloor`$ reserved users to digit $j$. These sizes fit because $`\sum_j w_j\le1`$. Also $`m_j\ge n w_j/20`$ for large $d$ uniformly in $j$, since $`2^{-L}\ge1/(2\sqrt d)`$ and $n$ grows exponentially in $d$.

Sort the reserved identities by group **only when assigning batches**. Give consecutive intervals of this list to the digits in order, leaving any spare tail unused. All users still reply in the original fixed order. Immediately after the pilot stage send packet $j$ to each group that has any user assigned that digit. All slots and all assignments are fixed before observing the pilot. The occupied group-digit pairs form a chain in the coordinatewise order. Their index sums are distinct integers from two through $`G+L`$. Thus there are at most $`G+L-1`$ occupied pairs. This proves the budget, including in orders that interleave all groups. Users assigned other digits ignore the extra received bits.

## Why low digits need fewer users

A user in batch $j$ seeing letter $i$ returns a sign of mean $`\alpha z_{i,j}/4`$. This has worst probability ratio at most $`9/7\le e^{1/2}`$. Let $`\overline Y_j`$ denote the batch mean. Add to the correction estimator

```math
 c_0+\sum_{j=1}^{L}\frac{8D w_j}{\alpha}\overline Y_j
 +\sum_{i=1}^d e_{i,L}V_{1i}.
```

The conditional expectation given the pilot is $`\sum_i p_i c_i`$ by telescoping. Conditional on the pilot the digit batches use independent samples and private coins. Their aggregate variance is at most

```math
 \frac{64D^2}{\alpha^2}\sum_{j=1}^L\frac{w_j^2}{m_j}
 \le\frac{1280 D^2}{N}\sum_j w_j
 \le\frac{1280 D^2}{N}.
```

The last residual term has conditional variance at most $`1280D^2 d\,4^{-L}/N\le1280D^2/N`$. The root mean square triangle inequality with the earlier corrections proves (1). In particular, a group with few assigned users can carry an entire low digit without introducing any shared rounding noise.

## Relation and checks

I knew both endpoints, the hybrid argument and the suggested geometric allocation. The prediction before testing was that interval packing would cost at most two extra packets per digit. Counting the occupied chain gives the sharper single overhead of $`L-1`$ packets beyond $G$. The converse is entirely inherited. [Barnes, Chen and Özgür v1, (9)](https://arxiv.org/pdf/2005.10783v1#page=10) provide a sequential privacy information chain. Their bound does not count server instruction recipients. I searched local notes and primary literature on interactive private estimation, feedback, multicast and shared messages, alongside [the prior communication comparison](j20-timing-feedback-status.md). I found no corresponding fixed-group price. A prior with this access pattern or failure of a parent estimate would reopen the comparison.

[Python](j20-timing-multicast.py) checks 87,381 small partition pairs, including 9,841 attaining the packing bound, 2,448 assignments with contiguous or interleaved users, and 630 conditional expectation identities using exact arithmetic. The allocation examples test integer sizes separately from the asymptotic regime. [Lean](j20-timing-multicast.lean) verifies the chain packing argument, signed bisection and the scalar allocation inequality at trust zero with standard axioms. The statistical transfer and protocol argument are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-multicast.py
p="$PWD/metrics/information-dec20b/j20-timing-multicast.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
