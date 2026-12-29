# Two scores on one full separator and one total residual product

**PREFIX · circuit · candidate.** Take the [full joint counter](components.md) at `b96387c58fb4a23ae266482456b5b1e1f47d7cc0`, with $A=5v$, $`B=\lfloor b\ell\rfloor`$, $`k=\lceil\log_2(1+B\lfloor N/w\rfloor+5v)\rceil=\ell+O(1)`$ and $`K=2^k`$. Keep the graph, charge, all gates, order and full closures of that comparison. Use [the residual placement](residual.md) at `d5f5e1e6489c754d9357d889f2a9b0cc9460627e` and the same three lower premises. All orders are sufficiently large, the gate cost is $`O(P^{7/2})\le P^8`$, and the only use of nonuniform choices in the test is to specify a fixed projection, path and scores. This is a witness **for that separator**, with a converse for a class of residual interfaces. It gives no lower improvement for arbitrary separators.

## Claim and conditioning ledger

There is a single positive-wire product in $Z$ on $`m=\Theta(P/\ell)`$ independent **total** hard blocks. Each needs more than $`P^{15}`$ monotone gates. Starting at its top, the rule at each fresh block saves the **largest positive label strictly below the negative maximum on that block**, keeping the hard permissions high in a tie. The rule is fixed before traversal. In particular the result uses neither arbitrary subselection of the realized words nor a minimum rule. Write $`M=\lfloor c_0P/\ell\rfloor`$ as in the placement.

```math
 j_*=\lceil\log_2(2P/M)\rceil=L+O(1),\qquad
 \frac{\alpha(m+1)}{W}=(m+1)2^j\quad(0\le j\le j_*).             \qquad (3)
```

For each $j$ use just the length-$j$ prefix of the same starting word. The average $`\alpha=1`$ and uniform word mean $`W=2^{-j}`$ give the following on exactly the same descending sequence.

| Depth $j$ | Effective count |
|---|---|
| $0$ | $`\Theta(P/\ell)`$ |
| $`\lceil L/2\rceil`$ | $`\Theta(P/\sqrt{\ell})`$ |
| $`j_*`$ | $`\Theta(P)`$ |

The [chosen law](residual.md#one-row-law-against-any-separator) already fixes the boundary symbols. Its initial density factor is at most $`2^{d_*}`$, $`d_*=|E_*|\log_2 q\le a`$ including the trial coordinates even if concentrated deterministically. The new exterior has a single fixed row witness using zero in every free cycle and the repair at every probe. Initial core pins, selection of the interval, and each saved positive therefore cost **zero** additional bits. Survival is one at every step. If one starts before fixing boundary symbols under an independent uniform symbol law, conditioning those alone costs exactly their number times $`\log_2 q`$. The prefix weights apply to uniform NOT words. There is no sampling of paths conditioned on a rare label event.

At every reached top the original permission comparison still costs more than $`2^{2a}`$ by the density calculation. The witnesses used for strict descent are probe negatives in the actual product, not necessarily the clipped permission columns used for hardness. One may enlarge the comparison to include those negatives with the same bound, by keeping the original hard subproblem with probes fixed. This does **not** assert a hard opposing pair in every traversed interval.

## Independent structural changes on the fixed core

Use the [tree, stem, neighbor cycles and remaining giant component](residual.md#space-for-trials). Reserve an additional $M$ distinct untouched neighboring cycles for padding, by retaining $2M$ instead of $M$ in that argument. The number removed is still $o(P)$ apart from the two fixed small fractions there. Use the zero orientation everywhere off the installation. Each core vertex remains a singleton group for the joint counter.

On the remaining giant of $`n_0=\Theta(P)`$ cycle indices keep every cycle edge and just the links of a spanning tree of the indices free. Set all other incidences to zero. Each vertex there allows all values of its free edges independently. In each cycle choose an edge with both ends incident to no tree link. This is possible since there are at most $`\Delta`$ link endpoints and length at least $`1000\Delta`$. A pin sets just that edge to zero at both ends, deleting every tuple with one there. For any subset of the $`n_0`$ pins, the live edges still connect the entire giant. No catalogue set contains it. Filtered lists there are exact independent subcubes, since both projections always agree.

Recall $y$ concatenates raw ports and filtered boundary memberships, $`R=\lfloor |y|/w\rfloor`$ and $T$ sums one plus affine dimension only in large components. One pin deletes two raw entries at each endpoint and the same two filtered entries. Each endpoint loses one dimension. There is no effect elsewhere. Thus its changes, expressed as **losses**, are

```math
 (\Delta |y|,\Delta T)=(8,2).                               \qquad (4)
```

Use one of the $M$ original neighboring cycles for each probe. Carry the source signal along the branching tree and one selected link into this cycle. Impose equality of the two cycle bits at all its vertices except the entry. At the entry let $b'$ be the incoming bit and $l,r$ the two cycle bits. Enable all stars with $b'+l+r=0$ over the binary field and additionally the single repair $(1,0,0)$. All unmentioned coordinates are zero. A probe deletion removes that repair. At a separate padding cycle for the same probe allow independently both bits of each cycle star and pin all other edges to zero. At five distinct vertices remove also the tuple with both cycle bits one in the same deletion. The three remaining tuples still span the full plane. Use the same uncomplemented wire for the repair and these five permissions.

With the repair, all cycle bits may be zero. Without it, the source forces $b'=1$, whereas the cycle forces $l=r$. The contradiction is affine on the used branch and this cycle even if every other probe's constraints are ignored. Hence it yields a covering table at the original charge. The assignment breaking the stem for the local tests can always use $b'=0,l=r=0$. Other probes and all padding permit these zeros, and the source response still fails. Every setting remains in $Z$.

At the filtered fixed point with hard factors at top, the incoming signal is fixed to one. Before deletion the entry hull spans all three bits, giving four entries after restriction. After deletion just two remain, with $`l\ne r`$. Both project onto both single cycle bits even after propagation. In either case all other cycle projections agree, and the entry has its required incoming singleton. Together with the old lists elsewhere these are consistent sublists. They are maximal by the forced signal and the local equations. Thus there are exactly two lost filtered entries. The cycle is active but small, since the catalogue contains it and no other incident bundle is active. The padding has unchanged hulls. Even on this negative the filtering stage does not detect the contradiction. One probe deletion therefore costs

```math
 (\Delta |y|,\Delta T)=(1+5+2,0)=(8,0).                    \qquad (5)
```

The matching first coordinates in (4) and (5) handle **all** threshold crossings. They avoid passing to a partial block promise or assuming a unit word drop in the [two-evaluation test](../l3-selected-runs/comparison.md#making-each-target-the-actual-maximum) at `1d70969bf7302a25727958663195553d42afd944`.

## The product and the actual maximum

Order the pins once. Let $`x_i`$ be the label of the positive with the first $i$ pins, all repairs present and all permitted trial coordinates high, $`0\le i\le n_0`$. These labels decrease strictly by (4). Take a most populated length-$`j_*`$ bin, breaking ties in numerical order. Its labels form a contiguous run indexed by $`i_0,\ldots,i_0+m`$, where

```math
 (n_0+1)2^{-j_*}\le m+1\le 2^{k-j_*}\le M.
```

Fix the pins through $`i_0`$ low, the pins beyond $`i_0+m`$ high and all unused repairs and trial factors high. Assign a distinct probe with its padding and one distinct trial piece to each of the $m$ further pins. One block has its total internal permission feasibility input $F$, the repair wire $u$, and a pin wire $z$ enabling all four deleted raw entries of this pin. The total block function is feasibility of $F$ AND $u$. It may ignore $z$. Restricting to $u=z=1$ keeps the stated monotone hardness. This gives a fixed independent block product, allowing different induced graphs for different blocks. All-positive settings glue using the fixed symbol pins, local feasible coefficients and the source assignment. If any block fails, either the affine probe contradiction or the infeasible internal equations with forced odd marginal vectors give a covering table, regardless of other settings. On failure of a permission piece one may relax the other probes completely. The residual witnesses above hold for every completion.

Consider a reached step from $`x_i`$. Write $`H_i`$ for its value of $`|y|`$ and $`T_i`$ for its large rank. Deleting just the assigned probe while leaving $F,z$ high is a negative with label

```math
 b_i=B\lfloor(H_i-8)/w\rfloor+T_i=x_{i+1}+2.              \qquad (6)
```

This is the **true maximum**. Other negatives with $u=0$ are below this input. For $u=1$ infeasibility of $F$ needs at least eight missing permissions. Indeed a uniform internal symbol row uses any specified tuple with probability at most $`q^{-2}`$ since two cycle coordinates always remain, and seven exclusions cannot cover the rows. Hence $`|y|\le H_i-8`$ by the raw changes alone. The large rank cannot increase under deletion. This proves the other upper bound even if filtering empties the entire system.

The positive with $F,u$ high and $z=0$ has label $`x_{i+1}`$. Other positives with $z=0$ cannot exceed it. With $z=1$ a positive has $u=1$, and only trial permissions change inside the original small components. By [outside invariance](components.md#why-concentration-can-fail), $`T=T_i`$. All these labels belong to $`T_i+B\mathbb Z`$. Any such label strictly below $`b_i`$ is at most $`b_i-B\le x_{i+1}`$ since $`B\ge2`$ eventually. Prefer $F$ high and $z=0$ among the ties. This proves induction, the fixed-bin assertion and (3).

## What this excludes on the upper side

The same $`n_0+1`$ positives alone force $`2^k\ge n_0+1`$ for **any** implementation required to return complements of all surviving marked list memberships on the residual, or even the reversed comparisons of their total rank on this family. For comparable inputs with equal NOT-input word, all internal wires are nondecreasing from the smaller input to the larger by fixing the common NOT outputs. At every pin some required complement goes from zero to one under deletion, so equality of words across that step is impossible. The actual words decrease weakly by first difference, hence strictly at all steps. It suffices to require such a decreasing-in-input signal at each step, with a different wire allowed for each.

Thus materializing these signs or a decreasing unary readout costs $`\ell-O(1)`$ NOTs at **any** degree, even just on the positive residual. The counter's linear range has an actual linear chain behind it. This rules out an unbounded saving by compressing that interface while retaining its signals. A decision-only circuit could ignore the free edges. The probes and pins do not prove arbitrary implementations must materialize the signs or respond to the comparison (6).
