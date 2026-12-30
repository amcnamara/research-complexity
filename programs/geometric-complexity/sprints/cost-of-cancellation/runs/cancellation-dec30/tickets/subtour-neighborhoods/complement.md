# One permutahedron works at every spanning-tree price

**Candidate for [faces](../../../../../../OBLIGATIONS.md).** Let $`P=P_N`$ be the spanning-tree polytope of the complete undirected graph on $`N\ge3`$ vertices, $`E`$ its edge set and $`m=\binom N2`$. Let $`R=\Pi_m`$ be the ordinary permutahedron in the **same edge coordinates**, with levels $`1,\ldots,m`$. There is a polytope $`Q`$ such that

```math
 P+Q=R,\qquad
 \mathrm{xc}(R)=O(N^2\log N),\qquad
 \mathrm{xc}(Q)\le (m-1)(2Nm+5m+1)=O(N^5).
```

Thus exact whole faces at every unweighted subtour price, even on neighborhoods of arbitrary radius, **do not** force a larger positive budget when the negative lift can be polynomial. Both polytopes and both lifts precede every price. The claim allows free equations, arbitrary auxiliary variables and unbounded fibers of real lifts. The construction has rational coefficients. The upper bound uses no ordinary extension lower bound.

**Prior result and additional step.** [Hertrich and Loho, v4, section 4.3 just before Theorem 4.7](https://arxiv.org/pdf/2411.03006v4#page=15), [journal](https://doi.org/10.1137/25M180130X), already record that a matroid base polytope is a summand of the regular permutahedron with scale one. [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4), [journal](https://doi.org/10.1007/s10107-014-0757-1), supplies the positive lift. The extra step here is an inequality count for the **complementary summand** from a supplied tree lift. Its proof allows fractional choices in a single linear test per cardinality. Existence of a summand alone does not give this count.

## Two prefix facts

Use $`a(S)=\sum_{e\in S}a_e`$ for edge sets. Write $`\rho_i=m+1-i`$ and $`f(k)=\sum_{i=1}^k\rho_i`$. The conditions $`z(E)=f(m)`$ and $`z(S)\le f(|S|)`$ for all nonempty proper edge subsets describe $`R`$. Indeed a permutation satisfies these conditions. For a price ordered $`w_1\ge\cdots\ge w_m`$, the evaluation is

```math
 w_m z(E)+\sum_{i=1}^{m-1}(w_i-w_{i+1})z([i]),
```

where $`[i]`$ is the prefix in this order. The permutation putting $`\rho_i`$ on edge $`i`$ attains every prefix bound. This gives equality of supports by separation, including negative prices and ties.

In any such order, denote by $`b`$ the incidence vector of the greedy tree that retains each edge joining different current components. At every prefix the retained forest spans the components of the prefix graph, since every skipped edge already had connected ends. No forest can use more edges of that prefix. Thus for **every** $`p\in P`$,

```math
 p([i])\le b([i])\quad(0\le i\le m),\qquad p(E)=b(E)=N-1.
```

The same evaluation formula proves optimality of $`b`$. The ordering and $`b`$ will serve as proof witnesses only. The lifts have no permutation-indexed variables.

## The negative lift

Use any lift of $`P`$ with $`a`$ inequalities. For each $`1\le k\le m-1`$ let $`D_k`$ consist of its variables with output $`p`$, together with edge variables $`x,y`$ satisfying

```math
 0\le x\le \mathbf1,\quad x(E)=k,\qquad
 0\le y\le x,\quad y\le p .
```

Define $`Q`$ by the total $`q(E)=f(m)-(N-1)`$ and the following $`m-1`$ tests.

```math
 \max_{D_k}\ \big(q\cdot x+y(E)\big)\ \le\ f(k).
 \qquad (1)
```

Each test has a nonempty feasible set and finite attained maximum. There are $`a+5m`$ inequalities. To see the lift explicitly, write its constraints as $`Az\le h`$, $`Bz=d`$, where $`z`$ includes $`p,x,y`$ and the auxiliary variables. Let $`c(q)`$ be the coefficient vector of the objective in (1). Introduce separate dual variables for this $`k`$ and require

```math
 \lambda\ge0,\qquad A^\top\lambda+B^\top\mu=c(q),\qquad
 h^\top\lambda+d^\top\mu\le f(k).
```

The variables $`\mu`$ are free. Strong linear programming duality makes these conditions exact, even when fibers are unbounded. The equations containing $`q`$ are linear. The count is at most $`(m-1)(a+5m+1)`$ inequalities, sharing $`q`$ across all tests.

For every $`p\in P`$ and edge subset $`S`$ of size $`k`$ take $`x=\mathbf1_S`$ and $`y_e=p_e`$ on $`S`$, zero elsewhere. This gives $`(q+p)(S)\le f(k)`$. The total equation now implies $`P+Q\subseteq R`$. It also bounds $`Q`$ by a translate of $`R`$. Nonemptiness and the opposite inclusion are next.

## Why every required difference passes even the fractional tests

Fix **any** edge order, with $`\rho`$ and $`b`$ indexed in that order. We claim $`q=\rho-b`$ satisfies (1). For an arbitrary point of $`D_k`$ we have

```math
 y([k])\le b([k-1])+b_k x_k .
 \qquad (2)
```

If $`b_k=0`$, use $`y([k])\le p([k])\le b([k])=b([k-1])`$. If $`b_k=1`$, use $`y([k-1])\le b([k-1])`$ and $`y_k\le x_k`$. It matters that both prefix bounds hold for the same $`b`$.

Subtract $`b\cdot x`$ and use $`y_i\le x_i`$ on the tail. Since $`x(E)=k`$,

```math
 \begin{aligned}
 y(E)-b\cdot x
 &\le \sum_{i\lt k} b_i(1-x_i)+\sum_{i\gt k}(1-b_i)x_i\\[0pt]
 &\le \sum_{i\lt k}(k-i)(1-x_i)+\sum_{i\gt k}(i-k)x_i\\[0pt]
 &= f(k)-\rho\cdot x .
 \end{aligned}
```

For the last equality subtract the constant $`\rho_k`$ from every level on both sides of the comparison between $`\mathbf1_{[k]}`$ and $`x`$. This proves (1) with the **unscaled** permutation. [Prefix.lean](Prefix.lean) checks (2) and the full fractional inequality on the blocks preceding and following the pivot.

The total equation also holds. Hence every permutation vertex of $`R`$ is $`b+q`$ with $`b\in P,q\in Q`$. Convexity proves $`R=P+Q`$. In fact $`Q`$ is exactly the set of translations $`q`$ with $`P+q\subseteq R`$. Any such translation satisfies $`w\cdot q\le h_R(w)-h_P(w)=h_Q(w)`$ for all $`w`$. For any price, ordering its edges decreasingly gives optimal $`\rho`$ and $`b`$ on the two known terms, so $`\rho-b`$ attains $`h_Q`$. Thus $`Q`$ is exactly the convex hull of the displayed differences by equality of supports. The proof requires no integrality of $`D_k`$.

## Lift sizes

For completeness the standard rooted orientation lift gives $`a=2Nm`$. For each root use two nonnegative variables per undirected edge, summing to its shared coordinate $`p_e`$. Require outgoing mass one at every nonroot vertex and zero at the root. True trees orient toward each root. Conversely the equations imply $`p(E)=N-1`$. Choosing a root in any nonempty vertex set $`U`$ gives $`p(E(U))\le |U|-1`$ by summing its outgoing mass. For an arbitrary edge prefix sum these inequalities over its connected components. Nonnegativity gives the prefix bounds of the greedy tree. The evaluation formula therefore puts $`p`$ in $`P`$. This also explains the classical cubic bound, compare [Martin's formulation as discussed by Hertrich and Loho](https://arxiv.org/pdf/2411.03006v4#page=6).

On the positive side use the cited Goemans construction with a sorting network of $`C=O(m\log m)`$ comparators. In each comparator with inputs $`a,b`$ and ordered outputs $`u,v`$, impose $`u+v=a+b`$, $`u\le a`$, $`u\le b`$. Fix the final outputs to the increasing levels. This costs $`2C`$ inequalities. Every permutation sorts correctly. Running the relaxation backward, the two input values are a convex combination of $`(u,v)`$ and $`(v,u)`$. Convexity and permutation invariance keep every intermediate vector inside the permutahedron. This proves the projection claim using the sorting network size theorem.

The orientation and comparator descriptions are sparse. Using explicit output variables in the dualization gives $`O(N^5)`$ variables, equations and nonzeros on the negative side and $`O(m\log m)`$ on the positive side. Indices and printed coefficients use $`O(\log N)`$ bits each, including the totals $`f(k)`$. Counts concern existence of lifts, with no unit charge for a general optimization call.

## Whole ties and common columns

For a polytope $`A`$ let $`F_A(w)`$ contain every maximizer. At any price $`w`$,

```math
 F_R(w)=F_P(w)+F_Q(w)
```

because both deficits in any decomposition of a winning sum are nonnegative and add to zero. This proves the requested equality at all ties, on all subsequent exposed faces and after applying the same linear projection. One may also check it by refining price orders. The equality permits a matching decomposition of each positive winner. Subtracting unrelated tied labels need not give a tree.

For **each** sum $`p+q`$ choose any one positive preimage and keep it for all prices. Affine Farkas on these witnesses gives one common factorization of the summed support slacks of width at most $`2C+1`$ on every row family, including all translates of every tree. This strengthens the set of allowed observations versus [the fixed quadratic table](../paired-slack/trees.md) at `78a4dee43789f983ea8a8558456de85fb10e7b5c`. It uses a different negative term and permits a logarithm in the positive count. Nothing here bounds the **total** budget by $`O(N^2\log N)`$ or transfers a lift estimate to a lower bound on scalar maxima.

## Author checks

Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/subtour-neighborhoods
python3 -B "$d/replay.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Prefix.lean")
```

[The replay](replay.py) uses all 16 trees of $`K_4`$ and 720 permutations, giving 396 distinct complementary readings. It checks all 6,336 sums and the projected maximizing sets at all 4,683 weak orders, with 39,084 winning pairs. It also checks 261,360 permutation and half-grid comparisons with the capacity for $`y`$ tested on all 101 distinct tree midpoints, including repeated endpoints. These finite identities do not certify an arbitrary fractional point. The script separately checks the ten unweighted subtour rows and a six-vertex refinement.

Lean 4.19.0 lists only `propext`, `Classical.choice` and `Quot.sound` for `TreeComplement.pivot` and `TreeComplement.fractional`. The latter is the fractional test with the two prefix bounds, total mass and coordinate bounds as hypotheses. Greedy tightness, duality, projection, lift counts, the sorting theorem and face deductions remain human arguments or cited inputs. Independent verification and priority are open.
