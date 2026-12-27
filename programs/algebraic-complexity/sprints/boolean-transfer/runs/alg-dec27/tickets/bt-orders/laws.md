# Sharing a distribution of input graphs

The [order obstruction](orders.md) even allows a **single common law of the final graph**. By contrast, in just one order, requiring a common input law throughout the prefixes restores unit margin and incurs the [previous exponential cost](../bt-even/coupling.md). Both statements concern graph laws. The odd stars are required only at the level of the specified marginals.

## One graph law across all orders at the end

Add an oracle asking for a random graph $X$ with mean $z$ and for each order a spanning forest of that **same** $X$ with mean $`h^\pi`$. A direct description uses at most $`2^N+r3^N`$ nonnegative variables with marginal equations. Take graph weights and, for each order, weights on graph and spanning forest pairs summing to those graph weights. Conditional sampling given the graph couples the orders. Earlier prefix laws, if required, remain separate.

Use exactly the [branches](branches.md) of the main proof, with either choice of $d$. At the final prefix there are no pending gaps. In the active branch law allocate all single spokes disjointly outside the gap events. There is enough space since those events have total probability $`1/2`$ and the spoke sum is $`1/k`$. Thus the final graph in this branch has a law $Q$ given as follows.

* Delete the carrier of gap $i$ with probability $`\epsilon_i`$ (the input deficit at that gap).
* Add the carrier of spoke $j$ with probability $\beta$ for each $j$.
* Make these changes mutually exclusive and otherwise keep the reference branch.

The forest still has the required means. A single spoke attaches the main tree to the disjoint reservoir. Omitting a gap in the graph occurs only on its own event where the chosen chord restores connectivity. The rule for the unselected edge on a fully present path changes the forest alone. Consequently $Q$ is independent of the order, including the identity of every last leg.

In the [mixture](orders.md#a-fixed-input-in-the-intersection) use this same law $Q$ whenever a passive branch takes the active input $`z^*`$. Passive feasibility works for every sample in its support. In every order, on **every branch**, the final graph law is now

```math
(1-\lambda)\delta_y+\lambda Q,\qquad \lambda=2/T ,
```

where $y$ here is the branch reference. The final forest law paired to this local graph law has exactly the required forest means, whether the branch was selected or unselected.

Take the product of the branch graph laws and include the fixed attachments and spare pairs. For each order draw the local final forests conditionally on their graphs and join them using the bridges. This is a spanning forest with the prescribed expectations. The product may differ from the joint law used to verify the central star constraint. This is allowed because the star constraint uses $p$ and $`p\le h`$ in expectation. No star is conditioned on this sample. The full input law is common and the ordinary loss is unchanged. This strengthens the first two rows of the [bounds](result.md#model-and-bounds).

## One graph law throughout a single order

Now require one order's prefix graph laws to be the restrictions of a **single** random graph $X$ of mean $z$. At each prefix $P$ allow any spanning forest in that law with mean $`h|_P`$, without coupling the forests. Write $\rho$ for forest rank, the vertex count minus the number of components including isolates. Summing the marginal equations gives

```math
h(P)=\mathbb E\,\rho(X\cap P).
```

Taking differences at successive prefixes gives $`h=\mathbb E[1_{F_X}]`$ for the actual greedy forest, since on each graph the rank rises by one precisely at a greedy selection. Conversely the actual greedy forests of one sample witness all these equalities and laws. An enumeration implementation uses at most $`2^N`$ nonnegative weights and free equations.

For any reject $y$, the [parity and single-edit arguments](../bt-even/forest.md#what-local-parity-certifies-on-any-forest) now give

```math
1\le h(E\setminus F_y)=\mathbb E |F_X\setminus F_y|
\le\mathbb E |X\mathbin{\triangle}y|=d_y(z).
```

No samplewise parity premise on $X$ is needed. Moreover for every prefix $P$ and any later pair $D$ the selected edges in $D$ are independent over the prefix forest in each sample. Hence

```math
h(D)\le\mathbb E[\rho((X\cap P)\cup D)-\rho(X\cap P)].
```

This is precisely the [earlier two-edge condition](../bt-even/coupling.md#two-late-edges-suffice-for-a-hard-face). Any boxed polyhedral lift retaining the $z,h$ coordinates, all integral yes witnesses and this common-law requirement therefore costs $`2^{\Omega(n)}`$ inequalities. The conclusion is specific to retaining the greedy information. A redesigned separator need not expose any such $h$.
