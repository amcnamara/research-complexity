# What a fixed number of graphs can save

This tests the remaining one-graph question in the [branch comparison](../../reports/2026-12-29-190616-branch-prices.md) at `3574798a14a2639d5eaffb28624ef9ecc9d24473`. It concerns **only** the cheap bipartite summand $S$ of [the menu test](menus.md#a-cheap-addition-that-forces-the-same-price-at-two) at `b809fff95df6a8096663837e8de0dbd3526853a3` and its additions to the two-port terms. This $S$ has two branches per block. The [pyramid](budget.md) is a separate example.

Take $g$ blocks, $k\ge2$ rows per block and $gk\le m$. The alphabet has size $m$, and $D=gk(m-1)$ prices vary. For any of $S$, $P_2+B+S$ and $B+S$, let $`h_*`$ be the minimum maximal measurement rank of the support on this box in the [menu model](menus.md#model-and-count). Use at most $L$ graphs each of order at most $n$, with $`16m^2\le n\le m^C`$ for a fixed $C$ admitting that range. The saving relative to reading all coordinates satisfies

```math
D-h_*=\begin{cases}\Theta_C(gm) & L=1,\\[0pt]
\Theta_{C,L}((g+k)m) & L\ge2\text{ fixed}.\end{cases}
```

In particular on the square test both savings have order $`m^{3/2}`$. The [supervisor's larger savings](../../reports/2026-12-29-190616-branch-prices.md#two-consequences-conditional-on-the-menu-bound) for a fixed positive power of $m$ alternatives cost a growing number of graphs. The necessary rank estimates below allow further arbitrary convex additions. The constructions realize just the three targets named above.

## Upper bound on the saving for one graph

Use the sign comparison from [the shared measurement proof](../../reports/2026-12-29-190616-shared-prices.md) at `6398d231dad91e6669246507f8e01151770ee2cc` as in [the menu count](menus.md#model-and-count). We may tie **any subset** of blocks independently. Set all alternative prices to $-1$ in an untied block. Its zero labels are strict and branch one wins strictly, so it adds only a local constant. The two-port summands, when present, are convex additions.

For one graph let $U$ be the row space of its measurements. Choose a basis in $`\mathbb R^D/U`$ from the coordinate images, with $`d_i`$ axes from row $i$. Tie just one block $J$ with one nonempty mask. By the one-block contact argument its mask projects into the span of a single endpoint sum. There are at most $`A=(2n+1)^2`$ choices for that sum. Masks naming only basis positions project to distinct nonzero lines, since their coordinates in the chosen basis have entries zero or minus one. As in [the one-block inequality](menus.md#scaling-and-gates),

```math
m^{\sum_{i\in J}d_i/(m-1)}\le\prod_{i\in J}(1+d_i)\le A+1 .
```

This holds for **every** block for the same quotient and the same basis. Hence $`D-h_*\le g(m-1)\log_m(A+1)`$. The disjoint choices here are on the test side. The graph is free to share all auxiliaries and measurements.

## Boundedly many graphs

Let $`s=1+\lfloor\log_2 L\rfloor`$, $z=Ls$ and $`T=(m-1)\log_m(1+zA2^z)`$. I claim

```math
D-h_*\le gT+(z-1)k(m-1).
```

Assume the opposite for a representing list, duplicating graphs to reach $L$ if needed. For each graph take its own quotient basis as above. Each must have at least $z$ blocks containing more than $T$ selected basis positions apiece. Otherwise the sum over all blocks would be at most the right side, contradicting the quotient dimension. Assign $s$ of those blocks to each graph, all assignments disjoint. A greedy choice works because fewer than $z$ blocks have been used before each choice.

Tie just the $z$ assigned blocks. In each choose independently and uniformly one nonempty mask on the assigning graph's basis positions there. By the product lower bound above it has **more** than $`zA2^z`$ possible choices. The random selection proves existence of a simultaneous test and supplies no randomness to a representation.

Fix one assigned block $J$ and condition on the choices in the others. For its graph to count $J$ under the shared measurement proof, some combination of the tied masks with nonzero coefficient at $J$ must lie in an endpoint sum plus $U$. Pass to that graph's quotient. Its mask for $J$ must lie in the span of the other $z-1$ projected masks and one projected endpoint sum. Each such subspace has dimension at most $z$ and contains at most $2^z$ of the allowed projected masks. Indeed a restriction to at most $z$ basis coordinates is injective there, and each entry is zero or minus one. Even after taking all $A$ sums the conditional probability is strictly less than $1/z$. The other masks need not be binary in this graph's basis.

A union bound gives a choice for which every graph counts none of its $s$ assigned blocks. Thus each graph receives at most $`2^{z-s}`$ of the sign probes in the contact argument. Since $`L2^{z-s}\lt2^z`$, this is impossible. The bound follows. For fixed $L$ and polynomial $n$, $T=O_{C,L}(m)$. No claim of sharp dependence on growing $L$ from this estimate is intended.

## Matching construction for the saving

For one block leave a suffix of $\ell$ rows unmeasured, $`1\le\ell\le k`$. Write $j=k-\ell$. Keep both directed branch chains from the [bipartite example](menus.md#a-cheap-addition-that-forces-the-same-price-at-two) through just the first $j$ rows, including the weighted entry arc of each branch. Split internal vertices with idle edges as before, with one compulsory source output. In place of the sink make $`m^\ell`$ **optional** terminal input vertices, one per suffix tuple. Join the last output of each branch $x$ to each terminal. Put the sum of the nonzero suffix-label prices on the terminal as a free affine vertex price. Charge the edge from branch $x$ an intercept of $2x$ per zero symbol, using the fixed center price one. All other vertices are required covered. The construction gives exactly one choice of branch and full label word, including ties and multiplicities before projection. The left and required right vertex counts differ by one, so exactly one terminal must be used. The unique path ending there reads the prefix, and all other nodes use their idle edges.

Writing $`J=2(j+1+jm)`$, there are $`2J+1+m^\ell`$ vertices and $`J+2+4jm+2m^\ell`$ edges. Sparse encoding takes $`O((J+\ell m^\ell)\log(m+2))`$ bits per block by listing each suffix once, with intercepts of magnitude at most $2\ell$. Prefix prices use $j(m-1)$ coordinate measurements. There is no nonlinear preprocessing. The direct residual edge rank of this presentation is exactly $j(m-1)$, since changing just a prefix choice preserves every vertex coverage and gives each corresponding unit change of slope. Suffix prices can all be removed as vertex prices. On integer inputs of bit length $w$ a tuple sum uses $`w+O(\log(\ell+1))`$ bits.

Take $\ell=1$ in every block. A disjoint union saves $g(m-1)$ measurements with one graph. With two graphs also fix the branch in **one** block as in the [supervisor's construction](../../reports/2026-12-29-190616-branch-prices.md#upper-estimate-on-the-matching-control). For that block use a compulsory star per row with one optional leaf for each choice, paying the prices on the leaves and the fixed branch toll once. This saves $k(m-1)$ there. The total saving becomes $(g-1+k)(m-1)$. The two-port graph with private leaves and fixed cube correction, or the cube alone, adds zero rank. Each alternative fits the order budget. The terminal version uses at most $6km$ vertices per block at $\ell=1$, and the private-leaf graph without term subdivisions uses $9m^2/2+39m/2$ vertices. The sparse wiring remains quadratic up to index lengths.

[Finite checks](endpoints.py) replace the sink in the actual graph and re-enumerate perfect matchings with each possible final terminal retained. Run `python3 -B endpoints.py` here. For $(m,k)=(4,2),(4,3),(8,2)$ and every suffix length through $k$, the original multisets of $32,128,128$ projected records respectively are preserved, and integer elimination confirms the stated residual ranks. The coverage and union bounds are hand proofs using the shared internal contact argument. Priority and independent verification remain open. These estimates concern a cheap summand and its use in a signed control. They do not estimate the cost of an arbitrary objective-dependent observation or of a general pair of lifts.
