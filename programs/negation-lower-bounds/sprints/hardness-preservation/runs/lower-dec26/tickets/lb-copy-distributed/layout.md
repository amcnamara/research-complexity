# One layout of disjoint paths for every surviving set and exclusion

Use the parameters, groups and signals of [the selection lemma](pool.md). The graph on each copy's sites is the logical unit graph. We first fix all wires. Then for every retained set $R$ satisfying (1) and every forbidden endpoint graph $E$ of [the permitted size](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/avoid.md#choice-of-tests), we give site settings routing two disjoint paths into each of $m$ cells. These settings do not use the ordinary control words chosen to realize path systems.

## Gates fixed before erasures

In each group $G$, use one virtual copy of the same $n$-point unit graph, indexed like its data sites. Split its $n$ vertices into $2c$ blocks of nearly equal size. Pair the blocks arbitrarily, making $c$ cells for that group, $d$ cells in total. Cells have fixed indices $`i=1,\ldots,d`$. Use [the layered construction](https://github.com/amcnamara/research-complexity/blob/e03b052200df3006938923979b534145cbb62429/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/guards.md#the-fixed-circuit) locally in each group.

Write $`N[v]`$ for a vertex and its at most eight neighbors. For this paragraph suppress the group index. Assign distinct signals among $`T_{G,f,v}`$ to move guards $`g_{vw}`$ for $`w\in N[v]`$, start guards $`\alpha_v`$ and bypass guards $`\beta_i`$. These require at most $`10n+c`$ signals. Put

```math
\begin{aligned}
P^0_v&=X_{G,v},\\[0pt]
P^j_v&=\bigvee_{w\in N[v]}(g_{vw}\land P^{j-1}_w)
\qquad (1\le j\le L),\\[0pt]
Z_i&=\beta_i\lor
\bigvee_{v\text{ in cell }i}\big(\alpha_v\land(X_{G,v}\lor P^L_v)\big).
\end{aligned}
\qquad (8)
```

The layers are acyclic with at most $`17pnL+3pn=O_\delta(mJ^7)=o(h)`$ binary gates. The same move bits are used at every layer. No bound on fan-out and no promise on simultaneous flags is required. The input coordinates at the 13 reserved vertices have been set to zero in the virtual copy.

## Paths with allowed endpoints

Fix arbitrary $R$ as in (1), and any $E$ on the retained sites with $`|E|=O_\delta(hD_0^6)`$. Choose the data and guard copies in each usable group as in (3)–(5). Identify each usable virtual graph with the graph of its real retained data copy. There are $g$ such graphs and

```math
N=gn\ge 8mJ^5,\qquad gc\ge 2m.
```

The unusable groups have bypass guards high. We claim that among the usable groups at least $m$ cells can each have one path starting in each of their two blocks. All these paths must be vertex-disjoint, of positive length at most $L$, with no reserved vertex on a path and no forbidden pair of endpoints. Interior moves may use edges of $E$.

Start with no blocks served. While more than $`gc/2`$ of the $`2gc`$ usable blocks lack paths, start a walk uniformly on the $N$ sites and take $L$ lazy steps. From a site move to each distinct neighbor with probability $`1/16`$ and otherwise stay. Use the original graphs, even when avoiding previously used vertices.

* Each unserved block has at least $`\lfloor n/(2c)\rfloor\ge n/(4c)`$ possible starts. The probability of starting in some unserved block is at least $`1/8`$.
* The uniform law is stationary. The probability of visiting a reserved site or a previously used vertex at any time is at most

```math
\frac{(L+1)(13g+2gc(L+1))}{N}
=O(J/n+J^{-3})=o(1).
```

* Inside each copy the [unit-walk estimate](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/assembly.md#finding-a-pair-even-after-earlier-regions-have-been-used) gives transition probability at most $`1/n+\rho^L`$ between any specified sites, by applying the mean-zero norm bound to centered singletons. There are no transitions between copies. The [assigned length constant](https://github.com/amcnamara/research-complexity/blob/7a7e8e5d49ffd31b54e1ba1c74800eaf74ac492c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sparse.md#proof) gives $`\rho^L\le D_0^{-8}`$. Hence the probability of coincidence or a pair in $E$ is at most

```math
\left(1+\frac{2|E|}{N}\right)\left(\frac1n+D_0^{-8}\right)
=O_\delta\!\left(\left(1+\frac{D_0^7}{J^8}\right)
\left(\frac1n+D_0^{-8}\right)\right)=o(1).
\qquad (9)
```

This bound allows the entire forbidden graph to be concentrated inside the selected copies. Some walk therefore serves a fresh block without any bad event. Remove stays and erase cycles, preserving the two distinct endpoints. Mark the path vertices used and mark its starting block served. The terminal need not be in the starting block. At termination at most $`gc/2`$ cells can lack a path in either block. Keep any $m$ complete cells and forget all other paths.

## One setting for all choices

In each retained path, enable just the move pointing along the path and a self move at the terminal. Set the other move guards low. Raise start guards exactly at the starts, and bypass guards exactly at unused cells. This is possible by (3) using guard sites disjoint from the selected data. Unusable groups are already bypassed.

At a retained start, (8) transmits the terminal site after $L$ layers, since the path has length at most $L$ and stays at its last vertex. In particular, for **all** settings of the unreserved data sites, each used $`Z_i`$ is the OR of the four endpoints of its two paths. Every other $`Z_i`$ is high. The selected data and guard copies and these settings remain fixed when we choose either path in each used cell. This gives $`2^m`$ different admissible systems of exactly $m$ paths. All their endpoints are actual retained site variables. Fixing the selectors and guards here is an assignment to nonendpoints in the cut test. It imposes no requirement on the realization of any logical disjunction by ordinary controls.
