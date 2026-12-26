# How many failed folds must a small control have?

**No tree decomposition here.** Take the exact K3 length and [observations](six.md#recover-six-probabilities-and-their-joint-moments-with-the-answer). An increasing control has the same count of positives at each remaining Hamming weight after either pin of each named input. At every tree word $x$ require only that its graph section $`F_x`$ respects vertex permutations. A fold identifies two nonadjacent vertices by uniting their neighborhoods at one vertex and leaving the other isolated. Count a failure if acceptance turns into rejection. There is no requirement that the **circuit** respect permutations.

**Candidate.** At a bias $`p_\ast`$ depending only on K3, with
```math
1-16/w\le p_\ast\le 1-1/(8w),\qquad
\eta=(16w)^{-jm}/(32w),
```
tree words of independent bit bias $`p_\ast`$ and total probability at least $`\eta=2^{-o(w)}`$ have all the following properties.

1. Every accepted graph needs a vertex cover of size greater than $`\lambda w`$, with $`\lambda=e^{-32}/2048`$ (here $e$ is the exponential base).
2. Some **minimal** accepted graph has at least $`2^{\lfloor\lambda w/3\rfloor}`$ different vertex labelings. Every one is a minterm of this section.
3. Either the section separates all graphs containing a $t$-clique from all $`(t-1)`$-colorable graphs for some $`\lambda w\lt t\le w-w/2048`$, or at least $`2^{\lfloor\lambda w/3\rfloor}`$ distinct labeled graphs admit a failing fold in this section. In the latter case the failures can be chosen within a **single** orbit.

For a polynomial-size positive control only the many-failure alternative is possible eventually. This also holds with $q$ NOT gates if $`w/2^q=\omega((\log w)^4)`$. Indeed any separator restricts the same physical circuit and invokes [the earlier separator bound (5)](https://github.com/amcnamara/research-complexity/blob/f3a72ccfd14f4155e91f8f0bd56ec586755d8932/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/packing.md#a-direct-separator-restriction) with the fixed constant $`\lambda`$. This uses the clique versus coloring lower bound and needs no extra matching premise.

Thus even a class permitting failures on **every** tree word is excluded at polynomial positive size if each section has only $`2^{o(w)}`$ labeled graphs admitting a failed fold. The count concerns labeled graphs. There is no exponential bound here on the number of *isomorphism types*.

## Proof

Sample an independent tree word, graph and uniformly chosen edge, using the bias above. Write $`G^-`$ and $`G^+`$ for the graph with that edge forced absent and present. By [the pin and bias argument (9)](https://github.com/amcnamara/research-complexity/blob/f3a72ccfd14f4155e91f8f0bd56ec586755d8932/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/result.md#finding-an-influential-bias) a crossing has probability at least $`2\eta`$. Briefly, the HC mean rises by at least one half between these biases, so its derivative somewhere is at least $`w/32`$. Two tree paths fixing opposite branch outputs cost at most $jm$ ones and $jm$ zeros. The sum of graph influences divided by $Q$ is exactly the crossing probability, fixed by the pins. Also $`G^+`$ has a coloring with at most $`w-w/2048`$ colors except with probability $`\exp(-\Omega(w))`$, by the missing-edge matching estimate at the same link.

**Universal vertices in the rejected graph.** Fix a set of $`s=\lfloor w/128\rfloor`$ vertices. Let $L$ count the absent edges inside it before forcing the chosen edge. Then
```math
\Pr[L\ge s/4]\le 2^{-s/4}\mathbb E[2^L]
\le 2^{-s/4}\exp(8s^2/w)=\exp(-\Omega(w)).
```
Otherwise at least half the set sees all other vertices in it. Conditional on the internal edges, each such vertex sees the entire outside independently with probability $`p_\ast^{w-s}\ge\exp(-32)`$ eventually. Except with exponentially small probability at least $`s\exp(-32)/4`$ succeed by the binomial lower tail. At most two are lost upon forcing one edge absent. So $`G^-`$ has at least $`\lambda w`$ universal vertices.

Subtract the two exceptional probabilities from $`2\eta`$, then project to tree words. For each such word keep one good crossing. If an accepted graph had a cover fitting inside the universal vertices, relabel its cover into them. All its edges would occur in $`G^-`$, contradicting rejection. This proves property 1. The accepted graph $`G^+`$ has the required coloring, which persists when reducing to any minimal winner inside it.

**Label count.** Any accepted graph with at most $`w-w/2048`$ colors gives the claimed orbit size. Remove fewer than $`\lambda w`$ vertices. A remaining edge is forced by property 1, and a remaining nonedge by the coloring. Hence there is a triple with one vertex seeing one of the other two and missing the other. Indeed a graph with no such triple is empty or complete. Greedily remove $`\lfloor\lambda w/3\rfloor`$ disjoint such triples. Exchanging the two endpoints independently on each triple gives different graphs, detectable by testing a designated pair of each triple. Apply this to the minimal winner to get property 2.

**Many failures.** Let $t$ be the smallest accepted clique size, with isolates on the remaining vertices. The complete graph wins, and property 1 bounds $t$ below. If $`t\gt w-w/2048`$, use $`G^+`$ with its coloring. Otherwise either we have the separator or some $`(t-1)`$-colorable graph wins. In either nonseparator case there is a winner with at most $`w-w/2048`$ colors and fewer than $t$ colors. Fold each color class down to one representative. Every intermediate graph admits the original coloring, and the result is contained in a rejected clique with isolates. Immediately before the first failed fold the accepted graph therefore satisfies the label count. Relabel the fold along with it.

## Why counting failures is insufficient

A size bound on a circuit does not by itself bound that orbit size. Set $`d=\lfloor Q(1-p_\ast)\rfloor`$, $`h=Q-d`$. On the original input allocation use the control
```math
[\,|Z|\ge h\,]\ \lor\ \left([\,|Z|\ge h-1\,]\land\bigwedge_{i=1}^r x_i\right).
```
Padding is ignored and every tree bit and edge is essential. The output is monotone and respects every vertex permutation on every section. Both thresholds come from one table of at most $`2Qh`$ binary gates, using the prefix recurrence that a count reaches $j$ if it already did or the last bit is one and the preceding count reached $`j-1`$. At most $`r+1`$ more binary gates suffice. The circuit is positive, with unrestricted sharing.

Whenever the tree is short of all ones, the probability of a crossing at the chosen edge is the binomial mass of $d$ missing edges among $`Q-1`$ trials. This is a mode by the ratio of consecutive probabilities, hence at least $`1/Q`$. As $`p_\ast^r=o(1)`$, even this contribution exceeds $`2\eta`$. The good-event argument applies. Moreover **every** section has a failed fold. At its exact threshold retain two edges with a common neighbor and omit the edge between the other endpoints. Fill the remaining required edges arbitrarily. Folding those endpoints loses an edge. Thus the required mass and orbit phenomenon can occur at small positive cost under vertex symmetry alone.

This control **fails the global pins**. Its first graph crossing requires at least $`h-1`$ ones, far beyond the first K3 crossing at $`\binom{k}{2}+O(jm)`$. This failure persists even with exact accounting for the ignored suffix.

## What the orbit buys in a circuit

For the [signed prices](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/projection.md#two-prices-with-and-without-semantic-certificates), each **sound** positive cube covers at most one minimal winner. Otherwise the intersection of two winners would still satisfy the cube. At each such winner the coefficients covering it sum to one. Thus the orbit lower bound applies separately to support and absolute coefficient mass after all cancellations, on each stated section and hence on the full cube. This proof needs soundness.

For a positive circuit with $b$ physical OR gates, choose one predecessor at each OR and both at each AND. Each choice gives a sound conjunction or zero. Every accepted input has a consistent choice at each shared gate by selecting a true predecessor there whenever possible. Thus there are at most $`2^b`$ different minimal winners. The orbit only forces $`b\ge\lfloor\lambda w/3\rfloor`$ by this conversion. In fact essential edges by themselves already give a stronger lower bound on total gates. Charging one physical OR per relabeling would contradict the table example.

[Boundaries.lean](Boundaries.lean) proves the injection for the orbit size given the disjoint swap tests. The construction of the triples, probability and circuit deductions are hand arguments.
