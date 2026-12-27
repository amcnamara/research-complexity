# An order bound for adaptive menus

**Setting.** At each vertex the raw row enables its incident address tuple. A raw column enables precisely the tuples with correct addressed parity for the public charge. A positive word contains one raw row and a negative word is contained in one raw column. Use the [full closures](../../../../CONTROL.md#the-promise-matters), with no promise in the gap. On a comparison of witnesses, a directed difference at the selected tuple is exactly a parity defect. Summing all vertex equations shows there is always a defect for odd total charge.

Use the simple four-regular $v$-vertex sequence in [the earlier existence proof](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/hosts.md#one-family-with-three-simultaneous-properties) with fixed positive expansion, any one odd charge, $P=16v$ ports and $2v$ address bits versus $4v$ table bits. In addition to expansion we use two properties, simultaneously on each $H$ in that sequence.

* $`B(H)=O(v/\log_2 v)`$ for the independent marks defined in [the splitting lemma](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/split.md).
* Any set of $u$ vertices spans at most $`u+C u/\log_2(2v/u)`$ edges for an absolute constant $C$.

The $r$ independent blocks are connected simple graphs $`G_i`$ of orders $`n_i`$ with fixed degree bound $`D\ge3`$, fixed positive edge expansion $`\eta`$ and arbitrary odd charges. There are $`\sum_{z\in V(G_i)}2^{\deg z}`$ ports per block, between $`n_i`$ and $`2^D n_i`$. Every graph has two addresses per edge. The host and charge stay fixed across all parameters below.

## Menu rule

* In OR the joint player sees the entire tuple of block columns and supplies up to $b$ host columns. The separate player supplies one host row from the requested index and its block row.
* In AND the joint player sees the entire tuple of block rows and supplies up to $b$ host rows. The separate player supplies one host column from the requested index and its block column.

Maps may be arbitrary deterministic functions of their indicated arguments. Each host vertex $w$ has one fixed list $`J_w`$ of at most $`\lambda`$ pairs of block and source vertex. This bound is **across** the menu. For each tuple and each index $i$ there must be an entry against which, for **all** separate inputs at $i$, every host defect $w$ lists a genuine defect of block $i$. The separate map does not get the slot. The successful slot can depend on the entire tuple and $i$. Even a menu given only existentially per tuple can be fixed by choosing witnesses in a public order. Local computation and selection of private witnesses are free in this test.

On the full word version use one positive block versus all negatives for OR, all positives versus one negative block for AND. Other blocks on the separate side are arbitrary. The separate map only needs the designated word. For the upper bound on block orders it is enough to impose the rule on raw images with other separate words at the neutral extremes, zero for OR and one for AND. Conversely separate maps on the raw product extend to promised inputs by choosing a contained row or a covering column locally for each required block. A directed difference of these raw witnesses persists in the two original words. A list of source vertices can be resolved by checking the incident tuples of the row against the column, so the output can be an actual differing source port. These separate maps do not assert the existence of a monotone substitution.

## Bound

Let $`1\le b\le r\le v`$, $m=v/r$, $`n_*=\min_i n_i`$ and $`L_b=\log_2(2r/b)`$. For fixed $`D,\eta,\lambda`$,

```math
n_* = O\left(\log_2(2m)
       \left(\sqrt m+\log_2(2b)+\frac{bm}{L_b}\right)\right).
\qquad (6)
```

In particular put $`g=\log_2 v`$ and $`r=2^k\asymp v/g^2`$. For **either** direction

```math
n_* = O\big(\min\{g^2,\ b g\log_2 g\}\big).
\qquad (7)
```

This excludes two entries, and every constant number, at the proposed order $`\Omega(g^2)`$ per block. Such order requires $`b=\Omega(g/\log_2 g)`$. There is no requirement of disjoint host computations, constant slopes, fixed service partition, linearity or uniformity in the menu rule.

## Proof

Let $`K_i`$ count the host vertices listing at least one vertex of $`G_i`$. Then $`\sum_i K_i\le\lambda v`$. Every individual source vertex must be listed somewhere. Indeed flat tables can make it the sole defect by realizing an even boundary on a tree, and a successful host comparison has a defect. Thus $`\sum_i n_i\le\lambda v`$ and $`n_*\le\lambda m`$.

Keep $`d=\lceil r/2\rceil`$ indices with $`K_i\le2\lambda m`$. For large enough $`n_*`$ take the same multiple $t$ of six of order $`n_*/\log_2 n_*`$ in each [binary test](anchor.md). The small constant there is uniform and $`n/\log_2 n`$ increases for $`n\ge3`$. Bounded $`n_*`$ already satisfies (6). Use the fixed joint input maps **before** applying the menu rule.

By [ordered extraction](ordered.md), for $`s=\lceil d/b\rceil`$ retained blocks there is a base $a$ and option sets $`A_i`$ with total deficiency at most $`s\log_2(\mathrm e b)`$. For a test at $i$ use the chosen witness at its chosen joint extension. Every later block has its base address word. All the private maps and lists of the original comparison remain fixed.

In block $i$ give physical source vertex $u$ weight equal to the number of $`J_w`$ containing $(i,u)$. The total is at most $`\lambda K_i`$. Use [the freedom to choose the logical singleton](anchor.md#removing-agreements-cheaply) after the base and the option sets. At its idle word the block has a unique physical defect at a location whose weight is at most $`2\lambda K_i/t`$. Thus all later-block comparisons in (2) are supported on sets $`F_i`$ of size at most $`4\lambda^2 m/t`$. This is a bound on **possible locations**, despite the dependence of the host witness on earlier inputs.

For an active comparison a host defect lists a real physical source defect at a first tuple site. To obtain a logical answer, the party holding the joint address option can send the selected physical addresses on each candidate star to the separate party in AND. In OR the separate party holds the physical addresses and sends them instead. Bob returns the first success by one bit per candidate. This costs at most $`\lambda(D+1)`$ bits, since a successful site has a fixed logical label. Choices of extensions inside the rank test are private functions of the restricted option. The tree on the full option domain restricts to those choices without increasing depth.

Therefore the tree depths $`D_i`$ in (3) satisfy $`D_i\ge t-\delta_i`$. In particular (3) gives disjoint edge sets $`U_i`$ such that

```math
\begin{aligned}
 t &\le \delta_i+h_i+j(U_i)+O(\log_2(2m)),\\[0pt]
 \sum_i(\delta_i+h_i)
 &\le s\log_2(\mathrm e b)+3 B(H)+16\lambda^2 sm/t .
\end{aligned} \qquad (8)
```

At least three quarters of the $s$ pieces have at most $8v/s$ edges since $H$ has $2v$. Some such piece also has $`\delta_i+h_i`$ at most four times the average, including when that average is zero. Each nontrivial component in it has order $`u\le 16v/s`$. The local excess bound gives

```math
j(U_i)=O\left(1+\frac{v}{s\log_2(2s)}\right).
```

For $`s\ge256`$ use $`\log_2(2v/u)\ge\frac12\log_2(2s)`$, and for smaller $s$ count edges directly. As $`s\ge r/(2b)`$ and $`s\ge1`$, we have $`\log_2(2s)\ge L_b/2`$ and $`B(H)/s=O(bm/L_b)`$. Consequently

```math
t=O\left(\log_2(2m)+\log_2(2b)+\frac{bm}{L_b}+\frac{m}{t}\right).
```

If $`t\ge\sqrt m`$ the last term is at most $`\sqrt m`$. Smaller $t$ already meets this bound with $`\sqrt m`$ replacing $m/t$. Since $`\log_2(2m)=O(\sqrt m)`$ and $`n_*\le\lambda m`$, this proves (6). When $`m\asymp g^2`$ and $`b\le g`$, $`L_b=\Theta(g)`$ and (7) follows. For larger $b$ the listing count suffices. These estimates use no hypothetical linear lower bound for the actual binary blocks.

For comparison a **prescribed** partition at $b=2$ gives a half-size full product immediately and the [previous bound](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/result.md) applies at the same asymptotic scale. The work in (1)–(5) is what permits the partition to depend on all joint inputs.
