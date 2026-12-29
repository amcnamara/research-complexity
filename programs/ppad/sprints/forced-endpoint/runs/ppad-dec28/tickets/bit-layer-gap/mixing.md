# Positive means with no accepting input

One can make **all three** averages positive on every sufficiently interior layer of every large coordinate restriction, using the same two low-cost signed polynomials for every placement. The construction below rejects everywhere, including the layers where parity would require acceptance. It tests exactly what can be inferred from the rejecting layers alone. [A complementary construction](moments.md) keeps parity and relaxes cost.

## Statement

Keep the [sparse domain and observations](tradeoff.md#from-observations-to-a-fixed-cube). A restricted layer consists of

```math
 X=B\cup Y,\qquad Y\subseteq R,\qquad |Y|=k,
 \qquad B\cap R=\varnothing,\qquad |B|+r\le n,\quad r=|R|.
```

Take uniform $Y$ on this layer. In particular $B$ includes all fixed ones. The free set $R$ can lie anywhere among the $`4^n`$ addresses. Let $`\log_2^2 n\le j\le\sqrt n`$ be an integer, and put

```math
 s=\lceil 128 n\ln n/j\rceil.
```

For all sufficiently large $n$ there are two odd integer scores $f,g$ with the following properties.

* On **every** allowed $X$, at least one score is strictly negative.
* **Simultaneously** for all $`B,R,k`$ with $`\min(k,r-k)\ge s`$, the means of $f,g,fg$ are strictly positive. Thus each of the patterns $`(+,-),(-,+),(-,-)`$ appears on the layer. Each pattern carries over half the absolute weight of its respective score $f,g,fg$.
* Each score uses at most $`O((1+\binom nj)^8)`$ active signed units. Each unit is a signed positive monomial using at most $`8j`$ marked addresses. The same bound holds for actual full faces up to constants. A fixed valid triangle can always be supplied on each board. The print is polynomial in $n$, with nonuniform advice of polynomial length shared across all placements.

For $`j=\lceil\log_2^2 n\rceil`$ the cost is $`2^{O(\log^3 n)}`$. For $`j=\lfloor\sqrt n/\log_2 n\rfloor`$ it is $`2^{O(\sqrt n)}`$, while $`s=O(\sqrt n\log^2 n)`$. Both are polynomial budgets at outer length $m$ when $`n=O(\log^2 m)`$, with polynomial padding to meet any fixed positive power cap. Thus for every linear-dimensional restriction only $o(n)$ boundary layers are left out. The constants in the sufficient size condition are large.

## The two polynomials

Form a list $`\mathcal V(X)`$ consisting of a special symbol and all marked $j$-subsets. Write $`V=1+\binom{|X|}j`$ for its length. Attach a fixed sign to each **ordered** pair of possible symbols and each of two tags. Use the same sign table for every $X$. Let $S$ be the sum of the $`2V^2`$ signs with both symbols in $`\mathcal V(X)`$. Put

```math
 \begin{aligned}
 P_\pm&=8S^2V^2-S^4-2V^4\ \pm16SV^3,\\[0pt]
 f&=2P_++1,\qquad g=2P_-+1 .
 \end{aligned}                                               \qquad (1)
```

Set $`Z=S/V`$ and $`A(z)=8z^2-z^4-2`$. The two quotients $`P_\pm/V^4`$ are $`A(Z)\pm16Z`$. For $`|z|\le2`$ we have $`8z^2\le16|z|`$. Otherwise $`8z^2-z^4=16-(z^2-4)^2\le16`$. Hence the smaller quotient is at most $-2$ everywhere.

For a centered normal variable of variance two, the first four even moments are $2,12,120,1680$ and the odd moments vanish. Using just these numbers gives

```math
 \mathbb E A=2,\qquad \mathbb E(A^2-256Z^2)=4.                 \qquad (2)
```

Thus each normalized first mean tends to two and the mixed mean to four for any sequence of laws matching these eight moments up to $o(1)$. The odd offsets in (1) preserve positivity. We prove this approximation uniformly below by direct counting. In particular the same three normalized limiting values arise from **constant** quotients $2,2$ in the accepting quadrant.

## A single sign table works for all placements

Initially choose all signs independently and uniformly. For any layer, $V$ is constant and $`T_d`$ denotes the layer mean of $`Z^d`$ for $`1\le d\le8`$. Regard it as a degree at most $d$ polynomial in the random signs.

**Expectation.** At each $X$ the signs are distinct random coordinates. Odd sign moments vanish. For $`d=2h`$, writing $`u=2V^2`$, the expectation before dividing by $`V^{2h}`$ is between

```math
 (2h-1)!!\,u(u-1)\cdots(u-h+1)
 \quad\text{and}\quad (2h-1)!!\,u^h .
```

The lower count pairs equal factors assigning distinct coordinates to the pairs. The upper count allows collisions between pairs. A surviving term has all multiplicities even and admits at least one pairing. Thus $`\mathbb E T_d`$ agrees with (2)'s moment data up to $`O(V^{-2})`$.

**Variance.** Take independent layer inputs $X,X'$ and write $`V'=1+\binom{|X\cap X'|}j`$ for the number of shared symbols. In the covariance of their powers of order $d$ only pairings with a cross pair need be counted. Indeed terms with both multiplicity vectors separately even cancel after subtracting the product of expectations. A surviving term has an odd multiplicity somewhere on the first side paired across to the other. For each pairing, a designated cross pair has at most $`2(V')^2`$ choices and every other pair at most $`2V^2`$. This gives

```math
 \mathrm{Var}(T_d)\le (2d-1)!!\,2^d\,
      \mathbb E_{X,X'} (V'/V)^2.                              \qquad (3)
```

Conditional on $X$, set $`a=|X|`$. For a uniform $j$-subset of $X$ having $\ell$ elements in $R$, the chance all of them belong to $X'$ is at most $`(k/r)^\ell`$. To average this power, draw the $j$ elements in order without replacement. For each draw the factor is $`k/r+(1-k/r)[\text{draw in } B]`$. Expand. The probability $h$ designated draws all lie in $B$ is at most $`(|B|/a)^h`$. Consequently

```math
 \begin{aligned}
 \mathbb E(V'/V)^2
 &\le \mathbb E(V'/V)
 \le 1/V + (1-k(r-k)/(ar))^j\\[0pt]
 &\le 1/V + \exp(-js/(2n))\le 2 n^{-64}.
 \end{aligned}
```

Here $`k(r-k)/r\ge s/2`$. Also $`a\ge s`$, and $`\binom aj\ge(a/j)^j\ge(128\ln n)^j`$ since $`j^2\le n`$. This is where allowing a large arbitrary set of fixed ones affects the calculation.

**Uniformity over layers.** For even $p=2n^2$ use the sign-cube moment inequality

```math
 \|T_d-\mathbb E T_d\|_p
 \le (p-1)^{d/2}\sqrt{\mathrm{Var}(T_d)}
 = O(n^{-24}).
```

This is [O'Donnell, Theorem 9.21](https://arxiv.org/pdf/2105.10386#page=262). For the even exponents here a short derivation suffices. In the two-point inequality $`\mathbb E_\xi (a+\xi b)^p\le(a^2+(p-1)b^2)^{p/2}`$, compare coefficients using $`\binom p{2h}/\binom{p/2}h=\prod_{i=0}^{h-1}(p-2i-1)/(2i+1)`$. Split off the last sign of a multilinear polynomial as $`a+\xi b`$. Taking the $`L_{p/2}`$ triangle inequality after the two-point bound gives $`\|a+\xi b\|_p^2\le\|a\|_p^2+(p-1)\|b\|_p^2`$. Induct in the number of signs using the degree drop for $b$ and the exact squared-norm identity at two.

The probability of deviation larger than $`n^{-10}`$ is at most $`(O(n^{-14}))^{2n^2}`$. There are at most $`(n+1)^2(2M)^n`$ layers, by encoding a list of at most $n$ addresses, their roles and $k$. Union bound over all of them and all eight moments. A single successful table proves (2) to vanishing error simultaneously everywhere claimed.

## Advice, active terms and geometry

Only $`8p`$-wise independent signs are needed. Indeed the expectation of the centered polynomial raised to $p$ uses at most $`8p`$ distinct sign variables in any term. Give a tagged pair a unique padded binary name of length $`b=O(nj)`$. Use a field of size $`2^b`$ with a fixed polynomial basis. Choose $`8p`$ independent uniform field coefficients of a polynomial of degree below $`8p`$. Evaluate at the pair name and use one fixed coordinate as the sign bit. At any $`8p`$ or fewer distinct points the evaluations are independent and uniform by interpolation. A basis modulus and a successful coefficient list take $`O(n^3j)`$ bits. They can be fixed, for example, by taking the first valid basis description and first list meeting the rational moment inequalities above. This specifies an existence construction with polynomial-length advice. Efficient uniform selection of that advice is not asserted.

For a signed unit of $S$ test its ordered pair by sorted lists, tags, unique padding and membership. Evaluate its sign by polynomially many Boolean gates, using schoolbook field operations on $b$ bits. A unit of $V$ uses just one symbol. Indices for products retain ordered choices of these units, including repetitions. The signs multiply and all required marks must be present. A unit of either $`P_\pm`$ uses at most $`8j`$ membership tests and at most polynomially many bits to name the choices. Absolute constants give independent copy numbers. Its active count before cancellation is at most

```math
 32V^6+16V^8+2V^4+32V^5\le82 V^8.
```

Use the [parent separated pairs](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#to-a-board) with three right-signed pairs per active word and **two positive** bias pairs. Retain the fixed left exterior face. On a circuit with $w$ address bits reserve slots for all three copies and the two extra pairs at consecutive indices, with the usual unused gap between heights. Side $`36\cdot2^w`$ leaves room and $t=2,R=0$ in the geometric notation. Right charge is $`d=3P_\pm+2`$. Both $d$ and $1-d$ are nonzero. Only the two bottom boxes are occupied, which gives agreement and coverage. The normalized score $2d-1$ is exactly $3f$ or $3g$ and the total number of faces is at most $`492V^8+5`$. Any full face may be supplied, including the same fixed exterior face, since the score ignores that extra data. The two prints and all their gate and address widths are polynomial in $n$. Preparation uses the fixed advice, and decoding is just AND. This is a cheap geometric realization of the **rejecting-layer test only**.
