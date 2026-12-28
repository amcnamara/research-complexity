# The first lost shift still gives a complete problem at other orders

**Yes.** With the [rescaled sentence](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/result.md) unchanged, the tolerance language over all positive even orders in binary is $`\mathrm{NE}`$-complete at

```math
B=(c-1)/2,\qquad D_0=c-1+B=(3c-3)/2 .
```

The reduction uses one polynomial-time query of linear binary length. The previous [middle shift](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md) $`N=cK_j+B`$ passes every input at $`D_0`$. Instead, with $N$ half the graph order, query

```math
2N=2c(K_j+K_{2095800})+2B .
```

The extra area comes from a fixed legal initial acceptance. On a complete family of padded input frames the **least** tolerance for this order is as follows.

| Encoded answer | Least $D$ for $`\lvert 2b-2N\rvert\le2D`$ |
|---|---|
| Accept | $B+1$ |
| Reject | $`c+B=D_0+1`$ |

Here $b$ counts all successful singleton markings on one simple undirected graph of maximum degree three. Both minima include the cost of the isolate, the leftover path and the missing vertices at the corners.

* [The order, exclusion of alternatives and both constructions](pair.md) prove the table. A single damaged rectangle cannot absorb the fixed extra area. The count for an orbit missing a cut family is bounded. Two clean squares must include the actual target.
* [The arithmetic proof](collision.md) isolates the target from pairs of smaller framed indices. A sufficiently long deadline supplies a common binary precision even if a competing input is short or malformed inside its frames. The extra constant gives a contradiction at that precision.
* [Further votes](shifts.md) give a finite test if the remainder also changes. This part uses the earlier mixed-sums lemma. It includes a common upper bound on the useful range of both order families and a comparison of their best remainders.
* [Verification and prior results](evidence.md) identify the checked implications and the remaining review.

Together with the [smaller allowances](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/result.md#cost-and-decision-consequences) and [the previous layer](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md#decision-and-verification-scope), the unrestricted binary language is complete for each fixed integer $`0\le D\le D_0`$ under the stated compiler premises. The new proof itself covers $`B+1\le D\le D_0`$. At $`D_0+1`$ the displayed order passes even the smallest malformed word. This shows precisely where this reduction stops. The status at larger tolerances over **all** orders is a separate question. No class separation or efficient general unary algorithm is claimed.
