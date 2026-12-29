# Normalize the signed change of one odd batch

**Counterexample.** On the lifted switched count chain take $`K=\lceil\log_2 n\rceil`$ joint settings. There is one exact list of real absolute mass $`O(S)`$ with common affine rank

```math
r=O\!\left(\frac{S}{K\log_2 K}\right)
=O\!\left(\frac{n}{\log_2\log_2 n}\right)
=o(S/K), \qquad (1)
```

where $S$ counts the first-link switches. The extra saving comes from the number of rows a batch can span with the same boundary size.

## Rules and local changes

Use the [joint setting model](../bit-joint-helpers/products.md#model) at `8add699f30d268900e5fb960ce4c8911220ca79c`. All original lifted bits are free. Each term fixes one complete forbidden lifted pattern and can add literals on the original bits, affine readings of joint rank $r$ and the bits of a single deterministic output with at most $K$ values. Each literal may use either polarity. Require a fixed finite list of real coefficients summing with their term indicators to one on every input at consistent evaluation. Pay the sum of absolute coefficients once for this common list. We bound it before collection. Coefficient precision, printed occurrences and gate definitions are separate costs. There is no payment rule for inconsistent helper evaluations in this model.

Use [the fixed generator](https://github.com/amcnamara/research-complexity/blob/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/cost.py#L8-L57) at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`. Write

```math
m=\lceil\log_2(8n)\rceil,\quad M=2^m,\quad
R=512(2m-1),\quad S=RM/2.
```

The first link starts with $`2n+1`$ ones padded with zeros. Each of $R$ rows has $`M/2`$ switches of two inputs and two outputs. The last word is compared position by position with two consecutive copies of each of the $`2n`$ activity bits, then zeros. A nonconstant raw site is the XOR of its private pair of original bits. Other links are left entirely free.

At each switch or individual comparison $v$ take the **integer** difference

```math
e_v=\sum_{\rm inputs} x-\sum_{\rm outputs} x,
```

using raw values, including constants, and treating a comparison target as its output. For each local lifted setting $p$ with $`e_v(p)\ne0`$, the fixed setting itself is a forbidden pattern. Its indicator is $`C_{v,p}`$. Thus $`e_v=\sum_p e_v(p)C_{v,p}`$ with zero rows omitted. Switches contribute both signs and both magnitudes one and two. No validity of any intervening row is assumed.

## Keep the whole integer at the boundary

More generally take $`2\le K\le n`$, put $`k=\lfloor\log_2 K\rfloor`$ and $`b=2^k`$. Use [the batch partition](../bit-affine-budget/batches.md#group-consecutive-levels-of-switches) at `445f5772c4eb338687d2c400dfc0ed4645c09be7`. In each copy the label directions are $`0,\ldots,m-1,m-2,\ldots,0`$. Divide each sweep separately into slabs of $k$ successive directions, permitting a short last slab. In each slab allow $k$ label bits to vary, including the active directions, and fix the others. This partitions it into batches on $b$ positions closed under all those switches. Make a last slab of comparisons in consecutive aligned groups of $b$ positions, keeping both copies of a target together. The counts of slabs and batches are

```math
L=512\left(\left\lceil\frac{m}{k}\right\rceil+
\left\lceil\frac{m-1}{k}\right\rceil\right)+1,\qquad G=LM/b .
```

For each batch $B$ all internal wire values cancel in the integer sum

```math
D_B=\sum_{v\in B}e_v
=\#\text{ ones entering }B-\#\text{ ones leaving }B .
\qquad (2)
```

This holds on **every** input. Both boundary words have length $b$. A full switch batch contains $`bk/2`$ switches but $`|D_B|\le b`$. Across all batches,

```math
\sum_B D_B=2n+1-2\sum_{i=1}^{2n} a_i
```

for raw activities $`a_i`$. In particular the total is odd. The parity of $`D_B`$ is affine in the original lifted bits by (2).

Place all batches at the leaves of one fixed balanced binary tree. A node carries the XOR of its descendant parities. Expose only the left-child parity at each internal node, at joint rank at most $`G-1`$. Starting at the odd root, descend left if this bit is one, right otherwise. Each visited node is odd. For batch $B$ let $`P_B`$ be the conjunction of path literals making it the chosen leaf. Exactly one path holds and its leaf $`B_*`$ has odd integer difference. Since $`G=O(S/(b k))`$, this proves the stated rank bound once we give the list.

## One shared output and one reciprocal expansion

Expose just $k$ further bits. They encode the sign $`\sigma\in\{-1,1\}`$ and a nonnegative integer $i$ in $`k-1`$ bits, determined by

```math
D_{B_*}=\sigma(2i+1),\qquad 0\le i\lt b/2 .
\qquad (3)
```

There are $`b\le K`$ possible settings. The same register is used at every occurrence in every batch. It contains no batch index.

Charging a full equality test with coefficient $`1/(2i+1)`$ separately for each $i$ would cost a harmonic sum. Instead let $`J=\{0,\ldots,k-2\}`$ index the magnitude bits from least significant upwards. Write $`i=\sum_{j\in J}2^j i_j`$. We claim that there are fixed rational numbers $`c_U\ge0`$ for $`U\subseteq J`$ such that

```math
\sum_{U\subseteq J}c_U=1,\qquad
\sum_{U\subseteq J}c_U\prod_{j\in U}(1-i_j)=\frac1{2i+1}.
\qquad (4)
```

Use one distinguished token and disjoint blocks of $`2^{j+1}`$ tokens for $`j\in J`$, in all $`b-1`$ tokens. Take all permutations with equal weights. Record in $U$ the blocks having at least one token before the distinguished token. Let $`c_U`$ be the fraction of permutations with this record. The product in (4) is one exactly when the distinguished token comes first among itself and all blocks with $`i_j=1`$. There are $`2i+1`$ tokens in this comparison. Symmetry under exchanging any two gives (4). The empty family of blocks works when $`k=1`$. This counting proof defines constants. Evaluation has no random coins.

## Print and charge

For every batch $B$, step $`v\in B`$, forbidden local pattern $p$, sign $`s\in\{-1,1\}`$ and $`U\subseteq J`$, print the following coefficient times a conjunction of literals.

```math
s\,e_v(p)c_U
\;\cdot\;
C_{v,p}\,P_B\,{\bf1}\{\sigma=s\}\prod_{j\in U}(1-i_j).
\qquad (5)
```

Here $`C_{v,p}`$ is the sole source. The sum on an arbitrary lifted input is exactly

```math
\sum_B P_B D_B\,\frac{\sigma}{2i+1}
=D_{B_*}\,\frac{\sigma}{2i+1}=1 .
```

The cancellations in (2) use identical wire values at both occurrences. The sum over all magnitude masks in (4) uses identical helper bits across all terms. Thus overlapping uses and count changes of two are part of the identity.

There are at most $`2^8`$ lifted patterns per switch and $`2^4`$ per comparison. By nonnegativity and normalization of (4), the total absolute mass in (5) is

```math
2\sum_{v,p}|e_v(p)|\le1024S+32M .
\qquad (6)
```

The list has at most $`b(256S+16M)`$ terms, with at most $`8+\lceil\log_2 G\rceil+k`$ literals per term. One can compute (4) without enumerating permutations. For each $`T\subseteq J`$ put $`i_j=0`$ exactly on $T$. Then $`\sum_{U\subseteq T}c_U=1/(1+\sum_{j\notin T}2^{j+1})`$. Subtract the previously determined proper-subset coefficients in increasing cardinality. One common denominator $`(b-1)!`$ works for all values, with $`O(b\log_2 b)`$ bits. Even direct subset subtraction uses at most $`3^{k-1}`$ additions or subtractions, polynomial in $b$. Indexed literal names cost $`O(\log n)`$ bits each. At $`K=\lceil\log_2 n\rceil`$ the printed list thus uses $`O(SK\log_2^2 n)`$ bits, including coefficients.

## Implement all definitions

A boundary word needs at most $b$ binary XOR decodes. Compute its weight by adding counts in balanced pairs. Level $j$ has $`b/2^j`$ sums of $`O(j)`$ bits, each using $`O(j)`$ binary gates by ripple carry. Thus a word takes $`O(b)`$ gates at depth $`O(k^2)`$. Compare and subtract the two counts to get sign and absolute difference. On odd differences discard the low bit of the magnitude to obtain $i$. Use its next $`k-1`$ bits even at unchosen leaves, including even differences, for a total definition. Choose a fixed sign at zero. Compute the affine parities independently by XOR on the boundary bits.

At an internal node, XOR the two parities and use the left parity to multiplex the two child registers bit by bit. Induction down the selected path proves the root register is exactly (3). The parities use $`O(G)`$ additional binary gates, the multiplexers $`O(kG)`$. The complete circuit has

```math
O(bG)=O(S/\log_2 K)\ \text{gates and input incidences},\qquad
O(k^2+\log_2 G)\ \text{depth}.
```

In particular depth is $`O(\log n)`$ for logarithmically many settings. All gates have fan-in at most two. Only the left parities and the one root register occur as helper literals. Their uses in (5) were counted separately. The proof does not expose intermediate nonlinear signals or require a different output on different uses.
