# How much overlap buys the last selector bit?

**MERGE · reuse · candidate using [WINDOW at eeb35dde](https://github.com/amcnamara/research-complexity/blob/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md#a-monotone-test-on-one-window).** On the **original coarse** alternating cover, the least number of allowed double rejections per test chain that permits $k$ NOTs is exactly

```math
 s=B-2^k .
```

The cap is $`P^8`$, including the final AND. More generally, for every $`0\le b\le m`$ the minimum joint NOT count under an allowance of at most $b$ is $`\lceil\log_2(B-b)\rceil`$. The lower bound is unconditional even with no size restriction. The initial calculation was conditional pending review of WINDOW. The [independent review](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) has now confirmed the pinned projection construction for bounded coordinate groups. This use with 32-cycle groups and irregular anchors is a separate deduction. The review does not cover the overlap claims.

A test chain chooses one live negative in each block in increasing order. Count only its first $B-1$ words. The two outputs must both accept every positive and each must reject its assigned negatives. Only the unassigned answer on a live negative may be suppressed, meaning changed from one to zero. On the gap no answer is required. The lower bound allows **any** redesign satisfying these conditions. The attaining pair has conjunction $F$ on the entire cube.

## Fixed observations and costs

Use the [frozen brief](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md) and [original definitions](https://github.com/amcnamara/research-complexity/blob/95e67e5ee017522b5050f4a5e3c2be0f5a16888e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/cover.md). At every sufficiently large order $v$ keep the ordered split graph, constants, labels, trees, matching, request order and singleton charge at the first core vertex fixed before all circuits and budgets. Use the original groups of **32** consecutive core cycles with their owners and fillers. No regrouping or block refinement. With $P=16v$ tuple ports, accept every superset of the tuples of one coherent edge-address assignment. Reject every subset of a column from one common pair of table entries per edge, enabling the local tuples whose incident entries sum to the vertex charge modulo two. Circuits see only ports. They are nonuniform, deterministic and exact on both closures. Count physical binary AND, binary OR and unary NOT gates once each, including input complements and all shared producers. Inputs, wires, constants, depth and fan-out are free.

A group lists the boundary strings extending to internal addresses using present tuples. Let $N$ mean all lists are nonempty, $D$ the total number of crossing incidences, $r$ the sum of local binary affine dimensions (zero for empty lists), and $F$ live feasibility of common crossing bits in the local affine hulls. Positives supply a witness. Negatives cannot, since the sum of the table equations in each group is affine, persists on its hull, and summing over all groups cancels each crossing contribution against odd charge. In particular, all live ranks $D-1,D$ pass. At most one hull is then proper, and its point can be extended arbitrarily. On a dead word reject on both sides.

```math
 m=\left\lfloor\frac{D+2}{8}\right\rfloor,\quad B=2m+1,\quad
 k=\lceil\log_2(m+1)\rceil,\quad a_j=\left\lfloor\frac{j(D-1)}B\right\rfloor
 \quad(0\le j\le B).
```

A live negative of rank in $`[a_j,a_{j+1})`$ is assigned to output $`j\bmod 2`$. The blocks have width at most four. Keep the exact rounding even when $`D\equiv6\pmod 8`$, where $m+1$ exceeds $`\lceil(D+1)/8\rceil`$ by one. The reviewed cut gives $`D\le9v/10000`$, so $`m+1\le D/8+5/4\le v/8192=P/2^{17}`$ eventually. In particular $`k\le\lceil\log_2 P\rceil-17`$.

## Lower bound and saturation

The [one-crossing chain](https://github.com/amcnamara/research-complexity/blob/95e67e5ee017522b5050f4a5e3c2be0f5a16888e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/cover.md#a-single-column-forces-all-the-drops) realizes every rank through $D-2$ under one column. Require opposite addresses at the ends of one crossing. All other incidences start at zero and nonchosen crossing incidences are freed one at a time, taking products of the allowed sets. Internal addresses stay fixed. The column uses slope one only on the chosen edge, with offsets on a spanning tree to adjust the odd right sides to the singleton charge.

For any circuit with $t$ physical NOTs, encode the inputs of its NOT gates in topological order as a binary integer, first bit most significant. Along any increasing chain the code never decreases. The first differing producer is monotone when earlier supplies agree. On a step with constant code both outputs are nondecreasing. Every test-chain source without double rejection forces a fall, since its sole accepting bit is assigned to reject next. Thus $`2^t\ge B-b`$ even if the allowance holds on only one test chain.

With $`t=k`$ and $b=s$ all slack disappears. On each chain the code at position $j$ is exactly $`j-p_j`$, where $`p_j`$ counts double rejections strictly before $j$. Indeed the code plus this prefix count increases by at least one per step, starts nonnegative and ends at most $`2^k-1+s=B-1`$. Every chain uses exactly $s$ double rejections among the sources. This constrains the actual decisions at common inputs, even if the circuits use different internal descriptions.

## Attaining the bound

Join any $b$ disjoint adjacent pairs of blocks, for example the first $b$ even-odd pairs. Leave all other blocks single. Such joins exist for all $`0\le b\le m`$. In particular $`1\le s\le m`$ for $`m\ge1`$, by $`m+1\le2^k\le2m`$. It gives $K=B-b$ intervals of width at most eight. Select the last start at or below the original rank with exactly $`\lceil\log_2 K\rceil`$ NOTs. The [gate ledger](price.md) implements the following, including the partial last interval.

1. Recover $F$ on live words with eight shared computations, one for each offset. The new input is the inner width-eight test of the pinned candidate, applied to the original bounded groups. No uniform spacing assumption is needed.
2. Give each output a release threshold for each selected interval. On a singleton use $D+1$ for the assigned side and zero for the other. On a joined interval starting with block $j$, use $`a_{j+1}`$ for side $`j\bmod2`$ and $D+1$ for the other. For each side return $N$ AND the OR of the feasibility answer and its release test. Finish with one AND.
3. A live negative now gets two zeros precisely on the first block of each join. No such block is the terminal block. Every test chain incurs exactly $b$ charges. A positive always gets two ones. The selector counts the joins directly, so no membership oracle or second selector is required.

The [earlier rank recursion](https://github.com/amcnamara/research-complexity/blob/95e67e5ee017522b5050f4a5e3c2be0f5a16888e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/gates.md#allowing-double-rejections) cost $`O(P^{10})`$ at width eight and certified $`P^{11}`$ eventually. Its width-four result at eight changed the partition. Here the physical price is $`O(P^7)`$ on the coarse cover. At zero overlap the original $`O(P^6)`$ design remains available. At $b=s$ exactly $`2^k`$ leaves suffice. At $b=s-1$ the lower bound forces $k+1$ NOTs.

For larger allowances the same bounds still match while $`B-b\gt2^{k-1}`$, by retaining the $m$-join design when $b\gt m$. For $`b\ge B-2^{k-1}`$ the chain argument alone does not certify feasibility at a smaller budget. The original tradeoff range was $`0\le b\le m`$. With no identifying obligation, duplicate any separator. That last problem depends on the cost of the sign itself.
