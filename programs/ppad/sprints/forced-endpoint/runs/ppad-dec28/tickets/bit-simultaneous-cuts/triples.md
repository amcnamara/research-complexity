# A three-literal test across the two maps

Use the [one-based print, layout and clock](lists.md). Write $`z_i`$ for any one of the $`2n`$ low data bits **from either map**. A control setting fixes every other pin and leaves this entire cube free. We will use only projections and, for every ordered triple of distinct data bits and every choice of their signs, the function

```math
A\land(\neg K\lor B). \qquad (7)
```

Here $A,K,B$ are the respective signed literals. At $`K=0`$ we see $A$ alone. At $`K=1`$ we see the conjunction. We can interchange $A$ and $B$ by changing controls alone. The switch $K$ itself may be a predecessor digit. Every answer is forced by the unique promise. These functions give [a bound without a placement hypothesis](projection.md).

## Two directions of the same guard

Use the first-failure construction of [the predecessor lists](lists.md#clock-and-colours), now with a list of three tests $A,K,B$ and colours zero, one, zero, one at times one through four. For a projection a single test and colours zero, one suffice. Use $`L=d+1`$ times for $d$ tests. The field key now includes the map, row and slot. Assign distinct interior blocks by field key in order, keeping fixed high prefixes, independent low digits and the two unused-field blocks as before. Use OR for every data row on each map.

For each offset of the block allocated to one field, let $j$ be the first test of that field failing at this offset. If there is none, both proposals at this position are constant zero. Otherwise program the following pair, where $w$ is the vertex bit there, $t$ denotes the clock, and primes denote the head. Missing high clock bits are zero. The low sentinel $`t_0`$ is one.

```math
\begin{aligned}
\text{field on }P\colon\quad & w'=t_j,     & w&=t'_{j+2},\\[0pt]
\text{field on }S\colon\quad & w'=t_{j-1}, & w&=t'_{j+1}.
\end{aligned}
```

On the candidate step from time $k$ to $`k+1`$, the input to the data row is $`[k\ge j]`$ in both cases. Indeed $P$ reads the head and $S$ reads the tail. The full profiles at vertex time $k$ are $`[k\ge j+1]`$ for the first type and $`[k\ge j]`$ for the second. Both profiles start at zero. For a given map and row, the output is the OR of the failures among its tests through time $k$, even if several tests refer to one field.

For each used **map and row** allocate its own guard $g$. For the data coordinate $v$, impose

```math
\begin{aligned}
P\text{ row tested}\colon\quad & g'=v\land\neg g, &g&=g',\\[0pt]
S\text{ row tested}\colon\quad & g'=g, &g&=v'\land\neg g'.
\end{aligned}
```

The first guard forces $`v=0`$ at the tail. The second forces $`v'=0`$ at the head. Each has just the zero solution when the respective test passes. Both can be present at a single row, with distinct guards. There is no use of either guard to compute the data proposal. Unused data fields read the zero blocks. All of these equations have at most two inputs, and even the name ordering and zero padding are unchanged. The guard and block counts fit the earlier reserve.

## Promise and replay

The clock forces the candidate step, then the control and block bits at both ends, then all data proposals, then the guards. The candidate exists precisely when the first $k$ literals passed, and in that case all data and guard bits at both ends are zero. Adjacent successful steps agree on every coordinate. At the zero vertex all predecessor outputs vanish, including the reverse guards. The first step always exists from zero and changes a clock bit. Thus the graph consists of the single path ending at the first failure, or at the last time if all pass, and isolated vertices. Its sole nonzero endpoint has exactly the colour in (7).

The crucial extra permission relative to the [switched conjunction](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/switched.md) is to choose **which operand is projected** at a killing value of the switch and to take that switch from either map. For fixed successor rows the tests involving only predecessor digits remain first-failure lists, consistent with the obstruction to XOR on separated predecessor rows.

[triples.py](triples.py) calls the encoder and step checker in [lists.py](lists.py). At width 104 with $`r=1`$, it checks all 336 ordered triples of the eight data pins, eight choices of signs and eight assignments on the triple, with sampled other digits. Of those 21,504 prints the four path lengths occur 10,752, 5,376, 2,688 and 2,688 times. It also checks 4,096 prints varying **all** eight digits for two arrangements using both maps at one row, including all sign choices. At width 175 with $`r=3`$ it checks 512 prints including three low bits of a common field. These use scaled block placements. The all-width claim uses the equations above.
