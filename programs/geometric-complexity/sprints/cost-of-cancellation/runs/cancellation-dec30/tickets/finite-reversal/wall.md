# Integral prices on every prescribed open wall

**Author candidate for signed work.** Let $`p(x)`$ list the $`n`$ bits of a binary word and all unordered pair products. Put $`D=n(n+1)/2`$, $`C_n=\mathrm{conv}\{p(x)\}`$ and $`f=h_{C_n}`$. Use one deterministic acyclic graph of arbitrary real signed affine gates with biases and $`G`$ physical binary maxima. Allow unbounded fan-out, bypasses, repeated slots, unrestricted depth and redesign for each $`n`$. Count each maximum once. Assume

```math
|F(w)-f(w)|\le 1\quad
(w\in\mathbb Z^D,\ \|w\|_\infty\le\lfloor n^{1+\gamma}\rfloor),
\qquad 0\lt\gamma\le1\ \text{fixed},\qquad G=O(D\log D).
```

Fix **any** two distinct binary words before seeing the graph. Write $`e`$ for their segment in the display. There is a distribution on tested integer prices exposing exactly $`e`$ such that for two independent draws the mean number of physical maxima with opposite **strict** slot comparisons is at least

```math
\frac{\big((\gamma/2-o(1))D\log_2 D\big)^2}{2G}.              \qquad (1)
```

In particular a constant fraction of the pairs reverse $`\Omega(D\log D)`$ comparisons simultaneously. At $`G=(\gamma/2+o(1))D\log_2 D`$, if attainable, some pair reverses $`(1-o(1))G`$. Radius $`n^2`$ allows $`\gamma=1`$. These are signs of the original biased graph. Any comparison tied at either end contributes zero. The entire real segment of the two prices exposes exactly $`e`$ by strictness against each other word. The error promise is needed only at specified integer probes. The graph need not return witnesses.

## Input from the finite counting argument

Use $`b`$ data bits and a family of $`N`$ zero-constant quadratic scores $`v(z)`$ on them. All center coefficients in singleton and unordered pair coordinates are integers of magnitude at most $`B\ge1`$. The family has common maximum $`C`$, and for every ordered distinct $`v,v'`$ some binary word gives $`2v(z)-v'(z)\ge C+6`$. These are facts about explicit test prices.

For the full rate use [the grouped construction](../thin-cells/groups.md) at `df3a232fc30972bd48a45a6d5b9db920dc7afd55`, with the following slight thinning. Let $`h=\lceil\log_2 n\rceil`$, $`r=\lceil n/h\rceil`$, $`b=n-3r`$ for sufficiently large $`n`$, and in the linked formulas take

```math
r_0=16\left\lfloor\frac{n^\gamma}{16\cdot768\cdot64h^4}\right\rfloor,
\quad m=h r_0,\quad k=\left\lfloor\frac{b}{(h+4)r_0}\right\rfloor,
\quad B=768mh^2\le \frac{n^\gamma}{64h}.
```

Here $`r_0`$ is the code length in the source. In particular $`r_0/\log n\to\infty`$, $`k\to\infty`$, $`km/n\to1`$, and $`\log m/\log n\to\gamma`$. The common maximum is $`C=3(128m^3(k+2)+2m^2+1-m)`$. Each ordered row supplies an order on $`m`$ labels. A changed prefix loses at least six in the second score while winning in the first. The source proves all of these properties including the coefficient bound. Thus

```math
\log_2 N=\binom{k}{2}m\log_2(m!)
=(\gamma/2-o(1))D\log_2 D.                                  \qquad (2)
```

For a simpler independent source at larger radius, split $`b=t+m`$ about equally. Use $`t`$ selector bits of count $`u`$ and $`m`$ payload bits of count $`a`$. Take arbitrary permutations $`\rho_{ij}`$ of $`1,\ldots,m`$ in each row. Put $`P=m^2+1`$ and use

```math
3\left[a^2-\sum_{ij}(2\rho_{ij}-1)y_i x_j+P(2u-u^2)\right].
```

The odd ranks of any $`a`$ labels sum to at least $`a^2`$, with equality exactly at a prefix. With one selector the maximum is $`3P`$, reached on those prefixes. With any other selector count the value is at most $`3m^2`$. A changed prefix again loses at least six. This gives $`B=6P`$, $`\log_2 N=t\log_2(m!)=(1/4-o(1))D\log_2 D`$ and a sufficient radius $`O(n^3\log n)`$ below. This variant uses the earlier single split only.

## Putting the centers on the wall

The following conversion works for any $`1\le r`$ with $`3r\lt n`$ and $`b=n-3r`$. Write $`H=C+1`$, $`\Lambda=r\lceil(nB+1)/r\rceil`$. Thus $`nB\lt\Lambda\le 2nB`$. Keep the data coordinates in their original orientation. A one-bit change alters $`v`$ by at most $`nB`$, including all incident coefficients.

A switch consists of $`r`$ logical bits $`y`$ of count $`j`$. Each can be an original bit or its complement, with orientation fixed for all prices. For a prescribed data word $`a`$ define

```math
T_a(y,z)=\sum_{\ell=1}^r c_\ell y_\ell-j(r-j)
          -(\Lambda/r)j\,d_H(z,a),                               \qquad (3)
```

where $`d_H`$ is Hamming distance. Distribute $`H-v(a)`$ across the $`c_\ell`$ as equally as possible in integers, in a fixed order. With the switch off the term is zero. At all ones, $`v(z)+T_a(y,z)`$ has unique maximum $`H`$ at $`a`$ by the strict Lipschitz margin. A partial switch is strictly worse than some uniform setting. Indeed, with $`l`$ entries rounded up, the excess of their contribution over the interpolated payment is at most $`\min(j,l)-jl/r\le j(r-j)/r`$. The penalty $`j(r-j)`$ beats this strictly whenever $`0\lt j\lt r`$. Any further term affine in $`j`$ preserves this argument.

* **At least $`2r`$ unequal positions.** Use $`2r`$ of them for switches $`y,y'`$ oriented so the two words have settings $`(1,0)`$ and $`(0,1)`$, with each digit denoting a whole uniform switch. Use all remaining bits as $`z`$, padding $`v`$ with free coordinates. Denote the two remaining words by $`a,c`$. With $`j'`$ the count of $`y'`$ take

```math
v(z)+T_a(y,z)+T_c(y',z)-Kjj',\qquad
K=\left\lceil(2n^2B+2)/r^2\right\rceil.                        \qquad (4)
```

At $`(0,0)`$ the best score is $`C`$. Each single active switch selects exactly its prescribed word at $`H`$. At $`(1,1)`$ the extra payment after the first switch is at most $`H-v(c)-Kr^2\lt0`$, using $`|v|\le n^2B`$. Partial settings cannot maximize by (3).

* **Fewer than $`2r`$ unequal positions.** Orient all unequal positions into a vector $`u`$ that is all zero on the first word and all one on the second. Choose $`r`$ common positions as a switch $`y`$ oriented to be all one on both words. The remaining common positions $`z`$ number at least $`b`$, and their prescribed word is the same $`a`$. Pad $`v`$ as needed. Use

```math
v(z)+T_a(y,z)-\sum_{i=1}^{|u|-1}(u_i-u_{i+1})^2,                \qquad (5)
```

where $`|u|`$ here denotes the length. The last term is zero precisely for the two uniform choices, including when the length is one. The switch must be on and $`z=a`$ for a maximum. The off mode still realizes every base word at its score by choosing uniform $`u`$.

All squared bits are replaced by the corresponding bits. Expand complements and **drop the constant** $`c_v`$ to obtain the actual integral center $`w_v`$. Its support is $`H-c_v`$, attained precisely at the desired pair. The all-off mode, with a uniform $`u`$ where needed, evaluates to $`v(z)-c_v`$ at every center. This is the same embedding of base words across the family. Evaluate $`2w_v-w_{v'}`$ at the embedded witness for $`2v-v'`$. This proves

```math
f(w_{v'})+f(2w_v-w_{v'})-2f(w_v)
\ge (H-c_{v'})+(C+6-2c_v+c_{v'})-2(H-c_v)=5.                   \qquad (6)
```

In particular the actual centers are distinct. Rounding in (3) need not commute with reflection. The argument uses a witness in the off mode and takes the reflection in actual price space.

## Price accounting and conclusion

Before complementing switches the singleton magnitude there is at most $`(2n^2B+1)/r+1+r+n\Lambda/r\le 6n^2B/r`$ for $`n\ge4`$. Intra-switch pairs have magnitude two. Cross-switch pairs have magnitude at most $`5n^2B/r^2`$. Data-switch pairs cost at most $`2nB/r`$. Complementing switch bits changes a switch singleton in magnitude by at most an additional $`2r+5n^2B/r`$ from other switch bits, since the data are uncomplemented. Data singletons now cost at most $`B+2\Lambda`$. Oriented path penalties have coefficients of magnitude at most two per incident edge. Hence every actual center has norm at most $`16n^2B/r`$, and **every probe** has norm at most

```math
48n^2 B/r\le n^{1+\gamma}                                  \qquad (7)
```

with the choices in (2). The center and reflection coordinates have $`O(\log n)`$ bits. No arithmetic inside the graph has been restricted.

Use [the finite record lemma](records.md#what-the-grid-supplies) in dimension $`D`$ with (6). The cost $`\log_2 L=O(D\log\log(4n))`$ is lower order in (2). Now [the two entropy bounds](records.md#mean) applied to the actual signs give (1) and the near-total assertion. The distribution is uniform on the centers. The wall, all centers and all ordered reflections are independent of the proposed implementation. Each output edge has its own test. There is no addition of costs across edges.

## Location and biases

The analogue of the [local result](../merged-fan/reversals.md) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa` can also use its **particular** direction $`w_0`$ at a larger polynomial radius. Use [its recoding and penalty](../merged-fan/edge.md#an-exposed-join-at-any-two-words) and $`n-2`$ data bits, keeping the same family with padding. Pull back the price for

```math
-M\Delta+v(z)+s(H-v(a))+t(H-v(c)),\qquad
\Delta=st+s\,d_H(z,a)+t\,d_H(z,c)
```

with one integer $`M\gt6n^2 B`$ for every center. The unpenalized terms have coefficient sum in absolute value at most $`6n^2 B`$. Thus only $`\Delta=0`$ can win, leaving precisely the same two modes of interest, the endpoint pair at $`H`$ and the off mode at most $`C`$. Equation (6) holds as before. Each recoded singleton or pair expands in the original display with absolute coefficient sum at most eleven, by the XOR and complement formulas in the linked proof. The penalty has coefficient sum at most $`4n+1`$. Hence all probes fit in radius $`11((4n+1)M+18n^2 B)`$. At each center $`w`$,

```math
\|w/M-w_0\|_\infty\le 66n^2B/M,
```

where $`w_0`$ is the pulled-back price of $`-\Delta`$. Taking $`M\ge 66n^{2+c}B`$ for fixed $`c\gt0`$ gives normalized distance at most $`n^{-c}`$ at polynomial cost. Apply the record argument anew on the unscaled integer prices. This says nothing about signs evaluated at $`w/M`$, ties at $`w_0`$ or arbitrarily small absolute neighborhoods on a fixed grid.

A radius cutoff also prevents passing to the homogeneous graph by taking a ray to infinity. For a single optional matching edge the graph $`\max(0,u)+\max(0,u-R)`$ is exact for $`|u|\le R`$ but dropping the second bias doubles the support. The strict signs can fail to transfer even for **globally** bounded error. The one-gate graph $`\max(0,u-1)`$ has error at most one everywhere, yet its homogeneous comparison is strict at $`u=1`$ while the actual one ties. In particular no scale argument justifies counting strict signs in the given biased graph at the prescribed prices.
