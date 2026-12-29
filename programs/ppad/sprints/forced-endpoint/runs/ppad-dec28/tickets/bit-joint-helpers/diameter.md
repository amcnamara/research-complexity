# A distance bound for minimal supports of affine masks

The application needs a test that reacts to **each** factor of a long product. We can enlarge the space of masks before designing the test. The cost of doing this will be a bounded increase in dimension for each fixed number of settings.

Let $`K\ge1`$ be an integer. Put

```math
\ell=\lceil\log_2(K+1)\rceil,\qquad
\epsilon=\frac{1}{128 K},\qquad \delta=\frac{2^{-80}}{K^2\ell^2}.
```

Let $H$ be any finite set of coordinates and $`U_0\le\mathbb F_2^H`$ have dimension at most $r$. We identify vectors with their supports and use addition modulo two. A **minimal support** is a nonempty support in a space with no strictly smaller nonempty support from that space contained in it.

**Lemma.** There exist a space $`V\supseteq U_0`$ and symmetric weights $`w_{ij}\in[0,1]`$ on $H$ with $`w_{ii}=1`$, satisfying

```math
D=\dim V\le 2r/\delta,\qquad
\sum_{i\ne j}w_{ij}\le r/16,\qquad
w_{ij}\ge\exp(-\epsilon |T|)\quad(i,j\in T)
\qquad (1)
```

for every minimal support $T$ in $V$. The sum counts ordered pairs. In addition, for any $`t\ge1`$ the union of supports of words of weight at most $`6t`$ in $V$ has size at most $`4r\max\{1/\delta,12t\}`$. Both costs use the original rank bound $r$.

## Enlarge the space

For a finite binary space $L$ and a vector $a$ on the same coordinates set

```math
Z_\gamma(a+L)=\sum_{x\in a+L}\exp(-2\gamma |x|),\qquad
R_\gamma^L(a)=Z_\gamma(a+L)/Z_\gamma(L).
```

Start at $`L=U_0`$. If some $`a\notin L`$ has $`R_\delta^L(a)\gt\exp(-\delta/2)`$, adjoin $a$ to the span and repeat. Each step increases dimension by one and multiplies $`Z_\delta`$ by more than $`1+\exp(-\delta/2)`$. Stop at $V$. Projecting onto $D$ pivot coordinates can only increase the sum, so

```math
(1+\exp(-\delta/2))^{D-r}
\le Z_\delta(V)\le(1+\exp(-2\delta))^D.
```

The gap between the two base logarithms is at least $`\delta/2`$ by integrating $`1/(1+\exp s)`$ from $`\delta/2`$ to $`2\delta`$. The first logarithm is at most one. This proves the dimension bound.

For $`x\in V`$ put $`\sigma_i(x)=(-1)^{x_i}`$. Let $`Z(h)`$ denote the uniform mean of $`\exp(\sum_i h_i\sigma_i)`$ over $V$ and let $`m_i(h), C_{ij}(h)`$ be the means and covariances of these signs under the corresponding normalized law. Use [the finite comparison, (1)](../bit-single-helper/correlation.md#comparison-for-arbitrary-signs) at `9059467c24fbe6e7ec10a0ae4a7d77586b06d515`. For $`|h|\le k`$ coordinatewise,

```math
Z(h)^2|C_{ij}(h)|\le Z(k)^2 C_{ij}(k). \qquad (2)
```

The comparison also holds with either observable any product of signs. Just append that character with field zero in the two-copy argument.

The stopping condition persists at every $`\gamma\ge\delta`$. Indeed, with $`h_i(a)=\gamma(-1)^{a_i}`$, expansion in characters gives

```math
R_\gamma^V(a)=\frac{Z(h(a))}{Z(\gamma{\bf1})}
=\frac{\sum_{y\in V^\perp}(-1)^{a\cdot y}(\tanh\gamma)^{|y|}}
{\sum_{y\in V^\perp}(\tanh\gamma)^{|y|}} .
```

Each exponential factor has constant coefficient $`\cosh\gamma`$ and sign coefficient $`(-1)^{a_i}\sinh\gamma`$. Only characters trivial on $V$ survive. The last ratio is the mean of a sign product on $`V^\perp`$ at common positive field $`-\frac12\log(\tanh\gamma)`$. Its derivative with respect to that field is a sum of nonnegative covariances by (2) on the dual space. The field decreases with $`\gamma`$. In particular

```math
a\notin V\quad\Longrightarrow\quad
\log R_\gamma^V(a)\le-\delta/2\qquad(\gamma\ge\delta). \qquad (3)
```

## Pay for the enlarged space using the original rank

For every $`0\lt\gamma\le\delta`$,

```math
\gamma|H|-\log Z(\gamma{\bf1})=D\log 2-\log Z_\gamma(V)\le2r .
```

Indeed the ratio calculation applies to every intermediate space $L$. Each adjunction at $`\delta`$ thus multiplies $`Z_\gamma`$ by at least $`1+\exp(-\delta/2)`$ even at the smaller field. Its cost in the displayed deficit is at most $`\delta/4`$ by the arithmetic and geometric mean inequality. The starting deficit is at most $`r\log 2`$. Now use $`D\le2r/\delta`$.

Write $`f(\gamma)=\log Z(\gamma{\bf1})`$. Its derivative is the sum of the sign means and its second derivative is the variance of their underlying sum. Convexity and $`f(0)=0`$ imply

```math
\sum_i(1-m_i(\gamma{\bf1}))=|H|-f'(\gamma)\le 2r/\gamma
\qquad (0\lt\gamma\le\delta).
```

Take $`\gamma=\min(\delta,1/(12t))`$. For any bit $i$ on a word of weight at most $`6t`$, translation by that word pairs each vector having bit zero with one having bit one. Their probability ratio is at most $`\exp(12t\gamma)\le e\lt3`$ in either direction. Thus $`1-m_i\ge1/2`$. The asserted union bound follows.

## Choose one field and a distance

Choose $`\beta\in[\delta,2\delta]`$ so that the covariances at $`k=\beta{\bf1}`$ satisfy

```math
\sum_{i,j} C_{ij}(k)\le 2r/\delta^2. \qquad (4)
```

Indeed $`f'(\delta)\ge |H|-2r/\delta`$ and $`f'(2\delta)\le |H|`$. Average the second derivative on the interval.

Abbreviate $`C_{ij}=C_{ij}(k)`$. For distinct indices put $`w_{ij}=\beta^2 C_{ij}/128`$. Equation (4) proves the cost bound in (1). We claim

```math
w_{ip}w_{pj}\le w_{ij}. \qquad (5)
```

Coincident indices are immediate since all covariances are in $`[0,1]`$. For three distinct indices write $`X=\sigma_i`$, $`Y=\sigma_j`$, $`P=\sigma_p`$, $`m=\langle P\rangle_k`$. Change just field $p$ by $v$ between $`-\beta`$ and zero. Put $`z=\tanh v`$. The weight multiplier is $`\cosh v(1+zP)`$. Consider the quadratic

```math
Q(z)=\langle XY(1+zP)\rangle_k(1+zm)
-\langle X(1+zP)\rangle_k\langle Y(1+zP)\rangle_k
=a+bz+cz^2.
```

We have $`a=C_{ij}`$ and $`mb-m^2a-c=C_{ip}C_{pj}`$ by expansion. By (2), $`(\cosh v)^2|Q(z)|\le a`$. Take $`s=\beta/4`$. All three nodes $`0,-s,-2s`$ are available since $`\tanh\beta\ge\beta/2`$ for $`0\le\beta\le1`$ by concavity there. Their first and second differences give $`|c|s^2\le2a`$ and $`|b|s\le4a`$. Hence $`C_{ip}C_{pj}\le7a/s^2\le128a/\beta^2`$, proving (5).

Consequently $`d(i,j)=-\log w_{ij}`$, with value infinity when the weight vanishes, is a distance allowing disconnected components. Unsubscripted logarithms in this lemma are natural.

## A cut grown from the middle

Fix a minimal support $T$ of size $b$ at least two. For any split into nonempty $A,B$ the function $`F(S)=\log R_\beta^V(S)`$ satisfies

```math
F(T)-F(A)-F(B)+F(\varnothing)\ge\delta. \qquad (6)
```

Both proper pieces are outside $V$ by minimality. Apply (3) and use $`F(T)=F(\varnothing)=0`$.

Order $A$ and $B$ separately. Write $`A_i,B_j`$ for the respective prefixes **before** $`i\in A,j\in B`$. Telescope in the two indices. The left side of (6) is the sum of the mixed changes of $F$ for adding $i,j$ at $`A_i\cup B_j`$. With $`m=|A_i|+|B_j|+2`$, each mixed change has absolute value at most

```math
\min\{4\beta^2,\ 512 w_{ij}\exp(4\beta m)\}. \qquad (7)
```

Indeed integrate the mixed partial of $`\log Z`$ on the rectangle where fields $i,j$ run from $`+\beta`$ to $`-\beta`$, with earlier indices already reversed. This partial is the covariance of the two signs and has absolute value at most one. Every field lies in $`[-\beta,\beta]`$ and at most $m$ differ from $k$. Hence $`Z(h)\ge\exp(-2\beta m)Z(k)`$ and (2) gives the other estimate. In particular a split across components is impossible by (6) and (7).

Suppose the diameter $L$ of $T$ exceeds $`\epsilon b`$. Choose one endpoint and place each index $i$ at its distance $`x_i`$ from this endpoint, in $`[0,L]`$. Both endpoints occur, and $`|x_i-x_j|\le d(i,j)`$. There is $`c\in(0,L)`$ such that for every $`u\gt0`$,

```math
\#\{i:|x_i-c|\le u\}\le 12u/\epsilon. \qquad (8)
```

Otherwise at every centre in $`[0,L]`$ choose an open interval of radius $u$ with more than $`12u/\epsilon`$ points, counting multiplicities. A strict failure for a closed interval persists on slightly enlarging it. Endpoints admit such intervals since they carry points. Take a finite subcover and repeatedly select a longest remaining interval, removing those meeting it. The selected intervals are disjoint, and their concentric triples cover $`[0,L]`$. This gives $`L\le6\sum u\le\epsilon b/2`$, a contradiction. No site lies at the selected centre.

Split at $c$ and order **on both sides by increasing distance from the cut**. For an opposite pair write $`u=|x_i-c|+|x_j-c|`$. Now $`m\le12u/\epsilon`$ by (8). This local count is why the order matters. Since $`48\beta/\epsilon\le1/2`$, (7) is at most

```math
\min\{4\beta^2,512\exp(-u/2)\}
\le 4\beta^2{\bf1}\{u\le8\log(1/\beta)\}
+512\beta^2\exp(-u/4).
```

For the tail, one factor $`\exp(-u/4)`$ is at most $`\beta^2`$. The near pairs use only indices within $`8\log(1/\beta)`$ of the cut. By integrating (8) against $`\exp(-u/4)/4`$, the sum of $`\exp(-|x_i-c|/4)`$ is at most $`48/\epsilon`$. The sum of the mixed changes is therefore bounded in absolute value by

```math
\frac{\beta^2}{\epsilon^2}
\left(4(96\log(1/\beta))^2+512\cdot48^2\right)\lt\delta
```

using $`\beta\le2\delta`$, $`\log(1/\beta)\le84\ell`$ and the specified constants. This contradicts (6). The diameter bound gives (1), including singleton supports by the diagonal convention.
