# When random erasures suffice

**TABLE · reuse · candidate for review.** For the fixed Boolean experiment [TABLE (40) at bbc1b946b](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#test), the slack must be of **linear order in the gap** in the worst case. Every fixed positive fraction suffices. Sublinear slack can fail even at mean success at least one half, with one polynomial circuit on a genuine subfamily. Whether ordinary polynomial HC size supplies the random hypothesis for every subfamily remains open.

## Decision at one common price

Keep the [fixed layout](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/reserve.md) and the standing hypothesis of eventual polynomial ordinary size for native HALF-CLIQUE. At old order $v$, write $`r=\binom v2`$. Use the same physical order $`V=v^p`$, $`N=\binom V2`$, $`w=\lfloor N/2\rfloor`$, $`g=\lceil\sqrt{\log_2 N}\rceil`$ and fixed outside. Use one old weight, one adversarial subfamily of true words and one polynomial signed entry and menu fixed before the draws. Require rejection of every false layout graph at exactly $`w+g`$.

Let $`F_x(E)`$ be the probability that the supplied copy accepts the old word $x$ with live negatives suppressed on $E$, including the [original guards, marks and guesses](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/product.md#the-test-for-a-given-erasure). Take **one** subset $G$ of at least an inverse-polynomial fraction of the subfamily. With fixed $`A,C\gt0`$ and integer $`0\le s=O(g)`$ assume

```math
 \forall x\in G,\quad \forall |I|\le g+s,\qquad
 \mathbb E F_x(I\cup T)\ge N^{-C},
 \qquad \Pr[i\in T]=2^{-Ag}
```

on independent remaining labels. The event of successful masks and the proof can vary with $I$. Put $`t=s+1`$.

| Slack | Consequence |
|---|---|
| $`t=\Theta(g)`$ | One list of $`r+1`$ partitions works for every word of $G$. At each word some partition passes all erasures of up to $g$ blocks. The worst-case sufficient block count has $`\log_2 B=Ag(g+t)/t+O(\log g)`$, matching the leading term of the lower bound. |
| $`t=o(g)`$ | A fixed menu and entry pass the random test on the whole anchor law. For each word **every** partition with $`2^{O(g)}`$ blocks has an erasure where every copy fails. This rules out any list of such partitions for that experiment. |

If $`t/g`$ tends to zero along a subsequence, the second obstruction applies there. Thus among the specified profiles a uniform worst-case guarantee needs a positive lower bound on this ratio eventually. The polynomial degree may depend on that lower bound.

## Evidence

1. [Equations (1)–(6)](spread.md) turn high failure probability at a much lower rate into a short challenge. Among bad sets under the lower rate, maximizing a weighted inclusion probability produces a spread law after deleting the challenge. A fresh random mask then contains a residual bad set too often. The estimate permits rare successful masks, with only a logarithmic dependence on inverse success in its base.
2. [Equations (7)–(12)](transfer.md) control **all** unions of at most $g$ blocks. Their events can overlap. For a good partition a polynomial number of fixed copies per erasure suffices. Positive feasibility tests recover honest signs off one erasure per feasible hash on each false input. All binary AND and OR gates, unary NOTs including input signs, guards, guessing and duplication are charged, with constants, wires and fan-out free. The old circuit is positive. The reverse lift wins every lift of each covered word with **zero negative matching leaves**, including through the paid positive count decoder.
3. [Equations (13)–(20)](obstruction.md) use a random family of fixed demands. Every short challenge leaves a small probability of losing a demand, yet every colouring loses a whole demand to some erasure. [Equations (21)–(25)](menu.md) strengthen this using labels selected by the word. For that single DAG even an arbitrary new polynomial menu of the permitted guesses can cover at most $`N^{-\omega(1)}`$ mass below the indicated block count.
4. [Equations (26)–(29)](controls.md) compare the earlier (49)–(54). Another entry passes the test with inverse-polynomial mean per challenge. The common masks have at most $`N^{-\Omega(g)}`$ probability and fractional certificates need weight $`2^{\Omega(g^2)}`$. Thus the random condition genuinely replaces the universal fractional bound for a supplied implementation.

The lower examples all have cheap positive decisions after dropping the extra gates. They place no restriction on arbitrary redesign or on independently provided local gates.

## Remaining implication

If the random premise at linear slack holds for **every** remaining nonempty subfamily with one polynomial degree and coverage at least $`N^{-L_0}`$, repeat the conversion at most $`\lceil N^{L_0}(r+1)\rceil`$ times per old weight. The uncovered count is then below $`2^r e^{-(r+1)}\lt1`$. OR over starts in an old interval of span $`\lceil\sqrt{\log_2 r}\rceil`$. Each answer rejects every false word in that interval by (12), including the words below its start. Conversely a positive band at the larger native order passes the random test. Use no fixed zero groups and a uniform high guess. Every true word has $`\Omega(r)`$ high indices and on a compatible guess no suppression changes positive acceptance.

This identifies a further equivalent family premise for the positive bands. The ordinary hypothesis alone has supplied neither this premise nor a new growing negation saving here. No change for K3 follows.

**Next decision.** Seek an independent check of (3), (9) and the simultaneous construction (14)–(20). For supply, test whether a paid ordinary representation can preserve acceptance under random extra suppressions for each short challenge on one common population. Requiring a common successful mask would lose (29).

[Sources, priority, replay and formal scope](evidence.md)
