# A single opposing pair from numerical slack

**Author candidate.** The small-rank obstruction needed here has a precise external input. With [Pelleriti and Pokutta, 21 December 2026, v1, Theorem B.1, p. 38](https://arxiv.org/pdf/2612.35578v1#page=38) at factor two (S1), each edge admits **one pair** with $`\Omega(D)`$ strict oppositions feeding the specified negative term, for **every** fixed polynomial budget. In fact the positive lift budget may be $`2^{c_0 n}`$ for a sufficiently small absolute $`c_0\gt0`$. The argument below proves the transfer from a local matrix hypothesis without using the supervisor’s trace estimate. It uses numerical slack away from ties.

## Exact geometric setting

Use the [edge join and directional graph](../merged-fan/reversals.md#the-common-restriction) of FAN at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa`. Let $`J`$ be the join of the two endpoints and the copy of $`C_{n-2}`$ in the base. Use height $H$, equal to zero on the edge and one on the base. Every affine score on the base extends by zero to the endpoints using the base readings and $H$. Prices use linear parts. The same convention applies to differences. Put $`D=n(n+1)/2`$.

Let $`J+Q=R`$ be arbitrary with a real lift of $R$ of width $b$ (inequality count), allowing unbounded fibers and equations. A common width-$b$ nonnegative factorization of the tested slacks on all sums suffices. Suppose there are continuous comparisons on the open wall of the edge, with the following property.

> Two prices without any opposite strict signs admit a common maximizer in $Q$.

The [negative expression](../merged-fan/reversals.md#larger-polynomial-budgets) has precisely this implication for the physical comparisons feeding it. Compatible choices evaluate to a common linear minorant, tight at both prices, whose coefficient belongs to $Q$ by separation. This also works for a projection onto the equal-endpoint price space and a common lifted optimizer. We use the property only at open-wall prices. No affine dependence of an individual comparison throughout the wall is required.

## Matrix input and budget

Let $G_0$ be a graph on $r$ labels, $`\mathcal I`$ all its independent sets, and $`\mathcal W`$ a family of subsets of the labels. Assume

```math
 |W\cap S|\le B\quad(W\in\mathcal W,\ S\in\mathcal I),\qquad
 B\ge\beta r,\qquad
 \rho=\mathrm{rank}_+\big(2B-|W\cap S|\big)_{W,S}\ge 2^{cr} .          \qquad (1)
```

Here $`c,\beta\gt0`$ are fixed. Let $`t+2r\le n-2`$ with $`t,r=\Theta(n)`$. We prove the result for $`b+r+1\le 2^{cr/2}`$.

The [COVER level reduction](../conflict-cover/flats.md#inputs-consequences-and-limits) at `3b757339d7d1d59a5ca1b50c1b714af9721ef767` gives (1) from S1. Indeed take all marks $W$ with optimum $`B(W)`$. A factorization $`UV`$ of their factor-two slacks supplies a formulation with just the factor count in nonnegative variables, by requiring $`z\ge0`$ and $`2B(W)-\mathbf1_W\cdot x=(Uz)_W`$ throughout, using $`x=\mathbf1_S,z=V_{\cdot S}`$ at each independent set. Thus the stated formulation bound forces exponential rank. Stacking over positive levels loses a factor at most $r$. The zero level contributes nothing. For a graph of bounded degree $`\Delta`$, coloring implies $`|W|\le(\Delta+1)B(W)`$. A level with exponential rank has exponentially many rows, so a fixed positive $`\beta`$ works by the binomial estimate. Take for example $`t=r=\lfloor(n-2)/3\rfloor`$. This uses the fixed-graph model and the factor-two assertion, without the preprint’s construction or running-time claims.

As in [COVER’s row selection](../tied-parity-cost/locations.md), choose a nonempty subfamily $`\mathcal H\subseteq\mathcal W`$ maximizing $`f(\mathcal H)^r/|\mathcal H|`$, where $f$ is the nonnegative rank on the chosen rows of (1). Comparison with all rows gives $`f(\mathcal H)\ge\rho/2`$ since $`|\mathcal W|\le2^r`$. Any set of rows of rank at most $`b+r+1`$ occupies at most the following fraction of $`\mathcal H`$ for all large $r$.

```math
 \alpha=\frac{2r(b+r+1)}{\rho}\le 2^{-cr/3}.                           \qquad (2)
```

In fact removing those rows leaves rank at least $`f(\mathcal H)-(b+r+1)`$ by stacking. Maximality bounds the remaining fraction below by $`(1-(b+r+1)/f(\mathcal H))^r`$.

## A fixed midpoint and opposite copies of a mark

Use $t$ selector bits $`s_i`$, independent-set bits $`X_j`$, and extra bits $`Z_j\le X_j`$. With one price $u$ enforce a single selector, all independent-set constraints and these last inequalities, retaining the endpoints. On the base minimize

```math
 \left(\sum_i s_i-1\right)^2+\sum_{jk\in E(G_0)}X_jX_k+
 \sum_j Z_j(1-X_j)
```

plus unused bits. These are affine scores on the singles and pairs. Every $`S\in\mathcal I`$ occurs with every selector and every subordinate choice of $Z$. This exposure is only a test of faces of a supplied pair.

Take a menu $`\mathbf W=(W_1,\ldots,W_t)\in\mathcal H^t`$. For an array $`y\in[-1,1]^{t\times r}`$ use the price

```math
 w(y,\mathbf W)=u+\epsilon\left(
 \sum_{i=1}^t\sum_{j\in W_i} y_{ij}(2s_iZ_j-s_iX_j)-\tfrac32 B H\right).  \qquad (3)
```

The products denote the corresponding base pair readings. At selector $i$ the sum is at most $`|W_i\cap S|\le B`$. Thus the endpoints alone win for every array, using one small $`\epsilon\gt0`$ by compactness and the strict original losses. The midpoint $`w_* =u-\epsilon(3B/2)H`$ of $`w(y,\mathbf W)`$ and $`w(-y,\mathbf W)`$ is independent of **both** variables.

Fix any $`q_*\in F_Q(w_*)`$ before choosing the menu. If the two prices have a common negative maximizer, then $`q_*`$ itself wins at both. Indeed the sum of the two support values is then twice the midpoint support. The two nonnegative deficits of $`q_*`$ sum to zero. This removes all optimizer-selection issues even when the midpoint exposes a large face.

## The cost of one sign pattern

Write $`M=tr`$. Call $`\sigma\in\{\pm1\}^M`$ the sign pattern of $y$, ties positive. Suppose at most $d$ entries of $y$ have magnitude less than one. A slot is good if at most $`B/2`$ of its $r$ entries have magnitude less than one. For $`d\le tB/4`$ at least half the slots are good.

Fix a pattern and a slot $i$. Collect all local rows $`W_i`$ occurring in **any** menu and array with this pattern where $i$ is good and $`q_*`$ wins at (3). For each such row pick one realization. We claim their matrix (1) has rank at most $`b+r+1`$.

For every $S$ take the base word with selector $i$, set $`X_j=\mathbf1\{j\in S\}`$, and use $`Z_j=X_j`$ for positive $`\sigma_{ij}`$ and zero otherwise. Add $`q_*`$. Pick one positive preimage per column across the entire collected family. Its exact slack at (3), divided by $`\epsilon`$, is

```math
 \tfrac32 B-\sum_{j\in W_i}|y_{ij}|X_j .
```

It has a nonnegative factorization of width at most $b$, using optimal dual multipliers against those fixed preimages. The optimum on the lift is finite and attained. Equations contribute no slack. To recover (1) **add** the following nonnegative terms, with $`a_j=\mathbf1\{j\in W_i\}(1-|y_{ij}|)`$ on that row.

```math
 \sum_{j=1}^r a_j(1-X_j)+\left(\tfrac12 B-\sum_{j=1}^r a_j\right).         \qquad (4)
```

Goodness makes the parenthesis nonnegative. The complementary columns and one constant column work for every realization. This proves the claim. The factor-two margin finances both strict exposure and the coordinates where a continuous change of sign must pass through zero.

Consequently for **one** pattern the fraction of menus admitting such a win with at most $d$ unsaturated positions is at most $`2^t\alpha^{t/2}`$. Use (2) at each good slot, independence under the uniform product law on menus, and a union bound over the good slot set. The winning optimizer and the pattern are fixed here. No union bound over real coefficients is needed.

## A sphere with few sign patterns

Set $`d=\lfloor\delta M\rfloor`$ for a sufficiently small fixed $`\delta\gt0`$. On the Euclidean sphere $`S^d`$ take the $`d+1`$ coefficients of a real polynomial of degree at most $d$. Evaluate at the integers $`1,\dots,M`$ in a fixed order of the array. Divide all values by their $`(d+1)`$st **smallest** absolute value, then clip to $`[-1,1]`$. This gives a continuous odd map $`y:S^d\to[-1,1]^M`$. The divisor is continuous and positive by the root bound. At most $d$ positions are unsaturated. There are at most

```math
 2\sum_{\ell=0}^d\binom{M-1}{\ell}
```

sign patterns. For counting signs only, add an arbitrarily small positive constant to the polynomial to resolve all sampled zeros. Every sign change between successive samples needs a distinct root in between.

Choose $`\delta\le\beta/4`$ with $`\delta\log_2(\mathrm e/\delta)\lt c/12`$. Then the pattern bound times $`2^t\alpha^{t/2}`$ is less than one for large $n$, by (2). There exists **one** menu for which $`q_*`$ never wins anywhere on this sphere. By the midpoint argument no antipodal pair can have a common negative optimizer. This is a geometric conclusion for the arbitrary pair even without comparisons.

## From the sphere to physical comparisons

Keep that menu. Let $`a_i(x)`$ be the signed slot difference of charged comparison $i$ at the resulting price for $`x\in S^d`$. For real $a,b'$ put

```math
 \phi(a,b')=\min([a]_+,[-b']_+)-\min([b']_+,[-a]_+).
```

The continuous odd vector with entries $`\phi(a_i(x),a_i(-x))`$ is never zero. Its support is precisely the set of strict oppositions. If each such support had size at most $d$, multiply by a fixed matrix with $d$ rows and any at most $d$ columns independent, for example Vandermonde columns on distinct labels. This would give a continuous odd nowhere-zero map $`S^d\to\mathbb R^d`$, contradicting [Borsuk–Ulam](https://www.cs.princeton.edu/courses/archive/spring05/cos598B/lec13.pdf#page=1). Hence one antipodal pair has at least $`d+1`$ strict oppositions. A comparison with a tie on either side contributes zero. We never charge a slot for appearing on multiple paths.

The cube-skeleton idea has a precedent in [the earlier label-width test](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/width.md). Here a sphere with controlled **number of orthants** is essential to keep a common column list in (4). The sparse vector encodes disagreement of the actual scalar graph. It requires no label-preserving computation.

## Scope and verification

The matrix input is kept separate from the transfer. I checked S1’s statement, row model and the reduction to (1). I have no independent verdict on its proof or formalization. The smaller published rank input recorded by COVER has exact rows and a sublinear log bound in the graph order. It does not by itself supply (1) or fund (4). No result here charges different edges additively. A linear number of simultaneous oppositions remains below the logarithm of the face count.

[Lean](Antipodes.lean) checks the midpoint inference with ties, oddness, exact support of the signal and the nonnegative correction. All four declarations report just `propext`, `Classical.choice` and `Quot.sound`. The common signs, lift duality, counting, topology, matrix input and passage back to the original graph are outside these lemmas.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/wall-oppositions
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Antipodes.lean")
```
