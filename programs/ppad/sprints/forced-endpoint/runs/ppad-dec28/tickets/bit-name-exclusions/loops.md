# Loop backgrounds with different exclusions in every slot

Use the [ternary rows and product convention](../bit-variable-names/count.md#domain-and-positive-implication) at `a017ae3f7c75cb615388f07117d32f3dc6c78da5`. On a block of $u$ coordinates each of two maps has $u$ rows. Each row has three ordered distinct names, initial table entry zero and seven free truth entries. A slot is a specified position of the ordered triple in a specified row of a specified map. For each slot $s$ forbid an arbitrary subset $`D_s`$ of the block. Put

```math
\delta_r=\sum_{s\text{ in row }r}|D_s|/u,\qquad
\kappa_j=\#\{s:j\in D_s\}/u.
```

Suppose, uniformly for some fixed $`\xi\gt0`$, that

```math
\max_r\delta_r+\max_j\kappa_j=O(u^{-\xi}),\qquad
\sum_r\delta_r^2=O(1).
```

Write $`F_u=1+2u+8(u)_2+128(u)_3`$, using falling factorials. **Claim.** There are at least

```math
F_u^{2u}\,2^{-O(\sum_r\delta_r+\log^2 u)}
\qquad (1)
```

different prints obeying every exclusion and having only the mutual loop at zero. This includes the case in which every row forbids its own name. Constants may depend on the uniform bounds. The argument strengthens the [unrestricted guard count](../bit-uniform-padding/width.md#completions-with-asymmetric-fixed-rows) at `7d0f55cf16a49756bae673d3211ac7eade58569a` for the free block used in this ticket.

## Expected number of mutual tails

First work on a block of size $U$ with the same assumptions, using $U$ in all denominators. Independently in every row choose a uniform permitted ordered triple and a uniform table zero at zero. For a support $I$ of size $i$ put $x=i/U$ and

```math
b(x)=(1-(1-x)^3)/2 .
```

For a row $r$ let $`p_r(I)`$ be the probability its output on this input equals one. It is half the probability that the triple hits $I$. Sampling with replacement and conditioning on distinctness and allowed labels gives

```math
|p_r(I)-b(x)|\le 3/U+\delta_r.
```

Indeed the excluded probability before conditioning is bounded by the right hand side. Thus the deviations tend uniformly to zero and their squared sum is bounded. The distribution on output bits for a fixed input is a product.

Identify bit vectors with their supports. Write $`A_I(J)=\Pr[S(I)=J]`$ and $`B_J(I)=\Pr[P(J)=I]`$. The expected number of mutual tails is

```math
\sum_{i,j=0}^U\ \sum_{|I|=i,\ |J|=j} A_I(J) B_J(I).
```

We bound this by a constant. The zero pair contributes one and pairs with just one zero support contribute zero.

### Small weights

If $`0\lt i,j\le U/100`$, in either map

```math
\max_r p_r(I)\le1.52x,\qquad \sum_r p_r(I)\ge1.46i
```

eventually. The first inequality follows by conditioning and the union bound. For the second, before conditioning use a uniform distinct triple. Its hit probability is at least $`1-(1-x)^3`$. The probability of both a hit and a forbidden name is at most

```math
\sum_{s\text{ in row }r}\left(\frac{|I\cap D_s|}U+
\frac{2i|D_s|}{U(U-1)}\right).
```

For each violation the hit either occurs there or at one of two other positions. Sum over rows. The first terms cost at most $`i\max_j\kappa_j`$ and the second cost $`O(i\max_r\delta_r)`$. Removing these hits and dividing by two gives the claimed lower bound since $`b(x)/x\ge1.485`$ here.

Consequently $`A_I(J)\le(1.52x)^j\exp(-1.44i)`$ by bounding the absent outputs by their exponential bound and allowing for the $j$ present ones. Apply the same inequality in reverse. Using $`{U\choose i}\le(eU/i)^i`$, the weight pair contributes at most

```math
\exp\big((1+\ln(1.52)-1.44)(i+j)+(j-i)\ln(i/j)\big).
```

The linear coefficient is negative and the last summand is nonpositive. This is summable.

### Away from fixed weights

Write $y=j/U$. The increasing function $b$ has only the fixed points zero and $`\theta=(3-\sqrt5)/2`$ on the unit interval. The simultaneous equations $y=b(x)$ and $x=b(y)$ force $x=y$. Outside the small square and a fixed open square around $`(\theta,\theta)`$, at least one residual is bounded away from zero by compactness.

Let $`\eta=\max_r(3/U+\delta_r)`$. Multiplying the pointwise bound $`(b(x)+\eta)^j(1-b(x)+\eta)^{U-j}`$ by $`{U\choose j}`$ gives $`(1+2\eta)^U`$ times a binomial mass at $j$ with success probability $`(b(x)+\eta)/(1+2\eta)`$. Use the reverse bound for the other map. At least one binomial mass is exponentially small by the elementary binomial deviation bound. The prefactors are $`\exp(o(U))`$, so the entire contribution there tends to zero.

### Near the positive fixed weight

Choose the square small enough that $`|b'|\le3/4`$ on its marginal interval and all relevant probabilities stay away from zero and one. Set $p=b(x)$, $`d_r=p_r(I)-p`$. Then $`\sum_r d_r^2=O(1)`$. For a uniform $j$-subset $J$ let $A_0=p^j(1-p)^{U-j}$. We have

```math
\mathbb E_J (A_I(J)/A_0)^2
\le \exp\left(-\frac{2\sum_r d_r}{1-p}\right)
\left(\frac1U\sum_r\exp\left(\frac{2d_r}{p(1-p)}\right)\right)^j .
```

Use $`1+t\le e^t`$ on each factor and bound the mean of products of $j$ distinct positive numbers by the $j$-th power of their mean. For the latter inequality, averaging a largest and smallest entry keeps the sum and increases the elementary symmetric sum weakly, since their product only increases. Repetition converges to equal entries by decrease of the sum of squared deviations.

Expanding the exponentials in the mean with uniformly bounded quadratic remainders, the log of the right side is at most

```math
\frac{2(y-p)}{p(1-p)}\sum_r d_r+O(1)
=O(1+\sqrt U\,|y-p|).
```

The homogeneous binomial mass $`{U\choose j} A_0`$ is $`O(U^{-1/2})\exp(-2U(y-p)^2)`$ by Stirling and the second derivative bound for binary relative entropy in natural logs. Squaring and absorbing the linear loss gives absolute positive constants under our uniform assumptions with

```math
{U\choose j}\sum_{|J|=j} A_I(J)^2
\le \frac{C_1}{U}\exp(-c_1 U(y-b(x))^2).
```

Sum over $I$, do the reverse calculation and apply Cauchy–Schwarz on pairs of supports. The ratios of binomial coefficients cancel exactly. The contribution at $i,j$ is at most

```math
\frac{C_1}U\exp\left(-\frac{c_1 U}2\big((y-b(x))^2+(x-b(y))^2\big)\right).
```

The sum of squared residuals is at least $`((x-\theta)^2+(y-\theta)^2)/16`$ by the contraction bound. [Guards.lean](Guards.lean) checks this inequality after centering. The two discrete Gaussian sums each cost $`O(\sqrt U)`$. This finishes the bounded expectation estimate.

## Cross-wired guards

Return to the block of size $u$. Reserve $`g=\lceil\log_2 u\rceil`$ disjoint pairs $`(a_i,b_i)`$. Require the first slot at successor $`a_i`$ to allow $`b_i`$ and the first slot at predecessor $`b_i`$ to allow $`a_i`$. Require each base position $j$ to be allowed at the second slot of successor $`a_i`$ for at least half the pairs.

Such a reservation exists. Choose a uniform ordered sample without replacement of $2g$ positions. Failure of the cross requirements costs $`O(g\max_r\delta_r)`$ by a union bound. For fixed $j$ the chance that at least half the second slots exclude it is at most $`2^g(2\max_j\kappa_j)^{\lceil g/2\rceil}`$ by sequential sampling on each specified subset of indices. Even the union over $u$ positions costs $o(1)$.

On the remaining $U=u-2g$ positions restrict the forbidden lists to the base and choose only internal names. The assumptions persist with bounded factors. At least half the bases have at most a constant number of nonzero mutual tails by the expectation bound. For each choose a set bit $j$ and allocate a different pair allowing it, possible for large $g$. On this pair use

```math
S_{a_i}(v)=v_j\land\neg v_{b_i},\qquad P_{b_i}(v)=v_{a_i},
\qquad S_{b_i}(v)=P_{a_i}(v)=0 .
```

Unused pairs can use the same equations with the tested bit taken to be zero. Fill all immaterial names with allowed distinct choices, possible because every slot has $u-o(u)$ allowed names. The equations of a mutual tail force both guard coordinates and the tested bit to vanish. Conversely the zero base tail extends uniquely by zeros. [Guards.lean](Guards.lean) proves elimination given the covering tests. No base row reads a guard.

The unrestricted ternary row supply on the base is $`128(U)_3`$, reduced by a factor at worst $`1-u\delta_r/U`$ by the union bound on a uniform distinct triple. The product loss is $`2^{-O(\sum_r\delta_r)}`$. Since $`\log_2(F_u/(128(U)_3))=O((g+1)/u)`$, the reserved rows and the change in alphabet together cost $`O(\log^2 u)`$ bits. Different bases are read back exactly. This proves (1).
