# Paying for identification and legal outputs

All logs are binary. There are two independent issues in the upper bound. A column owner can identify a promised neighbor with little more communication than the logarithm of its list size. Each resulting transcript can contain columns needing different clause labels, which must also be routed to actual sinks.

## A deterministic bound for a public list family

Let each side have at most $`M=2^m`$ inputs, $`m\ge2`$, and let $d$ be the maximum number of promised rows in any column. Suppose $q$ fixed answer labels suffice to answer every promised pair, with $`q\ge1`$. Put

```math
J=\max(1,\lceil d/m\rceil),\quad H=4m,\quad R=64m^2 .
```

There is a binary **tree** with at most $`2JHRq-1`$ physical nodes. The same cost upper bounds the minimum DAG size.

Assign each row independently to a uniform bin in $`[J]`$. Each column-bin intersection has expected size at most $m$. Its chance of at least $8m$ neighbors is at most $`(e/8)^{8m}`$ by the binomial upper tail. There are at most $`M^2`$ such tests. Fix a partition passing them all.

Independently choose $H$ uniform random maps from rows to $R$ colors. For each of these lists a single map has collision probability at most $`\binom{8m}{2}/R\lt1/2`$. Thus with positive probability every list has an injective map among the $H$ choices, since $`M^2 2^{-H}\lt1`$. Fix the maps publicly. This is ordinary perfect hashing of finite lists. See [Orlitsky, Theorem 4](https://doi.org/10.1109/18.57210) as stated in [Round Elimination in Exact Communication Complexity, Theorem 1.4](https://arxiv.org/pdf/1812.09290#page=4). Binning first uses the number of actual lists.

1. Alice specifies the bin of her row.
2. Bob specifies the first map injective on his promised neighbors in that bin.
3. Alice specifies her color under this map.
4. Bob now knows the unique neighboring row of that color if it exists. He selects a valid label from the list of $q$ for this pair. When there is no such neighbor he uses a default label.

The protocol is deterministic once the public sets and maps are fixed. At each transcript the next message splits **one side only**, including Bob's final message. Implement any split into $v$ possible values by a binary tree with at most $`v-1`$ internal vertices and $v$ leaves, bypassing singletons. The final number of leaves is at most $JHRq$, which proves the physical cost. The communication depth can be bounded by the sum of the four ceiling logarithms. No charge for a lookup is implicit in the graph model. Specifying an occurrence at a leaf is necessary even when the column determines the answer outright. If one allows empty transcripts, their labels are unconstrained.

Thus a maximum degree $d$ costs at most $`O((d+m)m^2 q)`$ vertices. The same protocol works after arbitrary erasures, retaining the original neighbor lists if desired. Without a promise one can simply split by row and then by Bob's choice of valid answer, with at most $`2Mq-1`$ vertices.

For a Boolean CNF of arity at most $h$ one can always take $`q\le(2n+1)^h`$ by choosing one representative of each distinct non-tautological clause, padding the literal list in this count. Repeated legal occurrences are allowed in the lower bound. Restricting which occurrences are used for an upper bound is harmless. This elementary estimate already suffices for additive $`O_h(\log n)`$ precision in the ticket.

## A shorter universal list on random samples

On the two samples of [the sampling theorem](sampling.md), even the loss of $`O_h(\log n)`$ can be reduced. With high probability, simultaneously for **all** unsatisfiable CNFs of fixed arity at most $h$, a sublist of

```math
q\le (2ht)^h(1+2(\ell-1)^2),\qquad
t=16\cdot3^h m,\qquad
\ell=\lceil 4\cdot3^h h\log(2n+1)\rceil \qquad (1)
```

actual occurrences suffices on the entire sampled product. At $`m=\lceil(\log n)^3\rceil`$ this is polynomial in $m$ for fixed $h$. The sublist can depend on the formula and the samples. The samples do not depend on the formula.

Consider any $t$ consistent nonempty conjunctions of at most $h$ signed bit conditions apiece, on pairwise disjoint sets of variables. In this paragraph call a pair bad if none of these terms holds on the decoded word. Conditional on **any fixed row**, a random balanced column has independent selected bits at distinct variables. Conditional on **any fixed balanced column**, a random row has the same property. Each sign has probability at least $`1/3`$, also for odd $m$. Thus the bad probability in either case is at most $`\exp(-t/3^h)`$.

Consider the bipartite graph of bad pairs on the two lists of sampled positions, prior to excluding repeated inputs. For specified positions making a matching of $`\ell`$ edges, the bad events are independent. For a star with $`\ell`$ edges they are independent conditional on its center, with the same probability bound. Over all term choices and both star orientations the probability of any such witness is at most

```math
3(2n+1)^{ht} M^{2\ell} \exp(-\ell t/3^h)
\le 3\exp(-\ell t/(2\cdot3^h)).
```

With neither witness present a maximal matching has at most $`\ell-1`$ edges. Its endpoints cover every bad edge and each has degree at most $`\ell-1`$. Hence there are at most $`2(\ell-1)^2`$ bad pairs **in total** for each such family. This use of stars and matchings avoids treating the $`M^2`$ decoded words as independent. When the requested term family does not exist the assertion holds vacuously.

Now represent every clause occurrence by its falsifying conjunction. Drop impossible terms. The union covers the whole cube. Recursively select a sublist of the original terms as follows, with every recursive call maintaining the common conditions removed on its path.

* If a residual term is empty, keep its one original occurrence. For an empty family keep none.
* With $t$ residual terms on pairwise disjoint supports, keep the corresponding $t$ original occurrences. The points where the original union is missed in this call are among the bad pairs above.
* Otherwise choose a maximal family on disjoint supports. Its variables form a hitting set of size at most $ht$. Branch on every signed literal on this set that appears in a residual term. In each branch take the terms containing that literal, remove it and recurse. Keep the union of the returned original labels.

The last step has at most $2ht$ branches and reduces the maximum remaining length by one. A previously true term has a branch containing it, with the removed literal true. Any selected residual witness in that branch therefore lifts to a true original term along that path. The only misses are in the bad sets of the disjoint-support calls. The recursion has at most $`(2ht)^h`$ leaves and selects at most that many occurrences, by induction on the remaining length with the $t$-term case occurring only at positive length. Add one valid original label per remaining missed pair. This proves (1). The recursion chooses a public list and is not itself used as a graph.

For background compare [Gopalan, Meka and Reingold, Theorem 1.1](https://arxiv.org/pdf/1205.3534#page=2) on DNF sparsification and [their preliminary unate case in Theorem 2.1](https://arxiv.org/pdf/1205.3534#page=6). Here the test must work on a sampled grid, keep the original occurrence labels and cover all remaining exceptions exactly. The list proof uses the elementary disjoint-support recursion and the finite bad-pair estimates above.

## A simpler bound on the specified regular family

At the same lengths, in the fixed $`R(n)`$ there are $`4n/3`$ triples with four uses per variable. Each greedy choice removes at most ten triples including itself, so at least $`2n/15`$ disjoint triples can be chosen. Fix $`t=16\cdot 27m`$ of these in advance once $n$ is large. A single pair misses all their falsifying patterns with probability at most $`\exp(-t/27)`$. The union bound over all $`M^2`$ pairs tends to zero. Thus for this fixed family $`q=O(m)`$ suffices. This yields an upper price of $`O((d+m)m^3)`$ even for a tree. Use (1) when uniformity in the formula is wanted.

The short list and neighbor maps serve different purposes. The maps only decode the row subject to the promise. On a nonneighbor Bob can select a wrong row or no row. Consequently this construction does not imply that its sink labels work off the promise.
