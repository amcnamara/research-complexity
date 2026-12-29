# Which words would have to account for an improvement?

Use [the same hard product and orientation](first.md), with $a$ early sites of order $r$ and total honest errors $`E=O_\delta(N/a)`$. Here $N=2^k$ and $S$ is the honest list in reversed coordinates. Use $I$ for the first half by source order and $J$ for the rest. Keep the three quotas of [the square test](sample.md#one-sided-square-inequality) at the full size $`d=|J|`$, **allowing** errors in $J$. This only requires discarding at most $`C_\delta N/a^2`$ words. Indeed discard at $a/256$ errors on either half, then apply the two hit bounds and the one-child estimate. Call the remaining words $G$. Write $`M=|S|`$.

For each $w\in G$ and each of its third-quota positions $u$, form $`t=w+e_u`$. Thus only the **source** is raised. The digit at its paired target is zero, and an alternative with a one at that target is available in $S$ on that same prefix. Write $V$ for the set of these $t$, and $d_t$ for the number of associated words. Then

```math
        |V|\le C N/\sqrt a,\qquad
        \sum_{t\in V}\binom{d_t}2\le a E .                       \qquad (7)
```

In the opposite direction the set obtained by erasing a usable one in $J$ has size at least $`|G|\,|J|/32`$ by lower-end distinctness. The two directions cannot be interchanged without an argument.

**First inequality.** Select just one representation $t=w+e_u$ for each $t$. For each selected representation take all the first two choices $p,q$ in the respective quotas of $w$. Form $`y=w-e_p,\ z=y-e_q,\ v=t-e_p,\ x=v-e_q`$. At fixed $v$ and label $p$ the word $t$ is fixed, so the selected representation makes the middle point unique. At fixed $z$ ordinary lower-end distinctness holds as before. Hence the same charge gives

```math
             |V|(a/64)(|J|/32)
                 \le N(2|I|\sqrt{|J|}+|J|/2).
```

This proves the first estimate. **Second inequality.** For two representations removing $u\lt u'$ at $t$, the latter word has a prediction error at $u$ by [the upper comparison](sample.md#one-sided-square-inequality). This time record the error. From the latter word and the erroneous site it suffices to specify $u'$ to recover the pair. At most $a$ choices suffice. This proves (7). These are distinct ordered swaps of source bits on the actual list.

## A necessary concentration of exchanges

Write $`\lambda=M a^{3/2}/N`$. If $`\lambda\to\infty`$, then for every sufficiently small fixed $`\varepsilon\gt0`$ all but an $O_\delta(\varepsilon)$ fraction of words have the following property, for all sufficiently large orders.

* At least a constant times $a$ third-quota positions $u'$ each admit at least $`\varepsilon\lambda`$ **earlier** choices $u$ with $`w+e_{u'}-e_u\in G`$ giving a representation of the same $t$.
* Each such earlier choice gives a prediction error and an effective zero trial on $w$. In particular the word has $`\Omega(\varepsilon a\lambda)`$ distinct exchange neighbors of this form.

Indeed at each $t$ at most $`1+\varepsilon\lambda`$ representations have fewer than $`\varepsilon\lambda`$ predecessors in the order by removed source. By (7) these contribute at most $`O((1+\varepsilon\lambda)N/\sqrt a)`$ incidences, or $`O((1/\lambda+\varepsilon)Ma)`$. Discarding the words that lose half their quota to these incidences proves the assertion. The earlier quota exceptions have size $o(M)$.

As a check, Cauchy–Schwarz in (7) against $`\sum_t d_t=\Omega(a|G|)`$ gives $`a^2 |G|^2=O((N/\sqrt a)(aE+a|G|))`$. At $E=O_\delta(N/a)$ this recovers exactly the exponent $5/4$. At its boundary $`M=\Theta(N/a^{5/4})`$, most words in the above sense need order $a^{1/4}$ distinct erroneous positions. The same first incidences can be used at most $a$ times each. A fixed fraction of the words must therefore have order $a^{1/4}$ erroneous sites each supporting order $a$ exchanges. To see the last statement, discard the words with more than a sufficiently large constant times $a^{1/4}$ errors by the total budget. Deleting the sites supporting fewer than a sufficiently small constant times $a$ exchanges then deletes at most half the required exchanges on the rest.

Consequently the full $3/2$ coefficient holds if a fixed fraction of the retained words have only $O(a)$ such exchanges per word. More generally, if only $B$ exchanges are allowed per error site, the second inequality of (7) improves to $`BE`$. Then

```math
           |S|/N=O_\delta\left(a^{-3/2}+\sqrt B\,a^{-7/4}\right).
                                                                  \qquad (8)
```

This gives the full coefficient even for $`B=O(\sqrt a)`$. A bound on the **average over the error incidences**, counting sites supporting no exchanges too, suffices in (8). The missing unrestricted step in this method is such aggregate control or another bound on $`\sum_t\binom{d_t}2`$. [The collision list](collision.md) can have many exchanges per error, but it occupies too little of the full chain to settle the average.
