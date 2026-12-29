# A negative direction on the prescribed groups

Keep the [base, pool and estimates (5)–(7)](thinning.md#two-consequences-of-choosing-this-base). The pool has $`q\ge N/4`$ addresses. Fix $`m=\Theta(n^{29/40})`$ as there and $`b=\lfloor q/m\rfloor`$. Choose $m$ groups of $b$ addresses disjointly and uniformly inside the pool. Denote this random partition with unused addresses allowed by $\Gamma$. For each such choice let $\mu$ be the original [grouped law](https://github.com/amcnamara/research-complexity/blob/11ad207e1a4981811c4ac2391e59dc632ceff813/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-patterns/groups.md#bases-samples-and-quantifiers), independently making each group empty with probability $`1/2`$ or marking one address uniformly otherwise.

For nonzero $`e\in\{0,1\}^2`$ put $`F_e=f^{e_1}g^{e_2}`$ and use its cell $`C_e`$ from [the grid calculation](grid.md#why-three-cells-suffice). The cell is defined purely by the sign pair. We prove that on some single choice of groups one of the forms

```math
 \mathcal Q_e(p)=\mathbb E_\mu p^2|F_e|
              \left(\mathbf1_{C_e}-3/8\right)                            \qquad (1)
```

is strictly negative for a real polynomial $p$ of group degree at most

```math
 t_*=\left\lfloor m/2-\frac{\ln(4H^2)}{2\ln(2b-1)}\right\rfloor ,
 \qquad \ln H=o(n^{3/5}).
```

No correctness hypothesis is needed. The same witness works if the cell is further restricted to inputs of the rejecting parity. In (1) the expectation includes the entire product.

## A sparse law on these groups

Put $`\theta=q\gamma/m`$ and denote by $\sigma$ the grouped law with probability $\theta$ of marking in a group. Let $`\bar\sigma`$ be its average over $\Gamma$. It is uniform given the size $j$ and has binomial size law with $m$ trials and mean $`q\gamma`$. The product law $\pi$ of [the thinning experiment](thinning.md#sparse-conditional-law) has $q$ trials and the same mean. Uniformly,

```math
 \frac{\bar\sigma(Y)}{\pi(Y)}\le e^{o(\rho)}
 \quad\text{everywhere},\qquad
 \frac{\bar\sigma(Y)}{\pi(Y)}\ge e^{-o(\rho)}
 \quad (j\le4\rho).                                                     \qquad (2)
```

Indeed at $`j\le4\rho`$ the log ratio is $`O(\rho^2/m+\rho^2/q)=o(\rho)`$ by expanding the falling factorials and failure factors, using $`q\gamma\le\rho`$. Explicitly for $`l=m,q`$ the log binomial probability differs from $`j\ln(q\gamma)-\ln(j!)-q\gamma`$ by at most $`O((j+q\gamma)^2/l)`$ there, using $`|\ln(1-x)+x|\le2x^2`$ for $`0\le x\le1/2`$. The ratio at $`j+1`$ divided by that at $j$ is $`(m-j)(q-q\gamma)/((q-j)(m-q\gamma))`$ up to $`j=m-1`$, at most one past the mean. At $`j\gt m`$ the numerator is zero.

It follows from (2) and both sides of (5) in the thinning proof, including the restricted lower bound, that

```math
 G_{\bar\sigma}(x)=\ln\mathbb E_{\bar\sigma}W_x=A(x)+o(\rho)              \qquad (3)
```

throughout the grid and for all the doubled remainders $`2y`$. All errors in this proof are uniform over the chosen grid.

## Changing the law while controlling group degree

Let $J$ be the isometry from $`L_2(\sigma)`$ to $`L_2(\mu)`$ given by multiplication by $`\sqrt{d\sigma/d\mu}`$. Put

```math
 T=\lfloor m/2-\sqrt{m\rho}/8\rfloor,\qquad
 D=\lfloor10^{-6}\rho\rfloor .
```

Write $P$ for the projection onto group degree at most $T$ under $\mu$. For any polynomial $V$ of group degree at most $D$,

```math
 \|(1-P)JV\|_{2,\mu}^2\le e^{-\rho/10^4}\|V\|_{2,\sigma}^2 .             \qquad (4)
```

Here is a proof including the effect of all the possible addresses within a group. In one group, let $E$ project off constants in the fair law. Write $`J_1`$ for the one-group isometry. Its image of the constant unit vector has squared length off constants

```math
 a=1-\left(\sqrt{\theta/2}+\sqrt{(1-\theta)/2}\right)^2
   =1/2-\sqrt{\theta(1-\theta)}
   \le1/2-\sqrt{\rho/m}/4 ,
```

since $`q\gamma\ge\rho/8`$ and $`\theta\le1/2`$ eventually. In the sparse law let $S$ fix constants and scale the centered subspace by one half. For $`0\le u\le1/8`$,

```math
 \|S J_1^* e^{uE}J_1 S\|\le 1+u a+8u^2 .
```

For a vector with constant part of length $x$ and remaining length $y$, use $`e^{uE}=I+(e^u-1)E`$. Its quadratic form is at most

```math
 x^2+y^2/4+(e^u-1)(a x^2+xy+y^2/4).
```

Use $`e^u-1\le u+u^2\le2u`$ and $`2uxy\le4u^2x^2+y^2/4`$ to obtain the bound by multiplying by $`x^2+y^2`$. This uses no dimension factor.

Tensor over the $m$ groups. The sum of the $m$ centered projections counts group degree in the fair product basis. The inverse of the tensor power of $S$ costs at most $`2^D`$ in norm on the sparse degree space. Thus the ratio of the left side of (4) to the squared input norm is at most

```math
 \exp\left(2D\ln2+u(ma-m/2+\sqrt{m\rho}/8)+8mu^2\right).
```

Use the strict degree threshold $`T+1\gt m/2-\sqrt{m\rho}/8`$ and take $`u=\sqrt{\rho/m}/256`$. This gives (4). A single input membership polynomial of degree $D$ restricts to group degree at most $D$ on **every** partition.

## Fitting the three weights

For every inner vertex of nonzero parity type use (3) of [the split with an exact factor](thinning.md#two-widths-for-the-same-slope), $`x=2y+2a_*+e`$. On a chosen partition let

```math
 p_\Gamma= U_{a_*}\,P(JV_y),\qquad
 p^*_\Gamma=U_{a_*}\,J U_y .
```

Only $`p_\Gamma`$ is used as the polynomial test. Its degree is at most $`T+O(BL)`$. The power of $N$ in $BL$ is $`256/400`$, whereas that of $`\sqrt{m\rho}`$ is $`261/400`$. Also $`\ln(4H^2)/\ln(2b-1)=O(L)`$. Thus this degree is at most $`t_*`$ eventually, with slack. Centered group functions can be represented by linear combinations of the constant and the $b$ individual membership indicators. Hence the test is on exactly the stipulated space.

Average over the same distribution of partitions for every vertex. Use (2) and (3) above and [estimate (7) on the sparse law](thinning.md#low-degree-on-the-sparse-law) to obtain

```math
 \mathbb E_{\Gamma}\|U_y-V_y\|_{2,\sigma}^2
       \le e^{-10\rho+A(2y)+o(\rho)},\qquad
 \mathbb E_{\Gamma}\|V_y\|_{2,\sigma}^2\le e^{A(2y)+o(\rho)}.
```

By the isometry, (4) and the squared triangle inequality, the averaged squared error from using $`P(JV_y)`$ in place of $`JU_y`$ is at most $`e^{-\rho/10^4+A(2y)+o(\rho)}`$. It is crucial that the remaining multiplier of this squared error is $`|F_e|U_{a_*}^2=W_{k_e}`$. The uniform [bound (6)](thinning.md#two-consequences-of-choosing-this-base) therefore gives

```math
 \mathbb E_{\Gamma,\mu}|F_e|(p_\Gamma-p^*_\Gamma)^2
 \le e^{-\rho/10^4+A(x)+o(\rho)}
 =o(\mathbb E_{\bar\sigma} W_x) .                                         \qquad (5)
```

A bare absolute bound $`H^2`$ in this step would miss the estimate.

The squared ideal test times $`|F_e|`$ integrates to $`\mathbb E_{\bar\sigma} W_x`$ after averaging. This remains true with the same event inserted on both sides. Cauchy–Schwarz applied to the difference of squares using (5) shows that using $`p_\Gamma`$ instead changes either integral by $`o(\mathbb E_{\bar\sigma}W_x)`$.

## Selecting one family

Use the [three-cell curvature calculation](grid.md#why-three-cells-suffice) with $`G_{\bar\sigma}`$ and its laws tilted by $`W_x`$. Equation (3) gives deviation $`o(\rho)=o(s^2)`$ from a linear function on the whole grid. Some inner vertex of nonzero type has tilted probability of its own sign cell below $`23/64`$. Indeed if all probabilities were at least $`23/64`$, some edge in each inner square would have variation distance at least $`1/128`$, since $`3(23/64-2/128)\gt1`$. The forward second difference on that edge is at least $`1/8192`$. Their sum would be at least $`s^2/16384`$, while the telescoping upper bound from (3) is $`o(s^2)`$.

Take the fitted polynomial for that vertex. The preceding integral comparisons give

```math
 \mathbb E_\Gamma\mathcal Q_e(p_\Gamma)
 \le (-1/64+o(1))\mathbb E_{\bar\sigma} W_x\lt0.
```

This selects one actual partition with a negative direction. The base, pool and all score data were fixed before the partition average. At a selected partition the other two forms are defined on that very same family. There is no assertion that they also have negative directions.

This proof does not use a parity identity, even on the odd layers. Applied to arbitrary low-cost pairs it supplies the requested obstruction to simultaneous positivity. Applied to exact parity it contradicts the [nonnegative forms](https://github.com/amcnamara/research-complexity/blob/11ad207e1a4981811c4ac2391e59dc632ceff813/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-patterns/groups.md#simultaneous-consequences). The separate [stronger exact bound](grid.md) uses a free Boolean cube in place of a grouped test.
