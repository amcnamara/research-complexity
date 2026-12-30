# Spending directions instead of listing optimizers

**Candidate for cover.** Fix the conflict price and projection of [negative-faces, (5)–(6)](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `9a550da6335079bf0dbbb65a1c3cb521de8a31de` before the pair. Suppose $`C_n+Q=R`$ with $b$ inequalities in an ordinary real lift of $R$. On the projected negative face allow $J$ parallel affine spaces, each of dimension $k$, chosen after the pair. A response may use **any** point of the face in any of the spaces, depending on the price. Under a polynomial positive budget, meeting all maximizing faces this way requires

```math
 k+\log_2 J=\Omega(n^2/\log\log n).
```

Even on this one face, a small number of independent real directions cannot replace the list. With the separate factor-two preprint input the bound is quadratic and tolerates additive error of order $n$ on specified probes. The original binary secondary prices suffice for points. For the new bound the secondary prices depend on the common direction space. The exposing price never does.

## One fixed face and one lift

Use a simple graph $H$ on $r$ labels, $g$ payload blocks of size $r$, and $t$ selectors, with $`gr+t\le n`$. Price each graph edge in each block, every cross-block payload pair and every selector pair at $-1$, all else at zero. Call this price $u$. Keep only products of a payload bit and a selector under $`\pi`$. Write $N=gt$ for the number of slots and $d=Nr$ for the output dimension. The maximum is zero. A winning word uses at most one selector and at most one block, in which it uses an independent set. Every such combination occurs. Thus with $`\iota_i`$ the embedding in slot $i$,

```math
 P=\pi F_{C_n}(u)=\mathrm{conv}\bigcup_{i=1}^N\iota_i\mathrm{STAB}(H),
 \qquad A=\pi F_Q(u),\quad P+A=\pi F_R(u)=T .
```

Here $`\mathrm{STAB}`$ takes the hull of independent-set indicators. All polytopes are nonempty. Additivity of nonnegative support deficits gives the equality with every tie retained. Restrict the given lift by one equation on its output and compose the affine projection. Equations are free, coefficients and auxiliary dimension unrestricted, fibers possibly unbounded. No assumption on the cost of $A$ is made.

Let $`\mathcal W`$ be a family of distinct binary weights on $H$ with a common valid bound $`B\ge0`$, and let $`E\ge0`$ be a defect allowance. Set

```math
 L=B+E,\qquad M(W,S)=L-|W\cap S|,\qquad
 \rho=\mathrm{rank}_+(M)\gt0 ,
```

using every independent set $S$, including the empty one. So $`L\gt0`$. Put $K=dr$. For any $k$-dimensional linear space $U$ in the $d$ coordinates there is a finite law of prices $w$ with $`\lVert w\rVert_\infty\le 2K`$ such that the following holds.

* Choose $J$ nonempty compact subsets of $A$. Within each subset let every difference be within $`\ell_1`$ distance $`\eta`$ of $U$. Intersections with translates of $U$ have $`\eta=0`$.
* A price succeeds if some point in the union has deficit $`h_A(w)-w\cdot q\le e`$, with $`e\ge0`$ and $`e+K\eta\le E`$. Allow any tie breaking or randomization. If the success probability is at least $`\delta\gt0`$, then

```math
  2^k J\ \ge\ \delta\left(\frac{\rho}{2rb}\right)^N . \qquad (1)
```

The law depends on $U$ and the local data only. It works even for subsets chosen after seeing the law. A cover for every real price has $`\delta=1`$. All statements are existential. The estimates give no search procedure for the high-rank row or column families.

## Conditioning on pivot coordinates

Choose $k$ coordinate functionals whose restrictions form a basis of $`U^*`$, maximizing absolute determinant in a fixed basis. Call their indices $I$, with $`I_i`$ the part in slot $i$ and $`k_i=|I_i|`$. The empty choice works at $k=0$. Every other functional on the coordinate list restricts to a combination of the pivots with coefficients of magnitude at most one, by replacing one row of the determinant. Write these coefficients as $`a_{jp}`$ for $`j\notin I`$, $`p\in I`$.

In each slot partition the columns of $M$ by $`S\cap I_i`$. Some pattern $`Z_i`$ retains nonnegative rank at least $`\rho/2^{k_i}`$, by concatenating factorizations with zero padding. For this pattern the columns are exactly $`Z_i\cup X`$ where $X$ runs over independent sets on the labels $`D_i`$ outside the pivots and outside all neighbors of $`Z_i`$. For one row set $`a=|W\cap Z_i|\le B`$. If $L=a$, every entry on these columns is zero, so drop this row. Otherwise set

```math
 c=\frac{L}{L-a},\qquad v_{i,W}=c\,\mathbf 1_{W\cap D_i}.
```

For any independent $S$, the set $`Z_i\cup(S\cap D_i)`$ is independent. Consequently

```math
 v_{i,W}\cdot\mathbf 1_S\le c(B-a)=L-cE\le B,\qquad
 L-v_{i,W}\cdot\mathbf 1_X=c\,M(W,Z_i\cup X). \qquad (2)
```

This proves validity on **all** independent sets while retaining the original defect allowance. If the vector is nonzero, $`B-a\ge1`$ by adjoining a singleton. Then $`c\le 1+a\le r`$, since at least one label is outside $`Z_i`$. Zero vectors need no bound on the multiplier. The normalized local table on the residual columns has rank $`\rho_i\ge\rho/2^{k_i}`$ by positive row scaling, even after merging duplicates. It has at most $`2^r`$ rows.

## A single restriction of every price to the common space

Choose a row in each slot. Assemble the $`v_{i,W}`$ outside the pivots. At each pivot $p$ set

```math
 w_p=-K-\sum_{j\notin I} w_j a_{jp}.
```

Thus $`-2K\le w_p\le0`$ and $`w=w^0+z`$ where $`w^0=-K\mathbf1_I`$, $z$ annihilates $U$ and $`\lVert z\rVert_\infty\le K`$. Negative pivot coefficients cannot increase the target maximum. By (2), $`h_P(w)\le B`$. On the embedded columns $`\iota_i\mathbf1_X`$ the score is exactly the one in (2).

Choose in each subset one maximizer $`q_*`$ of $`w^0`$. For any $q$ in that subset,

```math
 w\cdot(q-q_*)\le z\cdot(q-q_*)\le K\eta .
```

The last step subtracts any nearest vector in $U$. One point per subset therefore suffices at tolerance $E$ simultaneously. This also works when the subset contains a continuum of tied maximizers and different prices were assigned different points. The argument requires the same $U$ for all subsets.

## The numerical slack on all slots

Choose one lift for each distinct point $`\iota_i\mathbf1_X+q_*`$ in $T$ across all prices and all representatives, reusing it on duplicates. For every price take one dual optimum of the positive lift. Strong LP duality applies because the lift is feasible with finite attained objective. Evaluating the dual identity at the chosen lifts expresses the entire support-slack table as a sum of at most $b$ nonnegative products. Equality multipliers vanish on feasible columns. There is no extra constant because each support bound is tight on the full lift, even if the tested columns miss all its winners.

Restrict to one representative and all menus it serves. At every slot and column the entry is

```math
 \big(h_P(w)-v_{i,W}\cdot\mathbf1_X\big)+
 \underbrace{h_A(w)-w\cdot q_*}_{\Delta(w)}.
```

Add the **same** $`L-h_P(w)-\Delta(w)\ge0`$ on the entire row. One extra nonnegative product would suffice across all slots. This recovers (2), including when a different slot attains the support, the bound is loose everywhere or multiple slots win. For each slot select one realizing menu per distinct local row served. Its restricted normalized table has nonnegative rank at most $b$, even with the padding.

Here is why the last product can be saved in a genuine lift. Write $Y$ for the vector of the $b$ inequality slacks at a lifted column. Choose a functional $a$ with positive width $`H_0=h_T(a)+h_T(-a)`$, possible since $P$ contains zero and a unit vector. Choose optimal nonnegative dual multipliers $`y_+,y_-`$ at those two prices on the whole lift, independently of the test rows. Thus

```math
 ((y_++y_-)/H_0)\cdot Y=1
```

at **every** lifted column, by adding the two slack identities. Add this nonnegative coefficient vector times the required padding to each row of multipliers. All $b$ column factors stay unchanged. For a restricted table supplied only as an abstract factorization, the extra factor can instead be kept, giving $b+1$. Using both a Farkas constant and a padding factor gives the older $b+2$.

For completeness, in each slot choose a nonempty row subfamily maximizing $`f(Y)^r/|Y|`$, with $f$ the nonnegative rank on those rows. Its rank $F$ is at least $`\rho_i/2`$ by comparison with all rows. Removing a fraction $`\theta`$ of its rows of rank at most $b$ leaves rank $yF$ with $`0\le y\le1`$. Maximality and row subadditivity give

```math
 \theta\le1-y^r\le r(1-y)\le rb/F.
```

This holds also for an empty remainder. Take the product of the uniform laws on these subfamilies. The served menus lie in the product of their slot projections, even when the assignments are correlated. A representative covers mass at most

```math
 \prod_i\frac{2rb}{\rho_i}
 \ \le\ 2^{\sum_i k_i}\left(\frac{2rb}{\rho}\right)^N.
```

A union bound proves (1). With $U=0$ and $`\eta=0`$ this is the point test in equation (6) of the earlier work, with both extra constants saved. The empty row, when present, uses the valid local bound and the same padding. It need not be a support equality on the target.

### Consequence for the original cover

In [the program control](../../../../../../CONTROL.md#a-cover-by-optimizing-faces) at `992bb80a75c7a56a9dd0028b4c80212d6e4aaed1`, let $`n\ge1`$ and let $J$ points of $Q$ meet all maximizing faces for the nonempty subset rows. The sharper elementary constant is

```math
 J b\ge(3/2)^n .
```

Indeed for each nonempty subset $W$ price its singles at one and pairs inside it at $-2$. The score on a word with $l$ ones in $W$ is $`2l-l^2`$ with maximum one. Assign each row to one maximizing point from the list. Within each group lift its common translates of all words once, obtaining $`(1-l)^2`$ with $b$ factors. In any one group include the empty row as **one**, using the opposite-price multipliers above. Its actual support is zero. Stack by zero extension on the rows. The supports of the factors cover all disjoint pairs and contain no pair intersecting in one element. The rectangle estimate in [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543#page=3) gives the inequality.

When all pairs within a clique of $`h\ge2`$ labels are constant on $Q$, pin one label. On subsets of the other $h-1$ labels replace the singles by their products with the pin, keeping the negative pairs. Words with pin zero have score $`-l(l-1)\le0`$, and pin one recovers the preceding score. Every point of $Q$ maximizes each row. Using only columns with pin one and the same constant row gives $`b\ge(3/2)^{h-1}`$. Both improvements concern constants in standard LP duality. The tilted cube of the cited control still has $2n$ inequalities and requires $`2^n-1`$ points for its original rows.

## Directions forced inside each slot

There is a stronger location statement when counting dimensions. For **any** secondary price $v$ zero on slot $i$ and strictly negative elsewhere, $`F_P(v)=\iota_i\mathrm{STAB}(H)`$. Put $`V=\mathrm{span}(F_A(v)-F_A(v))`$ and let $`E_i`$ be the coordinate space of that slot. Then

```math
 \dim(V\cap E_i)\ \ge\ \log_2(\rho/b). \qquad (3)
```

Indeed, on this smaller face run the one-slot pivot construction with $`U=V\cap E_i`$. Extend the base functional $`w^0`$ from $`E_i`$ arbitrarily to the full space. Extend each $z$ to vanish on $V$ by defining it on $`E_i+V`$ first, which is consistent precisely because it kills the intersection. One maximizer of the base on $`F_A(v)`$ works for all these extensions. The same numerical padding on the twice restricted lift handles **all** normalized rows at once, hence $`\rho/2^{\dim U}\le b`$. Positive width persists in this slot by the same two target points. The extension step has no price norm guarantee. These directions for different slots form a direct sum in the original projected negative face, since each lies entirely in its own slot.

## Inputs, consequences and limits

* **Published input.** [Göös, Jain and Watson, Theorem 3 and §§4.3–4.4, equation (2)](https://arxiv.org/pdf/1604.07062#page=10), arXiv 1604.07062v1, [journal DOI](https://doi.org/10.1137/16M109884X), supply binary valid rows on a bounded-degree graph. Their constraint cliques give $B$ equal to the number of constraints less one. The minterm columns already give the rank lower bound, so adjoining the remaining independent sets preserves it. Use the [routing construction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/sparse.md#quantitative-regimes) at `2f62840508731f0164fc5c50ef87903676976cf5`. For any large $s$, pairing $2s+1$ terminals through a bounded-degree permutation network of order $`O(s\log s)`$ gives the routability for their Theorem 3. Their constant-alphabet reduction yields $`r=O(s\log s)`$ and $`\log_2\rho=\Omega(s)`$ at $E=0$. Choose $`s=\lceil(\log_2 n)^2\rceil`$, $`t=\lfloor n/2\rfloor`$, $`g=\lfloor(n-t)/r\rfloor`$. For every fixed polynomial budget eventually $`N=\Omega(n^2/r)`$ and the per-slot logarithm in (1) is $`\Omega(s)`$. This proves the opening estimate even at constant positive success.
* **Separate conditional input.** [Pelleriti and Pokutta, 21 December 2026 v1, Theorem B.1](https://arxiv.org/pdf/2612.35578v1#page=38), preprint S1, at factor two asserts LP formulation cost exponential in $r$ on a bounded-degree graph for every large order $r$. A width-$l$ factorization $XY$ of the table $`2B(W)-|W\cap S|`$, where $`B(W)`$ is the true maximum, would give (B.1) with $l$ inequalities by imposing $`z\ge0`$ and $`2B(W)-\mathbf1_W\cdot x=(Xz)_W`$ and taking $`(\mathbf1_S,Y_{\cdot S})`$ as witnesses. Thus one of at most $r$ positive levels $B$ retains exponential rank. It has $`B=\Omega(r)`$ since a coloring with $`\Delta+1`$ colors gives $`|W|\le(\Delta+1)B`$ and subsets of size $`o(r)`$ number $`2^{o(r)}`$. Take $E=B$, $`r=\lfloor n/2\rfloor`$, $g=1$, $t=n-r$. This gives $`k+\log_2 J=\Omega(n^2)`$ with $`e+dr\eta\le B`$. I checked the stated model, without auditing the preprint proof.
* **Costs.** The fixed price uses only $`0,-1`$ in $`D=n(n+1)/2`$ coordinates and the projection copies $d$ entries. At $k=0$ the secondary prices are binary. For general real $U$ the secondary prices are real even with bounded magnitude. Rational data allow rational pivot coefficients by determinant ratios, with bit lengths depending on the supplied basis. No bit-time, circuit, uniformity or finite-grid transfer is assumed.
* **Scope.** Apply (1) to the vertices, or to any collection meeting the specified maximizing faces. For example if $`A=A_0+A_1`$ with $`\dim A_0=k`$, the translates of $`A_0`$ by the vertices of $`A_1`$ suffice, giving the tradeoff with $`J=|\mathrm{vert}(A_1)|`$. The same argument applies anew under arbitrary redesign satisfying the positive budget. Adding a common summand cannot make a list of points cheaper on the same prices, by splitting each point once and using nonnegative deficits. For parallel spaces the splitting need not preserve directions, so reapply the theorem to the new pair. A $d$-cube has $`2^d`$ vertices with $2d$ inequalities. The first missing implication is from the cost of this cover to a larger inequality budget for the common positive lift.

### Checks

[Flats.lean](Flats.lean) checks (2), row recovery and replacement of a variable point by a fixed one under the variation bound. It also checks the scalar evaluations for the constant row. The residual identity also allows subtracting the minimum column value in a nonnegative factor and accounting for it in the row constant. Run from the root with `t` set to this ticket directory.

```sh
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Flats.lean")
```

Lean 4.19.0 reported only `propext`, `Classical.choice` and `Quot.sound`. The geometry, rank selection, product estimate, applications and dependencies are human arguments. This is an author check, with priority open.
