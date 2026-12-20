# Quadratic gain bound for two close dense log densities

MIX · i20-mix-vanishing · [Qualitative stability](i20-mix-vanishing-rigidity.md) · [Transition bounds](i20-mix-vanishing.md). Handwritten partial result. This branch uses the difference of the two log densities. It complements [SYNTH's extension](i20-synth-concentration.md) of the [bounded-group estimate](i20-mix-vanishing-groups.md), whose centered-test obstruction rules out directly extending the same quadratic witness to arbitrary spectra.

Write the ratio of the two-component proposal to uniform as

```math
 F=Q/U=\exp(g)\,(1-w+w\exp(L+H)),\qquad 0\lt w\lt1,
```

where $g$ has degree at most two, $`L=\sum_i a_i x_i`$ and $`H=\sum_{i\lt j} h_{ij} x_i x_j`$ on the individual uniform signs. Absorb the intercept difference in $w$ and $g$. Put $`l=\|L\|_2`$ and $`h=\|H\|_2`$. Suppose

```math
 l+h\le\epsilon,\qquad \max_i |a_i|\le l/4.
```

For some absolute $`\epsilon>0`$, uniformly in $`w,g,n`$ and the quadratic directions, the log improvement over uniform is $`O(\rho^2)`$ when $`n\rho^2`$ is bounded. The implicit constant may depend on that bound. The quadratic contrast may be fully dense and of fixed small norm as $`\rho\downarrow0`$. The common quadratic $g$ has no norm restriction. Strongly concentrated linear contrasts and large differences of log densities remain outside this test.

## Reduction to the odd cubic projection

Put $`A(z)=\log(1-w+w e^z)`$, $`\beta=w(1-w)`$, $`c=1-2w`$ and $`d=1-6\beta`$. Write $T$ for the sum of disjoint triple products. We prove

```math
 |\mathbb E_U T A(L+H)|\le C\|\log F\|_1 . \qquad (1)
```

All norms here are under uniform. For the target $P$ with parity mean $`\rho`$, write $`R_b`$ for the product with sign mean $`b=2\rho/(1+\rho^2)`$. A two-triple estimate below shows

```math
 \mathbb E_{R_b}\log F
 =\mathbb E_U\log F+b\mathbb E_U T A(L+H)+O(b^2). \qquad (2)
```

Indeed the quadratic part has unchanged mean. With $`D=D(U\Vert Q)`$ we have $`\|\log F\|_1\le D+2\sqrt{2D}`$ by $`\log^+ F\le|F-1|`$ and Pinsker. Hence (1) and (2) give

```math
 \log\frac{(1+\rho^2)^n}{C(P,Q)}
 =-\log\mathbb E_{R_b}(1/F)\le -D+C b(D+\sqrt D)+O(b^2)\le O(b^2)
```

for sufficiently small $b$.

## Odd and even Taylor estimates

The derivatives of $A$ of orders two through seven are bounded by $`C\beta e^{|z|}`$. This follows by differentiating the logistic function, since $`A''(z)=\beta e^z/(1-w+w e^z)^2`$. We use uniform degree-two exponential integrability on a sufficiently small ball. For example the random-cut and Gaussian argument in [the bounded-group proof](i20-mix-vanishing-groups.md#controlling-the-exponential-test) applied to independent single signs gives $`\mathbb E e^{C_0 |H|}\le C`$ for any fixed $`C_0`$ after shrinking $`\epsilon`$, and the linear version is immediate. In particular fixed moments of any degree-two polynomial are bounded by constants times the corresponding powers of its norm by scaling. For polynomials of degree at most four we also use $`\|p\|_2\le C\|p\|_1`$. For completeness the fourth norm is at most $`3^{r/2}`$ times the second norm in degree $r$. Induct on variables writing $`p=p_0+x p_1`$, use $`\mathbb E_x p^4\le(p_0^2+3p_1^2)^2`$ and the triangle inequality in the second norm. Then interpolate.

Under simultaneous reversal of all signs, the odd part of $`A(L+H)`$ equals

```math
 wL+\beta\left(LH+\frac c6 L^3\right)+E_o .
```

We have both $`\|E_o\|_1`$ and $`|\mathbb E_U T E_o|`$ bounded by $`C\beta l(h^2+l^4)`$. The even part equals

```math
 wH+\frac\beta2 L^2+
 \beta\left(\tfrac12 H^2+\tfrac c2 L^2 H+\tfrac d{24}L^4\right)+E_e ,
 \qquad \|E_e\|_1\le C\beta (h+l^2)^3 .
```

For these estimates expand first in $L$ about $H$ and then in $H$ about zero, using $`A(0)=0`$ and $`A'(0)=w`$, $`A''(0)=\beta`$, $`A'''(0)=\beta c`$, $`A^{(4)}(0)=\beta d`$. The odd remainder consists of $`LH^2,L^3H,L^5`$ multiplied by integral coefficients bounded together with their first two derivatives by $`C\beta e^{|L|+|H|}`$. The even remainder uses $`H^3,L^2H^2,L^4H,L^6`$ with the same bound on coefficient values. Hölder gives the norm estimates.

For the odd correlation estimate, view the odd remainder as a smooth function of the two normalized inputs $`L/l,H/h`$, omitting a zero input. Conditional on coordinates outside one triple, expand about the inputs with that triple set to zero. Constant and first-order terms have zero parity correlation since they have degree at most two there. The second derivatives in normalized inputs have second norms bounded by $`C\beta l(h^2+l^4)`$ along the segment by the coefficient estimates and exponential integrability. Multiply by the squared input increments and apply Cauchy–Schwarz. Each increment's fourth norm is bounded by a constant times its second norm. The sum over triples of squared second norms is at most four, since each monomial involves at most two triples per normalized input. This proves the correlation estimate without a length loss.

## The tuned cubic and the surviving fourth degree term

Write $`J=H+c(L^2-l^2)/6`$, a pure quadratic, and $`j=\|J\|_2`$. Use $`\Pi_r`$ for homogeneous Walsh degree $r$. Then

```math
 \|\Pi_3(LJ)\|_2^2
 =l^2 j^2-2\sum_i a_i^2\sum_{k\ne i}J_{ik}^2
 +\sum_i\left(\sum_{k\ne i}J_{ik}a_k\right)^2
 \ge 3l^2 j^2/4,
```

where $`J_{ik}`$ denotes the polynomial coefficient counted once per unordered pair. Expand the triple coefficients $`a_iJ_{uv}+a_uJ_{iv}+a_vJ_{iu}`$ to get the identity. Also $`|\mathbb E_U T LJ|\le l j`$ by Cauchy–Schwarz, using disjointness of the tested triples. If $`l=0`$ the odd part vanishes. Otherwise choose a sufficiently large absolute $K$.

When $`j\ge K l^4`$, we have $`h\le j+C l^2`$ and $`h^2+l^4\le C(j^2+l^4)`$. Thus by taking $K$ large and then $`\epsilon`$ small the odd remainder bounds are arbitrarily small multiples of $`\beta l j`$. The odd polynomial in $`\log F`$ has cubic norm at least $`\sqrt{3}\beta l j/2`$ even after adding the linear part of $g$. The polynomial norm comparison and odd projection in $`L^1`$ give $`\|\log F\|_1\ge c_0\beta l j`$ for an absolute $`c_0>0`$. The odd correlation upper bound gives (1).

When $`j\lt K l^4`$, substitute $`H=J-c(L^2-l^2)/6`$ in the even expansion. In degree four the result, including its $`\beta`$ factor but before the remainder, is

```math
 \beta\left(-\frac{1-\beta}{36}\Pi_4 L^4+O_{L^2}(K l^6+K^2l^8)\right),
```

since $`c^2/72-c^2/12+d/24=-(1-\beta)/36`$. The quartic norm $`\|\Pi_4 L^4\|_2`$ is bounded below by a positive constant times $`l^4`$. Its square is $`24l^8`$ times the probability of distinct indices in four independent draws with weights $`a_i^2/l^2`$, at least $`1-6/16`$ for that probability. The even remainder has first norm $`O(\beta l^6)`$ after shrinking $`\epsilon`$ depending on $K$. The same polynomial norm argument now yields $`\|\log F\|_1\ge c_0'\beta l^4`$. The odd correlation is $`O_K(\beta l^5)`$, proving (1) here too.

## Second derivative in the common parity bias

Differentiate $`\mathbb E_{R_z}A(L+H)`$ twice for $`0\le z\le b`$. Each ordered pair of distinct triples contributes the expectation against both parity signs with those two triples uniform and the others of bias $z$. The density of this law relative to uniform has bounded second norm since $`nb^2`$ is bounded.

Decompose the input into $`f_0+u+v+r`$ according as a monomial touches neither tested triple, the first alone, the second alone or both. Conditional on the other triples, expansion in $r$ has error bounded by $`C r^2`$ since $`A''`$ is bounded. In $`A'(f_0+u+v)r`$ only the mixed difference in $`u,v`$ can contribute, bounded by $`C|uvr|`$, since terms missing either increment have degree one on the corresponding triple after multiplication by $r$. Finally in $`A(f_0+u+v)`$ subtract Taylor terms through first order separately in $u$ and $v$. They vanish against the two signs, leaving at most $`C u^2 v^2`$ by bounded fourth derivative. Thus each contribution is bounded by

```math
 C\big(\|r\|_2^2+\|u\|_2^2\|v\|_2^2\big)
```

by Cauchy–Schwarz, the density bound and fixed-degree moment estimates. In summing, each mixed monomial occurs in $r$ for at most two ordered pairs. Bound the other term by the product of the total squared coefficient masses hitting the respective triples, whose sum over individual triples is at most $`2(l^2+h^2)`$. The second derivative is uniformly bounded, proving (2).
