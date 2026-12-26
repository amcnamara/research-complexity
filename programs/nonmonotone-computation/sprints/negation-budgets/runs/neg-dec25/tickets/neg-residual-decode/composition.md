# What combining the circuits actually costs

The [path inequality](decode.md#general-composition-bound) obstructs one recovery task. Here is a separate comparison for implementing a decoder with all its inputs in one ordinary circuit. A path maximum alone would undercharge that implementation.

## Two upper bounds

Suppose $M$ increasing bits are supplied to a decoder of size $s$ using $b$ NOTs. Count a shared positive preprocessing of size $a$ once. Write $`s_i,q_i`$ for the ordinary gate and NOT counts of the local sources. Direct wiring uses at most

```math
a+s+\sum_i s_i\quad\text{gates},\qquad b+\sum_i q_i\quad\text{NOTs}. \qquad (18)
```

These are upper bounds because actual shared gates need only be counted once. The quadratic budget is per source, so even the sum $`MN^2`$ alone need not fit a single quadratic budget.

There is also a simultaneous implementation based on [Fathi, Proposition 11, p. 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=11). Write $`r_i`$ for the rank from zero among attained words of source $i$, $`w_i`$ for its maximum, $`W=\sum_i w_i`$ and $`T=\sum_i r_i`$. We have $`w_i\le2^{q_i}-1`$. All even and odd comparisons of $`2r_i+f_i`$ have positive circuits of size $`O(s_i+1)`$ once the positive input maps have been shared. Attained words may be hardwired. If an upper bound is loose use the actual list for the comparisons.

Count all positive even indicators $`[r_i\ge j]`$ for $`1\le j\le w_i`$. This counts $T$ and can count the totals excluding any one $i$. At a **proposed** value $c$ of $T$ the positive expression

```math
B_{i,c}=\bigvee_{j=0}^{w_i}
\left([2r_i+f_i\ge 2j+1]\,\wedge\,\left[\sum_{\ell\ne i} r_\ell\ge c-j\right]\right)
```

equals $`f_i`$ when $`T=c`$, since only $`j=r_i`$ can then contribute. Obtain all flags $`[T=c]`$ by balanced bisection on the positive total thresholds, spending one shared NOT per level. The active interval flags select each split by a positive OR of ANDs. For each $i$ OR the expressions $`B_{i,c}`$ under the corresponding flags. This reconstructs **every** input to the decoder on the same actual board, so the decoder itself may be nonmonotone. This gives

```math
\begin{aligned}
\text{NOTs}&\le b+\lceil\log_2(1+W)\rceil,\\[0pt]
\text{gates}&\le a+s+
O\left(\sum_i(w_i+1)(s_i+1)+(M+1)(W+1)^2\right).
\end{aligned}                                                       \qquad (19)
```

A positive table for all leave-one-out totals needs at most $`O((M+1)(W+1)^2)`$ gates by counting separately. All the displayed expressions together have $`O((W+M)(W+1))`$ terms. With $`q_i\le2p`$, $`s_i\le N^2`$, this remains polynomial for polynomially many calls. The extra NOT allowance is at most $`2p+\lceil\log_2 M\rceil`$ for $`M\ge1`$. Taking the better applicable implementation can save much over (18). For multiple levels one can apply this separately at each level, treating already reconstructed wires as inputs to the next circuit. The original layer implementations and their positive input maps must then be available on those wires. The general bound (18) always applies by direct wiring.

## Why the cost can depend on the parallel count

Here is a control even for an increasing final bit. Set $`n=M=N`$ and use each row of the board as a distinct $N$-bit input to the same increasing source. Decode by ordinary OR using $`N-1`$ gates and no NOTs. This example concerns the charge for arbitrary composition. It does **not** purport to solve the Hall tests.

Use the [reviewed growing-deletion result, Hall input only](https://github.com/amcnamara/research-complexity/blob/b565d7efe6d2900e4d80d6704926a966510b5bdc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-growing/review.md) at source exponent two. It applies to every prescribed integer loss $`1\le j\le 2p`$ here, with residual allowance $`p'=2p-j`$ and $`p=o(\ln N)`$. Take $`j=\lceil\sqrt p\rceil`$ eventually. Along an unbounded sequence of lengths we obtain increasing bits $`f_N`$, essential on all $N$ inputs, with size at most $`N^2`$ and at most $`2p`$ NOTs, such that **every** $`p'`$-NOT implementation costs superpolynomial size. This uses a different residual allowance solely for the cost control. The assigned raw source allowance stays $`2p`$. The quoted exponent has multiplier proportional to $`2^{j/32}/(1+\ln(2^j)/(32\ln\ln N))`$, which diverges. This application needs no sparse seed.

Consider any ordinary polynomial-size circuit for the OR on the independent rows with $q$ NOTs. It must have

```math
2^q\ge1+N2^{p'}.                                                    \qquad (20)
```

This is the rank addition of [Fathi, Lemma 7 and Theorem 9, pp. 8–10](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). For a direct proof, start on all zeros. Fix rows successively at false settings, leaving future rows zero. On the next row the circuit computes $`f_N`$. Let $c$ be the rank at the current board. If no false input raises the rank by at least $`2^{p'}`$, truncate the rank on the current row to $`[c,c+2^{p'}-1]`$ and subtract $c$. No input has rank below $c$, by rank monotonicity. On the clipped upper tail all answers are one. Thus every relevant even and odd comparison is the old comparison translated by $`2c`$, using constants outside the range. In particular the last odd cut stays true on the clipped upper tail. Binary search on these cuts reconstructs $`f_N`$ using $`p'`$ NOTs and polynomial size, since there are at most $`2^{p'}\le K^2`$ ranks. This is impossible on the chosen sequence for large $N$. Fix a false row realizing the required increase and repeat. The total increase proves (20).

Thus a single ordinary polynomial-size circuit can need at least $`\log_2 N+2p-o(p)`$ NOTs even though every path of blocks incurs just one auxiliary allowance of $`2p`$. Equation (19) uses at most $`\lceil\log_2 N\rceil+2p`$. If the polynomial size bound $`N^A`$ for the combined circuit is fixed in advance, one may instead choose a sufficiently large **constant** $j$ depending on $A$. The reconstructed row costs at most $`O((K^2+1)(N^A+1)+(K^2+1)^2)`$ gates, while the reviewed exponent approaches $`2\cdot2^{j/32}`$ along its hard lengths. Choose it above $`A+2`$. Then (20) is within an additive constant of (19) for that budget. The witness and lengths can depend on the fixed budget in this variant.

The lower controls are infinitely often. They explain why substituting the largest input NOT count for the sum without proof would lose a real term. On the Hall task the inductive proof avoids that simulation by using conditional zero labels for the separate inputs.
