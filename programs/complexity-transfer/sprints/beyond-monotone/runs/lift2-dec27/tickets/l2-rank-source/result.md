# What full rank costs on the fixed four-regular family

**HOST · compare · candidate handback.** Applying a later compression lemma to a published matrix beats the cube root of the charged network size. For the exact enabled-column predicate of [Cavalar et al., Theorem 4.16](https://arxiv.org/pdf/2512.19515v1#page=30), the [basis argument](bases.md) gives $`\log_2 D=\Omega((N\log_2 N)^{1/3})`$. It removes the lower-order logarithms at the coefficient three below. My strongest comparison uses a [separate nonuniform binary network](rank.md) with $`\log_2 D=\Omega(\sqrt{N/\log_2 N})`$. It gives the following necessary NOT count at size at most $`P^8`$ on the stated restricted promise, with $`P=16v`$ and $`L_1=\log_2 P`$, $`L_{i+1}=\log_2 L_i`$.

```math
 K_8^{(1)}(P)\ \ge\ L_1-2L_2-2L_3-O(1).
 \qquad (1)
```

The [source comparison](sources.md) separates the printed bounds, a reconstruction of the earlier two-fifths rate, and my deductions. The [wire count](sources.md#the-stated-theorem-and-its-proof) includes the basis conversion even for ordinary monomial inputs at the lengths used here. The new claims are conditional and have no independent verdict.

## Fixed task and input inequality

For each sufficiently large integer $v$, keep any admissible construction of the [simultaneous host](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md). Fix the skeleton, all labels, trees, core and request matching and the singleton charge at the first core vertex before any budgets. At each vertex the sixteen bits specify a list of enabled tuples of binary incident addresses. Accept every superset of a coherent address word. Reject the downward closure of the words with nonempty binary affine lists of size at least four at every vertex and **exactly one** pair of shared edge slopes $`(\sigma_e)`$ and vertex right sides $`(b_u)`$ satisfying, over the binary field,

```math
 \sum_{e\ni u}\sigma_e a_e=b_u
 \quad\text{for every enabled tuple at every }u,\qquad
 \sum_u b_u=1 .
```

Uniqueness concerns odd pairs, ignoring offsets. Other answers are free. Count physical binary AND/OR gates and unary NOTs including input NOTs in a deterministic exact separator. Wires, fan-out, inputs and constants are free here. The separator can be redesigned for each budget. The minimum in (1) is infinity if infeasible.

Use [the supervisor's unique-witness comparison, equation (3)](https://github.com/amcnamara/research-complexity/blob/0c141c4b33b586246b516f41aa5c7b40288d9293/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-191842-unique-witness.md#pay-once-for-all-nots) as a **conditional input**. For a full-row-rank binary $`r\times p`$ matrix $A$, let $D$ be the minimum binary monotone gate count for deciding rank $r$ on **all** enabled-column subsets. Given $`2^k`$ disjoint subdivisions of the same charged linear network for $`z\mapsto A^{\mathsf T}z`$, the separator of size $s$ with at most $k$ NOTs satisfies

```math
 D\le rs+r-1 .
 \qquad (2)
```

Here the network size $N$ includes sites, wire uses, forks and separate terminals. The copies are used to define restrictions, with one common choice of hard coordinate. The input comparison saves only full-rank positives, so those copies have zero kernel. On the distinguished deficient copy, a rank drop of one missing the hard unit gives a single nonzero kernel vector with the required odd coordinate. Allowing all instances merely spanning a fixed target as the saved positives would allow nonzero even witnesses. The global uniqueness guarantee would then need another argument.

## Placement and the all-budget estimate

Use the [simultaneous induced packing](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md) of the skeleton of order $`n_0=\Theta(v)`$. The skeleton is a minor of the fixed host. At each socket use the tuple with every entry zero, join the corresponding tuples across each link and cycle edge by their private zero-cell tree path, then contract the cycles. This works for all the fixed choices above. For each integer $`\lceil\log_2 n_0\rceil\le T\le n_0`$ the skeleton contains at least $`\rho n_0/T`$ disjoint induced expanders of order $T$ of bounded degree and fixed positive expansion. Use [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3). Each holds any simple guest of size at most $`cT/\log_2 T`$, counted by vertices plus edges. Compose the minor models. For a subcubic guest each branch set needs at most three attachments. In a tree joining them, route to the median, using a repeated attachment as center if needed. This yields disjoint subdivisions. Different budgets may reuse the skeleton differently. No edges are added to the host.

In fact, for $`x=v/2^k`$ every such separator on this same family satisfies

```math
 \log_2(2s+1)=\Omega\left(L_1+\frac{\sqrt{x}}{\log_2(2+x)}\right).
 \qquad (3)
```

First each port is essential even for this smaller negative family. Choose a coherent assignment realizing the desired tuple at a chosen vertex. Prescribe incident parity as in that assignment except flip the right side at that vertex. Each resulting list has eight tuples and the sum of the right sides is odd. A slope vector constant as a linear functional on a parity hyperplane must be locally zero or all ones. Connectivity forces the same choice everywhere and only all ones gives odd total. Turning on the single desired port changes this required negative to a required positive. A binary/unary circuit depending on all $P$ inputs has at least $`P-1`$ binary gates by counting edges in the connected output cone. This gives the $`L_1`$ term and suffices when $`x\le L_1^2`$.

For $`x\gt L_1^2`$ take $`w=\lfloor c_1\sqrt{x}/\log_2(2+x)\rfloor`$. This tends uniformly to infinity with $v$ in that range. The [sampled network](rank.md) has $`r=O(w\log w)`$, $`N=O(w^2\log w)`$ and $`D\gt 2^w`$. Take

```math
 T=\max\{\lceil\log_2 n_0\rceil,\ \lceil C w^2(\log_2 w)^2\rceil\}.
```

Choose $C$ sufficiently large for the minor bound, then $`c_1\gt0`$ sufficiently small. Indeed $`T/\log_2 T`$ grows with $T$ here and the second entry suffices for the guest. That entry is at most $`C c_1^2 x+1`$ for $`c_1\le1`$, and the first is $`o(x)`$. Hence $`T\le \rho n_0/2^k`$, so (2) applies. This gives $`\log_2(s+1)\gt w-\log_2 r=\Omega(w)`$ and proves (3) with absolute constants for the fixed construction. Only the auxiliary restriction varies with $k$.

## Price at a fixed size cap

Set $`w=\lceil10L_1\rceil`$ in the sampled construction. Then $`r(P^8+1)\lt 2^w`$ for all sufficiently large $P$. If $`2^k\le\rho n_0/T`$, (2) contradicts $`D\gt2^w`$. Thus $`2^k\gt\rho n_0/T`$. For $`T=\Theta(L_1^2L_2^2)`$ this is (1), since $`\log_2 v=L_1-4`$. The same reasoning works for each fixed power $a$ on taking $`w=\lceil(a+2)L_1\rceil`$, with construction and packing constants fixed across budgets.

The table gives sufficient orders per copy up to fixed factors. Subtract the indicated loss and an additive constant from $`L_1`$ to obtain each necessary count. All rows assume (2) and the same placement above.

| Full-rank input | Sufficient $T$ | Loss in the NOT bound |
|---|---|---|
| [Supervisor's original choice](https://github.com/amcnamara/research-complexity/blob/0c141c4b33b586246b516f41aa5c7b40288d9293/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-191842-unique-witness.md#two-placements) | $`L_1^3L_2^{10}`$ | $`3L_2+10L_3`$ |
| [Printed final estimate with iterated log retained](sources.md#the-stated-theorem-and-its-proof) | $`L_1^3L_2^{10}/L_3^3`$ | $`3L_2+10L_3-3L_4`$ |
| [Sharper direct substitution in v1](sources.md#the-stated-theorem-and-its-proof) | $`L_1^3L_2^9/L_3^3`$ | $`3L_2+9L_3-3L_4`$ |
| [Disjoint bases on those exact columns](bases.md#two-choices-from-the-published-construction) | $`L_1^3`$ | $`3L_2`$ |
| [Reconstruction from the earlier sunflower rate](bases.md#recovering-the-earlier-exponent-independently) | $`L_1^{5/2}L_2^{19/2}`$ | $`(5/2)L_2+(19/2)L_3`$ |
| [Corollary 4.15 at field length equal to dimension squared](bases.md#two-choices-from-the-published-construction) | $`L_1^2 L_2^4`$ | $`2L_2+4L_3`$ |
| [Two sampled encoders](rank.md) | $`L_1^2 L_2^2`$ | $`2L_2+2L_3`$ |

For the two direct estimates use the network upper envelope $`B=n^{3/2}(\log n)^5`$. Their exponents are at least constant times $`B^{1/3}\log\log B/(\log B)^a`$ for $`a=3,8/3`$ respectively. Take $B$ within a constant factor of $`C L_1^3 L_2^{3a}/L_3^3`$, with $C$ large, then pay $`T=\Theta(B\log B)`$. For the other rows with exponents expressed through a width, choose that width at least $`10L_1`$ and of order $`L_1`$, then pay the same placement factor on the corresponding upper envelope. Consecutive field parameters suffice at every large order because the powers and logarithms used for the widths have consecutive ratios tending to one. All row counts are polylogarithmic in $P$, so the factor $r$ in (2) is paid throughout.

## Decision and limitations

The first remaining loss in (1) beyond $`2L_2`$ comes from fitting both full-rank positives and exact independence on the zero law, which [forces](rank.md#where-the-remaining-logarithm-enters) $`p=\Omega(w^2\log w)`$ under these particular hypotheses. The second comes from using the general minor theorem. Improving that placement needs a more efficient embedding of the chosen networks in the already fixed host or a different restriction. These are limits on this derivation. They do not prove optimality of (1).

[SUPPORT's earlier comparison](https://github.com/amcnamara/research-complexity/blob/46c4904ea066583da82fabfcad901c8cb70e8f27/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/exchanges.md) used the total rank lower bound. [GLOBAL's rank argument](https://github.com/amcnamara/research-complexity/blob/7cbae57b81e5d93e0c84bdd3352f4a83c45b609d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-common-cut/rank.md) also placed homogeneous kernels on slopes. The supervisor supplied (2) and the network and placement accounting. The new inputs here concern the price of a rank source and its consequences for the same promise. The [earlier independent review](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) covers the full closures under its own premises. Its stronger $`L_1-L_2-O(1)`$ lower comparison there is unchanged. It supplies no verdict on (2) or the new restricted-promise deductions.

The [formal checks](checks.md) cover directed gate errors, the final term comparison and specified inequalities. The first review priority is to test the two conditional union bounds for a single hardwired map, the exact scope of Sheshadri's simultaneous compression, and the product of rank witnesses needed for (2). The change to the comparison obligation is a stronger conditional lower bound on this restricted promise. The full-closure gap and external priority remain open.
