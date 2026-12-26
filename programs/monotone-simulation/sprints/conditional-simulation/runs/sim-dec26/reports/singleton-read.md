# A single inverse sort for all singleton weights

**Supervisor candidate for [partition and reuse](../../../../../OBLIGATIONS.md).** In [BAND's tiling, (11)–(15)](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/tiling.md) the final run count can be retained while charging just one source evaluation per search level and one extra evaluation for all singleton alternatives together. This changes the sufficient polynomial degree. It leaves the run count question in [hour three](2026-12-26-125218-hour-03.md) open.

## Statement

Use exact nonuniform DAGs, binary AND and OR and unary NOT each charged once including input negations, free constants, wires and fan-out, arbitrary depth. Fix one $`n`$-input source of size $`s`$ with $`q`$ NOTs in a fixed topological order. Partition the weights on $`N\le n`$ data bits into consecutive nonempty blocks. Allow constant lower zero and upper one tails. On each other block, plugging the data into the source gives the target on that block, with arbitrary behavior elsewhere. The substitution has fixed data wires and constants, except for a fixed number of ordered lists of pins. In each list a prefix is set high and the rest low, with a different fixed prefix length allowed per block. There is no monotonicity requirement on the sequence of lengths.

Keep the lexicographically ordered distinct attained pairs of incoming NOT word and answer in each signed block. Any one-weight block may instead be designated a **singleton**. For such a block keep just its distinct attained answers, zero before one. Concatenate the block lists in weight order, including one row per nonempty constant tail. Let $`K`$ be one plus the number of adjacent falls from one to zero, $`p=\lceil\log_2 K\rceil`$. Then the target has an exact circuit with at most $`p`$ NOTs and size

```math
O\left((p+1)(s+n+1)+K(q+1)+N\log^2(N+2)\right). \qquad (1)
```

The input is a supplied representation. No assumption of an efficient procedure to identify the attained rows is needed. A polynomial ordinary K3 bound alone does not supply a useful $`K`$.

## Gate construction

Number the rows by their cumulative fall count $`r`$ starting at zero. Twice this count plus the answer is nondecreasing. Use the [reviewed binary readout](../tickets/sim-check-runs/review.md) with $`2^p`$ leaves, padding to the right. Each internal query asks whether $`r`$ reaches a fixed positive midpoint. Each leaf asks the odd query at its index. These queries are suffixes, including possibly empty ones. At each depth the flags indicate a single node. Its reply and one NOT split the flags at all internal nodes at that depth. The final odd reply gives the answer. For $`p=0`$ only this last reply is needed.

Sort the data once in descending order with a bitonic network padded by zeros as in the [reviewed sorting argument](../tickets/sim-check-splice/review.md). Keep every operand and the sorted bits $`W_j=[|x|\ge j]`$ with $`W_0=1`$ and $`W_{N+1}=0`$. For a query starting in a block $`[a,b]`$ use

```math
W_{b+1}\lor(W_a\land H),
```

where $`H`$ tests the appropriate local suffix. This makes the query independent of all off-block responses. An empty suffix returns zero. Constant tails need only a threshold or a constant.

**Control cost.** Hardwire the first row of each requested suffix. At a depth with $`t`$ nodes, OR the corresponding flags by block endpoint, by prefix length in each list and by query type. Each grouping uses at most $`t`$ gates. To feed each variable pin in position $`j`$, take a backward cumulative OR of length flags from $`j`$ up. For the opposite rail take the forward cumulative OR below $`j`$. These arrays cost $`O(n+t)`$ with the fixed number of lists. A selected weight threshold is the OR of each endpoint flag AND its threshold, also within this bound. All calculations are positive in the flags and data. Invalid or inactive types are masked off by the type flags.

**Signed requests.** OR the flags requiring a zero in each address bit, including the last answer bit. This costs $`O(t(q+1))`$. On the selected signed request replace every NOT output by its address complement. Start with the frozen answer OR the last complement. In reverse order take majority with the frozen incoming wire and the address complement at each NOT. The first disagreement with an incoming bit forces the proper comparison. On earlier agreements the majority transmits it. Without disagreement the frozen answer is correct. This uses one source copy and $`O(q+1)`$ further gates per depth, even when many distinct restrictions occur there.

**Singleton requests.** Every nonempty internal query begins at a zero just after a fall. Inside a designated singleton such a zero is necessarily its first row. The query then needs just $`W_a`$. Thus no internal level needs the singleton answer. At the last level only, for the selected singleton of weight $`y`$ give sorted position $`j`$ the proposed complement $`[y\lt j]`$ by a forward cumulative OR of the selected weight flags. This costs $`O(N+t)`$ and is truthful when $`|x|=y`$. Padded zeros have known complements.

Walk the saved comparators backwards. For operands $`a',b'`$ recover

```math
\neg a'=\neg(a'\lor b')\lor\big(b'\land\neg(a'\land b')\big)
```

and symmetrically for $`b'`$. This costs a constant number of positive gates per comparator using the two supplied output complements. Feed these data rails and both pin rails to one extra evaluation of the source. Compute each binary gate in both polarities and exchange rails at NOTs. This costs at most $`2s`$ and returns the required local answer on the selected weight. For a suffix beginning at a one this is exactly $`H`$, and for a first zero use constant one. Clipping removes any dependence on the proposed complements on the wrong weight.

The two sort traversals together cost $`O(N\log^2(N+2))`$. Summing $`t`$ over the levels gives $`2^{p+1}-1\lt4K`$, including the leaf requests. This proves (1). In particular the count of incoming bits is still charged for every selected address.

## Consequence and limits

In [the nested native placement (7)](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/native.md), fix the same panels, selectors and host even for blocks needing fewer tests. The data wires are fixed. Every flag edge is zero in the actual restriction. Changing which flags could have been varied in the proof changes no wire there. Order the adjustable exterior edges once and take exactly the required prefix. The enclosing K3 filling remains fixed. In the direct original placement with fixed opposite branches and varying ignored weight, a prefix of the ignored bits serves instead.

Take $`N=\Theta(n)`$, $`K\le N`$ as in the optimized tiling, $`s\le n^B`$ for fixed $`B\ge1`$ and $`q=O(\log n)`$. Formula (1) gives size $`O(s\log n+n\log^2 n)`$, hence $`N^{B+o(1)}`$ even with singleton replacements. This retains the same integer NOT budget. With unrestricted $`q`$ keep the $`Kq`$ term. Arbitrarily changing data placements would require an additional routing argument. An improvement to the NOT budget still needs a bound on the occupied runs of the signed source.

[Finite control](singleton_read.py) exercises 2,044 exact-slice readouts and 18,432 off-slice readouts through ten bits, with varying pin prefixes. In 2,883 finite lists, all 930 falls entering a designated singleton selected its first row. These checks concern the new control rules. Comparator reversal and the selected suffix probe are existing ingredients. The joint gate bound and its application are hand arguments pending independent review. Priority is open.
