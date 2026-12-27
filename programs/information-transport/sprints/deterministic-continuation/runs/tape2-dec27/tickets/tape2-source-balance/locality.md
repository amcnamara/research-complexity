# Tuning the number of tiles per independent change

The [three readers](balance.md#which-transfer-is-tested) admit a stronger quantitative calibration. At the requested time a number of tiles **linear in the input address length** can be necessary per factor. This matches, in a locality bound, the whole growth of the earlier duplicated charge, including the interpolation between the two time scales. This file uses its own row length. The earlier construction with a fixed $s$ as a function of $q$ remains useful when the target rate is arbitrary and unavailable to the readers.

## Cost with an adjustable row length

Keep $Q,D,a,U,q$ from [the setup](balance.md#setup). Use a power of two $`1\le s\le q`$ and integers $`4\le g\le q`$, $`1\le p\le q`$. Redefine

```math
H=Qs,\quad K=U/H=Q/(as),\quad J=\lceil H/q\rceil,\quad
m=pJ\lceil q/\lfloor q/4\rfloor\rceil .
```

The quantities are computed in the prefix. Use the same storage fallback at small or disabled lengths. For large lengths $K$ is an integer power of two with $`q\lt K\lt Q`$, the number of slabs is divisible by $K$ and $`mR=o(U)`$, uniformly over these bounds. The $K$ rows per data slab are checked in $J$ slots of $`O(Kq)`$ cells each. Their total length is $`O(JKq)=O(U)`$, since $`Kq\gg pR+\mathrm{poly}(n)`$ and $`H\gg q`$. This recomputation is needed because $J$ can now be much smaller than $K$.

* The separator spends $`O(BD/H)=O(BQ/s)`$ steps. The checkers' $K$ data sweeps and returns per checked slab cost $`O(BK)`$ in total.
* Over at most $B/U$ pairs each checker makes $`m=O(pQs/q)`$ trips per pair costing $`O((g+1)D)`$ each. Its terminal reporting cost of $`O((g+1)DpJq)`$ is $`o(BQ/q)`$, since $`D\,\mathrm{poly}(n)=o(B)`$. Slab changes, including travel past gaps, are included.
* Prefix preparation including all smaller batches costs $`O_\mu(B\,\mathrm{poly}(n))=o(BQ/q)`$ for the schedules used below. Full-domain exact fallback at the marker is unchanged and charged separately.

Thus each actual read from the cut uses at most

```math
A_\mu BQ\left(\frac1s+\frac{(g+1)ps}{q}\right) \qquad (7)
```

steps for a constant independent of the parameter values. The separator's cost and the two costs within a checker are from separate real executions. The large movement terms in the checkers are attained by the row sweeps and by the gap traversals respectively. All the [locality implications](balance.md#two-conclusions) are unchanged, since a row still belongs to one of $K$ zones of width $D$ per group and the gap still has $gD$ cells.

## Proportional to the duplicated charge

First let $t=Q$. More generally let $t$ be an integer with

```math
1\le t\le Q,\qquad t\sqrt q/Q\longrightarrow\infty ,
```

computable at a predicted length in polynomial time in $n$. Only the generalized version uses this computability assumption. Use the following fixed schedule at even exponents.

```math
c=2^{2+\nu_2(n/2)},\qquad g=c,\qquad
s=2^{\lceil\log_2(cQ/t)\rceil},\qquad
p=\lfloor q/(c s^2)\rfloor .
```

Use integer comparisons to compute $s$. Disable if outside the size bounds. Each fixed power of two $`c\ge4`$ occurs on a progression and eventually gives valid parameters there. Since $`cQ/t\le s\lt 2cQ/t`$, (7) is at most $`3A_\mu Bt/c`$. Once the three fixed readers are in the list, specify **any** positive move budget coefficients and **any** fixed tile width bound $wD$. Take a sufficiently large fixed $c$ to fit strictly inside all budgets and have $`c\ge w+2`$. On this progression every passing nonconstant factor needs strictly more than

```math
\frac{\lfloor q/(c s^2)\rfloor}{\lceil w\rceil+2}
=\Theta_{\mu,c,w}(nt^2/Q^2)
\qquad (8)
```

separator tiles. The ratio on the right is the growth factor in [the old duplicated reading charge divided by the input volume](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md#duplicating-a-record-has-a-price). For $t=Q$, $s=c$ and the numerator is $`\lfloor q/c^3\rfloor`$. The assertion applies even if every list index has its own arbitrarily small fixed coefficient. The readers do not receive those coefficients.

For a **vanishing** fraction on every large even exponent at $t=Q$, instead let $`s=g=2^{\lfloor\log_2\log_2 q\rfloor}`$ and $`p=\lfloor q/s^3\rfloor`$. Equation (7) is $`O_\mu(BQ/\log q)`$. A passing nonconstant factor then needs $`\Omega_{\mu,w}(n/\log^3 n)`$ tiles. Taking slower unbounded powers of two in place of $s=g$ works with the corresponding cubic loss provided $`s^3=o(q)`$ and the schedule remains computable within the preparation allowance.

## A converse for the read test on these readers

There is a reason to keep the qualification about separately realizable changes. For these same constructions with $p$ checks, **twice** that many separator tiles per factor suffice to produce many close genuine NOs passing the indicated read test. Here the verifier of the transfer can choose aligned width-$`D`$ grids. The following construction works for any planted reference, with no donor constraint, and uses no marker work.

In a group of $K$ consecutive slabs take its first slab, which has even index. It is a data slab of the even checker. Choose $2p$ rows strictly in its latter half, away from the ends, and a common full column strictly inside each row. Alter just this one field symbol in each chosen row. The map from the $2p$ differences to the $p$ changes in (1) has rank $p$, because any $p$ of its columns form an invertible matrix. Its kernel supplies $`Q^p=2^{pq}`$ possibilities including no change. Every possibility preserves all checks. Each factor thus has at most $2p$ changed rows, in at most $2p$ separator zones of the aligned group. Every nontrivial possibility changes at least $p+1$ rows.

For the odd checker this slab is either initially copied or follows an unchanged data slab. All its messaging windows finish in the first half since $`mR=o(U)`$. Their values and their input are unchanged. For the even checker all data advances are taken at fixed positions, and the messages retain exactly the same values and following-slab inputs. No final unpaired data slab is modified. The separator reads with a fixed schedule. Consequently all input advances retain their work locations in all three readers and all gap lists agree.

One can also keep all read crossing states, exposed symbols and moves on the aligned grids for this example. The following implementation choices can be made when fixing the readers, within (7).

* Align zone starts at multiples of $D$. In a separator zone simply copy into the selected slot and clear any temporary letter before leaving the zone. The modified column lies in its interior. No modified letter is held over the boundary.
* Give a checked near array one aligned tile. For example use slots of $`4Kq`$ cells each with scratch tracks, so $`4JKq\le 8U\lt D`$ eventually. Use the rest for marks and buffers. All sweeps over these data are internal to that tile. The trips retrieve unchanged sums, ignoring the raw bits, and leave in fixed states. At arrival to start the data, and at the departure after the last row, the exposed letters are unchanged.
* Copy the unused part of a following slab in its own aligned tile. The same provision works for the initial copy. Retain the data and use no read transitions depending on previous raw letters after leaving these tiles. The changes are strictly internal. Allow $`O(D)`$ padding and positioning per pair. This is covered by (7).

This preserves the read records through arrival at the marker, by actual trajectories. Now take

```math
M=\lceil16Z/(pq)\rceil
```

different groups. There are enough since $`B/(UK)\gg Z`$ by the exponent restriction. Their changed zones are disjoint and they use separate checked and copy tiles respectively. Each factor can vary by itself. The product gives at least $`2^{16Z}`$ distinct words within $`2pqM\le32Z+2pq\le33Z`$ bits. The catalogue leaves at least $`2^{16Z}-2^{8Z}`$ genuine NOs.

## Planted donors for individual tiles

The preceding dimension count does not require donors. One can also arrange **one planted donor per affected tile** with the same order of locality. For this version allow $3p$ separator tiles per factor. Use only interior groups, and the aligned implementations above. Put each unused-tail copy tile after the far sites, advancing through that tile once and then on to the next pair. A near array is entered from the preceding pair in a fixed state, handles its slab and the message trips, then is left forever. No later pair reads those cells during the read. During the one pass from the near array past the far sites to begin a copy, no advance occurs. State at each new stage is reset by the finite control to the prescribed start state, with no change to the tape or cursor except by the counted operations. In the separator make at most one right pass and one return pass per slab through each zone, with fixed turns. Copy letters on their storage cells without retaining them in control. These details ensure that earlier data elsewhere cannot affect a later region's initial read state or its preinstalled marks.

Take $3p$ different interior rows of the proposed slab as above. In **each such row separately**, protect the following side positions.

1. Protect all other positions of the two slabs consisting of this slab and its successor, and of the separator zone for this row. The latter inputs are $K$ whole length-$`H`$ rows, one per slab in its group. Mark a position of the chosen row as usable here only if its coordinate occurs just once in this union of complete chunks. This rules out at most $`3dH/a`$ positions by the chunk root bound, including all repeated coordinates within the chosen row.
2. Further remove coordinates seen at entry and exit ports of this separator zone. Include exposures on return passes and endpoint landings. There are at most $`4K+8`$ such letters. For the even checker's near array all held letters during message trips are within the protected pair, with at most a constant number of endpoint exposures outside. The data sweeps are internal. For the odd checker's copy tile there are only the entry and exit letters. Protect all these endpoint letters too. Exposures in messaging windows are in the following slab, disjoint from the chosen private bits.

For clarity, an occurrence at the chosen position itself is allowed in part 1. It is disallowed for the separately protected boundary letters in part 2. Each such letter removes at most one private bit. Since $`K/H=1/(as^2)`$, at least $`7H/8`$ usable bits per row remain eventually. There are no collisions between the usable bits of different selected rows because they belong to the same data slab.

Drop the first and last two columns and any padded column, losing $O(q)$ bits per row. Average over the remaining full columns. There is a common column with at least $`5pq/2`$ usable positions over these $3p$ rows. Allow changes only at those positions. Over the binary field the $p$ checks in that column are at most $pq$ linear constraints. At least $`\lceil3pq/2\rceil`$ dimensions remain. As before, all choices preserve the actual read records.

To supply the changed **even near tile**, flip the seed coordinates of all changed positions of this factor. Within the two protected slabs the only differences are the desired ones. All its trips and port symbols match because the checks and windows match. To supply the **odd copy tile**, the same seed suffices. Its earlier pair may have emitted different values in another region, yet all the windows have fixed end cursors, the start of the copy is fixed, and this region has no earlier visits dependent on those values. For each **separator tile** separately flip only the coordinates of the desired changes in its row. All other inputs of the zone and the exposed letters at its crossings agree. In every case the donor is an actual planted draw and the preparation on $F$ is common. Other tiles use the reference. Unchanged visits and the trajectories from these donors therefore give the same read with the indicated mixed input. No common seed across the different separator tiles is needed.

Use $`\lceil16Z/\lceil3pq/2\rceil\rceil`$ groups. The log product is at least $16Z$ and at most $`32Z+3pq\le33Z`$ positions are mutable. This gives the same count of genuine NOs as before, with individual planted donors.

Both converses end on marker arrival. They do not preserve the subsequent records at a larger move horizon. They locate the order of the tile requirement for the **read test on this family** and demonstrate why even a linear locality obstruction would fail to settle arbitrary common NO selection.
