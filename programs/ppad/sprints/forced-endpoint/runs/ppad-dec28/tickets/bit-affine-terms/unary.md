# Unary maps separate the two error regimes

Even the unary promise, where an ordinary circuit can use [three successor values](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/wires.md), has exponential exact price. In the [same two models](face.md) and [printed format](upper.md), for $K=1$,

```math
\begin{aligned}
\log_2 C_{1,m}(0)&=\Theta(N),\\[0pt]
\log_2 C_{1,m}(\eta)&=\Theta_\eta(\sqrt m\log(m+1))
=\Theta_\eta(\sqrt{N\log N}) \qquad (0\lt\eta\lt1/2).
\end{aligned}
```

These prices minimize over all mixed answers. The upper bounds allow paid constants. Both lower bounds allow free ones.

## Common construction

Use vertices $`(c,t,w)`$ with colour $c$, a vector $t$ with a distinguished coordinate $o$, and a vector $w$. In the [unary cycle construction](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/partition.md), allow a larger choice of names.

```math
S(c,t,w)=(t_o,\mathbf1,L(t)),\qquad P(c,t,w)=(0,R(w),\mathbf0).
```

Each row of $L$ copies a $t$ coordinate or is dead (constant zero). Each row of $R$ copies one $w$ coordinate. Write $`u=(0,\mathbf1,\mathbf0)`$. We always have $`S(0)=u\ne0`$ and $`P(0)=P(u)=0`$. All mutual tails have form $`(0,t,\mathbf0)`$ with $`t=R(L(t))`$, and conversely. Each position in $t$ therefore follows a specified next position, or is forced to zero.

* A single cycle through every position gives just the two constant vectors. Exactly the path from zero to $u$ to a red sink occurs.
* If following positions from $o$ reaches a dead row, then $t_o=0$ for **every** mutual tail. Every edge has two blue ends. Any remaining cycles of the position map are harmless. The graph has a blue answer since the source path terminates.

The second test allows arbitrary continuation after a first failure. In both arguments only names vary in a fixed list of copy rows. Other fields including those of dead rows stay fixed. All names refer to actual coordinates, with colour in position one. Extra coordinates for padding are constant zero in both maps.

For even $d$ and $`M=2^d`$, split a block of $2M$ names, starting at name $2M$, into two lists indexed by $d$-bit strings $j$. Using the [pair-product parity](face.md) $q$, set their low $`d+1`$ bits to

```math
b_j=(j,q(j)),\qquad e_j=(j,1+q(j))
```

with binary addition. The first list names live coordinates and the second dead ones in $w$. On **either** list the average of each nonconstant character of these low bits has magnitude at most $`1/\sqrt M`$. A character ignoring the last bit sums to zero, and one using it gives a normalized coefficient of the sign of $q$. All higher bits are fixed.

On printed bits use characters $`\chi_\lambda(z)=(-1)^{\lambda\cdot z}`$. Every affordable sum has nonconstant Fourier absolute sum at most its mass by [the affine indicator identity](upper.md). Thus to prove a price it suffices to control every individual character, including ones coupling all the rows.

## Positive error

Take $`M=2n`$. Use $n$ positions in $t$, with $o=1$ in cyclic order. Give them names $`n,\ldots,2n-1`$, disjoint from the $4n$ names in the split block. All fit in $8n$ coordinates for $`n\ge2`$.

For $`0\le p\le1`$ put the following probability distribution on descriptions.

1. Choose a uniformly random injection $`i\mapsto j_i`$ from the $n$ positions into the $2n$ live labels. Row $`b_{j_i}`$ of $L$ copies position $`i+1`$ modulo $n$. Every unused live row of $L$ independently copies a uniformly random position.
2. Independently for every $i$, row $i$ of $R$ reads $`b_{j_i}`$ with probability $`1-p`$, and otherwise a uniform dead name.

Every sample is promised. All copies succeed exactly in the red case, so the mean bit is $`(1-p)^n`$. All maps are fixed before any character is evaluated.

### High frequencies average out

Fix $`s=\lfloor a\sqrt n\rfloor`$ with $`0\lt a\le1`$ a constant. Call a row of $R$ active if the character restricted to its low $`d+1`$ name bits is nonconstant. The character mean is a polynomial in $p$ of degree at most the number of active rows. We claim that with at least $s$ active rows its magnitude is at most

```math
n^{-c s}
\qquad (1)
```

uniformly in $p$, for an absolute $`c\gt0`$ and all sufficiently large $n$. It suffices to prove this conditional on any fixed pattern of live versus dead choices, since that pattern is independent of the injection. Among any $s$ active rows, if at least half choose dead names, their independent means already give the bound. Otherwise fix $`h\ge s/2`$ of these rows choosing live names, with $`h\le s`$.

Expose $`j_i`$ outside those $h$ rows. The remaining pool is a uniform $`(n+h)`$-subset of the $2n$ labels. Except with probability $`\exp(-\Omega(n^{3/4}))`$, each of the $h$ selected characters has mean at most $`2n^{-1/8}`$ in magnitude on the pool. Indeed its population mean has magnitude at most $`1/\sqrt{2n}`$. Expose a uniform sample without replacement one draw at a time and track the conditional expectation of its sum. Changing one draw can be coupled by transposing two labels, changing the sum by at most two. Each martingale increment has conditional mean zero and lies in $[-2,2]$. By convexity its exponential moment at $z$ is at most $`\cosh(2z)\le e^{2z^2}`$ (compare series). Multiplication and the exponential Markov bound at $`z=n^{-1/8}/4`$ give failure at most $`2\exp(-(n+h)n^{-1/4}/8)`$ per character. Take a union bound.

In the remaining pool let $J$ be the set of live rows of $L$ on which the character uses a nonzero frequency of the variable name bits. **Every** member of $J$ must be hit by the remaining injection, since a missed one averages to zero under its independent uniform name. If $`|J|\gt h/2`$ the probability is at most $`(h/(n+h))^{h/2}`$. Otherwise condition on hitting all of $J$ and on the positions assigned to its members. On the remaining $`l\ge h/2`$ positions all variable phases from $L$ are gone. The expectation to bound is a product of $l$ signs sampled at distinct, uniformly chosen labels outside $J$, with a potentially different sign function in every position.

Here is the elementary sampling bound needed in this last step. Even after up to $h$ more labels are removed, the remaining size $D$ is at least $n/2$ and each mean has magnitude at most $`3n^{-1/8}`$ for large $n$. With $r$ factors left, condition on all but the last. Its conditional average is

```math
\frac{D\bar f-\sum_{i=1}^{r-1} f(x_i)}{D-r+1},
```

where $f$ is the last sign and $`\bar f`$ its current population mean. The first term costs at most $`6n^{-1/8}`$ times the bound with $`r-1`$ factors. For each subtraction, expose $x_i$ first, bound its two signs by one, and use the bound with $`r-2`$ factors on the pool with $x_i$ removed. The total multiplier for these terms is at most $`4h/n`$. Induction from the empty product gives a bound $`(12n^{-1/8})^r`$, since

```math
\frac{6n^{-1/8}}{12n^{-1/8}}+\frac{4h/n}{(12n^{-1/8})^2}\le1
```

for large $n$. At most one label is removed per such induction step. This proves (1), for example with $`c=1/100`$, absorbing the failure probabilities. No factor for the number of possible choices of $J$ is needed. It is fixed by the character and the exposed labels.

### From small mass to a low degree polynomial

Let $g$ be a representation of mass $C$ with error at most $`\eta`$. Drop characters with at least $s$ active rows from its expectation. The remaining polynomial $H(p)$ has degree less than $s$ and

```math
|H(p)-(1-p)^n|\le\eta+C n^{-cs},\qquad 0\le p\le1.
```

Fix $`\eta\lt\eta'\lt1/2`$ and a constant $b$ so large that $`\eta'+e^{-b}\lt1-\eta'`$. If $`C\le(\eta'-\eta)n^{cs}`$, then $`H(0)\ge1-\eta'`$, while $`|H|\le\eta'+e^{-b}`$ throughout $`[b/n,1]`$. The Chebyshev bound outside that interval gives

```math
1-\eta'\le(\eta'+e^{-b})T_s((n+b)/(n-b))
\le(\eta'+e^{-b})\exp(4s\sqrt{b/n})
```

for large $n$. Indeed on rescaling the interval to $[-1,1]$ and normalizing the bound to one, an improvement on $`|T_s|`$ at an exterior point would let us scale the polynomial strictly down to agree there. The difference with $`T_s`$ then has $s$ interior roots by alternating signs at its extrema, and the exterior root, which is impossible. The last inequality follows from the formula for $`T_s`$ with $`z=(\sqrt n+\sqrt b)/(\sqrt n-\sqrt b)`$. Choosing $a$ sufficiently small contradicts the display. This proves $`\log_2 C=\Omega_\eta(\sqrt n\log n)`$. Using the largest admissible $n$ with $`8n\le m`$ loses at most a constant factor asymptotically, since successive sizes have ratio four.

### Matching upper bound

Sharpen the [unary three-step approximation](upper.md) by charging its Fourier norm $W$ directly. Products satisfy $`W(fg)\le W(f)W(g)`$ by expanding characters, and sums obey the triangle inequality. A single row equality or colour in the three-step formula reads only a constant number of records adaptively. Its transcript expansion has polynomially many literal indicators, each of norm one. Consequently the normalized count argument of the Chebyshev polynomial has norm at most some $`B=m^{O(1)}\ge1`$. The recurrence $`T_{j+1}=2xT_j-T_{j-1}`$ gives norm at most $`(2B+1)^j`$ at degree $j$, and the normalizing denominator is at least one. The formula uses constantly many products and degree $`O_\eta(\sqrt m)`$ per conjunction. Converting back to paid mass costs a factor at most two, giving the claimed order.

## Exact error

For an exact answer the preceding expectation argument misses a much larger cost. We will use a signed test of total weight zero. Its total variation can be large, so the following test is specific to zero error.

### A random order and the first failed name

Now set $`M=n=2^d`$ with $d$ even. Use $`2n`$ positions $`A_i,C_k`$ in $t$, the $`2n`$ split names in $w$ and $n$ additional $w$ coordinates $`D_i`$. Together with colour these fit in $`m=5n+1`$ coordinates. Use $`o=A_1`$, number indices from one through $n$ with cyclic successor, and identify labels with the binary strings in order.

Fix two permutations $`\pi,\sigma`$ of $n$ indices. In the following diagram each arrow points to the coordinate read by the row on its left, alternating between $R$ and $L$.

```math
A_i\longrightarrow b_{\pi(i)}
\longrightarrow C_{\sigma(i)}
\longrightarrow D_{i+1}
\longrightarrow A_{i+1}.
```

This specifies every live row exactly once. Each $`e_j`$ row of $L$ is dead. The diagram gives a red description. Vary just the first arrow of each chain, allowing all $2n$ names of the split block. If the first change in the order $`1,\ldots,n`$ chooses a dead name, then all continuations give blue descriptions. We require no control over any other changes.

### A correction allowed to depend on later frequencies

Put $`r=\sqrt n/2`$, an integer for $`d\ge2`$. Partition the $n$ indices into consecutive blocks of size $r$. For frequencies $`\lambda_i`$ on the variable low bits of the $`A_i`$ names let $`F_i`$ be the set containing zero and all frequencies **later in the same block**. Thus $`|F_i|\le r`$. For label $j$, choose weights $`w_{ij}(a)`$ on dead names to satisfy

```math
\sum_{a=1}^n w_{ij}(a)\chi_\nu(e_a)=\chi_\nu(b_j)
\qquad(\nu\in F_i).
```

Use the following particular solution. Write $`G_F`$ for the normalized Gram matrix of the characters in $F$ on the dead list, using the uniform inner product. Set

```math
w_{ij}(a)=\frac1n(\chi_\nu(e_a))_{\nu\in F_i}^{\mathsf T}
G_{F_i}^{-1}(\chi_\nu(b_j))_{\nu\in F_i},
```

where both lists of character values are column vectors before transposition. Diagonal entries of $`G_F`$ are one. Distinct characters have inner product bounded by $`1/\sqrt n`$ in magnitude from the split. Hence the maximum absolute row sum of $`G_F-I`$ is less than $1/2$ for these sets, and the geometric series gives inverse row and column sums in absolute value at most two. This proves existence and the equations. The weights depend on later frequencies and on $j$, never on $`\lambda_i`$ itself.

Define the matrix $U$ by

```math
U_{ij}=\chi_{\lambda_i}(b_j)
  -\sum_a w_{ij}(a)\chi_{\lambda_i}(e_a).
```

For fixed permutations specify a signed measure on the $n$ variable names by giving its unnormalized character integrals

```math
\sum_x\mu_{\pi,\sigma}(x)\prod_i\chi_{\lambda_i}(x_i)
=\prod_i U_{i,\pi(i)}.
\qquad (2)
```

Here $x_i$ denotes the low bits, containing all $2n$ possibilities. Orthogonality gives an inverse on this entire product. All other printed bits are fixed by the diagram.

**Support matters.** Expand the product on the right before inversion. Choosing no subtraction gives the unit point mass at the red description. In any other summand, let $i$ be the first subtraction. Each earlier frequency occurs only in its uncorrected character, fixing that earlier name on inversion. The frequency at $i$ itself occurs only in $`\chi_{\lambda_i}(e_a)`$ inside its subtraction, forcing a dead name. Indeed all weights still present use only later frequencies. The inverse in the remaining coordinates can have arbitrary signs and support. Thus every such term is supported entirely on blue descriptions. The value of (2) at zero frequency is zero. In particular the total signed weight is zero and the integral of **every** exact answer, independently of the mixed values, is one. The dependence on later frequencies is essential here. An arbitrary change of an earlier name could create a cycle through $o$ before the failure.

[Suffix.lean](Suffix.lean) checks an equivalent argument by successively summing the inverse transform. At input $x$ take $`f_i(\lambda)=\chi_{\lambda_i}(x_i) U_{i,\pi(i)}`$ and let a shift add an arbitrary frequency to coordinate $i$. Later factors are unchanged. By character orthogonality, the sum of this factor over all such shifts is $2n$ at the correct live name and zero at any different live name. Thus summing out a correct prefix gives weight one at the intended word, and a first difference at a live name gives zero independently of the remaining names. The row identities and their instantiation here are by hand.

### Operator norm of the corrected matrix

If some $`\lambda_i`$ is zero or repeated within its block, some row vanishes by interpolation. Otherwise in every block the $r$ frequencies are distinct and nonzero. The raw matrix of their values on the live list, augmented by a row of ones, has operator norm at most $`\sqrt{2n}`$. Its normalized row Gram matrix again has diagonal one and off-diagonal entries bounded by $`1/\sqrt n`$, with at most $r$ of these in any row.

Within a block each correction row is a linear combination of the augmented rows. Its coefficients on $`F_i`$ equal the vector of dead-list correlations of $`\chi_{\lambda_i}`$ with $`F_i`$, multiplied by $`G_{F_i}^{-1}`$. Each coefficient has magnitude at most $`2/\sqrt n`$. The matrix of these coefficients has absolute row and column sums at most $`2r/\sqrt n=1`$ and thus operator norm at most one by Cauchy. The corrected block has operator norm at most $`2\sqrt{2n}`$. Stacking the $`n/r`$ blocks and adding squared norms gives

```math
\|U\|_{\rm op}\le 2\sqrt{2}\, n/\sqrt r .
\qquad (3)
```

### Averaging over the two permutations

Average the signed measures, including their fixed bits, over independent uniform $`\pi,\sigma`$. For a character on the complete description, the only further variable phases come from the second and third arrows. These are signs $`V_{jk}`$ from row $`b_j`$ reading $`C_k`$, and $`Z_{ki}`$ from row $`C_k`$ reading $`D_{i+1}`$. They can be arbitrary sign matrices for the estimate. Up to a fixed sign the integral is

```math
\frac{1}{(n!)^2}
\sum_{\pi,\sigma}\prod_i U_{i,\pi(i)}
 V_{\pi(i),\sigma(i)} Z_{\sigma(i),i}.
```

Two permutation sums prevent the phases from simply undoing one another row by row. For independent uniform signs $`z_j,y_k`$, let $`D_z,D_y`$ be their diagonal matrices. The numerator is

```math
\mathbb E\left[
\left(\prod_j z_j\prod_k y_k\right)
\prod_i (U D_z V D_y Z)_{ii}
\right].
```

Each sign must occur an odd number of times in the diagonal product, hence exactly once in its list. By Cauchy on entries, with $`\|\cdot\|_F`$ the Frobenius norm,

```math
\sum_i |(U D_z V D_y Z)_{ii}|
\le\|U D_z V\|_F\|D_y Z\|_F
\le\|U\|_{\rm op}n^2 .
```

Apply the arithmetic-geometric mean inequality to the absolute diagonal entries. By (3) and $`n!\ge(n/e)^n`$ the magnitude of each character integral is at most

```math
\frac{(n\|U\|_{\rm op})^n}{(n!)^2}
\le\left(\frac{2\sqrt{2}\,e^2}{\sqrt r}\right)^n
=2^{-(n/4)\log_2 n+O(n)}.
```

Together with unit integral of the answer and vanishing total weight, this proves an exact mass lower bound $`2^{(n/4)\log_2 n-O(n)}`$ even with a free offset. Take the largest admissible $n$ with $`5n+1\le m`$ and pad as before, giving $`\log_2 C_{1,m}(0)=\Omega(N)`$ for all large dimensions. The matching order upper bound follows from [Parseval](upper.md). Although these lower bounds concern the entire unary promise, all of it has a polynomial-time separator by the cited three-step argument.
