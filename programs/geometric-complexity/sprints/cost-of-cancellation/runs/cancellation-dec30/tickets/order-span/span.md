# How many directions does the order change?

**TENSOR · signed · author deductions.** Take the [order test, equation (1)](https://github.com/amcnamara/research-complexity/blob/73ab94fe21d7abd7bf255eb951a7734bb458527d/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/residuals.md) with $t$ selectors, $p$ left labels, $q$ right labels and $`D=n(n+1)/2`$ for $`n=t+p+q`$. All sizes are positive. On each selector $i$ order its payload labels and let $`A^j_{ia}`$ indicate that left label $a$ precedes right label $j$. Allow independent orders at the different selectors. Write $E$ for the $pq$ raw coordinates of left-right products. They are priced by $X$. In fixed coordinates the maps and their ambient space are

```math
 (M_A X)_{ij}=\sum_a A^j_{ia} X_{aj},\qquad
 \mathcal V=\{M: M_{(i,j),(a,h)}=0\ \text{if }h\ne j\}.
```

### A single bank costs exactly the dimension

Suppose after fixing the order the observed linear map has the form

```math
               B+U\,\mathop{\mathrm{diag}}(s(A))\,V .                         \qquad (1)
```

The two linear maps and bypass $B$ are fixed for the entire family. One scalar switch costs one irrespective of fan-out. Even arbitrary real settings $`s_g(A)`$ are allowed without paying for how they are chosen. A binary choice between two fixed linear forms at a wire fits (1) by subtracting one of them. Any fixed linear processing before or after, including signed reuse, is absorbed. This is a representation of maps, with no requirement here to generate a switch pattern from a price.

**The minimum number of scalar positions in (1) is $tpq$.** Each position contributes one fixed outer product times a scalar. A change of one adjacent left-right pair at one selector changes exactly the coefficient $`(i,j;a,j)`$, by one up to sign. Every such swap is available even when the right labels have one fixed order throughout. Thus the difference space is $`\mathcal V`$, of dimension $tpq$. The coordinate outer products with the indicated binary coefficients witness equality in the representation model. It also suffices to realize the differences from a fixed reference. No upper bound for computing the control bits or the scalar support follows. The repeated maps $`A^1=\cdots=A^q`$ instead span just $tp$ dimensions.

Full dimension itself is classical. Compare the full-dimensional projection in [Grötschel, Jünger and Reinelt, pp. 44–45](https://www.zib.de/userpage/groetschel/pubnew/paper/groetscheljuengerreinelt1985c.pdf#page=2). Here we also need a product **inside** the bipartite projection, with some orders pinned.

### Joint changes of the maps

Fix the right order, and fix a left tie-break for labels inserted in the same gap. In the $tp$ disjoint sets of coefficients indexed by $`(i,a)`$ we may choose the number of earlier right labels independently from zero through $q$. Each choice gives a suffix indicator. These $`q+1`$ points are affinely independent by successive differences. The resulting set is a product of $`m=tp`$ simplex vertex sets.

An affine space of dimension $d$ contains at most $`(1+d/m)^m`$ of these maps. Project to the first component. If the image dimension is $`d_1`$, at most $`1+d_1`$ of its simplex vertices occur and each fiber has dimension at most $`d-d_1`$. Continue on the underlying direction kernel, obtaining $`\prod_h(1+d_h)`$ possibilities with $`\sum_h d_h\le d`$. Apply arithmetic-geometric mean. This works with extraneous coordinates and arbitrary offsets.

If there are at most $K$ **joint settings of the surrounding maps**, and at each setting all responses lie in an affine space of dimension at most $d$, then

```math
                d\ge m\left((q+1)K^{-1/m}-1\right).                         \qquad (2)
```

No independence between the setting and the order is needed. One can exchange $`p,q`$ for this test by fixing the left order instead. At balanced sizes a menu of $`\exp(O(D))`$ settings still needs $`\Omega(n^3)`$ dimensions per largest space. Even $`K\le q^{(1-\epsilon)m}`$ for fixed $`\epsilon\gt0`$ forces $`\Omega(n^{2+\epsilon})`$. For a bank of $b$ switches with all remaining changes determined by $h$ common binary settings, use $`d=b`$ and $`K\le2^h`$. In a multilayer switched linear graph, fixing every switch off an antichain leaves just such a bank. In particular $h$ other binary switches must satisfy

```math
           h\ge m\log_2\frac{q+1}{1+b/m}.
```

When different destinations use different resolutions of the same graph, the number of simultaneous settings can exceed $`2^h`$. This last substitution for $K$ requires one common word on those $h$ switches.

### A price on individually changing contexts

More generally, in a single joint setting suppose the map is a fixed offset plus a sum over physical labels. Give label $g$ cost $`k_g`$ equal to the affine dimension of its realized matrix contributions as the order varies **within** that setting. Changing only the coefficient of a fixed outer product costs at most one dimension. Choosing a scalar multiple of one of $k$ fixed matrices costs at most $k$. If both ends of an outer product vary in spaces of dimensions $`a_g,b_g`$, the cost is at most $`a_g b_g`$, or the actual smaller dimension can be used. Linear dependence and cancellation are allowed. For every setting the sum of the $`k_g`$ bounds the dimension of the total variation there. Use the maximum such sum in (2).

In particular with one setting and $`k_g\le k`$ one gets $`G k\ge tpq`$. For balanced sizes $`k=o(n/\log n)`$ suffices to exceed $`D\log D`$ in physical labels. An arbitrary $`k=o(n)`$ alone does not give that rate by this inequality. The global menu size and the number of alternatives of one label are different parameters. A product of many small menus can be large.

## What is available in an actual signed graph?

Let one deterministic finite acyclic real signed affine and binary maximum graph compute the support of the binary correlation hull on **all** real prices. Direct raw wires, skips, depth, fan-out and redesign are unrestricted. Count its $G$ physical maxima once each. Pointwise $`o(\lambda)`$ error on each ray $`\lambda w`$ as positive integers $`\lambda`$ diverge suffices. Scale every signal by $`1/\lambda`$ there and take the limit. Gate induction drops biases and yields exact support. All ties below refer to this homogeneous graph. Neither a bit bound nor a finite-box transfer is asserted.

Write each maximum as its second input plus the positive part of its gap. After collecting affine terms, let

```math
 d=Lw+Nh,\qquad h=[d]_+,\qquad f=\ell^\top w+c^\top h,
 \qquad r=c+N^\top\delta,\qquad \delta=\sigma\odot r.                        \qquad (3)
```

Here $N$ is strictly lower triangular in topological order, $`\sigma`$ a binary resolution and $`\odot`$ coordinatewise multiplication. The output gradient on substitution is $`\ell+L^\top\delta`$. This is reverse accumulation after summing **all** signed paths.

Use the price family of [BRIDGE (1)](https://github.com/amcnamara/research-complexity/blob/73ab94fe21d7abd7bf255eb951a7734bb458527d/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/residuals.md#order-arrays-and-actual-continuations). With $X$ in a bounded open positive box and penalty $P$ above its total, give the score

```math
 P\left(1-(\textstyle\sum_i y_i-1)^2\right)+\sum_{aj}X_{aj}x_a z_j
 -\sum_i y_i\left(\sum_a x_a\sum_j(1-A^j_{ia})X_{aj}
                       +\sum_j z_j(M_A X)_{ij}\right).
```

Exactly one selector is necessary at a winner. Each edge charges its later endpoint and rewards joint inclusion. Thus every prefix wins, and any additional ties remain. For each $`(i,j)`$ take the difference of two winning vertices, through $j$ minus just before $j$ in selector $i$. They differ in one bit. For each vertex choose an actual full-dimensional continuation with that unique winner incident to the tested price. Add a small direction strict for that binary vertex, perturbed generically to avoid the finitely many proper formal gap hyperplanes. Identically tied gates on an open cell may be resolved consistently either way. The formal gradient on that open cell equals the vertex. An arbitrary formal choice at the original tie would not suffice.

For each order let $`Q_A`$ have columns $`\delta^+-\delta^-`$ for these continuations. Choices may differ by column. With $R$ denoting the selector-right coordinates,

```math
                  Q_A^\top L_E=M_A,\qquad Q_A^\top L_R=I_{tq}.              \qquad (4)
```

Indeed subtraction cancels $`\ell`$. At $`x_a z_j`$ the change is exactly the before-bit $`A^j_{ia}`$, and the selector-right change is the indicated unit vector. Equation (4) holds for **every** valid set of continuation choices. This uses ambient gradient coefficients, without differentiating the price parametrization that already contains $`M_A`$.

For fixed right order the changes outside $E$ are constant across the family. Only products with the flipped label can change, and the earlier right labels are fixed. With $C$ the complementary coordinate set, let $S$ be **any** set of $`D-pq`$ independent pivot rows of $`L_C`$. They exist because $L$ has full column rank. A direction killed by $L$ would give linear output on the entire line, while the origin, unit-bit vertices and two-bit vertices span the price dual and force nonzero width in every nonzero direction.

Put $`T=[G]\setminus S`$ and denote the transpose of row $g$ of $`Q_A`$ by $`q_g(A)`$. Subtract (4) at a reference order $`0`$ and use $`(Q_A-Q_0)^\top L_C=0`$. This gives

```math
 \begin{aligned}
 M_A-M_0&=\sum_{g\in T}(q_g(A)-q_g(0))\,b_g^\top,\\[0pt]
 [b_g^\top]_{g\in T}&=L_{T,E}-L_{T,C} L_{S,C}^{-1} L_{S,E}.
 \end{aligned}                                                               \qquad (5)
```

This inverse is fixed. Thus for $`\kappa_g`$ the affine dimension of the actual backward vectors $`q_g(A)`$ across these orders,

```math
 \sum_{g\in T:\,b_g\ne0}\kappa_g\ge tpq,\qquad
                 G\ge D-pq+\frac{tpq}{\max_g\kappa_g}.                     \qquad (6)
```

It is enough to impose a context bound for **one** valid selection of continuations and pivot set. Minimization over such choices preserves the inequality. If only $K$ joint conditions are used, apply (2) after the same elimination within each. This yields a priced class of actual scalar graphs, regardless of width across a cut.

## Inverses, changes of basis and different continuations

For any common compatible resolution $`\Sigma=\mathop{\mathrm{diag}}(\sigma)`$ at order $A$, define

```math
 F_A=(I-N\Sigma)^{-1}L_E,\qquad J_A=(I-\Sigma N^\top)Q_A.
```

Direct multiplication gives $`M_A=J_A^\top F_A`$. The row of $`J_A`$ is zero at a strict gate since both continuations use that bit. One may change basis among tied rows by $`F\mapsto BF`$, $`J\mapsto B^{-\top}J`$ there. This preserves the full map. A single fixed basis permits ordinary fixed-space arguments. An order-dependent invertible change can alter the dimension of a **row contribution**, even though it cancels in the product. Rows of a changed basis have no automatic identification with physical gates. Equation (5) avoids a basis choice in tie space.

An order-dependent inverse can itself change span. If $`B_A`$ is invertible and $`T_A=B_A^{-1}D_A`$, then

```math
 T_A-T_0=B_A^{-1}\big[(D_A-D_0)-(B_A-B_0)T_0\big].
```

A fixed dictionary for the bracket remains a dictionary of the same size for a fixed inverse. Otherwise the transformed directions must be included in the budgets above. For example on blocks of sizes $`m,1,m`$, put a column $`\beta`$ in position $`(1,2)`$ and a row $`\alpha^\top`$ in $`(2,3)`$ of a strictly upper triangular matrix $H$, zero elsewhere. The inverse of $`I-H`$ is $`I+H+H^2`$. Its $`(1,3)`$ block $`\beta\alpha^\top`$ spans $`m^2`$ dimensions as the two binary vectors vary, although $H$ varies in $`2m`$ dimensions. Nilpotence alone is insufficient.

Even one varying linear map on the output side of (1) can rotate a scalar switch into many different directions. Even a fixed map does not suffice if each output coordinate can use a different bit of the same physical label. The correct setting there is an **entire vector of bits or backward coefficients**. A fixed functional with arbitrary switches chosen separately for $h$ destinations can produce $h$ independent rows of variation at that label. None of these operations invalidate the span of the required family. They invalidate counting only one direction per gate without verifying a common context.
