# Repairing any one deleted clause costs constant mass and exponential support

[Minimal formula](minimal.md) · [Exact tests](repair.py) · [Mixed differences and boundary accounting](Repair.lean)

**Separate test on the starting comparison.** Take $`S^+`$ at `836dd4cdfa208ee1641b7ca123adbd87dbaae9e5`, with the [simple expanding graph and clauses](../ge-surplus-short/projection.md) and [balanced occupancy trees](../ge-surplus-short/prices.md). It has $`11n`$ inputs and $`38n`$ clauses. The trees report the OR of marks at a hole, with no assertion that it is filled. Keep every input independently assignable.

Delete **any one** clause $C$ and let $W$ be the mask making $C$ false. The minimum real mass of an exact representation of $W$ by refinements of the remaining violations is $`\Theta(1)`$. Its minimum real support and integer mass are both $`2^{\Theta(n)}`$. The same orders hold for representing one with those remaining sources. These bounds concern repairs valid on the entire cube. A particular term that already contains another violation can of course cost just one.

The support obstruction for a proof of one survives arbitrary further deletions by inclusion of the remaining list of sources. This says little about transporting the real vector. We first price what happens even in the easiest case of one missing clause.

## A mixed reciprocal for malformed inputs

If $C$ is a row requirement or a pair, ignore a row touching it, choosing just one endpoint for a collision. Disregard all hole reports on the three holes touching that row. If $C$ is a tree clause, retain all rows and disregard just that tree. Call the set of disregarded holes $D$, with $`d=|D|\le3`$, and the number of remaining rows $`m\ge 2n-1`$.

Count only marks on retained rows. Use the [excess terms and first errors](../ge-surplus-short/prices.md) from the original construction. If $w$ counts marks, $p$ occupied rows, $q$ occupied holes outside $D$ and $z$ empty holes in $D$, then column excess plus empty rows minus row excess equals

```math
(w-q-d+z)+(m-p)-(w-p)=m-d-q+z .
```

Use only the trees outside $D$. With roots $`y_j`$ there and $`r=\sum_{j\notin D}y_j`$, add $`q-r`$. For a false positive report take all leaves zero, root one, and partition at the first true internal vertex in a children-first order. Use negative sign. For a false negative take root zero and the first marked leaf. Partition at the first true child on its path down from the root. Use positive sign. Both cases force a gate violation outside the deleted set. These terms are exact on **every** setting of the retained inputs because no retained report sees any ignored edge.

The resulting numerator is $`m-d-r+z`$. It costs at most $`44n`$ unit terms by the calculation for $`S^+`$, since only fewer lines, pairs and reports have been used. All row and pair violations still contain the required original tests. Let $`Z_j`$ be the negative mask for hole $j$ on the retained rows. Multiply by the expansion

```math
\frac1{m-d-r+z}
=\int_0^1 t^{m-d-1}
\prod_{j\notin D}(1+(t^{-1}-1)y_j)
\prod_{j\in D}(1+(t-1)Z_j)\,dt . \qquad (9)
```

The integrand is $`t^{m-d-r+z-1}`$ and $`m-d-r+z\ge m-n`$. The coefficient selecting $k$ reported roots and $l$ actual vacancies is $`(-1)^l/(a\binom{a+k+l}{k+l})`$, where $`a=m-d-k\ge m-n`$. The total absolute cost of the reciprocal is at most

```math
\int_0^1 t^{m-n-1}(2-t)^d\,dt
\le\frac{2^d}{m-n}\le\frac8{n-1} . \qquad (10)
```

Thus the deleted formula admits a proof of one of mass at most $`352n/(n-1)`$. Multiplying by $W$ gives the repair. This also transports every old list by replacing its omitted-source terms with products with the proof of one, with at most that same factor in mass. The new mask count can grow exponentially. The repair itself has $`O(n2^n)`$ terms and $`O(n)`$ bits per rational coefficient, by expanding (9) as differences of reciprocals with denominators between $`m-n`$ and $m$. Evaluation with $`W=1`$ forces mass at least one.

### Two failures of the cheaper substitution

* Delete an internal clause forbidding a true root over two false children. Give that root value one with every other bit zero. Skipping its error correction while using the reported reciprocal gives $`2n/(2n-1)`$.
* Delete a within-row pair and ignore that row in the count. Let only the deleted pair be marked, with all trees **truthful** on the original marks. Keeping all the original reports and their old corrections gives $`m/(m-2)`$, since the two named holes are now empty on the retained rows. Even truthful reports can describe the wrong set of edges.

Both inputs have $`W=1`$. Formula (9) prices the missing information explicitly. In particular, it makes no assumption that any unasserted report is meaningful.

## Why every repair of the bare source needs many terms

We restrict the repair to a cube with $`W=1`$. Every other surviving source becomes an allowed violation for a residual graph with occupancy trees. Removing a row fixes all its edges as specified below. Removing a hole fixes all edges there and gives its tree constant values. On the remaining holes prune zero subtrees and copy through unary paths, keeping an independent input for each surviving fork.

| Omitted violation | Filling | Removed rows and holes |
|---|---|---|
| Empty row | Set the row to zero | that row, no hole |
| Within-row pair | Set exactly that pair in its row and clear all other marks in its two holes. Use truthful trees there. | one row, two holes |
| Collision | Set each involved row to the singleton in that hole. Clear the rest of that hole, with truthful tree. | two rows, one hole |
| True parent over false children | Clear the whole hole. Set that parent and its ancestors true and all other internal bits there false. | no row, one hole |
| True child under false parent | Set a single mark under that child. Clear its other row and hole positions. Use truthful outputs below the parent and false outputs at the parent and above. | one row, one hole |

In the final two cases only the designated tree clause fails there. For the marked cases each removed row has no extra marks and each occupied removed hole has no other users. Thus the only constant violation is $W$. Every remaining row is still nonempty as a set of available positions. After the filling, $W$ is the constant one and every other surviving mask has one ordinary residual source, even for arbitrary combinations of extra literals.

**Boundary after deletion.** Row deletions do not affect the neighborhood counts of a subset of surviving rows. Take $k$ of these rows with $`1\le k\le s=\lfloor 2^{-48}n\rfloor`$. Write $r$ for the number of original neighboring holes and $u$ for the number of residual unique neighbors. We have

```math
r\ge3,\qquad 4r\gt7k,\qquad 2r\le3k+u+2 . \qquad (11)
```

Indeed there were at least $`2r-3k`$ unique neighbors originally. At most two were removed. These inequalities imply $`u\ge k/6`$ for $`k\ge6`$, and $`u\ge1`$ for $`k=1,3,4,5`$ by integrality.

For $`k=2`$, if $`u=0`$ then $`r=4`$ and both removed holes had to be original unique neighbors. The only case removing two holes removes a row incident to both. Adding that row to the two under consideration gives at most five neighbors of three rows, contradicting the graph bound $`r_{\rm three}\gt21/4`$ for large $n$. This check is needed because mere subtraction of two from the old boundary bound can leave zero.

The residual graph has $`\Theta(n)`$ rows, left degree at most three, right degree at most six and boundary expansion at least $`1/6`$ up to a linear range. No onto clauses appear. [Mikša and Nordström, JACM 2024, Theorem 5.8](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38) therefore gives graph PC degree strictly greater than $`s/36`$. In the proof of [the short support comparison (4)–(5)](../ge-surplus-short/projection.md) the local absence products still have degree at most six. The compressed formula has $`O(n)`$ actual inputs and initial degree at most three. Thus Theorem 2.3 on this formula and [the sparse formalization lemma](https://arxiv.org/pdf/2612.37676v1#page=10) force support $`2^{\Omega(n)}`$ in any residual identity. The filling by constants and literal copies never increases support. This proves the lower bound for the repair over any field. An integer list costs at least its support. A truth-table partition labeled by remaining violations proves one and, on retaining only assignments in $W$, gives the integer repair.

## Why simply deleting sources does not implement the main construction

In a deletion-minimal subformula of $`S^+`$ no tree clause can occur. The trees can always be completed truthfully without restricting a single mark. Nor can a within-row pair clause be necessary. Given a model of the retained row and collision clauses, keep one mark per required row, clear every other mark and recompute all gates. This satisfies all functionality clauses as well. Consequently literal deletion loses both the negative row-excess terms and the reported-root calculation. This is an obstruction to those constructions. The optimal real cost on the remaining minimal cores is a separate question. The [guarded construction](minimal.md) keeps a restriction to the original hard instance and provides a different private assignment for each of its new clauses.
