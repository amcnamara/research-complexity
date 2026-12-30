# One matching readout realizes any finite sequence at sampled levels

**Adverse example for a stronger scalar transfer.** The [number of bars](scalar.md) is only one statistic. Even the entire sequence of homology groups **and maps at sampled levels** can be chosen by the price designer on one fixed small graph. The charge for the list of probes must be kept separate from the charge for one scalar answer.

Fix $`k\ge2`$. Take the first row of a perfect matching matrix of $`K_{k,k}`$. Every unit vector occurs, with $(k-1)!$ completions. Its projected hull is the simplex $`P=\mathrm{conv}\{e_1,\ldots,e_k\}`$. At any signed price $u$, exactly the indices attaining $`\max_i u_i`$ win. All completions of all these indices win, and all their convex combinations in the hull. Nothing below changes the scalar function, even at a tie.

## Statement

Let $`Y_1\subseteq\cdots\subseteq Y_m`$ be any nonempty finite list of simplicial complexes on these same $k$ vertices, each containing all singletons. Repeated stages are allowed. Let $q$ count distinct nonsingleton faces that are inclusion-maximal in at least one stage. There is one list $W$ of $k+q$ unit infinity-norm prices with unique **projected** winners such that, at the fixed times

```math
t_j=\frac{1}{2k\,3^{m-j}},
```

the fully covered face complex $`X_{t_j}`$ of (3) is exactly $`Y_j`$ under the standard simplex labeling. Consequently the restriction of the price nerve persistence to the $m$ times is isomorphic on homology to that of the specified sequence, in all degrees. This follows by the natural identifications in [the face argument](scalar.md#why-exponentially-many-possible-subsets-still-give-a-face-bound). The nerve itself has prices as vertices. No simplicial isomorphism to that nerve or constraint on extra intervals between sampled levels is asserted.

## Proof

Use one price $`e_i`$ for each vertex. For each of the $q$ faces $F$ let $a$ be its first stage as a maximal face. Pick $`v\in F`$ once. Add the price with entry one at $v$, entry $`1-t_a`$ on $F$ away from $v$, and zero elsewhere. Its support is one. The list, marks and times are fixed before making any observations.

If $`G\in Y_j`$, it is contained in a maximal face of $`Y_j`$. The corresponding price covers that entire face at $`t_j`$ since all vertex slacks there are at most $`t_j`$. This includes singleton maximal faces.

If $G$ is missing, it has at least two vertices. Use its barycenter as a simultaneous witness against **every** cap. For a vertex price its slack is at least $1/2$. For a price from $F$ with $G$ not contained in $F$, at least one coordinate of $G$ contributes unit slack before averaging. The result is at least $`1/k\gt t_j`$. If $`G\subseteq F`$, then $`a\gt j`$ by nesting. At least half its coordinates have slack $`t_a`$, giving average at least $`t_a/2\ge3t_j/2`$. This proves noncoverage.

In this example the test tolerates additive error below $`t_j/4`$ in the individual slack evaluations if the sampling time is changed to $`5t_j/4`$. Every covered face has one cap with slack at most $`t_j`$ throughout. Every missing face has a point of slack at least $`3t_j/2`$ against all caps. This concerns the two coverage certificates. To identify a nerve from perturbed slacks one still needs the cover hypotheses.

## Accounting

The input graph with all edges uses $`k^2`$ edge positions. After projection the scalar circuit is just a balanced binary maximum on $k$ raw inputs, with $k-1$ maxima, $2(k-1)$ input slots and depth $`\lceil\log_2 k\rceil`$. These gates are optimal in number even with unrestricted signed affine reuse. To see this, write each maximum as its second input plus the positive part of the difference. After absorbing affine wires, each new positive part uses a single raw linear row plus a bias and a linear combination of earlier positive parts. The output has one further raw row. All gradients on open pieces lie in the translate by that last row of the span of the comparison rows, by induction on gate order. Every $`e_i`$ occurs on an open region and their affine span has dimension $k-1$. Hence $`G\ge k-1`$.

One sum equation and $k$ nonnegativities suffice for $P$ with a point on the negative side. Even after arbitrary common addition the positive lift needs $k$ inequalities by the face bound in [the scalar note](scalar.md#what-this-charges), since $`N(P)=2^k-1`$. The direct circuit and lift take $`O(k\log(2k))`$ indexed bits. In contrast the dense list uses $`O(k(k+q)(m+\log(2k)))`$ bits with the displayed times. The smallest separation may be exponentially small in $m$. The experiment can carry a long description while the optimum scalar graph and the optimum inequality count stay fixed.

The elementary incidence construction of a Dowker complex already models one complex by a relation between vertices and facets. Here the common ambient simplex, linear slack, one unit price list, fractional points and the maps through multiple times require the coverage and exclusion checks above. This control varies the prices. A prescribed price list on a different target may have additional structure.

[Exact check](simplex.py) enumerates all 114 complexes containing the four vertices, including the full simplex. For all 3,046 nested pairs, with repetitions, it checks that the faces covered by one cap and the faces whose barycenters are covered both give the specified stage at each sample. The largest list has 14 prices. No general realization or minimality assertion is formalized by this check.
