# If false positives are forbidden

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate converse · [Opposite error direction](upper.md)

**Control theorem.** Use the same read-once model with arbitrary $`n\ge1`$, $`h=2^n`$ and $`0\le s\lt h`$. Require acceptance probability zero whenever $`[x=i]V_i=0`$, and at least $2/3$ whenever $`[x=i]V_i=1`$. Put

```math
m=\left\lceil\log_2\frac{h}{s+1}\right\rceil,\qquad B=2^{n-m}.
```

The worst-seed size is $`\Theta((1+m)h)`$. In particular this is $`\Theta(ht)`$ at the assigned parameters, even allowing constant false-negative probability. The upper bound is the [exact sibling scan](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/upper.md#exact-construction). Here is the lower bound.

## What crossing histories actually proves

Every zero-input constraint holds simultaneously almost surely since the domain is finite. Call such a seed sound. Take a sound seed whose expected number of accepting diagonal indices on a fair table is at least $h/3$. This exists by averaging, since each diagonal bit is one with probability $1/2$ and accepted then with probability at least $2/3$. Denote its reachable gate count by $N$. Every accepting path must query its own target, since otherwise flipping that bit to zero leaves the path unchanged. Thus $`h\le3N`$. This handles $`m\lt32`$. For the rest take $`32\le m\le n`$ and $`N\lt nh`$, as larger programs already suffice.

At a gate $v$ let $R(v)$ be the union of prior table indices on all histories and let $U(v)$ be the address positions already tested in either copy. The actual set of prior address **wires** is common to the histories. Every suffix is compatible with every prefix at this gate and avoids the whole prior union by the path rules. All address wires must be tested, forcing common prior address wires. These are the [union ranks of the parent proof](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/proof.md#ranks-with-gaps).

Soundness alone does **not** force two accepting diagonals meeting before their requested cells to agree on $U(v)$. Compare the words in pairs, retaining just agreement. Scan the whole table, accepting on equality if every cell is one. This is sound. On the all-one table every diagonal shares the scan entrance. Such a seed can even occur with probability $1/n$ in a mixture with an exact program. With $n$ large this meets the assigned accuracy and still forbids false positives.

Fix a table. At $v$ consider all diagonal indices $j$ whose paths reach $v$ and with $`j\notin R(v)`$, whether or not they will query that bit. Group them by their restriction to the untouched positions outside $U(v)$. There are at most $`2^{n-\lvert U(v)\rvert}`$ groups. Membership is fixed by the table on $R(v)$, since a visiting prefix remains unchanged under any changes outside that set, in both directions.

**One acceptance forces all bits in its group to be one.** Let $i$ be accepted and $j$ be any member of that group. Follow the prefix for $j$, then the accepting suffix for $i$, on the same table. Use the indicated values on the two disjoint sets of address wires. Soundness implies the resulting addresses agree. At every touched position at least one copy supplies the bit of $j$. At every untouched position the bit of $i$ equals that of $j$. Hence the common word is $j$ and $V_j=1$. This also deals with half-read positions. We have only used the output on this one accepting suffix.

## One table with small simultaneous loads

For a fixed mask of table indices let a proposed set inside it depend only on the bits outside it. Under the fair table distribution the probability that the set has at least $a$ elements and every one of them is one is at most $`2^{-a}`$, by conditioning. A menu of $M$ such proposals costs a factor $M$ by a union bound, even if the choice depends on the whole table. Different proposals may have different masks.

1. At each gate with $`\lvert U(v)\rvert\ge m`$, the mask is the complement of $R(v)$. Take every possible union of the groups above. This gives at most $`2^B`$ proposals indexed by subsets of the possible untouched strings, including empty groups. The union of the groups containing an acceptance is all ones. Except with probability $`2^{-6n}`$ at this gate, **fewer than $B+6n$ fresh accepting indices** visit it.
2. For any table gate $v$, follow the table alone to the next address gate or terminal $w$. For a proposed $w$ take the mask $`R(w)\setminus R(v)`$. Propose every index in it whose diagonal reaches $v$ and whose continuation from $w$ accepts with that same diagonal address. The prefix test depends only on $R(v)$ and the continuation avoids $R(w)$. Thus the proposal depends only on the complement of its mask. At the actual exit, every proposed index is accepted and its table bit is one. Except with probability at most $`N2^{-6n}`$ at this gate, the **actual exit charges fewer than $6n$ indices**. An unreachable continuation from a proposed exit causes no issue because only the actual exit must be sound on these inputs.

Over all gates the failure probability is at most $`(N+N^2)2^{-6n}\le 2/h^2\lt 1/16`$. Since at most $h$ indices can be accepted, some table satisfies both bounds and has at least $h/4$ acceptances. Fix it. A bound averaged over all tables would not by itself justify a per-gate capacity on this table. The simultaneous estimate is the needed step.

## From the two loads to size

Write $L=h+2n$, $`k=\lfloor m/2\rfloor`$ and $`F=2^{n-k}`$. Rank a gate by the number of prior address wires plus $`\lvert R(v)\rvert`$. Put terminals at rank $L$ and give them the full table set. This harmless enlargement preserves the two mask arguments. Ranks increase strictly and each path misses at most $s$ ranks in $`[0,L]`$. Between available ranks $a$ and $b$ table unions increase by at most $b-a$. This also holds up to a terminal since at most $L-a$ wires lie outside the earlier union. Extend past $L$ by a fixed terminal.

An accepted index has a pivot at the rank $p$ of its target query, outside the prior union up to and including that gate, and inside thereafter. Call it early if $`p\lt F`$ or some address gate has rank in $`[p-F,p)`$. Write $G$ for the early acceptances and $J$ for the others. The parameters satisfy

```math
32s\le F,\qquad n^2\le F,\qquad B+6n\le F,\qquad L+1\le 2N.
```

Indeed $`s\lt2B`$, $`F/B=2^{m-k}\ge2^{16}`$ and $`2^{\lfloor n/2\rfloor}\ge n^2`$ for $`n\ge32`$ by the two base cases and doubling every two steps. For the last bound count visited ranks.

**Early acceptances.** Apply the [sparse trace lemma](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/SparseTrace.lean) (`PartialRead.SparseTrace.volume`) with the indices in $G$, parameter zero for the extra delay exponent and the ranks just defined. This use needs no correctness assumption after the capacities are supplied. Here are the remaining inputs.

* At a gate with at least $m$ positions touched, list the fresh accepted arrivals for direct charging. The first simultaneous bound limits this list to $F$. Else use the empty list.
* On each path allow the first $2m$ address queries as possible spoilers. At a rank $a$ with $`a+F\le p`$, earliness gives an address at or after $a$ before $p$. The delay to the next address, zero at an address gate, depends only on the gate and the fixed table. Unless charged directly, fewer than $m$ positions have been touched, so that next address is among the first $2m$.
* The lemma's other hypotheses follow from the pivot, the bound on missing ranks, monotonicity and the common start and extended endpoint. In particular $`6\le n-k`$ and $`2^n\le L`$.

Consequently $`m\lvert G\rvert\le560N`$. The parent's [comparison argument](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/proof.md) uses exactness only to obtain its direct lists. Here the lists cover **accepted** arrivals on the chosen table.

**Late acceptances.** For each such pivot the preceding $F$ ranks contain no address gate. At least $F-s$ are visited, at distinct table gates. At each such $v$, the table-only run through the pivot exits at a $w$ whose union contains the target, whereas $R(v)$ excludes it. The second simultaneous bound therefore counts this index at $v$. Summing,

```math
(F-s)\lvert J\rvert\le 6nN,\qquad
m\lvert J\rvert\le12N
```

since $`mn\le F`$ and $`F-s\ge F/2`$. Together the estimates give $`mh\le4(560+12)N=2288N`$. With the linear bound we obtain $`(1+m)h\le2291N`$ in all cases. The argument requires soundness on **every** zero input for the fixed seed. The small error guarantee of the [line construction](upper.md) cannot supply it.
