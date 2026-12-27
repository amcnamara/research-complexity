# Removing edited trees with every shared quadratic

**TARGET · rank · candidate.** At the exact quadratic De Morgan threshold the minimum shifted nonnegative rank changes by at most $`O(N)`$ upon deleting this family. The mask is one polynomial of degree at most two across the entire tree. The proof charges a shared expansion by its downstream path counts. This avoids a factor for each of $`2^{\Theta(n^2)}`$ masks.

## Decision and costs

Take the [parent basis, order and decision](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/witness.md). For sufficiently large $n$ let

```math
N=2^n,\quad b=\lfloor\log_2 n\rfloor,\quad t=\lfloor nb/8\rfloor,\quad
s=\lfloor n^2/8\rfloor,\quad d=\lfloor n/5\rfloor .
```

The full set $A$ consists of tables of inner size at most $`n^2`$ with binary AND and OR, NOT and constants charged, projections, wires and reuse free. Write $B$ for its complement. A row description maps to the table

```math
x(z)=T(z)\oplus c\oplus\bigoplus_i a_i z_i\oplus
\bigoplus_{i\lt j} q_{ij} z_i z_j\oplus {\bf1}[z\in E].
```

The address $z$ ranges over $`\mathbb F_2^n`$. The decision tree $T$ tests bits, has constant leaves, at most $s$ splits and depth at most $d$. Remove repeated tests along a path. All coefficients are arbitrary bits and $`|E|\le t`$. Absorb $c$ into the leaves. Let $X$ consist of the distinct rows, choosing one description of each. Each column is its original table $`y\in B`$. There are no unspecified entries.

With $h$ the Hamming distance, let $`H_U=(h(x,y))_{U\times B}`$, $J$ all ones and $`R(U)=\min_{0\lt\epsilon\le1}\mathrm{rank}_+(H_U-\epsilon J)`$. All factors are real and nonnegative. We prove

```math
\begin{aligned}
N+1\le\mathrm{rank}_+(H_X-\epsilon J)&\le O(N)
&&\left(0\lt\epsilon\le\frac{t+1}{1+N/2}\right),\\[0pt]
R(A\setminus X)&\le R(A)\le R(A\setminus X)+O(N).
\end{aligned}
```

All estimates concern the outer rank. No efficient generation of the factors is required.

**Joint inner cost.** Put $`r=\lceil n/b\rceil`$. Even with $`2t`$ edits, the [tree and edit construction](https://github.com/amcnamara/research-complexity/blob/ba9ede2a25a3908673d35983e00a8fe0a10d6563/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-shared/shared.md#slack-in-the-exact-gate-budget) pays at most $`n+2+3s+r2^{b+1}+2tr+4`$ gates. These pay for negated literals, constants, three gates per split, prefix minterms in chunks of up to $b$ bits, the union of point flags and one final XOR. A binary XOR costs four gates. The mask can be written as a constant plus $`\bigoplus_i z_i(a_i\oplus\bigoplus_{j\gt i}q_{ij}z_j)`$. Adjoin one bit at a time to precompute every subset parity per chunk as in [the coefficient construction](https://github.com/amcnamara/research-complexity/blob/40ce169b4d22cf0379ba133a07a1b4ecc9d10e6a/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge/obstruction.md#why-no-accepted-input-exceeds-the-inner-budget). This costs at most $`4r2^b`$ gates, using the constants already counted. Each of the $n$ forms needs at most $r$ further XORs. The products cost $n$ ANDs. Accumulate the products, the constant and the tree with at most $`n+1`$ XORs. The combined charge is at most

```math
n+2+3s+r2^{b+1}+2tr+4+4r2^b+4nr+n+4(n+1)
\le (5/8+o(1))n^2.
```

Thus $`X\subset A`$. For every polynomial $g$ of degree at most two, every allowed tree and every $`y\in B`$,

```math
h(T,y\oplus g)\ge 2t+1. \qquad (1)
```

All sums of masks and corrections used below are again single polynomials of this type. They never require multiple independent polynomials charged to the inner circuit. Independent choices per leaf would already allow a rejecting table with linear masks by [the complete-tree count](https://github.com/amcnamara/research-complexity/blob/ba9ede2a25a3908673d35983e00a8fe0a10d6563/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-shared/shared.md#slack-in-the-exact-gate-budget).

The [description count](https://github.com/amcnamara/research-complexity/blob/d9b84af06d275a6aad8e712d0c64312d7cd85b86/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/witness.md) gives $`|A|\le 2^{(4+o(1))n^2\log_2 n}`$. Edits alone supply $`\binom Nt`$ rows, so $`|X|=2^{\Theta(n^2\log n)}`$ and $`|B|=2^N-|A|`$. Zero and the unit rows are present. A word and all of its single flips can be chosen in $B$ because $`(N+1)|A|\lt 2^N`$. Both lists affinely span, so the sign representation with diagonal $`(N/2-\epsilon,-1/2,\ldots,-1/2)`$ gives ordinary rank $`N+1`$ on the full shift interval. A width $w$ factorization on the selected rectangle uses $`w(|X|+|B|)`$ real entries if listed densely.

## Disjoint samples

Here is a common sampling rule for the proof and its larger-shift variant. A trial gives the XOR of at most eight entries of a table. Each address in the trial is marginally uniform, and the probability of any internal collision is at most $`64/N`$. All trial templates below satisfy this, as follows by taking pairwise differences of the addresses. Two entries either differ by a fixed nonzero vector or have uniform difference. Fix a polynomial number of templates and exponentially many trials of each. We require disjointness of all used addresses, including across templates.

Suppose at most $`\rho N`$ addresses in total are planned. Draw the trials one by one from the original laws, conditioning each on avoiding all collisions. The removed mass at a step is at most $`8\rho+64/N`$ by a union bound, hence the conditional mean of each bit differs from its original mean by at most this amount. If $`8\rho+64/N\le\eta/2`$, there is a fixed schedule on which **all** template averages for **all** $`x\in X`$ differ from their original means by at most $\eta$. Here we take $\eta$ constant or inverse polynomial, with trials grouped by template. Indeed for a fixed row and template the sum of its $m$ bits minus their successive conditional means has probability at most $`2\exp(-m\eta^2/8)`$ of absolute value above $`m\eta/2`$ by the bounded-difference martingale inequality. Sum this over templates and rows using the description bound. The schedule is then fixed for every row and column. There is **no** accuracy requirement for columns.

For the first proof use $`m=\lfloor N/n^6\rfloor`$ per template and $`\eta=1/n^2`$. With at most $`n^2`$ templates, $`\rho\le 8/n^4`$ suffices. Write $`\Delta_v u(z)=u(z)\oplus u(z+v)`$ and $`\Delta_i=\Delta_{e_i}`$. Threshold each sample average at $`1/2`$ with ties high, on either side.

* For $`q_{ij}`$ use $`\Delta_i\Delta_j u(z)`$ with $z$ uniform. These are four corners of a face.
* For $`a_i`$ use $`\Delta_i u(z)\oplus\Delta_i u(w)\oplus\Delta_i u(z+w)`$ with $z,w$ independent uniform. For a quadratic the derivative is affine and this triple keeps exactly its constant term. Thus the first-degree estimate never uses an estimated quadratic coefficient.

**Errors and deep paths.** Write $L$ for the tree path length at a uniform address. For $`j\ge1`$, $`\Pr[L\ge j]\le\min(1,(s+1)2^{-j})`$ by the leaf probabilities. Splitting at $`\lceil\log_2(s+1)\rceil`$ and summing the geometric tail gives $`\mathbb E L=O(b)`$ and $`\mathbb E L^2=O(b^2)`$, even at the full permitted depth. A nonzero mixed difference of $T$ requires a corner path testing **both** bits. Indeed $T$ is the XOR of its one-leaf indicators, and any indicator missing either variable has zero mixed difference. Union over the four corners and sum over pairs. The total probability of tree errors is bounded by $`4\mathbb E\binom L2`$ for the quadratic templates. For the first-degree templates it is at most $`3\sum_i\Pr[\Delta_i T=1]\le3\mathbb E L`$. The arbitrary edits contribute at most $`8t/N`$ per template in the original law. The sample error in the sum costs at most $`n^2\eta=1`$.

A wrong decision spends at least $`1/2`$ in this sum. The estimated mask $`g(u)`$ thus differs from the row's generating mask in at most $`k=O(b^2)`$ coefficients, simultaneously. One can take twice the preceding total bound rounded up. There are only

```math
F=\sum_{j=0}^k\binom{n+\binom n2}j=2^{O(b^3)}
```

possible corrections. No uniqueness is assumed. A tree computing $`z_i z_j`$ can force a unanimous error. If one first subtracts a wrong term $`z_i z_j`$ from a table, the derivative in direction $i$ changes by $`z_j`$ and that in direction $j$ by $`z_i`$. All other unit derivatives are unchanged. Even the two affected majority votes can become ties. The triple cancels both contaminating linear functions identically.

## Factoring the full rectangle

Write $`P(u)=u\oplus g(u)`$, $`H=H_X`$, $`H'=h(P(x),P(y))`$, $`G=h(g(x),g(y))`$. Let $`D_1,D_2`$ count disagreements between the estimates at degrees one and two and $`D=D_1+D_2`$. All distances here are matrices indexed by original rows and columns.

**Normalized term.** As in [the parent price calculation](https://github.com/amcnamara/research-complexity/blob/ba9ede2a25a3908673d35983e00a8fe0a10d6563/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-shared/shared.md#charging-the-normalized-rectangle), for each correction $f$ use the tree action costs against $`P(y)\oplus f`$. Every state has a subcube and a remaining split budget. Its price is the smallest error of a feasible subtree obeying the remaining depth and budget. A stop pays its error minus the state price. A split pays the two child prices minus the state price at a fixed joint allocation of the remaining splits. These are nonnegative, since both children use the same $f$. Counts of actions times costs sum to the tree loss minus the root price. The number of actions per correction is at most

```math
K=(s+1)(2+ns)\sum_{j=0}^d\binom nj2^j
\le(s+1)(2+ns)8^d(5/4)^n.
```

The chosen correction is selected by a row indicator. With this indicator add its root price minus $`2t+1`$, nonnegative by (1) for $`g(y)\oplus f`$. If $`c_x=T\oplus f`$, add the row term $`t-|E|`$ and, for each bit value at each address, twice the product of the indicators for an edit with that pre-edit bit and a matching column bit in $`P(y)`$. A flip changes the loss by minus one plus twice the old agreement. Thus the normalized term $`H'-(t+1)J`$ has width

```math
W=F(K+1)+1+2N=2N+o(N),
```

using $`8^{1/5}(5/4)\lt2`$. The column $`P(y)`$ itself need not be rejecting.

**Vote term.** For an XOR of two bits the sum of the input disagreements minus the output disagreement is twice the indicator that both inputs disagree. Four nonnegative products suffice by separating the four possible row inputs. Telescope over a binary tree for each trial. Since the trials are disjoint, $H$ minus the sum of the vote-word distances has width at most $`2N+4N`$ including unmatched bits. The [two threshold orientations](https://github.com/amcnamara/research-complexity/blob/ba9ede2a25a3908673d35983e00a8fe0a10d6563/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-shared/shared.md#pulling-back-the-subtraction) give width at most $`6m+4`$ for one vote-word distance minus the decision disagreement. For clarity, if the high and low words $u,v$ have weights at least $`L+\gamma`$ and at most $L$ then

```math
h(u,v)-\gamma=(|u|-L-\gamma)+(L-|v|)+2\sum_j(1-u_j)v_j.
```

Use $`L=\lceil m/2\rceil-1`$, $`\gamma=1`$ here. Each unequal rectangle costs $`m+2`$ in its own orientation and each equal rectangle costs $`2m`$. Pad by zeros. Thus $`S=H-D`$ has width at most $`6N+n^2(6m+4)`$.

**Expansion term.** Use the [single shared coefficient expansion](https://github.com/amcnamara/research-complexity/blob/40ce169b4d22cf0379ba133a07a1b4ecc9d10e6a/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge/obstruction.md#one-shared-evaluation-on-the-full-input). Write $`P_0+z_jP_1`$ at the last variable. The two subpolynomials have disjoint coefficient sets. Output the table of $`P_0`$ and its bitwise XOR with that of $`P_1`$. A constant uses wires only. The XOR count at degree at most $k$ on $j$ bits satisfies

```math
C(j,k)\le C(j-1,k)+C(j-1,k-1)+2^{j-1}\le k2^j
```

with either zero index free. In particular there are at most $`2N`$ XORs. For each coefficient there is one path to each output address containing its support and none to the other outputs, by induction through the split. Count output uses with multiplicity, including repeated wires. Therefore a linear coefficient has $`N/2`$ downstream paths, a quadratic one $`N/4`$.

Multiply the four-term slack at each XOR by its number of downstream paths. Each interior disagreement cancels, since its path count is the sum over outgoing uses, including direct outputs. The constant coefficient is fixed to zero on both sides. This proves that

```math
(N/2)D_1+(N/4)D_2-G
```

has nonnegative rank at most $`8N`$. Path multiplicities scale individual factors without duplicating them. Add the $`4N`$ XOR terms for $`H+G-H'`$ and $`(N/4)D_2`$ with two products per quadratic coefficient. Consequently $`Q=H+(N/2)D-H'`$ has width at most $`12N+2\binom n2`$.

**Pullback.** More generally, with $`S=H-\gamma D`$, $`Q=H+qD-H'`$, put $`U=1+q/\gamma`$. Then

```math
U(H-\epsilon J)=(q/\gamma)S+Q+\big(H'-(t+1)J\big)
 +(t+1-U\epsilon)J. \qquad (2)
```

For $`q=N/2,\gamma=1`$ this gives the stated small-shift bound by adding the three widths and one constant term, then rescaling. If $`\epsilon_0`$ minimizes the residual rank, take $`\epsilon=\min(\epsilon_0,(t+1)/U)`$. On the residual rows pay one additional term $`(\epsilon_0-\epsilon)J`$. Stack the removed rows at the same shift. Restricting to the residual gives the reverse inequality.

This is a minimum in the sense of [Hrubeš, Theorems 2.3 and 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=13). A superlinear bound for the full minimum would have to survive the deletion. The argument includes the matching-only subfamily by restriction and requires neither a disjointness promise on the monomials nor a bound on their number.

## Where separate votes lose the large shifts

At shift one, (2) requires $`\gamma\ge q/t`$. For the coefficient distance $D$ and $`q=N/2`$ this is of order $`N/(nb)`$. In fact on the single majority block $`S\ge0`$ is impossible at this scale. Use the zero row. On the column side set exactly one address per trial to one, forcing **all** estimated coefficients high. All other addresses are free except those in trials, where the remaining bits are zero. There are $`2^{N-o(N)}`$ such tables, so a rejecting column exists by counting. Here $`D=n+\binom n2`$ while $`H\le N`$. Thus $`\gamma=O(N/n^2)`$ is necessary. The same control works even with an empty matching for the row. This quantifies the failure of this vote charge through shift one. It gives no lower bound on other factorizations.
