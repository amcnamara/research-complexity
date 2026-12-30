# Negative coefficients must meet actual opposing comparisons

**Strengthening of [(13)](simultaneous.md).** Keep one terminal open cell and a single matching witness for **all** prices below. There is a finite probe list belonging to the chosen chain, fixed before the terminal mask is selected. Use a prefix price $w$ and a small positive perturbation $`w+\epsilon u`$ from the chain, where $u$ is an internal-edge indicator of the prescribed size on the free labels. The list consists of all these probes at all prefixes, including alternative next rows. Thus the list may be large. Its perturbations can be arbitrarily small.

For a legal terminal witness let $`y_{i,+}=\lambda_i-d_i`$, $`y_{i,-}=d_i`$. For either $`\sigma\in\{+1,-1\}`$ use the amount

```math
B_{i,\sigma}(w,u)=(-y_{i,\sigma})_+\frac{(\sigma z_i(w+\epsilon u))_+}{\epsilon}. \qquad (24)
```

There are $`\Omega(\sqrt N/\log(G+2))`$ **distinct indices on this same witness** for which some probe and some sign give

```math
B_{i,\sigma}(w,u)\gt\frac{1}{2048\,G^2\log(2GN)}. \qquad (25)
```

The conclusion holds for every legal terminal witness, with the same exceptional fraction and open-region guarantees as (13) after adjusting absolute constants. Each positive amount requires $`z_i(w)=0`$, because previously strict signs persist. The numerator thus measures a change from zero on the row, and division by $\epsilon$ gives a directional rate. The probes can be taken small enough for the exact one-sided linear formula on every tested ray. This rate is invariant under positive rescaling of the individual hinge with the compensating change to its outgoing coefficients. The rate concerns an actual price variation. The backward coefficient remains the formal one for the fixed terminal witness.

For a synchronized suffix, one endpoint coefficient at the represented column is negative and its opposite row factor is strictly positive. At the same probe (3) has to pay at least this amount in positive terms after normalization, since it equals true nonnegative slack. The row making (25) true can depend on the gate and resolution. A strict crossing on both sides, one prescribed row for all the gates, and a negative jump of the convex output are all stronger assertions.

## The rectangle estimate tolerates small leakage

Use the [notation and external rectangle inequality (14)](simultaneous.md#the-rank-test-for-a-dense-row-set). Write $`L=\log(2GN)`$, $`\tau=1/(1024GL)`$. The rank test there still holds if the nonnegative factorization with $2G$ terms gives entries $P$ on $`E\times\mathcal A`$ satisfying

```math
S\le P\le S+\tau
```

entrywise. To verify this, extend by zero, split each nonzero rank-one factor $`x y^{\mathsf T}`$ into level rectangles $`\{x\ge a\}\times\{y\ge b\}`$ with positive thresholds, and keep only $`ab\gt\tau`$. The split uses area measure on the box up to $`\max x,\max y`$, by integrating the indicator of each rectangle. The integrand over any fixed entry is one on the box up to that entry's two coordinates. Each retained rectangle avoids one-crossing entries since there even the full sum is at most $\tau$.

The whole box has area at most $N$ by domination. The discarded area is at most

```math
\tau(1+\log(N/\tau))\le 12\tau L,
```

by integrating $`\min(\max y,\tau/a)`$ or using the full box if its area is below $\tau$. Hence the retained sum is at least $1-24G\tau L\ge 31/32$ on the three-crossing entries of the rectangle. Apply (14) to the retained pieces and use the upper bound on the $k$-crossing entries to obtain

```math
\frac{31}{32}\mu_3(E\times\mathcal A)\le\frac{400}{k^2}\left(\frac{k-1}{2}+\tau\right)\rho+2GN\,2^{-\delta_0 m}.
```

The column density $\rho$ multiplies the entire first term because the retained entries still vanish off the rectangle. For $k=1001$ the coefficient of $\rho$ is less than $1/4$. The original entropy estimate gives $`\mu_3(E\times\mathcal A)\ge\rho/2`$ for row density at least $3/4$ and sufficiently large column density. This is the same contradiction as before, with absolute constants reduced if necessary. Applying (14) directly to a factor that is merely small on the one-crossing entries would be invalid.

## Keeping one witness across the probes

Fix a proposed set $Z$ for the indices satisfying (25). At a prefix, take those matching columns for which **one** witness obeys the current strict signs and has (24) at most $`\tau/(2G)`$ outside $Z$ for both legs on **all** current probes. The definition is independent of which next row will be drawn. On the quiet rows for $Z$, clipping those indexed legs changes nothing. Clipping all other negative legs adds at most $\tau$ to normalized slack. The resulting nonnegative factorization uses $2G$ terms just as before. Apply the leakage estimate and run the same discounted hit argument for $Z$. Every terminal witness with no large interaction outside $Z$ would certify membership at every prefix, so the same union bound proves (25).

This also strengthens the [individual-rank claim (17)](individual.md). Ignore the initially stable indices as there. On the remaining face use (24) at the transferred probe prices, with the denominator equal to the actual scale multiplying the transferred internal-edge row. Apply the leakage estimate with the smaller matching order in place of $N$ or retain the weaker threshold in (25). The scale is in the smaller coordinates. On the simple odd-path face the transfer puts each edge price on just the first edge of its path.

The argument is exact and by hand. It allows inverse-polynomial slack leakage internal to the proof. It gives no bounded input radius or robustness to an arbitrary error on the original observations.
