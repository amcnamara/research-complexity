# What the second row costs

Candidate for `reuse`. A common report must determine the table on a union in each supplier cell. Different cells can force **one further bit** even when their entire families of unions agree with those of a cheaper partition. The example below proves the optimum after changing partitions too.

## Fixed messages and the right union

Use the [table model](https://github.com/amcnamara/research-complexity/blob/669d03fcec2f568e6c873125e56768f20ea0e2e6/programs/structural-barriers/BASELINE.md) with arbitrary positive $t,h,b$. A supplier partitions $`[h]^t`$ into at most $`2^p`$ nonempty cells before knowing the addresses. The observer knows only the cell $F$, ordered row pair $`(u,v)`$ and arbitrary table $`V\in(\{0,1\}^b)^h`$. The reader knows the pair and $`(x_u,x_v)`$ for the actual supplier word $`x\in F`$, receives only the observer's report, then selects either position and any bit of its table entry. All maps are public, deterministic and exact. Local work is free. Costs are maximum fixed binary lengths. The table is shared by both demands and can vary independently of the word.

For a fixed partition $`\mathcal P`$ put

```math
T_{F,uv}=\{(x_u,x_v):x\in F\},\quad
S_{F,u}=\{x_u:x\in F\},\quad
U_{F,uv}=S_{F,u}\cup S_{F,v},\quad
D=\max_{F,u,v}|U_{F,uv}|.
```

Let $`q_1,q_2`$ denote the smallest lengths at this partition with one row and all ordered pairs respectively. A fixed cell and pair force at least $`b|U_{F,uv}|`$ bits. Indeed, choose one table per assignment on the union. For any two distinct assignments pick a differing bit and **one** supplier word putting its index in either requested position. The same reader input distinguishes the two tables. There is no need for a word realizing a prescribed combination of two projected values. With the cell given to the reader the sorted list attains this length. Locally the additional information beyond the first projection is exactly $`b|S_{F,v}\setminus S_{F,u}|`$ bits. Taking maxima and subtracting need not commute.

For a reader without the cell, each report defines a pair of answer words for **each possible observed pair** of indices. Fix $`(u,v)`$. For each $F$ and assignment on $`U_{F,uv}`$, prescribe the two answers at all points of $`T_{F,uv}`$. The fewest reports equal the fewest total answer maps extending all these partial maps, in the sense that each partial map has at least one extension in the list. Equivalently, color the partial maps with conflicts at common arguments. Consistency within a color allows pointwise extension. Take the maximum list size over address pairs, pad and reuse row numbers since the reader knows the addresses. Take the ceiling of the binary logarithm **after** this maximum. A decoder forced to use one answer per index irrespective of its partner may miss a saving.

For every partition,

```math
bD\le q_2\le\min\left\{bh,\,2q_1,\,bD+p,\,
 bD+\left\lceil\log_2\left(1+h\ln(1+2^b)\right)\right\rceil\right\}.
```

Send the table, concatenate two one-row codes, or forward the cell and its sorted union values. For the last bound put $`c=\lceil\log_2(1+h\ln(1+2^b))\rceil`$. Draw $`2^{bD+c}`$ independent uniform tables. A fixed assignment on at most $D$ coordinates is missed with probability at most $`\exp(-2^c)`$. There are at most $`(1+2^b)^h`$ partial assignments including smaller sets. Some public list therefore covers all of them. Send the number of a table agreeing on the union and look up the selected index. This proof of existence uses no runtime coins. It bounds the loss from insisting on a single value per index even for correlated cells.

## Equal, disjoint and overlapping indices

* Restricting to equal rows gives precisely $`q_1`$. In the full model, adding these pairs to the distinct ones cannot lower the cost. At $p=0$ on the full domain, all projections are the whole alphabet, so $`q_1=q_2=bh`$ even for distinct addresses.
* For an exactly disjoint control, split an even number of rows equally between two disjoint public alphabets of size $m$ in the same table. Use their full product as supplier domain. Allow every cross pair. At $`p=rt`$ for an integer $`r\ge0`$ with $`\ell=m/2^r`$ integral, the **optimized** costs are $`b\ell`$ for one arbitrary row and $`2b\ell`$ for a cross pair. A largest cell has size at least $`\ell^t`$, bounded above by the product of its projection sizes. The two group maxima have product at least $`\ell^2`$, hence sum at least $`2\ell`$. Take their rows and use disjointness. Send each coordinate's block using $r$ bits, then one or two lists in address order. The reader knows the offsets. This domain restriction is explicit. Full-alphabet diagonal words prohibit disjointness in every cell.
* Overlap saves one copy of each common index in the local converse. The following example tests exactly what can survive a decoder shared across cells.

## Identical union families, different optima at a fixed partition

Use $`t=h=6`$, $b=1$, $p=15$. For this example number rows from one and indices from zero. Split the indices into sides $`\{0,1\}`$ and $`\{2,3,4,5\}`$. Initially fix all coordinates except the third and group that coordinate by $`\{0\},\{1,2\},\{3,4\},\{5\}`$.

Choose one distinct suffix $`(x_3,x_4,x_5,x_6)`$ starting with zero for each ordered triple $`(i,j,k)`$ with $j,k$ distinct on the side opposite $i$. There are $`2\cdot4\cdot3+4\cdot2\cdot1=32`$ triples and $`6^3`$ available suffixes. For each chosen suffix merge just three singleton cells, as specified by their first two indices.

| Partition | Three realized pairs | Missing pair in the product |
|---|---|---|
| Free | $`(i,i),(i,k),(j,k)`$ | $`(j,i)`$ |
| Tied | $`(i,i),(i,k),(j,i)`$ | $`(j,k)`$ |

Each partition uses $`4\cdot6^5-64=31040`$ cells. All special cells have first two projections $`\{i,j\},\{i,k\}`$. Even as sets of unions over cells, **for every address pair** the two families are identical. For the first two rows, unmarked suffixes already give every singleton pair of values. For one of those rows together with a later row, at each marked suffix every first or second value still occurs in an unmerged singleton since only three of 36 pairs were removed. Later rows retain the suffix. Thus $D=3$ in both. Both have $`q_1=2`$ by the projection bound and a two-slot code. Use the side of the value for each of rows one and two, its group offset for row three and the first slot for other rows.

**Three bits suffice for Free.** For rows one and two use three slots. Equal indices both read slot zero. Different sides read slots zero and two respectively. Distinct indices on the same side read slots one and two. Every special cell can send $`(V_i,V_j,V_k)`$. For a singleton pair fill just the required slots. Reverse the two outputs for reversed addresses.

**Four bits suffice for Tied.** For rows one and two send the side of $i$ and the same three values. Those on the indicated side read slot zero, otherwise the first reads slot one and the second reads slot two. For a singleton pair, indicate the side of its first index unless the indices are distinct on the same side, in which case indicate the opposite side. No table value needs to be transmitted twice.

For both partitions the other address pairs need at most three bits. For repeated addresses use the one-row code. With two distinct rows other than the special pair, a fixed position in the cell is identifiable by the reader. In increasing row order use the later position as fixed except when that row is three and its value is nonzero, in which case the earlier position is fixed. Send the fixed value and use the other two slots as in the one-row code for the remaining position. At coincident indices use the fixed value for both and omit the duplicate. Pad unused slots.

**Why three fail for Tied.** Suppose rows one and two admit eight reports. Each marked cell needs all eight to cover its three independent bits. Every report therefore agrees with some assignment for *every* marked cell. For each report let $`d_i`$ be the answer at $`(i,i)`$, necessarily the same for either position. At each opposite-side pair $`(i,k)`$ the first answer is $`d_i`$ by a cell centered at $i$, and the second is $`d_k`$ by one centered at $k$. Each side has enough neighbors to choose the other leaf. Hence the eight vectors $d$ realize all eight patterns on every star triple. Fix $i=0$ and condition on $`d_0=0`$, leaving exactly four rows. Every two columns among the four opposite leaves must exhibit all four binary patterns. Each column is balanced and no two coincide up to complementation. There are only $`\binom42/2=3`$ types. This proves $`q_2=4`$. The additional bit in the construction specifies how to read the shared value.

**After optimization.** At this same budget any partition with $D\le2$ must place each word using at least three symbols in a singleton. If a row projection had two elements, every other projection in that cell would lie inside it. But $`6^6-6-15(2^6-2)=45720\gt2^{15}`$ such words exist. Thus the minimum two-row cost is three by Free. The minimum one-row cost is two since a one-bit report forces all projections to be singletons. The optimized marginal is **one bit**, whereas Tied pays two. This example isolates a loss at a fixed partition and shows its removal at the stated budget.

## Checks and overlap

Run `python3 -B pairs.py` in this directory. It enumerates all words in each partition, compares the union families, checks slot assignments for all 688 distinct local supports per partition in canonical row order and also tests reversal. It checks the incidence and column count used for saturation. The proof of necessity is the argument above.

The fixed one-row array and four-column obstruction are already in [the local control](https://github.com/amcnamara/research-complexity/blob/669d03fcec2f568e6c873125e56768f20ea0e2e6/programs/structural-barriers/TRANSFER.md#one-codebook-for-all-first-messages). The conflict rule is standard [zero-error coloring](https://doi.org/10.1109/TIT.1976.1055607). For functions see [Meng and Ramamoorthy, v4, 19 March 2025, p. 5, Definitions 3–4](https://arxiv.org/pdf/2402.01549v4#page=5), specifically the single-instance classical convention. Use a distribution with full support on legal inputs and round their log count up to whole bits. This applies **after** selecting the supplier partition. [Moura, Raaphorst and Stevens, v2, 31 March 2019, Definition 1.1 and Theorem 1.3](https://arxiv.org/pdf/1901.05386v2#page=2) cover all assignments on prescribed edges. Such an array on the unions suffices here. Free shows why it can overcharge when the reader sees both indices. The contribution proposed for review is the matched pair with differing joint supports and the cost after redesign. Priority is open.
