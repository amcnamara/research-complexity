# How many vertex neighbourhoods can differ?

Let $A$ have maximum degree at most a fixed integer $`a\ge1`$, and let $B$ have $d$ more edges on the same number $n$ of vertices, $`d\ge0`$. No upper degree bound is needed. For [the adjacent-degree question](height.md) take $`a=r+1`$. Set $`D=a+1`$. At any chosen depth $`1\le L\le n`$, either there is a positive binary separator of price $`n^{O_a(1)}`$ or there is a bijection of the vertices taking all but at most

```math
2d\left(D^L-a^L\right) \qquad (29)
```

to vertices with **identical rooted walk trees** through depth $L$. Here the children at every occurrence are all neighbours, allowing immediate return. The bijection also embeds every source tree in the corresponding target tree, with children mapping injectively to children. In particular, for $`d=O(\log n)`$ and $`L=\lfloor\alpha\log_D n\rfloor`$, $`0\lt\alpha\lt1`$, the number of exceptions is $`O(n^\alpha\log n)`$.

At **fixed** $L$, we can instead require actual isomorphic rooted induced balls of radius $`L-1`$ outside the same number of exceptions, at price $`n^{O_{a,L}(1)}`$ in the separator alternative. The same estimates apply to the permitted root bijections at anchored states if the matches there are required to pass the corresponding local comparisons. The gain in (29) is a bound on discrepancies summed over all matched vertices. A global isomorphism on the good vertices is not asserted.

## Positive tests at the root

For each source vertex $v$ and each physical vertex label $p$ compute a flag that the source walk tree at $v$ embeds in the input walk tree at $p$. At level zero all flags pass. At the next level OR over injections of the at most $a$ source neighbours into other physical positions. Require all indicated input edges out of $p$ and all flags for the corresponding child pairs from the previous level. This uses $`O_a((L+1)n^{a+2})`$ gates with sharing. It does not enumerate the tree. For the fixed-radius version require also a rooted embedding of the whole source ball of radius $L$, preserving its edges, by direct enumeration of injections on at most $`1+a+\cdots+a^L`$ vertices.

Evaluate this relation on the template $B$. If no bijection passes, take a Hall-deficient set of sources and count physical positions passing for at least one of them. Threshold at the size of the source set. This is a positive separator, since each lower vertex passes its own test, while an upper copy passes only at positions of neighbours in the relation. If matching is possible, **any** matching of these roots has the following bound. In [the pin elimination](height.md#a-stronger-condition-on-the-common-collection-of-pins), one can first delete a state with a failing pin using its flag at the pinned label. Thus every surviving offer together with the current pins passes. This costs only the one family of flags on the unchanged input. For just the unanchored conclusion no earlier elimination is needed.

## Cap the count one above the degree bound

For a graph $X$ put $`w_0(X,v)=1`$. Define $`w_{j+1}(X,v)`$ as the sum of the largest $D$ values $`w_j(X,u)`$ over neighbours $u$ of $v$, taking all neighbours if fewer. These counts are used only in the proof. They lie in $`[0,D^j]`$ at depth $j$ and equal the ordinary walk counts on $A$.

Along a rooted walk tree embedding through $L$ the counts of the two roots are ordered for all $`j\le L`$. For the induction use the images of the source children as one permitted selection. Moreover at $`j=L`$ the inequality is strict unless the two trees are isomorphic. If there is an extra child, it fits as well since there were at most $a$ selected children. It contributes positively, by walking back and forth along the incident edge. If the child map is onto but some pair of child trees differs, induction gives strictness at that pair. The spare place in the cap is essential here.

Let $`\Delta_j`$ be the sum of the target counts minus the sum of the source counts. The chosen pairing makes every difference nonnegative. The source degrees $`x_v`$ and matched target degrees $`y_v`$ are ordered too, with $`\sum_v(y_v-x_v)=2d`$. Write $`u_v,z_v`$ for the respective counts at level $j$. On the target, summing over all neighbours before capping can only increase the total. On the source all terms are taken. Thus

```math
\begin{aligned}
\Delta_{j+1}
&\le\sum_v(y_vz_v-x_vu_v)\\[0pt]
&=\sum_v\big((y_v-x_v)z_v+x_v(z_v-u_v)\big)\\[0pt]
&\le 2dD^j+a\Delta_j . \qquad (30)
\end{aligned}
```

Since $`\Delta_0=0`$ and $`D-a=1`$, induction gives $`\Delta_L\le2d(D^L-a^L)`$. Every unequal tree contributes at least one. For the fixed-radius version take the actual ball embedding. If any vertex of the source ball at distance at most $`L-1`$ has an extra neighbour at its image, follow a shortest source path to that vertex. Along this path the embedding of the ball supplies child injections through the remaining levels. The extra neighbour gives strictness, which propagates back to the root. If no such vertex exists, the neighbourhoods at these images are exhausted by the source neighbours. Lifting paths from the target root shows that the two induced balls of radius $`L-1`$ agree, including edges between boundary vertices. This proves both assertions.

Compare [Dell, Grohe and Rattan, ICALP 2018, section 3.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol107-icalp2018/LIPIcs.ICALP.2018.40/LIPIcs.ICALP.2018.40.pdf#page=6) for the walk tree interpretation of colour refinement. The argument here starts from one-sided embeddings obtained by positive gates. The capped recurrence uses the surplus even when the target has large degrees.

## Cancellation for bounded components

Suppose all components of $A$ have order at most a fixed $b$. For $`n\ge b`$, taking $`L=b`$ gives a polynomial separator or, after cancelling as many equal connected components as possible, residual graphs $`A_0,B_0`$ of common order

```math
m\le 2d\big((a+1)^b-a^b\big) . \qquad (31)
```

Indeed in a good rooted ball comparison the source component fits entirely within radius $`b-1`$. No target edge can leave its image by the exhaustion of neighbours in the proof. Thus at every good vertex the entire component types agree. For each type the number of good source vertices is at most the order of that type times the smaller of the two multiplicities. Summing proves (31). One need not assume that the vertex bijection respects a common choice of matched copies of a component. The finitely many smaller orders admit constant-size circuits for fixed $b$ by enumerating all lower copies when containment fails.

**Cancellation preserves containment.** Suppose $`A_0\sqcup H`$ embeds spanning into $`B_0\sqcup H`$. Identify the two copies of $H$ by a fixed isomorphism. From each vertex of $`A_0`$ follow the embedding, continuing through this identification while in $H$. The paths cannot repeat or collide by injectivity, so give a bijection to $`B_0`$. Adjacent vertices advance together since an edge cannot join the two parts of a disjoint union. Every step preserves their edge. The converse adds identity on $H$. The argument is valid for arbitrary component orders.

**The residual comparison is cheap.** When $`d=O(\log n)`$ and there is no containment, (31) gives a positive separator for $`A_0,B_0`$ using polynomially many gates in the *original* $n$. List the components of $`A_0`$ in any order. For each prefix and subset of the $m$ physical positions of the required total size, ask whether the components of the prefix can be placed there disjointly, preserving edges. The empty placement passes. OR over the injections of the last component into that subset, requiring its edges and the earlier bit on the remaining positions. This costs at most $`2^m(m+1)^{b+O(1)}`$ gates. The full bit accepts every lower labelling and rejects every upper one by cancellation. It also works after any fixed placement of the common graph is revealed at the outset.

One sufficient test for **hidden** common vertices is the following. Suppose no component of $`B_0`$ contains a copy of any component of $H$. Mark all vertices lying in some copy of a component of $H$ by positive enumeration. On the upper graph precisely $`|V(H)|`$ vertices are marked. On the lower graph at least as many are marked. A larger count separates. At equality recover both signs of the marks by thresholding away from each label and route the unmarked induced graph to the residual circuit. This covers the case of no such mixing on the upper side. A large shared type can also occur in the residue, so this condition need not hold.

### A precise remaining price comparison

Fix $r,b$ for the adjacent-degree question, and take $`a=r+1`$. Assume the set $`\mathcal T`$ of connected types with these degree levels and order at most $b$ is nonempty. Write $`Q=\bigsqcup_{F\in\mathcal T}F`$. For any fixed $`c\gt0`$ choose a fixed integer $`h\ge\max(1,1/c)`$. The polynomial question with lower component orders bounded by $b$, for all fixed logarithmic surplus constants, is equivalent to that question just on the following pairs.

```math
A_0\sqcup 2^{hz}Q,\qquad B_0\sqcup 2^{hz}Q,\qquad
0\le d\le z,\quad m\le 2d\big((r+2)^b-(r+1)^b\big). \qquad (32)
```

Use integer $`z\ge1`$ and disjoint copies for the multiples. The residual orders are $m$, their surplus is $d$, they have no common component type and no containment, and the components of $`A_0`$ are in $`\mathcal T`$. There is no component restriction on $`B_0`$. At order $v$ the surplus in (32) is at most $`c\log_2\binom v2`$ for large $z$.

For the reduction, if the Hall test fails to separate, cancel the common components as above. Take $`z=d+\lceil\log_2 n\rceil`$. The supply of each type in (32) covers its former common multiplicity, so the new pair can be obtained by adding exactly the same graph on both sides to the **original** pair. Noncontainment persists by cancellation, and order increases at most polynomially for each fixed surplus constant. Substitute the same fixed padding and zero cross edges in the new separator. This gives the required original separator with no additional gates. The reverse implication takes a subclass. No claim is made that the upper price on (32) follows from the small residual price. Deciding how to remove the common copies when the labelling is entirely unknown is exactly what remains here.

## Checks

[Walks.lean](Walks.lean) checks the product inequality in (30), the recurrence solution and the charge for strict comparisons of integer counts. All three pass at trust zero with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [walks.py](walks.py) checks 16,405 graph and depth cases. Among 118,101 admissible root assignments, 48,096 fail to preserve all graph edges globally and 22,101 use a clipped upper graph. All 389,256 unequal rooted comparisons satisfy the strict charge. The matching tests, graph arguments, cancellation and circuit comparisons are hand proofs.
