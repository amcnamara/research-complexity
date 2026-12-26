# Splitting the two Hall layers between many circuits

Use the [panel notation](panels.md) including $s,T,Q,\gamma$. All circuits here compute **total increasing** bits on the original board with $`Q\le T/4`$ and at most $`n^{\gamma k}`$ gates. Different circuits can be unrelated, and each is allowed the entire budget. Let $`\pi`$ be uniform on permutations and $H$ uniform on the one-shape Hall negatives at side $n$.

**Two one-sided bounds.** For each such bit $f$,

```math
\begin{aligned}
f(H)=0\ \text{for all }H
&\Longrightarrow \Pr[f(\pi)=1]\le2^{-T/2},\\[0pt]
f(\pi)=1\ \text{for all }\pi
&\Longrightarrow \Pr[f(H)=0]\lt n^{-\gamma k}.                   \qquad (6)
\end{aligned}
```

Thus even an OR of fewer than $`2^{T/2}`$ such circuits cannot separate, since each summand must reject all the negatives. An AND of at most $`n^{\gamma k}`$ cannot separate either. These conclusions charge the budget **per summand**, even giving the final combination for free. The two orientations call for different arguments.

## One branch of an OR

Choose the anchor rows as in [successive assignments](panels.md#successive-assignments) but take their partners from a uniform permutation. Use the same permutation for each successive panel and the eventual completion. Given a history, the next panel is a uniform injection, and the odd cut with the current rank rejects every panel negative. Indeed the board is contained in a rejected $H$ and its rank cannot exceed the current one. By (2) the conditional probability of the odd cut passing on the injection is at most $`1/4`$, with slack.

If $f$ accepts the final permutation then all earlier boards are accepted by monotonicity. At every stage without a strict decrease the odd cut therefore passes. At least $`T-Q\ge3T/4`$ stages must pass. For any fixed list of such stages the conditional estimate multiplies by iterated expectation. A union bound over lists costs at most $`2^T`$, giving

```math
2^T(1/4)^{3T/4}=2^{-T/2}.
```

This argument needs no simultaneous choice of a good panel order for different branches.

## One factor of an AND

Suppose $f$ accepts all permutations and rejects a family of Hall negatives of probability $`\beta\ge n^{-\gamma k}`$. We will keep enough of this family available after **arbitrary** successive assignments of earlier panels. We first fix a few pairs of anchors to control concentration of the two shores.

### Choosing the anchors

Prescribe $`k-h_0`$ rows to belong to the deficient set and as many columns to the allowed set. Choose these by averaging to retain conditional rejection probability at least $`\beta`$. Indeed uniform sets of anchors followed by independent uniform completions have the original law. Pair the anchors arbitrarily to one another. Write $h$ for the remaining deficient size, so the remaining allowed size is $`h-1`$. The two currently unanchored shores have size $`m_0=n-k+h`$.

Let $`\eta=1/512`$. Under the uniform law on the remaining rejected pairs of sets, if some row $i$ and column $j$ have joint inclusion probability above

```math
n^\eta \frac{h(h-1)}{m_0^2},
```

add them as one further anchor pair. The density relative to uniform completions increases by a factor exceeding $`n^\eta`$. Since it never exceeds one, there are at most $`\gamma k/\eta`$ additions. In particular the final $`h\ge k/3`$ eventually. Use $h$ and $`m_0`$ at this stopping point below. Summing the joint bounds over $j$ and dividing by $`h-1`$ shows that each remaining row has marginal at most $`n^\eta h/m_0`$ under the rejected law. Similarly each column has marginal at most $`n^\eta(h-1)/m_0`$. Balancing the two anchor counts kept the residual deficiency exactly one.

### After earlier assignments

Assign one edge on each anchor row to its paired column. After fewer than $T$ panel assignments at most $sT$ other rows and as many columns are fixed. The fraction of the rejected family meeting any such row or column is bounded by

```math
\frac{2sT n^\eta h}{m_0}
=O\left(n^{4/5+33/256+1/512+1/16-1}\right)=o(1).                   \qquad (7)
```

The exponent is $`-17/2560`$. The bound is simultaneous as a deterministic inequality for any prescribed sets of fixed vertices. There is no claim that the rejected family stays uniform after a history.

Consequently among independent uniform choices of $`h,h-1`$ vertices from the still free shores, at least a $`\beta/2`$ fraction give original rejections after adjoining the anchors. To see this, under the original uniform completion law the event of rejection and avoiding all those earlier vertices has mass at least $`\beta/2`$. Conditioning on avoiding them can only increase that lower bound. Choose a panel $S$ of $s$ free rows on which this fraction is still at least $`\beta/2`$ when the deficient rows are drawn inside $S$. Such a panel exists by averaging over uniform panels.

### Force a strict decrease

Take the same positive odd cut at the rank of the current board, variable only on $S$. It rejects at least $`\beta/2`$ of the panel negatives. Each corresponding test board is contained in its original rejected $H$, including at the anchor rows. If the cut accepted every injection, (3) would give rejection fraction at most $`n^{-k/5000}\lt\beta/2`$. Choose one injection it misses. The actual next board contains a permutation and hence has output one. Its rank must strictly decrease.

We can repeat for $T$ panels by (7). This contradicts $`Q\le T/4`$ and proves the second assertion of (6).

## Limits of the combination rule

A monotone outer circuit using only these branch outputs also fails if **each** branch takes a constant value on the positive layer. Keep the branches whose constant is one. For every negative at least one of these must reject, by the order of the output vectors. The AND comparison applies. If each branch is constant on the negative layer, keep those whose constant is zero and use the OR comparison. In particular identical unmodified weight layers do not require a bound on the cost of the outer wiring.

With both layers split, a raw edge already has positive acceptance probability $`1/n`$ and negative rejection probability $`(k/n)(1-(k-1)/n)`$. No dichotomy forcing one of those probabilities below $`n^{-\gamma k}`$ holds in general. An arbitrary decoder of unlimited size on raw edges can of course compute matching. The displayed one-sided estimates alone do not exclude a small positive decoder with both layers split.
