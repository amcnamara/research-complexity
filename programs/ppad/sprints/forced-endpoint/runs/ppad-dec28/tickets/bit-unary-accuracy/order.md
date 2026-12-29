# The first exponential regime

Keep the free real constant, arbitrary mixed answers, [unary format and error](upper.md). At $`m=5n+1`$ for powers of four $`n\ge4`$, we prove

```math
 C_{1,m}(\eta)\ \ge\ (1-10^n\eta)
 \left(\frac{n^{1/4}}{4e^2}\right)^n.
\qquad (1)
```

Thus pointwise accuracy $`\eta\le1/(2\cdot10^n)`$ already forces exponential mass in $`N=\Theta(n\log n)`$. The earlier [exact test](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md#exact-error) fixed the order of the main rows. Here we randomize this order too. Conditioning in two ways lets us bound both the error amplification and all character integrals of **one and the same test**.

## Promised support

Use vertices $`(c,t,w)`$ with first bit $c$, $`2n`$ positions $`A_i,C_k`$ in $t$, and $`3n`$ positions in $w$. Use the maps

```math
 S(c,t,w)=(t_{A_1},\mathbf 1,H(t)),\qquad
 P(c,t,w)=(0,R(w),\mathbf 0).
```

Every row of $R$ copies a single input. Each row of $H$ copies one input or returns zero. Write $`n=2^d`$, with $d$ even. The $w$ names numbered $`2n,\ldots,4n-1`$ vary in their low $`d+1`$ bits. List them as

```math
 b_j=(j,q(j)),\qquad e_j=(j,1+q(j)),\qquad
 q(j)=\bigoplus_{\ell=1}^{d/2} j_{2\ell-1}j_{2\ell}.
```

Here $j$ runs through the $d$-bit words in order, also indexed from one through $n$, and the sum in the last bit is binary. Name the remaining $w$ positions $D_i$ and assign all other coordinates fixed distinct names outside this reserved block. The $`e_j`$ rows of $H$ always return zero and are called dead. The $`b_j`$ rows are live.

Choose a uniform order $`a_1,\ldots,a_n`$ of the $A$ indices starting at $`a_1=1`$. Independently take two uniform permutations $`\pi,\sigma`$. In the diagram below each arrow points to the coordinate read by the row on its left. Use $`a_{n+1}=a_1`$.

```math
 A_{a_i}\longrightarrow b_{\pi(i)}
 \longrightarrow C_{\sigma(i)}
 \longrightarrow D_{a_{i+1}}
 \longrightarrow A_{a_{i+1}} .
\qquad (2)
```

In a signed correction only the first arrow of each chain may change, to any of the $`2n`$ reserved names. No other print bits encode the order.

For all these maps zero has predecessor zero and nonzero successor $`u=(0,\mathbf1,\mathbf0)`$ with $`P(u)=0`$. Mutual tails are exactly $`(0,t,\mathbf0)`$ with $`t=R(H(t))`$. In (2) all positions must be equal, giving only zero and $u$ as tails. The unique other endpoint is the red sink $S(u)$. If the first change in the displayed order uses a dead name, following the unchanged prefix forces $`t_{A_1}=0`$. All edges have two blue ends, **even for arbitrary later changes**. The source path terminates at a blue endpoint. The signed test will use only these red and blue cases.

## Joint distribution and correction

Let $`\chi_\lambda(x)=(-1)^{\lambda\cdot x}`$ on the variable name bits. On each list of names the average of any nonconstant character has magnitude at most $`1/\sqrt n`$. A character ignoring the final bit sums to zero. For one using it, summation over each independent pair in $q$ gives magnitude two before normalization. For a frequency set $F$, let $`B_F,E_F`$ be the matrices of characters in $F$ evaluated on the live and dead lists respectively, with frequencies indexing rows.

Partition the $A$ indices **by their fixed numbers**, independently of the order, into blocks of size $`r=\sqrt n/2`$. At a frequency tuple $`(\lambda_a)_{a=1}^n`$ on the first arrows, set $`F_i`$ to zero together with all frequencies at positions of the same block as $`a_i`$ still to come. Thus $`|F_i|\le r`$. For $`F=F_i`$ define

```math
 G_F=E_F E_F^{\mathsf T}/n,\qquad
 W_F=E_F^{\mathsf T}G_F^{-1}B_F/n .
```

Both normalized row Gram matrices have diagonal one and off-diagonal entries bounded by $`1/\sqrt n`$ in magnitude. Their eigenvalues lie in $[1/2,3/2]$ by the absolute row sums of the off-diagonal parts. Also $`G_F^{-1}`$ has absolute row and column sums at most two by the geometric series for $`I-G_F`$. We have

```math
 E_F W_F=B_F,\qquad
 W_F^{\mathsf T}W_F=B_F^{\mathsf T}G_F^{-1} B_F/n,\qquad
 \|W_F\|_{\rm op}^2\le3 .
\qquad (3)
```

For fixed order and permutations, prescribe the **unnormalized character integrals** of a signed measure on the first-arrow names by

```math
 \widehat\mu(\lambda)=\prod_i U_{i,\pi(i)},\qquad
 U_{ij}=\chi_{\lambda_{a_i}}(b_j)-
        \sum_h\chi_{\lambda_{a_i}}(e_h)(W_{F_i})_{hj}.
\qquad (4)
```

This specifies a real measure by Fourier inversion. Its constant integral vanishes by (3). Expanding (4), the uncorrected summand gives the original unit red atom. In every other summand the first subtraction fixes all earlier names to the original choices and its own name to a dead one on inversion. This holds because weights at the first subtraction and beyond depend only on later frequencies. Thus the remaining mass lies on blue descriptions. Include the fixed records and average the measures over all three choices in (2), writing $`\nu`$ for the result. Its integral against any exact answer is one and it annihilates constants.

## Variation by fixing the relay wiring

Fix the second and third arrows in (2). They are independent uniform bijections of lists. Indeed, for each order and each such pair there is just one corresponding pair $`\pi,\sigma`$. The order is still uniform starting at one. The two fixed bijections specify a single bijection $`\beta`$ from possible next $A$ indices to live names. The first arrow at each visited row now reads the live name corresponding to the **next** position.

For a remaining set of $s$ indices and a fixed start in that set, average the corrected measure over their uniform orders starting there. Return to index one at the end. We bound the sum of squared atom weights by $`4^s/(s-1)!`$. This is the square of an ordinary counting $`\ell_2`$ norm.

* Before applying the current row correction, average over the $`s-1`$ choices of next index. The current live names $`\beta(j)`$ for these choices are distinct. At each such name the conditional suffix is exactly the corresponding shorter averaged measure. Thus the squared norm is the sum of the suffix squared norms divided by $`(s-1)^2`$. At $s=1$ start with unit mass on the return name.
* Apply the normalized orthogonal Walsh transform in just the suffix variables. For a fixed suffix frequency, the current live vector $v$ becomes the pair $`(v,-W_Fv)`$ on live and dead names. This is exactly the correction in (4). The set $F$ is determined by the fixed block, the remaining indices and their frequencies. **It does not depend on which of the remaining indices comes next.** The transformation therefore acts on the already averaged vector. By (3) squared norm increases by a factor at most four. Orthogonality preserves the sum on inversion.

Induction gives the stated bound. The entire conditional measure has at most $`(2n)^n`$ atoms. By Cauchy and $`n!\ge(n/e)^n`$, its absolute weight is at most

```math
 (2n)^{n/2}2^n/\sqrt{(n-1)!}
 \le\sqrt n\,(8e)^{n/2}\le10^n .
```

The same holds for $`\|\nu\|_1`$ by averaging. For comparison, applying only the factor four estimate at each fixed order would omit the factorial, giving an error multiplier upper bound of order $`2^{\Theta(n\log n)}`$. That estimate alone would not justify (1).

## Character bound by fixing the order

Now fix the order and average over $`\pi,\sigma`$ instead. If any row frequency is zero or repeated within its block, (3) makes some row of $U$ zero. Otherwise each block uses $r$ distinct nonzero frequencies. The raw live character matrix in a block augmented by a constant row has operator norm at most $`\sqrt{2n}`$ by the Gram bound. Each correction row is a linear combination of these augmented rows. The coefficients are the normalized correlations with the dead rows in $`F_i`$ multiplied by $`G_{F_i}^{-1}`$. The current frequency is absent from this set, so all coefficients have magnitude at most $`2/\sqrt n`$. Both absolute row and column sums of the coefficient matrix are at most $`2r/\sqrt n=1`$, giving operator norm at most one. Stacking blocks and adding the squared bounds gives $`\|U\|_{\rm op}\le 2\sqrt{2}\,n/\sqrt r`$.

A full character contributes two arbitrary sign matrices $V,Z$ on the second and third arrows and a fixed sign elsewhere. Ignoring this fixed sign, its integral is

```math
 \frac1{(n!)^2}\sum_{\pi,\sigma}
 \prod_i U_{i,\pi(i)}V_{\pi(i),\sigma(i)}Z_{\sigma(i),i}.
```

In $Z$ column $i$ means the fixed name $`D_{a_{i+1}}`$. For independent uniform signs $x,y$ with diagonal matrices $`D_x,D_y`$, multiply the product of diagonal entries of $`U D_x V D_y Z`$ by $`\prod_j x_j\prod_k y_k`$ and average. Each index must appear oddly often and therefore exactly once, giving the numerator. By Cauchy the absolute diagonal sum is at most $`\|U D_x V\|_F\|D_y Z\|_F\le n^2\|U\|_{\rm op}`$ in terms of Frobenius norms. Arithmetic-geometric mean then bounds the absolute integral by

```math
 \frac{(n\|U\|_{\rm op})^n}{(n!)^2}
 \le (4e^2/n^{1/4})^n .
```

This uniform bound survives averaging over orders. Each affine indicator is an average of signed characters by orthogonality on the span of its equations. This covers systems of all ranks and combinations of the different arrow lists. An admissible approximant integrates to at least $`1-\eta\|\nu\|_1`$ with no contribution from mixed descriptions. Its uncharged constant vanishes. The triangle inequality proves (1).

## Threshold for all dimensions

Unused output bits in both maps can be constant zero, forcing both ends of every edge to have zeros there. Thus take the largest power of four $n$ for which $`5n+1\le m`$ and $`10^n\eta\le1/2`$. For $`\ln(1/\eta)=\Omega(m)`$ this gives $`n=\Theta(m)`$, hence $`\log_2 C_{1,m}(\eta)=\Omega(N)`$. Conversely if $`\ln(1/\eta)/m`$ has a subsequence tending to zero, [the uniform upper bound](upper.md) gives a subexponential subsequence. This proves the first exponential regime even for irregular schedules and with the convention $`\ln(1/0)=+\infty`$.

## Verification boundary

[Order.lean](Order.lean) verifies the squared-norm step with one slot per possible next index in an orthonormal suffix basis. It assumes the child bounds and the per-frequency norm inequality from (3). It also checks the factorial recurrence, Cauchy bound on total variation, and pointwise error loss on any finite support. The graph construction, the two conditionings, Fourier identities, Gram estimates, permutation bound and their instantiation are hand arguments.

[order_check.py](order_check.py) counts all 3,456 joint choices of order and two relay bijections at $n=4$, verifying equal multiplicity. It inverts (4) rationally in pairs, once with the prescribed singleton blocks and once with larger two-row blocks to exercise a genuine later-frequency dependence. For all 24 possible relabellings $`\beta`$ it exhausts the reduced tails on the signed support. The respective conditional absolute weights are 16 and $`5639/192`$, compared with 16 and $`169/4`$ before averaging. The two-row control includes blue cases with one, two and four tails. Perturbing each supported answer against its weight attains the full pointwise loss. This control checks the error charge and cancellation in a small case. It supplies no asymptotic inference.
