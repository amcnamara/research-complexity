# What survives an arbitrary order?

[REDESIGN](../../../../../../OBLIGATIONS.md) · Local estimates for the candidate lower bound

For integer $`t\ge2`$, put

```math
n=2^{4t},\quad h=2^n,\quad B=2^{n-t},\quad s=B-1.
```

On every pair of $n$-bit addresses $x,i$ and binary table $V$ with $h$ entries, compute $`[x=i]V_i`$. The input is fixed before independent public coins. Each seed specifies an acyclic binary branching program with one input wire per nonterminal gate and no other state. Each path reads every address wire once and at least $h-s$ table wires with no repeats. Orders can depend on replies. No layer or run restriction is imposed. Descriptions are free. Charge all gates including terminals in the worst seed. Require pointwise error at most $`1/n^2`$, with arbitrary seed support.

## First test on the earlier construction

The [parent scan](https://github.com/amcnamara/research-complexity/blob/9eab9d53cd3c8b62ac3d73db466125e209b26d73/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-errors/upper.md) samples an ordered set of $c$ positions. It partitions by the first all-zero chunk of $t$ sampled bits. It carries the parity of the sampled bits through rejected buckets, checks bucket and parity agreement, and compares all other positions exactly.

Allow **any law** on the ordered sets. Fix $x=0$ and the all-one table. For each seed, flipping any two of the last $c-t$ sampled positions to form $i$ preserves the first bucket and parity. The scan accepts. Averaging over the $`\binom n2`$ choices before drawing the seed, some fixed pair has error at least

```math
\frac{(c-t)(c-t-1)}{n(n-1)}\gt\frac{1}{n^2}
\qquad(c\ge t+2).
```

This only rules out that scan. The rest uses neither buckets nor a specific address test.

## One seed and one table

Assume $`t\ge32`$ and worst size below $th$, since the desired lower bound is immediate above this size. Put $`k=\lfloor t/2\rfloor`$, $`F=h/2^k`$ and $L=h+2n$. Write $`V^{(i)}`$ for the table with cell $i$ complemented. For an index $i$ consider the following tests of the **same** deterministic program.

* Require correctness on the diagonal $`(i,i)`$ at both $V$ and $`V^{(i)}`$.
* For each support $S$ of one or two positions, form all address pairs by starting at $`(i,i)`$ and at each position in $S$ complementing the first bit, the second bit or both. Call $S$ defective at $i$ if at least one of these pairs is answered incorrectly on either table.

Draw the seed and a uniform independent table. The expected number of indices failing the diagonal test is at most $`2h/n^2`$. The expected total number of defective supports, counting separately for each index, is at most

```math
\frac{2h}{n^2}\left(3n+9\binom n2\right)\le 9h.
```

This is a sum over fixed inputs. The supports need not be independent. By Markov's inequality the probabilities that there are more than $h/n$ diagonal failures, or more than $h/32$ indices with at least $4096$ defective supports, are at most $2/n$ and $`9\cdot32/4096`$, respectively.

We also need two simultaneous table estimates. Fix the seed and write $N$ for the number of reachable gates. At a gate $v$ take the union of all previous wires on paths to it. Call its table part $R(v)$ and its address part $A(v)$. By the [path rules](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/proof.md#ranks-with-gaps), every suffix avoids this union and every incoming history has exactly the same set $A(v)$ of prior address wires. Indeed histories prescribe replies to fresh wires, so any prefix and suffix there concatenate. A first repeat would violate the path rule, and no address wire can be skipped. Let $U(v)$ be the positions tested in at least one copy, $C(v)$ those tested in both. Diagonal arrival of any specified index at $v$ depends only on the table in $R(v)$, by preserving its prefix under changes elsewhere, in both directions.

For a fixed mask of table cells, propose a subset of it and a prediction on each selected cell using only the outside bits. With $r$ predictions and $e$ mistakes, conditionally on the outside,

```math
\mathbb E\,2^{r/4-e}=\left(2^{1/4}\frac34\right)^r\le1.
```

Thus $`r\gt4e+4b`$ has probability at most $`2^{-b}`$ for each proposal. We may select an actual proposal using the entire table after bounding every member of the menu. Masks can vary between proposals.

1. At $v$ with $`|C(v)|\ge t`$, select all diagonal arrivals whose indices are outside $R(v)$, using this complement as mask. Group by the index on positions outside $C(v)$. There are at most $B$ groups. For the fixed table all group members have the same continuation, since every remaining address wire has the same value. Propose every assignment of one answer per group, indexing groups by the possible remaining words. Use $`b=B+6n`$ for the at most $`2^B`$ proposals.
2. From each table gate $v$ follow table replies until reaching the next address gate or terminal $w$. For every possible such exit propose the diagonal arrivals at $v$ whose indices lie in the mask $`R(w)\setminus R(v)`$. Predict their outputs by continuing from $w$ on the diagonal address. These continuations avoid $R(w)$ and membership uses only $R(v)$. Use $b=6n$ for each exit. At the actual exit the predictions are the program outputs on these arrivals.

The failure probability for either estimate anywhere is at most $`(N+N^2)2^{-6n}\lt1/16`$. Together with the two Markov bounds this leaves a seed and table satisfying everything. Fix them. At most $h/n$ of the actual predictions in any list are wrong. In case 1 list all the selected arrivals, and at the other table gates list the arrivals from case 2 at the actual exit. At remaining gates list nothing. Denote these lists by $D(v)$. Uniformly,

```math
|D(v)|\le 4h/n+4B+24n\le F.
```

Here $`n^2\le h`$ and $`32B\le F`$. Call $G$ the indices passing both diagonal tests with fewer than $4096$ defective supports. Then $`|G|\ge15h/16`$. Every $`i\in G`$ queries cell $i$ on its diagonal path, since skipping the cell would preserve the answer on its flip. Call this query the pivot. Before it, $`i\notin R(v)`$. An arrival strictly before the pivot with $`i\notin D(v)`$ has fewer than $t$ completed positions and an address query at or after $v$ before the pivot. Indeed if the table run starting there contained the pivot then the actual exit mask would include $i$.

## Nearby changes restrict a prefix

At $v$ the diagonal words reaching it are determined by their restriction to $U(v)$. More precisely any such restriction that reaches $v$ does so for **every** completion. Until arrival no other positions are tested. Call a visiting restriction thin if fewer than $4096$ other visiting restrictions differ from it in one or two positions.

For $`i\in G`$ at $v$ before its pivot, its restriction is thin. Let another visiting restriction differ on $S$ of size one or two. Feed the other prefix to $v$, then the suffix for $i$. Use the same mixed address pair on $V$ and on $`V^{(i)}`$. Both prefixes to $v$ are unchanged by the flip. On each table, the continuation now gives the corresponding diagonal answer for $i$, so its output changes between tables. At every differing position at least one copy is supplied by the other prefix. Thus the mixed input is among the tests for $S$, and its required answer is independent of cell $i$. This also holds when both copies of every differing position were already read. Hence $S$ is defective. Distinct neighboring restrictions give distinct supports.

## A conditional packing estimate

Fix a complete diagonal prefix history to $u$, including the replies before that gate. For a uniformly random diagonal index $I$, conditional on this history the bits outside $U(u)$ are independent fair bits. Fix a reachable later gate $v$ with $`f=|U(v)\setminus U(u)|`$. Among the $`2^f`$ assignments to these new positions, consider those reaching $v$ with thin restriction. Membership is determined by the assignment and the fixed history. No bit first touched after $v$ needs to be exposed.

Around each such assignment take the set of words at distance at most one in the $f$ new bits. If several sets contain the same word, their centers differ pairwise in at most two positions. Each center is thin, so there are at most $4096$ of them. Counting incidences gives

```math
\Pr[I\text{ reaches }v\text{ with thin restriction}\mid\text{history to }u]
\le\frac{4096}{f+1}.
\qquad (1)
```

This uses only a prefix property. Conditioning on $`I\in G`$ or on the future query time in (1) could destroy the fair-bit law. The global argument must pay for choosing a pivot time separately.
