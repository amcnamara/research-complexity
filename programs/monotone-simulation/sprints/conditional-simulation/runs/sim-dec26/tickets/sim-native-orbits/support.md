# Which edge negations can a small HALF-CLIQUE source omit?

**NATIVE · candidate for review.** At every triangular length let $`n=\binom v2`$ and $`k=\lceil v/2\rceil`$. Write $F$ for the bit indicating a clique of size at least $k$ on these $v$ labelled vertices. Let $U$ be any set of edge variables and let $`h=\lvert\bigcup_{e\in U}e\rvert`$ count its incident vertices. The sets may vary arbitrarily with $v$.

Assume exact ordinary size $`n^A`$ eventually for one fixed $A$. Using the sparse matching result below, **polynomial size with all negative literals on $U$ omitted is possible exactly when $`h=O(\log v)`$**. The forward implication uses only the size of the circuit omitting those literals. The reverse implication uses only the ordinary source assumption. A star and a complete graph on equally many incident vertices have the same scale for this test, despite very different edge counts.

We measure omission in a De Morgan DAG with binary AND and OR, allowing a NOT only on a raw input. Positive occurrences are free to use any edge. All gates including input NOTs cost one each, with free fan-out, wires and constants. Negations can be pushed down in a general DAG by computing both polarities of every binary gate, swapping the two wires at NOTs. Count the negative inputs actually used after this transformation or any redesign in De Morgan form. Many such inputs can come from a single internal NOT. The result gives **no corresponding lower bound on the number of internal NOTs**.

## Necessity, including restrictions used by a recursive construction

Allow $`|S|\le v/8`$ edges fixed to zero. Count $h$ only on the members of $U$ disjoint from all endpoints of $S$. Suppose a signed source of size $s$ is correct for $`F(x\setminus S)`$ on the whole residual cube. For

```math
r=\min\{\lfloor h/6\rfloor,\lfloor v/16\rfloor\}
```

and all $r$ above an absolute threshold, we obtain

```math
s+3r+2 \ \ge\ 2^{\kappa r}. \qquad (1)
```

Here $`\kappa\gt0`$ comes from the following external input.

**Sparse matching premise.** The public Lean theorem [degreeThree_lower_bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L94-L107) and its [model](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L42-L89) give a bipartite host $H$ at each side length $r$, of maximum degree three. For all large $r$, every monotone circuit correct for perfect matching on all subgraphs of that host has at least $`2^{\kappa r}`$ nodes, counting inputs. It may read any of the $`r^2`$ pairs. Only $`m=|H|\le3r`$ of them can be present. I inspected the pinned declaration and definitions. The [source audit](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) and [build receipt](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) cover the 25 December 2026 Cslib Frontier pin. This ticket uses that external result without rebuilding it.

**Locating free links.** Take a spanning forest of the graph of the counted edges on their $h$ endpoints. Its bipartition has a side of size at least $`h/2\ge3r`$. Select $m$ vertices there as leaves, one for each host edge. For each leaf choose any forest neighbor on the other side as its center. Several leaves may use the same center. Each designated link is in $U$. Complete the centers to a core of $`c=k-r`$ vertices disjoint from the leaves and endpoints of $S$. Indeed $`c\ge3r`$ and $`c+m\le k+2r\le v-2|S|`$ for large $v$. The remaining vertices are spares.

**Restriction.** Set the core complete. A leaf for $`(i,j)\in H`$ is joined to the whole core except that its designated link reads the bit of $`(i,j)`$. Two leaves are joined precisely when their left indices differ and their right indices differ. Isolate all spares. For later weight adjustments one may instead add any spare-to-core edges outside $S$. No other edges are present.

A clique meeting a spare has size at most $`c+1\lt k`$ for $`r\ge2`$. All other cliques have at most $c$ core vertices and at most $r$ leaves by the left indices. Equality at $k$ forces the entire core and one leaf of each left index, with distinct right indices. All those links must be on. Conversely the leaves of any perfect matching together with the core attain $k$. In particular a missing link cannot be evaded by dropping its center.

The only nonconstant inputs lie in $U$, each used once by the restriction. No negative literal reading one of them occurs. All remaining negative literals are constants. The projected graph therefore costs at most $`s+m+2`$ nodes in the external model, counting the $m$ input nodes and two constants. It decides the promised matching problem exactly, proving (1). Since $`r\ge h/16-1`$, size $`s\le n^B`$ forces $`h=O_B(\log v)`$ uniformly in the restriction. Consequently only $`O_B(\log^2 v)`$ edges on untouched vertices may lack their negative literal.

## Sufficiency at the original length

Take $`S=\varnothing`$, put $`R=\bigcup_{e\in U}e`$ and let $`Q_J=U\cap\binom J2`$ for $`J\subseteq R`$. In a copy $`C_J`$ of the hypothesized source, tie exactly the edges of $`Q_J`$ high among $U$ and the rest of $U$ low. Leave all other inputs untouched. Then

```math
F(x)=\bigvee_{J\subseteq R}
\left(C_J(x)\ \land\ \bigwedge_{e\in Q_J} x_e\right).
```

A passing guard ensures that the hardwired input is contained in $x$. Conversely, intersect any witnessing clique with $R$ to obtain a guard that passes and a copy preserving that clique. With the two polarities implementation and one shared bank of input NOTs outside $U$, the total size is at most

```math
n+2^h(2n^A+|U|+2).
```

This is one polynomial when $`h\le C\log_2 v`$ for fixed $C$. It pays for the copies, every guard and the final OR. No auxiliary witness is supplied. The argument establishes existence of a signed source without the designated negative inputs. It does not provide a positive band circuit or a saving in the original NOT budget.

## Weight check on native inputs

With no deletions, set $`r=o(v)`$ and keep the same restriction. Before adding spare links, the number of fixed ones is

```math
b_0=\binom c2+m(c-1)+P,
```

where $P$ counts compatible unordered pairs of host edges. The $`c(v-c-m)`$ spare-to-core links can add any integer from zero to that capacity. Since $`m\le3r`$ and $`P\le\binom m2`$, the two endpoints for the fixed ones are $`(1/4+o(1))n`$ and $`(3/4+o(1))n`$. Thus for any integer $`a\in[n/3,2n/3]`$ the whole projected cube fits on weights $`[a,a+m]`$ by fixing $`a-b_0`$ spare links high.

For example, any positive circuit agreeing with HC throughout $`[a,a+D-1]`$ has to satisfy (1) whenever $`3r\lt D`$, $`r=o(v)`$ and $r$ is sufficiently large. Here every edge is eligible for $U$ and we may take any smaller $r$ in the construction. Taking $`r=\min\{\lfloor(D-1)/3\rfloor,\lfloor\sqrt v\rfloor\}`$ forces $`D=O_B(\log v)`$ at size $`n^B`$. This is a restriction on a single positive interval. It leaves logarithmic and slower growing widths open. The separate argument for ordinary sources uses full residual correctness even at those widths.

## Evidence and prior work

* [Koroth and Sarma, v2, 3 February 2015, Theorems 6–7 and pp. 15–16](https://arxiv.org/pdf/1404.7443v2#page=15) give the close depth comparison under an orientation restriction. Their protocol communicates the intersection with a distinguished vertex set. The upper construction above is the size accounting for that idea. The lower argument here treats an arbitrary pattern of omitted literals by its incident vertices, even if the pattern contains no triangle. [Journal edition](https://doi.org/10.3233/FI-2017-1515), 2017. No priority claim.
* [Host.lean](Host.lean) proves `NativeHost.projection` for arbitrary bipartite host, edge bits, center map and spare-to-core links, with $`r\ge2`$. Clique means an embedding of $`c+r`$ positions. Perfect matching means a total injective choice of allowed active columns, one per row. Lean 4.19.0 reports `propext`, `Classical.choice`, `Quot.sound`. The forest selection, labelling, resource inequalities, asymptotics, source construction and connection to the external lower bound are hand arguments.
* [host.py](host.py) checks every omission set and every input on five vertices (1,048,576 cases), including the guard identity and the half-size leaf guarantee. On the two-by-two complete host it checks all center maps and subgraphs, every spare fill at nine vertices (82,944 cases) and every prefix fill at twelve vertices (69,632 cases). These are finite checks.

From this directory run `python3 -B host.py`. From the repository root use

```sh
ticket=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits
(cd lean && "$HOME/.elan/bin/lean" "../$ticket/Host.lean")
node graph/github_math.cjs "$ticket/support.md"
```
