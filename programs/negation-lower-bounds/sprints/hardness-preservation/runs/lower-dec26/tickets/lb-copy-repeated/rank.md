# Recovering many connections when two uses are necessary

Take the second case of [the dichotomy](thinning.md). In each of $m$ groups there are two names $`x_i,y_i`$ with at most two physical occurrences each. The graph is bipartite. It has these three properties.

* Every perfect matching uses at least one marked edge of each group.
* Fewer than $`\epsilon m`$ groups have exactly one used edge in **any** perfect matching, with $`\epsilon=2^{-16}`$.
* For every word choosing one name in each group there is a perfect matching using only those choices among the marked edges.

The last property concerns availability. It permits one or two uses. Call these matchings pure. The first two properties concern all matchings, including impure ones. We show that in at least $`m/2`$ different groups an endpoint of an $`x_i`$ occurrence and an endpoint of a $`y_i`$ occurrence are joined by pairwise vertex-disjoint paths. Appending edges for the left anchors gives congestion at most four as in [the endpoint convention](clean.md#endpoint-convention).

## A small list of pure matchings

Start a list with one pure matching for the all-$`x`$ word and one for the all-$`y`$ word. Let $I$ consist of the groups with double use in **both**. Thus $`|I|\ge(1-2\epsilon)m`$. Every group in $I$ has two occurrences of each name and all four are already in the union $T$ of the list. We will add pure matchings to this list without changing $I$.

In $T$ call all edges except the marked edges of $I$ auxiliary. This includes marked edges of excluded groups. Let $H$ be the multigraph obtained by contracting connected components of auxiliary edges in $T$, including isolated vertices. Orient the four edges of each retained group from original left to original right. Loops are allowed. Use incidence columns with entries $`-1`$ at the tail and $`+1`$ at the head, canceling for loops.

Over the field of three elements form two matrices $`X,Y`$ on rows the contracted components and columns $`i\in I`$. The column $`X_i`$ sums the two incidence columns of the $`x_i`$ edges. Define $`Y_i`$ in the same way. Call a row bad when it differs between $X$ and $Y$. Rows with a marked endpoint of $I$ are called active, including when their entries happen to vanish. Initially there are at most $`8m`$ active rows.

**Merging claim.** We can end with at most $`m/4`$ bad rows using at most

```math
Q\le 258
\qquad (4)
```

matchings in the list, counting the initial two.

Suppose $`B\gt m/4`$ rows are bad. Choose independent uniform bits $`\xi_i`$ for $`i\in I`$. Take the word switching from $`x_i`$ to $`y_i`$ at precisely those ones and otherwise keeping the all-$`x`$ word. The ideal difference vector

```math
v=\sum_{i\in I}\xi_i(Y_i-X_i)
```

is nonzero at each bad row with probability at least half. Condition on all but one bit with nonzero coefficient in that row. At most one value of the remaining bit gives zero. Fix a word for which at least $`B/2`$ rows are nonzero.

Take a pure matching for this word. Compare it with the initial all-$`x`$ matching, on marked edges of $I$ only, in the current contraction. Its actual incidence difference agrees with $v$ except for fewer than $`\epsilon m`$ missing edges, each affecting at most two rows. Thus at least $`B/2-2\epsilon m`$ old rows have nonzero actual difference.

Append this matching to the list and recompute the components. The actual difference must now sum to zero on each new component. Indeed the difference of the two physical matchings has zero divergence, and every auxiliary edge of the difference is internal to such a component. Every old row with nonzero actual difference must therefore merge with another nonzero old row. All were active. A merger involving $`a\ge2`$ nonzero rows reduces the active count by at least $`a-1\ge a/2`$. No new active row can appear, since all marked endpoints in $I$ were already present. Thus the decrease is at least $`B/4-\epsilon m\gt m/32`$. Starting from at most $`8m`$ active rows, at most 256 additions suffice.

## A bounded integral lift of a modular circulation

We use two elementary facts on finite oriented graphs.

1. A circulation modulo three on $H$ lifts to one modulo three on $T$ with the prescribed marked coefficients. Residual divergences on an auxiliary component sum to zero. Balance leaves successively along a spanning tree, using the field operations.
2. A circulation modulo three on $T$ lifts to an **integer** circulation $z$ on $T$ with the same residues and $`|z_e|\le2`$ on every edge. Choose representatives $`a_e`$ in $`\{0,1,2\}`$. Then $`a/3`$ has integer divergence. Round it to a vector $f$ of zeros and ones with the same divergence, fixing all zero entries. Indeed the fractional edges have no leaf, since one fractional entry alone at a vertex contradicts integer divergence. Around an undirected cycle of fractional edges add a signed multiple of the traversal until some entry reaches zero or one, keeping all entries in the unit interval. This preserves divergence and decreases the number of fractional entries. Finally $`z=a-3f`$ has the asserted properties.

Neither fact places a bound on the sizes of the contracted components. In particular, a real lift whose largest entry grows with the size of a component would be inadequate in the following estimate.

## Rank despite mixed witnesses

Keep the final $`T,H,X,Y`$. Take any vector $c$ with $`Xc=0`$ modulo three. Put $`c_i`$ on **both** $`x_i`$ edges and zero on both $`y_i`$ edges for every $`i\in I`$. This is a modular circulation on $H$. Take a bounded integral lift $z$ by the preceding argument. For each $`i\in I`$ let $`s_i`$ sum its entries at the four edges of this group. Then

```math
s_i\equiv 2c_i\pmod 3 .
\qquad (5)
```

Using parity here could lose every doubled contribution. The field of three elements keeps this coefficient nonzero whenever $`c_i`$ is nonzero.

For an edge vector $p$ write $`w_i(p)`$ for its sum on group $i$. For any nonnegative vector of degree one at each vertex of $T$,

```math
\sum_{i\in I} (2-w_i(p))_+\le\epsilon m .
\qquad (6)
```

Indeed bipartite matching decomposition applies as in [the clean argument](clean.md#a-disjoint-path-for-every-shattered-pair). For each perfect matching the positive deficit counts exactly the singleton groups in $I$. The same upper bound holds under convex combinations by convexity of the positive part. Extra uses in some groups cannot cancel deficits elsewhere.

Let $p$ be the average of the $Q$ listed matchings. It is at least $`1/Q`$ on every edge of $T$. Since the list is pure, $`w_i(p)\le2`$. The oriented circulation $z$ has sum zero around every physical vertex because all edges have the same orientation relative to each shore. Hence

```math
p^+=p+z/(2Q),\qquad p^-=p-z/(2Q)
```

are nonnegative unit-degree vectors. For $`c_i\ne0`$, (5) gives $`|s_i|\ge1`$. At least one of $`w_i(p^+),w_i(p^-)`$ is at most $`2-1/(2Q)`$. Apply (6) to both vectors and add to get

```math
|\{i:c_i\ne0\}|\le4Q\epsilon m .
\qquad (7)
```

Every subspace of dimension $d$ has a vector nonzero on at least $d$ coordinates. Project onto a set of $d$ independent coordinates and prescribe ones there. Thus (7) bounds the nullity of $X$ by $`4Q\epsilon m`$ over the field of three elements.

## Reading paths from rank

Delete the at most $`m/4`$ bad rows. The common remaining matrix has rank at least

```math
|I|-4Q\epsilon m-m/4
\ \ge\ \big(3/4-(2+4\cdot258)2^{-16}\big)m
\ \gt\ m/2 .
\qquad (8)
```

A nonsingular square minor of this rank has a nonzero permutation term. We get that many **different groups and different components**, with a nonzero entry of both $X$ and $Y$ at the assigned pair. In the physical component there is therefore an endpoint of some $`x_i`$ edge and an endpoint of some $`y_i`$ edge. Join them inside that connected component, using a single vertex if they coincide. The paths are vertex-disjoint by construction.

All auxiliary edges were used for physical connectivity only. Nothing requires that these paths themselves be allowed matching substitutions or that a fixed representative of each name work for all inputs.
