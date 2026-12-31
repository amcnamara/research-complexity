# What a fresh support dual can change

[Assignment](../../../../SPRINT.md) · DUAL · [slack obligation](../../../../../../OBLIGATIONS.md) · Author derivation. Initial checkout and all earlier repository sources below at `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79`.

For a **fixed supplied lift and copy**, joint optimization over translations and column preimages attains a minimum. Fresh duals can strictly improve it. They can also leave arbitrarily large losses. The example with the moving cube gives the exact value on all canonical rows. There is no assumption of bounded coefficients, unique optima or bounded fibers.

## 1. Two minima

Use the brief's finite sets of rows and columns. Write $C$ for the tested body, $Q$ for its addition and $R=C+Q$ for their sum, after any common face and linear projection. The supplied lift is $`Fy\le g,\ Hy=d`$ with output $`\pi(y)=Py+e`$. Choose a single $`q\in Q`$ and $`\pi(y_B)=c_B+q`$ in this lift for every column. Use the same preimage at repeated points. Write

```math
 s_B=g-Fy_B,\qquad m_i=\min_B(s_B)_i,\qquad
 U_A=\{u\ge0:P^\top w_A-F^\top u\in\mathrm{im}\,H^\top\}.
```

Tightening replaces $g$ by $g-m$ and projects to $T$. Fix any column $`B_A`$ attaining the row's true support on $C$, for example a singleton meeting the row. Write $`U_A^0`$ for the old support-optimal inequality multipliers. They minimize $`u\cdot s_{B_A}`$ over $`U_A`$, independently of the choice of preimages. Then

```math
\begin{aligned}
 \lambda_A\delta_A
 &=h_T(w_A)-w_A\cdot q-h_C(w_A)
 =\min_{u\in U_A}u\cdot(s_{B_A}-m),\\[0pt]
 \lambda_A\delta_A^{\rm old}
 &=\min_{u\in U_A^0}u\cdot(s_{B_A}-m)
 =h_Q(w_A)-w_A\cdot q-\max_{u\in U_A^0}u\cdot m .
\end{aligned}
```

Indeed, subtracting the value at $`y_{B_A}`$ eliminates both the equality multipliers and the output constant. Apply finite LP strong duality before and after tightening. Both feasible images are nonempty and bounded, the latter retains every column, and the stationarity equations are unchanged. The old expression credits subtraction of the coordinatewise minima from the actual lift slacks, with the best old optimal row allowed **separately at every price**. Thus $`0\le\delta_A\le\delta_A^{\rm old}`$. A row has zero fresh residual exactly when a feasible dual uses only inequalities tight at the chosen winning column after tightening. Equivalently one such dual is supported on the intersection of these tight sets over all winning columns, since its gap at each is the same.

Let $`V=\min_{q,(y_B)}\max_A\delta_A`$ and define $`V_{\rm old}`$ analogously. The minima exist even for unbounded fibers. Each $`U_A`$ is a nonempty pointed polyhedron in an orthant, and the old set is a nonempty face. The minima in the display are attained at vertices since the cost vector is nonnegative. Choose a minimizing column for each coordinate of $m$ and a minimizing vertex candidate for each row. For fixed choices impose the column comparisons and upper bounds on the values at the chosen vertices by a common scalar after normalization. This is a polyhedron including the original feasibility requirements. Taking the finite union over choices gives precisely the feasible upper bounds after projection to that scalar. This union is closed, nonempty and bounded below by zero. This characterization makes no efficiency claim or change to the inequality budget.

These equations use **actual feasible preimages** and permit new duals after the right sides change. The earlier [fixed row cone, (3)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder/cone.md) also permits abstract replacement columns in a fixed factorization. Its optimization has different constraints.

## 2. A segment whose motion survives tightening

On a base lift with visible point $x$, let $`0\le f(x)\le1`$ be affine. To add $`[0,Mv]`$, $M\gt0$, output $`x+Msv`$ with

```math
 0\le u\le f(x),\qquad 0\le z\le1-f(x),\qquad s=u+z .
```

Every $`s\in[0,1]`$ is possible at each $x$ by proportional splitting. Tighten these four inequalities at arbitrary preimages. Write $a,b,c,d'$ for the minima of $`u,f(x)-u,z,1-f(x)-z`$, respectively. At **each selected base point** the new interval for $s$ is exactly

```math
 [a+c,\ 1-b-d'],\qquad
 1-a-b-c-d'\ \ge\ \max_B f(x_B)-\min_B f(x_B).
```

The two new intervals are nonempty there, and their endpoints add. The width estimate follows from $`a+b\le\min_B f(x_B)`$ and $`c+d'\le1-\max_B f(x_B)`$. It holds simultaneously for multiple such segments with independent variables. In particular, if the range is one, none of those four inequalities tighten. In the product presentation use the same count by taking capacities $`1/2,1/2`$ constant instead. With a common split across all columns these bounds tighten to points at any scale.

### Both equality and strict improvement

Use $`C=C_n`$ with $`n\ge3`$, all canonical rows and columns, $`Q=[0,M(e_1-e_2)]`$ on singles and $`f(x)=x_3`$. Start with any lift of $C$ costing $`b_0`$ inequalities, for instance its vertex simplex at $`2^n`$. The addition costs two. Here are the exact minima.

| Supplied lift of $R$ | Count | $V$ | $`V_{\rm old}`$ |
|---|---:|---:|---:|
| Product | $`b_0+4`$ | $0$ | $0$ |
| Coupled split | $`b_0+4`$ | $M/2$ | $M/2$ |
| Coupled split with one more variable | $`b_0+7`$ | $0$ | $M/2$ |

In the coupled split the third single always equals the column bit, so the range is one for **every** $q$ and choice of preimages. At the column $`\{1,2\}`$ both singleton prices win. Its parameter $s$ can move to either endpoint in the tightened lift. The two residuals are at least $M(1-s)$ and $Ms$. The upper bound follows already before tightening at the midpoint translation since every row has slope $`0,1`$ or $-1$ on $`e_1-e_2`$. For the product use the midpoint and a fixed split. Optimal multipliers separately supporting the two factors remove the full added loss by minima subtraction.

For the last line introduce $r$ with $`s-1/2\le r,\ 1/2-s\le r,\ r\le1`$. The projection is unchanged. At every old optimum one can take $r=3/4$, making all three bounds strict. Complementary slackness forces zero multipliers there for **every** old optimal dual. Restricting such a dual to the earlier system gives an old optimum, and the earlier lower bound still applies to subtraction. Yet choosing $`s=1/2,r=0`$ in all columns forces $s=1/2$ after tightening, giving zero fresh residual. These three inequalities illustrate the effect of a presentation change. No minimality of the lift is claimed.

## 3. Exact value for the moving cube

Take the [moving cube and pinned repair](../../../../../../CONTROL.md#why-this-cannot-settle-the-problem), scaled by $M$. Write $`g_i=(n+1)e_i-\sum_{j=1}^n e_j`$ on singles. The addition $`Q=M\sum_i[0,g_i]`$ costs $2n$ inequalities. Split each of its $n$ parameters as above with $`f(x)=x_{12}`$ on the **pair** coordinate of $`x\in C_n`$. The coupled and product lifts each cost $`b_0+4n`$. Use all canonical nonempty rows and all columns on the first $`2\le k\le n`$ bits with zeros elsewhere. Then

```math
 V=V_{\rm old}=M\lfloor k^2/4\rfloor
 \quad\text{in the coupled lift},\qquad
 V=V_{\rm old}=0\quad\text{in the product lift}.
```

The addition never changes a pair coordinate. The empty and $`\{1,2\}`$ columns force both extremes of $f$. For each nonempty proper row $A$ choose a two-bit column with one label in $A$ and one in $`[k]\setminus A`$. Its base point is forced to be exactly that word point. Indeed the pair equal to one forces those two bits to be one in every word of any convex representation. The other pairs equal to zero exclude any further bit. The whole scaled cube can still move over that winning point after tightening. Thus the support at every such row is unchanged.

Write $`q=M\sum_i\theta_i g_i`$, $`0\le\theta_i\le1`$. For a uniform row of size $`1\le m\lt k`$, the support of $Q$ divided by $M$ is $`m(n+1-m)`$. Its mean evaluation at $q$ divided by $M$ is

```math
 \frac{m(n+1-k)}{k}\sum_{i\le k}\theta_i-m\sum_{i\gt k}\theta_i
 \ \le\ m(n+1-k).
```

The mean residual is at least $`Mm(k-m)`$. Use $`m=\lfloor k/2\rfloor`$. Taking $`\theta_i=\mathbf1\{i\le k\}`$ attains that worst-case bound already on the original lift, including zero loss on the full row. The product proof again freezes the extra parameters at one common translation.

**Boundary checks.** In the pinned repair the last bit is one, single weights vanish and pair weights are one between the pin and row labels and minus two inside the row. For intersection size $t$ the scores are $`2t-t^2`$ with the pin and $`-t(t-1)`$ without it. The support is one on the whole body. Every cube translation has zero loss there. Likewise $`Q=\{0\}`$ or a box at its high singles and low pairs corner has zero loss on all ordinary rows, in every supplied lift. This example alone leaves the choice of copy open.

**Checks.** Run `python3 -B intervals.py` from this directory. [The exact replay](intervals.py) checks 1,225 pairs of interval splits, 17 segment positions and 4,923 grid translations for the moving cube through $n=6$. The projection, complementary slackness and optima for arbitrary real choices are hand arguments.
