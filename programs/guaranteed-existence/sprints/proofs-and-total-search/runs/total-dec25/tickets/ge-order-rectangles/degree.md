# Exact degree on the square

**Candidate theorem.** In [the cell model of (12)](matching.md) at `1eaa5b794a8f94825e351deb886681a83ccc937e`, the smallest possible maximum number of cells in a term of an exact proof is
```math
3n-2
\qquad (n\ge1)
\qquad (19)
```
over the reals and over the integers. This is a separate optimum. The known exponential mass upper bound can use degree $`n^2`$. The construction here keeps track of all its expansions but uses a larger mass estimate.

## A forced share of the row terms

Take $`n\ge2`$. For each product fixing an all-one row, designate one such row $i$ once and for all. Factor out that full row, leaving a multiplier on other cells only. Let $`R_i`$ be the full row product and $`p_i`$ the sum of its multipliers with their coefficients. If the list has degree $D$, then $`p_i`$ has degree at most $D-n$.

On any ordered input with at least one winning row, the sum $`\sum_i R_i p_i`$ is one because every other violation vanishes. Average this decomposition over all row permutations, transporting designations as well. This deduction over the reals applies to integer proofs too. The averaged multipliers $`q_i`$ retain the degree bound. When $s$ rows win, swapping any two winning rows preserves the matrix, so their contributions coincide and equal $1/s$. This uses only the automorphisms of that one assignment.

Fix the first row to ones. Give the second row $n$ independent bits $`u_j`$. Make each remaining row constant with its own independent bit $`v_i`$. This is an ordered input since the sets of ones are nested. Hence the restricted first multiplier must equal
```math
q_1=\frac{1}{1+\prod_{j=1}^n u_j+\sum_{i=3}^n v_i}.
\qquad (20)
```
Its full multilinear coefficient is $`(-1)^{n-1}/n`$. Indeed write $`1/(1+h)=\int_0^1 t^h dt`$ for integral $`h\ge0`$. The integrand in (20) is the product of $`1+(t-1)\prod_j u_j`$ and the $n-2$ factors $`1+(t-1)v_i`$. Thus the coefficient is the integral of $`(t-1)^{n-1}`$. Identifying cell bits or replacing them by constants cannot increase Boolean multilinear degree. We obtain $`D-n\ge2n-2`$. The single cell at $n=1$ requires degree one, attained by the two opposite literals.

## From cycles to legal columns

Treat each cell as one oriented edge of $`K_{n,n}`$, with its endpoint on the row side winning for value one. Products are evaluated on the Boolean cube. An orientation with a directed cycle has an alternating rectangle. Here is the actual price for using this fact in a static identity.

Given a directed cycle on $2k$ distinct vertices and any additional literals, retain the product and pick one vertex of the cycle as pivot. If $k=2$, this is a legal term already. Otherwise test the chord to the vertex three steps along the directed cycle. One answer gives a directed four-cycle, the other a directed cycle of length $2k-2$ containing the pivot. Retain every old literal in both answers and continue on the shorter cycle in the latter case. If a tested cell is already fixed only the consistent answer is needed. This produces at most $k-1$ legal terms per unit with at most $k-2$ extra cells per term. All extra cells are incident to the pivot.

For an ordinary squarefree positive monomial whose edges contain an undirected cycle $C$, choose one orientation around that cycle. Expand the product of its literals in positive monomials. Its top monomial on the full cycle has coefficient $+1$ or $-1$. Solve for that top monomial and multiply by the other edges. The result is a directed cycle term and at most $`2^{|C|/2}-1`$ strictly smaller monomials, with signs. Repeat to reach forests. On ordered inputs we may discard the cycle terms. On general inputs keep and split them as above.

## Building the proof

**Source terms.** On ordered inputs take the least winning row if one exists, or the least winning column otherwise. This gives the sum of products
```math
\sum_{i=1}^n R_i\prod_{j\lt i}(1-R_j)
+
\sum_{i=1}^n C_i\prod_{j\lt i}(1-C_j)
\qquad (21)
```
equal to one there, with $`C_i`$ the product of the literals for a zero column. The two sides cannot win together. Expand the first sum except for each designated row and reduce every multiplier to forest monomials **only on ordered inputs** by the previous step. Use the complemented transposed coordinates for the second sum. The discarded terms need not vanish on the full cube. Retain the resulting actual source products as a list $A$. Each multiplier is on at most $2n-1$ vertices, hence uses at most $2n-2$ cells. Thus every product has degree at most $3n-2$.

**Correcting the discrepancy.** Consider $1-A$ now on the full cube. Expand each term in positive monomials and reduce cycles to forests, this time keeping the directed cycle terms. In any branch descended from one source product, all cells lie in the union of its designated star and the original forest. Every cycle goes through the star center. Choose that center as pivot, even if some star edges are no longer present. Every chord introduced in the split is in the original star. Consequently the resulting legal columns have degree at most $3n-2$ as well.

The residual polynomial is an integer sum of forest monomials of degree at most $2n-1$ vanishing on all ordered inputs. We next express it by legal columns on all inputs.

### Relations among forests

We recall the graphic case of the [Varchenko–Gel'fand presentation, Theorem 1 and the circuit relations](https://arxiv.org/pdf/2104.02740#page=3). In the graphic arrangement the sign of a coordinate difference chooses an edge direction. Its chambers are the acyclic orientations. We give the reduction and independence argument to make the degree charge explicit.

Index the edges by distinct integers from one to $`n^2`$. A broken circuit consists of all edges of a simple undirected cycle except its **smallest** edge. In the polynomial for either directed orientation of the cycle, the full monomial has sign $`(-1)^k`$ for a cycle of length $2k$. Subtract the two directed products. The full monomial cancels, and every monomial missing exactly one edge occurs with coefficient $+1$ or $-1$, since that omitted edge occurs negatively in just one of the two orientations.

In a remaining forest monomial of degree $d$ containing a broken circuit, solve this relation for the broken circuit term and multiply by the edges outside the circuit. The missing smallest edge is absent from the forest. Every new monomial has smaller degree or the same degree with strictly smaller sum of indices, since a larger edge has been replaced by the smallest one. Reduce any cyclic monomial that arises by the preceding cycle rule. The two directed products in the relation, including multipliers, each use $d+1$ cells. Their rectangle expansions use at most
```math
d+1+(k-2)\le (2n-1)+1+(n-2)=3n-2 .
\qquad (22)
```
The replacements terminate by the two strict decreases just described.

For completeness, the remaining monomials without broken circuits are independent on ordered inputs. Assume a relation with a nonzero coefficient on a largest-degree monomial indexed by a forest $F$. Start with singleton ordered lists of vertices. Process $F$ in **decreasing** edge order. Each edge joins two current components. Concatenate their lists in either order, using one new independent bit for the choice. Finally concatenate the surviving lists in a fixed order. Every comparison in the resulting order depends on at most one bit, namely the join at which its endpoints first belong to a common component, or is constant. The full difference on the $`|F|`$ bits has magnitude one on the monomial $F$.

A second monomial in the relation can contribute to that difference only if it has exactly one edge across each such join, with no other edges. At the first join where its edge $g$ differs from the chosen edge $e$, the two edges with the paths inside the joined trees form a simple cycle. All path edges have larger index than $e$ and belong to both monomials. If $g$ is smaller than $e$, then $F$ contains a broken circuit. If $g$ is larger, the other monomial does. This excludes the second monomial. The constant case is immediate. Thus all coefficients of the residual vanish. Including the retained corrections in $1-A$ alongside $A$ proves the upper direction of (19) using only integer terms.

### Size of this construction

Here are generous bounds without assuming any sharing. In (21) there are at most $`2^n`$ signed occurrences per side before reducing multipliers, in that side's own coordinates. Each reduction on the restricted inputs decreases degree along a branch of length at most $`n^2`$, with at most $`2^n`$ children per node. Conversion of any surviving term to positive monomials for the discrepancy costs at most $`2^{3n-2}`$. The second cycle reduction has branch length at most $3n-2$ and each directed cycle costs at most $n-1$ rectangle terms per occurrence.

For the last stage, on each ordinary monomial track the integer
```math
(2n^3+1)d + \sum_{e\text{ present}}\mathrm{index}(e).
```
It is $`O(n^4)`$ and decreases strictly since $`d\le2n-1`$. At most $`2^{n+1}+2n`$ children including rectangle outputs suffice per node. Hence even literal expansion without merging uses at most $`2^{O(n^5)}`$ signed units, so each final integer has $`O(n^5)`$ bits including sign. Keeping all coefficients in dictionaries by decreasing order of the reduction measure gives a smaller binary construction cost. To avoid the initial large-degree expansion, build each priority multiplier one factor at a time. At the next factor each current forest is multiplied by one minus a star, then reduced again on ordered inputs. The degree before each reduction is at most $3n-2$, the branch depth over all multiplications is $`O(n^2)`$, and no old discrepancy is needed at this stage.

There are $`2^{O(n\log n)}`$ choices of at most $3n-2$ signed cells including their names. Keep the original star and forest as well while processing a discrepancy branch to retain its pivot. Choose deterministic cycles and deterministic broken circuits, for instance by scanning ordered lists of vertices. Combining multiplicities before each replacement takes $`2^{O(n\log n)}`$ bit operations overall including these scans, since the number of states and the fanout at any state fit this bound and each arithmetic operation has polynomial bit cost. The resulting support and total binary length satisfy the same bound. There is no leading exponential mass estimate at this degree in the argument. For a smaller mass use [the first-zero construction](../ge-order-local/cycles.md#an-upper-construction-and-a-failure-case) at `a9f569f7f83eeba01539fb01ba79940da86c8333`, with degree at most $`n^2`$.
