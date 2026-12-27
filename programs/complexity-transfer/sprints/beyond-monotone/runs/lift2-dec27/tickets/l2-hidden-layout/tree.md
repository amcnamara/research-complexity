# A common monotone map for the entire orbit

**REVERSE · reuse · hand deduction.** The same physical computation handles all choices of swaps on the transmitting tree, then all host edge swaps. Neither the input nor any auxiliary signal needs to specify a choice. In fact [one hidden choice between two labelings](price.md) already has a linear additive gate cost over the optimum for the specified fixed labeling.

## Fixed comparison

Use exactly the [graph, singleton charge and source](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/layout.md#fixed-choices-and-sizes), [flag layout](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/flag.md#a-sufficient-layout), [decoder](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/decoder.md#what-to-compute) and [critical partition](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/price.md#where-the-improved-coefficient-is-lost) at the pinned revision, with the constants there for cap eight. Use its lexicographically first labelled four-regular construction before choosing any budget. The proofs work for every admissible choice. Work in the original logical coordinates, so any initially prescribed flips are just a fixed input permutation. Write $G$ for the host of order $v$, $H$ for the subcubic source, $P=16v$, $`p=\sum_{u\in H}2^{\deg_H u}=\Theta(P)`$ and $`\ell=\log_2 P`$.

A word lists enabled binary incident tuples at each vertex. A positive supports at least one common edge address. A negative is below a table column, equivalently it has edge slopes $`s_e`$ and vertex bits $`r_u`$ of odd total with

```math
\sum_{e\ni u}s_e a_e=r_u
```

on every enabled tuple $a$ over the binary field. Indeed, at the fixed physical charges $`c_u`$, table offsets with incidence sums $`r_u+c_u`$ exist by even total and connectivity. A component of edges with slope one, including isolated vertices, is odd if its right sides have odd sum. Use $U,V$ for the full host closures, $`U_H,V_H`$ for their source analogues and $`Y_*`$ for host negatives with every odd component of every witness outside containment in any radius $`\lceil(\log_2\ell)^2\rceil`$ host ball.

Write $`B=B_\Pi`$ for source negatives with some odd component of some witness contained in a part of $`\Pi`$. The parts have order $`O(\ell)`$, with singletons allowed. This is a downward closed family. The pinned negative set is $`Z=Y_*\cap D^{-1}(B)`$.

For host edge bits $`\sigma`$ let $`\tau_\sigma`$ translate both occurrences of each address by its edge bit. This permutes the ports, with no input NOTs. Slopes are unchanged and $`r_u`$ changes by $`\sum_{e\ni u}s_e\sigma_e`$, so the parity on each component is unchanged. The full closures, remoteness and the corresponding source family $B$ are invariant. The action on a fixed star is **not** a choice of independent labels at the two ends of an edge.

Let $T$ be the transmitting tree from the pinned start vertex to all the source attachments. Ignore branches with no source descendant, which cannot affect $D$. Write $n$ for its number of internal vertices and $`L=|V(H)|`$ for its leaves. Distinct requests end at distinct core vertices, so $`n\ge L=\Theta(P)`$. The root has one child. A nonroot internal vertex has one, two or three children. Let $`Z_2`$ be the union of $Z$ and its translate flipping **every** edge of $T$. Let $`Z_T`$ and $`Z_G`$ be the unions over all subsets of tree edges and all subsets of host edges respectively. In particular

```math
Z\subseteq Z_2\subseteq Z_T\subseteq Z_G\subseteq Y_*\subseteq V.
```

## Both possible values on one path

From a host word $y$ form two wires $`R_e(b)`$ on each downward edge of $T$. At the root take the OR of the enabled ports giving the outgoing edge value $b$. At an internal vertex with incoming edge $i$ and child edge $e$, set

```math
R_e(b)=\bigvee_{a=0,1}
\left(R_i(a)\land
\bigvee_{\gamma_i=a,\ \gamma_e=b} y_u(\gamma)\right).
```

At a source leaf $u$ with attachment $i$, replace the condition $`\gamma_e=b`$ in this formula by the requirement that the source projection of $`\gamma`$ be a prescribed tuple $b$. These outputs form the source word $R(y)$. No condition is placed on unused incidences. All gates are monotone on the full input cube.

* For any global row below $y$, its actual values survive each step. Thus $`R(U)\subseteq U_H`$. Paths chosen separately for different leaves can disagree. This implication requires only that every actual row remains available.
* At an unmarked attachment for the old decoder $D$, the only possible reachable flag is one. Induct from the root, since any tuple enabling a change would mark the next edge and every descendant. Thus $`R(y)_u`$ is contained in the flag-one projection at such a leaf. A marked attachment yields a full list under $D$, as does its additional flag-zero error rule. In every case $`R(y)\le D(y)`$.
* Under a swap, $`R_e(b)`$ becomes the previous $`R_e(b+\sigma_e)`$. Reindex the OR over the incoming bit. Shared incidences have the same swap and all untested positions are summed out. Thus on the entire cube

```math
R(\tau_\sigma y)=\tau_{\sigma|_{E(H)}}R(y). \qquad (1)
```

For tree swaps the right side is simply $R(y)$. For all host swaps use invariance of $B$, along with its downward closure. We obtain $`R(Z_G)\subseteq B`$. On the original [copying face](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/flag.md#the-map-on-all-words) the tree transmits just one and $`R\Phi(x)=x`$ on **all** source words. These implications also hold with any invariant downward family of source negatives in place of $B$, defining $Z$ accordingly. The implication $`R(y)\in V_H\Rightarrow y\in V`$ is unnecessary and can fail on a gap input, as in the [damaged flag-zero test](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/decoder.md#why-the-directions-agree).

## Physical costs

Use a single source circuit, or a single joint monotone DAG producing nested cuts and on-rank decisions. Feed its entire input list from one copy of $R$. The root costs fourteen binary ORs. Each further tree edge costs at most eighteen gates, from four ORs of four bits each, four ANDs and two final ORs. At a leaf with $`p_u=2^{\deg_H u}`$ source bits first aggregate the sixteen physical ports by attachment bit and source tuple, then use two ANDs and one OR per output. This costs $`16-2p_u+3p_u=16+p_u`$. The total is at most

```math
14+18(n+L-2)+16L+p=18n+34L+p-22\lt 3P. \qquad (2)
```

This charge includes every route in the tree and every leaf in every part, with fan-out at forks and across all ranks. Other host ports are unused. It gives the same upper bound on the enlarged negative set $`V\cap R^{-1}(B)`$ and even on its union with off-promise words in $`R^{-1}(B)`$.

With **fixed** labels a cheaper one-sided computation suffices. Set an alarm on the first edge by OR of the eight root ports giving zero. On each later edge OR its parent alarm with the four ports giving incoming one and outgoing zero. At each leaf return the flag-one projection with its alarm ORed into each bit. This map contains every actual projected row on a positive, since a route ending at zero must start at zero or make a one-to-zero transition. It is below $D$ pointwise, since each such event triggers its mark. The total cost is at most

```math
7+4(n+L-2)+8L=4n+12L-1. \qquad (3)
```

For the leaf count, OR each of the disjoint classes of its eight flag-one ports with its alarm. This implementation supplies an upper bound on the true fixed-label optimum. Comparing with that optimum requires a lower bound allowing arbitrary redesign, as in [the gate count](price.md#one-hidden-bit-costs-linearly-many-gates).
