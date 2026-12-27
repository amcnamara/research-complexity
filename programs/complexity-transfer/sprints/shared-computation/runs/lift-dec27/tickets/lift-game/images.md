# Uniform seeds and distinct images

**Source restriction from SYNTH** (lift-dec27, lift-synth, communicated through the supervisor). Cavalar, de Rezende, Gray and Santhanam, [CCC 2026, Definition 2.3 and Theorem 2.4, pp. 40:10–11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/LIPIcs.CCC.2026.40/LIPIcs.CCC.2026.40.pdf#page=10), [published 23 July 2026](https://doi.org/10.4230/LIPIcs.CCC.2026.40), use exactly the [singleton images](separator.md) at common clause width. We use their **support description** only. [Theorem 2.4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/LIPIcs.CCC.2026.40/LIPIcs.CCC.2026.40.pdf#page=11) also asks for a circuit driven by a uniform finite binary seed, balanced between the two signs and uniform over the distinct words of each sign. Uniform tables give a pushforward in which a word's probability depends on the size of its preimage.

If the negative image has $L$ distinct words, each must have unconditional probability $`1/(2L)`$ under that simultaneous requirement, since the two images are disjoint. With a seed of $r$ fair bits this forces $`2L\mid 2^r`$. The following examples violate this divisibility condition. This comparison makes no claim about other sampling models, support-only implications or the paper's downstream results.

## SYNTH example and replay

Take all four signed clauses on $`(u,v)`$ and add $`r\lor s`$ on two fresh variables. For each address pair the unique zero among the first four clause bits gives the two selected values. These groups therefore recover both full tables. For the last clause its zero set is a product of two zero-address sets. The nonempty products determine both sets. The zero set is empty whenever at least one table has no zero. Thus

```math
L=4^m\big(1+(2^m-1)^2\big).
```

The bracket is two modulo four and exceeds two for $`m\ge2`$. Hence an odd factor greater than one persists even at arbitrarily large powers of two for $m$. The empty zero set has $`2^{m+1}-1`$ preimages and all nonempty products have one each, for fixed first two tables.

## The same check on the parity separator

The following additional argument is for the **clause** words, before collapsing a group by AND. Fix a table on a connected simple graph with odd total charge and at least two vertices. Let $Z$ consist of the vertices where every incident tuple gives the prescribed parity. This set is visible from the word, since a vertex is outside $Z$ precisely when one of its clause bits is zero. The exact number of tables giving the same word is

```math
2^{|E(G[Z])|-|Z|+\kappa(G[Z])},
```

where $`\kappa`$ counts connected components including isolated vertices, with value zero on the empty graph.

**Proof.** At a vertex outside $Z$, take one zero port. Its wrong pattern gives all incident bits at that tuple. Changing one incident address at a time, the parity is still visible at the new tuple from the presence or absence of a zero. It changes exactly when that bit changes. This recovers the entire table on every incident edge.

At a vertex in $Z$ every incident table is constant, since varying one address cannot change the parity. Edges reaching the complement of $Z$ have already been recovered. The remaining choices are constant bits on the induced edges satisfying a consistent system of vertex parities. Differences are exactly the even subgraphs of $`G[Z]`$. Choose any spanning forest. Bits on nonforest edges are free and the remaining bits are determined by leaf elimination, giving the displayed count. Conversely such changes preserve all clause bits, since all local tuples at each vertex in $Z$ remain satisfied.

* On $`K_4`$ there are 16 three-literal clauses, four per vertex. Two or fewer vertices in $Z$ give no freedom. All four cannot be in $Z$ by odd charge. If $`|Z|=3`$, all tables are constant and the remaining vertex is the sole defect. Choose this vertex in four ways and its wrong pattern in four ways. The three residual equations on the triangle have even total right side because the fixed pattern has wrong parity and the original charge is odd. Thus each choice gives one image with two preimages. There are exactly 16 doubletons. The negative image size is $`2^{6m}-16`$, with an odd factor greater than one for $`m\ge2`$.
* On any such connected graph with a cycle omitting a vertex, choose an omitted vertex as sole defect. Constant tables realizing it exist by the spanning tree parity argument, since toggling its charge makes the sum even. Flipping around the cycle gives a collision. Conversely all tables nonconstant on every edge give singleton preimages. For $n$ edges and $`2^m\gt4n`$ the fraction of these tables exceeds one half by a union bound. The number of negative images then lies strictly between $`2^{nm-1}`$ and $`2^{nm}`$. This includes cubic-log range on all sufficiently large bounded-degree edge expanders. Without a proper cycle a connected graph is a tree or a spanning cycle without chords. Neither gives such an expanding family. A tree has a centroid with an incident component of size between $`(h-1)/\Delta`$ and $h/2$ for $h$ vertices and maximum degree $\Delta$, separated by one edge. A cycle has a half-size interval separated by two edges.

[images.py](images.py) enumerates the column words directly, packing the positions of all zero ports. The second example uses a fixed odd charge at one vertex. The analytic argument works for every odd total charge.

| Instance | Addresses | Distinct negatives | Multiplicity and number of images |
|---|---:|---:|---|
| SYNTH example | 2 | 160 | 1 on 144, 7 on 16 |
| SYNTH example | 3 | 3,200 | 1 on 3,136, 15 on 64 |
| $`K_4`$ | 2 | 4,080 | 1 on 4,064, 2 on 16 |
| $`K_4`$ | 3 | 262,128 | 1 on 262,112, 2 on 16 |

The first example is credited to SYNTH. The parity preimage count is a hand deduction with priority open. The directed coordinate and residual graph proofs require correctness on every pair and use no distribution over image words.
