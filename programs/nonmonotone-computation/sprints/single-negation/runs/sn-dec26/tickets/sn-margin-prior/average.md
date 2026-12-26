# A single input distribution forces a large spectral tail

**Comparison to [RANDOM's rank criterion](https://github.com/amcnamara/research-complexity/blob/31c8def72befbe8d41ca1d55643a317c736f23d1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/rank.md).** I use the constrained rounding idea from this pin. For the [table control](control.md), one fixed distribution already obstructs **every** cheap unit-penalty solution after removing the source charge. There is no need to search separately for adverse rows for different solutions. The argument uses average error and ordinary binary gates for its final separator. This is sufficient because the counting lower bound in [equation (8)](control.md#one-balanced-table-against-all-ordinary-circuits) holds in exactly this model.

## Statement

On any finite labelled domain take Boolean tests $`P_i`$ of ordinary gate cost at most $`c_i-1`$, $`c_i\ge1`$. Use nonnegative weights $`w_i`$ and let $`T=\sum_i c_iw_i`$. Assume both labels occur and the weighted sum $`a(x)=\sum_i w_i P_i(x)`$ exceeds some common $\theta$ by at least $`1/2`$ on winners and falls below by at least $`1/2`$ on losers. Thus $`T\ge1`$. Use exactly [the normalized rows at the pin](https://github.com/amcnamara/research-complexity/blob/31c8def72befbe8d41ca1d55643a317c736f23d1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/rank.md#model-and-estimate),

```math
b_x=2|a(x)-\theta|,\qquad F_{xi}=P_i(x)/b_x,\qquad
f_x=(\sqrt{w_i}F_{xi})_i.
```

For any input distribution $\mu$, let $`R_r`$ be the sum of eigenvalues after the first $r$ of the second moment $`\mathbb E_\mu f_x f_x^\top`$, in decreasing order. There is an **ordinary** circuit of average error at most $`1/16`$ and size

```math
O\big(T(1+\sqrt r+R_r)\big). \qquad (13)
```

Both the circuit and the approximating subspace may depend on $\mu$. This is an existence statement on finite arrays with positive prices. The input law here weights rows and is distinct from a law choosing a circuit before an input.

Apply (13) with $\mu$ uniform on valid addresses of the balanced table, and $`c_i=1+S_0(P_i)`$ for **all positive tests**. Every feasible unit-penalty solution has a suitable $\theta$. Even if feasibility is imposed only at valid addresses, (8) requires

```math
T(1+\sqrt r+R_r)\ge c_*M\quad\text{for all }r \qquad (14)
```

for an absolute $`c_*\gt0`$. The **same** $\mu$ works for all tests, weights, thresholds and ranks. In particular for a fixed $B$ and any $`T\le BM/\sqrt t`$ as $t$ grows, the tail at every $`r\le c_B t`$ is $`\Omega_B(\sqrt t)`$, for sufficiently small $`c_B\gt0`$. The [upper construction at excess](control.md#achieving-the-price-with-linearly-many-draws) $`\delta_t=1/(128\sqrt t)`$ gives such a price for dyadic $`t\le N`$ by taking $`w_i=p_i/(2\delta_t)`$ from the draw probabilities $`p_i`$. Its entire trace is at most $`\sum_i w_i=64\sqrt t`$, and its rank is at most $`C_*t`$. Thus both scales are attained up to constants. With the **original** charge $`s+1+S_0(P_i)`$ the price is already at least $`s+1=\Theta(M)`$. A single exact test has rank at most one. The control admits no solution of sublinear charged price.

**A second derivation of the support lower bound.** For any positive law of mean at most $`B'M/t`$ and pointwise excess at least $`\delta_t`$, again use $`w_i=p_i/(2\delta_t)`$ and take $`\theta=1/(4\delta_t)`$. This gives $`T\le B M/\sqrt t`$ with a fixed $B$ since $`t\le N`$ and $`M/t`$ grows. For any $r$ columns project onto their coordinate axes. The residual trace is at most the sum of the other weights since $`|F_{xi}|\le1`$. Optimal projection gives a tail no larger. Hence at $`r=\lfloor c_B t\rfloor`$ every such set leaves outside probability at least $`2\delta_t R_r=\Omega_B(1)`$. This recovers the head and tail condition independently of [residual resampling](control.md#necessary-support-even-after-changing-the-law). Equation (14) allows arbitrary subspaces too.

## Proof of the average bound

Remove zero weights. Orthogonally project the $`f_x`$ onto the leading $r$ eigenspace and divide coordinate $i$ by $`\sqrt{w_i}`$ to get an array $V$ of rank at most $r$. On the support of $\mu$, use the real space of functions with squared norm $`\|e\|^2=\mathbb E_\mu e(x)^2`$. Write $`e_i=F_{\cdot i}-V_{\cdot i}`$ and $`A_i=\|e_i\|^2`$. Diagonalizing gives $`\sum_i w_iA_i=R_r`$. We may use **any** rank at most $r$ approximation and its weighted mean error in place of $`R_r`$.

Set $`H=\lceil1024(1+\sqrt r+R_r)\rceil`$, $`n_i=\lfloor H w_i\rfloor`$, $`p_i=H w_i-n_i`$. Choose $`\xi\gt0`$ so small that $`2\xi\sum_i u_i(1-u_i)\le H^2/1024`$ throughout the unit box. Subject to $`V(u-p)=0`$ minimize there the continuous function

```math
\Phi(u)=
\frac{\|\sum_i e_i(u_i-p_i)\|^2+
 2\sum_i (A_i+\xi)u_i(1-u_i)}{H^2}
+\frac{\sum_i c_i(n_i+u_i)}{256HT}.
```

The feasible point $p$ gives $`\Phi(p)\le 2R_r/H+1/1024+1/256`$ by $`p_i\le H w_i`$. The price is linear, so it cancels in a symmetric perturbation.

Let $k$ coordinates be fractional at the minimum. Take a vector $z$ supported on those coordinates in the kernel of $V$. Adding and subtracting a sufficiently small multiple preserves feasibility. Average the two objectives and cancel the value at the minimum. This gives

```math
\left\|\sum_i e_i z_i\right\|^2\ge 2\sum_i(A_i+\xi)z_i^2.
```

Write $`y_i=\sqrt{A_i+\xi}\,z_i`$. On the fractional coordinates the map with columns $`e_i/\sqrt{A_i+\xi}`$ has squared Frobenius norm at most $k$. On a subspace of dimension at least $`k-r`$ its squared norm on each unit vector is at least two. Sum over an orthonormal basis of this subspace and extend the basis. Then $`2(k-r)\le k`$, so $`k\le2r`$. This step borrows [the constrained trace argument](https://github.com/amcnamara/research-complexity/blob/31c8def72befbe8d41ca1d55643a317c736f23d1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/rank.md#rounding-with-linear-constraints). Mean squared error makes a quadratic potential sufficient. It requires no entrywise bound on $V$.

Round the $k$ fractions independently to bits of their means and add $`n_i`$ to form counts $`L_i`$. Before this last step, the normalized error vector is $`F(u-p)=\sum_i e_i(u_i-p_i)`$. The extra noise has mean zero and adds at most $`k/4\le r/2`$ to the expected squared norm, since $`|F_{xi}|\le1`$. A wrong decision at threshold $`H\theta`$ needs absolute normalized error at least $`H/2`$. Writing $E$ for the resulting average error,

```math
\mathbb E\left[\frac E4+\frac{\sum_i c_i L_i}{256HT}\right]
\le\Phi(u)+\frac{r}{2H^2}
\le\frac{2R_r}{H}+\frac1{1024}+\frac1{256}+\frac{r}{2H^2}\lt\frac1{64}.
```

Hence one outcome has $`E\lt1/16`$ and price below $`4HT`$. For $`J=\sum_i L_i`$ count its answers with $`O(J+1)`$ ordinary gates. Three bits in a column can be replaced by a parity bit and a majority carry at constant cost using paid NOT, AND and OR gates. Each step removes one bit. When at most two remain per column, add the two binary numbers and compare with the rounded-up integer threshold in $`O(\log(2+J))`$ gates. Thresholds outside the range use constants. Since $`J\le\sum_i c_i L_i`$, this proves (13). These adders use negation. They are legitimate for the ordinary lower bound in (8). They give no gate bound for an exact positive separator.

## Verification

[Average.lean](Average.lean) proves the symmetric perturbation calculation on finite real arrays and the joint error and price estimate. In the array calculation absorb square roots of the row probabilities into the vector coordinates. Both axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Projection, the orthonormal basis argument, sampling and ordinary gate counting are hand proofs. The receiving rank argument addresses exact positive separation with uniform control over the rows. This comparison is for its application to a family hard under a fixed distribution even for ordinary circuits.
