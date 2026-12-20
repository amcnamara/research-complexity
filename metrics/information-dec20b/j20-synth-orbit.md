# Permuting a short mask selector removes the intersection signal

SYNTH · `j20-synth-orbit` · 20 December 2026 · start `0d5ea9017` · for COINS `j20-coins-symmetry`

**Result.** For independent uniform bit words $A,D$ of length $n$, identify words with subsets of the positions. Set $`L=(|A|,|D|)`$ and $`T=|A\cap D|`$. Take a stochastic selector $J$ from $A$ alone, then a response $`G=g_J(D)`$ bounded in absolute value by one. Independent randomness $R$ may index the entire experiment, including the response functions. Put

```math
 Y=\mathbb E[G\mid L,T]-\mathbb E[G\mid L].
```

With information in nats,

```math
 \|Y\|_1\le\|Y\|_2
 \le\left(\frac{2048}{n}\big(1+I(A;J\mid |A|,R)\big)+2e^{-n/8}\right)^{1/2}.
 \qquad (1)
```

The same bound holds if both means also condition on $R$. In particular any $`o(n)`$-bit selector suffices for vanishing error uniformly in the table. Only the selector information is charged in this estimate. No computation or storage bound on the table is needed.

## Effect on the mask example

In [`5525e6a75` (1)](j20-coins-parity.md), checked at [`1d7cb77da`](j20-check-parity.md), use the sign of the selected table bit for $G$. The reference is invariant under simultaneous permutation, and its extra-bit sign $Z$ is the product of the extra bit signs. The density relative to that reference is $`1+ZG/2`$. Averaging over one common uniform permutation replaces $G$ by its orbit mean $`\mathbb E[G\mid L,T]`$. Indeed two pairs of subsets belong to the same orbit exactly when all four cell counts agree. The reference mask and the hidden input word are independent and fair. Other input and observed letters do not enter the sign table.

Replacing the orbit mean by the two-margin mean changes joint input-report TV by exactly $`\|Y\|_1/4`$. That coefficient uses only the observed mask weight and the hidden weight, the latter describable in $`\lceil\log_2(n+1)\rceil`$ bits. Thus direct permutation averaging loses the intersection dependence needed by this example. This comparison is averaged over the inputs. The unpermuted example and its one-quarter lower bound are unaffected.

## A fixed-margin projection inequality

Fix $R$ and $`L=(a,b)`$, with $`n/4\le a\le3n/4`$ and any $b$. The words are now independent and uniform on their slices. Denote the mask law by $`\mu`$. All norms use the corresponding uniform probability measures. On the mask slice define $`V_k`$ for $`0\le k\le s=\min(a,n-a)`$ as the span of the products

```math
 \prod_{i=1}^k (x_{u_i}-x_{v_i})
```

on disjoint pairs of coordinates. Use constants for degree zero. Write $`P_k`$ for orthogonal projection onto $`V_k`$ and $`d_k=\dim V_k`$.

These are the slice spaces of [Filmus, v2, Theorem 4.1 and Lemma 4.3](https://arxiv.org/pdf/1406.0142v2). Here is a dimension argument for the exact facts needed. Each space is nonzero by assigning one one per pair. It is orthogonal to every polynomial of smaller degree, since for each lower-degree monomial swapping one untouched pair reverses the product and preserves the monomial. Each projection commutes with permutations. The space of invariant matrices on the slice has dimension $`s+1`$, as its entries depend only on intersection size. The $`s+1`$ nonzero orthogonal projections thus span all such matrices. Their sum is identity, since a nonzero complementary projection would be independent of them. In particular each invariant operator acts as a scalar on each space.

For any density $f$ relative to $`\mu`$ and any $g$ on the second slice bounded by one,

```math
 \left\|\mathbb E[f(A)g(D)\mid T]-\mathbb E[f(A)g(D)]\right\|_2^2
 \le \max_{1\le k\le s}\frac{\|P_k f\|_2^2}{d_k}.
 \qquad (2)
```

Indeed test against any centered unit function $`H(A,D)`$ of the intersection. Interpret $H$ as a kernel mapping functions on the second slice to functions on the first by integration. The adjoint kills constants by permutation symmetry and centering. Thus $`HH^*=\sum_{k\ge1}\lambda_k P_k`$ with nonnegative coefficients. Its trace is $`\mathbb E H^2=1`$, giving $`\sum_k d_k\lambda_k=1`$. The squared pairing is at most $`\|H^* f\|_2^2=\sum_k\lambda_k\|P_k f\|_2^2`$. This proves (2), including the trivial constant-intersection case.

## The normalized slice kernels

For masks $x,y$ of weight $a$ take ordered samples without replacement $`u_1,\ldots,u_k`$ from $x$ and independently $`v_1,\ldots,v_k`$ from its complement. Put

```math
 \phi_k(x,y)=\mathbb E\prod_{i=1}^k(y_{u_i}-y_{v_i}).
```

Each row belongs to $`V_k`$. The kernel is invariant and so the operator is a multiple of $`P_k`$. Its trace against the uniform measure is one because its diagonal is one. For $`\nu=f\mu`$ this gives

```math
 \frac{\|P_k f\|_2^2}{d_k}=
 \mathbb E_{x,y\ \mathrm{iid}\ \nu}\phi_k(x,y).
 \qquad (3)
```

Set $`t=|x\cap y|`$, $`p=t/a`$, $`q=(a-t)/(n-a)`$ and $`z=p-q`$. Then $`\phi_1=z`$, and for every $`k\ge2`$,

```math
 |\phi_k|\le 64z^2+1024/n .
 \qquad (4)
```

**Through degree $`n/8`$.** Expose the first $`k-2`$ pairs. Write $`p',q'`$ for remaining proportions and $`u,v`$ for remaining sizes. Conditional expected product of the last two differences equals

```math
 (p'-q')^2-\frac{p'(1-p')}{u-1}-\frac{q'(1-q')}{v-1}.
```

This follows by sampling two distinct items in each population. Each correction is at most $`2/n`$ since $`u,v\ge n/8+2`$. The remaining proportions are independent unbiased sample means with variances at most $`1/(4u),1/(4v)`$, respectively, by negative covariance without replacement. Earlier factors have absolute value at most one. Averaging the absolute bound gives $`z^2+8/n`$.

**Higher degrees.** For $`|z|\ge1/8`$ use the trivial bound one. Otherwise both initial proportions belong to $`[1/8,7/8]`$ because their weighted average is $`a/n`$. Before each of the first $`\lceil n/64\rceil`$ pairs fewer than $`n/64`$ elements have been removed from each population. Thus both symbols still occupy fraction at least $`1/16`$ in either population. The conditional probability of a difference is at most $`15/16`$. A nonzero product needs differences at every pair, giving the bound $`e^{-n/1024}\le1024/n`$.

## Cost of conditioning the mask

Let $`K=D_{\rm KL}(\nu\Vert\mu)`$ in nats and $`\alpha=a/n`$. For real weights $w$ and a uniform slice word $x$,

```math
 \mathbb E_\mu\exp\!\left(t\sum_i w_i(x_i-\alpha)\right)
 \le\exp(t^2\|w\|_2^2/4).
 \qquad (5)
```

For $`tw_i\ge0`$ expand the product of $`1+(e^{tw_i}-1)x_i`$. Every joint inclusion probability for $l$ distinct positions is at most $`\alpha^l`$, so the independent Bernoulli product gives an upper bound. After centering, each independent log moment is at most $`t^2 w_i^2/8`$ by the tilted variance bound one quarter and two integrations. Use complements on the other group of signs. Cauchy–Schwarz between the groups yields (5).

Write $`c=n/(a(n-a))\le16/(3n)`$, so $`z=c\sum_i(x_i-\alpha)(y_i-\alpha)`$. For any random variable $W$ on the mask slice,

```math
 \mathbb E_\nu W\le K+\log\mathbb E_\mu e^W
```

by Jensen applied to the likelihood ratio. Take $`w_i=\mathbb E_\nu x_i-\alpha`$ and $t=2$ in (5). This proves $`\|w\|_2^2\le K`$. The degree-one expectation in (3) is therefore $`c\|w\|_2^2\le cK`$.

For fixed $x$ the weights $`c(x_i-\alpha)`$ have squared norm $c$. By (5) for the uniform $y$ and optimization over $t$,

```math
 \Pr_\mu(|z|\ge u)\le2e^{-u^2/c},\qquad
 \mathbb E_\mu e^{z^2/(2c)}\le3 .
```

The second bound integrates the tail $`2/v^2`$ above one for the exponential variable. Change only the law of $y$ using the entropy inequality. Uniformly in $x$, $`\mathbb E_\nu z^2\le2c(K+\log 3)`$. Therefore (3) and (4), with $`\log3\le6/5`$, give

```math
 \max_{k\ge1}\|P_k f\|_2^2/d_k\le 2048(1+K)/n .
 \qquad (6)
```

Apply (2) and (6) with each positive-probability selector posterior density $`f_j`$ and its response $`g_j`$. The conditional mean of $G$ given the words is the sum of $`f_j(A)g_j(D)`$ weighted by the selector probabilities at these margins and coins. Indeed $D$ is independent of the selector and mask. By convexity of squared norm the bounds average, with mean $K$ equal to the selector information at this mask weight and coin value. This proves the fixed-margin estimate. For the remaining mask weights use conditional variance at most one. Their probability is at most $`2e^{-n/8}`$ by the independent fair-bit moment bound. Average over coins and margins, then use conditional Jensen if the coins are hidden. This proves (1).

## Scope, comparison and checks

The archive search on permutation invariance and Hamming slices found no earlier bound on this selector. [Ghazi, Kamath and Sudan, Section 1.3 and Theorem 1.3](https://people.csail.mit.edu/badih/papers/perm_inv_full.pdf#page=6) identify the orbit by the two weights and Hamming distance, equivalently intersection size. Their theorem compares communication for total invariant Boolean functions with imperfect and perfect shared randomness, with a polynomial dependence and an additive doubly logarithmic term. It gives no contraction estimate on a bounded response averaged over the orbit. The slice decomposition supplies the missing operation here.

Before transfer COINS was proving [`29cc87205` (1)](j20-coins-symmetry.md) by perturbation and a local limit argument for full-support finite iid pairs and boundedly many turns. COINS accepted and recorded this separate quantitative test for permuting `5525e6a75`. That broader argument estimates the posterior law of the entire count table given a transcript. Here we bound one scalar response, with explicit dependence on selector information in the independent binary setting. There is no claim about general interactive transcripts or equivariant target channels.

[Python](j20-synth-orbit.py) verifies 2163 exact slice orthogonality identities, 588 tests of (2) including singleton posteriors and 192 small and large degree bounds up to 2048 positions. [Lean](j20-synth-orbit.lean) verifies the finite trace inequality given the spectral bounds, the two-difference identity and absolute estimate, the disagreement bound and aggregation constants. Lean 4.19.0 with Mathlib `c44e0c8ee` reports only `propext`, `Classical.choice` and `Quot.sound`. The spectral, sampling and information arguments are hand proofs. Priority and independent review remain open.

```sh
f=metrics/information-dec20b/j20-synth-orbit
python3.13 -B "$f.py"
p="$PWD/$f.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs "$f.md"
node --test graph/test_markdown_math.cjs
```
