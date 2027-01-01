# Most centers must have a cut through a simplex of actual triple prices

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use [the direct price, fixed order check, one-way transfer and definition of contacts](contacts.md). Put $`m=\lfloor N/3\rfloor`$ and take **any** three disjoint banks of $m$ labels. Use one label per bank, indexed by $`[m]^3`$. These are actual triple prices on the same core. Let $a$ be the number of inequalities of a negative lift of $R$. The argument even allows $a$ to be the nonnegative rank of the pure **negative deficits** on these triples and all negative vertices.

## Result

Fix an integer $`512\log_2 m\le L\le\sqrt m`$, put $`r=\lfloor m/L\rfloor`$ and take $m$ large. At each center $`e\in[m]^3`$, consider the simplex faces defined below. They use triples differing from $e$ in one or two positions, augmented by **at most** $r$ disjoint triples differing in all three positions. If $b$ centers have a common negative winner on each of their prescribed faces (allowed to depend on the face), then

```math
      b\le 2H(R)+O\left(m^3/L+a\,m^{2/3}L^{1/3}\right).              \qquad (1)
```

The constants are absolute. A center is counted in $b$ only if all prescribed faces there pass. A face fails exactly when the closed optimizer subdivision has a vertex in that face other than an original triple price. Two consequences follow.

* For $`a,H(R)=O(N^2\log N)`$, take $`L=\lceil m^{1/4}/(\log_2 m)^{3/4}\rceil`$. All but $`O(m^{11/4}(\log m)^{3/4})`$ centers have a failed simplex face. The faces for different centers are distinct. Their additional vertices need not be distinct.
* If the subdivision has no additional vertices on these faces, and $`H(R)\le(1/2-\epsilon)m^3`$ for fixed $`\epsilon\gt0`$, take $`L=\lceil512\log_2 m\rceil`$. Then

```math
                  a=\Omega_\epsilon\left(\frac{N^{7/3}}{(\log N)^{1/3}}\right).
                                                                         \qquad (2)
```

In particular (2) applies if all winning regions in the full triple price polytope have only pure vertices. The proof counts whole faces, allows every optimizer at ties and has no wall bound. Its first conclusion **requires** subdivision at small cost. It does not charge a separate inequality for each split.

## The test faces

The convex hull of transversal triple prices is a face of the full price polytope. Set all frequencies involving unused labels and all within-bank edge frequencies to zero. On the transversal face, readings are exactly sums of three arbitrary pair tables. These include constants and functions of single positions.

Relative to $e$, call one replacement a single, two a double and three a far triple. The center, singles and doubles are an independent basis of the linear span of the price vectors here. Each double has a private pair of replaced positions, and then singles are distinguished by individual frequencies. The center is nonzero. For each far $y$, let $`S_e(y)`$ be its three singles and $`D_e(y)`$ its three doubles, formed using the indicated replacements. For the price vector $`w_x`$ of a triple $x$,

```math
                 w_e+\sum_{x\in D_e(y)}w_x
                      =w_y+\sum_{x\in S_e(y)}w_x .                   \qquad (3)
```

Every pair appears equally often. This proves spanning and permits arbitrary prescriptions on the basis.

Take a matching $F$ of at most $r$ far triples, meaning no two agree in any position. The selected values in each position are those used by $F$. A double corresponds to an edge between replacement values in different positions. On just the selected values take any graph $D$ across the three positions that contains the three edges of each member of $F$ and has **no other triangle** there. The test list consists of

1. every single whose replacement value is unselected,
2. every double with some unselected replacement, and every double on an edge of $D$,
3. the members of $F$.

This is a simplex face. Prescribe a reading of 3 at the center, 0 on listed singles and doubles, and 1 on unlisted singles and doubles. By (3) a far reading is three plus the sum on its doubles minus the sum on its singles. It is nonnegative. It vanishes exactly when all values are selected and all three edges are present, precisely on $F$. The zero face is a simplex since the basis expansion of each added far triple has coefficient minus one at a distinct omitted single that no other added triple uses. Two different centers give different such faces. In a position where they differ, retain that coordinate of the first and replace both others by unselected values different from both centers' entries. There are at least $`(m-r-2)^2`$ such doubles, all far from the second center, which lists at most $r$ far triples.

For a point $q$ let $`K_q`$ be its closed winning region in the full price polytope. If no region vertex in a test simplex is new, choose a winner at a relative interior point. The intersection of its region with the simplex is a face of the region. Its vertices are pure and it contains a relative interior point of the simplex, so it contains every vertex of the simplex. Conversely, if a common winner exists, support is affine on the simplex. Every other winning region meets it in an equality face or misses it. No new vertex can lie there. This is the [cell argument](../om-glue/simplex.md#what-would-force-a-shared-negative-winner) in price space. No choice of a preferred winner is needed.

## Which centers cannot join the list

Write $`c_x=h_R(w_x)`$. Call a far $y$ favorable for $e$ if

```math
            c_e+\sum_{x\in D_e(y)} c_x
                    \ge c_y+\sum_{x\in S_e(y)}c_x .                 \qquad (4)
```

If a point wins at the center and the three doubles of a favorable $y$, it wins at $y$ and all three singles as well. Indeed (3) evaluates the left sum at the point and the right sum can only be larger at the individual optima. Equality follows, including when (4) began as equality.

At most $`2H(R)+6rm^2+3m^2`$ centers have at most $`H(R)+3rm^2`$ favorable far triples. If there are $u$ such centers, at least $`u(u-3m^2)/2`$ unordered pairs among them are far. Each contributes at least one favorable direction since swapping the corners reverses (4). Summing the upper bounds proves the estimate.

At every remaining center, no common winner on a test list can also win at the center. Dropping all $y$ with any selected coordinate removes at most $`3rm^2`$ candidates. Every remaining favorable $y$ has all three doubles on the list. A winner also winning the center would therefore win at more than $`H(R)`$ pure triples. Give all physical labels distinct positive bits. These are distinct patterns for one fixed labeling, a contradiction. This argument uses only a lower test for $H$ and allows its definition to maximize over all signed representatives and all legal laws.

## A sparse set permitting simultaneous choices

Here is a set lemma independent of $R$. Put $`p=(L/m)^{2/3}/100`$. Include each transversal triple independently in a sample $T$ with probability $p$. Two triples are near when they agree in at least one position. For each center $e$ let $`D_e`$ be the graph of **all sampled doubles**. For a matching $F$ far from $e$ use the graph of $`D_e`$ induced on its selected values, with all three edges of each member of $F$ added. Call $F$ admissible at $e$ when this graph has exactly the triangles of $F$ and no selected value gives a sampled single. The empty matching is admissible. For such $F$ the test list above contains $F$ and every sampled neighbor of $e$ other than $e$.

With probability tending to one the following holds **for all matchings $I$**, even chosen after $T$. If $`u=|I|\ge L`$, fewer than $L$ centers $`e\in I`$ fail the next property.

> For every admissible $F$ at $e$ with $`|F|+1\le u/L`$ there exists $`f\in I`$ far from $e$, avoiding all coordinates already used by $F$, such that $`F\cup\{f\}`$ is admissible.

Here is the probability proof.

**Old edges.** For each $e$, with high probability every choice of at most $r$ replacement values per position spans at most $`16pr^2`$ sampled doubles. For fixed sets the mean is at most $`3pr^2`$. For the number $X$ of these edges, $`\mathbb E\,2^X\le\exp(3pr^2)`$, giving failure probability at most $`\exp(-(16\ln2-3)pr^2)`$. There are $`m^3`$ centers and at most $`(r+1)^3m^{3r}`$ choices per center. The bound wins since $`pr/\log m`$ tends uniformly to infinity in the stated range. Call the local bound at a center $`B_e`$.

**Extending one matching.** Fix $`I,e\in I,F`$ as in the property, before sampling. Expose the singles on the selected values and the doubles internal to those values. Ignore outcomes where $F$ is inadmissible or its old sampled edge count exceeds $`16pr^2`$. At least $`u-1-3|F|\ge u/2`$ candidates remain outside the used positions and $e$. Each candidate fails with conditional probability at most

```math
              3p+(16pr^2+6r)p^2\le1/64                              \qquad (5)
```

for large $m$, since $`p^3r^2\le10^{-6}`$ and $`p^2r=o(1)`$. A new single costs at most $`3p`$. A spurious triangle with one new value requires an old edge (at most $`16pr^2+3r`$ possibilities) and two fresh sampled edges. With two new values there are at most $`3r`$ choices of the old value and again two fresh edges are necessary. The triangle with all three new values is intended. For different candidates the unexposed singles and edges linking old to new values are disjoint, since $I$ is a matching. The conditional probability that none works is at most $`2^{-3u}`$. We have conditioned only on the indicated old entries, not on $`B_e`$ at other sets or on $I$ being sampled.

Allow at most $`m^{3u/L+1}`$ choices of $F$ by listing its members. For each fixed $I$ and $`e\in I`$, the event that $`B_e`$ holds but the property fails has probability at most $`2^{-2u}`$. This event depends only on sample entries near $e$.

**Uniformity.** In such events for centers of one matching each independent entry is read at most three times, once per coordinate. The probability of their simultaneous occurrence for a fixed $L$ centers is at most $`2^{-2uL/3}`$. To see this, take the expectation of the product of indicators, integrating one independent entry at a time. Apply Hölder with exponent three to the at most three factors depending on that entry, padding with ones. Replace each affected factor by the cube root of its conditional third moment over the removed entry. Repeating gives the product of the individual probabilities to power $`1/3`$. This argument avoids a false independence assumption across centers. Sum over at most $`m^{3u}2^u`$ matchings and choices of centers at size $u$, then over $`L\le u\le m`$. This tends to zero. Together with the old edge bound this proves the property.

## Hitting all possible lift supports

Let $C$ consist of centers counted by $b$ except for the exceptional centers in the parity count. We show $`|C|=O(aL/p)`$ for $`a\ge1`$. If $`p|C|\le 8aL`$ this holds. Otherwise choose the sample above also with $`|C\cap T|\ge p|C|/2`$, possible by the variance bound. A point body already has every pure triple in common. More generally width zero of the negative deficit table gives the same conclusion.

Write the negative deficits as $`c_x-w_x\cdot q=\sum_{j=1}^a u_j(x)v_j(q)`$ on the pure triples and all vertices, with nonnegative entries. For a lift these are the usual dual multipliers and fixed inequality slacks, by finite attained support and linear duality even with unbounded fibers. Use **any** such representation. Put $`U_j=\{x\in T:u_j(x)\gt0\}`$, and let $`I_j`$ be its members with no other near member in $`U_j`$. Then $`I_j`$ is a matching.

Remove from $`C\cap T`$ the fewer than $L$ exceptional centers per $`I_j`$, removing all members if it is smaller than $L$. Also charge every $`e\in I_j`$ the amount $`1/|I_j|`$. Total charge is at most $a$, so at most $`aL`$ centers have total charge greater than $`1/L`$. There remains a center $e$ avoiding both deletions.

List all supports isolating this center in increasing order of $`|I_j|`$, with repetitions allowed. If the size at position $i$ is $u$, then $`i/u\le1/L`$ by the reciprocal charge on the prefix. Thus $`u\ge iL`$. Beginning with the empty matching, apply the property at each position to choose a member of that $`I_j`$ and add it to $F$. There are at most $`m/L`$ choices in the list. The resulting admissible matching fits the test.

Every support containing $e$ now hits the test list. Nonisolating supports hit a sampled neighbor. Isolating supports hit their chosen member of $F$. Since $`e\in C`$, the test list has a common winner. Take any common winning vertex $q$, possible by intersection of faces. At each hit the row has zero deficit there, forcing $`v_j(q)=0`$ by nonnegativity whenever $`u_j(e)\gt0`$. Hence $q$ wins at $e$ too. This contradicts the parity count. The contradiction also covers a center with no positive multiplier. We have proved (1) since $`aL/p=100a m^{2/3}L^{1/3}`$.

## Checks, priority and boundary of the result

[Parity.lean](Parity.lean) checks the parity implication, characterization of far zeros, support coverage at one column and reciprocal prefix bound. Lean 4.19 with trust zero and warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. [parity.py](parity.py) checks all cross-edge masks on matchings of size two and three, finding 18 and 5,128 admissible masks. It checks the exposing reading and independence using an odd minor on all 18 small cases and 24 of the larger cases. It tests 8,000 oriented parity comparisons on a fixed eight-point body. Use [the commands for contacts](contacts.md#evidence-and-scope) with the indicated filenames. The matching selection, asymptotic probabilities, cell argument, duality and final implication are hand proofs. The random sample only proves existence of a finite witness and no randomness or error is allowed in the lift.

[The earlier simplex test](../om-glue/simplex.md) at `3f3376a4f86bde944fa91a25a657cf7ba607685d` uses extra mask labels and a joint target column. Here the double replacements and matching are realized on the actual triple face. The reciprocal charge allows successive matching sizes, and the parity comparison makes the pure **negative** deficits alone suffice under the contact hypothesis. For context [Fiorini, Kaibel, Pashkovich and Theis, Proposition 5.16](https://arxiv.org/pdf/1111.0444v2#page=22) count subset nonincidence rectangles. The probability estimate is the read-three case of the product bound discussed by [Gavinsky, Lovett, Saks and Srinivasan, Theorem 1.2](https://arxiv.org/pdf/1205.1478#page=3), proved directly above for the possibly unequal probabilities. In the [partial snapshots](contacts.md#evidence-and-scope), both `arxiv:1205.1478` and `doi:10.1002/rsa.20532` returned 39 S2AG and two Crossref citing records and no linked references. The preprint statement was checked. Priority and full journal correspondence remain open.

The uncontrolled case is a subdivision on the indicated faces, even if it uses a small shared set of inequalities. A new region vertex is a geometric event and may be used on many faces. Counting those events separately from their lift cost is essential. Neither (1) nor (2) resolves the question for arbitrary projected bodies.
