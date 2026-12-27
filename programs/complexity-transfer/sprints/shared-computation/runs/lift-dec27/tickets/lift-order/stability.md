# Few strongly biased bits after a sparse revelation

**Lemma.** Let $Y$ be uniform on a subset of the sign cube of $N$ cells of density at least $`2^{-Cm}`$, with $C$ fixed, $`\log N=O(m^{1/3})`$ and $m$ sufficiently large. Suppose that for every prescribed pattern on $h$ cells,

```math
\Pr[Y_I=a]\le 2^{-0.9999 h}. \qquad (1)
```

Use base-two logarithms. Choose $s$ uniformly in $`[0,m^{-0.6}]`$. Observe each bit through an independent binary symmetric channel with correlation $`\sqrt s`$, giving $W$. Then reveal the true bits on a fresh independent set $R$ sampled at rate $`u\le m^{-0.93}`$. Except with probability $`O(m^{-0.02})`$, at most $`m^{0.81}`$ unexposed bits have absolute posterior mean above $0.2$. Here and below, the channel parameter is known when forming the posterior. The constants may depend on the fixed bounds.

Two properties matter. The weak observations have full support and preserve every possible original assignment. The estimate holds even if the set of biased cells is chosen after observing everything. Merely bounding the sum of the single-bit divergences would give a bound of order $m$.

## Before revealing any exact bits

Write $`v=m^{-0.6}`$ and $`h=\lceil m^{0.78}\rceil`$. For each fixed $`s\le v`$ we first show that the probability of $h$ posterior means above $0.1$ in absolute value is exponentially small in $h$. The case $`N\lt h`$ is immediate.

Here is the needed cube moment inequality. On the uniform cube let $`T_\rho`$ average a function after independently keeping each sign with probability $`\rho`$ and otherwise resampling it fairly. For an integer $`a\ge1`$ and $`(2a-1)\rho^2\le1`$,

```math
\|T_\rho f\|_{2a}\le\|f\|_2 .
```

Indeed expand $`((b+c)^{2a}+(b-c)^{2a})/2`$ and compare to $`(b^2+(2a-1)c^2)^a`$ coefficientwise. The ratio $`\binom{2a}{2j}/\binom aj`$ is the product for $`i=0,\ldots,j-1`$ of $`(2a-2i-1)/(2i+1)`$. Split the last sign off as $`f=g+x_N l`$. The two-point bound followed by the triangle inequality in $`L^a`$ bounds the squared output norm by $`\|T_\rho g\|_{2a}^2+(2a-1)\rho^2\|T_\rho l\|_{2a}^2`$. Induction gives the assertion.

Let $f$ be the density of $Y$ relative to uniform and $`f_A=f\,1_A`$ for the event $A$ that $Y$ matches a specified sign vector on at least $`0.54h`$ of a specified set of $h$ cells. By (1) and the fair binomial tail,

```math
\|f_A\|_1\le 2^{0.0001h}\exp(-2(0.04)^2 h)\le 2^{-0.004h},\qquad
\|f_A\|_\infty\le 2^{Cm}.
```

For clarity, the moment bound just proved also gives the following estimate without invoking a full interpolation theorem. Take $`b=\lceil m^{0.35}\rceil`$ and $`a=\lfloor m^{0.24}\rfloor`$. Split $`T_{\sqrt{s}}`$ into channels with correlations $`1/\sqrt{2a-1}`$ and $`\sqrt{(2a-1)s}`$. The latter maps $`L^2`$ to $`L^{2b}`$ for large $m$. The former, by self-adjointness and duality, maps $`L^{2a/(2a-1)}`$ to $`L^2`$, both with norm at most one. Hence

```math
\|T_{\sqrt s} f_A\|_{2b}\le
\|f_A\|_1^{1-1/(2a)}\|f_A\|_\infty^{1/(2a)}
\le 2^{-0.003h}.
```

There are at most $`(2N)^h`$ events. Under the actual observation law the expected maximum conditional probability of these events equals the uniform integral of $`\max_A T_{\sqrt s} f_A`$, by cancellation of the observation density. This is at most $`(2N)^{h/(2b)} 2^{-0.003h}\le 2^{-0.002h}`$. If $h$ cells have absolute posterior mean above $0.1$, their preferred signs have expected match fraction above $0.55$. This forces the corresponding event to have conditional probability at least $0.01$. This proves the first assertion.

## Compare the two kinds of observations

For a posterior after both observations write $`M_i=\mathbb E[Y_i\mid W,R,Y_R]`$. Use the two potentials

```math
\begin{aligned}
F(s,u)&=\mathbb E\sum_{i\notin R}(M_i-\sqrt{s}W_i)^2,\\[0pt]
G(s,u)&=\mathbb E\min\left\{L,\sum_{i\notin R}\phi(M_i)\right\},
\qquad L=m^{0.8},\qquad \phi(z)=(|z|-0.1)_+^2.
\end{aligned}
```

The expected posterior divergence from the posterior for a uniform input is at most $Cm$ by the chain rule. For a uniform input the unexposed bits remain independent with means $`\sqrt{s}W_i`$. By superadditivity of divergence from a product and the elementary binary divergence bound,

```math
0\le F(s,u)\le 4Cm . \qquad (2)
```

For a realized posterior put $`C_{ij}=\mathop{\mathrm{Cov}}\nolimits(Y_i,Y_j\mid W,R,Y_R)`$ and let $H$ denote the expected sum of $`C_{ij}^2`$ over ordered distinct unexposed pairs. We claim

```math
H(s,u)\le 4\left(\partial_s F(s,u)+O(Cm)\right). \qquad (3)
```

To see this, allow separate channel parameters and differentiate one at a time at equal parameters. Fix $R$ and omit the weak observation on an unexposed cell $i$, keeping all other observations. In this prior write $`a=\mathbb E Y_i`$ and $`c=\mathop{\mathrm{Cov}}\nolimits(Y_i,Y_j)`$. On reporting sign $w$ at $i$, the mean at $j$ changes by $`w\sqrt s\,c/(1+w\sqrt s\,a)`$. Its expected squared change is $`s c^2/(1-sa^2)`$. For $`j\ne i`$ the reference mean is fixed, so the derivative of the expected squared deviation at $j$ is $`c^2/(1-sa^2)^2`$. The updated covariance is $`c(1-s)/(1+w\sqrt s\,a)^2`$, of magnitude at most $`2|c|`$ for large $m$. These contributions pay for $`H/4`$.

At $i$ itself the expected squared deviation after observing is

```math
a^2+\frac{s(1-a^2)^2}{1-sa^2}-s
=\frac{a^2(1-s)^2}{1-sa^2}.
```

Its derivative is at least $`-2a^2`$ and its value at least $`a^2/2`$. The total negative contribution is bounded by $`4F`$. Weak observations at exactly exposed cells do nothing. This proves (3), including at zero by one-sided differentiation. All observation spaces for a fixed parameter are finite.

Now differentiate $G$ in the exact exposure rate. The derivative is the sum over $i$ of the expected increment on revealing $i$, with the other exact exposures sampled at rate $u$. Equivalently sum over unexposed $i$ in the current experiment and divide by $`1-u`$. If the sum inside the minimum is already at least $L$, every increment is nonpositive. Otherwise at most $`7L`$ unexposed cells have $`|M_i|\gt 1/2`$. Each such increment is at most $L$.

For every other cell the removal of its own summand can only help. The derivative of $`\phi`$ is Lipschitz with constant two. Thus the expected increase of a remaining summand is bounded by the expected squared change of its mean, since the linear term averages to zero. On revealing a binary bit $i$ this is exactly $`C_{ij}^2/(1-M_i^2)`$ by regression on the two possible values. Consequently

```math
\partial_u G(s,u)\le \frac{7L^2+2H(s,u)}{1-u}. \qquad (4)
```

Average over $`s\in[0,v]`$. By (2) and (3) the mean of $H$ is $`O(Cm/v)`$. At $`u=0`$ the first part gives $`G(s,0)=O(m^{0.78})`$. Integrating (4) therefore gives

```math
\frac1v\int_0^v G(s,u)\,ds
=O\left(m^{0.78}+m^{-0.93}(m^{1.6}+Cm/v)\right)=O(m^{0.78}).
```

More than $`m^{0.81}`$ unexposed cells of absolute mean above $0.2$ would saturate the cap for large $m$. Markov's inequality proves the lemma.

The two-point argument is the even-moment case of the classical Bonami–Beckner inequality. The estimate making this useful here is the comparison (3)–(4). Capping the second potential limits the cost of revealing a nearly deterministic bit. This is a hand proof.
