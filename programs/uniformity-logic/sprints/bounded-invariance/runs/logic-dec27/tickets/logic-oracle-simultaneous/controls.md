# Tests of the quantifiers

## Let the policy use the completed oracle

Take the recursive $A$ of [the construction](simultaneous.md). Fix any strictly increasing computable sequence $`b_j\ge b_0+j+2`$ for $`j\ge4`$, allowing arbitrarily large gaps. Write
```math
u_j=2^{2^{b_j}},\qquad P_j=2^{b_j 2^{b_j}}.
```
All experiments for either window adjacent to $u_j$ have cap at most $P_j$. Choose a valid graph word $`w_j`$ of length **greater** than $P_j$, for instance in the first sufficiently large block with column zero and $d=4$, parts zero and one, both labels zero. Compute
```math
t_j=\begin{cases}
u_j-1 & w_j\notin A,\\[0pt]
u_j+1 & w_j\in A .
\end{cases}
\qquad
s(t)=\begin{cases}
j^2L(t)^2 & t=t_j,\\[0pt]
L(t)^2 & \text{otherwise}.
\end{cases}
```

This is an ordinary total computable policy. Compute the potential locations until $`u_j-1\gt t`$, and decide the relevant bits with a program for $A$. A literal implementation writing even one of those words already takes more time than the adjacent caps. One can add any further total computable delay. This tests delayed information, with no lower bound asserted for other implementations of $s$.

For either answer on $w_j$, the spike lies in window $`b_j-1`$ or $`b_j`$. For any fixed inspector index $i$ and any fixed $`d\ge4`$, both windows have the block for $i,d$ once $j$ is large enough. If correct, the inspector must time out at the selected block's cap. The other window need supply no qualifying time at all. No previously chosen clique moves, and no earlier oracle replies need repair.

The same test works if the choice of side is adversarial, even if it uses the whole sequence of switch decisions. Every possible side was covered at construction time. The bound uses the space and word allowance at the **actual** accepting time. Taking a later horizon keeps this branch even after the spike has disappeared.

## A policy that never produces another spike

The membership algorithm performs no searches over policy programs. Even a program inside a simulated experiment that waits forever for a new spike is stopped at the cap. The finite events are computed using provisional bits. Selecting graph data can require looking arbitrarily far ahead, but each event has an effective finite support, and each certified prefix step terminates by the conditional tail estimate.

There are three distinct permanence statements.

* Once the data prefix passes the conditional test, its assigned values stay fixed. This says nothing yet about which of the two graphs will be used.
* Every experiment and every summary below its cap ignores all switches from that parameter onward, even with arbitrary earlier settings. A fixed summary word of length $l$ therefore has its final value once the blocks of cap at most $l$ have been decided. A graph word need only wait for the decision of its own block. There is no claim that **all** short graph words have provisional answers independent of future switches.
* In particular, the probes actually made in a capped run keep their answers. For each longer direct probe, the data guarantee that the provisional no in the truncated simulation holds in both settings. No bound on the space used by the inspector is involved.

The distinction matters. A test that returns the conjunction of two later bits would pass every individual toggle test at the all-off setting, yet change when both are on. A self-dependent test returning the complement of its own bit would allow no consistent choice at all. The proof rules out dependence on every same-or-later bit **at every setting**.

## Controls and scope

* At $`s(t)=L(t)^2`$ there are no high spikes. The square summary answers the problem itself. More generally, the [bounded-ratio translation](https://github.com/amcnamara/research-complexity/blob/147c20fe4973ff7b9a3ca8c94540833011c55b2b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-cubic/boundary.md#bounded-ratios-with-effective-tests) applies when $`s(t)=O(L(t)^2)`$ is evaluable from unary $t$ in simultaneous polynomial time and $`O(L(t)^2)`$ space. The present argument gives no classification of arbitrarily expensive bounded-ratio policies.
* At $`s(t)=L(t)^3`$ the ratio grows at every sufficiently large scale. This recovers the [individual cubic direction](https://github.com/amcnamara/research-complexity/blob/147c20fe4973ff7b9a3ca8c94540833011c55b2b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-cubic/cubic.md#model-and-quantitative-statement). The [individual spike proof](https://github.com/amcnamara/research-complexity/blob/147c20fe4973ff7b9a3ca8c94540833011c55b2b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-cubic/boundary.md#unbounded-ratios-including-rare-spikes) can search for a new usable time because it is given a particular total policy with unbounded ratio. Waiting for each putative policy in an enumeration would lose this justification for termination.
* For each fixed policy, each single description defines an upward-closed unary set of horizons. By itself it has a trivial threshold algorithm, possibly always no. One inspector must serve **all descriptions**. For each proposed inspector the proof uses one description, shared across all degree tests and all policies. The degree and even its coefficient may depend arbitrarily on this description. No unrelativized consequence is assumed.
