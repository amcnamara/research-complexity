# Where locality enters

Keep the graphs, offset and two overlapping layers of the [obstruction](obstruction.md). Two comparisons isolate the price of the **forward** change of coordinates. These use exact, deterministic width with a single shared order, chosen freely after the map.

* For affine changes the inverse can cost anything. A fixed bound on forward locality alone forces the two width lower bounds, and the pair of tests and the allowed predicate have polynomially related widths at **each cut**.
* Dropping the forward bound allows constant width in every order, even with a three-local inverse and six-local rewritten proposals on the very same inputs.

## Affine changes, with no inverse bound

Work over the binary field. A zero-preserving affine bijection is linear. For width alone we can also translate the image if we transport the exceptional word. Write $H$ for the linear part, $U_0,V_0$ for the direction spaces of the two old tests, $X=H U_0$, $Y=H V_0$, and $C=X+Y$. For a space $D$ write $`r_D(I)`$ for the dimension of its projection to a coordinate set $I$. At a prefix $I$ with complement $J$ put

```math
\lambda_D(I)=r_D(I)+r_D(J)-\dim D .
```

This is the connectivity function in [Kashyap, v1, Sections 2.1–2.2](https://arxiv.org/pdf/0705.1384v1#page=4). It equals the codimension in $D$ of the sum of its subspaces supported on one side or the other. In particular $`\lambda_C(I)\le\lambda_X(I)+\lambda_Y(I)`$, since adding the spaces induces a surjection from the direct sum of the two quotients onto the quotient for $C$.

### Cancellation at one cut

The membership matrix of a translate of $D$, with prefix rows and suffix columns, is a union of $`2^{\lambda_D(I)}`$ all-one rectangles with disjoint row sets and disjoint column sets. Indeed, after translating, each coset of the one-sided sum above is a product. Sharing even one row or one column puts two cosets together. There may also be all-zero rows and columns.

Take $`L=\max(2^{\lambda_X(I)},2^{\lambda_Y(I)})`$ and select one entry from each rectangle of the larger layer by count. The selected rows against selected columns give an identity submatrix. Delete indices of diagonal entries at the two common words and at the removed source, losing at most three. Give each rectangle of the **other** layer its own independent fair bit. Give any unused rows and columns fresh independent bits. Keep an index when its row gets zero and its column gets one. The pair is outside the other layer, so the two bits are independent. In expectation at least $`(L-3)/4`$ indices remain. For one such choice no entry among these rows and columns is in the other layer. This leaves an identity submatrix for the allowed predicate, since deleting a forbidden word cannot turn a zero into a one.

Writing $`w_F(I),w_{UV}(I)`$ for the two counts of residuals gives

```math
(L-3)/4\le w_F(I)\le2w_{UV}(I),\qquad
w_{UV}(I)\le (L+1)^2\le (4w_F(I)+4)^2 .
```

The product bound counts the two row types separately, including a possible zero row for each. This comparison uses only affine layers, at most two common words and one deletion. No locality assumption enters it.

### Forcing a large cut after changing the basis

The space $`U_0+V_0`$ consists of edge bits $`z_i\oplus z_j`$ for arbitrary vertex labels $z$ with colour zero. Its dimension is $`2n-1`$ by connectedness. A relation among edge coordinates of this space has even incidence at every vertex. On any forest the edge coordinates are independent, also seen by propagating arbitrary differences outwards from the roots.

Use the [graph bounds](graphs.md) with $`\epsilon=1/(64a)`$ and the corresponding $`B_0`$. For a block $I$ of at most $`B_0`$ new coordinates, the rows of $H$ in that block use some set $T$ of at most $`a|I|`$ old edges and possibly the colour. A relation on the projected space $C$ pulls back to a relation on these old coordinates, injectively because the rows of $H$ are independent. The latter space of relations has dimension at most $`\epsilon|T|+1`$ by the forest condition, allowing one dimension for colour. Hence

```math
r_C(I)\ge (1-a\epsilon)|I|-1 .
```

Split any order into $`q=\lceil m/B_0\rceil`$ successive blocks $`I_i`$ with prefixes $`P_i=I_1\cup\cdots\cup I_i`$. Then

```math
\begin{aligned}
\Omega(n) &\le (63/64)m-q-(2n-1)\\[0pt]
&\le\sum_i r_C(I_i)-\dim C\\[0pt]
&=\sum_{i=2}^q \big(r_C(P_{i-1})+r_C(I_i)-r_C(P_i)\big)
\le\sum_{i=2}^q \lambda_C(P_{i-1}).
\end{aligned}
```

Here $`q=o(n)`$. The last inequality counts the intersection of spans of coordinate functionals on $C$. Enlarging the second set from one block to the whole suffix cannot shrink this intersection. Some cut has $`\lambda_C=\Omega(B_0)`$, hence at least one layer does too. The identity submatrix gives the width bound at that cut, with the explicit exponent $`1/(512a)`$ or with linear exponent by existence. This argument also gives the same lower bound for the ordinary rank of the corresponding Boolean matrix over any field. It does not address nonlinear maps of unbounded inverse locality.

## Constant width with a dense forward map

Choose any spanning tree rooted at a left vertex $o$. Keep colour. For raw edge bits $x$, write $`p_o=0`$ and let $`p_v`$ be the XOR along the tree path to $v$. Print one new coordinate per nonroot vertex and one per nontree edge, the latter with value

```math
d_{ij}=x_{ij}\oplus p_i\oplus p_j .
```

There are exactly $M$ data coordinates. Put $`d_{ij}=0`$ on tree edges by convention. The inverse $`x_{ij}=p_i\oplus p_j\oplus d_{ij}`$ proves bijectivity, has locality at most three and fixes zero. The forward map fixes zero as well. Each nontree coordinate reads every edge of a fundamental cycle, so its locality grows at least as fast as the girth.

Both renamed tests require blue and all $d$ zero. For the row test $U$, the remaining condition is that all right potentials coincide. For the column test $V$, it is $`p_i=r_i\oplus r_o`$ on the left. These equivalences follow by substituting in the inverse, using the root to fix the additive constant. One flag for the common condition, a test for disagreement with the first bit seen on the right, a pin check on the left and a zero check suffice in **every** order.

For any input, $S$ lands in $V$, giving left potentials $`r_i\oplus r_o`$ and right potentials $`r_o\oplus x_{\pi_j}`$. Similarly $P$ lands in $U$, giving left potentials $`x_{\rho_i}\oplus x_{\rho_o}`$ and common right potential $`x_{\rho_o}`$. Both output blue and all $d$ zero. Substitution of the three-local inverse makes each proposal at most six-local on the full cube. With $`w=\lceil\log_2(m+1)\rceil`$ they cost at most $`2m(6w+64)`$ bits besides headers. A tree traversal and one XOR per tree edge followed by two per nontree edge encode the forward circuit in $`O(m\log m)`$ bits. All these descriptions are printable in polynomial time from the graph. A named truth table for a cycle of length $h$ would alone require $`2^h`$ entries. The circuit description changes the allowed representation of the forward map. Cheap rewritten proposals by themselves do not impose the fixed forward locality in the question.
