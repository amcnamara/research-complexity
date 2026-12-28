# How many scheduled squares can still carry the bit?

BALANCE · [Balance obligation](../../../../../../OBLIGATIONS.md) · candidate for independent review

**There is a common upper obstruction for every feasible number of genuine squares.** Changing the number of copies of the [fixed accepted area](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/pair.md#the-order-and-its-genuine-extra-area) cannot preserve the bit throughout the upper layer by honest assembly. The same obstruction holds even if the auxiliary accepted inputs depend on the target. At lower tolerances, changing their binary lengths gives an exact finite test for detecting choices with $`h\ge x`$ and a short interval of uncertainty when all remainders are allowed.

[Common obstruction](cover.md) · [Framed sums](frames.md) · [Finite tests and graph proof](thresholds.md) · [Prior work and checks](evidence.md)

## Statement

Keep the [assigned rescaling](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/block.md) and the [same sentence](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/result.md). At canonical even order $2N$ ask if **one** simple undirected graph of maximum degree three has $b$ passing singleton markings, all on those same edges, with $`|2b-2N|\le2D`$. Set

```math
c=2B+1,\quad x=B+y,\quad 1\le y\le B,\quad D=c-1+x,\quad N=cM+h,\quad 0\le h\lt c .
```

Let $`K_i=(1+L((i+2)^d+2i+3))^2`$ be the scheduled area for index $i$. In the original question $`M=K_j+(t-1)R`$ with $`R=K_{2095800}`$. An honest count means $`1\le t\le x+c-h`$, exactly the counts for which the designated $t$ genuine squares fit upon acceptance. Both $t$ and $h$ are fixed independently of the input.

1. **Uniform loss.** Put $`\eta=2k+1`$ for the fixed counter width $k$, $`s_0=2000d\,4^d`$ and $`Y=s_0+6\lceil\sqrt{6c\eta}\rceil+10\eta+2\lt B`$. If $`y\ge Y`$, all sufficiently large inputs pass at every remainder for **all** $`1\le t\le4c`$. This includes every honest count. [The proof](cover.md) also covers any nominal count, however large, for which even one passing order has only genuine squares or has the bounded missing-cut orbit. An oversized nominal count outside the covered residues would need a different mechanism already on yes inputs.
2. **Exact finite test at $`h\ge x`$.** Compute $H$ from the [upper residue intervals](thresholds.md#the-finite-data). Among honest counts, some effective choice of accepted auxiliaries with $`h\ge x`$ reads every padded bit exactly if and only if $`2y\le H`$. Otherwise all such families eventually pass. For $`t\ge3`$ the positive result uses a **different additive offset**, the sum of $t-1$ immediately accepting scheduled areas with [separated length fields](frames.md). It retains the original target numeral. The argument for a single precision and $t-1$ repetitions of $R$ leaves [a possible cancellation](frames.md#why-a-single-cut-is-less-conclusive-with-repeated-constant-areas).
3. **All remainders.** The [combined threshold](thresholds.md#optimizing-over-all-remainders) $`T_*`$ is exact for the existence of a choice excluding all positive-count damaged sums by their residues and charges. If $`2y\le T_*`$ we obtain an exact detecting construction. If $`2y\ge T_*+s_0`$ every honest choice eventually passes. Only the range $`T_*\lt2y\lt T_*+s_0`$ can require more information, specifically a damaged rectangle with fewer than $`s_0`$ genuine areas at $M$ cells. For example, [a finite certificate](thresholds.md#a-certificate-from-small-divisors) gives detection through $`y=7`$ if $`1085\mid L`$. No such assumption is made in the obstruction or the threshold tests.

All eventual-acceptance conclusions derived from large compatible sums use the [previous analytic lemma](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/supply.md). The positive reductions need the graph geometry and elementary isolation only. The thresholds are computable from fixed finite compiler data. A numerical value for a specific implementation is not asserted.

## Consequence for the unrestricted binary problem

Whenever the detecting construction applies, the language over arbitrary even orders is $`\mathrm{NE}`$-complete under deterministic polynomial-time many-one reductions of linear output length. Its unary version is then in polynomial time if and only if $`\mathrm E=\mathrm{NE}`$.

Indeed for any $`\mathrm{NE}`$ language take its [normalized machine](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) with description $e$ and all branches halting on words $z$ of length $m$ within $`2^{J(m+1)}`$ transitions. With $`f(z)=1^{|z|}0z`$ use index $j$ of binary form $`1f(e)f(z)1^a`$. Choose $a$ as the larger of $`J(m+1)`$ and the required minimum padding. Initial and terminal inspections are both included as in the [clock review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). All branches already halt, so the longer deadline preserves the decision.

The new padding uses a fixed number of affine updates and integer length choices. All numerals fit a common $`\ell=O(m+1)`$ bits. Apply the fixed payload tables or enumerate the finitely many choices. Every auxiliary accepts at time zero internally, with the full outer clock and reset costs retained. Compute **one** order by fixed-degree integer arithmetic. With $`\lambda`$ denoting binary length, each side is at most $`L\,2^{(\ell+1)d+2}`$, and

```math
\lambda(2N)\le\lambda(2c(t+1))+2\big(\lambda(L)+(\ell+1)d+2\big) .
```

Thus the computation takes polynomial time in $m+1$ with linear output length. Constants may be very large. The reduction supplies no graph, extra query, advice or computational witness. The [individual graph proof](thresholds.md#the-graph-at-an-individual-choice) establishes both implications at that order, which suffices for the unrestricted language. Membership in $`\mathrm{NE}`$ follows by guessing a single adjacency table and checking simplicity, degree and every marked evaluation in polynomial time in $2N$. A unary polynomial-time decision algorithm would give a deterministic $`2^{O(m+1)}`$ algorithm for every source. Conversely $`\mathrm E=\mathrm{NE}`$ and binary conversion give the unary algorithm.

The negative result has narrower scope. It constructs enough passing graphs on the stated families to lose their input bit. Other orders can still fail, as in the [all-orders analysis](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/orders.md#consequences). It gives no general unary algorithm, lower bound for arbitrary deciders or resolution of $`\mathrm E`$ versus $`\mathrm{NE}`$. The next decision is whether small mixed sums actually occur on the surviving padded residues, or whether a different order family can still carry a computation after all honest sums are covered.
