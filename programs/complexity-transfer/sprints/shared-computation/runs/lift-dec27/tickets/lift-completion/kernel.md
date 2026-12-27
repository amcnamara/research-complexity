# A lower bound for finding a known disagreement

Fix a law $`\nu`$ on sign words of length $N$ with uniform projections on every set of at most $K$ positions. Let $E$ be its support. Independently sample a uniform word $X$ and a mask $J$ with any law independent of $X$. Write $`Y=X^J`$ for the partial word allowing both signs on $J$ and only the sign of $X$ elsewhere. Denote its law by $`\pi`$. Use $`y_i=0`$ as a numerical value on a star. Its two circuit inputs are both **one**. Otherwise $`y_i`$ is its sign.

Alice sees $`x\sim\nu`$ and Bob sees $`y\sim\pi`$. To certify a disagreement at the rail for sign $a$ they need $`x_i=a`$ and $`y_i=-a`$. A star never suffices. The protocols below are deterministic and exact on their stated Cartesian domains. The two input laws serve only to measure sets.

## Partition bound

Put $`d=\lfloor K/2\rfloor`$ and assume $`N\ge1`$. Write $`r_S=\Pr[J\cap S=\varnothing]`$. For weights $`w_S`$ in $`[-1,1]`$ with $`w_\varnothing=1`$ and $`w_S=0`$ above level $d$, put

```math
\Delta=\max_{i\notin S,\ |S|\le d}
 |w_S-w_{S\cup\{i\}}|\sqrt{r_{S\cup\{i\}}/2}.
\qquad (1)
```

Suppose $`A\times B`$ has a **partition** into $L$ rectangles each certifying one such rail. Write $`\alpha=\nu(A)`$ and $`\beta=\pi(B)`$. Then

```math
\sqrt{\alpha\beta}\le
\sqrt{(1-\alpha)(1-\beta)}+\Delta\sqrt L ,
\qquad
\sqrt\alpha\le \sqrt{1-\beta}+\Delta\sqrt L .
\qquad (2)
```

The second bound also holds with the roles of the two masses exchanged. In particular, if $A=E$ then $`\beta\le L\Delta^2`$.

For a permutation invariant mask write $`r_j`$ for the common survival probability on $j$ positions. If $`r_{d+1}\gt0`$ take

```math
\Lambda=\sum_{\ell=1}^{d+1} r_\ell^{-1/2},
\qquad
w_S=\frac{1}{\Lambda}\sum_{\ell=|S|+1}^{d+1}r_\ell^{-1/2}
\quad (|S|\le d).
```

Then $`\Delta^2=1/(2\Lambda^2)\le r_{d+1}/2`$. This minimizes (1) since the differences along any chain to level $d+1$ must sum to one. If $`r_{d+1}=0`$ use weight one through level $d$ for $`\Delta=0`$. At fixed count $h$ with uniform positions, and for independent stars of probability $p$, respectively,

```math
r_j=\frac{\binom{N-j}{h}}{\binom Nh}\le(1-h/N)^j,
\qquad
r_j=(1-p)^j .
\qquad (3)
```

The inequality follows by exposing the $j$ positions without replacement, including zero probability once survival is impossible.

## Proof

On the product law define the signed kernel

```math
T(x,y)=\sum_{|S|\le d}w_S x_S y_S ,
\qquad
x_S=\prod_{i\in S}x_i,\qquad y_S=\prod_{i\in S}y_i .
```

Its two conditional means are one. The row monomials are orthonormal since the symmetric difference of two indices has size at most $`2d\le K`$. On columns, different monomials are orthogonal by conditioning on the mask and averaging the independent signs. Their squared norms are $`r_S`$. Consequently, for the bilinear form $`T(f,g)=\mathbb E[f(x)T(x,y)g(y)]`$,

```math
|T(f,g)|\le\|f\|_{2,\nu}\|g\|_{2,\pi}.
```

Indeed expand in the two systems, omit zero norms, apply Cauchy–Schwarz to the coefficients in the normalized systems using $`|w_S|\sqrt{r_S}\le1`$, and use Bessel on each side.

Identify events with indicators. On a rectangle $`U\times V`$ certifying $(i,a)$ the two monomials indexed by $S$ and $`S\cup\{i\}`$ have opposite products. Pair them, keeping the unpaired terms at degree $d$ via the zero weights. This gives

```math
T(U,V)=\sum_{i\notin S,\ |S|\le d}
(w_S-w_{S\cup\{i\}})
\mathbb E_\nu[U x_S]\,
\mathbb E_\pi[V\,\mathbf1_{y_i=-a} y_S].
```

The restricted column functions in this sum are still orthogonal, now of squared norms $`r_{S\cup\{i\}}/2`$. This follows by conditioning first on the mask and the sign at $i$. Hence the same Bessel argument gives

```math
|T(U,V)|\le\Delta\sqrt{\nu(U)\pi(V)} .
\qquad (4)
```

Summing (4) and applying Cauchy–Schwarz over the partition gives $`|T(A,B)|\le\Delta\sqrt{L\alpha\beta}`$. Centering both indicators gives the lower bound $`\alpha\beta-\sqrt{\alpha(1-\alpha)\beta(1-\beta)}`$. Alternatively subtract $T(A,1-B)$ from $`\alpha`$ to get the lower bound $`\alpha-\sqrt{\alpha(1-\beta)}`$. Divide by $`\sqrt{\alpha\beta}`$ or $`\sqrt\alpha`$ when positive, using $`\beta\le1`$ in the second case. The zero cases are immediate. This proves (2).

## What a circuit must pay

Let $R$ be monotone binary AND/OR on the two rails per position, accepting singleton encodings of all $E$. Take $B$ to be all partial words rejected by $R$. A formula with $L$ leaves gives the required partition. At an OR Alice selects a true child, at an AND Bob selects a false child, breaking ties in a fixed order. A constant cannot end the transcript. Each transcript defines a rectangle because each choice uses only one input and the earlier choices. An input leaf certifies its rail.

Thus for a uniform mask of exactly $h$ stars we have

```math
\Pr_X[\exists J,\ |J|\le h,\ R(X^J)=1]
\ \ge\ \max_{|J|=h}\Pr_X[R(X^J)=1]
\ \ge\ \mathbb E_{|J|=h}\Pr_X[R(X^J)=1]
\ \ge\ 1-L\Delta^2 .
\qquad (5)
```

In particular **one fixed mask** achieves this lower bound. No conditioning loss is needed. The bound on the average rejection probability also bounds by $`L\Delta^2/u`$ the fraction of masks with rejection probability at least $`u\gt0`$. For any particular mask chosen in advance one can use (1) with that point mass, losing the exponential gain if $d+1$ positions survive.

For $`K=\lfloor\delta N\rfloor`$ and fixed $`\delta\gt0`$, a polynomial formula accepts almost all words after $`O(\log N)`$ erasures for an appropriate fixed mask. For $`h=\lfloor\eta N\rfloor`$ with fixed $`0\lt\eta\lt1`$, even **constant** average rejection probability requires exponentially many leaves. Indeed $`L\ge 2\beta\exp((d+1)h/N)`$ by (3). Unfolding a circuit of binary depth $D$ gives at most $`2^D`$ leaves, so the depth is linear regardless of reuse. This holds for affine supports and for arbitrary laws under the same projection hypothesis.

A physical gate reached several times need not correspond to one transcript. The $2N$ full rail rectangles already cover every disagreeing pair with overlaps. Applying (4) to that cover would integrate its multiplicity against a signed kernel. Nothing bounds that integral below by the integral over its union.

## Comparison

The partition argument is a directional instance of the signed spectral adversary method. See [Høyer, Lee and Špalek, Theorem 7 and Lemma 8](https://arxiv.org/pdf/quant-ph/0611054#page=10) for the signed rectangle argument and [Garg, Göös, Kamath and Sokolov, sections 2 and 8](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=3) for the distinction between trees and reusable covers.

The supervisor suggested the comparison with [Sheshadri, version 2, section 3, Theorem 8](https://arxiv.org/pdf/2608.07611v2#page=12). Its gate event for width $L$ DNFs uses $202L$-wise independent bits of marginal $q$ and comparison at density $q/64$. At a singleton the two rails of one position are complementary, violating pairwise independence. The lower density product experiment also permits neither sign. Here orthogonality is on **positions**, and the column norm pays for surviving all the positions in a monomial. Cancellation uses a single known opposite sign throughout a rectangle. The deduction gives no transfer for an arbitrary DNF difference gate by gate. The specific two input laws, weights and consequences above are derivations here. Priority is open.
