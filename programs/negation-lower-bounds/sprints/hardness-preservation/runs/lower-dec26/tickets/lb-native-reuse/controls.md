# Programming many choices while preserving a counting game

This is a structural device for the [common rank](rank.md). Its purpose is to change which stored bits are examined by a clique without revealing that choice to a specified class of invariants. No claim of indistinguishability by all small positive circuits is made.

Use the following graph comparison with $k$ pairs of pebbles. At each round remove one pair if in use. The second player supplies a bijection of the vertex sets respecting the retained pairs. The first player names a vertex on either side and the pair is placed according to that bijection or its inverse. The second player must maintain equality and adjacency on the pebbled vertices indefinitely. Call two graphs equivalent for $k$ pebbles if this is possible starting empty. Our argument uses the game directly.

## The device

Let $n$ be sufficiently large. We add $`2n`$ independent parts with at most $`512n`$ vertices in total. A full transversal means a clique taking one vertex per part. The construction has at least $n$ Boolean controls with a prescribed value vector $p$. Any external vertex can require any subset of these controls to take specified values. Keep all other edges of the external graph fixed.

1. An external clique extends to a full transversal in these parts exactly if every one of its requirements holds at $p$.
2. For **any two** value vectors, the resulting graphs are equivalent for $`\lfloor n/8000\rfloor`$ pebbles. The bijections fix all external vertices and respect the identity of each part. There is no restriction on the number of external vertices or requirements.

This is a version of the sparse parity construction for counting games. Compare [Atserias and Dawar, Lemma 5 in the linked version](https://www.cs.upc.edu/~atserias/papers/definable-inapproximability/definable-inapproximability.pdf#page=12). Here we need many individually addressable controls **in the same graph**. We give the proof including its interface to external vertices.

## The rows and their parity

Work over the two-element field. Choose $`2n`$ rows, each the indicator of an eight-element subset of $n$ positions. Require every $s$ rows for $`1\le s\le L=\lfloor n/1000\rfloor`$ to meet more than $`5s`$ distinct positions. Independent uniform subsets suffice with positive probability. The union bound for failure at $s$ is at most
```math
\binom{2n}s\binom n{5s}(5s/n)^{8s}
\le \big[2\mathrm e^6\,5^3(s/n)^2\big]^s .
```
The base is below $`1/8`$ and the geometric sum is below one. Among more than $`5s`$ occupied positions with $`8s`$ incidences, more than $`2s`$ occur exactly once. In particular if $`a(T)`$ denotes the sum of rows indexed by a nonempty $T$ of size at most $L$, then
```math
|\mathop{\mathrm{supp}} a(T)|\gt2|T| . \qquad (26)
```

Select a maximal independent subset of rows as a basis of their span. There are at least $n$ remaining rows. Make one part for every row. Options in a basis part are all even assignments on that row's eight positions, and options in every remaining part are all assignments on its eight positions. Join options of different parts exactly when they agree on common positions. In a remaining part $j$ call the parity of its option plus $`p_j`$ its displayed bit, with addition modulo two. Join an external vertex to the options meeting its requirement for this bit, or to the full part when there is no such requirement. Basis parts see all external vertices.

A full transversal specifies a consistent global assignment on the occupied positions. All basis parities vanish, so every row parity vanishes. All displayed bits in it equal the prescription. Conversely the all-zero assignments give a transversal for any satisfied external requirements. This proves 1.

## A local extension proof for the bijections

For two prescriptions let $`h_j`$ be their difference in part $j$, with zero on basis parts. Write $`h(T)=\sum_{j\in T}h_j`$ in the same field. On any current pebbled rows put $U$ equal to the union of their positions. Maintain a shift $`s_U`$ on these positions. Matched options differ by that shift on their respective rows. Require
```math
s_U\cdot a(T)=h(T)
\quad\text{if } |T|\le L,\quad \mathop{\mathrm{supp}}a(T)\subseteq U . \qquad (27)
```
This is true on the empty set by (26). It persists under restriction after a pair is removed.

For any **candidate** next row let $`U'`$ include its positions as well. Then $`|U'|\le8\lfloor n/8000\rfloor\le L`$. Consider the row sets in (27) for $`U'`$. Each has size at most $`|U'|/2`$ by (26), so their pairwise symmetric differences have size at most $L$ and again qualify. These sets form a vector space. Their row sums are injective on this space, also by (26). Thus assigning value $`h(T)`$ to $`a(T)`$ defines a linear functional on the image. On the intersection with vectors supported on $U$ this agrees with the old shift by (27). Extend the two consistent linear functionals to all vectors supported on $`U'`$, by extending a basis of their sum. The new functional is dot product with a shift on $`U'`$ extending the old one.

Use such an extension **separately for every candidate row** before the vertex is named. On its part the bijection adds the shift restricted to that row. The singleton instance of (27) preserves even parity where required and preserves every displayed bit elsewhere. Use identity off the parts. These maps together are a bijection respecting earlier pebbles. For the part actually chosen, use its extension in the next round. Its shift agrees with the old one on all shared positions. Thus it preserves all required adjacencies, nonadjacencies and equalities with retained vertices, in either direction of play. No agreement between two unchosen extensions is needed. This proves 2.
