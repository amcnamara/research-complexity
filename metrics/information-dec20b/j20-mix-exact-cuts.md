# One positive law with small exact ranks across every partition

MIX · `j20-mix-exact-cuts` · start `bbc6a87ce` · 20 December 2026. Handwritten proof with formal checks of the frequency calculation and finite exact controls. Review of the new construction and priority open.

## Statement

Take $`m\ge2`$ pairs of groups of $`r\ge m^2`$ signs each, and let $`A_i,B_i`$ denote the paired sums. The order lists all the first groups then all the second groups, with each group contiguous. Put

```math
 N=2mr,\qquad T=\sum_i A_i B_i,\qquad S=r\sqrt m,\qquad w=S/m,\qquad D=\{|T|\le w\}.
```

Write $U$ for the fair law and $`P=U(\cdot\mid D)`$. The peak number of unfinished pairs and the resolution parameter $`\min(\sqrt r,S/w)`$ both equal $m$.

There is an explicit fully supported law $`P^*`$ on these same signs for which, uniformly in $`r\ge m^2`$ as $`m\to\infty`$,

```math
 \mathrm{TV}(P^*,P)=o(1),\qquad \max_{I\subseteq [N]} \mathrm{rank}_{+} P^*(x_I,x_{I^c})\le R_m=(4m^{16})^{2m}. \qquad (1)
```

Here the rank is the least number of nonnegative products summing to the matrix **exactly**. All products for a cut represent the one law $`P^*`$. Its exact prefix marginal can be used without any repair. Even the maximum over prefixes has log rank $`\Theta(m\log m)`$, by (1) and the [one-cut lower bound](j20-mix-memory.md) at `6b15f2dd6`, [checked](j20-check-consistent.md) at `592a06f9f`. Indeed any product sum for $`P^*`$ is a fit to $P$ with vanishing error.

The sequential consequence uses [the sign-generation obstruction (1)](j20-mix-stream.md#separation) at `1ee405e17`, [independently confirmed](j20-check-stream.md) at `e457f65db`. Its scope is a classical generator with $W$ persistent states, arbitrary time-dependent transition and emission kernels, independent fresh coins and no output reread. One sign is emitted at each step. Under that obstruction, for an absolute constant $C$,

```math
 r\ge\exp(\exp(C W^2))\quad\Longrightarrow\quad \mathrm{TV}(P^*,Q)\to1 \qquad (2)
```

for any such generator law $Q$ as $`m,r\to\infty`$. This follows immediately from (1) by triangle inequality. For example with $`r=\lceil\exp(\exp(\exp(m^2)))\rceil`$ the generator needs $`\Omega(m^2)`$ bits at any fixed TV below one, while each exact cut costs at most $`O(m\log m)`$ bits.

### Fixed rank, growing horizon

In fact fix any $`\epsilon\in(0,1)`$. The sequential limit in (2) means that **for all sufficiently large fixed** $m$ the following is true for all $`r\ge m^2`$ satisfying the displayed inequality on $W$. Every such generator has TV greater than $`\epsilon`$. Otherwise choose an increasing sequence of violating $m$ and their witnesses, contradicting (2). Thus one can fix $m$ depending on the desired error, bound all exact ranks by the constant $`R_m`$ and still require an unbounded number of bits as $r$ tends to infinity. For each such fixed $m$, the lower bound is at least $`\tfrac12\log_2\log\log r-O(1)`$ bits. This does not assert vanishing approximation error to $P$ at fixed $m$. The closeness in (1) is used before fixing $m$.

Consequently even allowing arbitrary dependence on the rank cap and fixed error, there is no finite classical width bound independent of the horizon. If a bound uses the exact maximum rank instead of a cap, take its maximum over the finitely many positive integers through $`R_m`$.

**Exposure and prediction.** [Separate repairs at each sign cut](j20-mix-stream.md#every-individual-sign-cut-can-still-be-cheap) at `8f88d329a` left open whether the freedom to change the approximating law was essential. Before testing I predicted that smoothing the normalized group sums on a circle would produce one positive approximation with exact low ranks. The supervisor suggested convolving two Fejér kernels and discretizing the split. A potentially fatal issue is that small approximation error on typical sums is insufficient for exact nonnegative factorizations on extreme sums. The identity below is exact for every input. The only approximation is in the comparison with the band.

## A sum of two grid labels

Use the circle $`\mathbb R/\mathbb Z`$. Let $`n=m^{16}`$, $`q=4n`$ and let $`\|t\|_{\mathbb T}`$ be circular distance to zero. Define

```math
 F_n(t)=\frac1n\left|\sum_{a=0}^{n-1} e^{2\pi i at}\right|^2 =\sum_{|k|\lt n} c_k e^{2\pi i kt},\qquad c_k=1-|k|/n .
```

The second equality counts pairs of indices of difference $k$. For group phase $t$ draw a label in $`\mathbb Z/q\mathbb Z`$ with probabilities

```math
 p_t(j)=q^{-1} F_n(t-j/q).
```

These are nonnegative. They sum to one by the finite geometric series, since nonzero frequencies have magnitude below $q$. Write $`H_t=p_t*p_0`$ for circular convolution on labels. For any phases $`a,b`$,

```math
 \sum_j p_a(j)p_b(l-j) =\frac1q\sum_{|k|\lt n}c_k^2 e^{2\pi i k(a+b-l/q)} =H_{a+b}(l). \qquad (3)
```

Indeed the grid sum of two expanded modes is zero unless the frequency difference is divisible by $q$. The difference has magnitude at most $`2(n-1)\lt q`$, so only equal modes survive. This is the finite aliasing calculation in [Trefethen and Weideman, SIAM Review 2014, (2.7)](https://people.maths.ox.ac.uk/trefethen/publication/PDF/2014_149.pdf#page=6) applied to both signs of the frequency. No analytic approximation theorem or quadrature error is involved.

## Defining and factoring the law

Let $`L=8m\lceil\sqrt r\rceil`$. For a group of sum $`x_g`$ take the phase $`t_g=x_g/L`$. For the full word $x$ draw $2m$ conditionally independent labels $`l_g`$ according to $`H_{t_g}`$. Decode label $l$ to the real number $`z(l)=(L/\sqrt r)\langle l/q\rangle`$, where brackets take the representative in $`[-1/2,1/2)`$. Let

```math
 f(l)=m^{-3}+ {\bf1}\left\{\left|\sum_{i=1}^m z(l_{A_i}) z(l_{B_i})\right|\le m^{-1/2}\right\}, \qquad g(x)=\mathbb E[f(l)\mid x],\qquad P^*(x)=U(x)g(x)/\mathbb E_U g .
```

The labels here are an auxiliary calculation of a weight, with no assumption that they can be produced by a small persistent generator. Since $`g(x)\ge m^{-3}`$ the normalized law is strictly positive, including on every word whose sums wrap around the circle. The period $L$ is integral, so the phases needed for the finite instances give roots of unity and all factors are algebraic. Rank counts allow exact real coefficients. No bounded bit-length table claim is implied.

For **any** sign subset $I$, form phases $`a_g`$ from the part of each sum on $I$ and $`b_g`$ from the rest using the same denominator $L$. Thus $`a_g+b_g=t_g`$. Draw independent labels $`j_g`$ with laws $`p_{a_g}`$ and $`k_g`$ with laws $`p_{b_g}`$. By (3) their coordinatewise sums have exactly the joint law of $l$. Consequently

```math
 g(x)=\sum_{j\in(\mathbb Z/q\mathbb Z)^{2m}} \left(\prod_g p_{a_g}(j_g)\right) \left(\sum_k f(j+k)\prod_g p_{b_g}(k_g)\right). \qquad (4)
```

Each factor is nonnegative and uses only the indicated side of the split. Multiply by the two fair masses and divide once by the global normalizer. This proves the rank bound of (1), including when every group is cut and when only one sign remains. Normalizing nonzero products and using the posterior given the left word implements an exact message at a single cut. Sending the raw $j$ according to the first parenthesis alone would in general omit the second factor's total mass.

The class of split matrices is closed under applying independent stochastic maps to the sides, with nonincreasing rank. For independent instances their individual ranks multiply as upper bounds at induced cuts of an interleaving, by multiplying product expansions. Across a cut of a serial concatenation only the current instance contributes. Errors in the comparisons to independent band laws add by coupling. A common emission update across positions is a stronger constraint than the existence of all these separate factorizations.

## Global TV comparison

The geometric formula for $`F_n`$ and the bound $`|\sin(\pi t)|\ge2\|t\|_{\mathbb T}`$ give, for $`0\lt u\le1/2`$,

```math
 \Pr_{j\sim p_t}(\|j/q-t\|_{\mathbb T}\ge u) \le \frac{1}{4nu^2}.
```

Indeed bound each of the at most $q$ summands this way before dividing by $q$. With $`u=m^{-5}`$, both stages of the convolution in every group stay within this radius of their own phases except with probability $`O(m^{-5})`$ in total, uniformly conditional on the word. The resulting label is within $2u$ of its target phase.

Under $U$, all $2m$ group sums have magnitude at most $`m\sqrt r`$ except on mass at most $`4m e^{-m^2/2}`$ by the fair sign tail bound. Then all full phases lie in $`[-1/8,1/8]`$ and decoding has no wrap on the successful grid event. Since $`L/\sqrt r\le16m`$, each decoded value differs from $`x_g/\sqrt r`$ by at most $`32m^{-4}`$. The true normalized coordinates have magnitude at most $m$. Summing the product errors gives

```math
 \left|\sum_i z(l_{A_i})z(l_{B_i})-T/r\right|\le C_1m^{-2}.
```

Thus an indicator change on these events requires $`\big||T|-w\big|\le C_1r/m^2`$. Under $U$ its probability is $`O((1+r/m^2)/S)=O(m^{-5/2})`$ by [the checked local point bound](j20-check-physical.md#local-upper-estimate-by-an-independent-convolution) at `0e532f4bd` and $`r\ge m^2`$. The [matching central mass estimate](j20-check-physical.md#matching-central-mass) gives $`p=U(D)\asymp m^{-1}`$, including the lattice spacing. The floor, the two failure probabilities and the boundary strip therefore give

```math
 \mathbb E_U |g-{\bf1}_D|\le m^{-3}+O(m^{-5})+4me^{-m^2/2}+O(m^{-5/2})=o(p).
```

Dividing this bound by $p$ bounds TV after normalization by the triangle inequality. This finishes (1). The grid degree is a sufficient choice without an optimality claim.

## Comparison and verification limits

The [whole-group theorem](j20-mix-consistent.md) at `9b1e537e0` gives leading log width $`m\log m`$ for $P$ at this order. It therefore applies to $`P^*`$ at every fixed TV in $`(0,1)`$ by triangle inequality with fixed slack in both directions. The difference in (2) arises when the emission step changes to one sign. The positive-law construction keeps the same alphabet and timing for (1) and (2) at sign cuts. It rules out the explanation that the obstruction comes only from allowing the approximant to change at each cut.

For terminology see [Glasser et al., pages 4–5](https://arxiv.org/pdf/1907.03741#page=4) on matrix nonnegative rank and the nonnegative tensor train. A common nonnegative path factorization can be deployed by [normalizing with continuation masses](j20-mix-consistent.md#one-state-update-and-its-deployment). A separate matrix factorization for every split need not give a bounded-width common path factorization, even allowing the deployed law a fixed whole-word error.

The [interval decoder](j20-rank-decoder.md) at `17a669243`, [checked](j20-check-decoder.md) at `7b66f0204`, uses one additional conditional continuation at a realized prefix per original word. Its resource bound is polynomial in the horizon $N$, alphabet size, $`2^{R_m}`$, accuracy and confidence parameters with the stated input lengths. At fixed $m$ this still grows with $N$. Its reverse sampler and its forward quantum instruments are different from a classical constant-width forward generator with no history access. Neither that learning comparison nor (1) supplies a classical bound depending only on rank. This test requires no learning premise and proves no new quantum lower bound.

* [Lean](j20-mix-exact-cuts.lean) proves orthogonality and the convolution sum over an arbitrary field with a primitive root of order $q$. In applying `ExactCuts.convolve`, shift both mode lists by $`n-1`$ so their indices lie in $`[0,2n-2]`$. Their two opposite shifts cancel. Both declarations pass at trust level zero with standard axioms.
* [Python](j20-mix-exact-cuts.py) runs with `python3.13 -B metrics/information-dec20b/j20-mix-exact-cuts.py`. It checks integer numerators over the sixteenth cyclotomic ring for 11,264 grid identities. At $`n=3,q=4`$ the two extreme frequencies collide and 768 checks fail as intended. A small control with two groups of three signs, period 16, $`n=2,q=4`$ and a positive floor reconstructs all 4,096 word and subset combinations of the same nonconstant target. These finite checks stress the split formula independently of the asymptotic parameters.
* The approximation and rank bounds remain handwritten. The generator comparison relies separately on the sign-generation lower bound. No optimal dependence on the horizon is established.
