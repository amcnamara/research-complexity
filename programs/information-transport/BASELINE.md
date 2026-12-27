# One stored block can serve every cut

## Statement

For $m\ge1$ and $k\ge3$, take the header $1^m0$ and $k$ blocks of length $m$ alternating a free string $x$ and its reversal, starting with $x$. Write $N=m+1+km$. At every symbol cut from the end of the first block through the start of the last, the fixed-header, fixed-length membership matrix has an identity submatrix of order $2^m$. There are exactly $2^m$ distinct nonempty sets of accepting suffixes. Yet one deterministic finite-control machine decides the union over all $m,k$ in $O(N)$ time, including malformed inputs, with one separate, pausable, one-way input and one initially blank two-way work tape over a fixed finite alphabet.

## Hand argument

Fix $m,k$ and a cut after $j$ data symbols, where $m\le j\le (k-1)m$. Use as rows the prefixes of the $2^m$ legal words and as columns their complementary suffixes, in the same order. The first complete block determines $x$. The last complete block also determines $x$ because its direction is fixed. Splicing a row for $x$ to a column for $y$ succeeds precisely for $x=y$. The header and total length already determine the parser's parameters. Every extendible row has exactly one successful completion, so these are all the nonempty residuals. Each all-ones rectangle covers at most one diagonal entry. This test applies even to nondeterministic covers by accepting rectangles.

Use a left sentinel on the blank work tape. For each initial 1 move right and create one cell. At the first 0 write a right sentinel just beyond these cells and rewind, leaving the input head stationary. Reject an empty header or a missing delimiter. Store the first data block in order. Bounce at each sentinel and compare successive blocks to the same cells on alternating sweeps. Detect block boundaries by the sentinels. Keep the number of completed blocks saturated at three and a flag for an unfinished block. Reject a mismatch, an early end or a partial final block. The machine stores no unbounded counter in the control. A fixed alphabet suffices, or encode each symbol in a constant-size binary cell with a blank code. Each data bit and each turnaround costs a bounded number of steps, with a single linear initialization and rewind. The same time bound holds on invalid words.

For $k=3$ there are already $m+1$ such cuts. For any $k\ge3$ the following sum is therefore of order $Nm$.

```math
\sum_{j=m}^{(k-1)m}\log_2(\text{nonempty residuals at }j)
=((k-2)m+1)m .
```

If a proposed time proof charged this sum to steps at most $b$ times each with constant weight, a uniform version covering the example would require $b=\Omega(m)$. Any gain must explain which reuse the target forbids. The example involves cuts of the **input**. A crossing sequence records motion across a **work-tape** boundary and may contain additional data.

## Separate ceiling for a counting argument

For a fixed length and a finite language $Y$, the number of possible nonempty residuals after any prefix length is at most the number of extendible prefixes, hence at most the cardinality of $Y$. A trie with a rejecting sink realizes this bound plus one state at each layer, with free transition tables. For $N=2^n$ and binary gates of size at most $S\ge n$, a gate list encodes an accepted MCSP table in $O(S\log S)$ bits by naming gate types, earlier wires and the output. Even the sum over all $N$ cuts of the log residual counts is $O(NS\log S)$. For $S=\lfloor N^\mu\rfloor$ and any fixed $`0<\mu<0.01`$ this statistic is $o(N^{1.01})$. That arithmetic limits a proof based solely on a constant multiple of this particular statistic, even before paying for reuse.

The trie need not have efficiently computable transitions. This argument gives no fast machine for MCSP. [Recent splicing bounds and earlier tape results](LITERATURE.md) remain the relevant competitors. The opening review covers the alternating family alone.

[Finite checks](control.py) · [Research obligations](OBLIGATIONS.md)
