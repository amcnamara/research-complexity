# A sufficient condition at the target length and a limit of the scale estimate

Keep the hypotheses of [the weighted tests](joint.md), $`p=\lfloor w^{3/4}\rfloor`$, $`k=32w/p`$, $`D=\ln w`$, $`J=1+\ln D`$. We give a test on the representation **before** choosing any private classes. It uses a distribution on suppliers, which need not be the logarithmic maximizer.

## A bound on incident weight after random sampling

For any probability $`\mu`$ on suppliers and $`k\le N\le w`$ put

```math
d_N=\max_x\sum_{i:x\in U_i}w_i e^{-N\mu(U_i)}.
```

This is the largest expected weight of incident terms whose left sides a sample misses, using independent inclusion probabilities $`1-e^{-N\mu(x)}`$. Let $h$ be the number of scales through $`D^4`$ in [the full gain estimate](gain.md). For sufficiently large $w$, if

```math
4096 h k d_N\le w, \qquad (12)
```

the chain needs at most $p$ supplier bits and $`O(N)`$ report bits.

Here is the calculation for (12). Replace the coefficients $`1/b_i`$ in the [first-link potential](entropy.md#the-first-message) by

```math
c_i=4096h e^{-N\mu(U_i)}.
```

Every conditional law $`\nu`$ then satisfies $`\sum_i w_i r_i c_i\le4096 h k d_N`$, where $`r_i=k\nu(U_i)`$. Since $`f(r)\le r`$, the potential is bounded by $`2w`$. The same first-link proof gives (8) with $`c_i`$ in place of $`1/b_i`$. In particular $`m(F,G)\le2kH(a)`$.

Repeat [the selection of the tests](joint.md#finding-tests-for-a-terminal-class). The small and large argument estimates do not involve $`b_i`$. On the middle range (7) and the altered (8) give

```math
\sum_{i\in I(F,G),\ u\le r_i\le D^2} w_i r_i e^{-N\mu(U_i)}
\le \frac{16 k H(a)}{4096\ln(1/a)}\le \frac{48}{4096}ka.
```

This proves (11), so the [common library](joint.md#a-common-library-for-weighted-tests) works with its stated $N$, including for a distribution vanishing on some left sides. The logarithmic index and the certificates cost $`O(k)`$. This proves the report estimate.

Two consequences follow directly with absolute constants.

* With $`N=k`$ this gives the target whenever the largest incident weight of a supplier is at most $`p/(131072 h)`$. This includes weight of order $`p/J`$ with a sufficiently small constant, larger than the [one-bit guarantee](sparse.md) at order $`p/D`$.
* For the logarithmic maximizer the derivative gives $`d_N\le w/(\mathrm e N)`$, using $`u e^{-u}\le 1/\mathrm e`$ on each term. With $`N=4096 h k`$ this recovers the [unconditional bound](joint.md).

## A test of necessity

In the [equal-size indexing example](examples.md#equal-size-measures), write $H$ for the ordinary alphabet size and take $`t=H^3`$ rows. Here $`w=tH`$, $p=t$ and $`k=32H`$. In **any** optimum every positive rectangle has just one question on the right and its full support on the left. Indeed each question has a supplier admitting it alone. Their unit demands exhaust all the weight, so a term must serve one of them and each question has total weight one. All its terms must then serve every incident supplier.

Write $`\mu_{u,j}`$ for the probability of ordinary value $j$ on row $u$. Average the exposure over the uniform ordinary words, regardless of the law $`\mu`$ used in its definition. By convexity,

```math
d_N\ge\sum_{u=1}^t\frac{1}{H}\sum_{j=1}^H e^{-N\mu_{u,j}}\ge t e^{-N/H}.
```

Here $`\sum_j\mu_{u,j}\le1`$ even allowing dummy mass. Thus (12) requires $`N\ge H\ln(131072h)`$, which exceeds any fixed multiple of $k$ eventually. The exact optimum on this task is $`H/2`$. Condition (12) alone is insufficient to prove the desired universal estimate, even after optimizing the distribution.

## Why a uniform single-scale improvement does not follow by smoothing

Suppose one replaces the dyadic average by any nonnegative concave function $f$ with $`f(r)\le r`$. On a balanced split the coefficient multiplying the active mass at argument $r$ is
$`(f(r)-f(2r)/2)/r`$. For each positive integer $b$,

```math
\sum_{j=0}^{b-1}\frac{f(2^j)-f(2^{j+1})/2}{2^j}
=f(1)-2^{-b} f(2^b)\le1 .
```

In particular at least one of the $`\Theta(J)`$ dyadic arguments between one and $`D^2`$ has coefficient $`O(1/J)`$. This applies even to a choice of $f$ depending on $w$. It limits a pointwise gain inequality over the whole argument range. It does not require all arguments to be relevant for a given representation, and it gives no lower bound on the best communication cost.
