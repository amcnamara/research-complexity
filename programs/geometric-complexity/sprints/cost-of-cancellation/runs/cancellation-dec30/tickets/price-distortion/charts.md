# Charge the price map as part of the same comparison count

ROBUST · Extension of [the joint count](tube.md) · No independent verification

One fixed affine reading decoder is sufficient for the earlier bound. A nonlinear change of prices can also transfer it if one pays for the comparisons in the price map and in any score correction. **No correspondence between individual readings is required here.** A scalar identity on the normalized logical grid suffices. No accuracy between grid points is assumed.

## Assumptions

Keep $`n,t,m,d,J,N=d+p,s`$, the normalized logical prices $w(z)$ and the prefix arrays of [the joint count](tube.md#statement). In particular $`s>2J f_N`$ is integral. Let $Y$ be any nonempty compact convex display with $`\lVert y\rVert_1\le V`$ for all $`y\in Y`$. A translation can always be folded into the score correction and the final affine output. Fix real $`\lambda>0`$.

A finite signed affine and binary maximum graph with $H$ physical maxima outputs a real price $`P(z)\in\mathbb R^p`$ and a scalar correction $c(z)$. Allow arbitrary real coefficients, biases, reconvergence, fan-out and depth. Suppose for every $`z=u/s`$ with $`u\in[0,Js]^d\cap\mathbb Z^d`$,

```math
\lVert P(z)\rVert_\infty\le D,\qquad
\left|h_Y(P(z))+c(z)-2\lambda h_{C_n}(w(z))\right|\le \rho .
```

Suppose the physical answer $`\Phi(q)`$ approximates $`h_Y(q)+a(q)`$ to error $`\epsilon`$ on all integer prices of radius $B$, with $a$ any finite convex function, and

```math
B\ge\left\lceil D+s/2\right\rceil,\qquad
\epsilon+Vs/2+\rho<\lambda/2 .
```

No Lipschitz assumption is made on $a$ or on the graph. Only the displayed support $`h_Y`$ needs the stated sum-norm bound. The physical graph need not be correct at the real prices $P(z)$. Only integral pairs enter the midpoint comparison. At those pairs the grid promise places $q$ in the physical box. Elsewhere the price map may exceed $D$. The intersection of any fixed branch with the logical box and its price walls is still bounded, since the branch has an affine price on a bounded logical domain.

## Two bounds

1. If $`\Phi`$ uses a graph with $G$ binary maxima, put $`L=G+H`$ for disjoint graphs. More generally use the number $L$ of **distinct** binary maxima in any single graph on separate variables $z,q$ producing $P(z),c(z),\Phi(q)$ with the stated guarantees. Then

```math
(m!)^t\le 2^L\max_{0\le r\le N}\binom{L+2p}{r}.
```

2. If $`\Phi=h_U`$, where $U$ has a real lift with $b$ inequalities and free equations, then

```math
(m!)^t\le 2^H\, 3^{b+p}\sum_{i=0}^{\min(H,N)}\binom{H}{i}.
```

With balanced rows and $`p=O(d)`$, the first bound charges $L$ and the second charges $`H+b\log_2 3`$, each at least $`(1/4-o(1))n^2\log_2 n`$. In either case one can assume the charged total at most $`n^2\log_2 n`$ or the claim already holds. The remaining log binomial cost is then $`O(d\log\log n)`$, using the maximum term times $N+1$ for the sum. The inequalities hold separately for every redesign meeting the promises. A lower bound on the combined cost forces work in the physical answer alone only after bounding the price map cost.

## Proof

Use the same logical coordinates $z=u/s$ and count the same blocks (E), with centers $P(z)$ in place of $`\lambda L^\top F(z)`$ from [the affine proof](tube.md#count-even-very-thin-intersections). There are exactly $`s^N`$ integral pairs per array and at most $`s^r`$ in any $r$-flat. Those two observations used only the length of the price intervals at each fixed $u$, never the variation of their centers.

For the first claim, fix all branch choices in the joint graph **before** intersecting with the closed constraints $`\lVert q-P(z)\rVert_\infty\le s/2`$. The branch region is given by at most $L$ weak inequalities and the chosen expression for $P$ there is affine. Thus the intersection with the logical box and the $2p$ price walls is a polytope. Covering by all branch choices permits ties. On such a polytope $`(\Phi(q)+c(z))/(2\lambda)`$ is affine. At every integral pair this corrected expression differs from $`h_{C_n}(w(z))+a(q)/(2\lambda)`$ by at most $`(\epsilon+Vs/2+\rho)/(2\lambda)\lt1/4`$. The same flat sections, midpoint comparison and slack argument therefore identify the entire array from a selected vertex. Logical walls are slack. At most $`\binom{L+2p}r`$ vertices can be selected in an ambient $r$-flat. Summing the capacities over at most $`2^L`$ branches proves the first inequality. Accessibility of raw inputs and reuse across outputs cause no extra records.

For the second claim fix a branch of the price and correction graph, then a winning vertex $v$ of $U$. Use the same intersection argument on the cone where $v$ wins. The corrected expression is again affine and the same error estimate applies. At a selected vertex within a fixed final flat, record

* the full winning face of $U$ containing $v$,
* which price walls are tight, with three possibilities per coordinate,
* sufficient tight rows of the price graph to complete a spanning set together with the previous tight equations on the flat.

At most $N$ graph rows are needed, since the whole ambient dimension is $N$. The first two records specify all tight cone and price equations on that branch. The last set completes them to determine a unique point. The number of incident vertex-face pairs is at most $`3^b`$ as in [the lifted count](tube.md#what-the-two-representations-pay). Sum capacities for each fixed branch and $v$, retaining the number of faces incident to that $v$. Summing over vertices and then over $`2^H`$ price branches gives the second inequality. No external price oracle, decision procedure for the charts or simultaneous requirement on a list of physical prices enters either argument.

## Where the promise is necessary

Take the four-cycle matching control with scores $r,s'$ on its two matchings and target $`\max(r,s')`$. A point display with constant zero price has an affine answer. A correction equal to the target needs just one maximum and carries the entire nonlinearity. A free correction would lose even the [one-comparison obstruction](maps.md#sharp-error-test-on-a-four-cycle). The joint test charges it.

This argument permits arbitrary real coefficients in one fixed price graph. It does not transfer the bound from unpriced pointwise lookups, nonlinear recodings of witnesses alone or equality only at the ordered corners. The latter all have the same target value, so a constant correction would fit them. As in the [earlier support-call argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/calls.md) at `2051c77f6f7277d7c20c4052f120c6f5c7f22209`, active rows and incidences are counted on one common graph. The additional step here is that the logical prices and independent integer physical prices appear together, and the price graph can move the interval centers before the flat sections are chosen.
