# What enters an interval and how many orders it can distinguish

**Signed obligation · author deduction.** Use the same scalar graph throughout. One can pay just once for a linear space of signals shared by many interval boundaries. On a basis of the off-column sums, a joint incoming rank of order $`D`$ with bounded local lengths forces a polynomial gain over $`D\log D`$, even allowing arbitrary width at other cuts. The price requires a bound on the **joint** rank. Maximum rank at a single cut is a different parameter.

## The orders and the observations

Take $`D=n(n+1)/2`$, and the correlation hull of the singles and pair products of a binary word. One acyclic graph with real affine maps and $`G`$ binary maxima returns its support on every real price up to any fixed finite uniform absolute error. Divide on rays and pass to the limit. Induction removes biases, retains the same labels and gives exact support. Allow arbitrary input skips, sharing, depth and redesign. Collect the linear maps in any topological order so that

```math
 s=Lw+Nh,\qquad h=[s]_+,\qquad f=l^\top w+c^\top h ,
```

where $`N`$ is strictly lower triangular and $`w`$ is price. Count each maximum just once.

Use [ordered residuals (1)–(4)](../ordered-residuals/residuals.md) at `5c656217e2a859aea5b65923c7c8701a2c3900ef`. There are $`t`$ selectors, $`p`$ left labels and $`q`$ right labels with $`t+p+q\le n`$. Put $`a=tp`$. Fix the right order and independently put left label $`l`$ at selector $`i`$ after $`u_{il}\in\{0,\ldots,q\}`$ right labels. Break equal positions by label. This gives the full grid $`\mathcal U`$ of $`(q+1)^a`$ interleavings. Write $`A^j_{il}(u)=\mathbf1\{u_{il}\lt j\}`$. The weight matrix $`X`$ is $`p`$ by $`q`$, positive with bounded total less than a common penalty $`P`$. In binary variables $`y,x,z`$ for selectors, left and right, the score is

```math
 P\big(1-(\mathbf1^\top y-1)^2\big)+x^\top Xz
 -\sum_{i,l}y_i x_l\sum_j(1-A^j_{il}(u))X_{lj}
 -\sum_{i,j}y_i z_j\sum_l A^j_{il}(u)X_{lj}.
```

Add a negative single price on each unused bit. At one selector the only loss is on edges with just their later endpoint selected, so every prefix wins. Other selector counts lose. Retain additional winners. Compare the endpoints through and just before each right label.

Choose a **single** $`X_0`$ in the box avoiding all proper gap hyperplanes after all formal substitutions for all orders. This is possible by finiteness. The ternary signs at each center $`w_u=w_u(X_0)`$ persist on a neighborhood in weight space, possibly tiny. There choose actual incident open continuations to each specified winning vertex, using a small generic ambient perturbation favoring its bits. Such perturbations preserve strict signs and give true gradients. Ties persistent on ambient open cells may be resolved consistently. Arbitrary formal choices at the center could give false gradients. Nothing below requires canonical continuations.

Write $`W_u,H_u,D_u`$ for the derivatives of price, hinge outputs and gaps in weight coordinates, and $`Q_v`$ for the matrix of through-minus-before differences of the gate adjoints $`\delta=\mathop{\mathrm{diag}}(\sigma)(c+N^\top\delta)`$ on the chosen continuations. Use $`u`$ as the forward order, $`v`$ as the backward order. The contribution of a **whole gate** $`g`$ is the sum of its two residual products,

```math
 K_g(v,u)=(N^\top Q_v)_g^\top(H_u)_g-(Q_v)_g^\top(D_u)_g .
```

Here the subscript $`g`$ denotes a row. At a strict positive sign the forward gap and hinge slopes agree and the two backward rows agree on that sign. At a strict negative sign both the hinge slope and the adjoint difference vanish. At a persistent tie both forward rows vanish. Hence $`K_g(v,u)=0`$ on equal ternary signs. Summing gives $`-Q_v^\top L W_u`$. By direct subtraction of the prefix scores, the full map sends the increment $`X`$ to

```math
 \left(\sum_l (A^j_{il}(u)-A^j_{il}(v))X_{lj}\right)_{ij}.
```

Contract inputs in column $`j`$ with the left vector of entries $`2^{l-1}`$ and outputs in column $`k`$ with the selector vector of entries $`2^{p(i-1)}`$. Each $`K_g`$ now denotes a joint matrix with rows $`(k,v)`$ and columns $`(j,u)`$. The total vanishes for $`k\ne j`$. The matched block entries are differences of distinct encodings of the binary matrices $`A^j`$. All columns and all pairs use the same choices.

## Two ends and the raw term

For a consecutive interval $`I`$ let $`P_I`$ precede it and $`S_I`$ follow it. Stack the contracted derivatives horizontally over all orders and columns, denoting the resulting tables by $`W,H,D_{\rm gap},Q`$. Put

```math
 F_I=L_I W+N_{I,P_I}H_{P_I},\qquad
 R_I=N_{S_I,I}^{\top}Q_{S_I},\qquad
 K_I=\sum_{g\in I}K_g .
```

Internal terms cancel, leaving the exact identity

```math
 K_I=R_I^\top H_I-Q_I^\top F_I,\qquad
 \mathop{\mathrm{rank}}K_I\le
 d_I:=\min\{2|I|,\mathop{\mathrm{rank}}F_I+\mathop{\mathrm{rank}}R_I\}.
 \qquad (1)
```

Indeed insert $`(D_{\rm gap})_I=F_I+N_{I,I}H_I`$ and $`(N^\top Q)_I=R_I+N_{I,I}^\top Q_I`$. [Boundary.lean](Boundary.lean) checks the scalar identity `endpoints` at each pair. The formula extends to any subset by using all external indices on both sides. Consecutiveness places these external terms at two cuts. It does not eliminate $`L_IW`$.

Partition into intervals, with $`\mathrm{Off}`$ retaining entries at $`k\ne j`$ and zeroing all others. Take any basis of the matrices $`\mathrm{Off}(K_I)`$ from this partition. Denote the union of its intervals by $`E`$. It also suffices to take any spanning subfamily. Let $`h_E`$ denote the entropy in bits of all signs on $`E`$ for the uniform grid, and set

```math
 C=\sum_{I\ \mathrm{outside\ the\ basis}} c(|I|) d_I,
 \qquad c(s)=\max\{1,s(\log_2 3)/2\}.
```

For a spanning subfamily, sum only over the omitted intervals. Then

```math
 h_E\ge a\log_2\frac{q+1}{1+4C/a}.                                      \qquad (2)
```

Indeed on each fiber of those signs, every selected gate gives zero on **every pair** of orders in the fiber. Thus by spanning, the off-column entries of each omitted interval are zero there too. Its matched ranks sum to at most $`d_I`$ because it is block diagonal on the restriction. Now use [aligned columns (4)](../aligned-columns/groups.md#the-group-inequality) and [the fiber bound (23)–(27)](../aligned-columns/fibers.md) at `f3b947c9fa4466bb130342dbd6fb838bc00831b8`. In detail, a rank-one matched block that vanishes on the diagonal uses one bit to separate unequal readings, by recording whether its forward factor vanishes. For rank at least two record all ternary signs in the interval. This costs at most $`c(|I|)`$ times the rank in bits. The sum over columns of the logarithms of the numbers of matched readings on a fiber of size $`m`$ is therefore at most $`C`$. The projection bound (24) there makes this sum at least $`a(m^{1/a}-1)/4`$. Taking logs of the resulting bound on $`m`$ and using the entropy chain rule proves (2). If all omitted lengths are at most $`k`$, then $`C\le 2k(G-|E|)`$.

## The information available at selected intervals

The next rank is taken across **center values**, in contrast to the derivatives in (1). To bound the cost of the signs on $`E`$ one may subdivide its selected intervals arbitrarily. For each resulting interval $`J`$ stack the vector

```math
 z_J(u)=L_J w_u+N_{J,P_J} h_{P_J}(w_u).
```

Let $`r`$ be the affine dimension of the vectors $`z(u)`$ obtained by stacking **all** these vectors on the same order $`u`$. Equivalently it is the rank after subtracting any one reference column from the table of $`z(u)`$. It is at most $`|E|`$. If $`M`$ is the matrix obtained by stacking $`N_{J,P_J}`$ with zeros on the remaining columns, then

```math
 r\le a+tq+\mathop{\mathrm{rank}}M
 \ \le\ a+tq+\sum_J\mathop{\mathrm{rank}}N_{J,P_J}.                        \qquad (3)
```

The only prices that change at $`X_0`$ are the selector-left and selector-right totals. In (3) the term $`a+tq`$ can be replaced by the rank of the corresponding columns of $`L_E`$. One can also take the joint rank of these columns concatenated with $`M`$, or use the observed $`r`$ itself. Even a nonlinear signal crossing many cuts in the same linear combination is charged only once. A maximum of individual cut ranks cannot replace the stacked rank.

For each gate $`g\in E`$ let $`m_g`$ count the different positive-bit words of the earlier gates **within its own** $`J`$ on this grid. The word records one precisely on a strictly positive gap. Put $`m=\sum_{g\in E}m_g`$. In particular if the subdivisions have length at most $`\ell`$ then $`m\le |E|2^{\ell-1}`$. We claim

```math
 a\log_2\frac{q+1}{1+4C/a}\ \le\ h_E\space
 \le \log_2\sum_{i=0}^r 2^i\binom mi
 \le r\log_2(2\mathrm e m/r).                                             \qquad (4)
```

Use zero as the final bound when $`r=0`$. To prove the upper bound, replay the small triangular recurrence $`s_J=z_J+N_{J,J}[s_J]_+`$ with each possible preceding word. For every $`g`$ this produces at most $`m_g`$ linear forms of $`z`$. Their ternary signs determine all actual signs by forward induction. Only words occurring somewhere on the grid are needed. In particular choosing bit zero at a tie gives the true value. [Boundary.lean](Boundary.lean), `replay`, verifies the induction for a prescribed word.

On an affine space of dimension $`r`$, the number of sign vectors of $`m`$ affine forms, including zeros, is at most $`\sum_{i\le r}2^i\binom mi`$. Insert the last hyperplane. Each previous sign cell is relatively open in its affine hull and convex. If split into two signs and a zero it contributes two extra cells and a distinct sign cell on the hyperplane. The other cells contribute no increase. Constant forms do not split anything. Induction using Pascal's recurrence, from the one-cell bounds at dimension or count zero, proves the claim. For $`0\lt r\le m`$ weight the sum by $`(r/(2m))^i`$ and use $`(1+r/m)^m\le\exp(r)`$. This proves (4).

Two extensions are useful.

* Allow **any** strictly lower triangular local matrices $`B_J`$ instead of $`N_{J,J}`$. Measure $`r`$ on $`s_J(w_u)-B_Jh_J(w_u)`$. In (3) use the rows of $`N`$ indexed by $`E`$ after subtracting those local entries of $`B_J`$. Replay is still exact on every center. Thus the ordered part that one can subtract before measuring joint rank need not match the original coefficients. The choice leaves (1), (2) and all $`O_g=\mathrm{Off}(K_g)`$ unchanged.
* Alternatively layer the local recurrences by dependency depth. At stage $`j`$ let $`n_j`$ be the number of tests across all the subdivisions. On each previous sign cell these tests are affine in $`z`$. The upper bound in (4) may be replaced by
  $`\sum_j\log_2\big(\sum_{i=0}^{\min(r,n_j)}2^i\binom{n_j}i\big)`$. This handles long subdivisions with little internal dependence. The previous-cell condition is essential when changing the forms between cells.

These statements use unbounded real coefficients. No bit bound or probability model for the graph is needed. The inequalities hold for every basis after optimizing the topological order, partition, compatible continuations and local descriptions. An upper estimate on one choice suffices for a lower bound on that graph.

## Quantitative consequences

For $`r\gt0`$ the combined bound reads

```math
 (1+4C/a)(2\mathrm e m/r)^{r/a}\ge q+1.                                \qquad (5)
```

1. Let $`t,p,q`$ be proportional to $`n`$, and all interval lengths bounded by a fixed polylogarithm. If $`G=O(D\log D)`$, every selected basis costs $`a(\log_2(q+1)-O(\log\log n))`$ bits or more. For every subdivision with maximum length $`\ell\ge1`$, (4) gives

```math
 r=\Omega(D\log n/\ell).
                                                                            \qquad (6)
```

Indeed $`r\log_2(2\mathrm e G/r)=o(G)`$ if $`r=o(G)`$ and otherwise a positive fraction of $`G`$ suffices, using $`G=\Omega(a\log q)`$ by distinct full records. Equivalently if $`r\ell=o(D\log n)`$ along a family of choices, counting cost is impossible even on a subsequence. With $`\ell=o(\log n)`$ the external contribution in (3) must itself be $`\Omega(D\log n/\ell)`$, regardless of raw skips. In particular $`r=O(D)`$ on such subdivisions forces a gain. A fixed positive fraction of $`\log n`$ can also work when the constant in $`r/a`$ is controlled, by (4).

2. More precisely for fixed $`c\gt0`$ and $`r\le ca`$, $`G/a\to\infty`$ at balanced sizes. Use monotonicity of $`x\log_2(2\mathrm e G2^\ell/x)`$ up to $`ca`$ and $`C\le 2kG`$. If all omitted lengths are at most $`k\ge1`$,

```math
 G=\Omega_c\left(a\left(\frac{q}{k\,2^{c\ell}}\right)^{1/(1+c)}\right).
                                                                            \qquad (7)
```

Thus polylogarithmic $`k`$ and $`\ell=O(\log\log n)`$ give a polynomial gain. For $`|E|\le a\,\mathrm{polylog}\,n`$ at the same rank and lengths, (4) directly gives $`h_E=O(a\log\log n)`$ and $`G=\Omega(D^{3/2}/\mathrm{polylog}\,D)`$. The same near-cubic conclusion holds for polynomial $`G`$ if $`r=O(a\log\log n/\log n)`$ and $`\ell=O(\log n)`$.

3. When **all** gates are included, $`C=0`$ and no entropy can be lost. This special case is a region count. For example take $`q=\lfloor n/\log_2 n\rfloor`$ and split the remaining bits equally between $`t,p`$ up to rounding. If every block has length $`\ell=O(\log\log n)`$ and the joint rank of $`M`$ in (3) is $`O(D/\log n)`$, then $`r\le a(1+O(1/\log n))`$. Since the full records distinguish $`(q+1)^a`$ orders, (4) yields $`G=\Omega(a q/2^\ell)`$. Here $`(q+1)^{1/(1+O(1/\log n))}=\Omega(q)`$. One may use (3) with the local subtractions above. This reaches $`D^{3/2}`$ up to logarithms at a rank scale where a maximum-cut product of order $`D^2`$ alone gives only counting order.

The distinction in (5) is that it is enough to control the inputs of intervals spanning the **off-column sums**. All omitted intervals can have unrestricted incoming and outgoing rank at the price $`C`$. There is no proof that a general counting-size graph admits a basis with the required upper bound on $`r`$.
