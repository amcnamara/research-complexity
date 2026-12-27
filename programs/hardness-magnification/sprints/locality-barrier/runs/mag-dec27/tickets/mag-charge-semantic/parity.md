# What an outside parity forces at the quadratic threshold

**Claim for cost.** On each qualifying block and at **each** value of the exterior parity, the listed message is injective on a ball of radius $`t=\lfloor n^2/32\rfloor`$ for sufficiently large $n$. On any face varying at most $t$ bits per block with the rest zero, the joint observed vector, augmented by the uncovered raw rows, loses at most one bit per block. The face can consist largely of rejected inputs.

## One physical vector

Let $`N=2^n`$. Write $Y$ for the complete tables computed by at most $`s=n^2`$ inner De Morgan gates. Each constant, NOT, binary AND and binary OR costs one. Inputs, references, fan-out and output selection are free. Write $`H=\log_2|Y|=O(n^2\log n)`$, by describing each gate in topological order with a type and at most two references of $`O(\log n)`$ bits, and specifying the output.

Use $`h=n-m`$ fixed address positions as a prefix. The $`L=2^h`$ blocks have $`B=2^m=\Theta(n^4\log n)`$ rows each. A prefix $p$ of Hamming weight $w$ qualifies when its orbit under prefix coordinate permutations has size $`Q=\binom hw\gt H`$. Write $`\pi`$ for parity. In a single outer DAG, for each qualifying $p$ some prescribed signals on the whole table have values $`M_p(x,\pi(y))`$, where $x$ is that block and $y$ its complement. Assume

```math
\forall y,x,x'\qquad
M_p(x,\pi(y))=M_p(x',\pi(y))\ \Longrightarrow\space
1_Y(x,y)=1_Y(x',y).
\qquad (1)
```

Only the values are specified. There need be no physical selector, disjoint cones, order of messages or efficient decoder. Count $S$ gates in the union of the signals' ancestors. The outer gates may be arbitrary binary functions, with fan-in at most two and free constants. This permits ordinary charged De Morgan circuits at no extra cost. Write $d$ for the listed width. Append each nonqualifying raw row as a free output. This gives a map $C$ with width

```math
D=d+u,\qquad u\le B(h+1)H=\mathrm{poly}(n).
\qquad (2)
```

Here each nonqualifying weight contributes at most $H$ blocks. This augmentation uses no gates.

## Witness budget and orbit margin

Work for sufficiently large $n$. For any two suffix patterns $a,b$ of weight at most $t$, form their characteristic functions on the $m$ suffix inputs. Use at most five chunks of at most $`\lfloor\log_2 n\rfloor`$ bits, possible since $`m=4\log_2 n+\log_2\log_2 n+O(1)`$. In a chunk of length $j$, make all literals and share partial conjunctions of lengths two through $j$ to generate every equality indicator, costing at most $`j+\sum_{i=2}^j 2^i\le 4n`$. Each marked suffix needs at most four further ANDs, and the disjunctions for both patterns cost at most $`2t+2`$ including empty cases. This is the shared chunk construction of [Zhang v1, §5.2](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=16), here on the suffix only.

On all prefixes choose between the patterns by one prefix bit, or by any parity of prefix bits. XOR takes at most four paid gates, and selection takes four. To prescribe total table parity, toggle a single row if necessary at the all-zero prefix, using a full address equality and one XOR. This row lies outside a qualifying orbit since $`0\lt w\lt h`$. Thus the total cost is at most $`10t+O(n)\le n^2`$. A single repeated pattern also fits. In particular these repeated patterns **without** adjustment already give

```math
H\ge \log_2\binom Bt\ge t\log_2(B/t)=\Omega(n^2\log n).
```

Consequently every qualifying weight lies between $3$ and $`h-3`$ inclusive. By unimodality, $`Q\ge\binom h3\gt 4H`$ eventually.

## Swapping copies while holding the exterior parity

Fix any qualifying $p$ and $`z\in\{0,1\}`$. Suppose two distinct patterns in the ball satisfy $`M_p(a,z)=M_p(b,z)`$. By (1), either replacement preserves the decision whenever the current exterior has parity $z$. This statement transports to **every** prefix of weight $w$. Permute just the prefix input positions to bring the copy to $p$. The suffix is unchanged, the exterior parity is invariant under the corresponding reindexing, and the exact inner cost is preserved by input relabelling in both directions. Only the decision and (1) at $p$ are used. No symmetry of the gate lists is needed. This extends the [prefix repetition argument](../../reports/2026-12-27-035444-prefix.md) at `a9cd91032731962ef6b95e59ead42905e0f9f3d1`.

**Equal parities.** Start with $a$ repeated at all prefixes and prescribe total parity $`T=z\oplus\pi(a)`$. Replace any subset of the $Q$ copies by $b$. Total parity stays $T$, so each step sees exterior parity $z$. Starting from the accepted witness, the replacements give $`2^Q\gt |Y|`$ accepted tables, impossible. This case alone uses just $`Q\gt H`$ and suffices for the gate argument.

**Opposite parities.** Repeat $a$ on one side of a prefix split and $b$ on the other. Again prescribe $`T=z\oplus\pi(a)`$. In a pair of disjoint copies, first change $a$ to $b$. The exterior there had parity $z$. Now the total parity is $`z\oplus\pi(b)`$, so changing the second copy from $b$ to $a$ also sees $z$. Total parity returns to $T$. For $R$ disjoint pairs, swapping any subset gives $`2^R`$ distinct accepted tables. It suffices that $`R\gt H`$.

A single prefix coordinate gives $`R=Q\min(w,h-w)/h`$. Merely citing $`Q\gt H`$ for this step would miss the factor. Keeping $`Q\gt hH`$ is sufficient and drops at most $`B(h+1)hH`$ rows. To cover **all** qualifying blocks, take a uniformly random binary linear form on the prefix. Its evaluations at the $Q$ distinct nonzero prefixes are unbiased and pairwise independent, since any two are linearly independent over the binary field. The count on side one has mean $`Q/2`$ and variance $`Q/4`$. Some form therefore has both sides of size at least $`Q/2-\sqrt Q/2\ge Q/4\gt H`$. Fix that form in the inner witness. No random gates or advice from the outer DAG enter the argument.

## From one block to one face

Let $I$ be any set of positions, with at most $t$ positions in each block. Write $`A_I`$ for the cube that varies $I$ and has all other positions zero. Prescribe all block parities. This determines every exterior parity. Equal values of $C$ within the same parity class imply identical blocks by the equal-parity argument, and identical uncovered rows by (2). Equivalently, the message plus the vector of block parities is injective on $`A_I`$. Thus

```math
|C(A_I)|\ge 2^{|I|-L}.
\qquad (3)
```

Only blocks touched by $I$ need a parity bit, and the uncovered blocks need none. These bits count possible preimages. Computing them in a second DAG and adding its gates would change the cost question.

## A large fiber and a shared parity chain

The price in (3) can be nearly attained. Give each pattern occurring on block $p$ in $Y$ a distinct $`O(H+1)`$-bit word, with one additional word for all other patterns together. Write this local map as $`c_p`$. Assign zero the all-zero word and a particular singleton suffix the first unit word $e$, both available by repetition. Take

```math
M_p(x,z)=c_p(x)\oplus ze .
```

For fixed exterior the mask is fixed, and two failure patterns both force rejection. Hence (1) holds. Total width is $`O(L(H+1))=o(N)`$. With $q$ qualifying blocks, change the zero table to the selected singleton in any even subset of those blocks. Total parity is zero, so the exterior mask exactly cancels each change. All $`2^{q-1}`$ tables give the same vector, even with the raw augmentation. These lie on a face varying one coordinate per qualifying block. One is accepted and some are rejected since $`q-1\gt H`$. In particular (1) need not imply that the joint vector by itself decides membership.

There is a concrete failure of the physical counting premise of [the one-selector argument](../mag-oracle-selector/selector.md) at `0ea94556b5ac65a774a9bbe8beac82199403d9b4`. Compute total parity $T$ by a chain across all $N$ rows and use a separate local parity $`\pi(x)`$ per block. Compute the first output bit as

```math
(T\oplus c_p(x)_1)\oplus\pi(x).
```

This costs $`N-1+q(B-1)+2q`$ binary XOR gates beyond the local maps. The second XOR cancels the local contribution to $T$. Order the chain so its final $B$ rows span multiple blocks. No chain prefix is any qualifying block's exact exterior parity. All local gates depend on one block alone. The penultimate mixed signal depends on local data too if $`c_p(x)_1\ne\pi(x)`$ somewhere, easily ensured by assigning a second singleton a word with first bit zero. The last signal also depends on the block. Thus no exterior parity wire need exist. Every masked output sees the same chain in its backward cone. There is no single stop there that both depends only on the exterior and blocks all foreign paths. Counting the cones separately could charge the $`N-1`$ chain gates $q$ times. This example concerns the failure of that charge. It gives no cheap implementation of all local maps.
