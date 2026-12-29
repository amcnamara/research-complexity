# Large ratios forced by signs alone

Fix the sample in [the precision lemma](precision.md#statement). We use $`s=n^{1/80}`$, $`k=\lfloor s^{22}\rfloor`$, $`T=\lceil n/k\rceil`$, $`U=s^{23}`$ and $`\Gamma=U^2=s^{46}`$. Consider the positive thresholds

```math
 D=4\lfloor k/4\rfloor,\qquad
 b_i=\lfloor U(1+i/D)\rfloor\quad(0\le i\lt D).
```

## A direct price for the representative

For the same signs on the odd inputs of any linear restriction, even before correction, every real unit-margin representative satisfies

```math
 \ln\|F\|_{\rm coef}=\Omega_\delta(s^{33}).                  \qquad (5)
```

In fact, take just one uniform odd-total slice of that restriction with free weight within two of half the free dimension. It has linear numbers of free zeros and ones. Use (1) of [the precision lemma](precision.md#statement) with a smaller fixed margin. At every $`y=b_i\pm u`$ used above, the unweighted density is at least $`e^{-O(\Gamma)}`$ by the unmasked estimate. The sign constraint need only hold on this slice, while the norm is charged in the ordinary basis on the cube.

Suppose $`\|F\|_{\rm coef}\le e^E`$ for $`E=\epsilon s^{33}`$ and fixed small $`\epsilon\gt0`$. Use

```math
 W_\pm=\prod_{j=0}^{\lceil E/\ln 2\rceil}(1\pm F/2^j)^{2t},
 \qquad t=\lfloor\beta n/E^2\rfloor .
```

For fixed sufficiently small $`\beta\gt0`$, independent of $`\epsilon`$, the log coefficient cost $`O(t E^2)`$ is less than half the projection error exponent. The full range of magnitudes lies in the grid, so the correct weight is at least one and the wrong weight is at most $`3^{-2t}`$ times it on each prescribed side. Discarding distant inputs costs the same negligible kernel tail as before. Since $`\Gamma+t=o(n)`$, the projected comparison with factor $`e^{-t}`$ now holds at **every** offset. The total contrast per root yields $`tDk\le C_2 T`$ for an absolute constant $`C_2`$. But $`tDk/T\sim\beta/\epsilon^2`$, impossible on choosing $`\epsilon`$ small enough. This proves (5). It does not identify a minimizing coefficient list.

## Resolving the sign by two polynomials

Put $`h=\lfloor s^{19}\rfloor`$, $`t=\lfloor m/(2(2h+1))\rfloor=\Theta(s^{15})`$ and use the two nonnegative weights

```math
 W_\pm=V^m\prod_{j=-h}^h (1\pm V/2^j)^{2t}.
```

This is the geometric-scale sign comparison from [Newman's construction as given by Sherstov, Theorem 2.4](https://arxiv.org/pdf/0910.1862v1#page=16), with repetition. The weights have coefficient norm at most $`\exp(2mC\Gamma+O(m(h+1)))`$ by submultiplicativity. The extra exponent is $`O(s^{53})=o(n)`$. On $`2^{-h}\le|V|\le2^h`$ the weight corresponding to the sign is at least $`V^m`$. The other is at most $`3^{-2t}`$ times this correct weight. Indeed one scale has $`1\le |V|/2^j\le2`$ and all scales favor the correct sign.

The contribution from outside these magnitudes to the smoothed averages of either weight or $`V^m`$ is at most $`e^{-\Omega(mh)}`$, uniformly in $y$. Below the range each weight is at most $`2^m2^{-hm}`$. Above it each is at most $`2^{(h+1)m}|V|^{2m}`$, giving expectation there at most

```math
 2^{(h+1)m-h(4P-2m)} e^{4C\Gamma}.
```

Here $`\Gamma=o(mh)`$, $`4m\le P`$ and the kernel costs at most $`e^{4k}`$. At $`y=b_i\pm u`$ one may also discard $`|Z_X-y|\ge e^{-k}/2`$ with negligible absolute error. The kernel on that event is at most $`\exp(4k-e^{6k}/8)`$, and the weights are bounded by their coefficient norms. On what remains, the sign on odd inputs is prescribed by the side of the center.

Write $`p_\pm`$ for the degree-at-most-$`4T`$ projections of the two weights with the odd mask in [the precision lemma](precision.md#statement). At either point of a good pair from (3), label these polynomials $`p_{\rm right},p_{\rm wrong}`$ according to the prescribed sign there. Before projection the correct average is at least $`A(y)-e^{-\Omega(mh)}`$ and the wrong one is bounded by $`3^{-2t}`$ times the correct average plus $`e^{-\Omega(mh)}`$. The projection errors are $`e^{-\Omega(n)}`$. Since $`mh=\Theta(s^{53})`$ dominates both $J$ and $t$, we obtain

```math
 \phi_v(y)p_{\rm right}(y)\ge e^{-O(J)},\qquad
 |p_{\rm wrong}(y)|\le e^{-t}|p_{\rm right}(y)|.
```

In particular both polynomials are nonzero, since the roles swap across each good pair. For $`r=p_+/p_-`$, ignoring the finitely many zeros and poles, we get

```math
 \sum_i\int_{e^{-k}}^1
 \left|\ln|r(b_i+u)|-\ln|r(b_i-u)|\right|\frac{du}{u}
 \ \ge\ \Omega(tDk)=\Omega(s^{59}).                        \qquad (4)
```

The sum here uses the required centers. The probability lower bound for the good pairs applies to their joint measure, with no assertion about a particular prescribed center.

## Total contrast per root

Every root of either polynomial contributes at most an absolute constant to the left of (4) after using the triangle inequality. For a complex root at distance $a$ from the center, the absolute difference of the two logarithms of distances is at most $`\ln((a+u)/|a-u|)`$ by the triangle inequalities. For the nearest center, if $`a=0`$ the difference vanishes. Otherwise scaling by $a$ bounds the integral by

```math
 \int_0^\infty \ln\frac{1+x}{|1-x|}\,\frac{dx}{x}\lt\infty.
```

This has an integrable logarithmic singularity, is bounded near zero after division by $x$, and decays quadratically at infinity. For the other centers use $`a\ge jU/(4D)`$ in distance rank $`j+1`$ and $`\ln((a+u)/(a-u))\le4u/a`$. Their integrals sum to $`O(D\ln D/U)=o(1)`$. Constants in the polynomial factorization cancel. There are at most $`8T=O(s^{58})`$ roots in all, contradicting (4). This proves (1).

The two root estimates have different jobs. The local bound keeps enough mass to resolve the sign even at very small offsets. The total degree then limits how many such sign comparisons are possible.

The consecutive spacings are at least $`U/(2D)`$, which tends to infinity. All logarithms below are natural.

## Claim

Choose **any** restriction and product law $`\pi`$ of the [stated kind](projection.md#statement), with fixed $`\delta`$. Fix constants $`C,c\gt 0`$. Consider any real score $F$ in the membership basis on that cube, with $`|F|\ge1`$ and coefficient norm at most $`e^{C\Gamma}`$. Suppose that at a set of at least $`D/2`$ of the centers $`b_i`$, on inputs of **odd total size** with $`0\lt |Z_X-b_i|\lt2`$, its sign is constant on either side and opposite across the center. The orientation may vary by center. There is no other sign requirement.

Uniformly over all these choices and all real $`P\ge c s^{34}`$, for all sufficiently large $n$,

```math
 \ln\frac{\||F|^P\|_4}{\||F|^P\|_1}\gt C\Gamma.             \qquad (1)
```

The same proof permits different fixed constants on the norm and the ratio by enlarging $C$. We give the argument because the ability to choose **any** low-norm replacement after seeing the signs rules out a test of the magnitudes of the original words alone.

## An even power on the odd inputs

Suppose (1) fails. Set $`V=F/(\mathbb E|F|^P)^{1/P}`$. Then

```math
 \mathbb E|V|^P=1,\qquad \mathbb E|V|^{4P}\le e^{4C\Gamma},
 \qquad \|V\|_{\rm coef}\le e^{C\Gamma}.
```

Take $m$ even with $`m\sim\alpha s^{34}`$ for a sufficiently small fixed $`\alpha\gt0`$, so $`4m\le P`$. All coefficients below are multilinearized on the cube. Products cost at most the product of norms, since supports take unions. Choose $`\alpha`$ so that

```math
 2C\alpha\lt\frac14\min(c_\delta,-\delta\ln(1-\delta))
```

using (1) of [the precision lemma](precision.md#statement). Hence all weights of norm at most $`\exp(2mC\Gamma+o(n))`$ have exponentially small projection error, even with the odd mask $o$. They also have exponentially small correlation with $`(-1)^{|X|}`$ before masking. Indeed a monomial has parity correlation in absolute value at most $`(1-\delta)^{\delta n}`$ by multiplying the per-bit factors $`-p_i`$ on the support and $`1-2p_i`$ elsewhere, up to the sign from fixed ones.

By Hölder interpolation between moments $m$ and $`4P`$,

```math
 \mathbb E V^m\ge\exp(-4C\Gamma(P-m)/(3P)).
```

Consequently $`\mathbb E o V^m\ge e^{-O(\Gamma)}`$. In particular even an adversarial choice of all even-input values cannot hide the entire moment from this test.

Define the smoothed moment and its polynomial by

```math
 A(y)=\mathbb E o V^m\phi_\tau(y-Z_X)
     =\phi_v(y)p(y)+O(e^{-\Omega(n)}),\qquad \deg p\le 4T.
```

Take $`R=C_0 U`$ for a sufficiently large constant $`C_0\ge4`$. The integral of $A$ on $`[-R,R]`$ is at least $`e^{-O(\Gamma)}`$. Indeed with $`b=\lfloor\Gamma\rfloor`$ the probability of $`|Z_X|\gt R/2`$ is at most $`(128/C_0^2)^b`$ by the moment bound. Cauchy–Schwarz with $`\mathbb E V^{2m}\le 1`$ makes the omitted mass less than a quarter of the available odd moment by choosing $`C_0`$ large. The independent smoothing normal has negligible tail beyond $`R/2`$. There is therefore some $`|y_0|\le R`$ with $`p(y_0)\ge e^{-O(\Gamma)}`$.

## Local control of the roots

We need to bound the number of roots near the centers more sharply than by the total degree. Since $`A(y)\le1/\tau`$ and $`1\le v\le2`$, on $`[-\sqrt T,\sqrt T]`$ we have $`|p(y)|\le\exp(O(\Gamma)+y^2/2)`$. The polynomial

```math
 q(y)=p(y)(1-y^2/T)^T
```

has degree at most $`6T`$ and supremum at most $`e^{O(\Gamma)}`$ on that interval. Expand it in the Chebyshev polynomials of $`y/\sqrt T`$. Each coefficient is bounded by twice this supremum by cosine orthogonality. The recurrence gives $`|T_j(w)|\le(1+2|w|)^j`$ for complex $w$. Thus on $`|z|\le20R`$ the logarithm of the supremum is $`O(\Gamma+R\sqrt T)`$. Dividing out the damping costs at most $`e^{O(R^2)}`$, since $`R^2=o(T)`$. In particular

```math
 \sup_{|z|\le20R}|p(z)|\le e^{O(J)},\qquad J=s^{52}.
```

There are at most $`O(J)`$ roots $`\zeta`$ with $`|\zeta|\le6R`$, counted with multiplicity. Indeed on a circle centered at $`y_0`$ of radius between $`15R`$ and $`16R`$ avoiding the roots, the mean of $`\ln|p|`$ exceeds its value at the center by at least $`\ln(15/7)`$ for each such root. This follows by factoring and averaging each logarithm, which gives the log of the larger of the radius and the distance to the root.

Remove these roots as factors $`(z-\zeta)/(16R)`$. The quotient has modulus at most $`e^{O(J)}`$ on $`|z|=12R`$ since the removed factors there have modulus at least $`6/16`$. It obeys the same bound inside by the maximum principle, has modulus at least $`e^{-O(\Gamma)}`$ at $`y_0`$ and has no zeros on $`|z|\le 5R`$. Subtract the log of its modulus from a sufficiently large constant times $J$. This positive harmonic function is $`O(J)`$ throughout $`|z|\le3R`$ by comparison with its value at $`y_0`$ using the Poisson kernel on $`|z|=5R`$, where the kernel ratios are bounded. We conclude for $`|y|\le3R`$ that

```math
 \ln|p(y)|\ge -O(J)-
 \sum_{|\zeta|\le 6R}\ln\frac{16R}{|y-\zeta|}.             \qquad (2)
```

## Many pairs keep mass on both sides

Choose $i$ uniformly from the required centers, and $u$ on $`[e^{-k},1]`$ with probability measure $`du/(ku)`$. For **each** root in (2), the mean of its loss is bounded by a constant at either $`y=b_i\pm u`$. To see this, order the centers by distance to its real part. Apart from the nearest, the center of rank $`j+1`$ is at distance at least $`jU/(4D)`$, so offsetting by one still gives a total loss at most $`\sum_{j=1}^D\ln(C_1D/j)=O(D)`$ at fixed $u$, for a suitable constant $`C_1`$.

For the nearest center the loss is at most

```math
 \ln(16R/u)+\ln^+(u/|u-a|),
```

where $a$ is the signed displacement of the real part in the chosen direction. The first term averages to $`O(\ln R+k)`$. The second is bounded by $`\ln 2`$ outside the range $`a/2\le u\le2a`$ for $`a\gt0`$ and vanishes for $`a\le0`$. Inside that range the singularity is integrable against $`du/u`$ with absolute constant integral by scaling. The nearest-center average is therefore $`O(D)`$ too. Divide by at least $`D/2`$ centers.

The losses are nonnegative here. Markov applied to their sum on the two sides gives a set of pairs of probability at least one half with both polynomial moduli at least $`e^{-O(J)}`$. The Gaussian density is at least $`e^{-O(\Gamma)}`$ at these points. Since $`J=o(n)`$ and $`A\ge0`$, both points satisfy

```math
 A(b_i\pm u)\ge e^{-O(J)} .                                \qquad (3)
```
