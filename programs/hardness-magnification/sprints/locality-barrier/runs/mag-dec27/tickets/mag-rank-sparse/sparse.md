# One global support bound for cubic masks

**TARGET · rank · candidate.** On the exact $`n^2`$ MCSP slice, deleting the entire family below costs $`O(N)`$ in the minimum shifted nonnegative rank. The two ingredients beyond the [quadratic argument](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/quadratic.md) are direct estimates that cancel higher degrees and a factorization for cutting the estimated cubic support down to the same cap on both sides.

## Statement and inner costs

Fix sufficiently large $n$. Use the [paid De Morgan decision and table order](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/witness.md). Let

```math
N=2^n,\quad b=\lfloor\log_2 n\rfloor,\quad t=\lfloor nb/8\rfloor,\quad
s=\lfloor n^2/8\rfloor,\quad d=\lfloor n/5\rfloor,\quad r=\lfloor n^2/32\rfloor .
```

Let $A$ consist of all $N$-bit truth tables of inner size at most $`n^2`$. Binary AND and OR, unary NOT and both constants are charged. Projections, wires and reuse are free. Set $`B=\{0,1\}^N\setminus A`$. Row descriptions have the map

```math
x(z)=T(z)\oplus P(z)\oplus{\bf1}[z\in E],\qquad
P(z)=\bigoplus_{1\le |S|\le3} a_S \prod_{i\in S}z_i .
```

Here $`z\in\mathbb F_2^n`$, $S$ ranges over subsets of the address coordinates and $`|E|\le t`$. The tree tests address bits, has constant leaves, depth at most $d$ and at most $s$ splits. Remove repeated queries on each path. Arbitrary linear and quadratic coefficients are allowed. A constant can be absorbed into all leaves. The cubic vector has weight at most $r$ globally. Let $X$ be the distinct rows, choosing one description per row. Use all columns $`y\in B`$ unchanged.

Write $`H_U=(h(x,y))_{x\in U,y\in B}`$ for Hamming distances, $J$ for all ones and $`R(U)=\min_{0\lt\epsilon\le1}\mathrm{rank}_+(H_U-\epsilon J)`$ over real nonnegative factors. Then

```math
\begin{aligned}
N+1\le \mathrm{rank}_+(H_X-\epsilon J)&\le O(N)
&&\left(0\lt\epsilon\le\frac{t+1}{1+N/2}\right),\\[0pt]
R(A\setminus X)&\le R(A)\le R(A\setminus X)+O(N).
\end{aligned}
```

The first bound is simultaneous in the sense that the rows, columns, estimates and correction list stay fixed as the shift decreases. Only a nonnegative scalar changes. There are no unspecified entries.

**Spare budget.** We will allow a further $`k=O(b^3)`$ cubic terms in the inner cost, and twice the requested number of edits. The [joint tree, quadratic and edit charge](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/quadratic.md#decision-and-costs) with $`l=\lceil n/b\rceil`$ gives

```math
n+2+3s+l2^{b+1}+2tl+4+4l2^b+4nl+n+4(n+1)
\le (5/8+o(1))n^2 .
```

This includes literals, constants, three gates per split, the chunk minterms, edit union and flip, and all quadratic terms via subset parities in chunks. Each additional cubic takes at most two ANDs and a four-gate XOR into the same accumulator. With at most $`r+k`$ such terms the total is at most $`(13/16+o(1))n^2`$. Therefore $`X\subseteq A`$ and, for every allowed tree, every degree-at-most-three $g$ with at most $`r+k`$ cubic terms, and **every** $`y\in B`$,

```math
h(T,y\oplus g)\ge 2t+1. \qquad (1)
```

In fact distance at most $`2t`$ would exhibit an accepted table equal to $y$. We do not require $`y\oplus g`$ itself to remain rejecting.

The masks alone include $`\binom{\binom n3}r`$ distinct tables by uniqueness of the square-free representation. Their log count is $`\Theta(n^2\log n)`$. The [circuit description count](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/witness.md) gives $`|A|\le2^{(4+o(1))n^2\log_2 n}`$. Hence $`|X|=2^{\Theta(n^2\log n)}`$ and $`|B|=2^N-|A|`$. The ordinary rank lower bound holds throughout $`0\lt\epsilon\le1`$. Zero and its unit neighbors lie in $X$, while some word and its unit neighbors lie in $B$ by $`(N+1)|A|\lt2^N`$. These lists affinely span, and in signs the augmented bilinear form has nonsingular diagonal $`(N/2-\epsilon,-1/2,\ldots,-1/2)`$.

## Estimating all three layers without propagation

Write $`\Delta_i u(z)=u(z)\oplus u(z+e_i)`$ and $`\Delta_S`$ for the product of these commuting differences. Its value is the XOR of the $`2^{|S|}`$ corners of one face. For $`j=|S|\in\{1,2,3\}`$, $`\Delta_S P`$ has degree at most $`3-j`$ and its constant term is $`a_S`$. Take $`a=4-j`$ independent uniform addresses $`z_1,\ldots,z_a`$. One trial is

```math
V_S(u)=\bigoplus_{0\ne v\in\mathbb F_2^a}
\Delta_S u\left(\sum_{\nu=1}^a v_\nu z_\nu\right).
```

For $u=P$ this returns $`a_S`$ exactly. Including the origin in the sum would give zero since each monomial in the $a$ parameters after substitution misses a variable. This holds even for dependent addresses. Thus we use a single three-face, three two-faces or seven edges, respectively. In particular the linear and quadratic trials never subtract an inferred cubic. Subtracting a wrong $`z_i z_j z_\ell`$ would change the second difference in $`i,j`$ by $`z_\ell`$ and the first difference in $i$ by $`z_j z_\ell`$. A large erroneous star could affect many later estimates at once.

**Error count.** Let $L$ be the path length of $T$ at a uniform address. With no repeated tests,

```math
\Pr[L\ge h]\le\min\{1,(s+1)2^{-h}\},
\qquad \mathbb E\binom Lj=O(b^j).
```

For the moment bound sum the tail from $`\lceil\log_2(s+1)\rceil`$ onward and use geometric decay. If a face has nonzero tree difference, one of its corner paths must query every bit of $S$. Write $T$ as the XOR of its one-leaf indicators. Each one missing a bit of $S$ has zero difference. The bases in a trial are marginally uniform. By union over corners and then summation over $S$, the total of the original error probabilities at layer $j$ is at most

```math
(2^{4-j}-1)2^j\left(\mathbb E\binom Lj+\binom nj\,t/N\right).
```

This handles deep paths and arbitrary edits. It also allows unanimous errors, for example when $T$ computes a monomial being estimated.

**Disjointness.** For each of the at most $`n^3`$ templates take $`m=\lfloor N/n^8\rfloor`$ trials. Fix one schedule with all addresses disjoint and all average trial bits within $`\eta=n^{-3}`$ of the original means for every $`x\in X`$. Here are the constants adapting the [disjoint sampling proof](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/quadratic.md#disjoint-samples). At most $`14n^3m\le14N/n^5`$ addresses are used. Within a trial any two points either differ by a nonzero fixed vector or have uniform difference. Sequential draw conditioned on avoiding old addresses and internal collisions excludes probability at most $`196/n^5+196/N\lt\eta/2`$ at each step for large $n$. Thus each conditional expectation shifts by at most $`\eta/2`$. For a fixed template and row the probability of a further deviation above $`\eta/2`$ is at most $`2\exp(-m\eta^2/8)`$ by the bounded-difference martingale inequality. A union bound over the templates and $X$ suffices. No approximation on columns is assumed.

Take majority of each trial word with ties high. Write $`u_j(x),u_j(y)`$ for these raw vectors. The total empirical error fraction summed over templates is at most the sum of the three displayed probability bounds plus one. A wrong decision costs at least half. Thus there is a uniform $`k_0=O(b^3)`$ bounding the number of raw coefficient errors on a row. For example, use twice that sum including the one, rounded up, with the moments bounded by the displayed tail. This works for every allowed description.

## Clipping with a nonnegative charge

Fix an order on $`M=\binom n3`$ coordinates. Let $`C(u)`$ keep the first $r$ ones of $u$ and zero out all later ones, keeping the whole word if it has fewer. The estimated mask $`g(x)`$ uses the two raw lower layers and $`C(u_3(x))`$. Define $`g(y)`$ identically, even on columns giving dense estimates.

On a row the number of dropped ones is at most $`k_0`$ because the true cubic support has size at most $r$. Therefore $`P\oplus g(x)`$ has at most $`k=2k_0`$ nonzero coefficients over all three layers. The common correction list has size at most

```math
F=\sum_{h=0}^k\binom{n+\binom n2+\binom n3}{h}=2^{O(b^4)} .
```

For **every** correction $f$ on this list and **every** column, $`f\oplus g(y)`$ has at most $`r+k`$ cubic terms. This is exactly the premise of (1). The clipped estimate has the original cap. The translated price uses the separately paid allowance of $k$ terms.

We also need factors for the loss in clipping. The matrix

```math
2h(u,v)-h(C(u),C(v)) \qquad (2)
```

has width at most $`(2M+1)(2M+1)`$ on arbitrary pairs of $M$-bit words. For $`r\ge1`$ write $`a(u)`$ for the position of the $r$-th one, or $`M+1`$ if absent. Use the rectangles $`a(u)=j\le a(v)`$ for $`j\le M`$, their reverse with strict inequality to disambiguate ties, and the rectangle where both have fewer than $r$ ones.

On the first rectangle $`|C(u)|=r`$ and $`C(v)`$ agrees with $v$ through $j$. Thus

```math
\begin{aligned}
h(C(u),C(v))&=2\sum_{i\le j}u_i(1-v_i)+|C(v)|-r,\\[0pt]
2h(u,v)-h(C(u),C(v))
&=2\sum_{i\gt j}u_i(1-v_i)+2\sum_i(1-u_i)v_i+r-|C(v)|.
\end{aligned}
```

Every term is a nonnegative product. Reverse the roles for the opposite rectangles. On the last rectangle (2) equals ordinary distance. Pad by zeros and sum the widths. The factor two is necessary in general. Inserting one early bit into a word of weight $r$ can displace its last retained one. When a cap is zero the clipped words are zero and the claim follows directly.

## The three required matrices

Let $`H=H_X`$, $`D_j=h(u_j(x),u_j(y))`$, $`D=D_1+D_2+D_3`$ and $`D'_3=h(C(u_3(x)),C(u_3(y)))`$. Write $`G=h(g(x),g(y))`$, $`x'=x\oplus g(x)`$, $`y'=y\oplus g(y)`$ and $`H'=h(x',y')`$. These are matrices on the original input sets wherever both arguments occur.

1. **Trial slack.** An XOR's two input disagreements minus its output disagreement equal twice the indicator of two disagreements. Four row input types give four products. Telescope over the disjoint trial trees and add unmatched bit factors at total width at most $`6N`$. For each pair of trial words subtract their majority disagreement, with [two oriented threshold cuts](https://github.com/amcnamara/research-complexity/blob/ba9ede2a25a3908673d35983e00a8fe0a10d6563/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-shared/shared.md#pulling-back-the-subtraction) at width $`6m+4`$. Indeed for high and low words $v,w$ put $`l=\lceil m/2\rceil-1`$. The distance less one is $`(|v|-l-1)+(l-|w|)+2\sum_i(1-v_i)w_i`$. Equal decisions just use the distance. This gives $`S=H-D`$ at width at most $`6N+n^3(6m+4)`$.

2. **Mask slack.** Use the [shared table expansion](https://github.com/amcnamara/research-complexity/blob/40ce169b4d22cf0379ba133a07a1b4ecc9d10e6a/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge/obstruction.md#one-shared-evaluation-on-the-full-input) with the [weighted recursion](https://github.com/amcnamara/research-complexity/blob/f65c4dacc7d22c2024841aa15e24883c920fb073/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-quadratic/Expansion.lean). Splitting $`P_0+z_iP_1`$ outputs the first table and its XOR with the second. At degree three there are at most $`3N`$ XORs. Each coefficient of degree $j$ has $`N/2^j`$ downstream paths, one to each address containing its support. Weight each XOR slack by its downstream paths. Internal disagreements cancel, giving width at most $`12N`$ for

```math
W-G,\qquad W=(N/2)D_1+(N/4)D_2+(N/8)D'_3 .
```

The remaining charge is

```math
(N/2)D-W=(N/4)(D_2+D_3)+(N/8)(2D_3-D'_3).
```

Use two factors per raw bit in the first term and (2) for the second. Finally $`H+G-H'`$ uses the same XOR identity at width $`4N`$. Thus $`Q=H+(N/2)D-H'`$ has width $`16N+O(n^6)`$. No factor is indexed by the whole estimated polynomial.

3. **Normalized rectangle.** For each $f$ price the [tree actions](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/witness.md#one-factorization-for-all-the-trees) against $`y'\oplus f`$. A state is a reached subcube and remaining split budget. Price it by the least feasible subtree error respecting the depth limit. Stops pay their error minus this price. Splits pay the two child prices minus this price at a joint allocation of the budget. These costs are nonnegative because the correction is fixed before combining the children. Action counts times costs telescope to the tree error minus the root price. Select by the row indicator of $`f=P\oplus g(x)`$. For each correction add its root price minus $`2t+1`$, nonnegative by (1), with the same indicator.

Write $`c=T\oplus f`$. Add the row term $`t-|E|`$ and twice the indicators of pre-edit agreements between $c$ and $`y'`$ at edited locations. Splitting by bit value gives two products per address, shared across corrections. A flip changes the loss by minus one plus twice the old agreement. This gives $`H'-(t+1)J`$ at width at most

```math
2N+1+F\left(1+(s+1)(2+ns)8^d(5/4)^n\right)=2N+o(N).
```

Indeed the number of subcubes before budgets is bounded by $`\sum_{j=0}^d\binom nj2^j\le8^d(5/4)^n`$, with $`8^{1/5}(5/4)\lt2`$. The correction count is subexponential in $n$.

With $`U=1+N/2`$ use the [pullback identity](https://github.com/amcnamara/research-complexity/blob/ba9ede2a25a3908673d35983e00a8fe0a10d6563/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-shared/shared.md#pulling-back-the-subtraction)

```math
U(H-\epsilon J)=(N/2)S+Q+\big(H'-(t+1)J\big)+(t+1-U\epsilon)J. \qquad (3)
```

After positive rescaling the width is at most $`24N+o(N)`$ on the stated interval. A dense listing at width $w$ would contain $`w(|X|+|B|)`$ real entries. No efficient listing is required. At a minimizing residual shift $`\epsilon_0`$ choose the common shift $`\min(\epsilon_0,(t+1)/U)`$. Decreasing the shift on the residual costs one all-ones product. Stack the two rectangles, and restrict for the reverse inequality. This proves the claim.

## The large-shift test for separate votes

At zero row all estimates vanish. Set exactly one sampled entry high per cubic trial, leaving other sampled entries zero. The other $`N-o(N)`$ locations are free. By counting there is a rejecting column with these settings. It has $`D_3=M`$ and $`D'_3=r`$. Without clipping there is no reason to apply (1) with its translated mask. In fact arbitrary cubic vectors are forced by analogous settings on rejecting columns, and the $`2^M`$ expanded tables alone exceed the count of $A$. Some of those translations have no accepting gate budget.

Even after clipping, replacing $S$ by $`H-\gamma D`$ in this construction forces $`\gamma\le N/M`$ by that same column. Equation (3) would then use $`U=1+N/(2\gamma)`$, which at shift one needs $`\gamma\ge N/(2t)`$. This fails by a factor of order $`n^2/b`$. Charging only clipped coefficient differences would still require $`\gamma\le N/r`$ for that example. These restrictions are specific to the charge and do not furnish rank lower bounds at larger shifts.
