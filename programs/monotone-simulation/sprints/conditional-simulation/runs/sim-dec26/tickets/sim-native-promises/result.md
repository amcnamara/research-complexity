# NATIVE handback · signed promises for HALF-CLIQUE

**Candidate for [native](../../../../../../OBLIGATIONS.md).** A polynomial number of edges free of negative literals suffices, regardless of their arrangement, with a fixed polynomial length change. The signed circuit must work on a growing central band. Obtaining that combination from ordinary polynomial size remains open.

## What one source buys

Let $`n=\binom v2`$, $`N=\binom V2`$. Use the labelled edge input and threshold $`\lceil v/2\rceil`$ at every large order, zero off triangular lengths. Assume ordinary size $`n^A`$ eventually for fixed $A$ as in the sprint. Assume **in addition** the following at every large $V$.

* A single signed DAG of size $`N^B`$ or less agrees on every word of $`D(V)\to\infty`$ consecutive weights within the central third. Binary AND and OR and unary input NOTs cost one each. Wires, constants and fan-out are free.
* At least $`cV^\delta`$ edges are never read negatively, for fixed positive $`c,\delta`$. They may depend on the DAG. A bit read in both polarities is ineligible.

For every large $v$ choose $V$ as in [the count bounds](counts.md#fixed-powers-and-tight-length-changes) or [the density bound](counts.md#dense-eligible-graphs-and-a-sparse-negative-support). Each block of at most $D$ old weights admits a positive restriction costing at most $`N^B`$. With $`m=\lceil n/D\rceil`$ blocks for the positive weights and $`q=\lceil\log_2 m\rceil`$, the [full construction](placement.md#charging-every-output-and-selector) has at most $q$ NOTs and size

```math
mN^B+2n^2+4(2^q-1)+q+2m+1.
```

This is one polynomial and a growing saving under the extra assumption. The forward implication uses only that assumption. A positive band on every large order is itself a signed example with all links eligible. Hence these existence statements at some fixed degree are equivalent. [An exact length condition](counts.md#what-if-only-some-lengths-work) also handles irregularly spaced sources.

## Where the geometry matters

All negative positions can be fixed either high or low, with consistent literal values. In the one-use rule each original input occupies one distinct eligible link. The following results concern this rule.

| Test | Finding |
|---|---|
| [Prescribed placement](placement.md#the-incidence-test) | Intersect the incident labels at each site. The two intersections must together cover the link's label. Two adjacent central layers force this. With $h$ used sites, $`V\ge64(37v+3h)`$ suffices for large $v$, including the weight shift. |
| [Concentrated negatives](placement.md#support-tests-at-linear-blowup) | Even quadratically many work if they leave $v$ independent vertices in the negative graph at $`V=7v`$. |
| [Distributed negatives](counts.md#dense-eligible-graphs-and-a-sparse-negative-support) | Under the count cap $`O(V^2/\log^2 V)`$, the worst-case enlargement has order $`v\sqrt{\log v/\log\log v}`$. Some supports defeat every linear enlargement even with small maximum negative degree. |
| [Eligible links](counts.md#how-many-eligible-edges-can-still-fail) | With $`V\ge512v^2`$, the largest count still admitting an obstruction is $`(2/27+o(1))v^3`$. [Complete bipartite supports](bipartite.md) give the leading example and an exact finite incidence test. |
| [Forgotten edges](counts.md#bounded-cofactor-depth) | The sufficiency argument extends to bounded cofactor depth, even if all eligible links touch a forgotten endpoint. |

The bad support examples impose no requirement that an efficient signed source actually has those supports. They give no lower bound for arbitrary redesign. The linear obstruction also covers repeated raw wires when the two intervals have the same width and the old one contains two adjacent central layers. The weight condition forces multiplicity one in that case.

## Review and next decision

[Placement evidence](https://github.com/amcnamara/research-complexity/blob/40c762b637e78de85665fb318bb23b2915c68e86/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/placement.md) includes the pivotal examples, site choices, constants, threshold and selector. [Count evidence](https://github.com/amcnamara/research-complexity/blob/cc1f2721f7fad2e3815871719eeaf877a2543acd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/counts.md) includes the extremal and length arguments. Four Lean lemmas verify the incidence equivalence, the implications from abstract pivotal witnesses and to site choices, and the private-site bound (6). The asymptotic estimates and full circuit interpretation are hand proofs, supported by finite Python checks. Prior comparisons and replay commands accompany both files. Priority and independent review remain open.

The [full-cube result](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/support.md) under its sparse matching premise explains why it matters that the signed circuit may fail outside its band. The [positive layer ceiling](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/result.md) under the same sparse premise still leaves slowly growing widths open. There is **no change to the budget under ordinary size alone**. A distinct next test is whether the distributed obstruction survives two occurrences per old bit when a block of $d$ weights may use $`2d-1`$ source weights. That loss would still permit a growing saving and the unit weight argument no longer excludes repetitions.
