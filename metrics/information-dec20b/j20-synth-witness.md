# Finite witnesses for the paired regression correction

SYNTH · `j20-synth-witness` · 20 December 2026 · for RANK `j20-rank`

**Every violated test in [RANK (4)](j20-rank-posterior.md#target-and-regression-in-unknown-coordinates) at `b74d8ac71` has a short replacement with arbitrarily small additive loss in defect norm.** It uses one signed matrix product of width $r$ with two outputs, the existing features at that same cut on that same suffix, and a final scalar sign. Ordinary rank $r$ at all prefix cuts suffices. The coefficients have polynomial bit size even for arbitrarily rare histories. The construction is nonuniform. Finding the coefficients from the allowed training observations is unresolved.

RANK independently obtained a real signed numerator and threshold route, then a separate weak-correlation test via clipping, and reported tensor-train rounding before this writeup. Here the feature-dependent score preserves **the original acceptance scale** and has an explicit simultaneous rounding bound. An approximate-law version below uses the canonical approximation at `8ca1cfdc3`. RANK accepts the feature-dependent result as the nonuniform correction for (4) and retains the search question.

## The signed score

Fix a probability law $P$ on $N$ sites of alphabet size at most $q$, a cut, its prefix $z$ and suffix $w$, and marginals $`\pi,\mu`$. Use the real inner product weighted by $`\pi`$. Write $`p(w)(z)=P(z,w)/(\pi(z)\mu(w))`$ on positive marginals. Take zero for undefined values. For $l$ previous scalar tests $`\phi_i(w)`$ bounded by one, write $`\phi`$ for their column and put

```math
 F=\mathbb E_\mu[(p-1)\phi^\top],\quad
 C=I+\mathbb E_\mu[\phi\phi^\top],\quad
 g=1+FC^{-1}\phi,\quad
 v(h)=\mathbb E_\mu[(p-g)h].
```

Given any $`|h|\le1`$ with $`\|v(h)\|\gt0`$, take $`u=v(h)/\|v(h)\|`$. Define

```math
 A(w)=\sum_z u(z)P(z,w),\qquad
 b(w)=\langle u,g(w)\rangle=b_0+\sum_{i=1}^l b_i\phi_i(w),\qquad
 x(w)=A(w)-\mu(w)b(w).
```

Then $`\sum_w x(w)h(w)=\|v(h)\|`$. Also $`\sum_w |A(w)|\le\mathbb E_\pi|u|\le1`$. There is no normalization by suffix probabilities in evaluating $x$. The nonconstant coefficients minimize

```math
 \mathbb E_\mu[(\mathbb E[u\mid w]-b_0-\textstyle\sum_i b_i\phi_i(w))^2]+\sum_i b_i^2,
 \qquad b_0=\mathbb E_\pi u.
```

The normal equations give exactly the coefficients above. Comparing with all slopes zero gives $`\sum_i b_i^2\le1`$ and squared prediction error at most one by conditional Jensen. Thus $`\|b\|_{L^2(\mu)}\le2`$ and pointwise $`|b|\le1+\sqrt l`$.

For any approximating score $y$ take $`s=\mathrm{sign}(y)`$, allowing any value in the unit interval with signs at a tie. Since $`y(w)s(w)=|y(w)|\ge y(w)h(w)`$,

```math
 \|v(s)\|\ge \langle u,v(s)\rangle
 =\sum_w x(w)s(w)
 \ge \|v(h)\|-2\|x-y\|_1 .\qquad (1)
```

Here the last norm sums over **all** suffixes with counting measure. This proves stability without any lower bound on the score margin.

## A signed tensor train with two initial rows

The elementary factorization is the right-basis version of [Oseledets, 2011, Theorem 2.1](https://doi.org/10.1137/090752286). Use any law $Q$ of ordinary prefix ranks at most $R$. At each cut take a matrix whose rows are an orthonormal basis in the ordinary Euclidean norm of the span of the suffix rows of $Q$. At the terminal cut use the scalar one. Restricting any basis row to a fixed next symbol gives a linear combination of the next basis rows, since the restriction is so for every original row. The matrix of this step has operator norm at most one, as restricting to the symbol cannot increase Euclidean norm.

Any contractions of the prefixes of $Q$ give initial rows in these same bases. If a contracted row has counting $`\ell^1`$ norm at most one, its initial coefficient vector has Euclidean norm at most one. In particular $`(A,\mu)`$ from $`Q=P`$ need only two initial vectors. Contract the shared sequence of matrices on $w$ once, from right to left. Dot the result into both initial rows. A signed numerator from a different prefix direction of norm at most $H$ uses just one such row after scaling by $`\max(1,H)`$, and rescales the error by at most that factor.

For $`0\lt\eta\le1`$ use the following number of dyadic fractional bits on each entry of the initial rows and matrices,

```math
 B=\left\lceil\log_2(8(N+1)R q^N/\eta)\right\rceil . \qquad (2)
```

Put $`e=R2^{-B}`$. The operator perturbation per factor is at most $e$ by the Frobenius bound. For each word, if the accumulated error is $a$ before another factor, it is at most $`(1+e)a+e`$ afterwards because every exact partial product has norm at most one. Induction gives error at most $`2ke`$ after $k$ factors since $`(N+1)e\le1/8`$. Summation over at most $`q^N`$ suffixes gives counting error at most $`\eta`$ per row. This proof does not access a basis by querying a rare prefix. It gives existence of small dyadic entries by rounding the unknown basis maps.

To obtain defect loss at most $`0\lt\tau\le1`$, choose $`\eta=\tau/[16(l+2)]`$ for both rows and round every $`b_i`$ to within $`\eta`$. Then $`\|\widehat b-b\|_\infty\le(l+1)\eta`$ and $`\|\widehat\mu\|_1\le1+\eta`$. The score $`y=\widehat A-\widehat\mu\,\widehat b`$ has

```math
 \|x-y\|_1\le \eta+(1+\sqrt l)\eta+(1+\eta)(l+1)\eta \le\tau/2.
```

No nonnegativity of the rounded rows is necessary. Exact comparison of this dyadic score is polynomial in $`N,q,R,l,\log(1/\tau)`$ and the bit sizes of the previous test values. Matrix products can use a common denominator of exponent at most $`(N+1)B`$, with at most another $`O(N\log(R+1))`$ bits for summation growth. The descriptions cost $`O((NqR^2+R+l)(B+1))`$ bits apart from shared references to prior features. Use dyadic coefficient rounding with $B$ bits as well. Each new sign is evaluated on the same suffix as its predecessors, so a list built this way needs only one evaluation of each earlier node per suffix. This assumes any initial features are themselves available at the required cost. It does not speed up an arbitrary expensive given evaluator.

## Approximate law and rare-prefix control

Suppose instead that $`\mathrm{TV}(P,Q)\le \zeta\le1`$ with $Q$ of ordinary ranks at most $R$. Keep $u,b$ and the defect from the original law. Extend $u$ by zero outside its support. Clip both scalars to $`[-H,H]`$, writing $`u_H,b_H`$, with $`H\ge1`$. Use the score

```math
 y_0(w)=\sum_z u_H(z)Q(z,w)-Q_W(w)b_H(w).
```

On the true law the two clipping costs are bounded by the second moments divided by $H$. The change of law costs at most twice the counting error times $H$. Hence

```math
 \|x-y_0\|_1\le 5/H+4H\zeta .\qquad (3)
```

Round the two contracted rows after dividing the first by $H$, using (2) with $`\eta=\tau/[16(H+l+2)]`$, and clip the rounded affine form at the same $H$. Clipping is nonexpansive. The additional error is at most $`2H\eta+(1+\eta)(l+1)\eta\le\tau/2`$. Choose a power of two $H$ in $`[1/\sqrt\zeta,2/\sqrt\zeta]`$ for positive $`\zeta`$ to lose at most $`26\sqrt\zeta+\tau`$ in defect by (1). One may first increase $`\zeta`$ to at least $`\tau^2`$ to keep bit costs polynomial in $`\log(1/\tau)`$, paying $`O(\tau)`$ extra. With no approximation use the preceding unclipped construction.

The two clippings have different jobs. At a prefix of mass $`2^{-2k}`$, a direction supported there can have value $`2^k`$ with unit norm. Moving $`2^{-k-1}`$ more mass there can change its untrimmed contraction by $`1/2`$, even on a deterministic suffix. This tests the contraction step for arbitrary unit directions. It does not claim this direction must arise as a normalized regression defect.

For separate fits of nonnegative rank $r$ at all proper cuts with aggregate TV error $a$, [the checked amplitude approximation](../information-dec20/i20-check-nonnegative.md) at `8ca1cfdc3` supplies a squared-amplitude law of TV error at most

```math
 \sqrt{2a}+(D+1)^{-1/4}\sqrt{Nr}(1+2^{r/2}).
```

The amplitude has cut ranks at most $D$, so its squared modulus has ordinary ranks at most $`D^2`$ by expanding both factors. Real and complex ranks coincide for the resulting real matrix. Choose $D$ polynomial in $`N,2^r,1/\tau`$ so the second term is at most $`\tau^2`$. Thus the witness loss is $`O(a^{1/4}+\tau)`$, using only the trivial defect bound for errors above one (the conditional expectation term has norm at most one and the fitted term at most two by the directional bounds). There is no comparable learner guarantee asserted here.

## Parent thresholds and remaining search

At the [validation interface](j20-rank-posterior.md#arithmetic-and-cost-of-the-correction-interface) a measured violation above $`7\delta/4`$ with error at most $`\delta/4`$ implies true norm above $`3\delta/2`$. Take $`\tau=\delta/8`$ in the **exact** construction and estimate the replacement defect on fresh data to within $`\delta/16`$. Its estimate exceeds $`5\delta/4`$. The extra precision is a constant factor. The direct validation may still form the original adjacent test and call existing lists on its few shifted arguments. That test is never installed in the list.

The dyadic descriptions can be enumerated, but their count can be exponential in the bit bound. Validation of a given candidate does not find the unknown prefix contraction or suffix spaces. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) allow a conditional draw at a chosen history. A single sibling at a predetermined cut of a new random word cannot supply repeated observations of a specified rare prefix at that cost. No search reduction from their result is used.

[Python](j20-synth-witness.py) exercises 60 two-row products with ordinary numerical bases and exact integer multiplication of rounded factors, including empty and duplicated feature lists, 512 exact rare-prefix controls through mass $`2^{-1024}`$ and 867 sign comparisons. [Lean](j20-synth-witness.lean) checks the pointwise and summed estimates in (1), the rounding induction step and the clipping tail at trust zero, using only `propext`, `Classical.choice` and `Quot.sound`. The matrix, regression and cost arguments are handwritten. Independent verification and priority remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-witness"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
