# Only sparse changes to the other flags are needed

One could inflate [the section count](cuts.md) using control words that the matching test has no reason to choose. In particular the spare guard triples of [the routing example](routing.md) may all be kept in a single state. The following stronger necessary condition allows the favorable control words to be chosen **before** counting.

Keep the same scale and designated sites. Put $`D_0=\log_2 b`$, $`J=\log_2 D_0`$. Take

```math
m=\left\lfloor h J^3/D_0\right\rfloor .
```

In the disjoint union of the $t$ logical unit graphs consider every system of exactly $m$ vertex-disjoint simple paths of positive length at most $`\lceil C_0 J\rceil`$, where $`C_0`$ is a sufficiently large **fixed** constant. For each system choose one value of $u$ for which the logical AND on the entire site cube is just

```math
\bigwedge_{(a,b')\ \mathrm{endpoints\ of\ a\ path}} (z_a\lor z_{b'}).
```

Existence follows from [the regional pins](https://github.com/amcnamara/research-complexity/blob/8a2525724f08ee13f43a2150bc692458259e28ba/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#independent-disjunctions-on-local-groups) and [the unused-label observation](https://github.com/amcnamara/research-complexity/blob/437c4098495da2e42c8ce3a408ab69abd0acde14/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/summary-support.md#why-sites-may-be-pinned-in-advance). Only the endpoints are selected. The choices may depend on the preprocessing circuit. Write $U$ for the resulting set of words.

**Claim.** For every implementation satisfying (2), and **every** such choice of $U$, even counting nonconstant gate sections solely over controls in $U$ gives

```math
\sum_g d_g(U)=\Omega_\delta(h J).
\qquad (11)
```

There are choices of $U$ for which all words differ from a common baseline on at most $`O(h J^4/D_0)=o(h)`$ input flags. Indeed take all twin arcs high with all non-twins low outside the paths, fixing split interiors, unused slots and padding as usual. Building a path changes only a bounded number of control flags per point of the path. All site values are still free. The number of words is at most $`2^{O(hJ^4/D_0)}`$ even for arbitrary choices, since the starts of the paths can be listed as an unordered $m$-subset of the $M$ points and each path then encoded with $`O(J)`$ bits for its length and moves. Use $`\binom M m\le(eM/m)^m`$ and $`\log_2(M/m)=O(J)`$. Here $`m=o(M)`$ since $`\delta`$ and the graph constants are fixed.

## Proof

Suppose along a sequence that $`S_U=\sum_g d_g(U)=o(hJ)`$. Construct the [circuit of sections](cuts.md#an-unconditional-charge-on-gate-sections) only for controls in $U$. Its size is $`q\le S_U`$ and $`A\le M+S_U`$, using the same restriction on the counts for slot functions. Every predecessor chosen under a realizing word is still among the sections considered. The rank lemma therefore gives one common restriction with a fraction at least $`1/p`$ of sites free, with

```math
p=2^{2+\lceil8q/M\rceil}=D_0^{o(1)} .
```

Apply the [candidate location argument](sections.md#retain-a-common-set-of-candidate-locations) with $`B=\lceil D_0^2\rceil`$. All these locations can be listed before choosing the final system of paths, using only sections over $U$. The heavy-site and exceptional-vertex loss $`3h/B+O(Bh^{5/8})`$ is $`o(M/p)`$. Both $p$ and $B$ are $`b^{o(1)}`$.

In [the walk step](sections.md#find-distant-pairs-before-specifying-the-controls) choose $`C_0`$ large enough that the absolute contraction factor satisfies $`\rho^{C_0}\le 2^{-8}`$. Taking $`k=\lceil C_0 J\rceil`$ steps then gives $`\rho^k\le D_0^{-8}\le1/(4096p^2B^2)`$ eventually. Equation (4) applies. Erase stays and repeated-vertex loops in each successful walk to obtain a path between its two distinct endpoints. Even deleting all the visited points from future walks, the number of disjoint paths obtained is at least

```math
\Omega_\delta\!\left(\frac{h}{p^2 J}\right)\gg m ,
```

where the ratio tends to infinity since $`D_0/(p^2 J^4)\to\infty`$. Retain exactly $m$ paths. Use the word in $U$ already prescribed for this system. The pins on other sites from the rank lemma do not change its logical test.

Now at most $`A/B=o(m)`$ groups need to be dropped by pinning their two sites high to remove functions with too many alternatives. The remaining binary ORs are realized by physical wires with opposite ends at distance $`\Omega(D_0)`$ in each group. The [local distance bound](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/layers.md) forces

```math
D_0=O\!\left(\frac{h}{m}\log_2^2(2+h/m)\right)
=O(D_0/J),
```

a contradiction. This proves (11). The argument uses no closure property of $U$ under changing controls and no truth-table promises about a restricted circuit. Only the choices of the experiments have been narrowed.

Thus even a linear implementation whose gate functions vary widely with arbitrary control inputs fails if there is **one** realization of all these sparse tests giving bounded mean section count. The unresolved case can require many different sections even on every such realization.
