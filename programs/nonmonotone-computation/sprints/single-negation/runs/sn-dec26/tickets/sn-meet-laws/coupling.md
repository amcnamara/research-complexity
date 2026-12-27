# Independent meets and coupled rejects have different costs

Use the [prefix controls (1)–(6)](prefix.md). Enlarge the fixed $J$ at the outset so $`J\gt8`$ and $`H_2(4/J)\lt c/8`$. This preserves that proof with $`\rho=(3/2)^{1/J}`$, and (5) holds with $4w$ in place of $2w$. Let $K$ be the previous positive cost from (6). We use $n$ for the active dimension, including when the control is padded. Every distance and weight below concerns these $n$ positions.

For a law $`\nu`$ on rejecting words define

```math
\gamma_P(\nu)=\min_{C\ge f,\ C\ \mathrm{positive},\ |C|\le P}
                  \Pr_{V\sim\nu}[C(V)=1].
```

A larger value helps [the raw extraction (2)](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/extraction.md#a-quantitative-implication-for-every-raw-circuit). For all sufficiently large controls use any integer $`P\ge K+\lceil K^{9/10}\rceil`$ and set $`\delta=P^{-1/2}`$. The lower estimates on hardness below use the smallest such $P$, which satisfies $`P=(1+o(1))s`$. The upper estimates hold for all these budgets.

## Removing heavy balls

For any law $`\nu`$ on rejects, start with $L$ from (3). Among the rejects it accepts, whenever some ball of radius $`4(w-1)`$ contains more than $`\delta`$ of the **original** mass still accepted, AND in the ball circuit from (2), with the larger radius. Charge each removed word only the first time. Fewer than $`1/\delta`$ steps suffice. Call the result $`C_\nu`$. It is a positive cover of $f$, with

```math
|C_\nu|\le K+\sqrt P\ 2^{cn/6}
\le K+\sqrt P\,K^{1/3}\le P .
\qquad (7)
```

The last inequality holds at the smallest budget for large $K$ and $`(P-K)/\sqrt P`$ is increasing thereafter. Gates for conjoining the clauses are included by (5). A surviving reject has weight at least $p$, and for **every** center $z$,

```math
\Pr_{X\sim\nu}[C_\nu(X)=1,\ \mathrm{dist}(X,z)\le4(w-1)]\le\delta .
\qquad (8)
```

This uses a nonuniform list of actual active rejecting words. Ignored coordinates have no effect on the test.

Now let $`X_1,\ldots,X_D`$ be independent with any rejecting law $`\mu`$ and $`D\ge2`$. Use $`C_\mu`$ on the meet. Acceptance forces $`|X_1\cap X_2|\ge p`$ and $`C_\mu(X_2)=1`$. The first event puts $`X_2`$ within distance $`2(w-1)`$ of $`X_1`$. Condition on $`X_1`$ and use (8). Hence

```math
\sup_\mu\ \gamma_P\left(\mathrm{law}\left(\bigcap_{i=1}^D X_i\right)\right)
\le P^{-1/2}.
\qquad (9)
```

Thus even rejection probability tending to one on **every** such meet law is compatible with the fixed power loss of (1).

## One draw still has a hard law

Take the smallest budget of (7) and put $`\eta=K^{-(\rho-1)/2}`$. By the [one-draw argument](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/laws.md#what-exact-hardness-buys), there is a law $`\mu_*`$ on maximal rejects with $`\gamma_P(\mu_*)\gt1-\eta`$. Indeed

```math
\left\lceil\frac{n+1}{\eta}\right\rceil(P+1)
=K^{(1+\rho)/2+o(1)}\lt K^\rho\le S_0(f).
\qquad (10)
```

Here $`n=O(\log K)`$. On a padded control first apply the argument on the active coordinates, then set all ignored bits to one. Maximality is preserved and every purported cover restricts to one of at most the same price. Using the padded length in the greedy bound would lose this comparison when $a$ is small.

## An exact limit for each fixed conflict graph

Let $G$ be a fixed nonempty finite simple graph on the potentially marked private slots. A coupling assigns a rejecting value to each vertex such that conflict edges have rejecting joins almost surely and each independent set has mutually independent values. These are precisely the two sampling requirements used here. All values are sampled before the marks. Define $`\Gamma_P(G)`$ as the largest possible minimum of $`\gamma_P`$ over the vertex marginals, allowing them to differ.

Let $`h(G)`$ be the largest $u$ admitting a random vertex subset $R$ with the following two properties.

1. On each independent set the indicators of membership in $R$ are independent Bernoulli variables of parameter $u$.
2. The graph induced on $R$ is almost surely a disjoint union of cliques. Equivalently, it contains no induced three-vertex path. A shortest path between nonadjacent vertices in a connected component would give such a triple.

All maxima exist by finite-dimensional compactness, with finitely many Boolean tests at each budget. Along the controls with the budget of (10),

```math
\lim \Gamma_P(G)=h(G).
\qquad (11)
```

The same limit holds when all vertex laws must coincide.

**Lower bound.** Choose $R$ as above. Independently for each of its cliques draw one word of law $`\mu_*`$, shared throughout that clique. Use zero outside $R$. A join across an edge rejects, since either an endpoint is zero or the values agree. Each independent set uses at most one word from each clique. Given $R$ the words at its selected vertices in this independent set are independent with law $`\mu_*`$. Removing the conditioning gives independent values there, with common law $`u\mu_*+(1-u)\delta_{\mathbf{0}}`$, where $`\delta_{\mathbf{0}}`$ denotes unit mass at the zero word. Every cover accepts with probability at least $`u(1-\eta)`$.

**Upper bound.** Use the cover (7) separately at each vertex with its own law. Call a vertex surviving if its value passes that cover. Two adjacent survivors have distance at most $`2(w-1)`$, since their union has weight at most $b$ and each has weight at least $p$. On a surviving induced path the two endpoints are within $`4(w-1)`$. But the endpoint values are independent. Fixing the first endpoint and using (8) for the other shows that the probability of this path surviving is at most $`\delta`$. There is no conditioning on the middle value.

Each vertex survives with probability at least the minimum acceptance for this coupling. Independently thin the survivors to this common probability. The indicators remain independent on each independent set. By the union bound the chance of any induced path among them is at most the number of such triples times $`\delta`$. Along a subsequence approaching the upper limit, take a convergent subsequence of the probability vectors on vertex subsets for optimizing couplings. The independence identities pass to the limit and the path exceptions vanish. This gives an admissible law for $`h(G)`$. The lower construction already had identical marginals.

The upper bound also works if one only demands that the [lower cofactor on a conflict join](https://github.com/amcnamara/research-complexity/blob/deb0411ca509979189a16bdc53f79a333640c507/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-raw-ballot/extraction.md#removing-the-controls-without-losing-the-budget) vanish for the implementation (3). This cofactor is $U$, which accepts above $b$. The lower construction satisfies the stronger rejecting-join requirement.

## Size of the difference

A positive lower bound holds uniformly in the number of vertices at bounded maximum degree $D$. For example, orient each edge independently by a fair coin. Keep vertices with only incoming edges, independently thinning vertex $i$ by $`2^{\deg(i)-D}`$. Adjacent vertices cannot both be kept. Independent vertices use disjoint coins. This gives $`h(G)\ge 2^{-D}`$ without taking a limit.

One can use the usual [Shearer measure, as in Temmel, Section 3, (8)–(9)](https://arxiv.org/pdf/1105.1683#page=5) to get $`h(G)\ge x(1-x)^D`$ for $`0\lt x\lt1`$. Here is the finite argument. Write $`u=x(1-x)^D`$ and $`Z(H)=\sum_{I\ \mathrm{independent\ in}\ H}(-u)^{|I|}`$. By induction, $`Z(H)\ge(1-x)Z(H-v)\gt0`$ for every vertex $v$. Indeed in

```math
Z(H)=Z(H-v)-uZ(H-N[v])
```

apply the smaller inequalities to remove the at most $D$ neighbors of $v$ from $`H-v`$, starting from $`Z(\varnothing)=1`$. Here $`N[v]`$ includes $v$. Prescribe inclusion probabilities $`u^{|I|}`$ for independent sets and zero for all other sets. Inclusion-exclusion gives mass $`u^{|I|}Z(G-N[I])`$ for exactly an independent set $I$, where the closed neighborhood is the union over its vertices. The masses are nonnegative and sum to one by the empty-set inclusion probability. This special case uses only independent active sets. Equation (11) also permits adjacent survivors.

For the complete bipartite graph with $`d\ge2`$ vertices on each side, $`h(G)`$ is the unique root in $`(0,1)`$ of

```math
2(1-u)^d+du(1-u)^{d-1}=1 .
\qquad (12)
```

Each side has binomial count with probabilities $`p_0,p_1,p_{\ge2}`$ for zero, one and at least two selected vertices. A count at least two forces zero on the other side. Thus $`p_{\ge2}\le p_0`$. Conversely pair every count at least two with zero, in both directions. Pair ones with ones and use the remaining mass on two zeros. Choose uniform subsets given the counts within each side. Every independent set is contained in one side. This proves sufficiency, and $`p_{\ge2}-p_0`$ increases strictly from negative to positive. For $d=32$ the root is between $`0.03547`$ and $`0.03548`$.

The [pattern with 32 copies per atom](https://github.com/amcnamara/research-complexity/blob/841d96b96c968068bd8c0defe023b71a5a9e5d6c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pattern-rank/forcing.md#keeping-cross-edges-in-the-packing-bound) contains such a graph at every conflict of two potentially marked atoms. So changing the coupling genuinely improves (9) to a constant at bounded degree. The product required across a packing is a separate cost.
