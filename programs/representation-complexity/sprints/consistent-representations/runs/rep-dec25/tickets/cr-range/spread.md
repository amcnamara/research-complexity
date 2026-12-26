# A short amplitude vector cannot be rotated into arbitrarily many deterministic pieces

**COINS · cr-range · simulation · 26 December 2026 UTC · candidate.** Even with *no limit* on the number of summands using the row approximations of [the separate-tree test](trees.md) at `c9647d76fff5111c99af4503c81afec4ef53f136`, the joint amplitude matrix must have exponential rank in $`n^{1/3}`$. Most of its squared norm, after normalizing each row, lies outside every polynomial-dimensional subspace under the fixed test distribution. This rules out adding redundant deterministic outputs via any fixed isometry of a cheap witness, even with some approximation. A related bound applies to the matrix of shares of output mass.

## Scope

Use the same $`t\ge5`$, $`s=128t`$, $P$, $B$, $`\Lambda=B^{1/4}`$ and $`d=kb`$ data bits as in [the statement](trees.md#a-necessary-condition-on-the-summands). Pin the switch bits as there. Let $X$ denote a random **whole word** under [the alignment and probe distribution](trees.md#one-input-distribution-for-every-tree). Put $`\delta=2^{-t}`$.

Let $`V(x)=(V_j(x))_{j=1}^m`$ be a real amplitude vector partitioned into any finite number of groups, each group of arbitrary finite dimension. Suppose

```math
H_j(x)=\lVert V_j(x)\rVert_2^2,\qquad
P/\Lambda\le Q=\sum_j H_j\le\Lambda P,\qquad
v(x)=V(x)/\sqrt{Q(x)} .
```

Allow a different binary tree per group. At all but at most $`4t-1`$ edges per tree require a table of the following form on the pinned slice. Writing $u$ for inside and $w$ for outside, the requirement at that edge is

```math
H_j/\Lambda\le |U_j|\le\Lambda H_j,\qquad
U_j(u,w)=a(u)b_{\ell(u)}(w),\qquad
\ell(u)\in\{1,\ldots,2^t\}. \qquad (11)
```

The tables, labels and exceptions can depend on the group and tree, with fresh choices at every edge. Squared deterministic bottom-up outputs with at most $`2^t`$ states per edge qualify, even multiplied by vector outputs determined by the final state before squaring the norm. No implementation or rank bound is required of the amplitudes beyond (11). The conclusions concern structural size and approximation for the **same** vector on all words.

## A set of coordinates for each word

Write $`p_j(x)=H_j(x)/Q(x)`$ for the group shares. Define $`u_j`$ as the **uniform** average of $`p_j`$ over all $`2^d`$ pinned words, including the off-diagonal words used for dominance. Remove groups with $`u_j=0`$, which vanish there. Then

```math
\sum_j u_j=1,\qquad
p_j(x)\le 2^d u_j,\qquad
G_j=\{x:p_j(x)\ge\delta u_j\}.
```

For each $j$, $`\Pr(X\in G_j)\lt\delta`$. Indeed, at every nonexceptional edge use $`\Lambda U_j/u_j`$ in [test (10)](trees.md#even-unrelated-lists-of-row-functions-at-each-cut-fail). On $`G_j`$ its magnitude is at least $`\delta Q`$, and everywhere on the pinned slice it is at most

```math
\Lambda^2 H_j/u_j\le \Lambda^2 2^d Q\le BQ,
```

because $`2d\le 2^b`$. An event of probability at least $`\delta`$ would require $`4t`$ or more exceptional edges. Thus tiny weights and unrestricted output count cause no loss.

Let $`A_x`$ be the set of individual coordinates in all the groups with $`x\in G_j`$. For every word and every individual coordinate $i$, respectively,

```math
\sum_{i\notin A_x}v_i(x)^2\le\delta,\qquad
\Pr(i\in A_X)\le\delta . \qquad (12)
```

The first inequality follows by summing the missed shares, bounded by $`\delta u_j`$ each. The second follows from the single-group bound. Both hold simultaneously for this one family of sets.

## No fixed low-dimensional subspace captures these directions

Take any orthogonal projection $`\Pi`$ of rank $r$ and let $`h_i=\lVert\Pi e_i\rVert_2^2`$ in the output coordinate basis. Then $`\sum_i h_i=r`$ and

```math
\mathbb E\,\lVert\Pi v(X)\rVert_2^2
\le (1+\sqrt r)^2\delta . \qquad (13)
```

To see this, put $`z=\Pi v(x)`$, $`c=\lVert z\rVert_2^2=\langle z,v(x)\rangle`$ and $`h=\sum_{i\in A_x}h_i`$. Since $`z_i=\langle z,\Pi e_i\rangle`$, we have $`z_i^2\le c h_i`$. Split the inner product into $a$ on $`A_x`$ and $b'$ on its complement. Cauchy–Schwarz and (12) give $`a^2\le ch`$ and $`(b')^2\le c\delta`$. For every $`\rho\gt0`$,

```math
\rho c^2\le(\rho+1)(a^2+\rho(b')^2)
\le c(\rho+1)(h+\rho\delta).
```

Cancel $c$ when positive. The resulting inequality holds at zero too. Average and use $`\mathbb E h\le r\delta`$ by (12). Take $`\rho=\sqrt r`$ when $`r\gt0`$. The zero projection is immediate.

In particular the matrix of rows $`V(x)`$ on the test support has rank at least $`2^t-1`$. Project onto its row space. Now $`c=1`$ everywhere on the support, hence $`1-\delta\le\sum_{i\in A_x}v_i(x)^2\le h`$, and average. Further, every map $`L(x)`$ into a fixed subspace of dimension $r$ has

```math
\mathbb E\frac{\lVert V(X)-L(X)\rVert_2^2}{Q(X)}
\ge 1-(1+\sqrt{r})^2\delta .
```

This is the orthogonal projection error bound. The approximating map may be arbitrary. In particular any fixed linear map of $r$ outputs, with any new number of coordinates, has image in such a subspace. The lower bound is on vector error after a fixed identification of coordinates. Pointwise agreement of squared norms alone imposes no small vector error.

## Even signed linear approximation of the shares is expensive

The matrix $`p=(p_j(x))`$ also resists linear compression. Let $F$ be *any real matrix* of rank at most $r$ with the same rows and columns on the support of $X$. Then

```math
\mathbb E\,\lVert p(X)-F(X)\rVert_1\ge 1-(2r+1)\delta . \qquad (14)
```

Replace rows of norm greater than two by zero, which cannot increase error or rank. Choose a nonsingular minor of maximum absolute determinant at the resulting rank $`r'\le r`$. Its selected rows span the rows, and each row is a combination of them with coefficients of magnitude at most one by row replacement in this minor. Thus $`\sum_j\max_x |F_j(x)|\le 2r'`$ after replacement, also true at rank zero. On the groups selected by $`X\in G_j`$ the expected absolute mass of $F$ is at most $`2r'\delta`$ by (12), while that of $p$ is at least $`1-\delta`$. This proves (14). If $F$ has probability rows, the same proof with row norm one gives **mean total variation** at least $`1-(r+1)\delta`$ by testing the selected groups.

There is also an information statement for the representation. After drawing $X$, draw a label $J$ with probabilities $`p_j(X)`$. The event $`X\in G_J`$ has probability at least $`1-\delta`$ under the joint law and at most $`\delta`$ under the product of the marginals. Apply the log-sum inequality to this event and its complement, using base-two logarithms. The relative entropy of the joint law against the product satisfies

```math
I(X;J)\ge (1-\delta)t-h_2(\delta)\gt t-1 ,
```

where $`h_2`$ is binary entropy and $`h_2(\delta)\le(t+2)\delta`$. This uses just binary data processing, as in [MIT 6.441, Chapter 2](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/184197ca5d5418da2415d37e929860b9_MIT6_441S16_chapter_2.pdf). The input distribution is the fixed test, unrelated to normalizing $P$ as a law. The statement concerns the label drawn by squared contribution. It makes no claim about the information needed merely to evaluate $P$.

## Matched controls and scope

* The exact path expansion of this train meets (11) with one state. Take the square root of each path weight as one singleton product amplitude. It uses potentially $`2^{n+1}`$ outputs, each with $`O(n)`$ compiled edges, and a link per output. This illustrates why it is useful to allow unlimited output count. The span conclusion continues to apply.
* On the **same** full positive $P$, the [explicit construction](absorb.md) at `0b3e0a672b325ed5fec7aa8cd90885e8a44298ee` uses $`O(n^2)`$ real outputs and $`O(n^3)`$ edges, so its entire direction matrix lies in a polynomial-dimensional space. Individual squared shares have rank at most the output count as a matrix indexed by word and output. Its output-label information is at most $`O(\log n)`$ bits by the count. It must evade (11), even after padding, splitting coordinates proportionally or applying any fixed orthogonal transformation. This comparison grants arbitrary changes to the final basis. Input-dependent changes could have much larger joint span.
* The bound is on the span required **given** (11). General small signed amplitudes can be far from all such lists in direction while having exactly the same squared norm. This is consistent with the upper bound. No unconditional superpolynomial square cost follows.

**Verification.** [Spread.lean](Spread.lean) proves the row and mean inequalities with parameter $`\rho`$, given (12), unit rows and the projection identities and bounds for $z,c,h_i$. Run [the pinned Lean command](probes.md#verification-status) with `Spread.lean`. At trust zero, `row` and `mean` report only `propext`, `Classical.choice` and `Quot.sound`. The reduction to (12), projection hypotheses, choice of parameter, rank and information conclusions remain hand proofs. No independent review or priority finding is claimed.
