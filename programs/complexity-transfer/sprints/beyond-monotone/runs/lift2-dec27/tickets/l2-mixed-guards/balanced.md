# Comparison with balanced singleton restrictions for a shallow prefix

The [mixed-guard argument](channels.md) uses one distinguished physical position and several independent reserve sets per channel. This note isolates what can already be gained by applying the earlier signed switching test directly to the majority permissions of the **different** shallow-prefix problem. It records a comparison made after that ticket closed. The conclusions here are separate from the mixed span-window implication.

**Comparison and sharper hand deduction.** Keep the assumptions of the [shallow-prefix proof](https://github.com/amcnamara/research-complexity/blob/24b928064313c9f8e30e5e94afe55a916f64afd0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shallow-front/proof.md) at `24b928064313c9f8e30e5e94afe55a916f64afd0`. In particular use its three reviewed premises, fixed four-regular family, first-core charge, $P=16v$, both full closures, gate bound $`P^8`$, $k$ actual NOT gates and polynomial total frozen description size. Put $h$ for the fixed description depth, $j$ for the number of shallow initial tests, and take all logs binary.

For $`h\ge3`$ and $`j=O_h(\log\log P)`$ the second line of (2) improves to

```math
 k\ge j+\log P-(h-1)\log\log P-5\log\log\log P-O(1).
```

This saves one $`\log\log\log P`$. The direct statement for $`h\le2`$ stands. No hypothesis is added for later producers.

## Attribution and parameter distinction

Credit [sn-weight-redesign, signed.md, equation (23)](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-weight-redesign/signed.md#balanced-version-of-a-blockwise-switching-argument) at `1cdac24eab0725851694b3b35a6b4fc1fa217e88` for the balanced one-survivor test with signed terms and the term-recovery record. Its [layer argument](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-weight-redesign/layers.md#random-triples-with-one-final-law) already composes balanced restrictions over groups and schedules depth reductions. Those arguments build on the blockwise switching method of Carmosino, Hoover, Impagliazzo, Kabanets and Kolokolova cited there.

Rename the earlier tail parameter to $a$, the certificate width to $u$ and the odd group size to $M$. For an arbitrary Boolean test with $`\min(C_0,C_1)\le u`$, its remaining decision depth has tail at most $`(32u/(M+1))^a`$ at $a$. Every group independently receives one uniformly placed star and a uniform balanced filling of the other positions. Recovering whole queried terms by literal positions, path answers and end flags is common to (23) and (8). The central-weight completion count in (23) avoids paying the reciprocal probability of balance in every group.

The published shallow-prefix proof instead uses (7), allowing many stars and nonzero imbalance. Its ratio for assigning one star is at most $`2\theta`$, giving the sum $`\sum_{r=a}^{a+u-1}(8u\theta)^r`$ in (8). It pays for survival with ordinary group size $`\Theta((\log P)^{h-2}\log\log P)`$ and one bypass of size $`\Theta((\log P)^{h-1})`$ per hard block. Equation (23) by itself gives neither this multistar law nor a routing theorem. The width at the end of the switching paragraph of the published proof is $w$.

## A fixed partition for each stage

Let $`W=\lceil(D_0+10)\log P\rceil`$, where $`P^{D_0}`$ bounds the number of frozen description gates. Use $`H=h-1`$ stages. Set

```math
u_1=1,\qquad u_i=W\ (2\le i\le H),\qquad
M_i=256u_i-1,\qquad B=\prod_{i=1}^H M_i=255(256W-1)^{h-2}.
```

Install the ordinary affine majority permission (4) of odd size $B$ for each logical column. Require $`z_f=1`$ directly in every hard block, with no bypass. Partition each permission's live variables at stage $i$ into sets of size $`M_i`$ in a fixed order. There are exactly $`\prod_{l=i}^H M_l`$ live positions at the start of the stage. After fixing the partition, apply the law of (23) independently to every set, with fresh randomness conditional on the past. Each set leaves one distinct variable. Each permission has as many new zeros as ones, so its majority becomes majority on the remaining variables, exactly. Every permission ends at one independent logical bit.

At the first height a gate has one certificate side of width one. At each subsequent height the accepting or rejecting paths of child trees of depth below $W$ give the appropriate DNF or CNF of width at most $W$. Conditional on any successful past, (23) on the **current sets** gives failure probability at most $`8^{-W}`$ per gate at this stage. A union bound over gates gives a common successful restriction. We use no assumption about the unconditional law of stars in a parent permission and never apply (23) with several stars per set. The last test level still has a certificate side of width at most $W$. At a nonconstant test fix the touched blocks to one certifying positive witness. The argument of (3) tolerates earlier exits on negatives.

## Space, cost and check

The old graph and charge stay fixed. Formula (4) and $`t=\Theta(\log P)`$ give guest cost $`O(t B\log^3(2B))=O((\log P)^{h-1}(\log\log P)^3)`$. The elementary subdivision bound used in the shallow-prefix proof accommodates $`cT/\log^2 T`$ vertices plus edges in a retained piece of scale $T$. Thus take $`T=\lceil C(\log P)^{h-1}(\log\log P)^5\rceil`$ for a large fixed $C$. This lies in the packing range. Equation feasibility and the offset construction still certify both closures on **every** parameter assignment. The gates of the separator see wires and constants only. Dropping at most $`jW`$ blocks in the last step leaves $`m=\Omega(P/T)`$ blocks. Apply $`2^{k-j}\ge m+1`$ to obtain the display. The same count of available blocks can replace the count in (11) at $`h\ge3`$.

A finite check with two successive factors of three enumerated $`6^4=1296`$ histories. Every final restriction had four zeros, four ones and one star and returned the star under majority. Fixed first-stage triples reached just 324 of the 630 possible final balanced restrictions. Uniformity of a final parent law would be a false shortcut here. Only conditional uniformity **within a stage** was used. This refinement is a hand argument and the earlier Lean mass check concerns the different tilted law.
