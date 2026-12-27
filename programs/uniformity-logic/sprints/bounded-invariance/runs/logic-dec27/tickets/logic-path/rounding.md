# What does one fewer path vertex cost?

Write $`N=2^{u^2}`$, $`k=K(N)=\min\{l\ge0:l!\ge N\}`$ and $`R=(u+1)2^{u^2-u}`$. The [graph-only code](path.md) takes $k+2$ vertices. Work in the [query model](exchange.md#result-and-access-assumptions), with a designated exchange of the first labels 1 and 2 witnessing every positive instance. Both orientations may compute. A cap $q(u)$ bounds the source calls **per labelling** through the translated bound for $u$.

## A sharp worst-case cost for a fixed saving

For every fixed integer $s\ge1$, suppose that for every sufficiently large $u$ a compiler uses at most $k+2-s$ vertices. Then

```math
\limsup_{u\to\infty}\frac{q(u)}{k^s}\ge1.
```

This is attainable. The nonadaptive two-orientation construction with $`q(u)=k^s+k^{s-1}`$ saves at least $s$ vertices for all sufficiently large $u$. If one requires zero outside the prefix `1,2` as in the [anchored model](groups.md), the same cap works adaptively. One more call suffices there with fixed queries. These are polynomial caps for each fixed $s$. The target program, size map and clock are fixed independently of the supplied unary bound.

**Upper bound.** The [grouped slot counts](groups.md#uniform-construction) give at most $N/q+uR$ slots in all three constructions, writing $q=k^s+k^{s-1}$ and using $q+1$ for the last. For $k\gt s$,

```math
\frac{N}{q}\le\frac{k!}{k^s(1+1/k)}
\le\frac{(k-s)!}{1+1/k},\qquad
\frac{uR}{(k-s)!}\le u(u+1)k^s2^{-u}\lt\frac{1}{k+1}
```

eventually, since $k\le u^2+u$. Thus the total fits in $(k-s)!$. Use the actual strictly increasing grouped size map even at small sizes where the saving is not promised. The caps are nondecreasing and computable by integer arithmetic.

**Lower bound.** Write $`P_l=\sum_{i=0}^{l}i!`$. Induction gives $P_l\le2l!$ and hence $P_l/l!\to1$. The [pair lower bound](exchange.md#a-lower-bound-that-allows-both-sides-to-compute) gives $`q(u)P_{k-s}\ge N-R`$ even using shorter paths. For each fixed $c\gt1$ the lemma below supplies unbounded sizes $u$ and integers $l$ with $l!/N\to c$. Eventually $l=k$, since $(l-1)!/N\to0$. On that sequence

```math
\frac{q(u)}{k^s}\ge
\frac{N-R}{k!}\cdot\frac{k!}{k^s(k-s)!}\cdot\frac{(k-s)!}{P_{k-s}}
\longrightarrow \frac{1}{c}
\quad\text{on the right}.
```

Let $c$ decrease to one. This proves a worst-case statement. It does not assert the same pointwise cost at every size.

Consequently each fixed polynomial query budget saves only a bounded number of vertices relative to $k+2$. Indeed even without the lemma, $`N\gt(k-1)!`$ and $`P_{k-s}\le2(k-s)!`$ force at least a constant times $`k^{s-1}`$ calls whenever the saving is $s$ and $k$ is large compared with $s$. Since $k\gt u$, choosing $s$ larger than the polynomial degree plus one rules out that saving eventually. Conversely any prescribed constant saving is available by changing the polynomial. There is no corresponding claim for an unrestricted compiler inspecting the source description.

## When the two orientations save a vertex

Fix $q\ge2$. Denote the slot counts for the adaptive and fixed-query anchored constructions by $S_A,S_F$. The two-orientation construction uses $S_A$ even with fixed queries. We have $`S_A/N\to1/q`$ and $`S_F/N\to1/(q-1)`$. Pick $`1/q\lt c\lt1/(q-1)`$. Along the sizes in the lemma,

```math
P_{l-1}/N\to0,\qquad P_l/N\to c,\qquad (l+1)!/N\to\infty.
```

For large members of this sequence, $`qP_{l-1}\lt N-R`$ and $`S_A\le l!`$. So both the adaptive anchored optimum and the unrestricted-orientation optimum within this model are $l+2$. Also $`(q-1)P_l\lt N-R`$ and $`S_F\le(l+1)!`$. The anchored fixed-query optimum is $l+3$. Thus the one-vertex gap occurs infinitely often. Taking instead $c\gt1/(q-1)$ gives infinitely many ties at $l+2$. The gap cannot exceed one eventually. If the smaller optimum is $b+2$ then $`2q b!\ge qP_b\ge N-R`$, so $(b+1)!$ eventually exceeds $S_F$.

## Lemma on factorial thresholds

For every constant $c\gt0$, there exist positive integers $u,l$ tending to infinity with $`l!/2^{u^2}\to c`$. It is important here to hit an interval shrinking on the scale of the inverse log factorial. Ordinary density modulo one for fixed intervals would not suffice.

**Smooth approximation.** Use natural logarithms and let $a=\log 2$. The differences of successive terms of $`\log(l!)-(l+1/2)\log l+l`$ equal $`1-(l+1/2)\log(1+1/l)=O(l^{-2})`$ by Taylor expansion. Thus for some constant $D$,

```math
g(y)=(y+1/2)\log y-y+D,\qquad \log(l!)=g(l)+O(1/l).
```

For large real $x$ define $f(x)$ by $`g(f(x))=a x^2+\log c`$, on the increasing branch. The following estimates use only differentiation.

```math
f(x)\sim\frac{a x^2}{2\log x},\qquad
f'(x)\sim\frac{a x}{\log x},\qquad
f''(x)\sim\frac{a}{\log x},\qquad
f'''(x)=O(1/x).
```

Indeed substitution with a fixed relative error of either sign brackets the inverse. At $y=f(x)$ we have $`g'(y)\sim 2\log x`$, $`g''(y)=O(1/y)`$ and $`g'''(y)=O(1/y^2)`$. Differentiate the defining identity successively. The second derivative equation has $`g'f''=2a-g''(f')^2`$, with the last term tending to zero. The third gives $`g'f'''=-3g''f'f''-g'''(f')^3`$, proving the bound.

**A long block with nearly quadratic phase.** For a large positive integer $m$ put $P=m^{12}$, $p=m^{11}+1$ and $H=m^3$. By continuity choose $X$ with $`f''(X)=p/P`$. One can bracket $X$ between $`\exp(am/2)`$ and $`\exp(2am)`$ by the asymptotic for $f''$, and $`\log X\sim am`$. Put $b=\lceil X\rceil$. Taylor expansion at $X$ yields, uniformly for integers $0\le j\lt P$,

```math
f(b+j)=Q(j)+O(P^3/X),\qquad Q(j)=\alpha+\beta j+\frac{p}{2P}j^2
```

for real $\alpha,\beta$. The rounding of $X$ only changes the lower coefficients of $Q$.

Write $`e(z)=\exp(2\pi \mathrm{i} z)`$ and $`\lVert z\rVert`$ for distance to the nearest integer. For $1\le h\lt H$ expand the squared modulus of the exponential sum, collecting pairs with difference $r$. For $r\ne0$ the phase difference is linear with slope $hpr/P$. A geometric sum gives

```math
\left|\sum_{j=0}^{P-1}e(hQ(j))\right|^2
\le P+2\sum_{r=1}^{P-1}\min\left(P,\frac{1}{2\lVert hpr/P\rVert}\right)
=O\bigl(P(h+\log P)\bigr).
```

Use $P$ at zero distance. Indeed $p$ is coprime to $P$. With $d=\gcd(h,P)$, the fractions modulo one for $0\le r\lt P$ give each multiple of $1/(P/d)$ in the unit interval $d$ times. The zeros cost at most $dP$, and the other terms are bounded by a harmonic sum times $O(P)$. Here $d\le h$.

**Finding the near integer.** The normalized exponential sums for $f(b+j)$ are therefore bounded uniformly at those frequencies by

```math
O\left(\sqrt{\frac{H+\log P}{P}}+HP^3/X\right)=o(1/H).
```

Use the nonnegative kernel $`F_H(z)=H^{-1}\left|\sum_{h=0}^{H-1}e(hz)\right|^2`$. Expanding the square gives constant coefficient one and fewer than $2H$ other coefficients, each of modulus at most one. Thus its average on $f(b+j)$ is $1+o(1)$. But at distance at least $`m^{-5/4}`$ from the integers, the geometric sum bound gives $`F_H(z)\le m^{5/2}/(4H)=o(1)`$. Some $u=b+j$ therefore has $`|f(u)-l|\lt m^{-5/4}`$ for an integer $l$. Since $g'$ between these arguments is $O(m)$, the log factorial error relative to $`a u^2+\log c`$ tends to zero. Exponentiating proves the lemma.

## Checks and scope

Run `python3 -B rounding.py`. [The controls](rounding.py) compare exact integers for $2\le u\le100$ and $1\le s\le4$ with $k\gt s$. At $u=66$ the necessary cap exceeds $`0.9k^s`$ for all four savings. Examples of strict gaps for $q=2,3,4,5$ occur at $u=12,16,26,47$ respectively. Only the [query lower bound](exchange.md#verification-and-limits) has supporting Lean coverage here. The threshold argument is a self-contained hand proof using classical quadratic sums and the Fejér kernel. These checks neither establish priority nor infer a runtime lower bound for general inspection.
