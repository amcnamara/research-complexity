# Simultaneous paths from local alternating exchanges

**For COPY.** The [two-use path conclusion](https://github.com/amcnamara/research-complexity/blob/584f547783706db2141969d698f31d7ae7752ced/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/rank.md) has a local proof using integral prices from alternating cycles and a count of corrections along a fixed forest. It tolerates a fraction of unavailable words and exponentially few of the possible price tests. It needs no circulation lifting or perturbation of the matching polytope. [One pair of complementary witnesses can fail](lanes.md).

The merger step and the initial narrowing overlap with COPY's published proof. I use [COPY's thinning](https://github.com/amcnamara/research-complexity/blob/584f547783706db2141969d698f31d7ae7752ced/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/thinning.md) for the original full test. The distinction below is how one proves that many components still carry the right endpoints, and how little uniform coverage the proof needs.

## Local statement

Take a finite bipartite graph. High pins are available, low pins absent. In each of $`m\ge1`$ groups give two names, numbered zero and one. Each name has a list of at most $a$ marked edges, $a=1$ or $2$, with no edge on two lists. All remaining available edges are pins. Lists need not be matchings. The price of a matching for a bit vector $w$ is the number of its marked edges in groups with $w_i=1$, charging each use, and charging no pins.

Set $`\epsilon=2^{-16}`$ and assume the following.

1. At least $`(3/4)2^m`$ words $`x\in\{0,1\}^m`$ have a perfect matching using only the choices $x_i$ among marked edges, with at least $`am-\epsilon m`$ marked edges. Call such a word good and fix one such witness for it.
2. For at least $`2^{15m/16}`$ different vectors $w$, every perfect matching in the available graph, including a mixed one, has price at least $`a\sum_i w_i-\epsilon m`$.

Then for **more than $m/16$ distinct groups** there are pairwise vertex-disjoint pin paths joining an endpoint of one name to an endpoint of the other. A path may have length zero. The pins can be taken in the union of at most 513 fixed witnesses. In a physical graph of maximum degree three, extending to left anchors gives congestion at most four. Only the short endpoint extensions may use additional marked edges.

In the second case of [the dichotomy](https://github.com/amcnamara/research-complexity/blob/584f547783706db2141969d698f31d7ae7752ced/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/thinning.md#narrowing-the-choices-without-separating-duplicates) take $a=2$. Every word has a witness using one or two occurrences per group, with fewer than $`\epsilon m`$ single uses. Every matching meets every group, and in fewer than $`\epsilon m`$ groups uses only one edge, even counting both choices if mixed. Thus **all** word and price tests pass. The first case after clean shattering has $a=1$ on the remaining pairs with all other available edges treated as pins. Both cases permit mandatory simultaneous double uses in the original graph. The extra robustness in this note applies specifically to the local step after the two lists per group have been chosen.

## Merging by exchanges with different words

Orient physical edges from left to right. For a vertex set $U$ define the signed count of an edge as its number of left endpoints in $U$ minus its number of right endpoints there. Write $`s_{i,b}(U)`$ for the sum on the entire list for name $b$ of group $i$. Write $d(U)$ for the number of left vertices minus the number of right vertices in $U$.

Select one good witness first and include all vertices, even isolated ones. Maintain the components of the union of the **pin edges** of the selected witnesses. Call all endpoints of listed edges terminals, with at most $8m$ distinct ones. On each current component $U$, the signed count of the actual marked edges in each selected witness equals $d(U)$ since its pins are internal. A component without terminals has $d(U)=0$.

A row $U$ is bad if $`s_{i,0}(U)\ne s_{i,1}(U)`$ for some $i$. If there are $B\gt m/4$ bad rows, choose a uniform binary word. On any bad row the ideal sum

```math
\sum_i s_{i,x_i}(U)
\qquad (1)
```

differs from $d(U)$ with probability at least half by exposing the other bits first. At most one quarter of words are unavailable. Hence some good word disagrees on at least $B/4$ rows. Its actual marked set omits at most $`\epsilon m`$ listed occurrences, changing at most $`2\epsilon m`$ rows. Short lists can only decrease the number of actual omissions from the listed edges.

Add its pin edges. On each new component the old discrepancies of the actual signed counts from $d$ sum to zero. Thus every touched row with a nonzero discrepancy merges with another such row. They are all terminal components. The count of terminal components falls by at least

```math
(B/4-2\epsilon m)/2 \gt m/64.
```

Starting with at most $8m$, we need at most 512 additions. This is [COPY's merging argument](https://github.com/amcnamara/research-complexity/blob/584f547783706db2141969d698f31d7ae7752ced/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/rank.md#a-small-list-of-pure-matchings) with integer rows and missing words allowed. Fix the resulting graph of pins and the original good word $`x^*`$ for the rest of the proof.

## Local prices from alternating cycles

For any passing price vector $w$, assign cost $c$ to each edge as specified above. There are integer vertex labels $p$ such that

```math
p(u)-p(v)\le c(uv)\quad(u\text{ left},\ v\text{ right})
\qquad (2)
```

with equality on some minimum-price perfect matching. This is assignment duality, compare [Kuhn, Theorems 5–7 and the dual statement](https://web.eecs.umich.edu/~pettie/matching/Kuhn-hungarian-assignment.pdf#page=5). Here is the short alternating-cycle proof for the actual pins.

Fix a minimum-price matching. If $v$ is paired with $z$, each edge $uv$ gives an arc $`z\to u`$ on left vertices of length $`c(uv)-c(zv)`$. A negative simple cycle would replace the matched edges around it, lowering the price. Hence no negative cycle exists. Minimum path lengths from a new source with zero arcs to all left vertices are finite integers. Use them as the left labels and put $`p(v)=p(z)-c(zv)`$. The path inequalities give (2). No restriction on absent edges or on edge sharing outside the matching was used.

The sum of the left labels minus the right labels is the minimum cost, independent of which matching one uses to sum differences. Thus in **each** selected witness the sum of slacks in (2) is at most $`\epsilon m`$. Indeed it pays at most $`a\sum_i w_i`$ and the minimum pays at least that minus $`\epsilon m`$. Positive slack costs at least one. The labels therefore agree across every selected pin edge with at most $`513\epsilon m`$ exceptions in the whole union.

## Encoding a binary price vector

Let $r$ count the components where the row $`(s_{i,x_i^*}(U))_{i=1}^m`$ is nonzero. This is a count of rows, without a linear independence requirement. I claim $r\gt m/2$.

For each terminal component choose a tree spanning its terminals using only its pins. Root it at a terminal, prune nonterminal leaves, and suppress nonterminal degree-two vertices. A tree with $t$ terminals gives at most $2t$ segments, since each remaining nonterminal branches. A single terminal needs no segment. Altogether there are at most $16m$ segments. All these choices precede the prices.

For a fixed $w$, tabulate the following residues modulo three.

* Keep the root label on each of the $r$ nonzero rows.
* On each oriented tree segment keep the child label minus the parent label. At most $`513\epsilon m`$ entries can be nonzero, since a nonzero jump needs a slack pin in its own segment.
* For each group $i$ keep the correction from the sum of label differences on its full $`x_i^*`$ list to $aw_i$. This vanishes unless fewer than $a$ marked edges were used there in the first witness or a used edge has slack. The first exception affects at most $`\epsilon m`$ groups and the second at most $`\epsilon m`$.

To recover a list sum, replace each terminal label by its root plus the segment jumps down to it. A root appears with coefficient $`s_{i,x_i^*}(U)`$ and therefore is unnecessary on a zero row. Adding the correction recovers $aw_i$ modulo three, which specifies $w_i$ because $a=1$ or $2$. This works also if an endpoint participates in several lists and if the two edges of a list have opposite signed contributions at a component.

There are $r$ unrestricted ternary entries and, padding by zeros, $17m$ entries with at most $`q=\lfloor515\epsilon m\rfloor\le m/120`$ nonzeros. Their number of codes is at most

```math
3^r\sum_{j=0}^q\binom{17m}j2^j
\ \le\ 3^r\,4096^q(1+1/2048)^{17m}.
\qquad (3)
```

For the inequality weight each zero in the sparse part by 4096, each nonzero by one, then divide the total weight by $`4096^{17m-q}`$. If $`r\le m/2`$ the base-two logarithm of the right side is at most

```math
m(4/5+12/120+34/2048)\lt 15m/16
```

using $`3^5\lt2^8`$ and $`(1+1/2048)^{2048}\lt4`$. This contradicts the number of passing price vectors. In particular the size of the physical graph never occurs in the overhead of (3). Counting the actual exceptional pin identities on a very large graph would not suffice.

## Reading the joins

More than $m/4$ nonzero rows are not bad. At each such component choose an index $i$ with a nonzero signed count. It has the same nonzero value for both names, so each name has an endpoint in this component. Each index can account for at most four components because the original chosen list has at most four endpoints. Keeping one component per chosen index gives more than $m/16$ disjoint pin paths.

If a chosen endpoint is on the right, append its actual marked edge to its left anchor. These extensions use distinct marked edges. Every vertex lies on at most one old path and is incident to at most three appended edges. Erasing loops gives the required simple paths and proves the congestion claim. No conclusion about exchanging arbitrary endpoint pairs inside one common matching is required.

## Even a sparse family of good words

A variant permits just $`2^{63m/64}`$ good words, assuming $`\epsilon=2^{-24}`$ in both word and price hypotheses. Keep the same count of passing price vectors. Only the merger estimate changes.

When $B\gt m/4$, suppose at most $`s=\lfloor m/2048\rfloor`$ rows disagree in (1). Fix a set of at most $s$ exceptions among the at most $8m$ terminal components. The remaining affine equations in the bits have rank at least $`(B-s)/8`$ over the reals. Each column of differences is supported on at most eight rows, and any column basis must cover every remaining bad row. Fixing the nonpivot bits leaves at most one solution on the pivots. Thus the number of such words is at most

```math
2^{m-(B-s)/8}\sum_{j=0}^s\binom{8m}j
\le 2^{m-(B-s)/8+14s}(1+2^{-14})^{8m}
\lt 2^{63m/64}.
```

The last inequality follows from $`(1+2^{-14})^{16384}\lt4`$. Some good word therefore disagrees on more than $m/2048$ rows, forcing a decrease greater than $m/8192$. There are at most 65,537 selected witnesses, and $`65539\epsilon m\le m/120`$ still suffices for the code. These are local sufficient conditions. They need not follow from arbitrary distributional approximations to a logical AND.

## A strict example and verification

In [the two-lane graph](lanes.md) at $m=16$ replace the high transition $`v_{1,0}\to u_{2,0}`$ by $`v_{1,0}\to w_{2,0}`$. The maximum degree stays three. Every nonloop cycle still needs a name at every group. It bypasses the first occurrence at group two exactly for initial word $00$. There is still one witness per word. The good words for $a=2$ are precisely the other three quarters. This instance fails the uniform near-double assumption since even one single use exceeds $`\epsilon m`$. Exactly the prices with $w_2=0$ pass, giving $2^{15}$ prices. Thus the first version applies directly even with some forced single uses.

[exchange.py](exchange.py) checks all 65,536 witnesses and price vectors separately. For a price vector it verifies explicit integral labels whose bound is attained by a word beginning $00$. On the 32,768 passing prices it decodes the original bits using 17 nonzero rows from three selected periodic words. It also checks 2,187 ternary tree assignments and the sparse count for 304 choices of $m$. [Exchange.lean](Exchange.lean) proves the weighted code count from injectivity and correction sparsity, the basic merger arithmetic and decoding a bit. Its four declarations passed at trust zero with at most `propext`, `Classical.choice` and `Quot.sound`. Component selection, the alternating-cycle proof, construction of the code, numerical exponent bounds and path extraction are by hand. Replay from here with [the pinned setup](lanes.md#checks).

```sh
python3 -B exchange.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Exchange.lean")
```
