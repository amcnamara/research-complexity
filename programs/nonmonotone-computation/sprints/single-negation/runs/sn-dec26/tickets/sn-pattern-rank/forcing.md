# One threshold forced on every rank

**Claim.** The uniform polynomial bound fails. In fact a linear construction embeds monotone separation into one prescribed cut of every allowed rank, even on patterns of bounded degree. This concerns the mark ranks in [the pairing construction, (7)–(8)](https://github.com/amcnamara/research-complexity/blob/954653de3735552acba24b24df26657d4e188391/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-four-corners/patterns.md#a-common-rank-for-overlapping-edges). The final Boolean output can be much cheaper.

Fix a nonempty simple bipartite pattern $E$ of $t$ edges. A packing is a set of pairwise apart edges, meaning disjoint with neither cross present **in the fixed pattern**. Write $r$ for its maximum size, $`q=\lceil\log_2(r+1)\rceil`$ and $`M=2^q-1`$. A rank is increasing under inclusion, takes integer values from zero through $M$ and rises strictly on adding any edge apart from all the marked edges. Ranks exist since the maximum packing size inside the marks works.

If $D$ contains a packing of size $l$ and a packing of size $u$ is apart from every edge of $D$, then every such rank satisfies

```math
l\le R(D)\le M-u.                                                   \qquad (1)
```

Add the first packing from empty and use monotonicity. Add the second starting at $D$ and use the cap. This reasoning permits arbitrary jumps and unused values.

## From two verifiers to a single threshold

Let $Y,Z$ be sets of words on $n$ bits with **no** $`y\in Y,z\in Z`$ satisfying $`y\le z`$ coordinatewise. Assume two Boolean circuits verify membership in the respective sets using private witness bits. Count their inputs, witnesses and gates, with the shared inputs counted on both sides, in $L$. Use binary AND and OR, unary NOT and constants. The verifiers describe a fixed graph. No verifier gates are supplied to a circuit testing marks.

For any $`d\ge32`$ and integer $`0\le \sigma\le d-1`$, the construction gives a pattern with

```math
t=O(d^2 L),\qquad \Delta(E)\le 1+28d,\qquad
M-r=\sigma.                                                        \qquad (2)
```

It gives one projection $`x\mapsto D(x)`$ and $`d-\sigma`$ consecutive thresholds that **all** separate $Y$ from $Z$ for **every** rank. Each mark is a constant or an uncomplemented input bit. Consequently each of these individual outputs costs at least the minimum positive circuit size of a separator, even if given free sharing with all other outputs in the same DAG. Here and below the lower bound counts distinct gates in the whole DAG or in the ancestors of one indicated output. It never adds overlapping costs.

### A graph of local assignments

Use separate variables on the two sides. Within each verifier put a group for each input or witness bit allowing either value, one per constant allowing its specified value, one per gate allowing its truth table, and one pin group requiring the verifier output to be one. A group consists of the allowed assignments to its incident variables. Split large fan-out by a binary tree of equality gates, counting the pin as a consumer. The total number of input slots to all original gates and pins is linear in $L$, so this uses $O(L)$ groups. Each variable occurs in at most three groups counting its defining group. Repeated arguments of a gate must agree.

Form a conflict graph $F$ on these assignments, called atoms. Within each side join distinct alternatives in the same group and assignments that disagree on any common variable. Across sides join **only** the public input atom for $`y_i=1`$ to the public input atom for $`z_i=0`$, for each $i$. Each group has at most four alternatives. The degree bound is $`3+3\cdot 2\cdot 4+1=28`$. Fix a proper coloring with $d$ colors by greedy coloring.

Let $a,b$ count groups on the $Y,Z$ sides, respectively. The independence number is

```math
\alpha(F)=a+b-1.                                                    \qquad (3)
```

Indeed a full choice on both sides would give consistent computations, hence $`y\in Y`$ and $`z\in Z`$, with $`y\le z`$ by the cross conflicts. Conversely, if $Y$ is nonempty, choose any accepting computation on the first side. Run the second on the same public input with arbitrary private bits and omit just its pin. If $Y$ is empty and $Z$ nonempty exchange sides. We assume at least one set is nonempty. For two empty sets one can use the construction for $Y$ consisting of one word and $Z$ empty.

On input $x$ mark all first-side atoms except that each public input atom for $`y_i=1`$ is marked exactly when $`x_i=1`$. Mark no second-side atom.

* For $`x\in Y`$ there are $a$ independent marked atoms, using an accepting computation on $x$.
* For $`x\in Z`$ there are $b$ independent unmarked atoms with **no conflict with any mark**, using an accepting second computation on $x$. An input zero there only conflicts across sides with a first-side input one whose mark is off.

### Keeping cross edges in the packing bound

Replace each atom $u$ by $d$ pairs $`(u,i)_L,(u,i)_R`$ with one private edge per pair. For every conflict $uv$ place all $`d^2`$ edges from the left copies of $u$ to the right copies of $v$ and also the reverse orientation. These are the only other edges. The maximum packing size in this graph is **exactly** $`d\alpha(F)`$.

This uses the extended bipartite double cover from [Chalermsook, Laekhanukit and Nanongkai, (4) and Definition 2.1](https://arxiv.org/pdf/1212.4129#page=2) after replacing each atom by an independent set of copies. Here the copy multiplicity allows an exact upper bound by coloring.

The private edges of an independent set attain this number when the set is maximum. For the upper bound label each packed private edge by its copy index and each packed cross edge by the color of its left atom. For a fixed label, projection to the left atom is injective and its image is independent.

* Two private edges of the same label from one atom coincide. A cross edge excludes every other edge with its left atom, since all copies of that atom reach its right endpoint.
* If one of two edges is private and their left atoms conflict, the other's left endpoint reaches the private right endpoint. If both are cross edges bearing the same label, proper coloring rules out conflicting left atoms.

Summing over labels gives the upper bound. Merely counting packed private edges could miss large packings made of cross edges.

### Setting the budget

Take $Q$ least with $`2^Q-1\ge d(a+b-1)+\sigma+1`$. Add $`p=2^Q-1-d(a+b-1)-\sigma`$ isolated pairs with one edge each, so $`p\ge1`$. The new maximum is $`r=d(a+b-1)+p=2^Q-1-\sigma`$. Since $`2^Q-1\ge 2\sigma+2`$, we have $`2^{Q-1}\le r`$ and $q=Q$. Minimality gives $`p=O(dL)`$. There are $O(L)$ atoms and conflicts, proving (2).

The final projection $D(x)$ marks just the private edges of marked atoms, including all copies. Apply (1) to get

```math
\begin{aligned}
x\in Y &\ \Longrightarrow\quad R(D(x))\ge da,\\[0pt]
x\in Z &\ \Longrightarrow\quad R(D(x))\le M-db-p=da-d+\sigma.
\end{aligned}                                                       \qquad (4)
```

The rejecting extension uses every padding edge. Thus the thresholds with $`da-d+\sigma\lt i\le da`$ all work. The same conclusion for $i=da$ holds if one designated padding edge is always marked and $`\sigma\le d-2`$, since this costs just one edge in the rejecting extension. Restricting a positive circuit by any of these projections uses only free wires and constants.

## Matching instances

Take a bipartite host with $n$ vertices on each side and $m$ available edges. Here the public word has $m$ bits. Use $Y$ for subgraphs with a perfect matching and $Z$ for all remaining subgraphs. The two verifier descriptions have $`L=O(m+n)`$.

* Guess a subset of available edges. Check containment in the input and exactly one chosen incident edge at every vertex. A scan maintaining whether at least one and at least two have occurred takes linear size in the incidence count.
* Guess a cover of size at most $n-1$ by bits at the vertices. Check every present edge meets it. Count the bits by a balanced binary addition tree, padding with zeros to a power of two. At height $j$ there are $`O(n/2^j)`$ additions each costing $O(j)$ binary gates and NOTs by expanding full adders. The final comparison costs $`O(\log(n+1))`$. The total is linear. A perfect matching needs at least $n$ cover vertices. Conversely, take a maximum matching leaving some left vertices free. From them follow unmatched edges forward and matching edges back. No free right vertex is reached or we could augment. Every reached right vertex is matched to a reached left vertex. Every neighbor of a reached left vertex is reached, including its mate if any. So the unreached left vertices together with the reached right vertices cover all edges and number strictly fewer than $n$.

With $`d=32`$ and, for example, $`\sigma=30`$, we obtain these lower bounds on individual positive cuts.

| Host and external input | Pattern size | Forced positive size |
|---|---|---|
| Complete bipartite, [Cavalar et al., v2, Theorem 1, pp. 1 and 6](https://arxiv.org/pdf/2507.16105v2#page=1) | $`t=\Theta(n^2)`$ | $`2^{t^{1/6-o(1)}}`$ |
| Selected degree-three hosts, using [Cslib Frontier, degreeThree_lower_bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L107) | $`t=\Theta(n)`$ | $`2^{\Omega(t)}`$ |

The first row alone decides the polynomial question. The second uses the stronger external sparse theorem separately. A circuit on the host bits plugs directly into the corresponding coordinates of an all-pairs input under the host promise. Ignoring the other pairs costs nothing. The second bound is tight in the exponent since enumerating all subsets gives all cuts with $`2^{O(t)}`$ gates.

Even **growing** unused capacity is possible. On the sparse hosts take $d=n$ for $`n\ge32`$ and $`\sigma=\lfloor n/2\rfloor`$. There are linearly many two-alternative groups with an internal conflict, so $`t=\Theta(n^3)`$ and $`\Theta(t^{1/3})`$ unused values above the minimum possible maximum. Each of $`\Theta(t^{1/3})`$ prescribed cuts costs $`2^{\Omega(t^{1/3})}`$. With the complete host take $`d=n^2`$ for large $n$ and $`\sigma=\lfloor d/2\rfloor`$. Then $`t=\Theta(n^6)`$ and the first theorem gives $`2^{t^{1/18-o(1)}}`$ with the same order of slack in $t$. These are families of patterns. There is no claim about every fraction of spare words or every individual pattern.
