# A quadratic lift controlling every bipartite pairing at once

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author control. Use only [the actual triple prices in the fixed common-winner test](contacts.md). The [cyclic control](cyclic.md) limited contacts away from designated faces for a list of shifts. Here one lift of **quadratic** cost does this for **all** perfect matchings between the two banks, and for partial pairings even with repetitions of one-sided bits.

## Scope and count

Use $`N=2m`$ labels in two fixed banks of size $`m\ge4`$. Call a labeling eligible if the pairs of physical labels carrying mutually opposite literals or opposite constants are contained in some perfect matching between the banks. Equivalently these opposite pairs form a bipartite partial matching. There is no limit on how many copies of a one-sided literal appear or which bank contains them. Write $`H_{\rm bip}`$ for the maximum of the [full contact count](contacts.md#counting-patterns-with-row-dependent-masses) restricted to eligible labelings of these banks.

The body $R$ below satisfies

```math
   \mathrm{xc}(R)\le 4m^2,\qquad
   \binom{m-1}2\le H_{\rm bip}(R)
       \le 2m(2m-2)+32\binom{2m-1}2,\qquad
   H(R)\ge4\binom{m-1}3.                                             \qquad (1)
```

The lower bound for the restricted count holds on **each** full bipartite pairing with different free bits. The upper bound allows every winning point, every law including different tight parts and scales, arbitrary mixtures of representatives and all ties. One extra identification of bits on a full pairing gives the cubic obstruction. Thus even testing all $`m!`$ perfect matchings at all laws misses the unrestricted answer for this body. No joint upper bound is asserted.

## Lift and scores

For now fix $`\epsilon\in\{1,-1\}`$. Take a doubly stochastic matrix $D$ from the left to the right bank. Mark a matrix of total mass one $`0\le Y\le D`$ under these entrywise bounds, so $`\sum_{ij}Y_{ij}=1`$. Put $`x_i`$ equal to the marked marginal at each label, a row or column sum according to its bank. On unordered pairs extend $D,Y$ by zero inside a bank. With $`s_i=1`$ on the left and $`s_i=-1`$ on the right, use the point

```math
            z_{ij}=D_{ij}+\frac{\epsilon}4 s_i s_j
                                  (x_i+x_j-2Y_{ij}).                \qquad (2)
```

Take the convex hull of the two sign choices. Explicitly use two systems with nonnegative variables $`Y,D-Y`$, scaling every unit right side of their equations by their respective masses, with the masses summing to one. The masses are automatically nonnegative by the marked sum equation. At mass zero all entries vanish, and otherwise divide by the mass. Add the two images. This uses $`4m^2`$ inequalities and free equations. It is bounded.

At any one sign, each vertex before projection has at most $`2m`$ positive entries of $`Y,D-Y`$ together. There are at most $`2m`$ independent equations, counting the marked total and the redundancy between row and column sums. A dependence on the positive entries allows small steps of both signs. In particular such a vertex has at most $`2m`$ supported edges of $D$. At any common winning point use a fixed convex decomposition into images of these one-sign vertices. Every constituent of positive weight wins for **all** the witnessing laws. Thus it suffices to count at one fixed such vertex.

If a physical triple lies in one bank its score (sum of the three edge entries) is $`\epsilon\sum_{i\in e}x_i/2`$, at most $`1/2`$. In a mixed triple let $k$ be the lone label in its bank and $i,j$ the other two. Its score is

```math
 d-\frac{\epsilon}2(x_k-Y_{ik}-Y_{jk}),
 \qquad d=D_{ik}+D_{jk}.
```

The parenthesis is the marked mass outside those two edges at $k$, between zero and $`1-d`$. Hence every mixed score is at most one and equals one **exactly when $`d=1`$**, even fractionally. In particular, any perfect matching completing the eligible opposite pairs gives score one on every permanently nonmonochromatic triple, whichever matched edge is marked and for either sign. Such a triple contains an opposite pair.

## Arbitrary laws at a single point

Fix an eligible labeling and a common vertex as above. First charge any pattern using in its moving part a triple meeting the support of $D$ in an edge. The supported edges supply at most $`2m(2m-2)`$ such patterns. Each physical triple displays at most one pattern.

An unmatched label below means one outside the original partial matching of opposite pairs. If any unmatched labels exist, fix one in each bank. Charge all patterns involving either of their bits, if they carry bits. This costs at most $`8\binom{2m-1}2`$. Thus each remaining pattern has an unmatched label outside its bits in each bank whenever it needs one.

Consider a witnessing law for such a remaining pattern. Condition the moving part to have mass one and write

```math
      w_i=\Pr(i\in e,\ e\text{ in one bank})
                    -\Pr(i\text{ is the lone label of its bank in } e).
```

Write $S$ for the labels of its three bits and $`M=\max_i|w_i|`$. By construction no moving triple of positive weight uses an edge of the fixed $D$. Thus the vertex's conditional moving score is

```math
                     \frac{\epsilon}2\sum_{i\in S}x_iw_i
                          \le \frac M2\sum_{i\in S} x_i .             \qquad (3)
```

At a competing completion $P$ of the partial matching, with one edge $`uv`$ marked, either sign gives a conditional moving score **at least** $`\epsilon(w_u+w_v)/2`$. Indeed in the mixed formula the two remaining terms are $`d+\epsilon(Y_{ik}+Y_{jk})/2\ge0`$. We may choose the better sign. Since all tight terms score one there and at most one at our vertex, the latter must attain at least this moving score. This comparison works for any strictly positive moving mass.

Suppose $`M\gt0`$. For some completion and marked edge one has $`|w_u+w_v|\ge M`$.

* If all three bits are paired, the representatives use the same three opposite pairs with the same bank choices up to simultaneous reversal. They are either all homogeneous, or all mixed with the same minority bit. Within each pair the two $w$ entries have compatible weak signs, so mark the pair containing an entry of maximum magnitude.
* If there is a one-sided bit, it fixes the orientation of the pattern. A paired bit can use only one physical label in that orientation. Its mate therefore has entry zero. An unmatched label attaining $M$ can be matched to an unmatched label of the opposite bank outside $S$, by the earlier charge. Complete the remaining partial matching arbitrarily. This also works when a one-sided bit has physical copies in both banks.

In either case (3) gives $`\sum_{i\in S} x_i\ge1`$. Thus at least one of the three bits has marked marginal at least $`1/3`$ summed over its physical copies. There are at most six such bits since the total marginal is two. This costs at most $`24\binom{2m-1}2`$ further patterns.

**Zero vector case.** If $`M=0`$ then summing the entries gives $`4\Pr(e\text{ in one bank})-1=0`$, so both homogeneous and mixed triples occur. All three bits cannot be paired. If two or more are one-sided and no atom contains two unmatched labels in opposite banks, those one-sided labels in each atom lie together in one bank. They can never be the minority. A homogeneous atom therefore gives a strictly positive entry, impossible. If just one bit is one-sided, the other two use fixed labels and must be in the same bank because of the homogeneous atom. They too can never be the minority. Consequently there must be an atom with unmatched labels in opposite banks. Complete the partial matching through these two labels. At that atom $`d=1`$, so the nonnegative remaining terms of the mixed formula contribute strictly positively. The marginal term is zero in expectation for every mark. The competitor strictly beats (3), ruling out this case. This completes the upper bound.

## A further identification

Now take any full bipartite pairing $P$ on distinct bits with left labels positive. At any positive law on all its permanently tight triples, the whole winning face has $`D=P`$ in each one-sign constituent. Indeed all tight scores must equal one. At the right endpoint of a matched pair this forces the column to have all its mass on the matched left label together with any one further left label. Varying that further label proves the assertion. Conversely $`D=P`$ suffices. Its possible marks are exactly mixtures of the $m$ single matched marks.

For a positive mark at bit $i$ the homogeneous pattern on any three bits including $i$ scores $`1/2`$ for either representative, maximal on the face. This gives $`\binom{m-1}2`$ contacts by small moves. A mixed pattern instead has unique maximum at the negative sign marking its minority bit, by the mixed formula at $`d=0`$. Take a small step from the positive anchor toward one such mixed triple. There is now a unique winning point in $R$.

Identify the minority bit with one of the other two so the two selected physical labels are opposite. All anchor triples and the mixed triple just used are permanently nonmonochromatic on the new labels. Both signs remain for each of the $`m-1`$ bits. Thus small moves to any of their $`4\binom{m-1}3`$ patterns preserve the same unique winner, proving the final assertion of (1).

## Evidence and boundary

[Marked.lean](Marked.lean) checks the mixed formula, the cap and equality implication, the comparison of the two leading terms, cancellation of arbitrary positive moving mass, the charge by marked marginals, its six-bit bound and the column equality calculation. All seven printed checks at trust zero with warnings as errors in Lean 4.19 use only `propext`, `Classical.choice` and `Quot.sound`. [marked.py](marked.py) checks 977,856 exact scores for two through four pairs on intersections of segments between unmarked and marked permutations with the mass-one constraint, including fractional points. It tests the two representatives and optimal marks on 5,208 pattern rows for all 150 bipartite matchings with three through five pairs, plus 21 support types in the zero-vector argument. Use [the commands in contacts](contacts.md#evidence-and-scope). The lift, support count, pointwise comparison, treatment of repetitions and final identification are hand proofs.

The adverse examples of [DENSE](../om-dense-triples/projection.md#2-which-face-wins) and [the earlier cyclic control](cyclic.md#result) use different changes of the pairing scores. Here a single marked marginal and its correction on the marked edge give the fractional bound for every mixed triple. The resulting pairing face has small dimension and allows quadratically many contacts there. The cyclic construction instead permits just one there and has a large face. I found no marked-submatrix argument in the pinned triple sources. No external sorting or representation premise is used in (1). Priority remains open. The control applies to the negative side alone and fails on the specified larger labeling. It leaves the unrestricted implication open.
