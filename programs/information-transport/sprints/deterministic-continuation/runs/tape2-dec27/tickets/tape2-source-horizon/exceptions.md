# Actual exceptions for the shorter reports

Here is a lower bound for the [event of a jointly matching NO](horizon.md#model-and-event) for the specified readers. Its order in the exponent matches the upper bound. In particular an exceptional description can matter even when every raw-bit check at the marker is kept.

Let $r=512p$. Eventually $`2r\lt K`$. Pick the $`r^2`$ edges given by left blocks $`0\le u\lt r`$, traversal indices $`0\le t\lt r`$ and all left digits zero at the site in block $u$. At **every** lift require shift zero at precisely these prescribed parent names, with earlier left digits zero and right block $u+t$. Leave all other choices unrestricted. Additionally require that every one of the $32$ polynomial copy maps have value zero on these $`r^2`$ edges. There is no constraint on other edges for these maps either.

The lists of names are fixed and distinct at each depth and on each map. The number in a list is at most $`k_*`$. With $`m_j`$ the shift bit count at lift $j$ across all three phases, the probability is exactly

```math
2^{-r^2(32q+\sum_j m_j)}
=2^{-\Theta(q^2/l)} . \qquad (11)
```

Indeed $`\sum_j m_j=O(q)`$, $`r^2=\Theta(q/l)`$ and the independent polynomial lists use one piece of the first field chunk each. Coordinates elsewhere which repeat these bits are unrestricted. The marginal has not been conditioned in the conclusion.

For these edges all right digits are zero, and every assignment keeps the copy index $i$. Within one group after the first and one copy index $i$, vary just the $`r^2H`$ raw bits of the indicated rows. Only $r$ left and at most $2r$ right sites are involved. All assignments impose the **same** checks on these differences. Use common point and column conventions for all readers. Differences in the other rows at each such site vanish, irrespective of what other rows the assignment sent there.

For a fixed description the checks are binary linear in the raw data, by characteristic two and constant field multipliers. The number of binary constraints at a site is bounded by

```math
p\lceil H/q\rceil q+2qa\le2pH
```

eventually. All the conditions on this block of positions cost at most $`6rpH\le r^2H/16`$ dimensions. The common kernel has dimension at least $`15r^2H/16`$. Use this independently on disjoint choices of group and copy. In particular the changed edges never rotate to another copy, so keeping the checks is valid simultaneously. A reader using any of these positions as window letters stores them separately from its checks. Those advances depend only on the preceding checked group. Agreement of every check therefore preserves the [whole schedule of advance cells and filtered crossings](schedule.md#traversing-and-reporting), even through halt. No changes are made to the protected description.

Choose $`\lceil32Z/(r^2H)\rceil`$ blocks. There are enough since

```math
Q(B/T-1)=B/(MU)-Q\gg Q,\qquad
r^2H=o(Z),\qquad
\lceil32Z/(r^2H)\rceil=O(Q).
```

Here $`M\le Q^{12.72}`$, $`U\le Q^2`$ and $`Q^{16}=o(B)`$. Thus between $32Z$ and $33Z$ actual positions are available, with common dimension at least $30Z$. From every planted word in the event (11) at least $`2^{30Z}-2^{8Z}`$ distinct resulting inputs are NO after subtracting the entire YES catalogue. This proves the lower bound in (10). There is no assumption about an efficient way to select a NO or replay of unfiltered states.

This cost in exceptions belongs to these particular readers. Pointwise exclusion, or a larger power saving from the same model, needs a separate argument. In particular the failure of simultaneous record matching does not show a fast decision for either input.
