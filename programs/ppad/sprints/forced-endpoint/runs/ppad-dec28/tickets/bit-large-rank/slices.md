# Which affine histories can support an advantage?

Keep the [same model, witness, signs and cost](path.md). Here each ordinary test uses polynomially many gates with **original literals** and unrestricted AND and OR fan-in. We prove the requested ordinary cost with $`k=\lfloor n/2\rfloor`$ for a class of affine histories described below. The criterion is applied separately at each terminal. It does not constrain how earlier replies choose the subsequent formulas.

## Test on a terminal

Let $`H=a_0+V`$ be the nonempty affine history of a terminal, ignoring ordinary answers. Let $B$ be the polar form of $Q$, so

```math
B((x,y),(x',y'))=x\cdot y'+x'\cdot y.
```

Choose an integer $m$, a linear subspace $`L\le\mathbb F_2^m`$ and a linear map $`T:\mathbb F_2^m\to\mathbb F_2^{2n}`$ with $`T(L)\subseteq V`$. There is no injectivity requirement. Use the parameters

- $`b\ge1`$, an upper bound on the Hamming weight of each row of $T$,
- $h$, the rank of $`u\mapsto B(Tu,-)\vert_V`$ on $L$,
- $`D=\#\{\omega\in L^\perp:|\omega|\le 5d\}`$ for an integer $`d\ge b`$.

Let $M$ bound the number of clauses in any product in (1) of [the reduction](path.md). For $S$ gates per question, $`M=\max(2,rS+2n)`$ suffices after folding constants, merging unit clauses and handling any identically false products separately. Write $`\ell=\lceil\log_2 M\rceil`$, $`W(m,j)=\sum_{i=0}^{\min(j,m)}\binom mi`$. For every such product $F$ the following holds with absolute positive constants $c,C$.

```math
\left|\mathbb E_H\sigma F\right|\le\space
DM\,2^{-\lfloor d/b\rfloor} + C\sqrt{DM^3}\,\exp(-c d/(b\ell))\space
+ (1+M)\sqrt{2^{-h}W(m,2d)}.\qquad (4)
```

In particular suppose, with uniform constants at all nonempty terminals, that

```math
m=O(n),\quad b=O(1),\quad h=\Omega(n),\quad\space
\log_2 D=o(n/\log n)\ \text{at }d=\lfloor\delta n\rfloor
```

for some fixed $`\delta\gt0`$. Decrease $`\delta`$ if necessary to get $`W(m,2d)\le2^{h/2}`$ by the binomial sum bound. This can only reduce $D$. For polynomial $S$ and $`r\le n`$, (4) gives $`2^{-\Omega(n/\log n)}`$. In (1) only **terminal** affine histories need this bound, as the induction in [Paths.lean](Paths.lean) also makes precise. Hence $`e\le1/3`$ implies $`r=\Omega(n/\log n)`$. Larger $r$ satisfy it directly. No union over the distinct circuits at affine leaves is needed.

### Examples at half rank

1. **Few short equations.** Use $`m=2n`$, $`L=V`$, $`T=I`$. Since $B$ is nondegenerate, the radical of $`B\vert_{V\times V}`$ has dimension at most $k$, so $`h\ge2n-2k`$. The short equations are the vectors of small Hamming weight in the span of the actual affine masks. Linear minimum nonzero weight suffices. For instance, for $k$ independent uniform row samples on $`2n`$ bits, the probability of a nonempty combination of weight at most $`5\delta n`$ is at most $`2^{k-2n}W(2n,\lfloor 5\delta n\rfloor)`$. This is exponentially small for small fixed $`\delta`$. Dependence between masks after conditioning on an adaptive transcript would need separate analysis.
2. **Many simple directions.** Take $L$ to be the whole parameter cube, so $D=1$. It suffices that the columns of $T$ lie in $V$, have polar rank $`\Omega(n)`$ against $V$ and each print coordinate occurs in boundedly many columns. Arbitrarily large disjoint supports qualify if the polar rank holds. In particular, if all equations fix or identify individual coordinates up to complements, use one column per free class. These span $V$, so again $`h\ge2n-2k`$.
3. **Combining the two.** The terminal may have identifications and additional equations with few short combinations after passing to class variables. Use the class map as $T$ and the kernel of those additional equations as $L$. One can also take just a subspace of $V$ where the test works, regardless of the remaining constraints, provided the polar rank against $V$ is large. Different terminals can use different examples.

## Proof of (4)

Choose $a$ uniformly on $H$ and independently $z$ uniformly on $L$. Then $`a+Tz`$ is uniform on $H$. For each $a$, extend the expression $`F(a+Tz)`$ to **all** $m$ bits $z$. Denote its complement by $J$. This is a disjunction of at most $M$ affine systems. Each equation uses at most $b$ of the parameter bits. For functions on those bits, degree means the largest Hamming weight of a character with nonzero Fourier coefficient. Products have degree at most the sum of degrees.

### Energy on the independent cube

For any sublist of the disjunction, the sum of squares of Fourier coefficients of weight above $d$ under the independent uniform law is at most

```math
\epsilon=C_0\exp(-c_0 d/(b\ell)).
```

Here are details with absolute constants. Use the [one-stage switching bound](https://github.com/amcnamara/research-complexity/blob/6ab169feda65720c18191ede0d448fc44b82894f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-menu/matching.md#one-stage-of-the-restriction-argument) twice. A system is the complement of an OR of violated equations, expressible as a DNF of width $b$. With survival probability $`1/(2^{12} b)`$, the list has a common decision tree of depth below $t$ leaving individual depths below $`\ell`$, except with probability at most $`2\cdot 2^{-5t}`$. Below each of its fewer than $`2^t`$ leaves the remaining OR is a DNF of width at most $`\ell`$, using accepting paths of the individual trees. Apply a second restriction with survival probability $`1/(2^{12}\ell)`$. Take the second switching bound with a single output and requested individual depth below one. The extra failure probability is at most $`2^t\cdot 4\cdot 2^{-5t}`$. The common tree can be pruned where second-stage bits were fixed. On success the restricted function has decision depth below $`2t`$ and hence degree below $`2t`$ by its leaf expansion.

The combined survival probability is $`p=2^{-24}/(b\ell)`$. Given a live set $U$, average the squared restricted coefficient at a live mask over the fixed bits. By orthogonality the answer is the sum of the original squared coefficients whose masks restrict to that live mask. Thus the expected energy at weights at least $`2t`$ after restriction equals

```math
\sum_{\omega}\widehat J(\omega)^2 \Pr[\mathrm{Bin}(|\omega|,p)\ge2t]
```

with $J$ here standing for the chosen sublist. This expectation is at most the failure probability since all functions are Boolean. For $`pd\ge 16`$ take $`t=\lfloor pd/4\rfloor`$. Each binomial probability at weight above $d$ is at least $`1/2`$ by the lower-tail bound. Increasing $`C_0`$ handles $`pd\lt16`$. This establishes the energy estimate solely on the **independent** cube.

### Transfer to the dependent bits

For every **nonnegative** polynomial $R$ of degree at most $`5d`$,

```math
\mathbb E_L R =\sum_{\omega\in L^\perp}\widehat R(\omega)\le D\,\mathbb E R.\qquad (5)
```

Here the unmarked expectation is on the independent cube. Indeed $`|\widehat R(\omega)|\le\mathbb E R`$. This step accounts for the entire dependent law, including unusually likely assignments.

Discard inconsistent terms of $J$. For every system of rank above $`q=\lfloor d/b\rfloor`$ in the ambient parameter bits, select $q$ independent equations. Their joint indicator has degree at most $`bq\le d`$ and mean $`2^{-q}`$. Discarding all such large systems therefore changes $J$ on $L$ with probability at most $`DM2^{-q}`$, by (5). Each surviving system $`A_i`$ is determined by at most $q$ equations of its own and has degree at most $d$.

Write $`J'=\bigvee_i A_i`$, $`J_i=\bigvee_{j\lt i}A_j`$ and let $`g_i`$ be the Fourier projection through degree $d$ of $`J_i`$ under the independent uniform law. Following the zero-constraint argument in [Razborov, Lemma 6 and Theorem 7](https://homepage.mi-ras.ru/~razborov/bazzi.pdf#page=3), here with the first satisfied system in a fixed order, set

```math
g=\sum_i A_i(1-g_i),\qquad\space
J'=\sum_i A_i(1-J_i).
```

On the independent cube, $`\|J'-g\|_2\le M\sqrt\epsilon`$ by the energy estimate and the triangle inequality. Also $`\|1-g\|_2\le1+M`$, since each $`1-g_i`$ is an orthogonal projection of a Boolean function. Pointwise, $g$ vanishes whenever $`J'=0`$, so

```math
(J'-g)^2\le R=(1-g)^2\sum_i A_i\le M(J'-g)^2 .
```

Now $R$ is nonnegative of degree at most $`5d`$. Apply (5) to $R$. The polynomial $`P_a=1-g`$ of degree at most $`2d`$ consequently satisfies

```math
\mathbb E_{z\in L}|F(a+Tz)-P_a(z)|\le\space
DM2^{-q}+\sqrt{D M^3\epsilon}.
```

This gives the first two terms of (4). Approximating on the independent cube alone would leave the change of law unjustified.

### Averaging the sign over translates

For a fixed parameter mask $`\omega`$ put

```math
c_a(\omega)=\mathbb E_{z\in L}\sigma(a+Tz)(-1)^{\omega\cdot z}.
```

Expand the square using two independent samples $z$ and $`z+u`$ of $L$. The product of the signs is $`(-1)^{Q(Tu)+B(a+Tz,Tu)}`$. Averaging over $a$ kills every term except possibly those with $`B(Tu,V)=0`$. Such $u$ form a fraction $`2^{-h}`$ of $L$. Hence $`\mathbb E_a c_a(\omega)^2\le2^{-h}`$. This allows the directions in $`T(L)`$ to pair nontrivially among themselves. A constant restricted sign on one exceptional translate is harmless.

Expand $`P_a`$ in its **ambient** Fourier series before averaging on $L$. By Cauchy–Schwarz on the masks, its signed average on $L$ has absolute value at most

```math
(1+M)\left(\sum_{|\omega|\le2d} c_a(\omega)^2\right)^{1/2}.
```

The norm bound used here is on the independent cube. It needs no orthogonality of the restricted masks on $L$. Average over $a$ and use Cauchy–Schwarz again to get the last term of (4). Combining the estimates proves the claim.

## Why the sufficient condition is a restriction

There are half-rank histories where **no** parametrization with bounded $b$ and linear $h$ passes the short-equation test. Here is a sequence. Let $s$ tend to infinity through multiples of four, and use $`2^s`$ blocks of $s$ consecutive coordinates each, so $`2n=s2^s`$. Take a binary $`(s/4)\times s`$ matrix $P$ of full row rank whose kernel has no nonzero vector of weight below $`\lambda s`$, for a small absolute $`\lambda\gt0`$. Such matrices exist by taking independent uniform entries. The probability of dependence of the rows is at most $`2^{s/4-s}`$, and the probability of a low-weight kernel vector is at most $`2^{-s/4}W(s,\lfloor\lambda s\rfloor)`$. Take $V$ to be the product of those kernels. Query all rows on all blocks. This uses exactly $`n/2`$ rank. Every resulting history is a translate of this $V$.

Suppose $`T(L)\subseteq V`$, with $`h\ge\alpha n`$ and $b$ bounded. Denote the row block maps by $`T_i`$. Choose a fixed integer $`B_0\gt 4b/\alpha`$ and retain only the columns of $T$ of weight at most $`B_0`$. Write $U$ and $`U_i`$ for the resulting matrices and their row blocks. The sum of column weights was at most $`2bn`$. Fewer than $`\alpha n/2`$ columns were deleted, so

```math
\sum_i \mathop{\mathrm{rank}}\nolimits U_i\ge \mathop{\mathrm{rank}}\nolimits U\ge\alpha n/2 .
```

Put $`q_i=\mathop{\mathrm{rank}}\nolimits(PU_i)`$. If $`B_0(q_i+1)\lt\lambda s`$, choose $`q_i`$ columns spanning the columns of $`PU_i`$. Every column of $`U_i`$ differs from a corresponding sum of selected columns by an element of $`\ker P`$ of weight at most $`B_0(q_i+1)`$. This difference must vanish. Thus $`\mathop{\mathrm{rank}}\nolimits U_i\le q_i`$. In the other case $`q_i\ge\lambda s/(2B_0)`$ for large $s$, so $`\mathop{\mathrm{rank}}\nolimits U_i\le s\le 2B_0 q_i/\lambda`$. Hence $`\sum_i q_i=\Omega(n)`$.

Stack the $`PU_i`$ vertically. Every column has nonzero entries in at most $`B_0`$ blocks. A column basis must project onto a spanning set in each block, so its size is at least $`\sum_i q_i/B_0=\Omega(n)`$. Restoring deleted columns preserves this lower bound on rank. Every row of the stack of $`PT_i`$ belongs to $`L^\perp`$ and has weight at most $`bs`$. For any fixed $`\delta\gt0`$, take all sums of $`\lfloor\delta n/(bs)\rfloor`$ distinct rows of an independent row basis. They are distinct and count towards $D$ at $`d=\lfloor\delta n\rfloor`$. The binomial coefficient lower bound gives

```math
\log_2 D=\Omega((n/s)\log s)=\Omega(n\log\log n/\log n).
```

This defeats the asymptotic sufficient condition, including attempts to change $T$ or take only part of the history. It gives no upper bound on the cost of prediction. In particular it does not exhibit a single advantageous CNF.
