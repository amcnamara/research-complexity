# Adversarial elimination on the same order

Use any fixed graph satisfying the full crossed test of [equations (1)–(4)](transfer.md), with balanced $`t,p,q`$ and counting cost $`G\le C aL`$, where $`a=tp`$ and $`L=\lceil\log_2 n\rceil`$. Fix constants $`0\lt\beta\le1`$ and $`0\lt\gamma\lt1`$. A positive fraction of the independent tie equations may be chosen after seeing the point and the graph. Even those equations must continue receiving many distinct active sources after an arbitrary small fraction of all comparisons have been eliminated.

## Statement

For some positive $`\delta,\alpha,c`$ depending only on these constants and balance, the following holds for all sufficiently large sizes. Fix a public menu of at most $`2^{\delta aL}`$ choices for the original graph. A choice can specify a topological order and gap orientations, as well as any additional supplied signs on *any number* of named gates. Use a choice on an order only when its stated signs are correct. With a singleton menu one need not supply any signs at all.

On all but a $`2^{-c a}`$ fraction of orders, **every** sequence of choices below has the stated cost.

1. Select any applicable menu entry and supply also the signs of an arbitrary set of at most $`\delta aL`$ original labels. Substitute all supplied strict gates by (3), retaining the tied gap equations. One can use a prescribed reordering of the survivors determined by the entry and this extra set with its signs, respecting triangularity. An arbitrary further ordering chosen after seeing the point is not free.
2. Take any group of tied rows with at least $`\beta d`$ independent projected equations in (4), $`d=t(q-1)`$. For each row choose an interval of at most $`k\le n^{1-\gamma}`$ surviving labels ending there. These choices can be arbitrary functions of the point and need not be in the menu.
3. Form $`Z,E`$ in (29) on those rows. Even with arbitrary common replacement slopes the cost in (30) satisfies

```math
            c_u\ \ge\ \alpha a .                                         \qquad (32)
```

In particular the earlier **strictly positive** labels include that many independent columns of $`Z`$. When $`p=q`$ the exception among tuples of permutations of positions $`0,\ldots,q-1`$ is at most $`2^{-c a L}`$ of those tuples, with constants adjusted if needed. The same claim applies to (16) for a partition and subtraction fixed by the description, using its selected-row rank instead of $`c_u`$. Each menu and graph have their own exception set. There is no assertion of a single order working against every redesign.

## Proof

For a contradiction take the uniform law on a set $`F`$ of exceptions. In the full-grid case suppose its relative size is at least $`2^{-c a}`$, so $`\Delta\le c a`$ in (31). In the permutation case suppose its relative size among permutations is at least $`2^{-c aL}`$. Then $`\Delta\le c aL+O(a)`$ because $`\log_2(q!)\ge q\log_2 q-O(q)`$ by integration. Fix a witness for each exception. Restrict to $`\lceil\beta d\rceil`$ independent rows, which cannot increase the cost.

The number of extra sets with their signs is at most $`\sum_{j\le m}\binom Gj3^j`$ for $`m=\lfloor\delta aL\rfloor`$. For $`1\le m\le G`$ weight the terms by $`(m/(3G))^j`$ to bound this by $`(3\mathrm e G/m)^m`$. For $`G\lt m`$ the trivial $`4^G`$ suffices. Thus the initial information costs at most $`O_C(\delta\log_2(2/\delta))aL`$ bits including the menu. The witness can choose its set with full knowledge of the point. No history is needed. Substitution is the unique forward solution on the eliminated labels for fixed remaining hinge values. Sequential substitution of the same strict choices gives exactly (3), including every induced interaction.

Apply the [tile correction after (30)](windows.md) to these rows with $`\tau=\lambda/L`$. The argument in (19) starts at their projected rank instead of $`d`$. Since $`c_u\lt\alpha a`$, the corrected spaces have total dimension at most $`4G`$, largest dimension at most $`4k`$ and

```math
 h_u\ge\beta d-\alpha a-2\lambda G/L,\qquad
 H_F(\mathcal H)\le
 O_C\left(\delta\log_2(2/\delta)aL+(1+\alpha a)L+\alpha aL/\lambda\right).
```

Here $`h_u`$ is their kernel rank in (31). All local words and starts needed at the *supplied pivots* are included. For (16) use (18)–(19) directly, with no tile factor. First fix $`\lambda`$ sufficiently small and bound $`\alpha`$ so $`h_u\ge\beta d/2`$.

Apply [the fractional price (31)](splits.md) with $`b_*=\lceil n^{1-\gamma/2}\rceil`$. The left side is at least a fixed positive multiple of $`aL`$ and $`kG L/b_*=o(a)`$. Choose $`\delta,\alpha`$ sufficiently small to put the information cost below a quarter of that lower bound. For the full grid the extra term is $`O(\sqrt c\,aL)`$ and for the permutations it is $`O(c aL+a)`$. Taking $`c`$ sufficiently small now contradicts (31) in both cases. The menu size and the set of exceptions were never assumed independent of the graph.

## Many disjoint groups of actual sources

Fix any good order, one valid entry and one projected tie basis there. Keep these same equations throughout. Strict substitution preserves the actual auxiliary gap rows of every remaining label by (3), so the basis stays independent. At each step use any group of at least $`\beta d`$ of these rows and any permitted intervals. Discard any columns whose original source slope on raw increments is zero. This preserves the representation of the actual correction, while restricting the candidate sets in (30) can only increase the minimum. Choose a minimum set among the remaining columns. It has independent columns because a dependent column could be dropped. Hence it contains between $`\alpha a`$ and $`d`$ remaining positive labels. Include all of these labels in the cumulative supplied set and substitute their **actual** strict choices. The replacement slopes in (30) play no role in this substitution.

At least $`\lfloor\delta aL/d\rfloor=\Omega(\log n)`$ rounds are possible starting with the menu alone. Each contributes $`\Omega(D)`$ previously uncounted maxima, for $`\Omega(D\log D)`$ different positive sources on this one order. The intervals can all have length $`\lfloor n^{1-\gamma}\rfloor`$ wherever there are enough surviving labels. The proof works for any such history because at each stage (32) quantified over the cumulative set. This avoids charging the order in which that set was built. If both orientations of the whole graph are included as two menu entries, one may run this test in either orientation at the same good point. Strict positive labels in one orientation are strict negative in the other when all slots are swapped.

The matrices after different stages include different induced paths. This conclusion gives no disjointness of those paths, no common loading matrix across stages and no right to count the same maximum twice. The same gate may serve every split of the variables into selector, left and right groups. In particular the number of disjoint sources still fits a counting-size budget.

## A conditional stretch bound on just a fraction of the ties

For $`H(T)=O(a)`$ on the full grid, take any $`d'_u\ge\beta d`$ independent projected ties, any allowed windows and $`R=\mathbb E c_u`$ on them. Revealing all required pivots in the proof of (30) costs $`O((1+R)L+kR)`$ bits beyond $`T`$ and leaves $`\bar h\ge\beta d-R`$. For $`G`$ polynomial, (31) therefore gives

```math
 R=O(a/(k+L))
 \quad\Longrightarrow\quad
 G=\Omega_\beta(aq/(kL)).                                                 \qquad (33)
```

At $`G\ge aq`$ the conclusion is automatic. The same reasoning works with (16). This differs from needing a simultaneous rank bound on every surviving gate. Finding the requisite low-cost group in an unrestricted graph is open.
