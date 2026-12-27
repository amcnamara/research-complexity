# Why the rank of one correction can be as large as the answer

Use [the notation and filters in the gap argument](gap.md). For $`2\le k\le r`$ there are binary circuits of degree $`O(d)`$ and polynomial size with the all-input representation (1), even using span one, that exhibit two limitations of the path test.

* A circuit **zero on the entire sparse promise** can have individual matrices $`M_A`$ in (2) equal to the full identity on a large terminal alphabet. This happens simultaneously for a family of displaced paths and for many choices of $A$ in each placement. Here $`|A|=\Theta(d/k)`$ and the binary rank is $`Q^{\Omega(d)}`$.
* A different circuit gives the **correct sum** in (2) on every one of these tests, yet makes an error on a single compatible one-hot input.

The first shows how much can be lost by summing individual ranks, even when gate count is charged. The second distinguishes the evaluated identity from the original coefficient constraints. Neither circuit computes the sparse grid.

## A table can carry several independent labels

Take $`2\le t\le k`$ and the largest even $n$ such that $`tn+(k-t)\le Q-1`$. Use a default edge label zero and number the others starting at one. For the parameters below $`n\ge Q/(2t)`$ for all sufficiently large $r$. On an internal path table with coordinates $`x_u`$, use $t$ disjoint pools of $n$ nondefault labels each, written $`(i,j)`$, and a disjoint padding set $B$ of $`k-t`$ further labels. For $`\alpha\in[n]^t`$ write

```math
 p(x)=\prod_{u\in B}x_u,\qquad
 f_\alpha(x)=p(x)\prod_{i=1}^t x_{(i,\alpha_i)}.
```

The product $`f_\alpha f_\beta`$ uses $k$ distinct bits for equal indices and more than $k$ for unequal indices. Thus, writing $U$ for the all-ones matrix of side $`n^t`$ and $I$ for its identity,

```math
 \big[H_x(f_\alpha f_\beta)\big]_{\alpha,\beta}=U+I,\qquad
 \big[(J_x+H_x)(f_\alpha f_\beta)\big]_{\alpha,\beta}=I .
 \qquad (6)
```

In particular $`(U+I)^2=I`$ since $n$ is even and the field is binary. The same effect occurs with no padding when $`t=k`$. The large local rank in (6) comes from the dependence on the whole table, although evaluation before filtering has rank one or zero.

Use two shared vertices, with tables $`x,x'`$, in two consecutive rows between the terminal rows. Let $`z_{i,j},w_{i,j}`$ be the terminal bits for start and end number $i$ carrying label $j$. The three factors for this group of $t$ paths are

```math
 \begin{aligned}
 F(z,x)&=p(x)\prod_{i=1}^t\sum_{j=1}^n z_{i,j}\, x_{(i,j)}, \\[0pt]
 G(x,x')&=p(x)p(x')\prod_{i=1}^t\sum_{j=1}^n x_{(i,j)}\, x'_{(i,j)}, \\[0pt]
 K(x',w)&=p(x')\prod_{i=1}^t\sum_{j=1}^n x'_{(i,j)}\, w_{i,j}.
 \end{aligned}
 \qquad (7)
```

Each factor uses at most two adjacent rows. When the terminals are pinned to $`\alpha,\beta`$ and their on/off bits are selected by $J$, the product becomes

```math
 f_\alpha(x)\left(\sum_{\gamma\in[n]^t} f_\gamma(x) f_\gamma(x')\right) f_\beta(x').
```

Hence either two high filters or two positive sparse filters $`J+H`$ give the identity by (6). For fixed interior settings the matrix in the terminal indices still has rank at most one. All three factors together use $`O(tn+k)`$ binary operations, by the factored formulas (7), and degree at most $`2t+4k`$. There is no enumeration of $`n^t`$ terminal vectors in the circuit.

## A family of displaced tests

Let $`r\ge12`$, $`b=\lfloor r/6\rfloor`$, $`t=\min(k,b)`$ and $`g=\lfloor b/t\rfloor`$. Use a $b$ by $b$ array of tiles of side six. In each tile row choose a common starting row offset in $`\{0,1\}`$, choose any $gt$ tile columns, and in each chosen tile independently choose a starting column offset in $`\{0,1\}`$. From each resulting start go three edges down and then three right. The $`m=bgt`$ paths are vertex-disjoint. Their starts and ends differ by at least two in **both** coordinates, even across tiles, since start coordinates have residues zero or one modulo six and end coordinates have residues three or four. Thus horizontal and vertical span-one bands each separate the terminals. There are $`m=\Theta(d)`$ paths since $`gt\ge b/2`$. Include also all transposed layouts.

In a placement, order the paths within each tile row by column and group them consecutively in sets of $t$. In each group choose any one of its $t$ paths. Use the first and second internal vertices of that path as $`x,x'`$ in (7), for the whole group. For transposed placements transpose all factors. Use the actual full table bits specified by the path tuples in [the test](gap.md), with all off-path labels zero. Use terminal indices $`1,\ldots,n`$ and retain all $Q$ possible equal-label coordinates at every internal vertex. Each placement is an ordinary grid restriction. Only the terminal submatrix is restricted to the smaller alphabet. Its true evaluated rank is $`n^m=Q^{\Omega(d)}`$.

Take a product of (7) over the groups. Multiply in one bit for every unused vertex, meaning the all-default tuple off the paths and the equal-label tuple with label one at each unused internal vertex. These extra factors have value one after $J$ or $`J+H`$, and zero after $H$. All of these expressions are functions of the original grid tables.

**Why a fixed sum can handle random displacement.** Distinct placements have distinct sets of oriented terminal tuples, ignoring the specific nonzero labels. In the horizontal construction the starts use just the downward edge and the ends just the leftward edge. In the transposed construction these directions are rightward and upward. Within either orientation the starts determine all paths. At the test for any one placement, a different placement needs at least one terminal direction at a vertex where that singleton direction is unavailable. An internal vertex allows two incident edges bearing the same nondefault label or the default tuple. Unused vertices allow only the default tuple. Consequently the other placement vanishes even before any filtering, including when some on/off bits are zero.

## Two controls

**Zero on the sparse domain.** For each placement and choice of the shared pairs, replace the filler bit at the *first* internal vertex of another path in the first group by a product of $`k+1`$ distinct equal-label bits there. Choose that other path deterministically, for example the first available one. There is one since $`t\ge2`$. Call this vertex $`v_0`$. The replacement forces zero on the promise, and both $`H_{v_0}`$ and $`J_{v_0}`$ on this factor give one. Sum these products over all placements and all choices of the shared pairs.

Fix a placement and one such choice. Let $A$ consist of exactly the two shared vertices of each group. Terminal directions eliminate the other placements. Every different choice of shared pairs leaves the second shared vertex of some selected pair with only a filler bit, so $H$ kills it. For the unique remaining product the two high filters give an identity in each group. All other vertices contribute one. Thus $`M_A`$ is the identity of side $`n^m`$ on this test. The same calculation gives the same identity for $`A\cup\{v_0\}`$. The two terms cancel. More generally each original product cancels in the full expansion because $`(J_{v_0}+H_{v_0})`$ gives zero there. This argument separates the rank of individual corrections from the rank after their sum.

**Correct summed test, incorrect sparse computation.** Keep one deterministic choice of shared pairs per placement, retain the ordinary filler at every unused internal vertex and sum over placements. Every test now gives the full identity of side $`n^m`$ after all the $`J+H`$ filters by (6). In this assertion $J$ alone acts at noninterior vertices. Nevertheless, on any one-hot input from the placement with label one throughout its paths and default elsewhere, the true grid value is one. Each $F$ needs $k$ distinct bits of a shared table enabled to be nonzero, so the circuit outputs zero. Even the simultaneous collection of these summed tests does not enforce sparse agreement.

**Costs.** For either control, an upper bound on both the number of products and $R$ is

```math
 2\left(2\binom{b}{gt}2^{gt}t^g\right)^b=2^{O(d)} .
```

There are $bg$ groups, $`t\ge k/12`$, and $`|A|=2bg=\Theta(d/k)`$. Relative to one bit per vertex, each group replaces $`2t+2`$ factors by degree at most $`2t+4k`$. Including the extra $k$ at $`v_0`$ when used, the output degree is at most $`d+bg(4k-2)+k=O(d)`$. Both displayed high sets fit the syntactic budget, and a nonzero projection also forces the corresponding actual degree by the support count in (2). Each product costs $`O(d+bg(tn+k))`$ binary gates, including the work inside bands. The entire sum has polynomial size in $Q$ at the specified alphabet scale. The horizontal construction alone works with only horizontal bands. Including the transposes gives one sum with both directions. This is a limitation of estimating (2) term by term under arbitrary band dependencies, even with a polynomial local gate budget. It gives no construction for the original sparse grid predicate.
