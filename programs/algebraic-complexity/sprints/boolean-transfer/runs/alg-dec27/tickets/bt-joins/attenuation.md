# Paying a constant fraction of the matching shift still costs cubic width

Use the [odd graphs and columns](transport.md) and fix $`0\lt\alpha\le1`$. Replace the average of $P_t$ by $\alpha$ times that average and ask for $`J_{\alpha t}`$. For any column-independent laws $`\mu_X`$ the remainder must now be

```math
R_\alpha(X,U)=c_U(X)-\alpha\mathbb E_{\mu_X}c_U(M).
```

For **every fixed positive multiplier** the best possible nonnegative rank of this remainder is $`\Theta_\alpha(n^3)`$ among all laws making it nonnegative. This is uniform in the original positive shift. For the upper bound take the shortcut law and write $`R_\alpha=\alpha R+(1-\alpha)c_U(X)`$. The last term uses the same $N$ edge features already budgeted in [the shortcut count](transport.md#shortcuts-give-the-upper-bound).

For the lower bound, zeros are insufficient. The shortcut law gives a strictly positive remainder when $`\alpha\lt1`$. We use a local test on **values**. Its two ingredients are a bound on how many placements one nonnegative factor can serve, and a way to limit arbitrary matching laws using additional odd cuts.

## A counting lemma for nonnegative factors

Consider a matrix $`0\le A\le1`$ with columns the uniform bit cube on $m$ coordinates. Let $d$ be three or four. Use rows indexed by a center and $d-1$ other distinct coordinates, unordered except for the center. For each row $r$ let $`L_r`$ be a function of those $d$ bits bounded by one in absolute value. Suppose

* fixing **any at most two** of the $d$ bits and averaging the rest uniformly gives $`\mathbb E L_r\le0`$ under that restriction, and
* $`\mathbb E[L_r A(r,\cdot)]\ge\delta\gt0`$ for every row, with the expectation on the original uniform cube.

Then for $`m\ge2d`$,

```math
\mathrm{rank}_+(A)\ge c_d\,\delta^7 m^3 \qquad (1)
```

for an absolute positive constant depending only on $d$. The row functions of the factorization may be completely unrelated to the locations of the $d$ bits.

**Localizing the large coefficients.** We use the bounded-degree form of Chang's lemma from [Chan, Lee, Raghavendra and Steurer, v3, Lemma 3.3](https://arxiv.org/pdf/1309.0563v3#page=14). Here is a short proof for the needed normalization. Given $`0\le g\le1`$ with mean $`p\gt0`$, write $Q$ for the law with density $g/p$ relative to uniform. Put $`\chi_T(z)=(-1)^{\sum_{j\in T}z_j}`$. For any $`\varepsilon\gt0`$ there is a set $S$ of at most $`2d\varepsilon^{-2}\log(1/p)`$ coordinates such that

```math
\big|\mathbb E_Q\chi_T\big|\le\varepsilon
\quad \text{whenever } |T|\le d,\quad T\not\subseteq S.
```

Start with the empty set. If a violating character exists, add its coordinates to $S$ and sign the character to have positive mean under $Q$. Each new signed character uses a fresh bit, so under uniform input it is a fair sign independent of the preceding characters. For their sum $Z$ after $l$ steps, Jensen's inequality, the density bound and independence give

```math
e^{l\varepsilon^2}\le e^{\varepsilon\mathbb E_Q Z}
\le \mathbb E_Q e^{\varepsilon Z}
\le p^{-1}(\cosh\varepsilon)^l
\le p^{-1}e^{l\varepsilon^2/2}.
```

The last inequality follows by comparing power series. This bounds $l$ and proves the assertion, including densities that vanish.

Take $`\varepsilon=\delta/2^{d+1}`$. Retain the marginal of $Q$ on $S$ and redraw all other bits independently and uniformly, obtaining $Q'$. The expansion of $`L_r`$ in the orthogonal sign characters has at most $2^d$ coefficients of magnitude at most one. Each character supported on $S$ has unchanged expectation, and each remaining one goes from magnitude at most $\varepsilon$ to zero. Hence

```math
\mathbb E_Q L_r\gt\delta/2
\quad\Longrightarrow\quad
\mathbb E_{Q'}L_r\gt0
\quad\Longrightarrow\quad
|r\cap S|\ge3 .
```

Here $r$ inside the intersection denotes its set of positions. The last step uses the first hypothesis, conditioning on the retained bits.

**Summing over terms.** Write a nonnegative factorization as $`A(r,z)=\sum_i a_{ri}g_i(z)`$. Drop zero terms and normalize each $`\max_z g_i(z)=1`$, which gives $`0\le a_{ri}\le1`$. Write $`p_i=\mathbb E g_i`$. For each row the terms with $`\mathbb E[L_r g_i]\le\delta p_i/2`$ contribute at most $`\delta/2`$ in total to the test since $`\sum_i a_{ri}p_i\le1`$. Thus the other terms must supply at least $`\delta/2`$ per row.

One fixed term can supply this latter contribution on at most $`O_d(m^{d-3}|S_i|^3)`$ rows, by choosing three of their positions from its set $`S_i`$. Its contribution on each is at most $`p_i`$. The combined contribution of this term on these rows is therefore at most

```math
O_d\big(m^{d-3}\delta^{-6}p_i\log^3(1/p_i)\big)
=O_d\big(m^{d-3}\delta^{-6}\big).
```

There are $`m\binom{m-1}{d-1}=\Theta_d(m^d)`$ rows. This proves (1). Keeping the factor $`p_i`$ in this count prevents a logarithmic loss.

## Forcing most stars to pair internally

Take an **even** integer $`H=2\lceil6/\alpha\rceil`$. Reserve a special pair of vertices $s,t'$ and divide the remaining vertices into $`m=\lfloor(n-2)/H\rfloor`$ groups of size $H$, with an even remainder paired off. Use rows indexed by a center group and three other groups. For each index from one to $H$, join the corresponding center vertex to the three corresponding leaf vertices. This gives $H$ disjoint three-leaf stars. Pair the vertices of each unused group internally, and include the special and remainder pairs. This is an odd-degree graph $X$, in fact a forest.

Fix **any** admissible law for this row. Let $B(M)$ count matching edges between different connected components of $X$. In a first test include just $s$ of the special pair and independently include or exclude each other whole component with probability one half. This always produces an odd shore since every component is even. Exactly one edge of $X$ crosses. Each edge counted by $B(M)$ crosses with probability one half, including edges incident to the special pair. Admissibility, averaged over these tests with the **same law**, gives

```math
\mathbb E B(M)\le 2/\alpha. \qquad (2)
```

Call a star broken when its vertices are not paired internally. Each broken star has at least two ends of edges counted by $B(M)$ by even cardinality. Hence at most $B(M)$ stars are broken.

## A common cube of columns

Now use one column for each assignment of the $m$ group bits. Include all vertices in groups labeled one, include $s$ and exclude the remainder and $t'$. Every column is odd. These columns are independent of the chosen row. Let $k$ count leaf groups opposite the center. Then $`c_U(X)=1+kH`$.

When $k=1$ or $k=3$, every star splits one against three. Every intact star contributes one crossing to $M$. Even a broken star contributes at most one *internal* crossing. The other internally paired components contribute at most one crossing in total, from the special pair. Consequently, pointwise in $M$,

```math
H-B(M)\le c_U(M)\le H+1+B(M).
```

Put $`r_j=\mathbb E[R_\alpha(X,U)\mid k=j]`$ under the uniform group bits. By (2),

```math
\begin{aligned}
r_3&\ge 1+3H-\alpha(H+1)-2,\\[0pt]
r_1&\le 1+H-\alpha H+2,\\[0pt]
r_3-3r_1&\ge 2\alpha H-10-\alpha\ge\alpha H .
\end{aligned}
```

The locality test is $`L=[k=3]-[k=1]`$. Given values of at most two positions it has nonpositive uniform mean. Indeed fixing a center and an opposite leaf gives one completion of each sign, as does fixing two equal leaves. Fixing a center and a matching leaf or two unequal leaves rules out the positive sign. Smaller restrictions follow by averaging.

The normalized matrix $`A=R_\alpha/(3H+1)`$ lies in the unit interval. Since $k=3$ has probability $1/8$ and $k=1$ has probability $3/8$,

```math
\mathbb E[LA]=\frac{r_3-3r_1}{8(3H+1)}\ge\frac{\alpha}{32}.
```

Apply (1) at $d=4$. This gives $`\Omega(\alpha^7 m^3)`$ for $`m\ge8`$, and in particular $`\Omega(\alpha^{10}n^3)`$ once $n$ is at least a large enough constant times $`1/\alpha`$. The exponent on $\alpha$ is only a bound. For every fixed positive $\alpha$ the exponent on $n$ is sharp. The same proof covers paying for $J_t$ instead of $`J_{\alpha t}`$ with this attenuated product whenever the remainder remains nonnegative. Subtracting $`(1-\alpha)t`$ from the remainder only strengthens (2) and increases the tested difference.

## Metric comparison

There is a direct companion statement about triangle inequalities. Index rows by a center $a$ and two other vertices $b,c$. On ordinary cut columns use the relaxed triangle slacks

```math
d_{ab}+d_{ac}-\alpha d_{bc}.
```

Odd cuts suffice by keeping one additional vertex to adjust parity and using only triples outside it. For $k$ leaves opposite the center the three values at $k=0,1,2$ are $`0,1-\alpha,2`$. Take $`L=2[k=2]-1`$. After fixing any two bits at most half the completions have $k=2$. On the original cube the mean product with the slack divided by two is $`\alpha/4`$. Thus (1) at $d=3$ gives $`\Omega(\alpha^7 n^3)`$ nonnegative rank, with the trivial cubic upper bound from the rows.

In particular a polyhedral lift containing the odd cut vectors in its projection and imposing all these relaxed triangles has at least $`\Omega_\alpha(n^3)`$ inequalities for fixed positive $\alpha$. Choose one lift for each cut. Farkas expresses each valid relaxed slack as a nonnegative combination of the lift slacks and a nonnegative constant, modulo free equations. Hence a lift with $q$ inequalities would give at most $q+1$ terms. The ordinary metric cone and the metric polytope with perimeter inequalities both meet the hypotheses at $\alpha=1$ and have cubic descriptions. This corollary prices the triangle system against cuts. The star construction was needed separately to cover **all** row laws rather than a prescribed collection of shortcuts.
