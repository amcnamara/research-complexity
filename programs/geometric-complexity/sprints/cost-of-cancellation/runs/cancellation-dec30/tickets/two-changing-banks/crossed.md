# Both data banks in one comparison table

**TENSOR · signed · author deduction.** Use the [second price family of BRIDGE, (9)](https://github.com/amcnamara/research-complexity/blob/5c656217e2a859aea5b65923c7c8701a2c3900ef/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/cuts.md#a-repeated-array-with-extra-right-data). We keep the raw coordinates fixed and now compare **every** pair of settings of the two banks. The calculations below hold simultaneously for every choice of genuine endpoint continuations. They do not use rank across a cut.

## Prices and penalties

Let $`C_n`$ be the hull of the singles and distinct pair products $`p(x)`$ of binary words of length $n$, with dimension $`D=n(n+1)/2`$. Use selector bits $y$ of length $t$, flag bits $z$ of length $q$, two data vectors $`\xi,\eta`$ of length $m$ and the remaining spare bits. All of $`t,q,m`$ are positive and $`t+q+2m\le n`$. Balanced sizes mean that all three are of order $n$, including the proportions of the parent. Write

```math
        d=tq,\qquad e=m^2,\qquad r=tm,\qquad s=qm,\qquad N_0=de=rs .
```

Use $H$ for the fourth binary bank to avoid overloading $D$. At setting $`u=(A,C)`$ with $`A,C`$ binary of sizes $`t\times m,q\times m`$, take the raw price $`w_u(X)`$ with score

```math
 \begin{aligned}
 \Psi_u &= (\mathbf1^\top y-1)^2+(\mathbf1^\top z)(\mathbf1^\top z-1)
             +\|\xi-A^\top y\|^2+\|\eta-C^\top z\|^2+\sum_{\rm spare}x_l,\\[0pt]
 w_u(X)\cdot p(x)&=P(1-\Psi_u)+\xi^\top X\eta-y^\top A X C^\top z .
 \end{aligned}
```

Square norms are Euclidean. Expand using $`x_l^2=x_l`$. The constant cancels. Fix $`P\gt0`$ greater than the total throughout an open positive box of $`m\times m`$ matrices $X$. Invalid words pay at least $P$ against a reward strictly below $P$ and nonpositive compensation. Exactly the valid words score $P$. For row vectors written as $`a_i^\top,c_j^\top`$, their vertices are

```math
 p_{u,i0}=p(e_i,0,a_i,0,0),\qquad p_{u,ij}=p(e_i,e_j,a_i,c_j,0).
```

They form a simplex by the selector singles and selector-flag coordinates. Retain all vertices. Write $`M_u X=AXC^\top`$, as a $d$ by $e$ linear map in pair indices. For $`v=(B,H)`$ the **exact** score difference is

```math
 w_u(X)\cdot(p_{v,i0}-p_{v,ij})
       =P\|c_j-h_j\|^2+((M_u-M_v)X)_{ij}.                              \qquad (1)
```

Both words pay the same $`P\|a_i-b_i\|^2`$. Only the flagged one pays the right mismatch. In particular the extra term in (1) cannot be dropped from a value comparison. Subtracting the scores from $P$ instead gives individual slacks $`P\|a_i-b_i\|^2`$ and $`P(\|a_i-b_i\|^2+\|c_j-h_j\|^2)+((M_u-M_v)X)_{ij}`$. Differentiate at fixed $P$ in any weight direction to remove the constant. Alternatively varying $P$ supplies a separate column of slopes $`\|c_j-h_j\|^2`$. This distinction also matters if the price is later rescaled.

## One physical graph

Let one deterministic finite acyclic signed affine and binary maximum graph represent scalar support on every real price. Even pointwise $`o(k)`$ error along each integer dilation $kw$ suffices. Divide the signals by $k$ and take limits gate by gate, dropping biases and retaining the same $G$ physical labels. Use this homogeneous graph throughout. Raw skips, reuse, free signed affine operations, depth and real coefficients are unrestricted.

As in [BRIDGE (2)–(4)](https://github.com/amcnamara/research-complexity/blob/5c656217e2a859aea5b65923c7c8701a2c3900ef/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/residuals.md#signed-pairing-and-triangular-coupling), replace each maximum by its second input plus the positive part of its gap. Collect affine operations in topological order. For gap vector $b$, hinge vector $h$ and a binary resolution $`\sigma`$, the graph and its reverse coefficients are

```math
 b=Lw+Nh,\qquad h=[b]_+,\qquad f=\ell^\top w+c^\top h,\qquad
 R=c+N^\top\delta,\qquad \delta=\sigma\odot R .                            \qquad (2)
```

The graph matrix $N$ is strictly lower triangular. The formal gradient is $`\ell+L^\top\delta`$. Each setting admits an open subbox with one ternary comparison record by avoiding proper zero hyperplanes of the finitely many substituted forms. No common subbox is needed. At an interior point take a genuine ambient full-dimensional cell incident to that point for each desired vertex as unique winner. Such cells exist by moving a little along a generic direction strictly exposing that binary vertex. Resolve ties identical on an open cell consistently. Its substituted gradient is the vertex. A formal resolution compatible only at the center can give a wrong gradient.

Write $`Q_u`$ for the $G$ by $d$ matrix whose column $ij$ is the change of $`\delta`$ from the no-flag to the flagged continuation. Repeated appearances of a winner may even use different such cells. All choices are fixed for the whole table. Let $E$ denote the raw $`\xi_a\eta_b`$ coordinates and $F$ the remaining raw coordinates. The matrix $`L^\top Q_u`$ lists exactly the vertex differences. Therefore

```math
       Q_u^\top L_E=M_u,\qquad Q_u^\top L_F=B_0+B_1(A)+B_2(C) .             \qquad (3)
```

Indeed the only changed coordinates involving both data words are in $E$. A flag times a left datum changes by $`A_{ia}`$. Products of two right data bits can be quadratic in $C$, which is why the single-bank terms are not assumed linear.

Let $`W_u`$ be the derivative of $`w_u`$ in $X$ and $`H_u,D_u`$ the true hinge and gap derivatives on the subbox. The two slots of one label are kept together in the stacked matrices

```math
 U_u=\begin{pmatrix}H_u\\[0pt]H_u-D_u\end{pmatrix},\qquad
 V_u=\begin{pmatrix}N^\top Q_u-Q_u\\[0pt]Q_u\end{pmatrix},\qquad
 V_v^\top U_u=-Q_v^\top L W_u=M_u-M_v.                                 \qquad (4)
```

The first equality in the pairing uses $`D_u=LW_u+NH_u`$. The second is the derivative of (1). The two forward rows per label are the slopes of the positive parts of the gap and its negative. At a positive gap the second forward row and first backward row vanish, at a negative gap the first forward and second backward vanish. At a persistent tie both forward rows vanish. In particular equal ternary signs at one label kill both of its crossed summands.

## Charges that survive arbitrary redesign

Let $`\mathcal S`$ be **any** subset of bank pairs. A rectangle in it consists of $`(A,C),(A,H),(B,C),(B,H)`$. Apply $`\Delta`$ with coefficients $`+1,-1,-1,+1`$ to the values on its four corners. Define $`h(\mathcal S)`$ as the dimension of the span of the resulting $`\Delta M`$. For each physical label $g$ let $`k_g`$ be the dimension of the span of the resulting changes in its row of $Q$. A row is a whole vector across all $d$ destinations. Free arbitrary functions of just one bank cancel. For all rectangles

```math
        (\Delta M)X=(A-B)X(C-H)^\top,\qquad
        (\Delta Q)^\top L_F=0 .                                          \qquad (5)
```

On the full product $`h=N_0`$. Each coordinate matrix unit occurs by flipping a single bit of each bank. On a product of two lists of affine dimensions $`r',s'`$ one has $`h=r's'`$ by taking tensor products of difference bases. With right bank fixed, even the ordinary affine dimension of the observed maps is at most $r$.

**Raw-row charge.** Let $I$ be any $`D-e`$ independent pivot rows of $`L_F`$ and let $T$ be the other labels. These pivots exist since $L$ has full column rank. A direction in its kernel would have linear support along the whole line, impossible for a nonzero direction since the origin, singleton and two-bit words span the space of gradients. Set

```math
 Z=L_{T,E}-L_{T,F}L_{I,F}^{-1}L_{I,E} .
```

Eliminating the pivots in (5) yields

```math
 \Delta M=(\Delta Q_T)^\top Z,\qquad
       \sum_{g\in T:\,Z_{g,:}\ne0} k_g \ \ge\ h(\mathcal S).                \qquad (6)
```

Indeed every summand is a varying vector times one fixed row, so its span has dimension at most $`k_g`$. This also works for all linear combinations with zero sum on each bank fiber, including longer alternating cycles. The same reasoning using ordinary differences and **no** pivot elimination gives the affine-dimension version on any subset. All pivots and all valid choices of cells work, hence one can take the least charge over them.

**Two simultaneous charges at every reference setting.** Fix any setting $o$, even outside $`\mathcal S`$. For each slot $l$ let $`u_l,v_l`$ be the dimensions of the spans of its rows of $`\Delta U,\Delta V`$ respectively. From (4),

```math
 V_o^\top\Delta U=\Delta M,\qquad
        (\Delta V)^\top U_o=-\Delta M .
```

At each gate $g$ with its two slots $l$, put

```math
 f_g=\sum_{l\text{ at }g:\,(V_o)_{l,:}\ne0}u_l,\qquad
 b_g=\sum_{l\text{ at }g:\,(U_o)_{l,:}\ne0}v_l .
```

The same dimension argument gives

```math
   \sum_g f_g\ge h(\mathcal S),\qquad
   \sum_g b_g\ge h(\mathcal S),\qquad
   \sum_g \left(\frac{f_g}{e}+\frac{b_g}{d}\right)
                       \ge h(\mathcal S)(1/e+1/d).                          \qquad (7)
```

The slot sets in $`f_g,b_g`$ are disjoint, $`b_g`$ uses at most one slot and $`f_g/e+b_g/d\le2`$. Charge one physical maximum the displayed combined weight. A gate whose ternary sign is constant on $`\mathcal S\cup\{o\}`$ may be deleted from both sums before computing them, by (4). More generally each of the two charges admits the following projection test. Project the observed matrix onto any linear quotient, for instance to discard directions supplied by a small set of gates. Use the dimension of the projected mixed space on the right, and the dimensions of the projected per-gate summands on the left. This follows by the same linearity.

For the full product, (6) alone gives $`G\ge D-e+N_0/\max_g k_g`$. Both sums in (7) are at least $`\Theta(n^4)`$ at balanced sizes. If any one of the three average costs $`k_g,f_g,b_g`$ is $`o(n^2/\log n)`$ then $`G=\omega(D\log D)`$, and order $n$ times a polylogarithm gives the near-cubic target. The dimensions themselves may reach order $D$ per label. No bound beyond the counting scale follows from these inequalities at unrestricted cost per gate. The [cell test](cells.md) addresses changes in the surrounding maps.
