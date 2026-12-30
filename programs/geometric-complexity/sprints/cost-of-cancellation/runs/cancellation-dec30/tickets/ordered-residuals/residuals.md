# Two residuals on one physical maximum

**BRIDGE · signed · author deduction.** The separated matrix identity in [SLACK's variation argument](../dense-mixtures/variation.md) at `bcc45c9f1a86fdc5ef9403eb651c5b9d101dba35` holds directly on a scalar graph. It has two rows per gate, coupled by one strictly triangular matrix. Both rows use the **same** physical gate. The coefficients are signed. This proof supplies neither a nonnegative factorization nor a converse from the separated identity to a graph.

## Order arrays and actual continuations

Let $`C_n`$ be the convex hull of the singles and unordered pair products $`p(b)`$ of a binary word $`b`$, with $`D=n(n+1)/2`$. Take $`t`$ selector bits $`y`$, left payload bits $`x_a`$ for $`1\le a\le p`$ and right payload bits $`z_j`$ for $`1\le j\le q`$, with $`t+p+q=n`$. The symbol $`p`$ as a size is distinct from the vertex map. Choose independent real weights $`X_{aj}`$ in any open positive box with bounded total and a penalty $`P`$ greater than every total. For each selector fix a total order of all payload bits. Let $`A^j_{ia}`$ indicate that left $`a`$ comes before right $`j`$ at selector $`i`$. The same array may admit several orders. Fix a representative. Use

```math
 (M_A X)_{ij}=\sum_a A^j_{ia}X_{aj},\qquad
 b^A_{ia}=\sum_j(1-A^j_{ia})X_{aj}.
```

With $`u=\sum_i y_i`$, the price $`w_A(X)`$ gives the score

```math
 P(1-(u-1)^2)+\sum_{a,j}X_{aj}x_a z_j
 -\sum_i y_i\left(\sum_a b^A_{ia}x_a+\sum_j(M_A X)_{ij}z_j\right).
```

This reads only singles and pairs by multilinear reduction. With exactly one selector the loss from $`P`$ is the sum of the weights of edges whose later end alone is selected. All prefixes win. Other selector counts lose strictly. There can be additional winners. For array $`B`$ write $`p_{B,ij}^-,p_{B,ij}^+`$ for vertices with only selector $`i`$, and its payload prefix just before and through $`j`$. These two vertices form an edge since they differ in a single bit and fixing the other bits exposes them. On **every** row,

```math
 w_A(X)\cdot(p_{B,ij}^- -p_{B,ij}^+)=((M_A-M_B)X)_{ij}.                   \qquad (1)
```

The selector total, right charge and all other unchanged terms are accounted for by this subtraction.

Fix a single acyclic graph of $`G`$ physical binary maxima with arbitrary real affine gates, input skips, signed reuse and fan-out. Finite uniform absolute error on **all** real prices suffices. Divide its output at price $`s w`$ by $`s`$ and send $`s`$ to positive infinity. Induction drops biases, keeps the labels and gives exact scalar support. The records below concern this homogeneous graph. No claim about preservation of zero gaps in a biased graph at finite prices is needed.

For each array separately restrict to a nonempty open weight subbox on which every comparison has one strict sign or is identically tied. This follows by avoiding the proper zero sets of the finitely many affine gap forms after all formal substitutions. Only relative openness in weight space is used. The subboxes need not coincide. Fix an interior point for each array.

For each specified winning vertex at that point choose an ambient full-dimensional open comparison cell with that vertex winning uniquely and the point in its closure. A perturbation separating a binary vertex has entries $`+1`$ on its ones and $`-1`$ elsewhere. It can be chosen generically in an open neighborhood of that direction. Small positive steps preserve old strict comparisons, separate the winner and avoid all proper formal gap hyperplanes. A tie on an entire ambient cell may be resolved either way, consistently across every use. The resulting linear evaluation has true gradient that vertex. Make these choices once per array and vertex. They persist as compatible resolutions on the whole chosen subbox because its ternary record is fixed. All other ties remain in the true support. The two cells for one difference need not meet along a facet of the refined graph or arise from one common perturbation.

## Signed pairing and triangular coupling

Use the normalization from [the gradient calculation](../gradient-fibers/fibers.md#a-simultaneous-bound-using-actual-prices) at `62128dd487eb4b6660a7ef5fbc253ca7c6578e19`. Use $`L`$ for the raw comparison matrix and $`N`$ for the strictly lower triangular coefficients. The maximum of two slots becomes its second slot plus the positive part of their difference. Collect affine operations, without copying a maximum. With gap $`s`$ and hinge output $`h`$,

```math
 s=Lw+Nh,\quad h=[s]_+,\quad f=\ell^\top w+c^\top h,\qquad
 r=c+N^\top\delta,\quad \delta=\mathop{\mathrm{diag}}(\sigma)r.         \qquad (2)
```

Here $`\sigma`$ is a formal binary word. Its output gradient is $`\ell+L^\top\delta`$. In particular $`r_i`$ sums the signed downstream effects on the output of hinge $`i`$ before taking its bit. Reversing the slot order is allowed. Fix one orientation throughout.

On the subbox for $`A`$ let $`H_A,D_A`$ be respectively the slopes in $`X`$ of the true hinge outputs and gaps. Write $`W_A`$ for the derivative of $`w_A(X)`$. For array $`B`$, let column $`(i,j)`$ of $`Q_B`$ be $`\delta^+-\delta^-`$ on the two chosen continuations, so that $`L^\top Q_B`$ has columns $`p_{B,ij}^+-p_{B,ij}^-`$. Put

```math
 U_A=\begin{pmatrix}H_A\\[0pt]H_A-D_A\end{pmatrix},\qquad
 V_B=\begin{pmatrix}N^\top Q_B-Q_B\\[0pt]Q_B\end{pmatrix}.               \qquad (3)
```

The forward rows differentiate $`[s_i]_+`$ and $`[-s_i]_+`$. The backward rows take differences of $`(r_i-\delta_i,\delta_i)`$, the two coefficients used against these residuals. In particular the two rows in the first matrix are coupled by $`D_A=LW_A+NH_A`$ and the two in the second sum to $`N^\top Q_B`$. Substitution, or subtraction of two true-minus-formal residual identities, gives

```math
 V_B^\top U_A=Q_B^\top(NH_A-D_A)=-Q_B^\top L W_A=M_A-M_B .              \qquad (4)
```

The last equality is (1). At $`A=B`$ a positive gap has $`H_A=D_A`$ on that row and $`Q_A=N^\top Q_A`$ there, since both continuations pass the hinge. A negative gap has $`H_A=0`$ and $`Q_A=0`$ there. At a persistent tie both forward rows vanish, with no constraint needed on the backward rows. Thus **in each of the two positions** at least one of the two entire rows is zero. This is the separation in SLACK (3) at width $`2G`$. It allows both positions to have backward response at a tie. Replacing a gate by one sign-blind coordinate is unjustified.

**Tie stress test.** On the line the exact graph $`[x]_+-[-x]_+=x`$ has two ties at zero. Setting both bits to zero gives gradient zero instead of one. Both attainable strict words give one. Adding this identity on a raw input and subtracting that input can spoil a formal endpoint choice in an otherwise correct graph. Compatibility **only at the tie** is insufficient. Conversely a tied comparison may contribute in both slots. In $`[x]_+`$ the two genuine continuations have backward difference $`(-1,1)`$ in (3). A strict upstream comparison can also be masked by a later winner, as in the [minimum join](../gradient-fibers/controls.md#exact-minimum-with-masks) at the same pin. No lower bound on each backward coefficient was used.

## Count labels directly

Specialize to any binary $`t`$ by $`p`$ matrix $`A`$ repeated at every $`j`$, realizable by putting the right labels together. There are $`2^{tp}`$ arrays and $`M_A X=AX`$. For nonzero right directions $`v,w\in\mathbb R^q`$, let $`S_A(v)`$ contain the slot positions where $`U_A(xv^\top)`$ can be nonzero for some $`x\in\mathbb R^p`$. Use $`T_A(w)`$ for $`V_A(yw^\top)`$ with $`y\in\mathbb R^t`$. Write $`l_A(v,w)`$ for the number of **physical labels** in their union, charging a doubly used label only once. Then

```math
 (V_B(yw^\top))^\top U_A(xv^\top)=(w^\top v)y^\top(A-B)x.
```

As in [SLACK (6)–(8)](../dense-mixtures/directions.md) at `bcc45c9f1a86fdc5ef9403eb651c5b9d101dba35`, the crossed sets meet for distinct arrays and nonorthogonal directions. Here at each label $`S`$ uses at most one slot. Choose independently on each **gate** one of three equiprobable marks, first slot, second slot or neither. For each $`A`$ prescribe any $`v_A,w_A`$ with $`w_A^\top v_A\ne0`$. Require every position of $`S_A(v_A)`$ marked and none of $`T_A(w_A)`$ marked. The probability is at least $`3^{-l_A(v_A,w_A)}`$ by separation. Any two successful arrays must satisfy both crossed orthogonalities, so their dot product matrix on all successes is diagonal with nonzero diagonal. Hence

```math
 \sum_A 3^{-l_A(v_A,w_A)}\le q.                                        \qquad (5)
```

In particular, except on a fraction at most $`2^{-b}`$ of arrays, **every** pair of dual bases $`v_j,w_j`$ at that array satisfies

```math
 \sum_{j=1}^q l_A(v_j,w_j)
 \ \ge\ \frac{q(tp-\log_2 q-b)}{\log_2 3}.                             \qquad (6)
```

Choose a minimizing nonorthogonal pair at each array in (5) and count the exceptions. The bases may depend on the graph and the chosen continuations. This is a direct physical count, improving the factor two lost by simply identifying pairs of slots in the incidence bound. If no label is counted for more than $`k`$ basis indices on some such bases at every array, $`kG`$ bounds the left side. Without this extra hypothesis (6) is cubic incidence for balanced sizes, with no cubic gate conclusion. The ordered rank argument uses a different cost.

**Checks.** [Slots.lean](Slots.lean) verifies the finite double-sum cancellation in (4) and the three slot cases. Lean 4.19.0 at trust zero printed only `propext`, `Classical.choice` and `Quot.sound`. Selection of actual continuations, the order geometry and counting are hand proofs. The scalar transfer is separate from any lower bound for unconstrained nonnegative factors.
