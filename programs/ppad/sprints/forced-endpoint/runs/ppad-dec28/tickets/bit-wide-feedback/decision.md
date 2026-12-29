# Wide feedback cannot improve the three-message order

**Candidate for [sharing](../../../../../../OBLIGATIONS.md).** On the full unique locality-two split, with the successor holder first and the predecessor holder deciding privately, three alternating messages cost $`\Theta(m\sqrt{\log_2 m})`$ exact worst-case bits. Even a middle field of $`\omega(m)`$ bits cannot reduce that order. Local work is arbitrary. Only the first bit of the unique nonzero endpoint is required. Off-promise replies, including all mixed cases, are free.

Write $m$ for vertex width, $`N=2m(6+2\lceil\log_2(m+1)\rceil)`$ for total print length, $A$ for the maximum combined length of the first two messages and $C$ for the maximum third length. The [previous lower bound](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/rounds.md) had a cube-root exponent without a cap on feedback. The [new lower bound](game.md) gives

```math
                 (m+A)(m+C)=\Omega(mN).
```

For any upper cap $b$ on the middle field the exact worst-case order is $`\Theta(\max\{N/2^b,m\sqrt{\log m}\})`$. An exact required length $b$ adds the term $b$ inside the maximum. The [price calculation](prices.md) includes the matching previous upper bound, free message boundaries and the tradeoff with a budget on the first two fields.

## What enforces the price

One [short-path family](prints.md) works at every budget. Each comparison uses a private marker and private data in the successor print. The predecessor print chooses two input positions for each XOR output. After fixing a first message, one can retain a common prefix with many next marker blocks, each supporting many data words. The [array lemma](array.md) lets **one predecessor print** prescribe independently chosen data targets for many of those blocks simultaneously. One class with the same entire middle reply still has a large projection onto a block. After pruning, every two surviving data words are distinguished by a common predecessor giving opposite forced bits. Neither a witness nor any particular interval must be sent.

## Consequences for sharing

* With fixed successor, predecessor, successor transmission blocks, the same optimal order holds for distinct physical crossing producers. Charge each pin or gate once, even under arbitrary reuse. The [batch implementation](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/batch.md#physical-work) takes $`O((T+1)N^6)`$ total binary gates for path horizon $T$. The full choice $`T=2^m-1`$ is unconditional. For polynomial size on the full domain, $`\mathsf{PSPACE}\subseteq\mathsf{P/poly}`$ suffices. The [earlier converse for positions](https://github.com/amcnamara/research-complexity/blob/4499abe35113483844e37647a9618fc7164e4b99/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-efficient-cut/cover.md) concerns literal fields only.
* Without a sender order the full unique crossing optimum at unrestricted size is $`\Theta(m\log\log m)`$. The [same hard family](prices.md#removing-the-order-restriction) attains this smaller order with polynomial gates and also admits cheap central evaluation. Thus any transfer charging arbitrary shared computation the three-message price solely from this private split fails.
* A [paired cut constraint](gates.md) survives any order, placement and redesign. If the crossing count is $`c=o(m\sqrt{\log m})`$, it forces $`\Omega(mN/(m+c))`$ pairs of distinct gates varying with both inputs, feeding an outgoing successor crossing and a downstream return. The stronger counts [in the other direction](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/sharing.md#matched-gates-forced-by-a-small-cut-in-the-circuit) apply separately on the full domain. Paths may merge. There is no superpolynomial size conclusion.

**Remaining decision.** An ordinary polynomial separator gives a half-print placement. It remains open whether it alone gives polynomial size with sublinear crossings after arbitrary redesign. A narrower next test is whether four messages with the successor first and the successor deciding can beat $`m\sqrt{\log m}`$ on the full unique split. The third message could now expose the hidden marker before the last reply. The projection proof charges a final one-way response and does not settle this case. A three-message protocol followed by its answer bit gives the baseline upper bound.

[Prior work, opening prediction, formal coverage and replay](checks.md) accompany the hand proof. Priority and independent review remain open.
