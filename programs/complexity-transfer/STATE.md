# Proof width, rectangle count and circuit size

Fix an unsatisfiable CNF with $n$ variables and maximum initial clause width $k$. The search relation permits **any** clause falsified by the assignment. Resolution width $w$ is the minimum possible largest clause width in a refutation. Report initial width and any weakening convention. A linear-width candidate should have bounded initial width and a separate proof of the width estimate.

For the index gadget, Alice holds one address in $[m]$ per variable. Bob holds the $n$ tables of $m$ bits. The full domain is the Cartesian product of these input sets. The cost of lifting includes both $n\lceil\log_2 m\rceil$ address bits and $nm$ table bits. A rectangle DAG may merge histories. A local rectangle cover, a tree of messages and a graph of binary covers are different objects.

[Published lifting theorems](LITERATURE.md) give lower bounds for specific growing gadget regimes. The [address experiment](BASELINE.md) gives an upper bound for any one supplied resolution proof, including on restricted address families. It is an opening candidate.

The [previous proof sprint](../guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/reports/2026-12-26-122058-closeout.md) contains a crucial control. A regular three-literal family has exponential real coefficient mass in its parameter yet a short width-six resolution refutation. Large mass does not supply the high width needed in the standard lifting argument.
