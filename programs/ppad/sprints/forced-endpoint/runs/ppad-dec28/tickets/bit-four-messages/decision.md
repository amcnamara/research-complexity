# Four messages still cost the square-root order

**Candidate for [sharing](https://github.com/amcnamara/research-complexity/blob/770e175eee96b3d1590a328d79aeab4c86b5594f/programs/ppad/OBLIGATIONS.md).** No improvement in order is possible on the full unique locality-two split when the successor holder starts and decides after four alternating messages. Exact worst-case cost is $`\Theta(m\sqrt{\log m})`$ bits. Each side sees its whole print and may use unlimited local computation. Message boundaries are free and every answer off promise is free.

Let $N$ be the total length of the two prints, $A$ the maximum combined length of messages one and two, and $C$ the maximum third length. The [lower bound](bound.md) shows that either the fourth reply already costs $`\Omega(N)`$ or $`(m+A)(m+C)=\Omega(mN)`$. The [upper bound](orders.md) appends the answer bit to the earlier batch protocol.

## Why marker disclosure does not suffice

The [previous argument](https://github.com/amcnamara/research-complexity/blob/1ff39cd1b007ccddcdf50550a81e758dd24023a6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-wide-feedback/game.md) separated final successor messages. A fourth reply permits that sender to expose the hidden marker and ask for help. The [new print family](prints.md) combines private targets with a permutation test on entry and a separate exit. Balanced data keep many possible permutations after the first message. For each, a single predecessor print realizes independently chosen targets across several possible marker blocks. Project one common reply class, preserve later guard disagreements and only then fix a third message. Even if it reveals the marker block, comparing the same successor with two predecessor permutations forces opposite colours whenever their actions differ on a retained row. Both executions are promised. Counting the permutations left by a record forces the fourth reply to be long.

## Circuit consequences and limits

The four-block price counts each crossing pin or gate once under arbitrary fan-out and redesign respecting the schedule. [Changing the order](orders.md#why-a-fifth-transmission-block-matters) allows $`O(m(\log m)^{1/3})`$ crossings in five blocks with the predecessor deciding, or six with one bit returned. Unrestricted interaction costs $`\Theta(m\log\log m)`$. The upper constructions use $`O((T+1)N^6)`$ gates for path horizon $T$. At full horizon $`T=2^m-1`$ this is exponential. The premise $`\mathsf{PSPACE}\subseteq\mathsf{P/poly}`$ suffices for polynomial size. The same hard family has short paths and inexpensive central evaluation.

For any placement with $`c=o(m\sqrt{\log m})`$ crossings, [the cut argument](cuts.md) forces $`\Omega(mN/(m+c))`$ chains of three crossing producers supported by gates varying with both prints. Designated gates do not repeat across retained chains. The two successor positions of a chain may reuse a gate. Paths may merge. Arbitrary separators need not respect the four-block order. Whether an ordinary polynomial separator alone yields polynomial size with sublinear crossings under unrestricted redesign is unresolved. No unrestricted size separation follows.

[Verification and prior work](checks.md) distinguish established ingredients, hand proofs and finite checks. Independent review and priority remain open.
