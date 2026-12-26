# Bounded local sign changes suffice for the quarter ceiling

**Strongest candidate on this ticket.** We allow a fixed number of sign changes at arbitrarily close block sizes, simultaneously in every interval and every row budget. This strengthens [the separated-change result](changes.md) at `cfc7ef25e006c9ec90f1fdef11dc0c65ce1a7e6c`. The proof uses [the smooth approximation](smooth.md) at `521ce5e0449b6d2f3580e85e65c90c2ce4fa4cff` in place of first derivatives alone.

## Statement

Let $`L=\log_2 n`$. Use one law for each integer pair

```math
k\ge\lceil(\log_2 L)^2\rceil,\qquad
(2k+1)2^k\le m\le n/L^{10}
```

as specified in [the integer-size claim](sizes.md#claim), including the exact character cutoff and deletion of sources. Write $`Y_{k,m}`$ for its placement on $m$ uniform leaders ahead of a uniform transitive tail. Let $`Y=\sum_{k,m} c_{k,m} Y_{k,m}`$ for arbitrary real coefficients subject to the following condition.

At fixed $k$ list the nonzero coefficients by increasing $m$. At each change of sign record the midpoint between the two consecutive occupied coordinates $`y_m=\sqrt k\ln m`$. **Each interval of length one must contain at most $r$ recorded points**, for a fixed integer $r\ge1$. There is no minimum spacing. For all sufficiently large $n$,

```math
\boxed{\displaystyle
\max_{W\text{ refining a triangle}} |Y(W)|
\ge 2^{-L^2/4-O_r(L\log L)}\sum_{k,m}|c_{k,m}|.}
\qquad (32)
```

For arbitrary signed placements and tails the same holds with the coefficients aggregated at each pair, by [symmetrization](sizes.md#arbitrary-relabelings-and-the-boundary-of-the-test). All tests below are genuine triangle refinements. Linear combinations serve only to bound their maximum. Thus (32) is a ceiling on the dual objective in this family under unit constraints, without any degree bound. It does not bound the general proof cost from above.

## Local tests recover signed coefficients

Fix $k$ and write $`v_m=a_{k,m}c_{k,m}`$, with the positive factors from [the slope lemma](slope.md). Use $`\langle v,f\rangle=\sum_m v_m f(y_m)`$. Set $q=4r$ and let $`V_k`$ be the supremum of $`|\langle v,f\rangle|`$ over smooth real functions supported in some interval $[a-1,a+1]$ with all derivatives of orders zero to $q$ bounded by one. Set $`V_k=0`$ for absent budgets. Constants in the proof may depend on $q$.

Choose a fixed smooth nonnegative function $\phi$ supported in $[-2,2]$ and equal to one on $[-1,1]$. Let

```math
H_k=\sup_{\mathop{\mathrm{dist}}\nolimits(a,I_k)\le1}
\max_{0\le i\le q}\left|\sum_m v_m \phi(y_m-a)(y_m-a)^i\right|.
```

We claim $`V_k\le C_q H_k`$. Indeed fix any nontrivial test $f$ and center $a$ in the definition of $`V_k`$, assuming its support meets the occupied coordinates. In the variable $t=y-a$ take the occupied points of $[-2,2]$ in order. Their $j$ sign changes have midpoints $`b_1,\ldots,b_j`$ with $j\le q$ since four unit intervals cover this interval. Let

```math
Q(t)=\pm\prod_{\ell=1}^j(t-b_\ell)
```

with sign chosen to agree with the coefficients at these occupied points. Interpolate $f(a+t)$ at the $j$ midpoints by $P$ of degree below $j$. For $j=0$ take $P=0$. Both $P,Q$ have coefficients bounded only in terms of $q$. For $P$ this follows from the Newton interpolation formula, because each divided difference of order $i$ is bounded by $1/i!$ by repeated Rolle's theorem and all nodes lie in $[-2,2]$. The interpolation error is at most $`|Q(t)|/j!`$ on the interval by the same argument, including $j=0$ by the value bound. Multiply by $\phi$ and sum. The $P$ term costs at most $`C_q H_k`$, and the error costs at most

```math
\sum_m |v_m|\phi(y_m-a)|Q(y_m-a)|
=\sum_m v_m\phi(y_m-a)Q(y_m-a)
\le C_q H_k.
\qquad (33)
```

This proves the claim independently of how close the midpoints are.

We will also need a local absolute bound. If $`m_a`$ is the largest occupied size in this window, consecutive occupied coordinates are separated by at least $`1/m_a`$ by the logarithm inequality. Each midpoint is at least $`1/(2m_a)`$ from every occupied point of the window. The left side of (33) therefore bounds $`(2m_a)^{-q}`$ times the absolute mass of the inner interval. The sum against $\phi Q$ is at most $`C_q V_k`$ by splitting its support into a fixed number of smooth pieces of radius one with uniformly bounded derivatives. For example use translates at integer shifts of a smooth bump supported in $[-1,1]$, positive inside, divided by the sum of its translates. We have proved

```math
\sum_{|y_m-a|\le1}|v_m|\le C_q m_a^q V_k.
```

This estimate also holds trivially on empty windows. All sizes in the window differ by at most a factor $`e^{4/\sqrt k}`$. Cover $`I_k`$ with $`O(L^2)`$ unit intervals and apply the local inequality in each. For $`m_{\min}`$ the least allowed size, this gives both

```math
\sum_m |v_m|\le C_q L^2 n^q V_k,\qquad
\sum_m |v_m|m^{-(q+2)}
\le C_q L^2 m_{\min}^{-2} V_k=o(V_k).
\qquad (34)
```

The second inequality uses the **local** size factor. A global loss $`n^q`$ against an error controlled only by the smallest block would be insufficient.

## Approximating a fixed test

For a smooth function $g$ put

```math
\mathcal N(g)=\sum_{j\in\mathbb Z}\max_{0\le i\le q}
\sup_{j\le t\le j+1}|g^{(i)}(t)|.
```

Using the smooth partition above and the product rule gives
$`|\langle v,g(\cdot-a)\rangle|\le C_q V_k\mathcal N(g)`$ for any translate. In fact the sum in this norm need only use the unit intervals meeting $`I_k-a`$ padded by two on both sides, because other pieces have zero action. This restricted estimate will be used for functions defined only on a padded interval.

For every smooth compactly supported $g$ and $\epsilon\gt0$, there is a finite real linear combination of translates $K(t-w)$ with $`|w|\lt1`$ approximating $g$ to within $\epsilon$ in $\mathcal N$. Here $`K(t)=e^{-\gamma t^2}`$ as in (27). We give the approximation argument to clarify the strength of the norm.

* For each integer $j\ge0$, $`t^j K(t)`$ is a limit of such combinations. Take finite differences at zero in $w$ of $`e^{\gamma w^2}K(t-w)=K(t)e^{2\gamma wt}`$, and divide the derivative of order $j$ by $`(2\gamma)^j`$. The difference quotients converge in the norm by Taylor's theorem, since on bounded shifts all required derivatives have a polynomial times a decaying Gaussian as a common bound.
* For fixed real $\xi$, $`K(t)e^{i\xi t}`$ is approximated by polynomials times $K(t)$ by Taylor expansion. The first $q$ derivatives of the partial sums after multiplication by $K$ are bounded by a polynomial in $`|t|`$ times $`C_{\xi,q}K(t)e^{|\xi t|}`$, which has summable unit suprema. Thus the convergence is in $\mathcal N$.
* Apply Fourier inversion to the smooth compactly supported function $g/K$, then multiply by $K$. Its Fourier transform on the real line decays faster than any fixed inverse power by integration by parts, while $`\mathcal N(K(t)e^{i\xi t})\le C_q(1+|\xi|)^q`$. Truncate the integral and approximate it by finite Riemann sums in this norm. Continuity in $\xi$ on compact ranges follows by differentiating in $\xi$, adding only the factor $it$. Taking real parts proves the assertion.

For each of the fixed functions $`g_i(t)=\phi(t)t^i`$, $0\le i\le q$, choose this approximation once. The absolute sums of its coefficients may be large but are constants depending only on $q,\epsilon$ and the fixed choices.

## Returning to actual columns

Let $`D_k`$ be the supremum over $`s\in I_k`$ padded by ten of the absolute **pre-deletion** response at test budget $k$ from the coefficients at that same budget alone. For a center $a$ in the definition of $`H_k`$ and an approximating shift $w$ we can take $s=a+w$. Equation (27) shows that

```math
T_{k,k}(a+w,a+t)-K(t-w)
```

has norm tending to zero uniformly when summed over the unit intervals meeting $`I_k-a`$ padded by two. Indeed convergence on any fixed compact interval holds for all derivatives through $q$. The remaining unit suprema have a summable Gaussian tail out to bounded multiples of $\sqrt k$, then cost at most $`O_q(L^2)(e^{-ck}+L^{-6})=o(1)`$ in total, by the global estimate there with adjusted constants. Consequently each approximating translate, tested against $v$ at $`t=y_m-a`$, costs at most $`D_k+o(1)V_k`$. Here we have also replaced the smooth approximation by the exact pre-deletion response using (25) with $B=q+2$ and the second estimate in (34).

We deduce

```math
V_k\le C_q H_k\le C_{q,\epsilon}D_k+
(C'_q\epsilon+o(1))V_k.
```

Choose $\epsilon$ sufficiently small, then $n$ sufficiently large. This gives $`V_k\le C_q D_k`$, with a possibly larger constant. This use of fixed precision avoids a quantitative inversion of the Gaussian at the smallest integer spacing.

For $u\gt k$, pair (26) with the same smooth partition over $`O(L^2)`$ intervals. Equation (25) and (34) again pay for returning to the actual pre-deletion response. The contribution from this budget to any test at $u$ is at most $`C_q L^{C_q}\binom uk V_k`$. Budgets above $u$ contribute zero. Hence if $Z$ is the maximum absolute pre-deletion test response of the full mixture,

```math
V_u\le C_q L^{C_q}\left(Z+\sum_{k\lt u}\binom uk V_k\right).
```

With $`A=C_q L^{C_q}`$ enlarged to at least one, divide by $u!$ and apply [the factorial recurrence](Scales.lean) to $`V_u/u!`$. The sum of $Z$ and the first $h$ scaled values is at most $`(1+A)^h Z`$. Since $u\le L$, it follows that $`\sum_k V_k\le2^{O_q(L\log L)}Z`$.

Apply the first inequality in (34) only now, so the loss $`n^q`$ occurs once. Using $`a_{k,m}\ge2^{-L^2/4-O(L)}`$ and the [source deletion estimate](grid.md#deleting-sources-is-small-on-this-list) gives

```math
\sum_{k,m}|c_{k,m}|
\le2^{L^2/4+O_q(L\log L)}
\left(\max_W|Y(W)|+2^{-m_{\min}/2}\sum_{k,m}|c_{k,m}|\right).
```

Since $`m_{\min}`$ grows faster than every fixed power of $L$, this proves (32) by absorption.

## Scope and falsification

Every fixed number of consecutive alternating sizes at a budget is covered, as are arbitrarily many such groups with bounded local counts. A leading-constant improvement within the stated rank and cutoff model would therefore require **unboundedly many sign changes** somewhere in windows of width $1/\sqrt k$ in $\ln m$. This is only a necessary condition. The constants in the derivative and approximation arguments depend on $r$. We give no estimate for growing $r$.

A falsifier for (32) would be a fixed $r$, unit absolute coefficient sum and allowed laws on an unbounded sequence of $n$ for which every triangle refinement has mass below $`2^{-(1/4+\epsilon)L^2}`$ in absolute value for some fixed $\epsilon\gt0$. More generally a loss in the exponent growing faster than $L\log L$ would contradict the stated error. No claim is made about different observables, conditional changes of the block construction, arbitrary extensions above the character cutoff or arbitrary signed witnesses.
