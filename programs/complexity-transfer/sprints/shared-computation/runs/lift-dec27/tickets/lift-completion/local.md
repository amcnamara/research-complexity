# Normalizing actual matches with local information

[Ambiguity and legal labels](ambiguity.md) · [History certificates](history.md)

The distinction in (19) matters. A label might be legal on a pair even though none of its copies is active there. Here is a sufficient condition that gives a **nonnegative assignment on the active physical copies themselves**. The proof allows a separate amount of ambiguity at each terminal, with no bound on how many copies of the same label can match. The cost is real rank, and the result is exact.

## Lists of possible total weights

Let rectangles $`C_1,\ldots,C_L`$ cover the product. Give each a nonnegative score matrix $`W_j`$ supported on $`C_j`$, with total $`M=\sum_j W_j`$ strictly positive at every pair. Let $`r_j`$ be the real rank of $M$ **restricted to** $`C_j`$, omitting empty rectangles. Suppose there are $`t_j\ge1`$ pairs of positive functions on the two sides of $`C_j`$ such that

```math
M(x,y)\in\{a_{j,i}(x)b_{j,i}(y):1\le i\le t_j\}
\qquad ((x,y)\in C_j).
\qquad (28)
```

They only have to supply a list containing the right number. No player has to identify which entry is right, and the lists at different terminals need not agree. This includes lists of row guesses and column guesses combined by taking the unused factor to be one. It can allow many more than $`t_j`$ distinct numbers in **every** row and column, even locally. For example on a rectangle where $M$ is itself a positive product one needs a single prediction.

Then normalization $`Z_j=W_j/M`$ has rank sum at most

```math
\sum_{j=1}^L \mathrm{rank}(W_j)\,F(r_j,t_j),
\qquad
F(r,t)=\sum_{k=1}^t\binom tk\binom{r+k-2}{k-1}
\le 2^t\binom{r+t-2}{t-1}.
\qquad (29)
```

All support and nonnegativity conditions hold on the actual matches. For a proof, fix a nonempty $`C_j`$, omit its index and take all operations entrywise. Write $`D_i=1/(a_i b_i)`$, of rank one. On that rectangle the product $`\prod_i(1-M D_i)`$ vanishes at **every** entry. Therefore

```math
\frac1M
=\sum_{\varnothing\ne I\subseteq[t]}
(-1)^{|I|+1} M^{|I|-1}\prod_{i\in I}D_i .
```

Each product of the $`D_i`$ has rank one. The entrywise power $`M^{k-1}`$ has rank at most $`\binom{r+k-2}{k-1}`$ by expanding a factorization of rank $r$ into monomials of degree $k-1$ in its row factors. At $k=1$ the power is the all-ones matrix. Multiply by $`W_j`$ and extend by zeros from the rectangle, preserving the rank bound. Summing gives (29). When all predictions use just one side, the smaller binomial bound in (18) applies on each rectangle separately.

For unit scores and polynomial $L$, (16) now forces at least one terminal to require $`\Omega(N/\log N)`$ predictions in the linear regime with constant rejection. For $L=O(N)$ this becomes $`\Omega(N)`$ since $`\max_j r_j\le L`$ and $`\log_2 F(O(N),o(N))=o(N)`$. Thus even one product prediction per terminal can fail badly despite unlimited local computation by both parties. This lower bound applies to the minimum list lengths separately for each terminal, with arbitrary positive real factors.

## Few labels and arbitrarily many repeated copies

Write $`m_i`$ for the number of matching copies of label $i$ on the pair, and $p$ for the maximum number of labels with $`m_i\gt0`$. To normalize inside one label, suppose (28) holds on each copy for the **local count** $`m_i`$ of that copy's own label using at most $t$ predictions. We do not need a prediction on any pair where that copy is absent. Set

```math
U_j=\mathbf1_{C_j}/m_{i(j)}
\quad\text{on }C_j,\qquad U_j=0\quad\text{elsewhere}.
```

The proof of (29) applies locally on each $`C_j`$, since $`m_{i(j)}`$ is positive there and has rank at most $L$. Hence $`b_0=\sum_j\mathrm{rank}(U_j)\le L F(L,t)`$. Now $`M'=\sum_j U_j`$ is exactly the number of active labels, an integer between one and $p$. Apply (18) with $`W_j=U_j`$ to get a nonnegative assignment supported on actual copies, with

```math
R\le b_0\binom{b_0+p-1}{p-1},
\qquad \log_2 R=O(pt\log_2(2L))
\qquad (1\le p,t\le L).
\qquad (30)
```

This gives every active label equal total weight and splits its share equally among the matching copies. The signs in the polynomial expansions concern only the proof of the ordinary rank bound.

For polynomial $L$ in the linear regime one needs $`pt=\Omega(N/\log N)`$. For example if every terminal has a constant-length list of predictions for its own label multiplicity, even $`\Omega(N/\log N)`$ **different labels** must match on some pair. This improves the conclusion of (19) under the local hypothesis and supplies actual copies. If no such bound on the predictions is available, (19) still gives a legal rail. If the matched copies are the suffix certificates in the [history test](history.md), the same calculation requires $`pt=\Omega(N/(q+\log_2(s+1)))`$.

## Localizing a failure of prediction

Here is a consequence using just the two one-sided lists. Again use unit scores. In $`C_j`$ call a row easy if the total count $M$ on that row of $`C_j`$ takes at most $a$ values. Define easy columns in the same way. If every pair of $`C_j`$ is on an easy row or an easy column, supply the union of these lists using arbitrary positive padding on the other lines. This gives (28) with $`t_j\le2a`$. Thus in the polynomial case, for a sufficiently small constant times $`N/\log N`$ as $a$, there is a **single terminal and matching pair** such that the row and column through the pair both see more than $a$ different total counts within that same terminal. The conclusion holds with a small constant times $N$ when $L=O(N)$. Neither raw proof-history counts nor disjointness of incoming gate rectangles is needed.
