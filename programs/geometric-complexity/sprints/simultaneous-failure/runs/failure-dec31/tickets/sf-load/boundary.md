# A constant charge at calibrated prices with errors on the target zeros

**SHARE · Structural lower bound · author proof.** A subcubic positive lift forces every single translation to miss almost all the calibrated prices by an **absolute** gap. Even when translations vary over full histories, there is a lower bound on the numerical losses incurred on the zero entries of the target. This uses one payment budget for the whole set of histories. The [unrestricted decision](../../../../SPRINT.md) remains open.

## 1. Statement and quantifiers

Use the [prefix setup](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`. Let $`C_n`$ be the hull of all binary singles and distinct unordered pair products $`v(w)`$, in dimension $`D=n(n+1)/2`$. Fix any nonempty real polytope $Q$ and $`R=C_n+Q`$. The full real lifts have $a,b$ inequalities respectively, with free equations, arbitrary affine outputs, sharing and possibly unbounded fibers. The identity holds at every price. Take positive $`p,t,m`$ with $`p+t+m\le n`$. As in [the crossing argument](../../reports/2026-12-31-101534-crossing.md) at `a6e611f9e54ef014a7421d09a2ccfb329e09bb63`, first minimize the squared error from having one selector plus the sum of spare bits. This is affine in the displayed coordinates. Write $`R^0=C^0+Q^0`$ for these faces and restrict the lifts by equations.

Use all rows $`r=(h,k,s)`$, with $`h\in[t]`$, $`k\in[m]`$ and $`s\in\{0,1\}^p`$. At selector $`u=e_j`$, control $x$ and payload $y$, use the linear cost

```math
 B_r=x_h y_k+\sum_l s_l(u_l-u_l x_h-u_l y_k),\qquad
 G_r=[x_h=y_k\ne s_j]=(x_h-s_j)(y_k-s_j).
```

Here $`B_r`$ uses displayed coordinates and $`G_r`$ is its value on the word image. Replacing $`y_k`$ by $`1-y_k`$ gives a complementary cost, and the sum on words is the control mismatch. These endpoint costs have genuine extra zeros. Write $`d_r(q)=B_r(q)-\min_{Q^0} B_r`$ for the negative loss.

Draw a uniform label $j$ independently of fair binary arrays $`X\in\{0,1\}^{p\times t}`$ and $`Y\in\{0,1\}^{p\times m}`$ with all entries independent. A column $c$ consists of these data, with $`x=X_j`$, $`y=Y_j`$. Choose **any** $`q_c\in Q^0`$ and any lifted points over $`q_c`$ and $`q_c+v(e_j,x,y,0)`$ once per column. Thus even a terminal optimizer depending on the entire history is allowed. Every price sees those same points. There is no requirement that $`q_c`$ optimize the tested price.

For arbitrary weights $`0\le w_r\le 1`$ define

```math
 W=\sum_{h,k}\mathbb E_s w_r,\qquad
 L=\sum_{h,k}\mathbb E_s w_r\,\mathbb E_c (1-G_r(c))d_r(q_c).
```

Masks are uniform, independently of the columns. The weights may depend on all chosen points and the two lifts. Then

```math
 \boxed{\displaystyle \frac{pW}{4}\ \le\ 2^{21} b+64pL .}             \qquad (1)
```

In particular, for **every** $`q\in Q^0`$,

```math
 p\sum_{h,k}\Pr_s\{d_r(q)\le 1/512\}\ \le\ 2^{24} b .               \qquad (2)
```

Indeed use this one translation throughout and the indicated event as the weight. Then $`L\le W/512`$. At $`p=t=m=\lfloor n/3\rfloor`$ and $`a+b=o(n^3)`$ the fraction in (2) tends uniformly to zero. For general translations and all prices, $`L\ge (1/256-o(1))tm`$ on that same sequence. These consequences are where the subcubic assumption enters. Even a very large loss at a positive target entry contributes nothing to $L$ there.

## 2. A numerical budget for one physical row

Fix an arbitrary nonnegative function $f$ of the entire column and arbitrary nonnegative coefficients $`\lambda_r`$. Clip each payment at one and write

```math
 F_r(c)=\min(1,\lambda_r f(c)),\quad
 M_r=p\,\mathbb E_c F_r,\quad
 N_r=p\,\mathbb E_c(1-G_r)F_r.
```

Call a row price eligible for this payment if $`M_r\gt0`$ and $`64N_r\le M_r`$. I claim

```math
 \sum_{h,k}\mathbb E_s [r\text{ eligible}]\,M_r\le 2^{21}.             \qquad (3)
```

No normalization of the physical inequality, upper bound on the coefficients or lower cutoff on nonzero payments is assumed.

**Different scales.** Sort eligible prices by $`2^l\le M_r\lt 2^{l+1}`$ for integer $l$. In one nonempty class choose a price having **smallest** coefficient and write $F$ for its clipped function and $`T=p\,\mathbb E_c F`$. For every price in that class $`F\le F_r`$ pointwise, $`M_r\lt 2T`$ and

```math
                   p\,\mathbb E_c(1-G_r)F\le T/32 .                   \qquad (4)
```

In particular one function works for every pair of indices and every mask in this class. The ordering is possible even when many coefficients coincide.

Let $`F_j=\mathbb E[F\mid j]`$, so $`\sum_j F_j=T`$. Sort labels by decreasing $`u_j=F_j/T`$. Take the least $K$ for which the first $K$ labels have mass at least $`1/2`$. The first $K$ labels will restrict the possible index pairs. The tail **starting at** $K$ has mass greater than $`1/2`$ and every label in it has weight at most $`1/K`$. Use that tail to bound the fraction of masks at each pair.

**Index pairs.** At label $j$ of positive mass, tilt its conditional law of the arrays by $`F/F_j`$. Let $`e_j(r)`$ be the probability of $`G_r=0`$ under this law, with any value in $`[0,1]`$ on unused labels. By (4), $`\sum_j u_j e_j(r)\le 1/32`$. At most $`1/8`$ of the mass has $`e_j(r)\gt1/4`$. Thus at least $`3/8`$ is on the first $K$ labels with both $`X_{jh}`$ and $`Y_{jk}`$ taking the prescribed bit with probability at least $`3/4`$.

At label $j$ the total number of its bits having either value with probability at least $`3/4`$ under the tilt is at most $`8\ln(1/F_j)`$. Indeed, orient each such bit as a sign favoring its likely value. For their sum $S$ over $d$ bits the tilted mean is at least $`d/2`$. The original signs are independent. Jensen and $`F\le1`$ give

```math
 e^{d/4}\le \mathbb E_{\mathrm{tilted}} e^{S/2}
 \le (\cosh(1/2))^d/F_j\le e^{d/8}/F_j .
```

Here $`\cosh z\le e^{z^2/2}`$ follows by comparing series. Let $P$ count index pairs occurring in the class. Counting each pair once, using any one of its eligible masks, gives

```math
 \frac38 TP\le \sum_{j\le K} 64F_j\ln^2(1/F_j)
       \le 256\sum_{j\le K}\sqrt{F_j}
       \le 256\sqrt{KT}.                                             \qquad (5)
```

The zero terms are interpreted by continuity. For the middle bound maximize $`z^2e^{-z/2}`$ on $`z\ge0`$ at four. In particular $`TP\le 1024\sqrt{KT}`$.

**Fresh masks.** For any fixed pair, $`e_j(r)`$ on a positive label is now a function of just the independent bit $`s_j`$. Its uniform mean is at least $`1/2`$, since the two possible successes are disjoint. Hence the mean of $`\sum_{j\ge K}u_j e_j(r)`$ is at least $`1/4`$. Membership in the class forces a downward change of at least $`7/32`$. The centered summands take two opposite values of magnitude at most $`u_j/2`$. Their sum has exponential moment at parameter $z$ at most

```math
             \exp\left(z^2\sum_{j\ge K}u_j^2/8\right)
             \le\exp(z^2/(8K)).
```

Apply the exponential bound in the downward direction with $`z=4K(7/32)`$. The class probability is at most $`\exp(-2K(7/32)^2)\le e^{-K/16}`$. The estimate uses no independence between tilted labels. The random bits here belong to the fresh test mask, with $F$ already fixed.

**Summing over all sizes.** By (5) the class contributes at most

```math
 2TPe^{-K/16}\le 2048\sqrt{KT}e^{-K/16}
 \le 8192\sqrt T e^{-T/64}.
```

The last step uses $`\sqrt K e^{-K/32}\le4`$ and $`K\ge T/2`$ since $`F_j\le1`$. For $`l\le0`$ the sum of $`\sqrt T`$ is at most $`\sum_{l\le0}2^{(l+1)/2}\lt6`$. For $`l\ge1`$ use $`\sqrt T e^{-T/64}\le64/\sqrt T`$ and $`\sum_{l\ge1}64\cdot 2^{-l/2}\lt160`$. This proves (3), including arbitrarily tiny slacks.

## 3. Charging all actual inequalities together

By support duality on the root lift there are nonnegative coefficients $`\lambda_{ri}`$ for which, on **all** the chosen points with physical slacks $`f_i(c)`$,

```math
 \sum_{i=1}^b\lambda_{ri}f_i(c)=G_r(c)+d_r(q_c).
```

The minimum is attained, so there is no residual constant. Free equations vanish at the points used. The same argument on the negative lift expresses $`d_r(q_c)`$ as an actual sum over its $a$ paid inequalities. The two lists may be entirely separate.

At $`G_r=1`$ the sum of the individually clipped payments is at least one. At $`G_r=0`$ it is at most $`d_r(q_c)`$. Consequently the required mass at price $r$ is $`p/4`$. The eligible payments are covered by (3) separately for each physical position. The others have total mass at most $`64\sum_i N_{ri}`$, including zero payments. **Co-occurrence matters here.** These terms share the same numerical upper bound on the target zeros, so their aggregate costs at most $`64p\,\mathbb E_c(1-G_r)d_r(q_c)`$. Multiplication by $`w_r`$ and summation gives (1). Rescaling a physical inequality inversely to its coefficients leaves each payment unchanged.

All arguments apply afresh after replacing either or both lifts. For [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9`, the pair becomes $`Q+R,2R`$ at total cost at most $`a+2b`$. The negative losses must be recomputed there. To make the accounting explicit, on either pair a choice with $`W\ge\eta tm`$ and $`L\le W/512`$ implies physical total at least $`\eta ptm/2^{24}`$, hence at least $`\eta ptm/2^{25}`$ in the original budget if using padding. No such choice has been proved for arbitrary added bodies. In particular (1) still allows a small number of negative inequalities to cover many of the losses. The raw value of $L$ is not a count of paid rows.

## 4. Scope and comparison

The [earlier cell test](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1` and the [crossing argument](../../reports/2026-12-31-101534-crossing.md) above give the binary price identity and exact zero tests. Here a fixed point within a small constant gap counts, even if it never wins. The averaged inequalities on the entire cube leave a negative loss only on the zero side. The price family is a part of the closed cone on the root. Each price acts on the whole root, even when a translation was selected from a later face. We use none of the unproved small-perturbation extensions to that cone.

[Braun, Fiorini, Pokutta and Steurer, Lemma 4, p. 10](https://arxiv.org/pdf/1204.0957v3#page=10) compare two intersection laws on a nonnegative product with an error proportional to its maximum. The laws and the bound in (3) differ. The ordered family of clipped functions supplies a common comparison per size class even without a bound on the original maximum. The elementary sign estimates are included above. Hand proof, priority open, no independent verdict. The [reviewed unrestricted baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) is unchanged.
