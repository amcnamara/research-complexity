# A signed tail test for one-sided amplitude filters

CHECK · `i20-check-linear` · 20 December 2026 · start `163a27ced`. I confirm the [RANK obstruction](i20-rank-linear.md) `d7e0061ee`. Prior exposure included the nonnegative lift, amplitude and learning reviews. Before reading I flagged cancellation under averaging, rare high-rank branches, degeneracies and unrestricted assignment of lost probability. I give a direct signed-coefficient bound and a minimum-over-completions calculation. I also checked the distinction from [signed repair](i20-rank-linear-repair.md) `535b25930`.

## Quantifiers and control

Fix $`C\ge1`$. Choose an integer $m$ with $`(m-1)/8\gt C+1`$ and then keep $`M=2^m`$ fixed as $n$ grows. Use $`N=2^n`$ binary sites and $`\varepsilon=p=1/N`$. One family for this $C$ works for **all** randomized positive contractions on a fixed side of the designated cut with mean trace at most $`2^{Cn}`$. They act directly on the entrywise square root of the true law. If $`\ell`$ is the mean lost mass and $Q$ dominates the mean measured success probabilities, then for some $`c_C\gt0`$ eventually

```math
\ell+\mathrm{TV}(P,Q)\ge p\exp(c_C n).
```

Here positive means Hermitian positive semidefinite. The choice of side can be either left or right, fixed throughout the randomization. In particular this covers every polynomial rank allowance for orthogonal projections by first choosing $C$ large enough for that polynomial in length, reciprocal accuracy and fit rank. The target family can depend on that choice.

The two active records are $`(x,s',b')`$ and $`(y,s,b)`$, each with $n$ uniform digits modulo $M$, $n$ independent uniform nonzero bit masks of length $m$, and $n$ independent fair signs. Use their uniform product as reference with zero padding. Write $`\sigma_i=(-1)^{s_i\cdot x_i}`$ for the bit sign, $E$ for all $`\sigma_i=b_i`$ and $`E'`$ for the event with sides reversed. Put

```math
a^2=1-\frac1{2n}\sum_i\cos(2\pi(x_i-y_i)/M),\qquad \psi=a(1+E+E'),\qquad Z=1+6p+2p^2.
```

Use the positive square root $a$. The target density is $`\psi^2/Z`$ and the control $F$ has density $`a^2`$. Given the digits the two indicators are independent with probability $p$ each, proving normalization. The target dominates $`F/Z`$, so its TV from $F$ is at most $`8p`$.

The fits use $F$ inside active data and $P$ after it. For intact opposite digits, a single term $`1-\cos(u-v)/2`$ is the average of $`1-\cos u\cos v`$ and $`1-\sin u\sin v`$, each the sum of two nonnegative products by expanding $`[(1-x)(1+y)+(1+x)(1-y)]/2`$. An internal digit cut can instead enumerate one partial digit, costing at most $M$ terms for one coordinate only. A cut through a mask introduces at most two rectangles according to whether its prefix is nonzero or the prefix is zero and suffix nonzero. Thus active ranks are at most $`2(4n+M)\le9n`$ eventually. Padding cuts have rank one. The sum $`A_{\rm fit}`$ of cut errors is $`O_C(np)`$ because at most $`2n(2m+1)`$ cuts use $F$.

A physical control chooses a uniform coordinate, draws the special digit pair with probabilities $`(1-\cos(u-v)/2)/M^2`$ and draws all other digits independently uniformly. This gives $F$ exactly. For each mask keep just a bit recording whether any one has appeared. When no one has appeared and $j$ bits remain including the next one, emit one with probability $`2^{j-1}/(2^j-1)`$. After a one, use fair bits. This samples uniformly by continuation counts. The current time identifies mask boundaries. Thus $`2nM^2`$ persistent classical states suffice, with the initial choice in the first transition. The TV error is at most $`A_{\rm fit}`$ since at least one cut uses $F$.

## What rejection forces

Analyze a left filter. Use inner products for the uniform reference on supported strings, equivalent to constant rescaling on either side. Let $R$ be the mean contraction compressed to the supported subspace. Its trace cannot increase. For $`d=\langle a,(I-R)a\rangle`$ one has

```math
d\le2Z\ell+2(2p+2p^2)\le 8(\ell+p)
```

eventually. Indeed on the **full** space use $`0\preceq I-H\preceq I-H^2`$ for a realized filter $H$, split $`a=\psi-a(E+E')`$ and use the quadratic triangle inequality. This accounts for possible measured outcomes outside the support.

Expand $a$ in cyclic characters of $`x-y`$. With coefficients $`c_j`$ and left characters $`\chi_j`$ ignoring local masks and signs, orthogonality over $y$ gives $`d=\sum_j|c_j|^2\langle\chi_j,(I-R)\chi_j\rangle`$. The constant coefficient $`a_0`$ is at least $`1/\sqrt2`$. Put $`k=\lfloor n/(256Mm)\rfloor`$. For a nonzero digit frequency supported on at most $k$ coordinates, use representatives from zero through $`M-1`$ and total degree $`l=\sum_i j_i\le n/(256m)`$. In the expansion of $`1-\sqrt{1-z}`$ all coefficients are nonnegative and the coefficient of degree $l$ is at least $`4^{-l}`$ by successive ratios. Substitute $`z=1-a^2`$ whose Fourier coefficients at the signed coordinate units are $`1/(4n)`$. Keeping just the positive steps with counts $`j_i`$ gives

```math
|c_j|\ge (16n)^{-l}l!/\prod_i j_i!\ge(l/(16enM))^l\ge 2^{-n/8}.
```

Wraparound only adds terms. The last step uses monotonicity of $`l\log_2(16enM/l)`$ on this range and $`m+\log_2(4096em)\le32m`$. Therefore the compression of the **deficit** $`I-R`$ onto this low-support span has trace at most $`2^{n/4}d`$, also bounding its norm. Every product of up to $k$ bit signs belongs to the span because each digit uses all its cyclic frequencies.

## Direct estimate of the high-match tail

For fixed masks define $`v_J=\prod_{i\in J}\sigma_i`$ and $`D_J(s)=\langle v_J,Rv_J\rangle\in[0,1]`$. These diagonal entries include all effects of the random choice. For distinct sets and distinct nonzero mask assignments on their supports, the resulting bit characters are orthogonal even across the different sets. Thus

```math
\mathbb E_s\sum_J D_J(s)\le\sum_{j\le n/8}\binom nj+(M-1)^{-n/8}\mathrm{Tr}(R)\le 2^{.6n}
```

eventually, since binary entropy at $`1/8`$ is below $.55$. This uses only the mean trace. Repeated outside masks play no role in this orthogonal family.

For any real function $f$ of the matching signs $`z_i=b_i\sigma_i`$, write $`\widehat f(J)`$ for its Walsh coefficients under fair signs. Expanding $E$ with coefficient $p$ at every set and averaging over $b$ eliminates all off-diagonal terms, giving

```math
\mathbb E[f(z)\Re(RE)]=p\,\mathbb E_s\sum_J\widehat f(J)D_J(s).
```

Let $L$ be the fraction of positive $`z_i`$, $`W=L^k`$ and $`T=W\mathbf1_{\{L\lt31/32\}}`$. Coefficients of $W$ are nonnegative, sum to one by evaluation at all plus signs, and vanish above degree $k$. Repeated indices merely reduce support. Hence the identity for $W$ gives at least $`p(1-2^{n/4}d)`$. The coefficients of the removed tail can have **either sign**. Nevertheless each has modulus at most

```math
\mathbb E_z[W-T]\le 2^{-n}\sum_{j\le n/32}\binom nj\le 2^{-.79n}
```

by binary entropy at $`1/32`$. Positivity of the diagonal entries bounds the whole deletion by $`p2^{-.19n}`$. This handles boundary ties including multiples of 32. In particular for $`d\le 2^{-n/4}/4`$, $`\mathbb E[T\Re(RE)]\ge p/2`$ eventually.

## Measurement and optimal completion

If $B$ is the averaged success subprobability then

```math
\min_{Q\ge B,\ \sum Q=1}\mathrm{TV}(P,Q)=\sum (B-P)_+ .
```

Every positive excess survives. Distributing the lost probability proportionally to $`(P-B)_+`$ attains equality since this deficit has mass at least the loss. A zero deficit requires no repair. This optimization applies after averaging and includes normalization of successful outputs among the feasible completions.

Set $`h=(31/32)^k`$. Use $`0\le T/a\le2h`$ on the supported strings and zero outside. Pointwise apply $`|z|^2\ge a^2+2a\Re(z-a)`$ before averaging. Since $`TE=0`$,

```math
2hZ\,\mathrm{TV}(P,Q)\ge 2\mathbb E[T\Re(R\psi-a)]-3\mathbb E[TaE'].
```

The subtracted term is at most $`6hp`$. Averaging $y$ in the contribution of $`R(aE)`$ replaces $a$ by $`a_0`$ exactly, giving at least $`a_0p/2`$ before the factor two. For the other contributions average first in $`s,b`$, which replaces $T$ by a constant at most $h$. Thus $`(R-I)a`$ contributes at least $`-hd/a_0\ge-2hd`$. For $`R(aE')`$ drop its nonnegative identity term and use $`\|(I-R)1\|^2\le d/a_0^2`$ and $`\|aE'\|^2=p`$ to obtain at least $`-h\sqrt{2dp}`$. These averages use the same operator on every column, although it can depend on the entire known table.

Combining, $`p/2\le h(8\,\mathrm{TV}+6d+8p)`$ for large $n$, giving $`p\le112h(\mathrm{TV}+\ell+p)`$. If the deficit condition failed, rejection already gives $`\ell+p\gt2^{-n/4}/32`$. Either bound yields the stated result as $k$ grows linearly for this fixed $m$. Swapping records treats right filters with padding handled by the same compression.

## Scope of the controls

Averaged positive filters on one fixed side of the true amplitude are essential here. The example leaves arbitrary instruments and prior repair of the law open. In particular the obstruction to retaining all supplied fits in `535b25930` is different. In its independent uniform example, any common unsigned majorant of both signed differences has twice its entries at least the absolute fit gap. After summing out the leading bit, its diagonal entries are at least $`\eta(1-1/M)/(2M)`$. A nonnegative factorization of rank $s$ and mass $b$ bounds the sum of their square roots by $`\sqrt{sb}`$ by Cauchy–Schwarz. This forces the claimed ratio $`M/(2s)`$ to the aggregate fit error, even though changing the fits permits rank one. Separate signed decompositions provide no common envelope automatically.

[Python](i20-check-linear.py) checks the Boolean expansions at lengths 32, 33, 64 and 96 with 88 negative tail coefficients, then mixes complex projections with a rare identity on spaces with one extra basis vector and computes optimal completions. Numerical examples test identities only. [Lean](i20-check-linear.lean) verifies the tail estimate from coefficient bounds and the completion lower bound at trust zero with standard axioms. Both parent diagnostics passed. Fourier estimates, realization and asymptotic statements remain hand proofs.

```sh
python3.13 -B metrics/information-dec20/i20-check-linear.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-linear.lean)
```
