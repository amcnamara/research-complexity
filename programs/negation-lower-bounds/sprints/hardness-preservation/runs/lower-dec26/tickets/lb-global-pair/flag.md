# Preserving one physical edge per variable

**GLOBAL · candidate.** At polynomial prices the short-pair question for native HALF-CLIQUE is equivalent to the question for **all** ordered graph pairs with no containment. The conversion preserves the edge surplus exactly and uses only a wire substitution. Even the case of equal weights includes distinguishing any two nonisomorphic graphs given separate advice for each pair.

## The two problems

For simple graphs on $n$ vertices write $`m=\binom n2`$. Fix $A,B$ with $`|B|-|A|=d\ge0`$, where bars count edges. Assume no relabelling of $A$ is a subgraph of $B$. Require one binary AND and OR circuit with free inputs, wires, constants and fan-out, accepting **every** relabelling of $A$ and rejecting **every** relabelling of $B$. Arbitrary depth and sharing are allowed. The circuit can depend on the pair. We count each gate once and make no demand elsewhere. Call this the general pair problem.

The native problem restricts to pairs on $v$ vertices with $`N=\binom v2`$ where $A$ contains a clique of size $`\lceil v/2\rceil`$ and $B$ does not. Such pairs have no containment. The converse reduction below applies to any general pair and has $`m\le N=O(m^4)`$. Consequently for each fixed $`C\ge0`$ the polynomial upper bound for the native problem with $`d\le C\log_2 N`$ implies one for the general problem with $`d\le C\log_2 m`$. The reverse implication is immediate. The same comparison works at each fixed surplus.

## Construction

Assume $`n\ge3`$. Hardwire $A$. For an input graph $X$ on the target labels, form a multipartite graph. Each unordered target pair $e$ contributes **three independent parts**. A part may contribute at most one vertex to a clique.

1. For each injection $`p:e\to[n]`$ give the first part one vertex. Its meaning is a choice of source labels.
2. The second part has two vertices labelled zero and one.
3. The third is a singleton.

Begin with all edges between different parts and apply only these rules.

* For two first parts, keep the edge precisely when their injections agree on the shared endpoints.
* Between the first and second parts for $e$, keep an edge precisely when the chosen bit equals the adjacency of the pair $p(e)$ in $A$.
* Between the one vertex of the second part and the singleton for $e$, use the input bit $`X_e`$. The edge from the zero vertex to that singleton is always present.

There are precisely $m$ variable edges, each a different input. Let $W$ be the number of vertices so far. Add $u$ universal vertices, all mutually adjacent, using either $`b=0`$ or $`b=1`$.

```math
W=m(n(n-1)+3),\qquad u=W-6m+b,\qquad
v=W+u=2(W-3m)+b,\qquad \lceil v/2\rceil=u+3m. \qquad (1)
```

The number added is nonnegative. Every clique reaching the threshold uses **all** universal vertices and one vertex of each part. The first-part choices define a single map on target vertices because of agreement on overlaps. Every pair is mapped injectively by its own part, so the map is a permutation. The remaining parts force $`X_e=1`$ for every target pair mapped to an edge of $A$. Conversely a permutation meeting these implications specifies a clique by the same choices. Thus the resulting graph $`G_A(X)`$ obeys

```math
\mathrm{HC}(G_A(X))=1\quad\Longleftrightarrow\quad
\text{a relabelling of }A\text{ is contained in }X. \qquad (2)
```

Relabelling the target vertices by $`\pi`$ relabels the parts by $`e\mapsto\pi e`$, transporting each injection to $`p\circ\pi^{-1}`$ on the new domain. This preserves all constant edges and nonedges and transports each variable edge exactly. Thus the two full input orbits land within the two native orbits of $`G_A(A)`$ and $`G_A(B)`$, of opposite HC answers by (2). If the fixed edges number $H$, the two weights are $`H+|A|`$ and $`H+|B|`$. Composing any separator for those **full** native orbits with the wires gives the required general separator at the very same gate price. The image need not exhaust a native orbit.

## Equal weights

Consider the following ordinary statement. There is a common polynomial bounding the size of a Boolean circuit with AND, OR and NOT for each ordered pair of nonisomorphic graphs of the same order, accepting every labelling of the first and rejecting every labelling of the second. Each circuit may depend on **both graphs**. If weights differ, comparison with the known weight suffices.

This statement is equivalent to polynomial positive separation for all equal-weight native pairs. The forward direction uses the [Berkowitz slice simulation, as given by Karakostas et al., pp. 5–6](https://pages.cs.wisc.edu/~dieter/Papers/r-monotone.pdf#page=5). On weight $t$ a bit is absent exactly when the other bits have sum at least $t$. Unary prefix counters supply all complement wires in $`O(N^3)`$ gates. Propagate both signs through an ordinary circuit at at most twice its binary size by De Morgan's laws. For the reverse implication use (1)–(2) on any two nonisomorphic graphs of equal weight. For those graphs containment would imply equality after relabelling.

A polynomial bound for ordinary graph isomorphism would suffice for the ordinary statement by hardwiring the first graph. The result gives no implication back to one common isomorphism circuit accepting arbitrary input pairs. In particular a different computation may be supplied for every alternative to the first graph.

## Prior and checks

Compare [the isomorphic-priors reduction on pp. 11–12](https://arxiv.org/pdf/2609.37979v1#page=12) and [the earlier partial association graph](https://github.com/amcnamara/research-complexity/blob/d68c9ac7a5ce0ba8d709dccd7eebb2311368992a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-redesign/lift.md#why-native-half-clique-supplies-its-own-representative-map). The isomorphic-priors model charges preprocessing and allows a different response on inputs outside the supplied priors. Ordinary association graphs can use both signs and many occurrences of an input. The separate singleton and two-choice part in (1) make the only input dependence a single physical edge per bit, preserving both input orbits and the additive surplus. Priority is open.

[Flag.lean](Flag.lean) checks assembly of the permutation from pair choices and the flag implication. From this directory use

```sh
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && ~/.elan/bin/lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Flag.lean")
python3 -B flag.py
```

Both declarations passed under Lean 4.19.0 with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [The finite replay](flag.py) finds exactly six consistent triples at order three. It checks both padding parities, input occurrences and 6,168,528 wire comparisons under target permutations for all templates at orders three and four. The full graph construction, price and equivalence are hand arguments.
