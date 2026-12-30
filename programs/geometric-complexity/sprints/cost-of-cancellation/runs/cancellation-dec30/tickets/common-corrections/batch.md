# What remains after allowing arbitrary redesign

**Signed scalar comparison.** At one fixed primary matching the optimum for [the full control](private.md#the-face-in-all-coordinates) is equivalent, up to constant rescaling of the size parameter and quadratic overhead, to a maximum over minimum-cut values with shared internal capacities. There is just **one output**. This also prices a class of possible replacements of the control. The comparison identifies an additional condition needed for the lower direction.

Let $A(n)$ be least signed affine and binary maximum cost of the following scalar function. On $n$ internal vertices take arbitrary directed nonnegative internal capacities $`d_{uv}`$, the same for $n$ scenarios. In scenario $i$ the arcs from the source and to the sink have arbitrary nonnegative capacities $`s_{iu},t_{iu}`$. Give the scenario an arbitrary real offset $`c_i`$. Return

```math
\max_i\left(c_i-\min_{B\subseteq[n]}\left(\sum_{u\notin B}s_{iu}+\sum_{u\in B}t_{iu}+\sum_{u\in B,\ v\notin B}d_{uv}\right)\right).               \qquad (1)
```

All inputs are simultaneous. Depth, signs, fan-out, affine operations and reuse are unrestricted. Only physical binary maxima are counted. No flow, cut, table of answers or winner index has to be returned.

Let $J(b)$ be least global support cost passing the following tests at one primary price. Require the original value, every original word in the body and every true primary winner as an incident vertex. Require the [selector overlap inequalities](../incident-pairs/nested.md#a-linear-strengthening-and-a-counterexample) on every primary gradient, keeping all pair coordinates. **Also** require for selectors and right labels

```math
g_i\ge0,\qquad \sum_i g_i=1,\qquad 0\le g_{iu}\le g_i .                                  \qquad (2)
```

These hold for the true projection and for $K$. They are stated separately because the overlap bound alone does not impose them. Let $G_K(b)$ be the optimum for the specified global support with face $K$. Then

```math
A(b)\ \le\ J(b)\ \le\ G_K(b)\ \le\ A(4b)+O(b^2).                                         \qquad (3)
```

The intermediate class can be further restricted, for example by requiring every within-side McCormick inequality or the exact projection omitting within-side pairs, as long as $K$ still qualifies. All comparisons are for exact all-real support. Uniformly bounded absolute error on all scales permits passage to the recession graph first.

## Lower direction

Differentiate at the primary price. Use the resulting face support on the linear price

```math
\sum_i\left(c_i g_i-\sum_u\left(s_{iu}(g_i-g_{iu})+t_{iu}g_{iu}\right)\right)-\sum_{u\ne v}d_{uv}\left(\sum_i g_{iu}-g_{uv}\right),                     \qquad (4)
```

where $u,v$ are right labels. Every binary cut with any one selector is present, by taking the corresponding matched left set. Thus the value is at least (1). Conversely overlap gives

```math
\sum_i g_{iu}-g_{uv}\ \ge\ \sum_i[g_{iu}-g_{iv}]_+ .
```

For $`g_i\gt0`$ take one uniform threshold on the unit interval and select labels whose $`g_{iu}/g_i`$ exceed it. With probability $`g_i`$ use scenario $i$ and this cut. The expected terminal contributions equal those of (4), and the expected internal cost is at most the internal charge in (4). Zero-mass selectors have zero readings by (2). Thus (4) is bounded above by (1). The distribution can equally be taken finite on the intervals between distinct normalized levels. The reduction needs only affine wiring and the primary tied gates. It strengthens the [single minimum-cut restriction](../incident-pairs/cuts.md#why-the-cut-value-is-compulsory) at `f31a422817bb69cd07500c71efc079ea02c1b908` by allowing independent terminal data at all selectors **in the same call**. It does not multiply that earlier lower bound by $b$.

## Upper direction

Use the two free-side branches per selector of $K$ with their fixed-coordinate offsets, and the empty branch. On a free side the unary prices $`a_u`$ and offset can depend on the scenario as in [the branch expansion](shared.md#1-a-strict-alternative-to-a-branch). All pair prices $`w_{uv}`$ on this side are **shared**. For a forced matched left single $m$, add

```math
M=|a_m|+\sum_{v\ne m}|w_{mv}|
```

to $`a_m`$ and subtract it from the offset. Setting the single to one and each incident pair to the opposite single is feasible. Each changed entry increases by at most one minus the old single, by the lower McCormick bound. The bonus pays for the entire possible loss. Thus one can use the complete unconditioned body with the original common pair prices. Computing all bonuses costs $`O(b^2)`$ comparisons.

Apply the [doubled literal calculation](../incident-pairs/cuts.md#the-established-fractional-control) to each side. This is the roof duality construction, compare [Kolmogorov, v2, p. 7, (12a)–(12c)](https://arxiv.org/pdf/1005.2305v2#page=7), [journal](https://doi.org/10.1016/j.dam.2011.10.026). For clarity define $`p_{uv}=[w_{uv}]_+`$, $`n_{uv}=p_{uv}-w_{uv}`$ and $`\mu_u=a_u+\tfrac12\sum_{v\ne u}w_{uv}`$. In addition to the scenario offset use constant $`\tfrac12\sum_{u\lt v}n_{uv}+\tfrac12\sum_u\mu_u`$ and maximize over binary literal labels $`r_u,l_u`$ the expression

```math
\tfrac12\sum_u\mu_u(r_u-l_u)-\tfrac14\sum_{u\lt v}\left(p_{uv}(|r_u-r_v|+|l_u-l_v|)+n_{uv}(|r_u-l_v|+|l_u-r_v|)\right).
```

Indeed choosing the best pair endpoint for each fixed pair of singles gives the absolute difference and absolute sum-minus-one penalties of the parent. Substitute $`x_u=(r_u+1-l_u)/2`$ on the unit cube. The triangle inequality bounds those penalties above by the displayed doubled penalties, with equality at $`r_u=x_u,l_u=1-x_u`$. Thresholding the doubled variables together preserves each term in expectation. Thus the binary maximum gives exactly the free-side value. No complement condition on binary literals is imposed.

Each penalty $`-h|r-l|`$ uses a pair of opposite internal arcs of capacity $h$. All these arcs are independent of the selector. Each unary $`a r`$ uses offset $`[a]_+`$ and source and sink capacities $`[a]_+,[-a]_+`$. Put the two doubled sides on disjoint blocks with **one** common set of internal capacities on $`4b`$ labels. In each free scenario set the other side's terminal capacities to zero, so it can contribute exactly zero by an empty cut. Give the empty branches no terminal capacities. The $`3b`$ scenarios pad to $`4b`$ by repeats. This gives one call to (1). The prices, offsets, centering and global guard together cost $`O(b^2)`$ outside the call. This proves (3).

## Scale and comparison

The [joint count](../all-continuations/joint.md#2-joint-rank-on-the-secondary-prices) at `74b00d2e09151ff17d210fca5b82b5fa0239bcb2` implies $`G_K(b)=\Omega(b^2\log b)`$ and hence $`A(n)=\Omega(n^2\log n)`$ by (3) and monotonicity under isolated nodes and repeated scenarios. Consequently counting-order upper bounds, little-omega improvements over counting, and lower bounds of order $`b^3/\log b`$ transfer both ways between these costs as family statements. For example $`A(n)=O(n^2\log n)`$ would supply a control at counting cost, on which **every** section and compatible joint choice at positive density has counting-order rank. A super-counting bound for (1) would instead exclude every counting-size control satisfying the stated tests. This identifies a missing scalar lower bound independently of how a graph is simplified.

The [three-call construction](shift.md) can impose the simultaneous small correction space on $K$ at a constant factor of its unrestricted optimum. Thus testing only those selected continuations on this tractable family leaves the shared cut cost unresolved. A separate implementation of the scenarios costs at most $`n M(n)+n-1`$ with $M$ the one-cut cost. [Hertrich and Sering, v5, Theorem 2, p. 4](https://arxiv.org/pdf/2102.06635v5#page=4), [journal](https://doi.org/10.1007/s10107-024-02096-x) supply a flow vector in $`O(m^2 n^2)`$ network size on a fixed directed topology with $m$ arcs and order $n$ vertices. This gives $`O(n^7)`$ by separate dense calls and maximum flow equals minimum cut. Their theorem does not give a near-counting bound on (1). [Kohli and Torr, Dynamic Graph Cuts, p. 1](https://www.microsoft.com/en-us/research/wp-content/uploads/2007/01/pami07.pdf#page=1) study reusing a previous solution under changing capacities. The resource here is the number of physical comparisons in a single continuous circuit with arbitrary simultaneous terminal data. There is no promise of small changes.

## Checks

[Batch.lean](Batch.lean) verifies the overlap arc inequality, mixture bound, forced-pair displacement and bonus payment, with only `propext`, `Classical.choice` and `Quot.sound`. [batch.py](batch.py) checks 100 directed restrictions and 40 signed embeddings on the full three-label controls of [shift.py](shift.py), testing all 4,096 cuts of the twelve literal nodes per embedding. The two reductions, cost and family consequences are by hand.
