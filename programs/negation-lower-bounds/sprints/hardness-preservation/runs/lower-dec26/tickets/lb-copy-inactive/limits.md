# Two limits on what the tests alone can force

Here the implication of interest is **recovery by a wire and constant restriction**, as in [equation (18)](selection.md). We allow arbitrary wire repetitions. The following obstructions do not rule out other uses of linear size. They concern the power of the order comparisons and which tests are supplied.

## Counting the two boundaries

For a nonconstant increasing Boolean function, a positive DNF needs at least one term per minimal true word. A positive CNF needs at least one clause per maximal false word. Indeed a term has at most one minimal true word of its own, and a clause has at most one maximal false word. At a minimal true word of the function one of its terms is true there, and dually at a maximal false word one clause is false. Constants are harmless. Replacing inputs by constants and individual positive wires never increases the number of terms or clauses in the respective description.

For the [specified matching graph](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) on side $\ell$ we will use **both** counts, each at least $`2^{\Omega(\ell)}`$. They have short direct proofs on this sequence.

* Pin disjoint two-label components at every torus point with all four stay arcs available, each using a different variable. Give other labels loops. With split interiors and padding high this is the AND of $`\Theta(\ell)`$ independent two-by-two matching tests. It has two minimal choices at each point.
* Use [the rooted regional construction](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#independent-disjunctions-on-local-groups) on the whole connected unit graph, using one spanning tree. At every point put **two** independent variables in series on the turn from the outgoing to the return track, for example on the arc into the first site label and on the site arc. No other arc from the tree reaches the return track. A cycle covering the loopless root goes through one such turn, and a single available turn suffices. The answer is the OR over points of the AND of the two variables there. At every point choose exactly one of its two bits high. Each such choice over the grid is a maximal negative.

The first restriction applied independently to $T$ blocks gives a DNF requirement $`2^{\Omega(T\ell)}`$. The second gives a CNF requirement

```math
T\,2^{\Omega(\ell)}.
\qquad (20)
```

For (20) keep one block at a maximal negative, all others all high. These bounds need no assumption about preprocessing a single factor. In particular the CNF count is at least $`h^{1+\epsilon}`$ for some fixed $`\epsilon\gt0`$ whenever $`T=\Theta_\delta(h/b)`$ and $`\ell=\Theta(b)`$.

## Fixing the discarded inputs high

Suppose there are at most $`2^{o(h)}`$ joint choices of ordinary words and accepting discarded fills per retained set and path system. This includes any one-word rule with the discarded inputs fixed high. There are at most $`2^t`$ retained sets. For any such set there are at most $`2^{O(mJ)}`$ systems, by [listing starts, lengths and directions](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sparse.md). For each realization there are only $`2^m`$ choices of minimal positive endpoints. All these exponents are $`o(h)`$.

Take the upward closure of precisely the required minimal positives. This increasing answer accepts every prescribed positive and rejects every prescribed negative, since the logical product already does. Its DNF has $`2^{o(h)}`$ terms. No wire restriction can therefore recover the full product in (18). This DNF may cost much more than linear size, and its guarantee on positives is confined to the tests. It identifies a specific need for many positive inputs in such a recovery. Arbitrary accepting discarded inputs or a large number of ordinary words can meet this need.

## Too few local negative words

Allow **all** accepting discarded fills, and even require acceptance on **every** logical yes input. For each copy $i$ collect the distinct ordinary words it ever receives as a retained copy and the endpoint pairs to be tested low on them. Let $`a_i`$ be the number of distinct ordinary words. Use the positive CNF with one clause per such local choice of word $u$ and pair $v,w$,

```math
z_v\lor z_w\lor\bigvee_{j:u_j=0} x_{ij}.
\qquad (21)
```

Here $j$ ranges only over the ordinary slots of $i$. This clause is false precisely below the local negative with the indicated pair low, every other site high, and controls $u$. That local word really rejects. Indeed every other retained copy accepts with all sites high as seen by using all endpoints high simultaneously. Lowering the specified pair must therefore fail in this very copy. The argument uses a realization on the full site cube.

Thus (21) accepts every simultaneous logical yes input. It rejects every specified negative even if the other copies rise arbitrarily. It gives exact output throughout each tested cube with any accepting fills. This works for **any** given selection of words, including selections correlated across copies. It can feed one edge of the fixed physical matching as in [the network](network.md#where-the-physical-matching-is-tested), and obeys [the cut charge (10)](separation.md) on the covered families.

There are at most $`n^2\sum_i a_i`$ clauses of length at most $`3b`$. In particular if each $`a_i\le2^{o(b)}`$ uniformly, the number of gates is $`h^{1+o(1)}`$. This is a single simultaneous counterexample to **recovery** by (20), even when the restriction can scatter the variables of a single factor over all copies. The size estimate does not give $`O_\delta(h)`$. Conversely a selection forcing (18) for every increasing answer must have $`n^2\sum_i a_i\ge T2^{\Omega(b')}`$. Merely offering many names of paths that all lead to the same few ordinary words cannot suffice.
