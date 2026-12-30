# What a partial payment measures

**REUSE · signed · author candidate.** Fix the directional graph, one edge, its equality hyperplane $W$, all the boundary tests and all the visible projected negative columns in [equation (7) of the payment report](../../reports/2026-12-30-102327-trace-payments.md#4-actual-signed-graphs) at `c38645d3e7a95d4a134fa5a82727ecb4b049e023`. Fix any compatible column choices once, including fractional choices at persistent ties. In any topological order let $`P_k`$ be the numerical sum of the payments of the first $k$ physical maxima. We prove three statements.

1. Up to the raw price coordinates and a constant column direction, $`P_k`$ is precisely the signed transfer across that cut as measured by the actual forward signals and the actual backward loads.
2. A work inequality adds the **excess** of wiring rank over payment rank on disjoint windows, charging one common deficit. If the sum of the wiring ranks between successive blocks is $`G-o(G)`$ for $`o(\log n)`$ blocks and all payments have rank $`O(D)`$, then $`G\ge (6/5-o(1))D\log_2 n`$ on the chain test.
3. At hypothetical near-equality with the leading count, an additional condition on inactive slots makes every cut rank agree with the wiring rank up to $`o(G)`$. A losing branch shows why simply dropping those slots would be unsound.

These are statements about the orders and graphs satisfying the indicated conditions. Existence of an order with large rank does not impose large rank in the cheapest order.

## 1. The graph and the loads

Take an exact signed scalar graph with arbitrary affine work, bypasses, fan-out and depth. As in [the chain report, Section 6](../../reports/2026-12-30-100827-visible-chains.md#6-which-signed-comparisons-must-switch), uniform finite absolute error on all real prices allows the zero-bias limit. Along a ray scale all inputs, divide every value by the scale and use continuity inductively. At the joining price take the derivative, retaining one physical maximum at each tie and substituting strict choices. Along each fixed direction these rules are exact for sufficiently small positive steps by the positive gaps. All comparison and payment assertions below refer to this exact homogeneous graph. The count $G$ of retained gates is at most the original size. Equivalently one may start directly with the exact homogeneous graph on the exposed join.

With column price vector $w$ write

```math
 s_i=u_i^\top w+\sum_{j\lt i}C_{ij}h_j,\qquad h_i=[s_i]_+,\qquad
 f=\ell^\top w+\sum_i o_i h_i .
```

Subtracting the second slot of each maximum and collecting affine terms gives these equations. For a scalar $x$ write $`x^+=[x]_+`$ and $`x^-=[-x]_+`$. Use $`h_i=m_i-N_i`$, where the split of the two slots is

```math
 x_i=u_i^\top w+\sum_{j\lt i}(C_{ij}^+m_j+C_{ij}^-N_j),\quad
 y_i=N_i=\sum_{j\lt i}(C_{ij}^+N_j+C_{ij}^-m_j),\quad m_i=\max(x_i,y_i).
```

Thus $`s_i=x_i-y_i`$. The signed readout subtracts $`h_Q=\sum_i(o_i^+N_i+o_i^-m_i)`$ from $`\ell^\top w+\sum_i(o_i^+m_i+o_i^-N_i)`$. Moving common raw linear terms between these expressions does not change payments. The explicit formulas use this normalization throughout. The positive expression has a lift with at most $`2G`$ inequalities by the monotone epigraph and duality argument of the chain report. All nonnegative dependencies are shared as printed. The original signed adjoint can have quite different signs and dimension.

For each visible column $v$ choose one compatible linearization at an open wall price uniquely exposing its projection. Send fraction $`t_i(v)`$ to $x_i$ and the rest to $y_i$ at gate $i$. Let $`a_i`$ be the total load on $`m_i`$ in the negative expression and $`b_i=a_it_i`$ the first-slot load. Define backwards

```math
 \rho_i=|o_i|+\sum_{j\gt i}|C_{ji}|\rho_j,\quad
 \beta_i=o_i^-+\sum_{j\gt i}C_{ji}^-\rho_j,\qquad
 a_i=\beta_i+\sum_{j\gt i} C_{ji} b_j.                              \qquad (1)
```

Indeed the total external load on the pair $`(m_i,N_i)`$ before splitting $`m_i`$ is $`\rho_i`$. At $j$ the first input receives $`b_j`$, while its second input, including the separate external load on $`N_j`$, receives $`\rho_j-b_j`$. Thus the contribution to $`a_i`$ is $`C_{ji}^+b_j+C_{ji}^-(\rho_j-b_j)`$. This proves (1) and $`0\le b_i\le a_i\le\rho_i`$. Expanding $`N_i`$ also gives $`h_Q=\sum_i\beta_i h_i`$. At a fixed column the selected form is $`\sum_i b_i u_i^\top w`$ by backwards propagation. Its projected coefficient is the unique exposed column. All representatives have the same values on $W$.

Write $X$ for the matrix of raw prices as rows, $H$ for the matrix of $`h_i(w)`$ with gates as columns, $U$ for the matrix of $`u_i^\top`$ as rows, and $B$ for the matrix of $`b_i(v)`$ with gates as rows. Use the same $B$ throughout. For $`I=[1,k]`$ and $`J=(k,G]`$ the exact identity is

```math
 P_k=H_I\beta_I\mathbf 1^\top-X U_I^\top B_I+
                       H_I C_{J,I}^\top B_J.                         \qquad (2)
```

Here $`H_I`$ selects columns and $`B_I`$ selects rows. In fact the two nonnegative payments of gate $i$ sum to $`h_i a_i-s_i b_i`$. Substitute (1) and the forward equation. Each internal term $`h_i C_{ji}b_j`$ cancels once when both ends have been processed. The last summand in (2) consists of exactly the uncancelled terms. This also handles jumps over many cuts. Direct raw terms in comparisons occur in the middle summand. The linear output has no comparison loss. In particular $`P_0=0`$, $`P_G=M`$, and at every cut

```math
 \mathrm{rank}\,P_k\le1+\mathrm{rank}\,X+\mathrm{rank}\,C_{J,I}.
```

## 2. Disjoint windows and work

All the following ranks are ordinary real ranks. Take a chronological basis of the columns of $H$ modulo the column space of $X$. Include a gate exactly when it increases the dimension. Write $h$ for the number included. Independently take a **reverse** chronological basis of the rows of $B$ modulo constants on the column list, of size $b$. Thus $b$ is the affine dimension of the first-load vectors. Neither basis is reseated at later cuts.

For a window $`(l,k,r)`$ with $`0\le l\lt k\lt r\le G`$ let $`A=(l,k]`$, $`Z=(k,r]`$ and $`c(l,k,r)=\mathrm{rank}\, C_{Z,A}`$. Quotient the column space of the payment matrix by the span of $X$ and the columns of $`H_{[1,l]}`$, and quotient its row space by constants and the rows of $`B_{(r,G]}`$. More precisely use these quotients in the two ambient coordinate spaces. By (2) the induced matrix is

```math
 \overline H_A C_{Z,A}^{\top}\overline B_Z .
```

Its rank is at most $`\mathrm{rank}\,P_k`$. By the elementary rank inequality for products it is at least $`c(l,k,r)`$ minus the number of omitted forward pivots in $A$ and omitted reverse pivots in $Z$. Indeed the rank of each outer factor is precisely the corresponding basis increment. For **any** collection with pairwise disjoint left parts and pairwise disjoint right parts we therefore have

```math
 E=\sum_{(l,k,r)}[c(l,k,r)-\mathrm{rank}\,P_k]_+
       \ \le\ (G-h)+(G-b).                                          \qquad (3)
```

Left parts can overlap right parts. The same argument may use the smaller induced payment ranks in this sum. If all prefix ranks are at most $R$, using $R$ in place of each payment rank preserves the inequality. No factor of the number of windows multiplies either deficit. The [earlier ordered bound](../ordered-residuals/cuts.md) at `73ab94fe21d7abd7bf255eb951a7734bb458527d` instead sums structural crossing ranks over overlapping cuts on its own restrictions. It cannot be inserted as a disjoint lower bound here.

## 3. Trace information and the two deficits

Use all selected boundary rows and visible columns. Put $`L=\log_2\#\{T_w\}`$ for the distinct zero sets of the final table, $`N=|V|`$, $`\nu=\log_2 N`$, and $`D=n(n+1)/2`$ or an upper bound on the raw dimension. Matrices may be restricted to finite lists containing a row for every trace, or interpreted as spans of functions. All traces considered are nonempty. In the chain test this follows by approaching from the open wall, retaining a unique projected winner and passing to a constant subsequence. Define

```math
 U(m,d)=\sum_{j=0}^{\min(m,d)}\binom mj,\qquad
 A(m,d)=\sum_{j=0}^{\min(m,d)}2^j\binom mj .
```

The latter bounds ternary sign patterns of $m$ affine forms in $d$ variables. Inserting a proper hyperplane adds at most twice the count on that hyperplane, by convexity of each old relatively open sign cell. A constant form adds nothing. This gives the formula by induction.

**Forward bound.** Choose a sign bit for each of the $h$ forward pivots, breaking ties arbitrarily. On those rows every gate is linear in the price by induction. A pivot uses its designated branch and a nonpivot has a fixed dependence on earlier columns and raw prices on the whole list. The $G$ gaps now give at most $`A(G,D)`$ ternary patterns. Each pattern fixes the trace since payment is zero exactly when all positively loaded slots are winning. Thus

```math
 h\ge L-\log_2 A(G,D).                                               \qquad (4)
```

**Backward bound.** The two slot loads $`(b_i,a_i-b_i)`$ are an affine image of the $G$ first loads by (1). Their affine dimension is $b$. Intersect their affine hull with the nonnegative orthant and cap the coordinate sum above its maximum on the list. Each trace comes from a minimizing face of this bounded $b$-polytope by nonnegativity of all local gaps. The dimension estimate [equation (4) of the payment report](../../reports/2026-12-30-102327-trace-payments.md#proof-of-the-dimension-estimate), using the dual upper bound theorem with at most $`2G+1`$ facets, gives

```math
 L\le 1+\frac b2\log_2\frac{8\mathrm e(2G+1)}b.                    \qquad (5)
```

At zero dimension use the continuous limit. This argument permits all compatible mixtures. It does not use the signed endpoint adjoint.

**Work implication.** Combining (3)–(5) gives

```math
 2G\ge E+L-\log_2 A(G,D)+b.                                         \qquad (6)
```

For the [chain bound](../../reports/2026-12-30-100827-visible-chains.md#5-recovering-tags-and-charging-one-endpoint) at `afe712a79fcef49b23a46c522943143dcc62852c` with polynomial positive cost, $`L\ge D\log_2 n-O(D\log\log n)`$. We use that result as an input. If $`G=O(D\log D)`$, then $`\log_2 A(G,D)=O(D\log\log n)`$ by the binomial estimate. Hence $`G=\Omega(D\log D)`$ by (4).

Suppose $`G\le 6L/5`$. For sufficiently large $G$, (5) forces $`b\gt G/5`$ because its right side is increasing for $`0\le b\le G`$ and $`\log_2(80\mathrm e)/10\lt5/6`$. Thus

```math
 E\le(29/30+o(1))G.                                                  \qquad (7)
```

Partition the **same** topological order into $j$ consecutive blocks and take the $`j-1`$ windows of two adjacent blocks. Write $`c_i`$ for their wiring ranks. If every prefix has rank at most $R$, then $`\sum_i c_i\le E+(j-1)R`$. Two cases illustrate the threshold.

* For $`j=48`$ equal blocks up to rounding and every adjacent matrix of full smaller rank, $`\sum_i c_i\ge(47/48)G-O(1)`$. Some prefix must have rank at least $`(1/80-o(1))G/47`$ at $`G\le 6L/5`$.
* For $`j=o(\log n)`$, $`\sum_i c_i=G-o(G)`$ and $`R=O(D)`$, (7) is impossible at $`G\le6L/5`$. This proves the stated conditional work bound, since a family already above counting size needs no argument. The rank assumption on adjacent blocks is substantive. A scalar accumulator can cross many cuts with rank one.

## 4. Recovering more with few inactive gates

For $v$ set $`u_v=\#\{i:a_i(v)=0\}`$. Put $`u=\max_T\min_{v\in T}u_v`$, over the measured nonempty traces. Then

```math
 \nu\ge L-u-\log_2 U(2G,D).                                         \qquad (8)
```

For each trace select a member with $`u_v\le u`$. Consider a fixed such column and all $`2^{u_v}`$ completions of its prescribed fractions by binary choices at inactive gates. Changing choices at inactive gates changes no load, by reverse induction. Each completion gives a cone of prices on $W$ where it is compatible everywhere. Substitute its fixed branches and require every used slot to be a weak winner, **including one slot at each inactive gate**, so that every substituted maximum has its true value. At most $`2G`$ linear inequalities suffice. These cones cover every tested price where $v$ maximizes. Indeed, equality in the payment identity forces all slots with positive load to win, and the inactive choices can follow actual winners there. On a completion cone $`h_Q`$ is linear, given by the selected column, and all other column gaps are linear and nonnegative. The trace is fixed on the relative interior of any cone face. A face is determined by at most $D$ independent active rows, even with lineality. Counting faces gives (8).

**Why the extra bits occur.** Let $`B=[y+\sum_{j=1}^m [x_j]_+]_+`$, $`E_0=\max(a,b')`$ and evaluate the support $`\max(B,E_0)`$ as $`B+[E_0-B]_+`$. In this orientation the negative split is $B$ up to a linear term. Indeed $B$ itself has nonnegative dependencies and occurs with minus sign inside the last hinge. The origin column wins exactly when $`y+\sum_j[x_j]_+\le0`$. All $m$ inner hinges can be unloaded. Substituting their zero slots and checking only the active last test for $B$ would give just $`y\le0`$. In fact the cone has $`2^m`$ essential subset inequalities, as witnessed by strictly fixing the signs of all $x_j$ and taking equality. This happens on the endpoint equality hyperplane too, where both endpoints can be priced high. A single fixed inactive completion does not generally work on the whole normal cone.

**Reverse pivots with mixtures.** For binary choices $`b\ge\nu`$. Process the loads backwards. At a pivot its slot bit fixes $`b_i`$ from (1), and at a nonpivot later values already determine it. Distinct columns have different load vectors because the pairing is the selected raw form. For arbitrary mixtures put $`s=\min(G,\lfloor G-\nu+1\rfloor)`$. Then

```math
 b\ge\nu-1-\log_2 U(G,s)-\log_2 A(2G,s).                           \qquad (9)
```

To prove this, free every inactive bit and every bit where both slots carry positive load. At the column's exposing price, rounding positive splits to either supported slot cannot reach a previously unreachable gate. This follows backwards through the nonnegative dependencies. The resulting linear form still underestimates the support everywhere and attains it at that price, hence has the same unique projected coefficient. Choices at unreachable gates are immaterial. The resulting binary subcubes for distinct columns are disjoint. Therefore $`N\le2^G`$, and at least half the columns have at most $s$ free bits by summing subcube sizes.

For these columns specify which reverse pivots use a strict interior fraction with positive load. There are at most $`U(G,s)`$ choices of that set. At every other pivot record one bit, for a total of at most $`2^b`$ bit strings. Regard the exceptional pivot **loads** as free real variables. By backwards induction every $`a_i,b_i`$ is now affine in these at most $s$ variables, using the fixed affine dependence for nonpivots. The $`2G`$ slot signs therefore have at most $`A(2G,s)`$ patterns. A common pattern would give a common binary completion, which was excluded. This proves (9), without encoding a real mixture as a bit.

At $`G=(1+o(1))D\log_2 n`$ and $`u=o(G)`$, (4), (8) and (9) give $`h,b\ge G-o(G)`$. By (2)–(3), taking the full window about any cut,

```math
 \mathrm{rank}\,P_k=\mathrm{rank}\, C_{(k,G],[1,k]}+o(G)
```

uniformly for choices satisfying this bound on $u$. Neither a small inactive count nor a large structural rank in every order has been established for unrestricted designs.

## Scope and replay

[Payments.lean](Payments.lean) verifies the paired load update, one local loss, the finite cancellation in (2) from the two recurrences, and a Lipschitz comparator identity. It uses Lean 4.19 with `--trust=0 -DwarningAsError=true`. Its four axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. From `lean/` with `d` set to the ticket path relative to the repository root run

```sh
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Payments.lean"
```

The graph, rank, trace and counting arguments are human proofs with the cited inputs. All bounds charge one physical label per maximum, with no depth or coefficient-bit restriction. The original biased graph need not have the same payments as its homogeneous limit. No independent review or priority is claimed.
