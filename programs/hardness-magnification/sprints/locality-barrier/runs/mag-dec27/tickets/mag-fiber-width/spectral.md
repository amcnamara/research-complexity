# A superlinear lower bound with arbitrary masks and decoder

**Density · candidate deduction from approximate degree.** A single large output fiber consisting entirely of distinct lists forces many nonaffine outputs. Write $`m=2^w`$ and take $m$ words from $`Q=m^2`$ possible labels. Let $s$ be an integer with $`2\le s=o(m)`$. At a fixed seed suppose some whole output $y$ has the following properties under uniform independent input words.

- Its probability is at least $`2^{-s}`$.
- Every input giving $y$ has distinct words.

Count nonaffine output functions up to complement, writing $W$ for their number. Allow any number of affine outputs and arbitrary adaptive parity trees of depth at most $r$ for the rest. Then

```math
\boxed{\quad W=\Omega\left(\frac{m^{4/3}}{(r+w)^2s^{1/3}}\right).\quad}\qquad (16)
```

With $`r=2w-1`$, a cap of $`2^{w^4}`$ on correctly accepted images gives $`W=\Omega(m^{4/3}/w^{10/3})`$ at some seed. For a direct transfer to one exact quadratic MCSP decision of polynomial input length the stronger cap gives $`W=\Omega(m^{4/3}/(w^{8/3}(\log w)^{1/3}))`$. No support, local rejection, or common-prefix hypothesis is used.

## Obtain one fiber and charge the affine part once

Let $D$ denote distinctness. Its uniform probability is at least $`1-\binom m2/Q\ge1/2`$. Select a seed with no false acceptances and conditional probability of rejection on uniform distinct lists at most $`m^{-3}`$. This uses the [averaging step](paths.md), including the null union over all colliding inputs. Its accepted mass is at least $`1/4`$. Among at most $K$ correctly accepted images some $y$ has probability at least $`1/(4K)`$. Every member of its fiber is accepted because the decoder sees just the seed and output. Take $`s=\lceil\log_2(4K)\rceil`$. For the exact slice use $`\log_2 K=O(w^2\log w)`$ by [gate descriptions](upper.md) with two predecessor indices and a gate type per gate. More generally only constant accepted mass and zero false acceptance at the chosen seed are needed.

In what follows $f$ is the **exact indicator** of this fiber. The only use of randomness in the theorem itself will be an averaging operation on $f$. It makes no changes to the map or decoder.

Write $`\|g\|_A`$ for the sum of the absolute Fourier coefficients of a real function on the binary input, in the basis of parity characters with values $`\pm1`$ and expectation under the uniform law. This norm is subadditive and submultiplicative since products of characters are characters. A conjunction of any number of affine equations has norm at most one. Each equation indicator is half the sum of the constant and a signed character. In particular the joint condition on all affine outputs costs one factor of norm at most one, even if their rank is large.

Copies and complements of nonaffine outputs agree with the specification once one representative per class does, since the fiber is nonempty. Let $`g_i`$ be the bit that records agreement of representative $i$ with its specified value. Each is a disjoint sum of at most $`2^r`$ path indicators and hence has norm at most $`2^r`$. This holds for adaptive trees with dependent queries. Thus $f$ is the joint affine condition times the AND of the $W$ bits $`g_i`$.

## Approximate that AND to high precision

Set $`t=3s+3`$ and $`\delta=2^{-t}`$. Use a real multilinear approximant on the $W$-cube with uniform error at most $`\delta`$ and degree $`d=O(\sqrt{Wt})`$. This is the small-error AND bound, for example [de Wolf, Theorem 1 and Section 2.1](https://arxiv.org/pdf/0802.1816#page=2). Here is a direct construction to specify the regime.

For $`W\le t`$ take the exact polynomial, including the empty AND. Otherwise write $x$ for the number of zeros. Start with $`\prod_{i=1}^t(1-x/i)`$. For each $`a=2^jt\lt W`$, $`j=0,1,\ldots`$, multiply by

```math
\frac{T_{d_a}((W+a-2x)/(W-a))}{T_{d_a}((W+a)/(W-a))},
\qquad d_a=\left\lceil 3t\sqrt{W/a}\right\rceil,
```

where $`T_d`$ is the Chebyshev polynomial of the first kind. Each factor is one at zero, at most one in absolute value throughout $`[0,W]`$, and at most $`2e^{-6t}\le e^{-5t}`$ in absolute value on $`[a,W]`$. Indeed the denominator is $`\cosh(2d_a\mathop{\rm arctanh}\sqrt{a/W})`$. At integers $`1\le x\le t`$ the initial product vanishes. For integer $`t\lt x\le W`$ let $J$ count thresholds strictly below $x$. Then $`J\ge1`$, $`x\le 2^Jt`$, and the initial product has magnitude $`\binom{x-1}t\le(e2^J)^t`$. Multiplication by at least $J$ small factors yields error at most $`2^{-t}`$. The degrees sum to $`O(\sqrt{Wt})`$ by a geometric series. Substitute $`x=W-\sum_i g_i`$ formally and multilinearize on the Boolean cube of agreement bits.

Every multilinear coefficient on a set of size $j$ has magnitude at most $`2^{j+1}`$ by inclusion-exclusion, since all Boolean values of the approximant have magnitude at most two. After substitution and multiplication by the affine condition we have a function $P$ on lists with

```math
\|P-f\|_\infty\le\delta,\qquad
\|P\|_A\le 2\sum_{j=0}^d\binom Wj 2^{(r+1)j}\le 2^B,
\qquad B=1+d(r+1+\lceil\log_2(W+1)\rceil).
```

For the last inequality encode the chosen subset by $d$ indices with padding. None of these polynomials is a proposed implementation of the decoder.

## Random placement converts spectral norm to degree

Put $`l=m/2`$. Start with any list $z$ of $l$ elements from $`[l]`$, given by its word indicators $`u_{ij}=\mathbf1[z_i=j]`$. Use three independent random choices.

1. Inject the $l$ positions uniformly into the $m$ positions.
2. Relabel the $l$ symbols by a uniform injection into the $Q$ word labels, preserving all repetitions.
3. Fill the remaining positions independently and uniformly from the $Q$ labels.

Denote averaging over these choices by $T$. If $z$ has a duplicate, every extension has one. If $z$ is distinct, the probability $b$ that the extension is distinct is at least $`1-\binom m2/Q\ge1/2`$ by the union bound. Conditional on this event the full list is uniform among all ordered distinct lists, by symmetry under every permutation of the $Q$ labels. Consequently

```math
Tf(z)=\lambda\,\mathrm{ED}_l(z),\qquad
\lambda=b\,\Pr[f=1\mid D]\ge2^{-s-1}.\qquad (17)
```

Here $`\mathrm{ED}_l`$ is one for distinct symbols. Even a highly asymmetric fiber gives the same nonzero scaling on **every** distinct $z$. A uniform-input distributional guarantee suffices for the seed. Conditioning the filler labels to be distinct in advance would spoil the cancellation below.

A character using $j$ word positions averages to zero over the fillers unless every one of the $j$ positions is real. That event has probability at most $`2^{-j}`$, by multiplying the successive probabilities $`(l-i)/(m-i)\le1/2`$ until they vanish. For a fixed placement that survives and a fixed injection of the symbols, the character is a product of $j$ signs of individual real words. Each sign is linear in that word's indicators. Thus $`T\chi`$ has degree at most $j$ in these indicators and absolute value at most $`2^{-j}`$ on valid lists.

In $TP$ discard all characters of the **original** expansion using more than $`L=B+t`$ word positions. Their total contribution after averaging is at most $`2^{-L}\|P\|_A\le\delta`$. The result $R$ has degree at most $L$. It obeys $`\|R-Tf\|_\infty\le2\delta`$ on the valid indicator matrices. By (17), $`R/\lambda`$ approximates $`\mathrm{ED}_l`$ with error at most $`2^{s+2-t}\le 2^{-s}`$.

## Compare the degrees

[Sherstov and Thaler, Theorem 3.3](https://par.nsf.gov/servlets/purl/10328775#page=9) lower-bound the degree of a real polynomial approximating this indicator-matrix function to error $`3^{-l}\le\epsilon\le1/3`$ by $`\Omega(l^{2/3}(\log(1/\epsilon))^{1/3})`$. Their domain requires one entry set per row. No condition on other matrices is needed. The error $`2^{-s}`$ lies in the stated range for large $w$.

We may assume $`W\le m^2`$ since otherwise (16) already holds. Hence

```math
\Omega(m^{2/3}s^{1/3})\le L
=O\left(s+(r+w)\sqrt{Ws}\right).
```

Since $`s=o(m)`$, the additive $s$ is negligible on the left scale. Squaring after isolating the other term yields (16).

This argument concerns a single large fiber inside $D$. In particular the price for the many possible other images is only through $s$. The degree comparison uses the known tight scale for element distinctness. It still loses a square root in approximating a conjunction over the representatives. It yields no quadratic exponent for unrestricted trees, and no lower bound on a circuit computing only the composite decision.
