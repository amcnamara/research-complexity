# Recovering both signs by shared positive gates

We need the following form of erasure recovery. A cell is a list of input bits indexed by an alphabet. An arbitrary subset of the bits may be set. A cell with any set bit is occupied. A designated letter is carried by setting its bit. Positions of cells and letters are fixed in advance. All logarithms are base two.

## Lemma

For $`n,d\ge1`$, put

```math
w=2nd,\qquad k=2w,\qquad T=nk,\qquad
\ell=256\lceil\log(8n)\rceil,\qquad A=2^\ell\le(16n)^{256}.
\qquad (1)
```

There are fixed maps from a $w$-bit word to a letter of $`\{0,1\}^\ell`$ at each of $T$ cells. A **positive** circuit on the $TA$ raw bits returns two signs per message bit with these guarantees.

1. If at least $k$ cells are occupied, at least one sign is asserted for each bit, for **every** setting of the raw bits.
2. If every set bit designates the corresponding letter of one message, the circuit never asserts a wrong sign. With at least $k$ occupied cells the output is therefore the exact message in both signs.

Each sign is a Boolean wire. On an inconsistent input both signs may be one. No test for a missing sign is part of the circuit. With binary AND and OR, free constants, unrestricted sharing and fixed nonuniform wires, the circuit costs

```math
O(TA+k^2).
\qquad (2)
```

It uses no NOTs. One can include all cell occupancies and flags for at least two set bits per cell at the same order of cost. The lemma replaces the parallel enumeration of $`\binom{nk}{k}^2`$ choices in [the old test (14)](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lift.md#the-two-positive-circuits).

## A small family of parity checks

Use a binary linear code on $k$ positions, with $`k/2`$ parity constraints, at most $6k$ incidences, and the following property.

> Every nonempty set of at most $`k/256`$ positions meets some check in exactly one position.

Here is a direct existence proof. Send six independent uniform wires from each position to the $`k/2`$ checks, allowing repetitions. A set of $a$ positions with no check receiving exactly one of its wires has at most $3a$ neighboring checks. For $`1\le a\le k/256`$ a union bound over both sets gives a probability of any such failure of size $a$ at most

```math
\binom ka\binom{k/2}{3a}
       \left(\frac{6a}{k}\right)^{6a}
\le \left(216 e^4 (a/k)^2\right)^a
\lt (1/3)^a.
\qquad (3)
```

This uses $`\binom uv\le(eu/v)^v`$ and $`e\lt3`$. The sum is less than one, also if there are no sizes to test. Keep a successful wiring and cancel repeated incidences modulo two. Any check witnessing exactly one wire into the set still witnesses exactly one position there.

Require the sum in each check to be zero modulo two. The solution space has dimension at least $`k-k/2=w`$. Take a $w$-dimensional subspace. There are $w$ coordinates on which restriction is bijective, by selecting independent columns of a matrix of basis rows. Use these coordinates for the message. Write $`c(u)`$ for the resulting codeword of length $k$ with message $u$. The encoding is only used to describe input projections. The circuit below reads the $w$ coordinates directly once the checks recover the signs.

## Which positions each letter reveals

Fix one list of $`\ell`$ positions from $`[k]`$ at each of the $T$ cells. There is a choice for which **any** $k$ cells together see all but at most $`k/256`$ positions. To prove this, sample the lists independently with replacement. A failure gives a choice of $k$ cells whose lists avoid some set of more than $`k/256`$ positions. Its probability is bounded by

```math
2^k\binom{nk}{k}(1-1/256)^{k\ell}
\le 2^k(en)^k (8n)^{-k}
= (e/4)^k\lt1 .
\qquad (4)
```

In particular this also works when $k$ is small and every position must be seen. At a cell use as letter the indicated $`\ell`$ bits of $`c(u)`$, in order. Repeated positions cause no difficulty. All lists are fixed for **all** messages and occupancy patterns.

## The positive circuit

Initially put up the sign $b$ at a code position if some set letter bit reports $b$ at that position. In each synchronous round keep every old sign. For each check and each position in it, also offer as a new sign every parity obtainable by choosing one present sign at each **other** position of the check. Use even parity for the empty list.

To see the implementation, represent a set of possible bit values by its two indicators. To add two such sets modulo two use

```math
(a_0,a_1)\star(b_0,b_1)
=\left(
(a_0\land b_0)\lor(a_1\land b_1),\space
(a_0\land b_1)\lor(a_1\land b_0)
\right).
\qquad (5)
```

This is associative by the interpretation as all possible sums. Its identity is $`(1,0)`$. It returns the empty set when one input is empty. Compute prefix and suffix sums in the order of each check. One further application of (5) per position gives the sum on the other positions. OR the offered indicators into the old ones.

On any input with at least $k$ occupied cells, the set with **neither** sign initially has size at most $`k/256`$ by (4). If nonempty it meets a check in just one position by (3). All other positions of that check have at least one sign. Thus the next round fills at least this one position. Older signs persist. After $k$ rounds every position has a sign. This argument allows all contradictions, including reports that do not describe any codeword.

On an input from one codeword, all initial signs are truthful. Every offered parity from truthful signs agrees with the codeword by its check equation. Induction gives the second guarantee even with arbitrarily many erasures. The set of missing positions is used only in the proof of progress. The gates perform the same updates regardless of erasures.

For each cell compute ORs of its letter bits with every specified binary prefix via the complete binary tree on $A$ leaves. At depth $j$, grouping these prefix indicators according to their final bit gives the two signs of letter bit $j$. The costs sum as $`O(\sum_{j=1}^\ell 2^j)=O(A)`$ per cell. A count up to two also costs $O(A)$. Combine the $`T\ell`$ reports by OR at the corresponding code positions. The parity and update gates per round are linear in $k$ and the number of incidences. This proves (2), including the final choice of message coordinates.

The three separate facts needed here are the coverage of positions by every large cell set, the absence of a small stopping set for the checks, and the two different success guarantees on arbitrary and consistent observations. Only the last guarantee demands exact reconstruction. No ordinary decoding algorithm is assumed to have a positive implementation.
