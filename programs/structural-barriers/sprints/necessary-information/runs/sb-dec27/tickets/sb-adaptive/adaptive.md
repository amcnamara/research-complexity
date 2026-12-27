# A table scan with an adaptive address comparison

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate hand proof. The [fixed permutation result](../sb-permutation/permutation.md) charges nearly the whole address in bits of state. Here the table itself is still scanned in increasing order. Only the positions of the address reads change.

## Claim

For $`n\ge1`$, let $`h=2^n`$ and $`N=h+2n`$. On two arbitrary $n$-bit strings $`x,i`$ and an arbitrary $h$-bit table $V$, compute

```math
F(x,V,i)=[x=i]\,V_i .
```

Use most significant bit first, with address positions numbered from one and table positions from zero. The same letter $i$ denotes the integer represented by the string. Each of the $N$ layers reads one named bit. The layer, current state and public seed determine the name. The transition additionally sees the bit read. Every path must use every wire once. Charge all retained state and control, with free layer, descriptions and local computation. The input is fixed before public coins, with required success $`2/3`$ per input.

A deterministic program is **exact on every input** with

```math
W\le 6n+4,\qquad
s\le\lceil\log_2(6n+4)\rceil=O(\log n)=o(n)
\qquad (1)
```

for peak width $W$ and retained bits $s$. There are no idle layers or missing reads on a mismatch. This upper bound resolves the linear versus sublinear question. Optimal adaptive width remains open here.

## Every merge respects the remaining wires

Fix a seed in any such program on the full domain. Take two prefixes reaching the same layer and state. For each prefix complete its own as yet unread bits by zeros, retaining all previously read values. Both completions are legal and preserve the prefixes. Both continuations must get zero at every step, because the program is required to read fresh bits. From the common state they therefore follow the very same suffix of wire names. Each suffix exhausts the remaining wires of its prefix, so those two remaining sets coincide.

This property constrains a node at a given layer. It allows the same state label to have different meanings at different layers. In the construction the counts of consumed address bits are explicit functions of the state, and the rest of the consumed bits form a prefix of the table.

## All states and transitions

Let $t$ be the public layer, counting how many bits have already been consumed. Let $e$ be the agreement bit of the completed address pairs so far. A pending bit $b$ comes from $i$. At any layer use just these disjoint states.

| State | Address bits consumed | Number of labels |
|---|---|---|
| $`R(k,e)`$, $`0\le k\le n`$ | $k$ bits of each address | $`2(n+1)`$ |
| $`P(k,b,e)`$, $`1\le k\le n`$ | $k$ bits of $i$ and $`k-1`$ bits of $x$ | $`4n`$ |
| $`D(d)`$ with saved answer bit $d$ | All $`2n`$ bits | $2$ |

Start at $`R(0,1)`$. The next table position $j$ is $t$ minus the number of consumed address bits in the row of this table. It is computed by the layer's wiring. No counter, prefix, wire name or set of previously read bits is retained.

1. In $`R(k,e)`$ with $`k\lt n`$, read $`i_{k+1}`$ and enter $`P(k+1,i_{k+1},e)`$.
2. In $`P(k,b,e)`$, use $`B=2^{n-k}`$ and $`j=t-(2k-1)`$. If

```math
j\bmod (2B)=bB,
\qquad (2)
```

read $`x_k`$ and enter $`R(k,e\land[x_k=b])`$. Otherwise read $`V_j`$, discard it and keep the pending state.

3. In $`R(n,e)`$, read $`V_{t-2n}`$ and enter $`D(e\land V_{t-2n})`$.
4. In $`D(d)`$, read $`V_{t-2n}`$ and retain $d$. At the terminal layer output $d$.

All conditions are tests on the layer and state before the single wire is chosen. In particular the pending state carries the bit that will later be compared. The wire for the next layer is determined without another bit of input. The number of state labels sums to (1).

## Why the scan hits the selected entry

For the proof only, define the start $`p_k`$ of the block selected by the first $k$ bits of $i$ by

```math
p_0=0,\qquad
p_k=p_{k-1}+i_k 2^{n-k}.
\qquad (3)
```

On reaching $`R(k,e)`$ the layer is $`2k+p_k`$. Exactly the first $k$ bits of each address and table cells with index below $`p_k`$ have been consumed. The flag records agreement of those two prefixes.

This holds at zero. Assume it at depth $`k-1`$. After reading $`i_k=b`$, the pending state has $`j=p_{k-1}`$, a multiple of $`2B`$. If $`b=0`$ the comparison is due immediately. If $`b=1`$, then for $`0\le u\lt B`$ the residue of $`p_{k-1}+u`$ modulo $`2B`$ is $u$, different from $B$. Exactly $B$ distinct cells are read and discarded. At $`j=p_{k-1}+B`$ the test succeeds. In both cases $`x_k`$ is read at layer $`2k-1+p_k`$. The comparison updates the flag and establishes the invariant at depth $k$. The parent block has size $`2B`$ and fits in the table, so the skipped cells and the chosen child's start all lie in range.

Finally $`p_n=i`$. The next read is $`V_i`$ and the program saves precisely $`[x=i]V_i`$. After this read $`h-i-1`$ cells remain. Consuming these in order ends at layer $`2n+i+1+(h-i-1)=N`$. The argument includes $`i=0`$ and $`i=h-1`$ as well as every off-diagonal input.

## Which lower bound breaks?

The scan uses one more table interval than the number of ones in $i$. Each one creates a nonempty run between two address reads, and the final run starts at $`V_i`$. Hence every path has at most $`n+1`$ intervals. On the diagonal the last comparison wire $`x_n`$ is read at layer $`2n-1+i`$. This gives $h$ different orders even with a single seed.

In [the fixed-order proof](../sb-permutation/permutation.md#one-report-for-all-diagonal-queries), the table holder tabulates the action of each interval on every entering state. The boundaries are public before the query. Here the start layer of the final interval alone identifies the query. Its map from the two ready labels at depth $n$ can return a different table cell at each of the $h$ possible starting layers. The count of intervals **on one path** does not bound the number of maps needed in a common report. Encoding all possible starts could simply record the table. This is the failed premise in the attempted transfer.

The only timing information used is the allowed public layer. Each delay is paid for by consuming previously unread table entries. Charging an explicit layer counter instead would cost an additional $`\lceil\log_2(N+1)\rceil`$ bits in this implementation.
