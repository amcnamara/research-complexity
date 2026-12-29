# The unique bit costs linear communication in two messages

**Candidate for [sharing](../../../../../../OBLIGATIONS.md).** Every deterministic protocol consisting of a summary, an adaptive reply and a decision by the first speaker costs $`\Omega(N)`$ bits on the unique locality-two domain. Either fixed direction is allowed. This rules out $`O(m\log\log m)`$ in two messages even with unlimited local work. Supplying a polynomial ordinary separator would not change this lower bound.

Here $`N=2m(6+2\lceil\log_2(m+1)\rceil)`$ counts all names and tables. One holder has the entire successor print $S$ and the other has the entire predecessor print $P$. The source is zero, and exactly one other vertex has one incoming or one outgoing mutual edge but not both. Its first bit is required. See [the complete conventions](prints.md#model-and-shared-clock). Mixed and all other off-promise answers are free. The results are worst-case and exact. The local circuits are nonuniform, with arbitrary Boolean gates of fan-in at most two and unrestricted fan-out.

## Bounds by first speaker

| First message of $a$ bits | Necessary total with a reply of $b$ bits | Reason |
| --- | --- | --- |
| Predecessor holder | $`a+b\ge(1/32-o(1))N`$ | [The replier chooses a comparison order](order.md) carried in [private successor names](prints.md). Some large projection of the first class forces pairwise different replies. |
| Successor holder | $`a+b\ge(1/30-o(1))N`$ | [The replier selects equalities](pairs.md) among positions that agree throughout a known prefix. A shattered next letter forces the replies to separate all selected lists. |

These are two restrictions of the same domain. For each fixed direction the corresponding restriction alone suffices. They can also be combined in [one tagged family](gates.md#a-single-family-with-a-cheap-bypass) with polynomial central size. On both restrictions, data vary only through the printed names. The hard pairs have one nonzero endpoint and one path of length $`O(\log m)`$ plus isolated vertices. Both colours occur. The proofs never ask the decision maker to identify a switch, disclose a path position or produce a correct answer on a mixed pair.

On the **full unique domain**, sending either entire half and, if necessary, one answer bit gives $`N/2+1`$ as an upper bound with unpriced local work. It gives polynomial local work if a polynomial ordinary separator exists. In particular if $`a=o(N)`$ the optimal reply is $`\Theta(N)`$ under that premise, by ignoring the short message and sending the other print. The same asymptotic necessity holds for every first budget below a fixed smaller linear fraction of $N$. The leading constants for arbitrary first budgets on the full domain remain open.

**Finer tradeoffs on the examples.** In the order product with $p$ letters of $n$ bits and $`0\le a\le np`$, the best reply cost is $`np-a+O(p)`$, with $`p=\Theta(\log m)`$. The indices being compared depend on the replier, so a fixed sampling rule for the old equality problem does not give this bound. In a [coded version of the pair product](tradeoff.md) with $K$ independent sender bits, a first message short of $K$ by $`pz`$ bits requires and permits $`\Theta(pz)`$ reply bits for $`z\ge n^{1/4}`$. The shorter-reply constructions pay for their own decoding and use polynomial total gate count.

## What this forces under unrestricted sharing

Fix any public placement of the physical gates. Count an input pin or gate once if its value feeds any opposite-side consumer. When the crossing values admit the stipulated two-message ordering, any reuse of one producer remains free after the first transmission. Topological evaluation therefore yields the lower bounds directly. In the reverse direction each protocol field can be delivered once from its holder and reused freely.

For **arbitrary** placements, [the cut inequality](gates.md#every-cut-has-large-cost) requires a linear sum of local summary cost and opposite-direction crossing count for every local cut leading to outgoing values. In particular, if there are $`o(N)`$ crossing producers, then separately on **each** side there are $`\Omega(N)`$ distinct local gates whose outputs genuinely vary with each private input on legal pairs. They have disjoint local paths from different input pins up to those gates and feed routes leading back across the split. Their later routes may merge freely. The proof permits optimal compression using earlier responses and every legal completion.

The [earlier interactive result](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/simulation.md) gives $`O(m\log\log m)`$ communication with polynomial total work for polynomial path horizons. The present examples even allow that bound by direct midpoint or index protocols. Three messages suffice for $`O(m\sqrt{\log m})`$ on their tagged union. Thus repeated changes of direction can evade the two-message obstruction with full accounting for local work.

**Next decision.** Determine whether the full unique domain still forces linear communication with three messages. A test would need to survive advance disclosure of the replier's order or index. Neither example does. The implication from ordinary polynomial size to polynomial size at the smaller cut with unrestricted interaction, left open in [the previous result](https://github.com/amcnamara/research-complexity/blob/4499abe35113483844e37647a9618fc7164e4b99/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-efficient-cut/decision.md), remains unresolved.

[Checks and comparison](checks.md) identify what has been formalized and what still rests on hand arguments.
