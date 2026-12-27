# Finishing the table from the selected cell outward

[REDESIGN](../../../../../../OBLIGATIONS.md) · Exact construction · [Executable gates](scan.py)

For $`n\ge2`$, put $`h=2^n`$, $L=h+2n$. On every pair of $n$-bit addresses $x,i$ and every binary table $V$ indexed from zero, the following deterministic program computes $`[x=i]V_i`$. It visits exactly $L$ query gates, uses **one** maximal table run, has width at most $2n+8$ including terminals and fits in layers $`0,\ldots,2L`$. This also gives success one for public coins. In particular the width is $`o(n^2/\log_2 n)`$.

## A gate for each step

First use logical ranks, with rank $r$ meaning $r$ completed reads. Query the bits of $i$ and $x$ in pairs from most to least significant, the bit of $i$ first. Retain the prefix of $i$ and the agreement flag for completed pairs. At the second gate of a pair the new bit is the low bit of the retained prefix. A mismatch clears the flag permanently. It never changes the order. Use at most

```math
\sum_{k=0}^{n-1} (2\cdot 2^k+2\cdot 2^{k+1})=6(h-1)
```

address gates in all, including the two possible flag values. Next query $`V_i`$ at one of at most $2h$ gates. Replace the flag by its conjunction with the reply, the final answer.

At this point exactly the aligned singleton containing $i$ has been read in the table. For each $`b=1,2,4,\ldots,h/2`$ do the following. Enter with exactly the aligned block of $b$ cells containing $i$ read. Retain its number $`j=\lfloor i/b\rfloor`$ and the answer. Query the sibling block in increasing order, ignoring its replies. For $`0\le u\lt b`$ the gate at rank $2n+b+u$ queries

```math
V_{(j\mathbin{\mathrm{xor}}1)b+u}.
```

After the last sibling cell, replace $j$ by $`\lfloor j/2\rfloor`$. Both children have now been read completely, so the invariant holds at $2b$. This justifies the merge even when different prefixes visited the cells in different orders. The final rank $L$ has two terminals. The rank and the gate determine every instruction, including $b,u$ and whether to merge.

Each scale costs at most $`b\cdot 2(h/b)=2h`$ gates. The total including terminals satisfies

```math
N\le 6(h-1)+2h+2nh+2=(2n+8)h-4.
\qquad (1)
```

For comparison, querying $`V_{i\mathbin{\mathrm{xor}}z}`$ at every table offset $z$ without forgetting low bits gives $h$ distinct wires at every offset. The change to increasing sibling order permits those bits to be dropped. With $i=0,1$ the first two cells are visited in opposite orders. Both paths can next query cell two, whereas the unmodified order would next query cells two and three respectively.

## Relabeling within the global budget

For a rank of $`m_r\ge1`$ gates use $`\lceil m_r/W\rceil`$ consecutive physical layers of at most $W$ gates each. Concatenate these ranges in rank order starting at zero. This is the batching step of [Brent's Lemma 2](https://maths-people.anu.edu.au/~brent/pub/pub022.html). For each gate, give both edges their actual destination layer and position. All edges advance strictly and the unique initial gate is still in layer zero. No physical step is needed to decode a rank. With $W=2n+8$ the number of layers used is

```math
\sum_{r=0}^L \left\lceil\frac{m_r}{W}\right\rceil
\le L+1+\frac{N-(L+1)}W
\le L+1+h\le 2L+1 .
\qquad (2)
```

Unused layers can stay empty. Every path uses $L$ transitions including the one into a terminal. The sum of all jump lengths less one per transition is exactly its terminal layer minus $L$, at most $L$. The width includes all control. This construction uses no hidden cursor or register and never skips a wire.

The [consecutive-layer check](https://github.com/amcnamara/research-complexity/blob/c78750e20b98cafbc615e085b11dcb850a6199c5/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-intervals/review.md) counts simultaneous subtrees. A subtree with a future gate need occupy no position on some intervening physical layers here. Requiring a common remaining set at each merge still allows all the sibling merges above. Hence it cannot force the total gate count that would be needed to recover the old width by averaging over the allowed layers.

## Finite tests

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/scan.py` from the root. The script builds reachable rows, propagates sets of read wires along both edges of every query, then runs only the compiled physical gates. It uses the least width for which the particular rank-by-rank packing fits. This tests a construction and makes no optimality assertion for finite instances.

| $n$ | Gates | Largest logical row | Width after packing | Layers used | Allowed | Inputs replayed |
|---|---|---|---|---|---|---|
| 2 | 41 | 8 | 4 | 12 | 17 | 256 |
| 3 | 105 | 16 | 4 | 28 | 29 | 16,384 |
| 8 | 6,137 | 512 | 16 | 516 | 545 | 32 |
| 12 | 131,065 | 8,192 | 25 | 8,188 | 8,241 | 32 |

At $n=2$ the logical row sizes are $`1,2,4,8,8,8,4,4,2`$. After packing there is one gate, ten layers of four gates and a last layer of two terminals. Every path skips three labels and makes eight queries. The first two rows of the table cover all inputs. The script also checks 32 sampled inputs at each $`4\le n\le12`$.
