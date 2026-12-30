# A smaller lift for the same tree complement

**Candidate for the [comparison](prior.md).** For $`K_N`$, $`N\ge3`$, set $`m=\binom N2`$. Let $P$ be the spanning-tree polytope, $R$ the permutahedron on its edges with levels $`1,\ldots,m`$, and $Q$ the unique polytope with $`P+Q=R`$. There is a real lift with

```math
\mathrm{xc}(Q)\le 2m(m-1).
```

This gives $`O(N^4)`$ in place of $`O(N^5)`$ from [the cardinality tests](../subtour-neighborhoods/complement.md) at `f283e8b56e1950407da8c43ba0f7e3945b88b754` with rooted tree lifts. The construction uses signed paths in trees. It needs no supplied tree lift. It fixes both images before seeing any price, at unit scale and zero error.

## One right inverse and one split per pair

Orient each edge once. Let $A$ be the vertex-edge incidence matrix with one root row removed, with $`+1`$ at the head. Write $`a_e`$ for its columns. Use variables $`Z\in\mathbb R^{m\times(N-1)}`$ and $`t_{fe}`$ on ordered pairs of distinct edges. Each row of $Z$ is a potential with implicit root value zero. Write $`H=ZA`$, so $`H_{fe}`$ is the change in potential $f$ along edge $e$. Impose

```math
\begin{aligned}
 AZ&=I,\\[0pt]
 t_{fe}+t_{ef}&=1 &&(\{e,f\}\subseteq E,\ e\ne f),\\[0pt]
 t_{fe}&\ge H_{fe},\quad t_{fe}\ge -H_{fe} &&(f\ne e),\\[0pt]
 q_f&=1+\sum_{e\ne f}t_{fe}-H_{ff} &&(f\in E).
\end{aligned}
\qquad (1)
```

A pair splits one unit between its edges. Each share must cover the absolute change of the corresponding potential. These are the only inequalities. In particular the diagonal of $H$ need not be a tree or even nonnegative. There are $`m(N-1)+m(m-1)`$ auxiliary variables, $`(N-1)^2+\binom m2+m`$ equations and $`O(m^2)`$ nonzeros on substituting the differences. All coefficients and right sides lie in $`\{-1,0,1\}`$. Loops over the incident edges, vertices and pairs give the sparse description with $`O(\log N)`$ bits per index. No tree or price is part of the input to the lift.

## Why every feasible output works

Let $`L(k)=k(2m+1-k)/2`$ denote the top $k$ levels summed, and let $`r(S)`$ count the edges of a spanning forest of $S$. The [translation test](prior.md#a-deduction-using-two-matroids) asks for the total $`q(E)=L(m)-(N-1)`$ and $`q(S)+r(S)\le L(|S|)`$ for every subset. The total follows by summing (1) and using $`\mathrm{tr}(H)=\mathrm{tr}(AZ)=N-1`$.

Fix any $`S\subseteq E`$. Choose a spanning forest $B$ of $S$ and extend it to a spanning tree $U$. Put the rows of $`A_U^{-1}`$ at the corresponding tree edges, with zeros elsewhere, and keep only the rows indexed by $B$, zeroing the others. Call the resulting matrix $W$ and set $`D=WA`$. Indeed, the reduced tree incidence is invertible. For each nonroot vertex the signed path from the root to that vertex gives a right inverse column by telescoping. Thus the full inverse times $`a_f`$ is the signed tree path for edge $f$. In particular,

* $`|D_{ef}|\le1`$, and a row off $B$ is zero.
* $`\mathrm{tr}(D)=|B|=r(S)`$ since the tree columns restrict to the identity before masking.
* $`AD_{:f}=a_f`$ for $`f\in S`$. Its tree path lies entirely in the spanning forest.

The change of basis is the useful step. Since $`DH=W(AZ)A=D`$, the trace of $`HD`$ is $`r(S)`$. At $`f\in S`$ its diagonal entry equals $`H_{ff}`$ by the last property. Hence

```math
 r(S)-\sum_{f\in S}H_{ff}
   =\sum_{f\notin S}\sum_{e\in S} H_{fe}D_{ef}.
 \qquad (2)
```

Adding (1) over $S$ counts one unit per internal pair and $`t_{ef}=1-t_{fe}`$ for $`e\in S,f\notin S`$. Since $`L(k)=k+\binom k2+k(m-k)`$, the **exact** difference is

```math
 L(|S|)-r(S)-q(S)
   =\sum_{f\notin S}\sum_{e\in S}\big(t_{fe}-H_{fe}D_{ef}\big)\ge0 .
 \qquad (3)
```

Each term is nonnegative by (1). The row forest is a proof witness available for every feasible point of the same lift. It consumes no variables. At a tight subset every summand vanishes for **every** choice of forest and completion. In particular a zero path entry forces $`t_{fe}=H_{fe}=0`$ on that crossing.

## Why all required points occur

Order the edges arbitrarily. Let $T$ be the greedy tree, accepting an edge exactly when it joins different current components. Take $Z$ from the full inverse on $T$ with zero rows off $T$. Set $`t_{fe}=1`$ if $f$ precedes $e$, zero otherwise. A rejected edge already has its final tree path among its predecessors. A tree column of $H$ is the corresponding unit column. Thus (1) holds, and gives $`q=\rho-\mathbf1_T`$ where $`\rho`$ assigns decreasing levels in this order.

By (3), adding $P$ to the projected set stays in $R$. The preceding witnesses attain every vertex of $R$ after adding the corresponding tree. Convexity gives equality and uniqueness gives the claimed image $Q$. In particular this proof can establish existence directly using the subset description of $R$. The total and subset bounds already bound the image.

All faces obey $`F_R(w)=F_P(w)+F_Q(w)`$, with ties and arbitrary signed real prices. The same linear image of that equality remains valid. One may keep one lift point per column across all subset rows. Explicitly the summand in (3) is

```math
 \frac{1-D_{ef}}2(t_{fe}+H_{fe})
 +\frac{1+D_{ef}}2(t_{fe}-H_{fe}).
```

Multiply the two row coefficients by the crossing indicator. The resulting nonnegative factorization has width $`2m(m-1)`$ and works for every chosen column witness. Absolute values on the **product** in (2) would change the rank correction.

## Adverse checks

Orient the triangle edges in order $`01,02,12`$ from low to high vertex, root at zero. Use tree $`\{01,02\}`$ and assign pair units by the order $`02,12,01`$. Then $`H_{01,12}=-1`$ and $`t_{01,12}=0`$. Keeping only $`t_{fe}\ge H_{fe}`$ and nonnegativity passes this example but outputs $`(0,2,2)`$, violating the two-edge bound $`5-2=3`$. Both signs matter.

[Exact replay](paths.py) builds inverses by paths and selects maximizing trees independently by enumerating trees. It tests (3) at all $`48`$ triangle and $`46{,}080`$ four-vertex order/subset pairs, with $`3`$ and $`396`$ distinct outputs respectively. On $`K_4`$, $`528`$ of the orders produce a negative product on some row with the chosen completions. The replay compares winning sums on all $`27+729`$ prices with entries in $`\{-1,0,1\}`$, including $`21+729`$ permutation ties. It checks a cyclic split among the last three edges on $`K_4`$ and all $`1{,}024`$ subsets for a fractional $`K_5`$ certificate with $`H_{01,01}=-1/10`$. Those points test assumptions beyond a convex combination of the displayed ordered certificates.

[Lean 4.19.0](PathSlack.lean) proves (2) in `TreePathSlack.balance` from the right inverse, reproduction of columns and zero rows outside $S$. `cross` and `slack` prove the resulting inequality and rigidity for zero path entries given the entry bounds. All three report only `propext`, `Classical.choice` and `Quot.sound`. The path construction, trace value for the masked forest, allocation count, projection and tests of ties remain human or finite arguments. No independent verdict is claimed.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/tree-complement-prior
python3 -B "$d/paths.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/PathSlack.lean")
```
