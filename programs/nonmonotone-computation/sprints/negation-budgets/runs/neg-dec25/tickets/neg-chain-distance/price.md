# Computing the minimum over all increasing replacements

For the [block guard](switch.md#guard), take $`K=\max_i k_i`$ and $`r\ge 8K+2`$. For any increasing Boolean function $H$ on the same $n$ independent bits, let $`u(H)`$ count minimal ones, $`v(H)`$ count maximal zeros and $`m(H)=\min(u(H),v(H))`$. Let $`t=t(G,H)`$ be the larger of the two chain heights of

```math
\{G=1,\ H=0\},\qquad \{G=0,\ H=1\}.
```

Use the [full-cube specialization of BAND's convention](https://github.com/amcnamara/research-complexity/blob/58cd61a82e92c7b8fd6cdb6340984c971c6802fe/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/height.md#statement). Height counts words on a strict chain, with zero for the empty set. Use zero for binomial coefficients above $n$. Then

```math
P(G)=\min_H(1+m(H))\sum_{j=0}^{t(G,H)}\binom nj
     =1+M+S .
```

**Only $`H=G`$ attains the minimum.** This optimization allows arbitrary increasing $H$ with no complexity bound, including constants. The claim is about the proposed price. It is compatible with the [polynomial gate bound](switch.md#a-single-positive-circuit-for-arbitrary-branches) for eliminating the NOT on $G$.

## A level counting lemma

Work on a face with $N$ free positions. Let $C$ be the restriction of the original guard there and $R$ the restriction of $H$. Suppose $C$ has $M$ minimal ones, all of weight $a$, and every maximal zero has weight at least $`a+t-1`$. Suppose $`a+t\le N`$.

1. Every word $Y$ of weight $`a+t`$ above a minimal one of $C$ passes $R$. If $`R(Y)=0`$ then all words on a saturated chain of $t$ additions to reach $Y$ are positive for $C$ and negative for $R$. That gives $`t+1`$ errors on the full cube.
2. No word of weight below $a$ passes $R$. Such a word fails $C$ and extends to a maximal zero by at least $t$ additions. Acceptance at the starting word again gives $`t+1`$ errors, this time in the other direction.

These are applications of the [two forced sets](https://github.com/amcnamara/research-complexity/blob/58cd61a82e92c7b8fd6cdb6340984c971c6802fe/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/height.md#finding-simple-representatives-on-the-two-forced-sets). For a quantitative estimate count incidences between the $M$ minimal ones of $C$ and their supersets of weight $`a+t`$. The number of distinct supersets is at least

```math
M\binom{N-a}{t}\bigg/\binom{a+t}{t}.
```

Indeed a superset contains at most $`\binom{a+t}{a}`$ candidates. Each such superset must contain a minimal one of $R$. Each minimal one of $R$ has size at least $a$, so it covers at most $`\binom{N-a}{t}`$ of these supersets, by retaining any $a$ of its bits. Cancel this positive factor. We obtain

```math
u(R)\binom{a+t}{t}\ \ge\ M . \qquad (1)
```

No approximation circuit and no common choice of a forced bit is assumed.

## Applying the count to opposite boundaries

Recall that $`n=N+1`$, $`N=a+d`$, $`a=\sum_i(b_i+1)`$ and $`d=\sum_i b_i`$. At $`w=0`$ the guard is $C$, which requires every local majority. Its minimal ones have exactly $`b_i+1`$ bits in each block. There are $`M=\prod_i m_i`$ of them, with $`m_i=\binom{k_i}{b_i}`$. Each maximal zero has all blocks full except one block $i$ with $`b_i`$ ones, giving weight $`N-b_i-1`$.

At $`w=1`$ the guard is $J$, which requires at least one local majority. Its minimal ones have exactly one passing block, containing just the required $`b_i+1`$ ones, and all other blocks empty. None passes $C$ since $`r\ge2`$. This contributes $`S=\sum_i m_i`$ more minimal ones of $G$, now including $w$. By self-duality $`u(G)=v(G)=M+S`$. This gives the displayed price at height zero.

Set $`b_*=\max_i b_i`$. For $`1\le t\le d-b_*`$ we have $`N-b_i-1\ge a+t-1`$. Every minimal one of $H$ restricted to $`w=0`$ is a global minimal one there, since no predecessor can change that zero to one. Apply (1). Then apply it again with $`H^*(w,x)=1-H(1-w,\mathbf 1-x)`$. Complementing the cube reverses chains and swaps the directed errors because $`G^*=G`$. Hence $`t(G,H^*)=t(G,H)`$, and $`u(H^*)=v(H)`$. Thus

```math
m(H)\binom{a+t}{t}\ \ge\ M .
```

The ratio $`\binom nt/\binom{a+t}t`$ is at least $`n/(a+t)`$ by the product formula with $`t\ge1`$. Since $`a+t\le n-1`$, this ratio is strictly above $`1+1/n`$. The price at $H$ therefore exceeds $`M+M/n`$.

Here $`M/n>S+1`$. For details, $`n\le r^2`$, $`S+1\le2r2^K`$, and $`r\le2^{r/4}`$ for $`r\ge16`$ by induction. Hence $`n(S+1)\le 2^{3r/4+K+1}\le 2^r\lt3^r\le M`$.

## When the height factor alone suffices

Even the single coefficient $`\binom{n}{d-b_*}`$ exceeds $2M$. To see this, omit one block of largest size and omit $w$. Choose $`b_i`$ positions in every remaining block. In each of $`\lfloor(r-1)/2\rfloor`$ disjoint pairs of remaining blocks $`i,j`$ also allow the alternative counts $`b_i-1,b_j+1`$. These choices give different sets of the same size $`d-b_*`$. The ratio of the alternative count to the original count in that pair is

```math
\frac{\binom{k_i}{b_i-1}}{\binom{k_i}{b_i}}
\frac{\binom{k_j}{b_j+1}}{\binom{k_j}{b_j}}
=\frac{b_i}{b_i+2}\ge\frac13 .
```

The omitted factor was at most $`2^K`$. Thus the coefficient is at least

```math
\frac{M}{2^K}\left(\frac43\right)^{\lfloor(r-1)/2\rfloor}
\ \ge\ \frac{M}{2^K}\left(\frac43\right)^{4K}
\ \gt\ \frac{M}{2^K}3^K\ \gt\ 2M .
```

For $`t\ge d-b_*`$ the sum alone is therefore strictly above $`1+M+S`$. Every $`H\ne G`$ has positive height, completing the optimization.

## Asymptotic size

On the [all-length choice](switch.md#lengths-and-exponents), each central coefficient is at least $`2^{k_i}/(k_i+1)`$, by averaging over the $`k_i+1`$ coefficients. Hence

```math
P(G)\ge M\ge 2^{n-1}(K+1)^{-r}
      =2^{n-O(n\log\log n/\log n)} .
```

Every guard on $n$ inputs satisfies $`P(G)\le1+2^n`$ just by taking itself. Consequently our price has the largest possible limiting value of $`\log_2 P(G)/n`$, namely one. No claim is made that it maximizes the price itself at finite length.
