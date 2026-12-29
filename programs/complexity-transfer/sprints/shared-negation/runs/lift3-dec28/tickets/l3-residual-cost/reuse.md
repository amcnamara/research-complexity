# How many residual inversions can keep their meanings?

This is a second test with the [same conditional individual lower bound](paths.md#inputs-and-attribution). It addresses retaining wires in an arbitrary order, without an earlier branch choice. It allows the new circuit to answer the full promise **without** emitting either local wire or any old wire.

## Make a hard face invisible to the residual

Take the original [direct subcube](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#start-with-one-projection) with $`M=\Omega(P/\ell)`$ pieces of size $`2T_0`$ owners each. Use no bypasses. Every completion has both local wires equal to the required conjunction of successes. Thus the whole face lies outside $Z$. This is important even on the failed completions. Fix one set of ports pinned to one and another pinned to zero, of sizes $a,b$. All other ports are independent permissions.

Given a residual circuit, compute $x$ by ANDing the first set and $y$ by ORing the second. Use $`\eta=\neg x\lor y`$. Mask the input to every old NOT by AND with $`\eta`$, redirecting every use of the corresponding output to this changed gate. In original topological order, off the face every gate has its old value. On the face all old NOT outputs are one, and the mask NOT output is zero. Relative to size $s$ and $k$ NOTs the new residual has

```math
 s+\max(0,a-1)+\max(0,b-1)+2+k
 \quad\text{gates and}\quad k+1\quad\text{NOTs}.
```

This is allowed whenever those totals fit. In particular, a concrete supplied residual is obtained by starting with the [reviewed width-seven full separator](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) of size $`O(P^6)`$ at $`\lceil\ell\rceil-17`$ or fewer NOTs. The construction uses the same host and charge throughout. It can also be applied at a hypothetical improved NOT count with the indicated slack.

## An arbitrary subset, with sharing

Use this masked residual of size at most $`P^8`$. Take **any** full separator of size at most $`P^8`$ with $K$ NOTs. Suppose $t$ of its physical NOT **outputs**, in any positions, can be given on the face by one auxiliary circuit with $j$ NOTs and at most $`P^8`$ gates. It may see the raw word and **all** the wires of the masked residual on that word. It gets no other inputs from the full separator. Then

```math
 K-t+j\ \ge\ \lceil\log_2(M+1)\rceil .
```

Indeed on the face replace all mask and residual NOT outputs by constants. The entire remaining supplied graph is positive. Evaluate the common auxiliary circuit once. Remove the selected NOTs in the new separator, replacing all their outputs by the supplied values. This is acyclic even when the former signals depended on one another, since the auxiliary circuit uses only a separate raw-input computation. The resulting circuit is correct on the whole hard face by induction through its gates. Its size is at most $`3P^8\lt P^9`$ eventually. The [positive descent](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#matching-lower-comparison) applies with this size since each task excludes $`P^9`$ monotone gates. This proves the inequality.

For example, at $`K=k_0+O(1)`$ only $O(1)$ negated outputs can be retained with their original meanings, or even obtained jointly by positive postprocessing of all the old wires there. Retaining all the original NOTs and adding a constant number fails at the cap. The cost of producing the auxiliary signals together matters. This proof would not go through with an unpaid separate prediction per gate based on the other new NOTs.

**Escape.** The unmodified width-seven circuit in the concrete example already solves the full decision with fewer NOTs and gates than the masked residual. It can simply discard the mask and restore the old producers. This works on both full closures. More generally the inequality places no charge on changing the meaning of each NOT while reusing the large binary layers that lead to it. In particular it cannot give a lower bound on the number of binary copies needed. The [supervisor's scattered input test](https://github.com/amcnamara/research-complexity/blob/60cd8ddfa1018a5a47c825b8236b427170b2b9e7/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-001629-interleaving.md) motivates the comparison of resource counts on one graph. The argument here is for simultaneous descriptions of **outputs** on one covered face and is by hand.
