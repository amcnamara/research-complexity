# Keeping every tight projection through a linear surplus

Use the [boundary measure (2)](boundary.md) on $`m=n+d`$ rows. Its short integration interval gives the right order but usually violates even the injective two-row marginal. Here we keep its collision values up to a uniformly small additive error, while restoring all prescribed marginals exactly.

**Claim.** Let $`\sqrt{n\log n}\le d\le n/300`$ and $`0\le a\le 1.01d/n`$. There is a mass-one signed measure $`L_a`$ on maps with the [normalized tight marginal](../ge-surplus/proof.md) on **every** choice of $`n+1`$ rows. On every refined collision $W$,

```math
\frac{|L_a(W)-P_{1-a}(W)|}{\beta}=O(n^3 e^{-d/1000}),
\qquad
\beta=\frac{\binom{m-2}{d-1}}{n^2 2^{m-2}}. \qquad (7)
```

All other violations and their refinements have zero mass on maps. Choosing $`a=d/m`$ gives a rational witness with peak $`O(\beta)`$ by (4)–(5). By (3) this yields functional mass comparable to $`R I(d,n)`$ and gives the same lower estimate without functionality. In particular **every fixed** $`c\gt3`$ at $`d^2\sim c n\log n`$ is covered. The previous [two-order correction](../ge-surplus-flexible/flexible.md) paid for a slot replacement inside a weighted integral. Its error estimate stopped below $`c=3`$. Here a higher-order correction approximates the entire integral before any slot replacement.

## A polynomial vanishing on the required marginals

For a row test $f$ write $`v=\mathbb E_\ell f(\ell)`$ and $`h_\ell=f(\ell)-v`$. Define

```math
G(w)=\prod_{\ell=1}^n(h_\ell+w v),\qquad
G_{\lt K}(w)=\sum_{k=0}^{K-1}w^k v^k e_{n-k}(h).
```

Here $`e_j`$ is elementary symmetric. Take $`p=\lfloor d/80\rfloor`$, $`K=2p-1`$, $`b=d-2K`$ for sufficiently large $n$. Let

```math
M=\mathbb E_\ell h_\ell^2,\quad E=v^2-M,\qquad
J=\sum_{j=p}^K\binom Kj M^j E^{K-j},\qquad
J'=v^{2K}-J=\sum_{j=0}^{p-1}\binom Kj M^j E^{K-j}.
```

The prime denotes the complementary sum. Change the integration variable in (2) to $`s=(1-w)v`$. This gives

```math
\begin{aligned}
P_{1-a}&=P_1-\binom mn\int_0^a d(1-w)^{d-1}v^d G(w)\,dw,\\[0pt]
L_a&=P_1-\binom mn\int_0^a d(1-w)^{d-1}v^b J G_{\lt K}(w)\,dw .
\end{aligned} \qquad (8)
```

The second line is the definition. In the first line at $`a=1`$ one recovers the whole integral for $`P_1`$. The coefficient of $`e_{n-k}(h)v^{d+k}`$ there is $`\binom mn/\binom{d+k}k=\binom m{n-k}/\binom nk`$ by beta integration. This is exactly the [centered lift](../ge-surplus-range/range.md), which selects at most $n$ centered rows and uses a uniform injection on them. A constant-one test deletes a row, so this gives the tight law on $`n+1`$ retained rows.

Each product being subtracted in $`L_a`$ has at least $`n-k+2j\ge n-(K-1)+2p=n+2`$ centered factors. One must hit a deleted row when at most $`n+1`$ tests are nonconstant. This proves the mass and marginal assertions with no approximation.

## Two small polynomials

For a fixed column use **all** $m$ slots, on two singleton tests for the collision hole and the doubled outside indicators $`2f_i`$. Write $`\mathcal P`$ for this symmetric evaluation. Consider the scalar polynomials

```math
U(w)=\mathcal P(v^d G(w)),\qquad
V(w)=\mathcal P(v^b J'G(w)).
```

On the circle $`|w|=\rho=4d/(3n)`$ we will show

```math
|U(w)|\le \exp(3d^2/(2n)),\qquad
|V(w)|\le \exp(1+3d^2/(2n)-p/2). \qquad (9)
```

Use $`[\,\cdot\,]_{\lt K}`$ for truncation in $w$. The integrand difference without the scalar density is exactly $`U-[U]_{\lt K}+[V]_{\lt K}`$. For $`0\le w\le a`$, $`w/\rho\le19/25`$. Cauchy's coefficient estimate and the geometric sum bound its modulus by

```math
\frac{25}{6}\left((19/25)^K e^{3d^2/(2n)}
               +e^{1+3d^2/(2n)-p/2}\right)=O(e^{-d/1000}).
```

Indeed $`3d^2/(2n)\le d/200`$, $`\log(19/25)\le-6/25`$, $`K\ge d/40-3`$ and $`p/2\ge d/160-1/2`$. The scalar density integrates to at most one. Undo the doubling, multiply by $`\binom mn`$, and divide by $`\beta`$. The resulting factor is $`nm(m-1)/d=O(n^3)`$, proving (7) once (9) is established.

## Proving the circle estimates

Use uniform mean-square norms on the $m$ rows, with bilinear and quadratic forms below evaluated on real columns $`v,h_\ell`$. The letter $v$ also denotes the column of means. Set

```math
A=\mathbb E_\ell\|h_\ell\|^2,\quad B=\|v\|^2,\quad
y=\sqrt{1-A},\quad T=A+|w|^2 B,\quad H_\ell=h_\ell+w v.
```

Each test entry belongs to $`[0,2]`$ including the two pins. In a row its variance over holes is at most $`2v_i-v_i^2`$. Thus $`0\le y\le1`$, $`\|v-\mathbf1\|\le y`$, and $`(1-y)^2\le B\le(1+y)^2`$. Centering gives $`\mathbb E_\ell\|H_\ell\|^2=T`$. Define $`0\le\chi\le1`$ by

```math
AB(1-\chi)=\mathbb E_\ell\langle v,h_\ell\rangle^2,\qquad
Y=4y^2+2\chi.
```

Use $`\chi=0`$ at $`AB=0`$. If $`T=0`$ or $`B=0`$ then $U$ and $V$ vanish. Otherwise the column permanent inequality and arithmetic-geometric mean give $`|U|\le B^{d/2}T^{n/2}`$. We use a common estimate with room for a penalty,

```math
(1+y)^d T^{n/2}
\le\exp\left(d y+\frac n2\big(-y^2+\rho^2(1+y)^2\big)\right)
\le\exp\left(\frac{3d^2}{2n}-2dy^2\right). \qquad (10)
```

The first inequality uses $`\log x\le x-1`$. For the second, put $`\alpha=d/n\le1/300`$. Add $`2dy^2`$ to the first exponent, divide by $n$ and maximize the quadratic to obtain at most

```math
\frac{\rho^2}2+\frac{(\alpha+\rho^2)^2}{2(1-\rho^2-4\alpha)}
\le\frac32\alpha^2.
```

Here $`\rho^2=16\alpha^2/9`$, $`\alpha+\rho^2\le1.01\alpha`$ and $`1-\rho^2-4\alpha\ge0.98`$. This proves (9) for $U$.

### Simultaneously bounding the two kinds of pairs

In a term of $V$ there are $j$ two-slot factors $M$, $`K-j`$ two-slot factors $E$, $b$ single factors $v$ and $n$ single hole factors $`H_\ell`$. Use the [subset convolution inequality](../ge-surplus-range/rate.md) underlying [Roos, Theorem 1.2 (19)](https://arxiv.org/pdf/1906.06176v2#page=7). On each block take the symmetric evaluation on a uniform subset of its size. The absolute full evaluation is bounded by the product of the corresponding root mean squares. Indeed, to join two blocks average the product over uniform splits of their union. The normalized second moment contracts by the linked induction, which uses triangle and Cauchy–Schwarz and holds for arbitrary complex subset functions. In particular signed combinations **inside** a two-slot factor are allowed.

On two independent uniform rows $`i,k`$, the symmetric evaluations of $`M,E`$ are respectively

```math
\Gamma_{ik}=\mathbb E_\ell h_{i\ell}h_{k\ell},
\qquad v_i v_k-\Gamma_{ik}.
```

The first has root mean square at most $A$ by triangle. The inner product of the two arrays $`v_i v_k`$ and $`\Gamma_{ik}`$ equals $`AB(1-\chi)`$. Thus the second has mean square at most

```math
(B-A)^2+2AB\chi\le(1+y)^4 Y .
```

Indeed both $A$ and $B$ lie between $`(1-y)^2`$ and $`(1+y)^2`$, and the sharper $`|B-A|\le2y(1+y)`$ follows from $`A=1-y^2`$.

Pair the $b$ remaining $v$ slots with distinct holes, possible since $`b\le d\le n`$. For a hole $`\ell`$ the independent-row mean square of the pair is

```math
\mathbb E_{i,k}\left|\frac{v_i H_{k\ell}+v_k H_{i\ell}}2\right|^2
=\frac{B\|H_\ell\|^2+|\langle v,H_\ell\rangle|^2}2 .
```

Its hole average is $`BT-AB\chi/2`$ since the cross terms vanish by centering. Passing from independent to distinct rows costs at most $`m/(m-1)`$ per pair in mean square. All $`K+b`$ pairs together cost at most $e$ in the root bound.

The estimate holds for every choice of paired holes. Take the geometric mean of these bounds over uniform choices, then bound the geometric means of the squared pair and singleton costs by their respective arithmetic means. Each hole occurs as a paired hole with probability $`b/n`$. For the $b$ new pairs and remaining singletons this gives, before conditioning,

```math
(BT-AB\chi/2)^{b/2} T^{(n-b)/2}
\le B^{b/2}T^{n/2}\exp(-b A\chi/(4T)).
```

This step keeps the penalty even when an exceptional hole carries an almost arbitrary sign pattern. Combining it with (10), the absolute evaluation of $`v^b M^j E^{K-j}G(w)`$ is at most

```math
e\,\exp\left(\frac{3d^2}{2n}-2dy^2-\frac{b A\chi}{4T}\right)Y^{(K-j)/2}
\le e\,\exp\left(\frac{3d^2}{2n}-\frac{dY}{10}\right)Y^{(K-j)/2}.
\qquad (11)
```

Here $`2K+b=d`$. For $`y\le1/2`$, $`A\ge3/4`$, $`T\le1.01A`$ and $`b\ge0.95d`$, giving $`bA/(4T)\ge d/5`$. For $`y\ge1/2`$ already $`2y^2\ge Y/10`$.

Finally $`K-j\ge p`$ for $`j\lt p`$, and the binomial weights sum to at most $`4^p`$. For $`Y\le1`$ the remaining factor is bounded by

```math
4^p e^{-dY/10} Y^{p/2}
\le 4^p(5p/(ed))^{p/2}\le e^{-p/2}
```

by maximizing at $`Y=5p/d`$ and using $`80p\le d`$. For $`Y\ge1`$, $`4^p e^{-dY/10}Y^p`$ is decreasing and at one is at most $`e^{-p/2}`$. This proves (9). Thus a product of many small two-row differences covers the case of agreeing columns, while the same discrepancies strengthen the paired bound when columns disagree. The fraction $`1/300`$ is sufficient for these estimates. No impossibility beyond it is inferred.
