# Off-column rank and groups of scalar comparisons

**Signed obligation · author deduction.** With $`G`$ physical maxima in one signed scalar graph for correlation support, let $`a=tp`$ and let $`q`$ be the number of right columns, with $`t,p,q`$ proportional to $`n`$. If the zeros between columns already hold within groups of bounded size, then $`G=\Omega(n^3)`$. The quantitative version allows a shared exceptional set, overlap, high cut rank, dependent raw rows and arbitrarily varying backward coefficients.

## Responses from one actual graph

Use [ordered residuals (1)–(4)](../ordered-residuals/residuals.md) and [the data family (9)](../ordered-residuals/cuts.md#a-repeated-array-with-extra-right-data) at `5c656217e2a859aea5b65923c7c8701a2c3900ef`. Let $`D=n(n+1)/2`$, the dimension of the singles and distinct pair products of a binary word of length $`n`$. One deterministic acyclic graph with real affine maps, binary maxima, arbitrary reuse, direct price wires and depth must return the scalar support of their hull on every real price. Finite uniform absolute error is allowed. Divide the evaluated signals on rays by the dilation and pass to the limit. Gate induction removes biases and gives the exact homogeneous graph on the same physical labels. Ties below refer to this graph.

Take selector and flag bits $`y,z`$ of lengths $`t,q`$, two data banks $`\xi,\eta`$ of length $`p`$, and spare bits, with $`t+q+2p\le n`$. Fix **any** full-row-rank binary $`q`$ by $`p`$ matrix $`C`$. For each of the $`2^a`$ binary $`t`$ by $`p`$ arrays $`A`$ take the score

```math
 P(1-\Psi)+\xi^\top X\eta-y^\top AXC^\top z,\qquad
 \Psi=(\mathbf1^\top y-1)^2+(\mathbf1^\top z)(\mathbf1^\top z-1)
   +\|\xi-A^\top y\|^2+\|\eta-C^\top z\|^2+\sum_{\rm spare}x_l .       \qquad (1)
```

Entries of $`X`$ vary independently in a bounded positive box with total less than $`P`$. There is no constant after expansion and squared bits reduce to singles. Invalid words have $`\Psi\ge1`$ and score below $`P`$. Exactly the words with selector $`i`$, no flag or one flag $`k`$, the indicated data and zero spare bits win. They give a simplex by the selector and selector-flag coordinates. Use all $`tq`$ differences, flag $`k`$ minus no flag at selector $`i`$. Evaluating those endpoints for $`B`$ at the prices for $`A`$, the derivative of **no flag minus flag** is $`X\mapsto(A-B)XC^\top`$. The penalty is constant in the weights.

Normalize each maximum as an affine slot plus a hinge. Collect affine maps without copying a hinge. Write

```math
 s=Lw+Nh,\qquad h=[s]_+,\qquad f=l^\top w+c^\top h,\qquad
 \delta=\mathop{\mathrm{diag}}(\sigma)(c+N^\top\delta),
```

with $`w`$ the price, $`N`$ strictly lower triangular and $`\sigma`$ a binary continuation. Its substituted gradient is $`l+L^\top\delta`$. Choose a relatively open subbox with fixed ternary record for each array separately, by avoiding the proper zero hyperplanes of all formal substitutions. From its interior choose actual incident full-dimensional open cells, one with each specified vertex winning uniquely. A small generic perturbation favoring its binary coordinates does this and preserves all strict signs. Ties throughout an ambient cell may be resolved consistently. This keeps the true gradients even with redundant comparisons. A formal tie resolution just at the center need not work.

Let $`H_A,D_A`$ be the derivatives of $`h,s`$ along the price family, and let the columns of $`Q_B`$ be the endpoint differences of $`\delta`$ on the chosen continuations. Set

```math
 U_A=\begin{pmatrix}H_A\\[0pt] H_A-D_A\end{pmatrix},\qquad
 V_B=\begin{pmatrix}N^\top Q_B-Q_B\\[0pt] Q_B\end{pmatrix}.               \qquad (2)
```

With $`W_A`$ the price derivative, $`V_B^\top U_A=-Q_B^\top LW_A`$ since $`D_A=LW_A+NH_A`$. The true gradients give the endpoint evaluation above. On a positive gap only the first forward slot may be live, and the first backward slot is zero since both continuations use bit one. On a negative gap the roles swap. On a persistent tie both forward slots vanish. Thus each individual crossed product vanishes on a gate where the two arrays have the same ternary sign.

Fix left probes $`x\in\mathbb R^p`$, $`y'\in\mathbb R^t`$ so $`\lambda_A=(y')^\top A x`$ are distinct. Powers of two with exponents $`0,\ldots,p-1`$ and $`0,p,\ldots,(t-1)p`$ work. Test $`U_A`$ on $`xv^\top`$ and $`V_B`$ on $`y'(w')^\top`$, for right directions $`v\in\mathbb R^p,w'\in\mathbb R^q`$. Denote the responses by $`u_\ell(A,v),b_\ell(B,w')`$, where $`\ell`$ indexes a slot including its physical gate. Thus

```math
 \sum_\ell b_\ell(B,w')u_\ell(A,v)
       =((w')^\top C v)(\lambda_A-\lambda_B),\qquad
 b_\ell(A,w')u_\ell(A,v)=0 .                                             \qquad (3)
```

Any increment can be scaled into the open box at its chosen center. Arbitrary sections modulo the kernel of $`X\mapsto XC^\top`$ are also allowed. For example fix, separately at each $`A`$, any linear choice $`X_A(v)`$ with $`X_A(v) C^\top=xv^\top`$ for $`v\in\mathbb R^q`$. Then (3) holds with $`C`$ replaced by the identity on the right side. These choices precede any test of the responses.

## A simultaneous test of the columns

Choose any $`q`$ pairs $`v_j,w_j`$ with $`w_k^\top C v_j=\delta_{kj}`$, including dense changes of basis and all choices of preimages. Form the matrix for one slot with rows $`(k,B)`$, columns $`(j,A)`$ and entries

```math
 T_\ell[(k,B),(j,A)]=b_\ell(B,w_k)u_\ell(A,v_j).
```

Its rank is at most one. In their total every off-column block $`k\ne j`$ is zero, and each diagonal block has entries $`\lambda_A-\lambda_B`$. The two slots of one maximum still cost one label.

The same literal block test applies to **all independent orders** in [the original family](../ordered-residuals/residuals.md#order-arrays-and-actual-continuations). There $`A^j_{ia}`$ records that left label $`a`$ precedes right label $`j`$ in order $`i`$. In column $`j`$ the diagonal block has entries $`(y')^\top(A^j-B^j)x`$. All other column blocks vanish by prefix subtraction, also with arbitrary additional winners. At a given $`j`$ there are still $`2^a`$ distinct readings, by putting all right labels together. For the original orders use the literal right axes. A general dense change need not preserve off-column zeros for different maps in different columns. On the repeated subfamily it does. All conclusions for (1) also hold on that subfamily with $`C=I_q`$.

## The group inequality

A group $`i`$ gives any fixed linear combination $`K_i`$ of slot matrices from $`s_i\ge1`$ physical gates. Coefficients can have either sign. One can use disjoint sets of whole gates with both coefficients one, or allow overlapping sets with other weights. Permit an exceptional set $`E`$ of gates. Require only that **on diagonal blocks** the groups plus the exceptional terms reproduce the full answer. Exceptional terms may be fixed linear combinations of slots of $`E`$. Put

```math
 e=\log_2\#\{\text{ternary records restricted to }E\},\quad
 \rho_i=\mathop{\mathrm{rank}}\mathrm{Off}(K_i),\quad
 c(s)=\max\{1,s(\log_2 3)/2\}.
```

Here $`\mathrm{Off}`$ sets every diagonal block to zero and retains every other entry. Compute the rank over the reals on the **joint matrix** of array pairs, after summing the signed terms in the group. Then

```math
 q(a-e)\ \le\ \sum_i c(s_i)(\mathop{\mathrm{rank}}K_i+\rho_i)
             \ \le\ \sum_i c(s_i)(2s_i+\rho_i).                         \qquad (4)
```

**Proof.** At column $`j`$ write $`r_{ij}`$ for the rank of the diagonal block from group $`i`$. Ignore zero blocks. Each block of rank one is $`y_i(B)x_i(A)`$ and has $`y_i(A)x_i(A)=0`$ for every $`A`$, since every slot in the group has that property. Keep one bit recording whether $`x_i(A)=0`$. For groups of rank at least two, keep the ternary record of their physical gates. Also keep the record on $`E`$. Equal codes at $`A,B`$ imply that every group gives zero in entry $`(B,A)`$ of this column. For a rank-one group this follows from the bit and the zero at $`(B,B)`$. For any other retained group it follows slot by slot from the common signs. Hence the readings agree. Counting codes gives

```math
 a-e\ \le\ \sum_{i:r_{ij}=1}1+
          \sum_{i:r_{ij}\ge2}s_i\log_2 3
      \ \le\ \sum_i c(s_i)r_{ij}.
```

Overlaps require no independence. Sum over $`j`$ and apply
$`\sum_j r_{ij}=\mathop{\mathrm{rank}}(K_i-\mathrm{Off}(K_i))\le\mathop{\mathrm{rank}}K_i+\rho_i`$.
This proves (4).

For example assume $`e\le(1-\epsilon)a`$ for fixed $`\epsilon\gt0`$. Define the cost of this grouping per **original maximum** by

```math
 B_*=\frac{1}{G}\sum_i s_i(2s_i+\rho_i).
```

Then $`GB_*\ge\epsilon qtp`$. Thus $`B_*=o(n/\log n)`$ forces $`G=\omega(D\log D)`$, and polylogarithmic $`B_*`$ gives $`G=\Omega(D^{3/2}/\mathrm{polylog}\,D)`$. For a partition into groups on which all off-column blocks vanish, $`B_*`$ is at most twice the group size averaged over physical gates. A few large groups, highly shared signals and a large exceptional set with few records are allowed. Existence of **one** such grouping and compatible choice suffices on the graph being tested. The inequality holds anew on every redesign. Bound the grouping cost for the redesign to obtain a gate conclusion for it.

## A common correction space

Another sufficient condition uses linear dependence across the graph. Suppose the matrices $`\mathrm{Off}(T_\ell)`$ have a basis of $`b`$ such matrices and each nonbasis one uses at most $`k`$ basis elements. Subtract the represented combination of **whole slot matrices** from each nonbasis term. The resulting groups have zero off-column blocks and rank at most $`k+1`$. Their sum is exactly the original total. In fact the remaining combination of basis terms has zero off-column part, hence all its coefficients vanish by independence. One could apply (4) directly. More sharply, record the gates of the basis just once per column, then **one ternary sign** per nonbasis term whose corrected diagonal block there is nonzero. Each such term has at most $`k+1`$ active columns by rank additivity. This gives

```math
 q(a-e_0)\le (2G-b)(k+1)\log_2 3,                                       \qquad (5)
```

where $`e_0`$ is the base-two log count of joint signs on the basis gates. The same proof allows the actual average number of active columns, regardless of how dense the corrections are. This charges a common supply of correcting gates even when used many times. It gives no reason why a cheap graph must have few such signs or short corrections.

[Groups.lean](Groups.lean) verifies the mixed rank-one and physical sign code for distinct readings, after merging repeated physical labels in the higher-rank groups and using the full ternary count on the retained labels. Counting the actual restricted records, rank decomposition, the group bounds and the application to the price family are hand proofs.
