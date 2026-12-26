# Exponential literal cost inside a single monotone decision

One restriction occurs in three places. An increasing decision version of the tournament control, HALF-CLIQUE and K3 all contain the OR of many independent two-bit ANDs. This forces exponential support and exponential coefficient mass for each decision. The restriction itself costs one fewer gate than it has inputs, with no negations. The two costs do imply lower bounds on distinct physical gates, but the implication below is logarithmic in certificate cost.

## Two prices, with and without semantic certificates

For a Boolean output $f$ and color $`b\in\{0,1\}`$, represent the indicator of that color on **every** input by

```math
[f(x)=b]=\sum_{C} c_C C(x), \qquad
T=\#\{C:c_C\ne0\},\qquad M=\sum_C |c_C|. \qquad (1)
```

A cube $C$ fixes any subset of input literals in either polarity. Include the empty cube. Remove contradictions and merge identical cubes before charging. Allow arbitrary real coefficients and degree. Use $`T_b(f), M_b(f)`$ for the two separate minima. These are exact generalized sparsity and weight. In the **sound** version each surviving cube must itself force color $b$. Write $`T_b^s,M_b^s`$. For an increasing function, a sound one-cube contains the positive literals of some minterm, by testing it with all unspecified bits zero. The analogous zero-cube statement follows by setting all unspecified bits one. Thus sound sums allow any refinements and complete redistribution across valid witnesses. There are no auxiliary coordinates, randomness, promises or fixed implementations in (1).

Restrictions by constants and distinct free coordinates preserve each representation and cannot increase either bill. Contradictions disappear. A group of terms becoming identical has one summed coefficient with absolute value at most the sum of the old magnitudes. Soundness survives on the restricted function. Allowing arbitrary cubes in the lower bound handles even cancellations on the wrong color.

## The tournament control and its limitation

On $h$ labels with one independent comparison per unordered pair, [the selector](https://github.com/amcnamara/research-complexity/blob/efbd00bbcf3cc963d3e4cef994fed565e2feb46a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/selector.md) returns a vertex winning every comparison or a directed triangle. Specifically take the last vertex beating all its predecessors. If it loses to a later vertex, take the first such one. This later vertex loses to a predecessor, who in turn loses to the chosen vertex. Shared prefixes and suffixes cost $`O(h^2)`$ gates for a binary answer. One flag per answer costs $`O(h^3)`$. These are multiple outputs. The disjunction of all witnesses on **tournaments** is constant one, whose unrestricted literal cost is one.

In the original static identity every term must refine one of those witnesses. With $`L=\log_2 h`$, the [later review](https://github.com/amcnamara/research-complexity/blob/3ea46ef2d1480e6d754ac92f6c79df35fd3e2c9f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-thirteen/review.md) and [integer upper construction review](https://github.com/amcnamara/research-complexity/blob/56464b631f16faf61c752bee85b0ce4d15356ea7/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-two/review.md) give $`\log_2 M_{\min}=L^2/2+O(L\log L)`$ for exact equality. This supersedes the mass comparison in the [original transfer](https://github.com/amcnamara/research-complexity/blob/c6293d23c3588c10b6b495983f92ca9b4f6e848a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/transfer.md). Its separate restriction argument gives $`\log_2 T_{\min}\ge L^2/4-O(L^{3/2})`$. Large mass alone permits a few large coefficients. Neither estimate is needed for the new lower bounds.

For a **single** increasing output use independent inputs $`z_{ij}`$ for every ordered pair of distinct vertices. Define $R$ as the OR of all full outward stars and directed triangles using positive inputs. This changes the domain to all directed graphs with $`h(h-1)`$ independent bits. The circuit is exact even with both or neither direction present. Put $`t=2\binom h3`$. A direct binary circuit has $`h(h-2)+2t+(h+t-1)`$ gates, all positive. A sound one-cube must contain all arcs of a star or triangle. Substitution of complementary literals on opposite arcs thus maps any sound one-sum to the old static identity at no greater cost. This last argument would fail for arbitrary cubes. The next restriction proves much more, including for them.

## One array of pairs

Let $`a,b'`$ be positive integers, $`d=ab'`$. Consider independent Boolean arrays $X,Y$ of shape $`a\times b'`$. The non-disjointness function is

```math
G_d(X,Y)=\bigvee_{i,j}(X_{ij}\land Y_{ij}).
```

Use three disjoint parts of sizes $`a,b',a`$ with vertices $`A_i,B_j,C_i`$ respectively. Keep the arcs from $`A_i`$ to $`B_j`$ and from $`B_j`$ to $`C_i`$ as $`X_{ij}`$ and $`Y_{ij}`$. Fix the matching $`C_i\to A_i`$ to one and all remaining arcs to zero. No vertex can beat all the vertices of the preceding part. A directed triangle uses the matching, hence a common row, and a single middle vertex, hence a common column. Conversely every hit forms a triangle. This restricts $R$ to $`G_d`$.

For an undirected graph on $w$ vertices with threshold $`k=\lceil w/2\rceil\ge3`$, take

```math
p=w-k+3,\qquad a=\lfloor p/4\rfloor,\qquad b'=p-2a,\qquad
d=a b'=w^2/32+O(w). \qquad (2)
```

Use the same pairs as undirected edges, one edge bit each. Adjoin $`k-3`$ universal vertices, including every edge between them. The three parts are independent sets. A clique of size at least $k$ must use every universal vertex and exactly one vertex in each part. The matching forces the same row again. Conversely the three vertices at any hit together with all universal vertices form such a clique. This fixes exactly $`Q-2d`$ of $`Q=\binom w2`$ bits. There is no identification of inputs. It works directly for native HC on triangular lengths.

In [the shared K3 family](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/negation-bounds.md), take the two recursive branches to all ones and all zeros, respectively. The nonconstant increasing seed takes these respective values, and ternary majority preserves them within each branch. The output equals its HC input. Fix padding arbitrarily. For $`w=\lfloor\sqrt{n/8}\rfloor`$, (2) gives $`d=n/256+O(\sqrt n)`$. The argument uses no monotone lower bound on the seed and no assumption about the circuit that computes the output.

## Exact support and mass, separately

For $`d\ge1`$ the four respective minima in (1) **all** equal $`2^d-1`$ on color one of $`G_d`$, and $`2^d`$ on color zero. For the one upper bound expand $`1-\prod_i(1-X_iY_i)`$ after flattening the arrays. Every term contains a hit. For zero partition each missed pair by $`\neg X_i`$ or $`X_i\land\neg Y_i`$ and take products. Both lists are sound with unit magnitudes. The one-list generally overlaps.

For the lower bounds reuse the [two-bit tensor calculation](https://github.com/amcnamara/research-complexity/blob/43d336757055c7b1b705923735faf2d61f464eb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/choices.md) for disjointness $`D=1-G_d`$. With row and column words in binary order, set

```math
D=\begin{pmatrix}1&1\\1&0\end{pmatrix}^{\otimes d},
\qquad
Y_*=\begin{pmatrix}0&1\\1&-1\end{pmatrix}^{\otimes d}.
```

Their product is the identity. Every cube is a rank-at-most-one matrix, forcing at least $`2^d`$ terms for $D$. The entrywise pairing of $`Y_*`$ with each cube has magnitude at most one, since the single-pair factor sums to zero or a unit up to sign on every subrectangle and a cube factors across pairs. The pairing with $D$ is $`2^d`$ by the trace. This proves the independent mass bound. From an arbitrary representation of $`G_d`$, subtract it from the empty cube. This costs at most one extra term and one extra unit of mass for $D$. The resulting one-side lower bounds therefore allow any amount of cancellation, including after restriction. This proof is about exact representations.

Thus K3, HC and the directed control all have $`2^{\Theta(N)}`$ cost in each measure on both colors, where $N$ is their respective full input length. Use (2) for the first two, the same part sizes with $`p=h`$ for the third, and the point table for each upper bound. Yet $`G_d`$ uses exactly $d$ ANDs and $`d-1`$ ORs in the direct construction. All $`2d`$ inputs are essential. Even a DAG needs at least $`2d-1`$ binary gates by connectivity of the output cone. Every unary gate adds one vertex and at most one wire to that count.

## What does transfer to physical gates

Consider **any** binary AND/OR and unary NOT DAG for the same output $f$. Let $o$ count distinct ORs, $a_0$ distinct ANDs and $u$ distinct NOTs other than direct complements of inputs in its cone. Count every NOT, including input complements, toward the cap $q$ and the size. Wires, constants and fan-out are free. No depth bound is assumed. Then

```math
\max(T_1(f),M_1(f))\le 3^o 2^u,\qquad
\max(T_0(f),M_0(f))\le 3^{a_0} 2^u. \qquad (3)
```

For the first inequality apply the [backwards sweep](https://github.com/amcnamara/research-complexity/blob/653f65cca3f4a8d376e01aa70f9dfea1cbababa2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/gates.md) starting with just the output. Maintain a signed sum of products of earlier wires. In reverse topological order collapse repeated occurrences of the same wire in a product by idempotence. Substitute $xy$ for AND, $`x+y-xy`$ for OR, $`1-x`$ for internal NOT and a negative literal for a direct input NOT. Each gate increases both costs by at most its indicated factor once, irrespective of the number of paths. The second inequality uses the dual DAG obtained by interchanging AND and OR and swapping constants, leaving NOTs intact. Its output is $`1-f(\bar x)`$. Flipping all input names in its literal list preserves both costs. For negation-free circuits the respective lists are sound because each positive substitution forces the event it expands. No soundness of (3) is assumed in the general case.

Taking only the unrestricted minima, **every redesign** for either graph decision or K3 satisfies

```math
o\log_2 3+u\ge\log_2(2^d-1),\qquad
a_0\log_2 3+u\ge d. \qquad (4)
```

At logarithmic NOT caps this forces linearly many gates of **each** binary kind. An implication from the exponential literal costs alone to superpolynomial circuit size already fails for the direct positive circuit for $`G_d`$. The relation on tournaments supplied a test, but these conclusions use one exact Boolean output throughout (1)–(4). No K3 budget has been raised.
