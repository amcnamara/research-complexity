# The degree obstruction already applies to the rows used by lifting

## Which pairs are actually used

In the [projection proof](bundle.md) Alice finally has exactly one wildcard in each logical bundle of $M=km$ ternary cells. The two selections choose the block and then the position in it, with binary letters everywhere else. Thus the same proof requires terminal correctness only on compatible pairs with **these** rows. The root and covers must still be full. The [earlier degree obstruction](rigidity.md) used the all-wildcard row, which is absent in this restriction.

Here the same impossibility for charged subdivisions holds even requiring the decoder only on this smaller set, when the connected loopless source graph is **three-edge-connected**. This includes the [WIDTH graph](receivers.md). Keep the hypotheses $`M\ge5`$, $`M\gt D`$ and $`|K_v|\lt t`$ from [rigidity.md](rigidity.md), including the fixed list allowance for insertions and core vertices. No lower bound theorem is needed in this obstruction.

The essential point is local. On the inputs where a single insertion has to be correct, the first product must be a sum modulo two of two local functions and at most **one** common cell bit. In this argument the admissible bundle parities form an affine set containing every cycle direction. We prove the local assertion, then explain how it suffices.

## 1. A three-coordinate calculation

Take three ordinary ternary cells with Alice erasing exactly one and Bob unrestricted, subject to compatibility. Suppose the two parties each color their own words with one of three colors $0,1,2$ and every compatible pair has different colors. We use the bit indicating that the row color exceeds the column color. As in [rigidity.md](rigidity.md), this models the first product at a passing insertion.

**Row classification.** Either Alice omits a color or her coloring is a permutation of the three letters at a single fixed position. Here and below words use the letters zero, one and wildcard, regardless of how colors are numbered.

For each erased position $i$, its row-color set $`A_i`$ has size at most two. A Bob word specifying only $i$ sees all those rows. If $`A_i`$ has size two and $`A_j`$ contains a color outside it, the row color at $i$ must be a function of the letter at $j$ alone. In fact choose a row erasing $j$ with the outside color. Bob can specify just $i,j$, taking the $i$ bit of that row and an arbitrary bit at $j$. He sees the outside color and all rows erasing $i$ that match the chosen $j$ bit. They can use only one color.

If two varying sets $`A_i,A_j`$ were different, the corresponding colors would depend nontrivially on $j,i$ respectively. The third set cannot vary, since one of these functions would then have to depend on that third letter alone as well. If the third set is constant, choose one color from each varying set to give all three colors together with that constant. This is possible since they are distinct pairs. The two choices can be realized independently at a full column, impossible. Thus all varying sets use the same pair. If there are none, a full column already sees all colors used by the rows. If all three colors occur there must therefore be a varying set and a constant outside the varying pair at position $i$. Each varying set reads just $i$. Two outside positions cannot occur by the dependence just proved. Nor can the third set be constant inside the pair, since some full column would see all three colors. Both varying sets must read the same function of $i$, again by full columns. This proves the classification.

If Alice omits a color, the comparison on the compatible pairs is separated XOR. Give each row its comparison against a fixed omitted color. A column seeing both row colors must itself have this omitted color. A column seeing only one row color can adjust by a local bit. This works also for a single row color.

Now take a full binary word $z$ and $z'$ differing just at $i$. Let $`j\ne i`$. The following is a six-cycle with three rows and three columns, shown in visiting order. Write $`X_j(z)`$ for erasing $j$ and $`Y_j(z)`$ for keeping just $j$.

```math
X_i(z),\quad z,\quad X_j(z),\quad Y_j(z),\quad X_j(z'),\quad z',\quad X_i(z).
```

The comparison sum on the cycle is zero for the separated case. In the permutation case it is one precisely for the position $i$ being read. Indeed if the read position is $i$, each full column sees the wildcard color and the color of its own letter there, so its color is forced to be the remaining one. These two column colors differ. The middle column sees both binary row colors and must use the wildcard color. Thus the six distinct edges of the two-part color graph with unequal colors are traversed, three in each comparison direction. If the read position is elsewhere, the two full column colors coincide and the two rows erasing $j$ have equal color, giving sum zero.

[macro.py](macro.py) exhausts all 531,441 colorings of the 12 rows. Of the colorings extendable to columns, 12,285 omit a color and 18 use all three. The latter are the 18 specified permutations and give 1,152 cycle checks including possible middle-column choices. Run `python3 -B macro.py` here.

## 2. Writing a general insertion as local terms and a selected function

All sums of bits in the remaining argument are in $`\mathbb F_2`$. Index bundles by logical edges. A selector $J$ chooses one physical position per bundle. Write $`z_J`$ for the bits at those positions and $Jr$ for placing the vector $r$ there and zeros elsewhere. A row is $`X_J(z)`$, erasing the selected positions. Use $`Y_J(z)`$ for the partial column keeping just those positions, also writing $`Y_J(w)`$ when supplied just the selected vector $w$. More generally $`Y_L(z)`$ keeps a specified union of positions $L$.

Let the allowed logical words be $`T=t_0+U`$, a nonempty affine set, and let $S$ consist of full binary words with bundle parity vector $`\pi z\in T`$. In the application $T$ requires specified source vertices to be correct, and $U$ contains every cycle of the source. Suppose the insertion passes on all pairs compatible at a word of $S$ with one erasure per bundle on the row side. On this domain let $h$ be its first product. It is a comparison of ternary colors, so it sums to zero on every rectangle of four allowed pairs.

We first show that there are local terms $u,v$ and functions $`f_J`$ such that

```math
h(x,y)=u(x)+v(y)+f_J(z_J),\qquad x=X_J(z).
\qquad (1)
```

For each selector put

```math
c_J(z)=h(X_J(z),z)+h(X_J(z),Y_J(z)).
```

For fixed $J,K$, the sum $`c_J(z)+c_K(z)`$ depends only on $z$ on $`J\cup K`$. To see this, the rectangle with rows $`X_J(z),X_K(z)`$ and columns $`z,Y_{J\cup K}(z)`$ allows us to replace both full columns by the latter partial column. For two words agreeing on the union, compare the rows erasing $J$ from each word at columns $`Y_J`$ and $`Y_{J\cup K}`$. These are the same two columns for both words, and all four pairs are allowed. The rectangular sum preserves the row difference of the two columns. Likewise for $K$.

Denote this function on the union by $`d_{JK}`$. It is defined at every possible assignment there because there is room in each bundle to complete its parity. For any three selectors,

```math
d_{JK}+d_{KL}+d_{LJ}=0
```

as functions on the **entire** binary cube, since at most three positions per bundle occur and every assignment there extends into $S$. It follows that $`d_{JK}=t_J(z_J)+t_K(z_K)`$ for suitable functions of the separately selected positions. Here are the details. Expand in unique multilinear polynomials over $`\mathbb F_2`$. For each monomial support $A$, its pair coefficients are of the form $`a_J+a_K`$ by fixing a reference selector in the three-term identity. Coefficients for supports using more than two letters in any bundle vanish. Otherwise pick a selector $L$ avoiding $A$ entirely. If $J$ does not contain $A$, its union with $L$ still misses a member of $A$, so $`a_J=a_L`$. Shift all $`a_J`$ by this common bit. The remaining coefficient at $J$ is zero unless $`A\subseteq J`$. For the empty support no shift is needed. This proves the assertion.

Consequently $`v(z)=c_J(z)+t_J(z_J)`$ is well defined at full columns in $S$. At any partial column $y$ occurring in the domain define

```math
v(y)=h(x,y)+h(x,Y_J(z))+t_J(z_J)
```

using an allowed pair $`x=X_J(z),y`$. The rectangle identity gives independence of $x$ for fixed $J$ by comparing at $y$ and the column keeping just $J$. To compare two possible selectors use the same full extension $z$ of $y$ in $S$ and the rows erasing those selectors. Both are allowed because $y$ specifies every position of either selector. The rectangle at $y,z$ and the full-column identity give independence of the selector as well.

Finally, for fixed $J$, rows $x$ versus minimal columns $`Y_J(w)`$ are allowed exactly when $w$ lies in the coset of $U$ determined by $`t_0`$ plus the parities of the binary entries of $x$. These pairs form disjoint complete rectangles, indexed by cosets. On each such rectangle the four-corner identity gives $`h(x,Y_J(w))`$ as a sum of a row term and a function of $w$, by fixing a reference row and column. Absorb $`t_J`$ into the latter function to obtain (1).

## 3. Which selected functions can occur

For $`r\in U`$ define

```math
D_r(J,w)=f_J(w)+f_J(w+r).
```

This is identically zero for $r=0$. For nonzero $r$, take any $`z\in S`$ with $`z_J=w`$, put $z'=z+Jr$ and use a second selector $K$ disjoint from $J$. Just as in the three-coordinate calculation, take the six-cycle

```math
X_J(z),\quad z,\quad X_K(z),\quad Y_K(z),\quad X_K(z'),\quad z',\quad X_J(z).
```

By (1) its comparison sum is exactly $`D_r(J,w)`$. All local terms cancel, as do the terms at selector $K$.

**Three disjoint selectors.** Choose any third selector $L$ disjoint from both. Regard $J,K,L$ as the three positions in section 1. At each position use two possible vectors of binary letters, the corresponding part of $z$ and that vector plus a chosen nonzero direction from $U$. The directions may differ between positions. Use $r$ for $J$. An erasure at a position means erasing the entire selector on that side. Off these three selectors give both parties the fixed bits of $z$. Compatible pairs on the three-position problem now give allowed pairs of the original problem, since sums of the chosen directions remain in $U$. In the displayed cycle its middle column $`Y_K(z)`$ can be replaced by the column keeping the outer fixed bits as well as $K$. Indeed the two affected rows are compatible with both columns so their four-corner sum vanishes. This makes it precisely the cycle in section 1.

Two consequences follow.

1. If $`D_r(J,w)=1`$ then the full columns $z,z'$ have different colors, by the permutation case in section 1.
2. Two disjoint selectors cannot each have a nonzero difference, even for different directions and different selected words. Otherwise choose $z$ realizing both selected words, possible by disjointness and parity completion. Use the two specified directions and either one for the third selector. The three-position calculation would require reading two different positions.

**Local dependence.** The value $`D_r(J,w)`$ depends only on the pairs $`(J_e,w_e)`$ at logical edges $e$ with $`r_e=1`$. To prove this first take selectors $J,J'$ agreeing on that support and disjoint elsewhere. Realize any two selected vectors agreeing on the support in one $`z\in S`$. The change to $z'$ is the very same physical flip for both. Choose $K$ disjoint from both selectors. If one difference is one, the full column colors differ, so the two rows $`X_J(z),X_{J'}(z)`$ seeing both columns have the same color, the remaining one. This makes the two cycle sums equal. If neither is one they already agree. The general case follows by inserting a selector agreeing on the support and avoiding both outside, with the same bits on the support. At least five available positions per bundle suffice for all of these choices.

**Splitting a difference into single-position functions.** Fix $r$ and take any $`s\in U`$. The identity

```math
D_r(J,w)+D_s(J,w+r)=D_{r+s}(J,w)
```

splits $`D_r`$ as a sum of two functions of disjoint groups of its arguments. Indeed fix all pairs $`(J_e,w_e)`$ outside the support of $r$. The second term then sees only the intersection with the support of $s$, and the right term sees only the complementary part of the support of $r$. This is an identity on the full product of the arguments. Any two distinct edges in the support of $r$ can be separated by such a split. There is a cycle through the first avoiding the second, since deleting both leaves a connected graph, and its indicator belongs to $U$.

Hence $`D_r`$ is a constant plus a sum of individual functions of $`(J_e,w_e)`$ for edges in its support. To see this directly, changing one argument has a difference independent of every other argument by a split separating that pair. Telescope from a fixed base word, changing one argument at a time.

The identity $`D_r(J,w)=D_r(J,w+r)`$ now says that the change of the individual function on flipping $`w_e`$ is constant in $`J_e`$ for each $e$. If any such constant were one, every selector would have some nonzero difference by varying that bit. This contradicts consequence 2. Thus only dependence on the chosen positions remains.

If two individual position functions varied, choose two positions of opposite values at each of these two edges. On every other edge choose two different positions with equal values, possible since $`M\ge3`$ and the functions are binary. Assign opposite choices at each edge to two disjoint selectors. Their sums agree since they differ in exactly two function values, and by exchanging the choices at one of those two edges both sums can be made one. This again contradicts consequence 2. A constant one is impossible for the same reason. Thus each nonzero $`D_r`$ is precisely the indicator that a selector uses **one specified position** in a bundle in the support of $r$. There can be only one such position, since two allowed positions would give disjoint choices. Across all $r$ the specified position must be the same, again by consequence 2.

It follows that either every difference vanishes or there is one fixed physical coordinate $i$ in a logical bundle $e$ such that

```math
D_r(J,w)=r_e[J_e=i].
```

Indeed if $`r_0`$ gives a nonzero difference, every direction with zero at $e$ has zero difference. Adding such a direction to $`r_0`$ preserves the difference by the displayed identity. Subtracting the physical common bit $`z_i`$ in (1) therefore makes every selected function constant on each coset of $U$. When Alice did not erase that bit she knows it herself, and when she did it is $`w_e`$. Alice knows the selector and the allowed coset from her binary background, so these coset constants can be absorbed into her local function. This proves the claimed decomposition.

## 4. Global contradiction

As in [rigidity.md](rigidity.md), at each insertion use the logical words making its list correct. These form a nonempty affine set containing all cycle directions in its translation space. Use the decomposition to define formal opposite wire values on **all** compatible pairs with the required rows, agreeing with the true wires where the list is correct. Extend the local terms arbitrarily beyond the domain of the lemma.

At a core vertex $v$ the formal defect has the form $`U_v(x)+V_v(y)+\lambda_v\cdot z`$ with at most $D$ nonzero coefficients. This must vanish above all logical words making $`K_v`$ correct. Evaluate the six-cycle in section 3 for any selector $J$ and any logical cycle $r$. The six local terms on each side cancel, while the common-word contribution sums to $`\lambda_v\cdot Jr`$ because three pairs have each of $z,z'$. Thus $`\lambda_v\cdot Jr=0`$. Every logical edge lies on a cycle. Varying the selected position for that edge alone shows all coefficients within its bundle are equal. The size bound $`D\lt M`$ forces them all to be zero.

The remaining separated terms agree throughout one connected compatibility graph for this $v$. To verify connectivity, every row or column occurring on the allowed pairs connects to a full column in $S$ through a row at a common completion. Two full columns can be joined by taking disjoint selectors $J,K$ and an intermediate full word in $S$ agreeing with the first on $J$ and the second on $K$. Such a word exists by parity completion. Full columns agreeing on $J$ connect through their respective rows erasing $J$ and their common column keeping just $J$. The argument at $K$ is identical.

Finally choose any compatible pair with one wildcard per bundle on each side, at different positions. Each of its two partial words individually extends to an allowed truth word for each $v$, since a free bit per bundle suffices. On the column side choose a selector among its specified entries to construct an incident row. Thus both words lie in the indicated component for every $v$, forcing all formal defects zero on the same pair, contrary to odd charge.

This excludes fixed-list input transfers into the charged subdivisions even with the smaller correctness requirement actually used by the one-wildcard proof. It does not cover further restrictions on which passing pairs require answers, or general DAG simulations. The proof is by hand apart from the stated finite check.
