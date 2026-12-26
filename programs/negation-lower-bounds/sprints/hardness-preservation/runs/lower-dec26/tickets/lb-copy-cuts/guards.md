# Choosing the endpoints after a sparse exclusion

The [forbidden-pair refinement](avoid.md) excludes the fixed cells of (11). It still cannot force a cheap cut from linear gate count alone. We give **one** positive circuit fixed before the forbidden graph, the realization, any redesign and the cut. It satisfies, for every choice allowed in (14) and (15),

```math
r_E\ge m-O_\delta(m^2J^{10}/h)
\quad\text{or}\quad
\left(e_E\ge m\ \text{ and }\ q_E\ge 2^{\Omega_\delta(m^2/h)}\right).
\qquad (17)
```

Here $`m^2J^{10}/h=o(m/J)`$ since $`J^{14}/D_0\to0`$. This improvement to the adverse example uses the freedom in the definition of $`r_E`$ to test inactive site settings. All guards below are **existing site bits**. No guard setting is required of the ordinary controls $u$.

## The fixed circuit

Use the first $`p=\lceil mJ^5/n_b\rceil`$ whole copies with $`n_b`$ as in [the cell example](cells.md). Their $`N=pn_b=\Theta(mJ^5)`$ sites are the data sites. They contain $`N'=p(3b-n_b)\le A m`$ controls with $`A=O_\delta(J^5)`$, taking $`A\ge1`$. We still have $`N=o(M)`$ and $`p=o(t)`$. Put

```math
L=\lceil C_0J\rceil,\qquad
s=\lceil m/J^2\rceil,\qquad d=m+s.
```

Partition these $N$ sites as evenly as possible into $2d$ blocks and pair the blocks arbitrarily to form $d$ cells. The partition has no geometric requirements. For a data site $v$ let $`N[v]`$ consist of $v$ and its unit neighbors. Give each ordered choice $`w\in N[v]`$ its own guard $`g_{vw}`$, each data site its own start guard $`a_v`$, and each cell a bypass guard $`b_i`$. Use distinct sites outside the data copies for all these flags. Compute

```math
\begin{aligned}
P_v^0&=z_v,\\[0pt]
P_v^j&=\bigvee_{w\in N[v]}(g_{vw}\land P_w^{j-1})
\quad (1\le j\le L),\\[0pt]
Z_i&=b_i\lor\bigvee_{v\text{ in the two blocks of cell }i}
 \left(a_v\land(z_v\lor P_v^L)\right).
\end{aligned}
\qquad (18)
```

These are layers of a DAG even though the underlying graph of allowed moves has cycles. All layers read the same guards. For arbitrary flags the functions are positive and well-defined.

Use [equation (11)](cells.md#slots-and-actual-matching-values) with $d$ columns, $`a=\lfloor M/(8m)\rfloor`$ rows and $m$ fresh tags per row. Keep column one zero, $`Y_0`$ with its own tag, and the placement on matching edges. Use the same [random placement argument](cells.md#distributing-control-positions-among-columns) on the $`d-1`$ nonreserved columns with

```math
k=\left\lceil 8A(2+A)m/a\right\rceil
=O_\delta(m^2J^{10}/h)=o(m/J).
```

The union bound is now at most $`2^{d+N'}\exp(-ak/(4A))\lt1`$, since $`d\le2m`$. Fix an array for which every such $k$-set leaves fewer than $`m/4`$ control positions unread.

There are at most $`10N+d`$ guards and $`am+1`$ tags available disjointly from the data since $`11N+d=o(M)`$ and $`am\le M/8`$. The number of binary gates in (18) is at most $`17NL+3N`$, using at most nine choices per vertex. This is $`O_\delta(mJ^6)=o(h)`$. The mask and tag part costs at most $`a(2d-1+m)+d=O_\delta(h)`$. Free fan-out is used, with no free Boolean operation beyond wires and constants.

## Finding the paths for an arbitrary forbidden graph

Fix $E$ as in (14). We need one path starting in each block of at least $m$ of the cells, thus two paths per used cell. All paths must be disjoint, of positive length at most $L$, and avoid $E$ at their endpoints. A terminal site need not lie in its start block.

While more than $s$ blocks lack a path, start a stationary walk on the union of the selected logical copies. Start uniformly on all $N$ sites and use the [lazy unit walk](https://github.com/amcnamara/research-complexity/blob/44e834631a6db0b9972c8d9d8379246fb70bc499/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/assembly.md#finding-a-pair-even-after-earlier-regions-have-been-used) for $L$ steps on the original graphs with no deletions. Within each copy the transition to any specified site has probability at most $`1/n_b+D_0^{-8}`$ by the mean-zero estimate used in (16). This bound holds **inside each component**. We do not use mixing between copies.

* The probability of starting in a block that still needs a path is at least $`s\lfloor N/(2d)\rfloor/N=\Omega(J^{-2})`$.
* At most $`2d(L+1)`$ sites have been used. By stationarity the probability of ever visiting one of them is at most $`2d(L+1)^2/N=O(J^{-3})`$.
* The probability of coincidence or a forbidden pair is at most

```math
\left(1+\frac{2|E|}{N}\right)\left(\frac1{n_b}+D_0^{-8}\right)
=O_\delta\!\left(\left(1+\frac{D_0^7}{J^8}\right)
\left(\frac1{n_b}+D_0^{-8}\right)\right)
=o(J^{-2}).
\qquad (19)
```

The favorable event therefore occurs. Erase stays and loops to obtain a simple path and mark its block and vertices. At the end at most $s$ cells lack one or both paths. Choose any $m$ complete cells and drop the other paths.

Set the start guards high exactly at the chosen starts. On their paths point each vertex along the path by enabling just the corresponding move. Point terminals to themselves and leave other moves low. Enable the bypass only at unused cells. Denote this **single** assignment of guard sites by $`\gamma`$. At a chosen start, (18) now returns the terminal site at layer $L$, by following the moves for $L$ steps. Thus $`Z_i`$ is the OR of the four endpoints in each used cell, and is one at each other cell. The guards depend on the path layout but stay the same for all the following tests.

## Common probes and the two costs

Choose one of the two paths per used cell. This gives $`2^m`$ permitted systems with the same guards. For any realization of all permitted systems, the restrictions of the corresponding words to the $`N'`$ controls are distinct by [the essential-site argument (10)](cells.md#the-subfamily-forces-information-in-a-short-part-of-the-input). Indeed distinct choices give different sets of essential endpoints in the selected copies.

Fix the inactive sites at $`\gamma`$ on guards and zero elsewhere. Each selected cell now reads the OR of its active pair. This is a valid nonendpoint setting when charging $`r_E`$, whatever ordinary controls realize these systems. If $`r_E\lt m-k`$, for each system at least $`k+1`$ groups can stay free with a single vector of actual cut values. Choose $k$ free cells outside column one. For a free cell $i$ the compatible word lowers its selected pair and raises all other free pairs, leaving the legal pins intact. For a common upper probe keep the guards and tags unchanged and set precisely the four endpoints of every **other used cell** high among the data. Every remaining data site is low. This dominates the compatible word, regardless of which path per cell was selected or how the other pairs were pinned.

At the two comparable words the actual answer at each row slot is exactly the control named by column $i$. Use [the squeeze (12)](cells.md#reading-a-common-probe-after-arbitrary-orientations) to read it at the upper probe with cut bits held at the compatible values. Thus [the same count](cells.md#counting-across-the-same-free-columns) applies with $`\binom{d-1}{k}`$ possible free sets. Its logarithm is $`o(m)`$. The minimum section count within some row is at least $`2^{m/(2a)}`$. The $m$ remaining slot functions there are distinct by actual substitution. For instance turn all guards low so that $`Z_1=0`$ and vary the tags. This proves (17). The proof concerns the full remaining functions on all sites, even though the family of compatible words is chosen after $E$.

## Scope

On the selected systems with the indicated inactive sites, agreement with the logical product holds for every endpoint assignment. As in [the cell test](cells.md#slots-and-actual-matching-values), raising one unchosen endpoint of a rejecting pair gives a false positive. So the full physical identity still fails. The map also uses only $`o(t)`$ whole copies for the data and the control array, although its guards and tags can be elsewhere. Fixing the flags of the data copies high makes every displayed slot independent of the other ordinary controls. This concentration gives a separate way to exclude the map.

## Finite routing check

[guards.py](guards.py) tests (18) on the $`53\times 53`$ torus using the [four generators and their inverses](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L92-L108). Run from the repository root with

```sh
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/guards.py
```

Two layouts use the same ten blocks, five layers and fixed wires. Both exclude the 10,918 direct unordered neighbor pairs plus 20 further pairs. Each additionally excludes the other layout's terminal choices for the common starts. The first bypasses cell one and the second cell four. Each uses eight disjoint paths on 36 vertices. After guard substitution the check propagates sets of OR inputs, so for each layout it verifies the four claimed endpoint sets on the entire data cube. This finite routing check is separate from the asymptotic existence argument in (19).
