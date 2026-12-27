# Extracting a monotone separator from disjoint connected subgraphs

**Supervisor candidate, 27 December 2026.** Take the [closed two-address vertex promise](../../../CONTROL.md) on a connected simple graph $G$ of order $v$ with any public odd charge. Let $D(H)$ be the least full-product rectangle DAG size for two-address vertex search on $H$, minimized also over its odd charges. Count sinks, allow overlap, enlargement and unrestricted reuse. For **any** $`r=2^k`$ pairwise vertex-disjoint nonempty connected induced subgraphs $`H_1,\ldots,H_r`$ of $G$,

```math
2C_k(G)+1\ \ge\ \min_{1\le i\le r}D(H_i).
```

Here $`C_k`$ minimizes physical gates of a deterministic circuit exact on both closures, with binary AND and OR and at most $k$ unary NOTs, even on inputs. Inputs, constants and wires are free. Depth and fan-out are unrestricted. The assertion is a hand proof. It uses neither a bound on the supports of negations nor a simultaneous representation of a disjunction of the games. Each step can choose a different odd charge on its active subgraph.

## A fixed comparison costs one binary gate per NOT

Take any separator of size $s$ and write $`b(x)`$ for the word of outputs of its $`h\le k`$ NOT gates in topological order. Increasing $x$ can only decrease the word lexicographically, weakly. Indeed, at a first difference all earlier NOT outputs coincide, so the input to this NOT can only increase.

For a fixed word $a$, cut the $h$ NOT gates and replace **all** uses of their outputs by constants from $a$. Keep the cut inputs $`p_j(x)`$ and the cut output $`T_{h+1}(x)`$. Sweep backwards with

```math
T_j=\begin{cases}
p_j\lor T_{j+1} & a_j=1,\\[0pt]
p_j\land T_{j+1} & a_j=0.
\end{cases}
```

At any matching position up to the first mismatch, the guard $`p_j`$ complements $`a_j`$ and passes the tail unchanged. At a first mismatch it equals $`a_j`$ and forces that bit. Thus $`T_1`$ accepts if $`b(x)\lt a`$, rejects if $`b(x)\gt a`$ and uses the true output on equality. With zero NOTs use the original circuit. All original binary gates are used at most once, and $h$ new gates replace $h$ removed gates. The resulting monotone circuit costs at most $s$, including all shared producers. This specializes the [earlier prefix comparison](../../../../../../nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-adjacent/review.md) to constant proposals. The separator's behavior outside the promise is immaterial.

## A sequence of legal restrictions

Fix address zero on all edges outside the internal edge sets of the $`H_i`$. At step $i$ vary **all** addresses and both table entries freely on every internal edge of $`H_i`$. Elsewhere Alice uses earlier chosen addresses on earlier blocks and zero on all remaining edges. No address choice on an internal edge of a later block touches an earlier vertex.

Give each exterior component a spanning tree and one edge to $`H_i`$, available by connectivity. Set the other exterior and crossing edge values to zero. Choose the tree values from leaves to root, then the crossing value, to satisfy all exterior vertices. For every fixed edge Bob uses **two equal entries** giving that value regardless of Alice's choice. Incorporate crossing contributions in the active charges. Summing exterior equations cancels internal edges twice and gives odd total charge on $`H_i`$. This construction can change between steps. At each step it is independent of the active assignments.

On $`H_i`$ use the raw port vectors, including the fixed crossing addresses on Alice's side. Outside it Bob's raw vector is all ones. Set the two exterior vectors equal as follows.

* On each earlier block use Alice's saved tuple indicator at every vertex, lowering Bob to that indicator.
* At all other exterior vertices use all ones, raising Alice to Bob.

Write $`A_i,B_i`$ for the resulting positive and negative images. They are legal by the two closures. Every directed difference on $`A_i\times B_i`$ is on the active block and certifies a wrong adjusted parity, including when some incident edges leave that block. The maps are separate. In particular each sink can decode just its port's vertex.

Here is the useful choice of saved addresses. Start with the least $h$-bit word $a$. At step $i$ maintain $`b(y)\ge a`$ for every $`y\in B_i`$. If all $`x\in A_i`$ satisfy $`b(x)\le a`$, the comparison at $a$ separates these images monotonically. Otherwise choose one $`x_i\in A_i`$ with $`b(x_i)\gt a`$. Save its active addresses and set $`a=b(x_i)`$. Every subsequent negative lies coordinatewise below $`x_i`$. Earlier indicators stay fixed, the just-saved indicators are copied, and every remaining vertex of $`x_i`$ has all ports present. Lexicographic monotonicity proves the invariant. This is a nonuniform existence argument. It requires no circuit for finding the row or computing the comparison word.

There are at most $`2^h-1`$ strict increases. Thus one of the $r$ steps succeeds. For one NOT the alternative is especially simple. Either the producer is one on all first positives or a single positive with producer zero forces it to zero on the entire second negative image. The first case uses the lower continuation, the second the upper.

Use a rectangle for each monotone gate or input with left value one and right value zero. At an OR a left operand supplies a one and at an AND a right operand supplies a zero. The two child rectangles cover the parent. Discard empty rectangles and bypass unary steps. The full active product is at the root. With at most $s$ binary gates, at most $`s+1`$ distinct inputs occur in the reachable cone by counting wires, also covering the output-only case. This proves the inequality. The saving depends on **both** closures. Raw Alice need not permit saturation of future blocks, and raw Bob need not permit clamping earlier blocks.

## One minor budget for all blocks

Assume the [historical source and routing argument](../../../../shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md) with its external inputs. For sufficiently large multiples of six $t$, it gives a connected subcubic guest of at most $`35tq^3`$ vertices **plus edges**, with $`q=2^{32784}`$. Any connected graph containing it as a minor supports the two-address reduction, for every odd charge. Only the existence of the minor used host expansion. Indeed branch medians give disjoint arms, values are copied along the paths, and an even difference between desired and transported charges is a boundary of a public edge mask. Complementing both entries on masked edges implements it. Defects off the selected centers cannot occur. Pulling rectangles back separately preserves every node. The source estimate is $`\log_2 D\gt t/(4096\cdot768)-2`$ under the external [lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) and [connected degree](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) statements.

Fix maximum degree $`\Delta`$ and edge expansion at least $`\alpha\gt0`$. Use [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) with $`\min(\alpha,1/2)`$ and write $`\gamma v/\log_2 v`$ for its size budget. Take the **disjoint union** of $r$ guests, with

```math
t=6\left\lfloor\frac{\gamma v}{210r q^3\log_2 v}\right\rfloor .
```

The total fits. For each guest take the induced graph on the union of its branch sets. Each is connected and contains its guest as a minor, and they are vertex-disjoint even if there are extra edges between them. No expansion estimate on the individual blocks is needed. For $`v/(2^k\log_2 v)`$ above a sufficiently large fixed threshold this yields

```math
\log_2(2C_k(G)+1)\ \gt\ \frac{t}{4096\cdot768}-2
\ =\ \Omega_{\alpha,\Delta}\left(\frac{v}{2^k\log_2 v}\right).
```

In particular one arbitrary shared NOT retains the monotone exponent. At fixed degree the port count $`P=\sum_w2^{d_w}`$ is linear in $v$. For size at most $`P^a`$ with fixed $a\gt0$, rearranging gives $`k\ge\log_2 v-2\log_2\log_2 v-O_{a,\alpha,\Delta}(1)`$. Below the ratio threshold the same necessary condition already holds directly. Constants can be enormous. This leaves larger budgets and a better all-host exponent open.

## Checks and attribution

[Finite replay](packing.py) checks all odd charges of an eight-cycle, all saved choices on four disjoint edges and every active private input, 65,536 stage pairs. It checks the nesting, exterior satisfaction, adjusted charge and every directed difference. A second check covers 25,050 guard comparisons through five NOTs with arbitrary later guards. These tests do not prove the asymptotic argument. No new Lean or independent verdict here.

The saved-row method uses the [opening clamping construction](../../../CONTROL.md) and earlier lexicographic comparison. Compare [Kardeş v1, Lemma 2.1](https://arxiv.org/pdf/2612.00464v1#page=4) and [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) on extraction from composed functions. The live ECCC endpoint returned a temporary outage. Its [indexed report text](https://eccc.weizmann.ac.il/report/2026/361/download/#page=1) gives at most $`s+\max(q-1,0)`$ binary gates for one copy from an OR of at least $`2^q`$ disjoint copies of a function vanishing at zero, with $s$ binary gates and $q$ NOTs. The [prior comparison](../../../../../../nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-alternating/review.md#related-evidence) records disjoint disjunctions. Here one can extract directly from different connected subgraphs without a common selector. GLOBAL and SUPPORT are testing related composition constructions. Count any coincident guarantee once. Priority remains open.
