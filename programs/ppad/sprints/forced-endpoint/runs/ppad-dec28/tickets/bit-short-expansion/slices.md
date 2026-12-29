# How many whole layers can a sparse Walsh sum miss?

Let $f$ be a real function of $m$ bits given by a sum of at most $A$ Walsh characters. The masks have **arbitrary weight**. Fix a parity $p$ and a set $L$ of $`h\ge1`$ distinct integer levels of that parity. Suppose $f$ is zero on every point of each of those levels. Put $`d=\lfloor\log_2(2A)\rfloor`$ for $`A\ge1`$. Then

```math
\begin{aligned}
&L\subseteq [d,m-d],\qquad 2h\le m-2d,\\[0pt]
&f\text{ nonzero somewhere on parity }p
\quad\Longrightarrow\quad
2A\ge\binom{m-2d}{h}.
\end{aligned}
\qquad (1)
```

The first line gives hypotheses. The parity qualification matters. The sum of a constant and the parity of all bits can vanish on half the levels with only two terms.

## Reduce to symmetry

Multiply $f$ by the indicator of parity $p$. This is half of one plus or minus the full character. We now have a nonzero sum $g$ on at most $2A$ masks, supported on one parity. Collect equal masks, dropping zeros. At any two distinct positions take the two functions on the remaining bits

```math
g_{01}+g_{10},\qquad g_{01}-g_{10}.
\qquad (2)
```

The subscripts fix the chosen ordered pair. In the first function only masks having equal bits in the pair contribute. In the second only masks having unequal bits there contribute. A surviving mask loses the two positions. Collection can only decrease the counts. Each function vanishes on all levels one below the previous ones, with its support confined to the shifted parity.

Whenever one function in (2) is nonzero and has at most half the current number of masks, replace $g$ by that function. After $j$ operations there are $`m'=m-2j`$ bits. We have $`j\le d`$ by nonvanishing. All $h$ levels remain within the new cube, since both their weights and their distances from the top have fallen by just $j$.

At termination, for every pair $i,k$ at least one of (2) is zero. Thus swapping two unequal bits multiplies the value by some sign $`\sigma_{ik}=\sigma_{ki}`$, fixed for that pair. If the support meets an interior level, it contains the entire level, by swaps. For any three positions, place a single one or a single zero among those three on that level. Move the exceptional bit cyclically around the three positions. Returning to the same nonzero value gives

```math
\sigma_{ik}\sigma_{ku}\sigma_{ui}=1 .
\qquad (3)
```

Consequently choose vertex signs $`a_i`$ with $`\sigma_{ik}=a_i a_k`$, by taking one reference position with sign one and its incident signs elsewhere. This also works for two positions. Multiply $g$ by the character with mask $`\{i:a_i=-1\}`$. Its ratio on a swap of unequal bits is $`a_i a_k`$. The new function is symmetric, has the same sparsity, parity support and zeros. If only the two endpoints can have nonzero values, symmetry already holds.

## Price a symmetric sum

For a symmetric sum every mask at the same weight has the same coefficient, by uniqueness on the Walsh basis. If any coefficient at weight $`h\le v\le m'-h`$ is nonzero, this costs at least

```math
\binom{m'}{v}\ge\binom{m'}h\ge\binom{m-2d}h .
\qquad (4)
```

Otherwise restrict the evaluation to the surviving parity. Each weight above $`m'-h`$ becomes its complementary weight below $h$ times the fixed full sign. On this parity the sum is a univariate polynomial of degree at most $h-1$ in the weight $w$. Indeed the sum of the characters of weight $v$ is

```math
\sum_{a=0}^v (-1)^a\binom wa\binom{m'-w}{v-a}.
```

Here each binomial is its falling product polynomial divided by the factorial. The $h$ shifted zeros force this polynomial to be zero, contradicting the nonzero value on that parity. This proves (1).

This argument uses the **number of masks**, even when the sum has no useful degree bound. Changing the sign in (2) is essential to the halving step. Keeping just differences could repeatedly preserve almost every mask.
