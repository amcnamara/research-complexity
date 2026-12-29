# Forcing changes in a single connected negative path

Keep [the assigned comparison](pairs.md), with $`\ell=\log_2 P`$, $`L=\log_2\ell`$. For every sufficiently large order there is a single installed cube in the actual disagreement, with one connected projection and no pair reductions. Fix it before the observer. **Every** sufficient monotone observation of joint size at most $`P^9`$, with arbitrary decoder seeing just that observation, has an individually independent negative chain with at least

```math
 \Omega\left(\frac{P}{\ell^5 L^3}\right)
 \quad\text{or, using the sharper layer lemma,}\quad
 \Omega\left(\frac{P}{\ell^2 L}\right)
```

changes on the respective installations. The first claim uses induced packing from the original premises. The second uses also [the cited layer estimate](rank.md). Neither needs an encoder size premise. Fixed detector data, exponentially rare positions and [overflow after linear-arity support tests](six.md#exponential-lists-after-propagation-also-on-negatives) hold along the chain. In particular, it is impossible to make every such path constant by local compression or by any other polynomial observation. The [upper control](balanced.md) will show that the same mechanism cannot reach either target.

## A coordinate that charges a change

Use $`w=\lceil12\ell\rceil`$ and the [matrices](rank.md) with dimensions $`r\times p`$. Each copy can have its own $A$. For a mask $S$ consider the monotone predicate

```math
 D_j(S)=[\exists y:\ y_j=1,\ \mathrm{supp}(A^{\mathsf T}y)\subseteq S] .
```

For each $j$ require acceptance on true $`D_j`$ and rejection when the complement spans. Leave the other masks unrestricted. If every coordinate had such a monotone separator of size at most $`3P^9`$, take their OR then dualize by swapping AND with OR and the two constants. This decides full rank on the enabled columns. Indeed the complement mask supports a nonzero row word exactly when the enabled columns have a nonzero annihilator. The cost is at most $`3rP^9+r-1\lt2^w`$ eventually. Fix one hard coordinate in each copy. Importantly, when the columns of the complement span, the only supported row word is zero. Thus such a mask is negative for this predicate **and** independent.

Use the OR of all the chosen predicates, giving a distinct set of permission bits to every copy. Start with every mask empty. Go through the copies in a fixed order. Maintain that every previously filled mask is the complement of a basis. Suppose for a moment that filling the next mask by the complement of **any** basis never changes the report from its current value. In the new copy alone compute

```math
 C(S)=\bigvee_{i:\,\text{current report bit }i=0} H_i(S),
```

where $H$ is the actual observation with the old masks fixed and all later masks empty. This is the comparison with a **constant** vector on one restriction. Monotonicity implies that it detects every report change. It costs at most $`2P^9+P+2\le3P^9`$ after discarding duplicate wires, including direct inputs and constants. Sufficiency forces acceptance on every true $D_j$ since the previous answer was negative. On any mask whose complement spans, take a basis there. That mask is a subset of the complement of that basis, so $C$ rejects it.

Rejecting spanning complements suffices, even if the comparison accepts other false $D_j$. Thus it contradicts the choice of coordinate. Save a complement of a basis forcing a change and continue. Each jump can be expanded into single openings in any order, since all intermediate sets are subsets of the final independent negative mask. Thus the number of copies is a lower bound on changes, with no probability condition on any extension.

## One factor even before the lists are used

Make a single scalar coordinate for every entry of $`A_\beta^{\mathsf T}y_\beta`$ in every copy $\beta$. Use two groups $I,J$ of $`N=\Theta(P)`$ control scalars $`b_i`$, parities $`s=\sum_I b_i`$, $`u=\sum_J b_i`$, and $N$ carrier scalars equal to $u$. Include a single coordinate

```math
 q=s+u+\sum_\beta (y_\beta)_{j_\beta}.
```

Encode every scalar by the [six-entry block](six.md) with two private bits. Translate the last three entries of $q$ by one. Close the controls and the $q$ block. Use the three carrier openings of any transversal, choosing one before the monotone comparison and keeping it through the entire data chain. Use the first three closed entries and the fourth and fifth open at each data block. Its sixth position is opened by the corresponding mask bit.

These restrictions force $`s=u=0`$ and $`q=1`$. The enabled copy words must obey the masks. This is precisely the OR: a witness with odd sum supplies a successful copy, and one success can be used with all others zero. At spanning complements all copy words must be zero and each $`y_\beta=0`$ by full row rank. With all private bits forced on directions this proves independence, including after changes inside one copy. The full affine projection remains nonempty. In particular this is not the fixed negative law with empty projection.

The data space of one copy cannot split as a nontrivial product since two disjoint nonzero words are impossible, and every coordinate varies by the no-short-sum property. In a systematic graph its information positions therefore form one component with all its other positions. The formula for $q$ joins each such component, since $`y\mapsto y_{j_\beta}`$ is nonzero. It joins both groups of controls and hence all carriers. Replacing each scalar with its six positions preserves connectedness: use the two private bits and, at old information positions only, their first private bit plus the scalar as information positions. The private bits connect locally and each old edge connects the corresponding blocks. There are no equal, zero, free or pair directions as in [the irreducible example](six.md#a-single-irreducible-factor-for-the-pair-test), but disjoint local words of weight four occur linearly often.

Throughout the data chain the tested masks contain all three chosen openings of each carrier and avoid all controls. Their uniform frequencies at the relevant ranks are exponentially small by that avoidance. The [support argument](realization.md#a-putative-contradiction-with-one-removable-parity) works with all data set to zero, $u$ chosen via an untested $J$ block and $`s=1+u`$ via an untested $I$ block. This preserves both values on the original carrier openings through arity $`N-1`$. Releasing a single $I$ block at a terminal permits the whole negative defect with zero data, $`s=1,u=0`$. As in the [bin calculation](six.md#exponential-lists-after-propagation-also-on-negatives), for every partition there is a terminal with at least $`2^{\Omega(N(g/B)^2)}`$ points for any growing $g$ out of $`B=O(g\ell)`$ bins.

## Placing every copy and the two controls

Use [induced packing and the ordered split host](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Choose induced pieces of $`\lceil C p\rceil`$ owners each for a large enough fixed $C$. This is in the packing range since $`p/\ell\to\infty`$ and $`p=o(P)`$. Their socket graphs have uniform expansion by [cycle rounding](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once). Use $`m=\Theta(P/p)`$ of the pieces, disjoint at the sockets. Retain all pre-existing links and tree orders, using no active signal on an outside link except the separate traversal below.

In each piece perform the [base installation](../l3-observation-height/installation.md#obtaining-uniform-local-capacity-without-changing-the-host) and the independent [sampler copy](realization.md#sampling-on-the-routes) on its representatives, using separate channels with the same local capacities. Each piece has at least a fixed positive fraction of its size in distinct marked receivers, with independent units, uniformly for large $p$. Make $p$ six-position data blocks by grouping consecutive marks of the local traversal. Use one information position per block for a sampler output. Reserve $r$ further information positions for its free inputs. Generate the $r$ variables locally there. The relation in the sampler is precisely the code graph, so it supplies all data bits without routing an arbitrary sparse guest. Choose $C$ large enough also for a fixed positive multiple of $p$ six-position blocks per piece for controls and carriers and for the one $q$ block in one piece. The total number in each control family and the carrier family can then be the same $`N=\Theta(P)`$.

For the three common sums and distribution of $u$, traverse a spanning tree of the **whole** socket graph. Accumulate the contributions at designated sockets once each, distributing the finished values in a second traversal. This includes the chosen free bit in each copy. Compute at most a constant number of registers per traversal visit, at most four visits per socket per traversal. Only equalities, homogeneous additions and zero ends are required. Pass a common scalar within a block as in [the substitution](realization.md#placement-and-charge-of-the-substitution). This is within its label allowance. The apparent translation at $q$ goes on the base right sides. No other right side is required. The base free spaces form a direct sum, so the selected unit positions remain independent modulo their sum. The extra homogeneous contributions couple the pieces exactly as in the displayed formulas.

Zero is feasible in all the extra homogeneous systems, including the global registers. A region of the reviewed pair touches $`O(\ell)`$ physical vertices, hence involves only $`O(\ell)`$ representatives in each base installation by the [group argument](../l3-observation-height/installation.md#on-the-actual-tuple-vertices). Each piece has $`\Theta(p)\gg\ell`$ representatives. Thus the regional feasibility argument works simultaneously in all pieces. The [rigid unused core edge](../l3-dependent-switches/connected.md#inside-the-actual-disagreement-set) forces the other output to zero. Feasible and infeasible images are in the two full closures by the same affine consistency argument. Detector data are fixed and the substitutions are constants and distinct single ports. This proves the claimed lower bounds at the original order.

## What transfers

The comparator proof needs sufficiency only on this installed cube. For a fully redesigned signed circuit correct on the residual at size $`P^8`$ with $k$ NOTs use [the actual cut record](../l3-dependent-switches/transfer.md#two-records-without-replaying-the-merger) at `ffaa5b465627671d3302e976da40e021897242e5`. Its $`2^{k+1}-1`$ thresholds each cost at most $`P^8`$. If $`2^k\gt P/2`$ the desired comparison already holds. Otherwise this one vector fits $`P^9`$ and changes at most $`2^k-1`$ times on the negative path. Consequently $`k\ge\log_2(m+1)`$ up to the trivial split. In the sharper version this is $`\ell-2L-\log_2 L-O(1)`$ and in the elementary version $`\ell-5L-3\log_2 L-O(1)`$. Both are weaker than the existing full lower bound. At any fixed degree $a$ substitute joint degree $`a+1`$ and increase the constant in $w$ accordingly. No uniformity over the choice of circuit is assumed for the path. The [specific stronger estimates needed](../l3-dependent-switches/transfer.md#the-two-target-scales) remain open.
