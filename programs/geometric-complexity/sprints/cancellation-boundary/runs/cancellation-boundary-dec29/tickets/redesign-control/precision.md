# A half-unit threshold for shared affine witnesses

Use the [same readout](result.md) $`\pi_1`$ and the reduced coordinates $(b,u,z)$ of the independent face. Keep feasibility in the path lift exact. Permit the projection of a witness to differ from its required translation by at most $`\epsilon`$ in $`\ell_p`$ for every vertex, piece and lifted point. The common domains still cover the summand exactly. Denote the minimum cost by $`K_p(\epsilon)`$. The presentation of the sum, its support identity and its actual ties are unchanged. Only the translation certificate is approximate.

Let $`\rho=1-1/p`$, using $`\rho=1`$ at $`p=\infty`$. Let $k$ be the initial visible length. For every $`1\le h\le k`$ and $`M\ge1`$,

```math
K_p(\epsilon)\ \ge\ \max\{m,\ (1-4(4h)^{2\rho}\epsilon^2)2^h\}.
```

For every $`1\le l\le k`$,

```math
K_p\left(\frac{M}{2l^\rho}\right)\le O(m+2^l).
```

The exact $`O(m+2^k)`$ bound always remains available. In particular at $M=1$ and total absolute error $p=1$, every fixed tolerance below $1/2$ preserves the exponential term. At $1/2$ the cost is linear. For fixed $`1\lt p\le\infty`$ and $M=1$, the exponential term has order $`2^{\Theta_p(\min(k,\epsilon^{-1/\rho}))}`$ up to the additive linear cost. For the lower estimate use $h$ as large as possible with $`(4h)^\rho\epsilon\le 1/4`$. For the upper estimate choose $`l=\lceil(1/(2\epsilon))^{1/\rho}\rceil`$ or the exact bound if shorter. Bounded exponents are absorbed by the linear term. At full visibility this gives polynomial cost for sup error at least a fixed positive multiple of $`1/\log m`$, and superpolynomial cost for $`o(1/\log m)`$.

## Why the two metrics differ

**Lower test.** Take the rows $x$ and columns $s$ of the [rank proof](result.md#exact-cost-on-every-mask) on the first $h$ blocks. On each such block apply the direction

```math
(2x_i-1,-1,0,0,2s_i-1,0,-1).
```

Use zeros elsewhere. The first four positions concern the bit and the three exit flags. On the original block $`-u_1+(2s_i-1)b u_1-b u_3\le0`$, attained at all exits zero. Thus the requested sum maximizes this direction. Any path with a wrong bit or either wrong segment choice loses at least one. This leaves all irrelevant ties free. By Hölder, a feasible approximate witness loses at most $`(4h)^\rho\epsilon`$, so its signed state differs from the required sign by at most twice this much. Apply the [mean-square rank bound](rank.md). The dimension lower bound $m$ is unaffected.

The same argument needs only loss at most $`\eta`$ at these specific score tests for every relevant witness. In that model the lower bound is $`(1-4\eta^2)2^k`$ at $h=k$. This is a total score deficit, with no normalization by the size of the direction.

**Upper test.** Use the common prefix domain through layer $l$ as in the exact rule, merging at depth $l$. Thereafter use independent one-state letter choices in the domain. For a fixed target vertex first consider a single index $`j\le l`$.

* Route exactly until layer $j$. At that layer keep the prescribed bit, exit and $s$ values, but split the arc equally over the two possible switches. This makes the physical state uniform. The sole output error for this path is in its $j$th third product, where $Mt$ becomes $M/2$.
* Thereafter split each domain arc equally from the two states using the intended switch, just as after a hidden coordinate. Uniformity is preserved even on visible layers. At the merged final sink only the arc labels matter.

Every step is linear in the lifted domain flow. One can check conservation first on paths and extend by convex combination. Average the $l$ affine rules for different split indices **on that same domain**. This is a single feasible rule. Each of $l$ third coordinates has absolute error at most $M/(2l)$ and all others have zero error. This proves the estimate. On a fractional input the errors can be smaller. No random selection or loosening of flow constraints occurs.

The average is sparse. In prefix layer $i$ the proportions for a previous split, a current split and no split yet after that layer are $(i-1)/l$, $1/l$ and $(l-i)/l$. Each case distributes over at most two physical arcs. Coefficients have denominator dividing $2l$. The exact domain pricing in [the construction](result.md#resources-and-decision) therefore works with $l$ in place of $k$ and $`O(\log(l+1))`$ extra bits per entry. The [checks](checks.py) verify flow and entry errors with integer masses in units of $1/(2l)$.

## Limits

The zero-error comparison transports unchanged through the invertible XOR map. For approximate claims one can transport the norm as well. In unadjusted coordinates each block map and its inverse have bounded absolute row and column sums (at most four), so the asymptotic orders persist with constant changes in tolerance. The numerical threshold $1/2$ here refers specifically to the displayed product coordinates at $M=1$. No claim about approximating the support of the unrestricted mixed hull or enumeration of approximate optimizers follows.
