# Which budgets the obstruction reaches

The exact reading formula [(7)](advantage.md) depends on the matching length $l$, whereas the [displayed product](product.md) costs order $`de=tqm^2`$. Here are two tests of the cost gap. Both retain the measured allocation and crossed slacks on all bank pairs.

## The original price scale with fewer selectors

Use $`m=\lfloor n/3\rfloor`$ and $`t=q=\lfloor\sqrt{\log_2 n}\rfloor`$. The data still use $`e=\Theta(n^2)`$ independent prices and $`D_*=\Theta(D)`$ for $`D=n(n+1)/2`$. In [the fixed-gap version](rewiring.md) we have

```math
        G=\Theta(D\log D),\qquad
        \Gamma_l=\Theta((\log n)^{-1/4}).
```

Thus actual counting cost permits asymptotically hidden readings when both banks vary on the **entire** array of these shapes. The advantage tends to zero even with one fixed backward line per slot. The limitation is $`el=\Theta(n^2\sqrt{\log n})`$. A fixed advantage would not have sufficed to exceed counting here. In particular the proportions in the [balanced parent example](https://github.com/amcnamara/research-complexity/blob/5c656217e2a859aea5b65923c7c8701a2c3900ef/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/cuts.md) have not been tested at this cost.

For comparison every exact signed graph for the unmodified product on all prices requires at least $`e\log_3(d+1)`$ maxima. Set all marker prices negative with $`-u_{ia}-v_{jb}`$ distinct over $ij$ at each $ab$. Vary each $`x_{ab}`$ independently among the $`d+1`$ open intervals between these thresholds, including the two end intervals. Rechoose addresses to tie every option. Each change of interval changes a visible data bit on a uniquely specified option. The resulting $`(d+1)^e`$ faces are distinct, since the face section at an address unit is the unique winning point of that option. A fixed ternary record in the homogeneous graph determines the directional derivative in every direction, by following strict branches and taking maxima of derivatives at ties. This derivative is the support of the exposed face, so at most $`3^G`$ faces occur. The same bound works with $`\nu`$ fixed negative in the optional-bit modification. This is the [sprint face-count principle](https://github.com/amcnamara/research-complexity/blob/21fa79da8f5ecacbc928bea36af0e276723ac384/programs/geometric-complexity/sprints/cost-of-cancellation/SPRINT.md) applied to this tractable product. It leaves a gap between the lower and upper costs.

## Balanced banks in a binary product within a constant factor of minimum

Give each tetrahedron its own marker prices $`u_{ijab},v_{ijab}`$, keeping the same shared data price $`x_{ab}`$ and address prices. The flagged option $ij$ receives the sum of the corresponding $e$ local rewards. Option $`i0`$ can select any subset of the left markers of option $`i1`$ and no other bits besides its own address. This is an all-real support of a **binary** hull. All marker coordinates have independent effects at real prices.

At the tests repeat $`u_{ia}`$ on every copy with the same $ia$ and repeat $`v_{jb}`$ on every copy with the same $jb$, as in (2). Use the same address prices. The tested vertices still depend only on the designated rows. A wrong bit costs $`P/m`$ on each of $m$ positions. Thus [equation (3)](product.md) holds with exactly the same constants, and the nondata gradients are additive in the two banks. In particular no private copy of $X$ is used.

For an all-price implementation, choose one representative field per repeated group. Let $L$ be the least absolute representative magnitude, $B$ the largest absolute data price and $E$ the largest absolute difference of a marker and its representative. Use

```math
                     \mu=[L-E-(t+1)B]_+ .
```

Compute the counts and their thresholds from the representatives only. In (5) replace the explicit marker sums in $`W'`$ by the sum over groups of the positive part of the **sum** of all marker prices in the group. On $`\mu\gt0`$ all copies have their representative sign and magnitude greater than $`(t+1)B`$. The aggregate marker expression is then exactly the total reward of all positive markers. The proof of (5) is unchanged, including the case $`\mu=0`$. Every local tie of the product is retained by the all-price support identity. On the tests $`E=0`$, the margin is strictly positive, and arbitrary ties in its computation have zero reverse incidence. The new group sums have strict signs and zero data slopes. No-flag choices have zero data slopes too. Consequently the full line and assignment analysis of (7)–(11) holds without change.

The dimension is $`D_{\rm bin}-1`$, where $`D_{\rm bin}=2de+e+d+t`$. The proof uses address differences and, inside each option, the two independent marker differences and a local alternating difference for the shared data direction. Every redesigned signed graph for this binary support has $`G\ge D_{\rm bin}-1`$, since all its gradients lie in a translate of the span of its raw gap rows. A uniform finite scalar error on real prices gives the same conclusion by homogenization. Computing $E$ costs at most $`4de`$ maxima by one absolute value per copy and a tree maximum. The local tetrahedra cost $`3de`$, and no-flag terms at most $te$. Including all remaining maxima gives

```math
             G\le7de+te+e(t+q)+O\big((t+q)m+e+d+t\big).
```

At balanced sizes this is at most $`7/2+o(1)`$ times the minimum over **all** exact signed graphs. Every private price represents an actual independent marker of a tested local pair. The larger dimension is essential to this particular minimum comparison. Here $`D_{\rm bin}=\Theta(n^4)`$, while the original correlation price dimension is $`\Theta(n^2)`$. In the original dimension with all three sizes balanced, our supplied graph still has $`\Theta(n^4)`$ maxima. None of these controls disproves a counting-scale obstruction in that regime.
