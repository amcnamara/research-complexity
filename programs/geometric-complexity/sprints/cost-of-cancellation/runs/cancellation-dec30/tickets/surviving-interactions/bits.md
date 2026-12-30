# An error list only for equations that will be used

The earlier [fractional price (31)](splits.md) can lose a logarithm by giving a threshold address and row number for every error. A smaller universe suffices. At each scale use only a square minor for the selectors that are still unknown. This allows a bound down to single positions.

With the same definitions and balance, for every integer $`1\le b_*\le q`$,

```math
 \frac{p}{q+1}\,\bar h\,\log_2(q/b_*)
 \le H_F(\mathcal H)
       +O\left(a+\sqrt{\frac{a kG}{b_*}}+L\sqrt{a\Delta}\right).          \qquad (34)
```

On subsets of tuples of permutations as in (31) the last term can again be replaced by $`\Delta`$. One may replace $`kG`$ here by $`\mathbb E_F\sum_I(\dim R_I)^2`$ using (11). No independence between chosen local spaces and the order is needed. Only their descriptions, given the information, must be fixed before the independent sampling.

## Two choices at different times

At the start of each doubling batch $`M`$ use exactly the determinant assignment in (31). In particular its assigned rows and pivot sets $`P_j`$ do not depend on the shift for fixed true prefix, point and permutation. **Do not send the lists yet.**

At scale $`w`$ within that batch the current bin for every position is already known. For each internal midpoint $`j`$ at this scale let $`B`$ be the corresponding parent bin. For each $`l`$ in the batch set

```math
 U_{jl}=\{i\in P_j:u_{il}\in B\}.
```

The decoder knows this set before deciding any half bits at this scale. The assigned square matrix on $`P_j`$ has independent columns on $`U_{jl}`$. Choose a deterministic subset of exactly $`|U_{jl}|`$ of its rows giving an invertible minor there. Include the empty case. This **second** choice can depend on the shift and the decoded bins. It needs no knowledge of which rows are bad. As in (31), all other entries of the threshold vector are known from the bins or will be sent explicitly.

Two lists now suffice for this batch and scale.

* For (12), indicate exact hits only among positions in the current bin of each used midpoint. There are at most $`tm`$ possible entries over the whole batch of size $`m`$. Indeed a position belongs to just one bin at the current scale, and cannot hit a midpoint in another bin.
* Indicate the bad assigned rows among just the new minors. Again there are at most $`tm`$ possible entries because $`\sum_{j,l}|U_{jl}|\le tm`$ at this scale. The rows can be indexed within the deterministic minor, with the minor located by its bin and left label.

Both universes can be enumerated in advance **for this batch and scale**. After the lists, send the nonpivot decisions and at most one additional bit for each bad row in a new minor, by [the same coordinate recovery](Splits.lean). All true right sides now have the raw correction. Proceed to the next scale and then to the next batch as before. Gross savings remain exactly those of (31). We have only reduced the set of equations used to infer them.

## Summing without a logarithm

Use fixed fields for the cardinality of each list and then its index among subsets of that size. For a universe of size at most $`N`$ and a list of size $`r\le N`$, this uses $`O(\log_2(2+N)+\sqrt{Nr})`$ bits including the repairs. For $`r\gt0`$ use $`\log_2\binom Nr\le r\log_2(\mathrm e N/r)=O(\sqrt{Nr})`$. The costs for lengths and rounding sum to $`O(L^3)=O(a)`$ over all batches and scales.

Let $`r_w`$ count entries on both lists over all batches at scale $`w`$. For fixed point and permutation each position has probability at most $`1/w`$ to be a hit. For errors, first count **all** the bad assigned pairs from the original determinant assignment over thresholds used at this scale. Each threshold is a midpoint with probability $`1/w`$. Taking the new minors can only decrease this count, even though the choice of minor depends on the shift. Each originally assigned row serves only one threshold. Thus (11) gives

```math
 \mathbb E r_w\le (a+3 kG)/w .
```

Cauchy–Schwarz over batches and the two lists bounds their variable cost at this scale by $`O(\sqrt{a r_w})`$, since the total universe size is at most $`2a`$. Take expectations, then sum over the geometrically decreasing widths to get $`O(a+\sqrt{a kG/b_*})`$.

Finally, in the bin discrepancy estimate after (31), the sum of $`\sqrt m`$ over the batches is $`O(\sqrt p)`$ by doubling. Thus at each scale the full-grid bound is $`O(t\sqrt{p(2+(q+1)/w)})=O(a/\sqrt w)`$, using $`w\le Q\lt 2(q+1)`$. This sums to $`O(a)`$ even at $`b_*=1`$. The same estimate applies to permutations with the small endpoint correction there. The coupling and all other costs are unchanged. This proves (34).

## Consequences

On the full grid, $`H(\mathcal H)=O(a)`$ and $`\bar h\ge\beta d`$ for any fixed $`\beta\gt0`$ imply

```math
                    G=\Omega_\beta(aq/k).                                \qquad (35)
```

Round $`\max\{1,kG/a\}`$ up to $`b_*`$. If it exceeds $`q`$ the conclusion already holds. Otherwise (34) forces $`\log_2(q/b_*)=O_\beta(1)`$.

In particular, [the source criterion (33)](pools.md) strengthens to

```math
 \begin{aligned}
 H(T)=O(a),\qquad \mathbb E c_u=O(a/(k+L))
 \quad\Longrightarrow\quad
 G=\Omega_\beta(aq/k).
 \end{aligned}                                                           \qquad (36)
```

This is for any $`\beta d`$ independent projected ties or more, with arbitrary starts. The same holds for (16) on such a group and hence also for the full coefficient rank (5). Indeed the information including the supplied pivots costs $`O(a)`$ in (33), and the remaining mean projected rank is at least $`\beta d-o(d)`$. Use (35) with the constant tile factors. This gives a cubic bound at fixed $`k`$, and $`\Omega(D^{3/2}/\log D)`$ at $`k=\Theta(\log n)`$, in both cases allowing $`O(D/\log n)`$ mean cost. We have no general way to select a group with that small a cost.

## Finite check

[The midpoint replay](splits.py) repeats the 20,184 systems of (31) with the second minor chosen before reading erasures. It checks that both address sets fit, that all actual hits lie in the correct bin and that the remaining systems reconstruct every position. The 36,881 pivot hits are the same. The number of extra bit repairs rises from 8,742 to 12,311 because the new minors discard redundancy. The improvement concerns the total cost of locating and repairing failures, with the number repaired bounded by the number listed. The asymptotic subset count is a hand proof.
