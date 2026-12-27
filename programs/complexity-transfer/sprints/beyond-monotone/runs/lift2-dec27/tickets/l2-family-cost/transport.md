# Two fixed request orders with constant order loss

**HOST · compare · candidate.** There is a single admissible choice of common data in the [split-tree convention](https://github.com/amcnamara/research-complexity/blob/e0b873fdfa455122e08e43bb92f1775770b38df8/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/comparison.md#what-can-be-gained-by-choosing-the-graph-first) with $`B=d`$ for which **either** layout at order $v$ projects to **either** layout at a specified larger order $V$. The ratio is at most $`125(1000d+1)`$. Only wires and constants are needed. Thus a saving tending to infinity at some fixed polynomial degree transfers both ways. The skeletons below are chosen once to make the projections work. For externally supplied skeletons the same proof gives a sufficient minor condition, with a weaker general guarantee at the end.

## What is compared

Use simple connected four-regular graphs with one bit per edge for Alice and one independent two-entry bit table per edge for Bob. The $`P=16v`$ input ports are the tuples of incident bits at each vertex. A positive word contains the tuples of some global edge assignment. A negative word is contained in the tuples passing the local Bob checks, where the sum of table values is the public charge at that vertex, for some one choice of tables. All sums in the constraints are in the binary field. Use both full closures, zero error, free answers elsewhere. Count every shared physical gate once, binary AND and OR and unary NOT, including input complements. Constants, wires, fan-out, inputs and depth are free.

Write $S$ for requests by side of a split tree, $W$ for both halves by the earlier endpoint. Let $`C^X_k(v)`$ be minimum size with at most $k$ NOTs on layout $X$, and $`K^X_a(P)`$ minimum NOTs at size at most $`P^a`$, with infinity for infeasibility. Set $`H(P)=\lceil\log_2 P\rceil`$. A saving is measured down from $H$, at every sufficiently large integer order unless specified.

For $`X,Y\in\{S,W\}`$, use $`P'=16V`$ and the order map below. The direction is to feed the small instance into a solver for the large one. For every $k$,

```math
C^X_k(v)\le C^Y_k(V).
```

* **Eighth power first.** The size guarantee from $`(P')^8`$ is $`(V/v)^8P^8\le (125J)^8P^8`$, with $`J=1000d+1`$. At the literal $`P^8`$ cap a sufficient slack factor on the supplied solver is $`(v/V)^8`$ times its cap. No gate is added. The loss charged against the saving is exactly $`H(P')-H(P)\le\lceil\log_2(125J)\rceil`$ before possible simplifications. This gives no general exact-cap implication for a saturated solver.
* **Any fixed degree.** Replace eight by $`a\gt0`$ throughout. For every fixed $`\epsilon\gt0`$ eventually $`K^X_{a+\epsilon}(P)\le K^Y_a(P')`$. An $`o((P')^a)`$ size bound even preserves the literal exponent and cap. The map from large to small orders goes to infinity and hits every large integer. Thus existence of a diverging saving at **some** fixed degree is equivalent, both for the all-orders question and, separately, on unbounded subsequences. So is a bounded saving upper bound at every fixed degree, allowing the constant to depend on degree. Whether either family has a growing saving remains open.

## A small graph representing all the ports

For an arbitrary source graph $G$ in the model, write $`z_{w,t}`$ for the input bit of tuple $t$ at vertex $w$. Introduce a bit $`u_{w,t}`$, always allowed to be zero and allowed to be one exactly when $`z_{w,t}=1`$. Impose

```math
\sum_t u_{w,t}=1,\qquad
\sum_{t:t_e=1}u_{w,t}=\sum_{t:t_e=1}u_{w',t}
\quad(e=ww').
```

A positive word allows the coherent choice. On a negative, write each covering table as $`b_e(x)=a_e+c_e x`$. Weight the passing equations at $w$ by $`u_{w,t}`$. The offset occurs with total weight one, and the two sums seen by the slope of each edge agree. Summing over vertices cancels all terms, contradicting odd total charge.

Make a simple subcubic graph $`\Gamma(G)`$ with binary variables on its edges. A trivalent parity tree with $m$ legs uses $`m-2`$ vertices, with the prescribed sum of the local right sides. Elimination from the leaves gives exactly the equation on the legs. A trivalent equality tree enforces that all legs agree. Fix the order of the four positions at each vertex and use the same tree templates everywhere.

| Per vertex of $G$ | Vertices used |
|---|---:|
| One unary permission per tuple | 16 |
| One odd parity tree with 16 legs | 14 |
| Four even parity trees, eight terms and one outgoing leg each | 28 |
| One copy tree per tuple with $`2+|t|`$ legs, $`|t|`$ its weight | 32 |

Two legs use a wire. The copy connects a permission, an odd-tree leg and precisely the indicated incidence legs. Join the outgoing legs for the two ends of each edge. Each tuple uses each relevant tree once, and the source is simple, so there are no loops or repeated edges. There are $`90v`$ vertices and $`119v`$ edges by the degree sum. For two source graphs on the same labelled set, align the templates by local positions. **Only the matching of outgoing legs changes.** Thus their two graphs together still have maximum degree at most four.

### Why a minor suffices

In any connected four-regular destination containing this minor, take a subdivision. Within each branch set, span its at most three attachment points by a tree and use their median, allowing repeated points. The incident paths are internally disjoint. Enforce equality on the paths and the appropriate relation at each node. Fix all spare bits to zero and use just the zero tuple elsewhere. Locally the port for permission zero is one, and that for permission one is the corresponding source bit. Every other port is a constant. Each source bit is read once, including when the paths are long.

For each input the resulting lists are affine, possibly empty. A satisfying assignment gives a positive destination. Inconsistency gives a sum of equations equal to $`0=1`$. Combine them at each vertex. Each edge coefficient is the same at both ends. Use it as the slope of that edge's table. The local right sides have odd sum, so their differences from the fixed charges are even in total and are realized by edge offsets along a spanning tree. Thus all enabled tuples pass some one set of tables. This proves the required negative implication without changing any charge. In fact the equations in $u$ test global agreement through the affine hulls, since an odd sum of enabled tuples gives just such a point. The same inconsistency argument on those hulls shows that the composite computes the largest increasing extension on all words.

This uses the [affine projection of ESCAPE](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/projection.md#why-both-closures-suffice-to-encode-any-system-of-local-affine-constraints), the [local hull test](https://github.com/amcnamara/research-complexity/blob/b3b3b02857863019bc0820cc1f63097e470350c5/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-same-host/interface.md) and the earlier [host routing](https://github.com/amcnamara/research-complexity/blob/af686a76aa49bc666b7b97768c3ff778afc47d3c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md). Credit also ChihweiLHBird's [public comparison transport](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11.json) for the branch-set median and charge correction in the search setting, as discussed in [the source comparison](https://github.com/amcnamara/research-complexity/blob/e0b873fdfa455122e08e43bb92f1775770b38df8/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/sources.md). The local table of counts and the choice to carry **both** smaller constraint graphs in the next skeleton are the steps used here.

## Fix one pair before the budgets

Start from any sequence $`E_j`$ of the [induced packing graphs](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md) of degree at most $`d_0`$. Take an even $`d\ge d_0+6`$, and freeze

```math
B=d,\quad L=d+1,\quad q=2^{32784},\quad A=(4L+2)q^3,\quad
J_0=1000d,\quad J=J_0+1 .
```

For each large $j$, keep every edge of $`E_j`$ and include on the first $`90v`$ vertices the union of the two constraint graphs at order $`v=\lfloor j/90\rfloor`$, when these smaller hosts are defined. Complete the simple union to a $d$-regular graph $`F_j`$. Carry all the embeddings along when labelling it in reverse order of a rooted spanning tree, so every vertex except the last has a later neighbour. All original induced packing witnesses retain at least their expansion and coverage.

To justify completion, the compulsory degree is at most $`d-2`$. Add edges greedily between distinct nonadjacent deficient vertices. Remaining deficient vertices form a clique of size at most $`d+1`$, so the remaining deficit is at most $`d(d+1)`$ and is even. There are now at least $`j-d(d+1)/2`$ optional edges. For two deficit units, possibly at the same vertex, choose an optional edge with both ends outside the two closed neighbourhoods. Only boundedly many edges are forbidden. Replace it by edges from its two ends to those units. This preserves simplicity and compulsory edges, reduces deficit by two and increases the number of optional edges. Iterate.

At host order $V$ use [the simultaneous construction](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set) on $`F_n`$, $`n=\lfloor V/(10A)\rfloor`$. Use one reserved socket in each cycle of $L$ sockets, the others assigned to links in neighbour order. Each link cell has two rooted full binary trees, one on the $`q^2`$ leaves at each end, with roots joined. Use fixed trivalent trees on all other prescribed leaf sets. Take fixed labellings, socket orders and tree choices throughout, for instance ordered caterpillars. The guest counts are

```math
\begin{aligned}
T&=(dq^3+q^2)n,& R&=(q(L+d/2)+1)n,& U&=(3dq^3+3q^2+1)n,\\[0pt]
N&=T+n+U-2R=\nu n,& M&=2U-3R=\mu n,& r&=4N-2M .
\end{aligned}
```

Here $T$ counts tuples, $R$ trees, $U$ leaf occurrences, $N$ vertices, $M$ edges and $r$ requests. Use $i$ isolated fillers and $e$ independent filler edges, uniquely determined for large orders by

```math
V=N+r+5i+8e,\quad 0\le e\le4,\qquad
r'=r+4i+6e,\quad 5r'=4V-2M-2e .
```

The even number $`r'`$ is the core order. On $`F_\ell`$ for $`\ell=\lfloor r'/J\rfloor`$ make cycles of length $`J_0`$, enlarging $`(r'-J_0\ell)/2`$ cycles by two, odd indices first (one-based), then in increasing even order. This is possible for $`\ell\ge J`$. Use the first $d$ slots of each cycle for its links in neighbour order and match the first half of the remaining slots in order with the second half. Charge the first core vertex alone.

List core slots in cycle order. Match to guest requests stably sorted from **one common list** by owner. Tuple, anchor, unit and socket-cycle interiors belong to their local skeleton vertex. At link interiors the owner is the endpoint on that side in $S$ and the earlier endpoint in $W$. Append the same consecutive filler requests by vertex, isolates first. The transfer allows any fixed common list chosen from current data, even the particular tie rule used in the separate obstruction argument. No link tree moves. Both layouts have $`F_\ell`$ as a minor by contracting core cycles, independent of their request matchings.

These definitions are well founded. Fix an onset for $`F_j`$ beyond packing and completion thresholds, omitting the constraint graphs below a fixed smaller-host onset. Choose that host onset large enough to put $n$ and $`\ell`$ past the skeleton threshold and $`\ell\ge J`$ by the counts alone. At each integer first construct its skeleton using only smaller hosts, then its hosts using smaller skeletons. All finite choices can be deterministic. This is an existence statement for a fixed sequence, with no logspace claim for the new construction. In particular nothing at one budget is changed to serve another.

## All orders and the limits of the transfer

Since $`2M\le3N`$ and $`10N\le V`$, for $`V\ge160`$ beyond onset,

```math
0.73V\le r'(V)\le V,\qquad r'(V+1)\le r'(V)+2 .
```

For the step, $`M=\mu n`$ is nondecreasing, and the old filler edge count is at most four. The order delivered by the minor is exactly

```math
v=f(V)=\left\lfloor\frac{r'(V)}{90J}\right\rfloor,\qquad
90Jv\le V\le125Jv\quad(v\ge72).
```

Indeed $`73V\lt9000J(v+1)`$. For any sufficiently large desired $v$, take the first $V$ past onset with $`r'(V)\ge90Jv`$. The upward step cannot skip the desired interval, even though large downward steps are allowed. This proves the promised quantifiers, including the inverse direction without simultaneous path congestion.

The [independent review](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) of the underlying simultaneous bound uses induced packing, the fixed-alphabet Index implication and connected rational Tseitin degree. On those premises the retained witnesses give $`\log_2(2C_k+1)\ge c(\log_2 v+v/2^k)`$ simultaneously in $k$ on each layout, hence $`K_a\ge\log_2 P-\log_2\log_2 P-O_a(1)`$. The constant can depend on the frozen construction. That verdict covers neither the transport here nor its cost. No new minor theorem is used for this pair.

For any independently supplied pair, a subdivision of the indicated constraint graph at bounded order ratio on an all-orders schedule would suffice. Without that hypothesis, [Chuzhoy and Nimavat, Theorem 1.1, v2](https://arxiv.org/pdf/1901.09349v2#page=3) gives minors up to order plus edge count $`\gamma V/\log_2 V`$ in bounded-degree expanders for some fixed $`\gamma\gt0`$. Here the cost is $`209v`$. Take $`V=\lceil K v\log_2 v\rceil`$ with $`\gamma K\gt209`$. This still needs no added gates but loses $`\log_2\log_2 v+O(1)`$ in the saving. It could spend the entire gap allowed by the reviewed lower bound. This calculation gives no necessity of logarithmic loss for those other data.

## Checks

[Transport.lean](Transport.lean) verifies the step, density, factor and first-crossing argument conditional on the count hypotheses. [transport.py](transport.py) compares explicit constraint graphs to coherent and covered words and direct elimination for Bob on two labelled six-vertex graphs. It also checks order arithmetic near guest jumps, including all five filler residues. Neither check verifies the graph construction or the full theorem independently.
