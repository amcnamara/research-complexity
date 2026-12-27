# The host can also have uniform expansion

In the [matrix construction](networks.md) one can require a simple cubic host of **exact** girth $g$ and edge expansion at least $`10^{-5}`$ without changing the asymptotic size bound. This is about chosen hosts. It does not route the reduction into each prescribed host. In particular the [binary rank criterion](proof.md) is equivalent to the uniform physical girth lower bound even when testing that lower bound only on this expanding host class.

More generally take any connected finite simple graph of minimum degree two, maximum degree three, girth at least $`g\ge3`$, and $m$ edges. We give a completion with $`O(m+2^g)`$ vertices, keeping a subdivision of the entire original graph. Copy each assigned host edge value along its subdivided path, put zero on the new edges, and give the new vertices zero charge. This preserves all old defects and creates no new ones. Public charge adjustment along paths remains available.

## Preparing the graph

Subdivide each edge at least twice. On one long subdivided edge add a permanent chord between two internal vertices $`g-1`$ steps apart, each at least four steps from either end of the original edge. This gives a cycle of length $g$. The subdivided graph before the chord has girth at least $`3g`$, so a shorter alternate path is impossible. Choose the length before adding the chord to leave an even number $`Q\ge144\cdot2^g`$ of degree-two vertices, using only $`O(m+2^g)`$ vertices in total. Call these degree-two vertices ports. The graph $B$ with the chord has order $v$.

Every degree-three vertex can be assigned a private adjacent port. For each original degree-three vertex choose the first port on one incident path. For the two chord endpoints take their outside path neighbors, away from the intervening segment. These choices are distinct by the subdivision lengths. Thus $`Q\ge v/2`$. On **either** side $U$ of a cut of size $d$ in $B$, at most $d$ of its degree-three vertices can have their assigned port across the cut, so

```math
|\{\text{ports in }U\}|\ge (|U|-d)/2. \qquad (1)
```

Consider the uniform distribution over port perfect matchings giving a simple graph of girth at least $g$. This set is nonempty by the [matching switch used in the matrix construction](networks.md#cubic-completion). The existing chord remains in $B$, so the final girth is exactly $g$.

## Conditional estimate for a partner

After any prescribed $j$ disjoint pairs have been exposed with positive probability, the chance that a specific remaining port $x$ is paired to a specified other port $y$ is at most

```math
\frac{1}{Q-2j-12\cdot2^g}
\qquad (2)
```

when the denominator is positive. In any completion containing $xy$, choose an oriented unexposed matching edge $ab$ with both endpoints outside the two balls of radius $`g-1`$ around $x,y$ in the completion. There are at least $`Q-2j-12\cdot2^g`$ choices, counting at most two excluded orientations per vertex in the balls. Remove $xy,ab$ and insert $xa,yb$. The old matching edges are distinct, and an alternate path between the ends of either removed edge has length at least $`g-1`$. A new short cycle using just one new edge contradicts the ball test. One using both would need those alternate paths or the two crossed paths, also long. Simplicity and the prescribed pairs persist. The resulting matching determines $a,b$ as the partners of $x,y$, so the switch is injective on completion-choice pairs. This proves (2). It applies at every history of an adaptive exposure with the next port determined by previous partners.

## Excluding small boundaries

Put $`\epsilon=10^{-5}`$. A set of size $`s\le v/2`$ with final boundary below $`\epsilon s`$ must have at most $`\epsilon s`$ edges in its base boundary. Connectedness requires $`s\ge 1/\epsilon`$ for a nonempty such set. The number of candidate sets at size $s$ is at most

```math
2\sum_{j\le\epsilon s}{|E(B)|\choose j}
\le 2\left(\frac{2\mathrm e v}{\epsilon s}\right)^{\epsilon s}.
```

Indeed in a connected graph the cut edges determine the set up to complementation by propagation from one vertex. For either binomial sum used here the inequality $`\sum_{j\le r}\binom{L}{j}\le(\mathrm e L/r)^r`$ for $`0\lt r\le L`$ follows by evaluating the binomial theorem at $`r/L`$.

For a fixed candidate let $T$ be the side with fewer ports, and $t$ their number. By (1),

```math
(1-\epsilon)s/2\le t\le\min(s,Q/2).
```

Reveal partners of ports from $T$ for $`l=\lfloor t/4\rfloor`$ steps, each time choosing a remaining port there in fixed order. There are enough since each step consumes at most two. At each step (2) gives conditional probability at most $`3t/(2Q)`$ of an internal pair. Indeed $`2j\le Q/4`$ and $`12\cdot2^g\le Q/12`$. With $`z=s/v`$ this probability is at most

```math
\min(3/4,3z)\le (9/10)z^{1/10}.
```

The last comparison is tightest at $`z=1/4`$, where $`4^{1/10}\lt6/5`$. A bad cut permits at most $`\epsilon s`$ crossing steps. Union bound their possible positions and use $`l-\epsilon s\ge s/10`$ to bound the bad probability for this candidate by

```math
\left(\frac{2\mathrm e v}{\epsilon s}\right)^{\epsilon s}
\left((9/10)z^{1/10}\right)^{s/10}.
```

Combining the two estimates gives probability at most

```math
2\left[(2\mathrm e/\epsilon)^{2\epsilon}(9/10)^{1/10}z^{1/100-2\epsilon}\right]^s
\le 2(0.99)^s
```

at size $s$. For example $`\log(2\mathrm e/\epsilon)\lt14`$ and $`\log(9/10)\lt-0.105`$ suffice with natural logarithms. Summing from $`s=100000`$ gives less than one. A completion of the required expansion therefore exists.

The comparison is with [Hermon, Sly and Sousi, Proposition 1.2 and Theorem 6.1](https://arxiv.org/pdf/2008.08564#page=34), which analyze a uniform added matching on the whole vertex set under bounded degree and a component-size condition. Here only designated ports are paired, and the law is conditioned on simplicity and a prescribed girth bound which may grow. Estimate (2) deals directly with that conditioning. This is a hand proof.

## Consequence at fixed girth

For each integer $`g\ge3`$ let $`\Gamma(g)`$ be the supremum of $`b/m`$ over nonempty subcubic bipartite graphs of girth at least $g$, where $b$ is their matching number minus binary biadjacency rank. A cycle of length the smallest even integer at least $g$ has deficit one, so $`\Gamma(g)\ge 1/(g+1)`$. For each fixed $g$, every sufficiently large expanding source has minimum physical host size

```math
\Theta_{\rho,M}\bigl(n/\Gamma(g)\bigr)
```

among hosts of exact girth $g$ and expansion at least $`10^{-5}`$. The constants in the order bound are uniform in $g$, while the threshold on $n$ may depend on $g$. Indeed the lower bound uses $`b(H)\le 2N\Gamma(g)`$ in [equation (1) of the equivalence](proof.md). For the upper bound choose one matrix within a factor two of the supremum and take $`n\ge\max(2^g,b)`$ for this matrix. Apply the [network construction](networks.md#opening-the-marked-edges) and the completion just proved. This conclusion concerns how large a host is needed for the reduction and provides no upper bound on its rectangle DAG complexity.
