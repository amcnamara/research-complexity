# A restriction common to many powers

All inputs in this calculation belong to one Boolean cube. The distribution of the fixed coordinates will depend on the two scores. Once chosen, these coordinates are the same for every test. All logarithms are natural.

## Relative error for one power

Use uniform measure on $`\{-1,1\}^N`$. Write $`D_i u=(u-u^{\oplus i})/2`$ for the Walsh projection onto supports containing $i$, $`D_A=\prod_{i\in A}D_i`$ and $`\Delta=\sum_iD_i`$. Take a real polynomial $u$ of degree at most $`d\le e^{-1000} N`$, and

```math
 2\le p\le 2+1/\ln N .
```

Choose $r$ free bits $R$ uniformly without replacement, $`1\le r\le N/2`$. Write $B$ for the exterior assignment, and use $`\mathbb E_R`$ for the uniform mean on the remaining bits with this exterior. Write $`u_{R,B}`$ for the restricted function and $P$ for orthogonal projection in these bits onto degrees at most $`\lfloor r/4\rfloor`$. Draw $B$ according to the marginal of the law with density $`|u|^p/\mathbb E|u|^p`$, for $u$ nonzero. Then for all large $N$

```math
 \Pr\{\|(1-P)u_{R,B}\|_2\gt e^{-12r}\|u_{R,B}\|_2\}\le e^{-100r}.       \qquad (1)
```

The bias in the choice of exterior is essential to the proof. Both norms **inside** the event use uniform free bits.

Use Eskenazis and Ivanisvili, [v2, 8 September 2020, Theorem 14, equation (28)](https://arxiv.org/pdf/1902.02406v2#page=6), [publication](https://doi.org/10.1007/s00440-020-00973-y). Their scalar estimate for complex functions of Walsh degree at most $d$ is

```math
 \|\Delta u\|_p\le 10d^{2-\theta_p/\pi}\|u\|_p,\qquad
 \theta_p=2\arcsin(2\sqrt{p-1}/p).
```

The zero degree case is immediate. For the stated range $`1-\theta_p/\pi=(2/\pi)\arcsin((p-2)/p)\le p-2`$. Hence the bound is at most $`10 e d\|u\|_p`$.

For $`J(t)=|t|^{p-2}t`$, the two-point inequality

```math
 (J(a)-J(b))(a-b)\ge 2^{2-p}|a-b|^p
```

follows by minimizing the increment of $J$ on an interval of fixed length at the centered interval, since $`J'(t)=(p-1)|t|^{p-2}`$ is even and increasing on the positive half-line. For $`p=2`$ take the identity directly. Average over pairs differing in coordinate $i$, and apply Hölder to get

```math
 \sum_i\|D_i u\|_p^p\le\mathbb E J(u)\Delta u
 \le 10 e d\,\|u\|_p^p.                                                \qquad (2)
```

The projection $`D_A u`$ still has degree at most $d$. Apply (2) successively along a uniform ordered list of $s$ distinct indices, omitting previously used terms from the nonnegative sum. For a uniform $s$-set $A$, $`s\le r`$,

```math
 \mathbb E_A\|D_Au\|_p^p\le (20 e d/N)^s\|u\|_p^p .
```

Put $`s=\lfloor r/4\rfloor+1`$. Parseval on the free bits bounds the squared discarded norm by $`\sum_{A\subseteq R,\ |A|=s}\mathbb E_R|D_Au|^2`$ since each discarded support contains some such $A$. Write $`M=\binom rs`$. Raise this bound to $`p/2`$, paying $`M^{p/2-1}`$ by convexity, and use Jensen for each conditional moment. With the **uniform** exterior and random $R$ this gives

```math
 \mathbb E_{R,B}^{\rm unif}\|(1-P)u_{R,B}\|_2^p
 \le M^{p/2}(20 e d/N)^s\mathbb E|u|^p .
```

On the event in (1) the likelihood numerator of $B$ is bounded by

```math
 \mathbb E_R|u|^p\le 2^{r(p/2-1)}\|u_{R,B}\|_2^p
 \le 2^{r(p/2-1)}e^{12pr}\|(1-P)u_{R,B}\|_2^p .
```

Use $`M\le 2^r`$, $`p\le3`$, $`s\ge r/4`$ and $`20 e d/N\le e^{-990}`$ to prove (1).

## Comparing exteriors on an interval of slopes

Let $f,g$ be nonvanishing real polynomials on the same cube. For nonnegative vectors $x$ define

```math
 W_x=|f|^{x_1}|g|^{x_2},\quad
 F(x)=\ln\mathbb E W_x,\quad
 d\nu_x=W_x e^{-F(x)}d\mu,\quad
 G(x)=\ln\mathbb E_R W_x,
```

where $\mu$ is uniform. Here $G$ depends on $R,B$. Fix a radius $K$, a slope $t$ and a closed interval $I$ centered at $t$ inside $`[1,2]`$. Write $`z=(K,Kt)`$ and $`\phi(v)=F(K,Kv)`$. Suppose

```math
 0\le\phi(v)-\phi(t)-(v-t)\phi'(t)\le r\quad (v\in I).                  \qquad (3)
```

Consider a list of at most $`e^r`$ nonnegative integer vectors $y$ with $`y_1\gt0`$, $`y_2/y_1\in I`$, $`2\le K/y_1\le2+1/\ln N`$. Require the actual degree of each $`U_y=f^{y_1}g^{y_2}`$ to be at most $`e^{-1000}N`$. For large $r$ one can choose **one** $R,B$ such that

* the relative error in (1) is at most $`e^{-12r}`$ for every $`U_y`$, and
* there is a linear function $A$ with

```math
 |G(x)-A(x)|\le4r
 \quad(0\lt x_1\le K,\ x_2/x_1\in I).                                \qquad (4)
```

Indeed draw $R$ uniformly and take the exterior from $`\nu_z`$. For $`p=K/y_1`$ set $`z'=py`$. Under $`\nu_{z'}`$ equation (1) applies to $`U_y`$ because $`|U_y|^p=W_{z'}`$ exactly. Both $`z'`$ and $`2z-z'`$ have slopes in $I$. Thus

```math
 \mathbb E_{\nu_{z'}}(d\nu_z/d\nu_{z'})^2
 =\exp(F(z')+F(2z-z')-2F(z))\le e^{2r}.
```

Cauchy–Schwarz transfers each failure probability to at most $`e^{-49r}`$. This calculation is on full inputs and independent choices of $R$. It applies to the event depending only on $R,B$.

For either endpoint $v$ of $I$ and $`w=(K,Kv)`$, the ratio of the marginal probabilities of the exterior under $`\nu_w,\nu_z`$ is

```math
 \exp(G(w)-G(z)-F(w)+F(z)).
```

It has mean one under the chosen experiment. With additional failure probability at most $`2e^{-r}`$ both ratios are at most $`e^r`$. The union of all failures has probability below one. Keep one success and set

```math
 A(x)=x_1 G(z)/K+(x_2-tx_1)\phi'(t)/K .
```

By (3) the two endpoints have $`G(w)\le A(w)+2r`$. Convexity gives this throughout the segment and down to the origin. For a lower bound take one local input at which $`\ln W_z\ge G(z)`$. At this input $`\ln W_w\le G(w)+r\ln 2`$ throughout the segment, since the atom has probability $`2^{-r}`$. By linearity of the pointwise log in the exponent, reflecting about $z$ gives $`\ln W_w\ge A(w)-3r`$ there. Scale down along the ray to $x$ and include that single atom in the local expectation. This proves (4).

Different exterior laws in (1) have thus produced simultaneous estimates on a single actual cube. No estimate asserting a small ratio of global first and fourth moments was used.
