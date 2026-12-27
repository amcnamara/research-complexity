# Leading term for channels away from both endpoints

Here is a complementary estimate to the [uniform large-budget bound](tails.md). Suppose that $0\lt\eta\le p_i\le1-\eta$ for all $L\ge3$ receivers. Put $S=2^K-1$, $g=\prod_i p_i$, and

```math
A_{ij}=1-\frac{p_i+p_j-p_ip_j}{2},\qquad B_{ij}=1-\frac{p_i+p_j}{2}+\frac{p_ip_j+g}{4},\qquad A_*=\max_{i\lt j} A_{ij}.
```

These letters denote numbers here, distinct from the mask events in the other estimate. Then

```math
\left|T-R-S\sum_{i\lt j}\left(A_{ij}^N-B_{ij}^N\right)\right| \le\left(\binom L2 S^2(S-1)+\binom L3 S^3\right)\left(A_*-\frac{\eta^3}{2}\right)^N . \qquad (1)
```

In particular for fixed interior probabilities, dimension and receiver count the gain is asymptotic to $`S A_*^N`$ times the number of pairs attaining the maximum. The two least reliable receivers give a maximizing pair. Indeed $A_{ij}-B_{ij}=(p_ip_j-g)/4\ge\eta^3/4$. In contrast with the uniform result, (1) identifies how quickly the gain decays.

## Proof

Use only independent transmissions and [the two occurrence laws](fibers.md). In either law let $F_i$ denote receiver failure and $a_i$ the number of nonzero linear forms missed by receiver $i$. A form is missed if it vanishes on all received rows, so $F_i$ is exactly $a_i\ge1$.

First approximate the probability of no failures by

```math
1-\sum_i \Pr(F_i)+\sum_{i\lt j}\Pr(F_i\cap F_j).
```

This overestimates by at most $\sum_{i\lt j\lt k}\Pr(F_i\cap F_j\cap F_k)$ by the first Bonferroni bounds. For each triple choose one nonzero missed form at each receiver. On one transmission the probability of satisfying these requirements is at most

```math
\frac{1+(1-p_i)(1-p_j)(1-p_k)}{2}=A_{ij}-\frac{(1-p_i)(1-p_j)p_k}{2}\le A_*-\frac{\eta^3}{2}.
```

When anyone among the three receives, at least one nonzero form must vanish. Sum over the $S^3$ choices after raising this to the power $N$.

Next replace each pair probability by $\mathbb E a_i a_j$. This also overestimates. The excess is at most the expectation of

```math
\binom{a_i}{2}a_j+\binom{a_j}{2}a_i .
```

Indeed if both counts are positive, expand the inequality after writing them as one plus nonnegative integers. If either vanishes there is equality. When two different forms are prescribed at receiver $i$, reception there now imposes two independent binary conditions. The one-transmission probability is at most $A_{ij}-p_i/4$ since we can use the bound $1/4$ whenever $i$ receives, $1/2$ when only $j$ receives and one otherwise. This is at most $`A_*-\eta^3/2`$. The two choices of doubled receiver together have $S^2(S-1)$ terms. [Tails.lean](Tails.lean) checks both pointwise overcount inequalities.

All single failure probabilities are unchanged between laws. For a pair of distinct forms, the two miss requirements have identical probabilities in both laws, even on a shared row. For the same form at both receivers the actual probability per transmission is $A_{ij}$. In the redraw, when both receive but someone else misses the probability of simultaneous vanishing falls from $1/2$ to $1/4$. This gives exactly $B_{ij}$. Independence across transmissions proves the proposed leading difference. Each overestimate belongs to the same interval from zero to the right hand side of (1), so the difference of errors is bounded by that interval's length.

[tails.py](tails.py) checks this estimate against exact probabilities and evaluates a larger unequal-channel instance where the error is smaller than the leading term.
