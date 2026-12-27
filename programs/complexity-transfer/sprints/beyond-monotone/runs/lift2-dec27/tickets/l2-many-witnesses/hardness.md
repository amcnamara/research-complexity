# How the minimum full hardness scales with menu size

Consider the [same menu](menu.md), now **without** an expansion bound on the connected source graphs. Retain the degree and fixed list bounds. Let $`T_i`$ denote exact deterministic tree communication depth to find a defective vertex on the entire two-address product in block $i$. Write $`M_i`$ for one plus minimum monotone separator size there. Put $m=v/r$, $`L=\log_2(2r)`$, with $`1\le r\le v`$. On the same locally sparse hosts, for either menu orientation,

```math
\min_i T_i=O\left(\log_2(2m)+\log_2(2b)+m\sqrt{b/L}\right).
\qquad (9)
```

The same upper bound holds on $`\min_i\log_2 M_i`$ by the [rectangle-to-circuit conversion](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/residual.md#the-measure-extracted-by-the-restriction). A depth $`T_i`$ tree has at most $`2^{T_i+1}-1`$ nodes. This comparison uses no lifting or minor theorem. At $`r\asymp v/(\log_2 v)^2`$, linear log size $`\Omega(m)`$ in **every** block therefore requires $`b=\Omega(\log_2 v)`$. This includes the conditional test granting the proposed linear zero-NOT theorem on the permitted expanding sources. The unconditional order obstruction (7) only uses a weaker internal tree bound, so it has an extra factor of $`\log_2\log_2 v`$ in the necessary menu size.

## Restricting either private side

Use the light $`d=\lceil r/2\rceil`$ indices with $`K_i\le2\lambda m`$ from [the order proof](menu.md#proof). Each light graph has $`n_i\le\lambda K_i`$, so its full joint-side input length is $`O_{D,\lambda}(m)`$ bits. The joint side means Bob for OR or Alice for AND. In particular we cannot assume an XOR shift of arbitrary Bob tables can be repaired by the other player.

Take any $`p\ge0`$. On a finite joint-side domain $Y$ with unrestricted other side, let a cheap set mean one on which there is a tree of depth at most $T$ against the entire other side. Either there is a nonempty $`Y'\subseteq Y`$ in which **no** subset of relative density at least $`2^{-p}`$ is cheap, or the full problem has depth at most

```math
T+p+\log_2(1+\ln |Y|)+2 .
\qquad (10)
```

Indeed, from the current remainder remove any cheap subset occupying at least this fraction. If the process gets stuck on a nonempty remainder, that remainder works. Otherwise after $`\lceil 2^p(1+\ln |Y|)\rceil`$ steps fewer than one point can remain by exponential decay. The joint player sends the index of the containing piece, then the players run the corresponding tree. There is no need to compute the cover inside the circuit.

## A dense restriction produces a cheap set

It suffices to handle $`b\le L`$. For larger $b$ the row and answer on one light block already cost $O(m)$. Put $`s=\lceil d/b\rceil`$ and fix a positive integer $N$ for the number of rounds. Start with **any** nonempty product of joint-side subsets $`Y'_i`$ on the light blocks. Use the [common-set extraction](ordered.md#fixed-and-adaptive-partitions) on that product. It gives a dense $X$ in the product of the $s$ selected subsets, with a single witness on each tuple and initial deficiency at most $`s\log_2(\mathrm e b)`$. Here the deficiency is minus the binary log of density in this product, including after further restriction. The extensions need only be chosen once.

Repeat the [common-row dimension argument](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/full.md#and-with-no-loss-of-columns) on this restricted domain. We detail the change that permits **common columns**.

* The first factor on edge $h$ is the class $`[u_h]`$ modulo constants on the current $X$. In AND take the joint selector, and in OR the joint slope. For any separate input $z$ of a chosen block let $q(z)$ be the change of the other factor from an arbitrary fixed separate base $`z_0`$. The mixed change of the host defect between joint inputs $`x,x_0`$ and separate inputs $`z,z_0`$ is $`\sum_{h\ni w}(u_h(x)+u_h(x_0))q_h(z)`$. All offsets disappear, including varying ones. This is why OR also works.
* Maintain a marked subspace of scalar directions conserving with these first factors, initially zero. In a round choose a block whose projection deficiency is at most the current deficiency divided by $s$. The projection densities multiply to at least the joint density since $X$ lies inside their product. Repetition is allowed.
* On edges incident to that block's possible terminals fix $`u_h`$ to a most frequent joint pattern in $X$. This increases deficiency by at most $`2\Delta\lambda m`$. After this step every $q(z)$ conserves on the remaining coordinates. At the fixed terminals differences are zero. Elsewhere all four defects were zero by the list guarantee. Project the old space and repair it. Adjoin missing directions one by one, repairing after each. As in the [marked-space argument](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/split.md#accounting-per-operation), a rank-$j$ repair fixes a most frequent pattern of the corresponding $`u_h`$, costing at most $j$ bits since a basis modulo constants determines the pattern. It loses at least $j+1$ dimensions. The projection losses of old marked dimensions on disjoint discarded sets sum to at most $B(H)$. Hence over all rounds there are at most $2B(H)$ additions and total repair cost at most $B(H)$. This reasoning depends on restrictions of functions and remains valid on the initial correlated set $X$.

In particular the selected projection **before** each round has relative density at least $`2^{-p}`$ in its own $`Y'_i`$ for

```math
p=\log_2(\mathrm e b)+\frac{2\Delta\lambda mN+B(H)}{s}.
\qquad (11)
```

Use $U$ for the edges discarded during one round and $`q^1,\ldots,q^a`$ for the directions added there. On the surviving coordinates each $q(z)$ is the sum of an old conserved direction and a linear combination of the $`q^j`$. On the old $X$ this decomposes the mixed change into products on $U$ and an extra term determined on the joint side by $a$ coefficients sent by the separate side. This is the [pre-round identity](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/full.md#recovering-an-unrestricted-input-tree) applied to a mixed change. Restore the other three corners by private terms. Each joint input of the selected projection privately chooses an extension in the old $X$. The protocol for (3) now gives a tree on this projection against **all** separate inputs at depth

```math
a+j(U)+O(\log_2(2m)).
```

The $N$ discarded sets are disjoint. By averaging there is a round with at most $8v/N$ discarded edges and at most $8B(H)/N$ additions. By the same local excess estimate as for (8), its tree has depth at most

```math
T=C_0\left(\log_2(2m)+B(H)/N+
                    v/(N\log_2(2N))\right)
\qquad (12)
```

for a fixed sufficiently large $`C_0`$. This conclusion holds for every starting product of nonempty subsets.

## Combining the bounds

Use (10) with (11) and (12) for every light block. If none admits the full depth bound there, take one hard remainder from each. Their product contradicts the cheap projection just proved. Thus one whole block has depth $`O(T+p+\log_2(2m))`$.

Take $`N=\lceil s\sqrt{b/L}\rceil`$. Then $`N\le s`$, $`N\ge r/(2\sqrt{bL})`$ and $`\log_2(2N)=\Omega(L)`$, since $`b\le L`$ and $r$ grows exponentially in $L$. Also $`mN/s\le m\sqrt{b/L}+m/s=O(m\sqrt{b/L})`$ and $B(H)/s=O(mb/L)$. Substitution proves (9). In particular, when $b$ is fixed and both $r,m$ grow, a full logarithmic source cost linear in $m$ is impossible regardless of the rates of growth. The claim concerns the least cost among the sources. It does not construct any host separator.
