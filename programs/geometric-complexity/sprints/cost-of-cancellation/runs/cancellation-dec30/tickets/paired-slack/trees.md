# A quadratic paired table even for spanning trees

**Adverse test for transferring numerical surplus.** On the spanning-tree polytope of the complete graph on $N\ge3$ labels, take **all** subtour rows $S$ with $`2\le |S|\le N-1`$. One image of $N$ segments suffices to reduce their paired nonnegative rank to at most $N(N-1)+3N+1$, even with every tree paired with every point of the added polytope. In contrast the ordinary matrix already has the near-cubic lower bound on just one layer in the cited preprints. Here is a direct factorization with no asymptotic ingredients.

## Same columns, same factors

The price $w$ is one on pairs inside $S$ and zero elsewhere. Write $`s=|S|`$ and $`b_i=\mathbf1_{i\in S}`$. The support is $s-1$ since an induced forest has at most this many edges and a connected subtree is possible. Use the linear readings

```math
 (Aw)_i=N\sum_{j\ne i} w_{ij}-\sum_{e}w_e
         =(s-1)(Nb_i-s/2),
 \qquad Q=A^\top[-1,1]^N .
```

A sign column indexed by $Z$ has $q=A^\top(2\mathbf1_Z-\mathbf1)$. With $T$ a spanning tree, the numerical slack is

```math
 s-1-|T[S]|_{\rm edges}
       +U_s|S\setminus Z|+V_s|Z\setminus S|,
 \qquad U_s=(s-1)(2N-s),\quad V_s=s(s-1).                         \qquad (5)
```

Fix the column $(T,Z)$. If $Z$ is nonempty, root $T$ at one $r\in Z$ once. The sum of $b_i(1-b_j)$ over directed child-parent pairs $(i,j)$ is $`s-b_r-|T[S]|_{\rm edges}`$. It remains to add the last two terms of (5) **less** $1-b_r$. Use $U_s b_i$ for $i\notin Z$, $(V_s-1)(1-b_i)$ for $i\in Z$ and $1-b_i$ for $`i\in Z\setminus\{r\}`$. These are all nonnegative.

For empty $Z$, root at any fixed $r$. Add $s U_s-1$ and $b_r$. To keep the stated count, use $b_r$ from a column-independent family in place of an additional $N$ rows as follows. Choose the same root, say label one, for every empty $Z$. Combine the two additions into the single row function $s U_s-1+b_1$. Thus the common list contains $N(N-1)$ directed functions, three per label and one extra. Convex combinations of the **column coefficients** suffice for arbitrary $q\in Q$ and arbitrary fractional trees, with one decomposition fixed across the rows. Adding edge nonnegativities would cost at most $\binom N2$ further factors by stacking. The summand uses $2N$ inequalities, integral readings of $O(\log(2N))$ bits and a shared total of edge prices.

## Adjacent omissions can reverse the difference

Take a core tree on $s\ge4$ vertices containing consecutive internal vertices $v,w$ and another vertex $c$. Attach filler leaves $a,b$ to $c$, then any other vertices outside these rows. Use $N\ge s+2$. For rows omitting $v$ or $w$ from the core, include just $a$. For the double omission include both $a,b$. All three rows have size $s$. With $d_i$ the core degree minus one, the ordinary slacks are $d_v,d_w,d_v+d_w-1$, by counting deleted edges. With $Z$ the core plus $a$, the three defects are $V_s,V_s,U_s+2V_s$. Thus singles minus double is now

```math
 1-U_s\lt0 .
```

The reversal works on one fixed tree and sign column. More decisively, (5) gives the common quadratic width for **all** tree columns and every possible choice of completions, even if the rows are selected after the factors. Restricting rows cannot increase this width.

## Comparison and precise failure

Pelleriti and Pokutta, [arXiv v2, 14 December 2026, Theorems 1.1–1.3](https://arxiv.org/pdf/2612.14834v2#page=2), give an unrestricted ordinary lower bound $\Omega(N^3/\ln^7 N)$. The [Hexagon edition of 18 December, Theorems 4–6](https://hexagonmath.org/pdf/2612.04008v1#page=3) improves the logarithm exponent to three for sufficiently large $N$. Both retain all trees on any one layer $N/16\le s\le N/8$ even after removing rows tight at any of up to $\lfloor s/4\rfloor$ trees. Coefficients and affine projections are real, equations free, auxiliaries and unbounded lifts allowed. These are two versions of one line of work. The formal verification reported there is not checked here. Neither result is a premise of (5).

The degree-minus-one calculation is theirs. See especially [§14.1](https://hexagonmath.org/pdf/2612.04008v1#page=24) for the weighted comparison. Rooted tree counts also underlie the classical cubic formulations credited there to Wong and Martin. Here a mismatch pays for rooting outside the row, so no root index is needed in the directed row functions. This invalidates a transfer from the ordinary entries to arbitrary paired entries. It does not dispute their theorem, or claim that every direction of the Minkowski sum has a quadratic formulation.

## The actual sum retains a large lift cost

In fact the same summand illustrates the danger of ignoring ambient scores. For $N\ge6$ reserve three labels as leaves. Give a price $u$ of one to a single edge from each leaf to a distinct core vertex, minus one to all other edges meeting the leaves, and zero within the core. The maximizing tree face consists of those three required edges plus any tree of the core. Take the same face on $Q$ and the sum.

Let $B$ send an edge-price vector to its vector of weighted degrees. Then $A$ factors through $B$ since the total price is half the sum of those degrees. The columns of $B$ for **forbidden** edges span the entire label space. Indeed the three leaf-leaf edges span the three leaf units over the reals, and every core vertex has a forbidden edge to a leaf. Thus each core price has a linear extension with zero degree vector by adding prices only on forbidden edges. On the tree face its value is unchanged. On the added face every point evaluates to zero on that extension.

Transposing this extension maps the sum face exactly onto the spanning-tree polytope on $N-3$ labels. Imposing the face uses a free equation, and the map uses no inequalities. Thus any lift of the actual sum still has at least the ordinary cost on $N-3$ labels. This transfer holds for every added polytope contained in the image of the transpose of $B$. Conditional on either near-cubic preprint bound above it gives the respective asymptotic lower bound for the full positive lift, in contrast with (5). The projection proof itself needs neither preprint. The same argument with a translated image merely adds a fixed translation to the output.
