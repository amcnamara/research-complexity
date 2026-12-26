# Rounding many positive tests through a common subspace

**RANDOM · saving · candidate.** A low-dimensional approximation to the rows of a given unit-penalty solution suffices for linear loss, even over arbitrarily many tests of unbounded price. The dimension can be tested against **each distribution of inputs separately**. The approximating space may depend on that distribution. No ability to compute this space is needed.

## Model and estimate

Let $h$ be a nonconstant increasing bit on $m$ raw bits, with $`s=S_1(h)`$, $`M=S_0(h)`$ the exact minimum sizes with at most one NOT and with none. Count binary AND, OR and unary NOT once per gate, including input complements. Inputs, constants, wires and fan-out are free. Depth, sharing and nonuniform redesign are unrestricted. Set $`d=m+1`$. Test $`P_i`$ is any positive circuit, priced at $`c_i=s+1+S_0(P_i)`$. Use nonnegative weights $`w_i`$ of total price $`D=\sum_i w_i c_i`$. We can use one cheapest representative per truth table in optimizing the prices. All statements below concern finite arrays. Arbitrary laws may first be pooled by table without increasing mean cost.

Take nonempty sets $`Y,Z`$ of winners and losers. The [unit-penalty condition](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#two-prices) on $`Y\times Z`$ says that $`a(x)=\sum_i w_i P_i(x)`$ has a gap of at least one between the least winner and greatest loser. Fix a threshold $`\theta`$ at least half a unit from each side inside the gap. On these words define

```math
b_x=2|a(x)-\theta|\ge1,\qquad F_{xi}=P_i(x)/b_x.
```

Suppose a real matrix $V$ of rank at most $r$ has

```math
\max_{x\in Y\cup Z}\ \sum_i w_i (F_{xi}-V_{xi})^2 \le R . \qquad (1)
```

There is a positive circuit separating all of $Y$ from all of $Z$ of size

```math
O\left(d(1+\sqrt r+R)\left(1+\frac{d^2}{s+1}\right)D\right). \qquad (2)
```

On the full cube this bounds $M$ and hence $`D_2\le M+s+1`$. On the pivotal inputs of a minimum one-NOT circuit, feeding this separator to the positive continuation costs at most $s$ more. In particular if (1) holds with polynomial $`r,R`$ for any solution of price at most polynomial in $m$ times $`D_1`$, the proposed comparison follows for that family. One need not find such a solution at the optimum.

The rank is for approximation only. The new exact circuit may discard tests and use new gates. To count a supplied circuit instead of a minimum, increase $`c_i`$ accordingly. The proof also works for any fixed base charge at least one in place of $`s+1`$, changing the denominator in (2) to the same charge.

## Keeping the entries bounded

We can replace $V$ by a matrix of no larger rank, with $`|F_{xi}-V_{xi}|\le B=1+2\sqrt r`$ everywhere and error at most $`2R`$ in (1). For rank zero this is immediate. In actual rank $k$, factor the rows as $`V_{xi}=u_x^\top v_i`$ with the $`u_x`$ spanning $`\mathbb R^k`$. Choose a probability vector $p$ maximizing the determinant of $`A=\sum_x p_x u_x u_x^\top`$. A positive determinant is feasible. The derivative of the log determinant toward the point mass at $x$ is nonpositive, so $`u_x^\top A^{-1}u_x\le k`$. Consequently

```math
V_{xi}^2\le k\,v_i^\top A v_i=k\sum_z p_z V_{zi}^2 .
```

Zero each column of $V$ where any absolute entry exceeds $`2\sqrt r`$. In each such column the root mean square under $p$ was above two, while that of $F$ is at most one. Thus its original mean squared error exceeded one. By (1) these columns have total weight at most $R$. After zeroing, they cost each row at most $R$ in squared error. No extra rank is introduced. This determinant argument is the elementary direction of the [Kiefer–Wolfowitz equivalence](https://doi.org/10.4153/CJM-1960-030-4).

## Rounding with linear constraints

Use the adjusted $V$ and residuals $`e_x=F_x-V_x`$. Set

```math
\lambda=\frac1{32(B+2R)},\qquad H=\left\lceil \frac{32d}{\lambda}\right\rceil,\qquad
n_i=\lfloor H w_i\rfloor,\qquad p_i=H w_i-n_i .
```

We choose a vector $u$ in the unit box subject to $`V(u-p)=0`$. Here $p$ denotes the fractional parts. This step is a constrained form of randomized rounding. [Bansal, Theorem 1.2 and Definition 1.1](https://arxiv.org/pdf/1811.01597v3#page=2) already give concentration with linear constraints when their dimension is at most a fixed fraction of the remaining coordinates. For the present existence statement a short argument with second derivatives suffices. It also handles arbitrary real coefficients.

For each $x$ use both $`v=\lambda e_x`$ and $`v=-\lambda e_x`$. Minimize on the indicated compact set

```math
\begin{aligned}
\Phi(u)&=\frac{\sum_i c_i(n_i+u_i)}{8 H D}
       +\xi\sum_i u_i(1-u_i)+\sum_v T_v(u),\\[0pt]
T_v(u)&=\exp\left(v\cdot(u-p)-\lambda H/4
                  +2\sum_i v_i^2 u_i(1-u_i)\right).
\end{aligned} \qquad (3)
```

Take $`\xi\gt0`$ so small that its term never exceeds $`1/32`$. At $`u=p`$ the variance sum before multiplication by $`2\lambda^2`$ is at most $`\sum_i e_{xi}^2 H w_i\le2 H R`$. Thus each exponent is at most $`-3\lambda H/16\le-6d`$. There are at most $`2^d`$ terms. The minimum is below one quarter. At a minimizer the price is therefore at most $`2HD`$, and $`|e_x\cdot(u-p)|\lt H/4`$ for every row.

**At most $`2r`$ coordinates remain fractional.** Restrict the Hessian to the $N$ fractional coordinates. Each exponential contributes

```math
T_v\left(g_v g_v^\top-4\,\mathrm{diag}(v_i^2)\right),
\qquad g_{vi}=v_i+2v_i^2(1-2u_i).
```

The square of $`g_{vi}`$ is at most $`25v_i^2/16`$ since $`|v_i|\le1/8`$. In the Hessian change variables by scaling each direction coordinate by $`(\xi/2+\sum_v T_v v_i^2)^{-1/2}`$. The negative term including the concave quadratic becomes $`-4I`$. The positive term is positive semidefinite with trace at most $`25N/16`$. The scaled feasible tangent space has dimension at least $`N-r`$. Every direction in it is feasible locally in both signs. By minimality, the positive term restricted there has trace at least $`4(N-r)`$, bounded by its full trace. This proves the claim.

Finally round each remaining fraction independently to a bit of that mean, adding the integers $`n_i`$ to form counts $`L_i`$. The expected price is at most $`2HD`$. On each raw row of bits the additional error reaches $`H/4`$ in absolute value with probability at most $`2\exp(-H^2/(16r))`$ by [Hoeffding's bound](https://doi.org/10.1080/01621459.1963.10500830) for $`r\gt0`$. At rank zero there is no further error. The union over the rows costs less than a quarter. By Markov we can simultaneously pay at most $`8HD`$. Since $`V(u-p)=0`$, the first error on the raw row is less than $`b_x H/4`$ in absolute value. The total error is strictly less than $`b_x H/2`$. Thus the integer sum $`\sum_i L_i P_i(x)`$ strictly separates at $`H\theta`$. We never assume the total count was fixed.

There are $`J\le8HD/(s+1)`$ listed bits. Pay the test costs and use a [binary sorting network](https://doi.org/10.1145/1468075.1468121) on these bits to compare with $`\lceil H\theta\rceil`$. This costs $`O(Jd^2)`$ additional gates when $`J\le2^m`$. For a longer list, $h$ itself costs $`O(2^m)`$ by recursively ORing its zero cofactor with the variable AND its one cofactor. This proves (2). The argument charges the weighted total even for an arbitrarily rare expensive test.

## A distributional test for the hypothesis

Let $`f_x`$ have entries $`\sqrt{w_i} F_{xi}`$, deleting zero weights. For any distribution $`\sigma`$ on the rows, take the eigenvalues in decreasing order of $`\sum_x\sigma_x f_x f_x^\top`$. Suppose their sum after the first $r$ is at most $R$ for **every** such distribution. Then (1) holds with $`2r,2R`$.

Indeed minimize the mean of $`f_x^\top(I-Q)f_x`$ over symmetric $`0\preceq Q\preceq I`$ of trace at most $r$. For fixed $`\sigma`$ the projection on the leading eigenspace attains the tail sum, by diagonalizing the second moment. By finite-dimensional convex minimax, one such contraction works on every single row. Project on the eigenspaces of that contraction with eigenvalue at least one half. Their total dimension is at most $`2r`$ and the remaining squared error is at most $`2R`$ on each row. Divide out the column weights. The reverse implication from (1), without factors of two, follows by projection onto the weighted row span of $V$.

Consequently a superpolynomial gap forces, for **every** near-minimum law on the same hard lengths, an input distribution with a large spectral tail even after polynomially many directions. It can depend on that law and on the cutoff rank. This is a necessary condition. The spectral tail alone gives no lower bound against a different choice of tests.

## Comparisons

* Exact row rank $r$ allows $`R=0`$. This replaces the square root of support in the [earlier bound](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/rounding.md) up to powers of $d$. More generally, ignore any columns of total weight $R$ and approximate the rest by their exact span.
* When the total backward weight on each pair is at most $L$ times its net forward weight, take the threshold at the midpoint of the gap. The row of a closest loser is a single reference. Its weighted squared distance to a winning row of bits is their net gap plus twice their backward weight, at most $`(1+2L)b_x`$ for that winner. For another loser, compare both to a closest winner and add the two disagreement masses. This costs at most $`2(1+2L)b_x`$ for that loser. Dividing the reference by each row's $`b_x`$ gives (1) with rank one and $`R\le 2(1+2L)`$. Thus the estimate includes the earlier [reverse probability condition](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#why-a-little-extra-penalty-suffices). Several independent directions of large variation are now allowed.
* [Rounding.lean](Rounding.lean) verifies the scalar bound on the squared derivative, the trace implication given the two trace estimates, the exponential budget and the strict final comparison of the finite sums. Optimization, differentiation, probability and circuit construction are hand arguments.
