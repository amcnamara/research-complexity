# Exact comparison with the redraw average

**MINIMALITY · decoder · finite evidence.** Fix $N$ independent uniform binary rows of length $K$. Each receiver $j$ obtains each row independently with probability $p_j$, independently also of the rows. Use $T$ for the probability that all $L$ receivers span. For $R$, keep the masks but share only rows received by **all** receivers. Draw all other received row occurrences independently. This is the proposed lower bound in [Tsimbalo, Tassi and Piechocki, v3, Theorem 3.1, (17)–(19)](https://arxiv.org/pdf/1709.05477v3#page=5) with their erasure probabilities $\epsilon_j=1-p_j$. We compare $T$ to $R$, retaining the actual common-row count.

[The earlier six-receiver obstruction](../sb-volume/decoder.md#the-fixed-pattern-product-inequality-fails) at `ac8651399a47642063aac504e54cbd8fb1a58969` has $N=4$, $K=2$ and six receivers of two rows each. At the specific pattern of all six pairs, the true probability is zero and the redraw gives $729/262144$. Even **before** averaging over the numbers of rows, the direction reverses on averaging the patterns with the same counts and common count.

| Common count | Number of patterns | True conditional mean | Redraw |
|---|---|---|---|
| 0 | 43746 | $24489/466624$ | $729/262144$ |
| 1 | 2904 | $57/484$ | $3/256$ |
| 2 | 6 | $3/8$ | $3/8$ |

## Counting formula

Let $m_j$ denote the row counts and $u$ the size of their intersection. Conditional on these numbers, all compatible masks have the same weight for every choice of $p_j$ for which the conditioning is defined. Each individual mask has unconditional weight $\prod_j p_j^{m_j}(1-p_j)^{N-m_j}$. Work directly with mask counts, so that impossible outcomes at the endpoints need no conditional probability. If some $m_j\lt K$ both probabilities vanish.

For fixed counts let $B_a$ be the sum of true success probabilities over masks that include the first $a$ rows for everyone. Extra common rows are allowed. Let $r$ be the rank of those $a$ rows. In the quotient by their span, the remaining $n=N-a$ rows are independent uniform vectors of dimension $d=K-r$. For a realization $X$ of this one shared residual matrix, let $b_s(X)$ count spanning subsets of $s$ rows, counting positions separately. Then

```math
B_a=\sum_r\Pr[\mathrm{rank}=r]\ \mathbb E_X\prod_j b_{m_j-a}(X).
```

The product counts actual choices since the extra masks are free given the compulsory rows. For counting all masks use $A_a=\prod_j\binom{N-a}{m_j-a}$ instead. Apply to either sequence the same inversion

```math
I_u(B)=\binom Nu\sum_{a=u}^{\min m_j}(-1)^{a-u}\binom{N-u}{a-u}B_a.
```

Choose the common $u$ rows, then exclude any additional all-receiver rows by inclusion-exclusion. The number of masks is $I_u(A)$, equal to (18). When positive, their true mean is $I_u(B)/I_u(A)$. The redraw mean, using the rank of $u$ compulsory rows and writing $s(b,d)$ for the full-rank probability of $b$ fresh rows of dimension $d$, is

```math
\sum_r\Pr[\mathrm{rank}=r]\prod_j s(m_j-u,K-r).
```

One new row increases rank $i$ in dimension $d$ with probability $1-2^{i-d}$. This gives both rank distributions, including the zero-dimensional case. Summing each conditional mean times the mask count and individual mask weight gives the desired two averages.

## Replay

[The exact calculation](counts.py) groups matrices only by row permutation for the subset counts. It separately enumerates all ordered matrices for the true averages below. With $N=4$, $K=2$ the following are unconditional differences.

| Reception probabilities | $T-R$ |
|---|---|
| Six copies of $1/2$ | $1481540039949375/144115188075855872$ |
| $1/4,1/2,3/4$ | $28201689/4294967296$ |
| $1/3,1/2,2/3,4/5,1,2/7$ | $292206334436563/36707059630080000$ |
| $0,1,1$ or $1,1,1$ | $0$ |

For $1\le N\le6$, $1\le K\le\min(N,3)$, $3\le L\le6$ and all feasible sorted count vectors with $m_j\ge K$ and each feasible $u$, there were 4675 strict positive differences and 2663 equalities. Sorting removes receiver permutations only. This proves the averaged inequality on this grid for arbitrary reception probabilities by nonnegative weighting. It gives no general sign proof outside that grid.
