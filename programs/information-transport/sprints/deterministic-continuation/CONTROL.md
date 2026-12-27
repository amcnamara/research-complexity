# A common late decision can still be cheap

**Opening control for [the sprint](SPRINT.md).** Hand deduction, priority and independent review open. [Finite replay](control.py). This concerns the genuine Minimum Circuit Size Problem (MCSP).

Let $N=2^n$ and $n^2\le S\le 2^{n/8}$ be integral. Set $L=2^{\lfloor n/2\rfloor}$ and $r=\lceil16S\log_2(S)/n\rceil$. Use the last $L$ truth-table bits in increasing address order. Count binary AND and OR and unary NOT with unrestricted reuse, free input wires and output selection, and either free or unit-cost constants. For all sufficiently large $n$, take any finite nonempty family of prefixes of length $N-L$ whose zero extensions have circuits of size at most $S/2$. The following hold.

1. Every prefix accepts every suffix of weight at most $\lfloor S/(8n)\rfloor$.
2. One suffix of weight exactly $r$ makes **every** prefix reject, even allowing prefixes outside the family.
3. There are two fixed suffixes differing at one position for which at least a $1/r$ fraction of the family accepts the first and rejects the second. The differing position is among the last $L$ positions. It need not be the very last bit.

## Counting and the boundary

A single extra one costs at most $2n$ gates by OR with an address minterm. This proves the first claim with slack. To count all possible YES tables allow free constants, pad to $S$ gates with unused gates, and choose a gate type and two earlier wires at each step. With $W=n+S+2$ there are at most

```math
B=W(3W^2)^S
```

descriptions, including an output. Hence $\log_2 B\le4S\log_2 S$ eventually. Also $r\le 3S$ eventually, so $\log_2(L/r)\ge n/3$ for large $n$. Thus

```math
\log_2\binom{L}{r}\ge r\log_2(L/r)\ge(16/3)S\log_2 S.
```

There are more such suffixes than all YES tables. Choose an absent suffix. Starting at zero, flip its ones in increasing order. For each prefix take the first rejecting step. Some step is shared by at least the claimed fraction. No monotonicity of MCSP is used. The absent suffix is existential, with no efficient uniform generator asserted.

## Why this falls short

On that selected subfamily crossed with just these two suffixes the verdict depends only on the suffix. Even distinguishing two fixed suffixes needs only a position test with the position supplied. The latter advice is a control outside the uniform target. A prefix-independent NO suffix cannot by itself force the machine to inspect the stored prefix again.

The first test for a stronger family is a **crossed answer**. Keep the same two late suffixes and find earlier prefixes with different acceptance patterns. Bound their frequency under a specified source. Then vary the late question and test whether one small summary serves them all. Four arbitrary bits of a matrix can show dependence. A motion lower bound needs a reason why no permitted tape layout can answer cheaply, and why one actual execution must pay the cost. The regime above includes every fixed rational threshold exponent strictly between zero and one eighth for large lengths.
