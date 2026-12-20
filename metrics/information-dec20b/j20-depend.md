# The mean log odds criterion fails at every even order above two

DEPEND · Family 442 · 20 December 2026 · Start `e27decdfb`. [The cubic argument](../information-dec20/i20-depend-cubicmean.md) at `cb2e8571e` is under separate review. The even-order target and its resampling obstruction are due to [SYNTH, equation (2)](../information-dec20/i20-synth-thinning.md) at `4321fa4d8`. That record already suggests approximating its central slices. Here we verify the mean condition and give a positive quadratic mixture with a uniform likelihood guarantee. The odd-order control extends [the cubic population obstruction](../information-dec20/i20-synth-countmean.md) at `da8d0a0e3`. Author derivation. Independent verification and priority open. Class obligations unchanged.

## Decision

For every fixed **even** $`d\ge4`$ there are positive laws $`P_n`$ on $n$ visible bits with multilinear log density of order $d$ such that

* Every coefficient of order $d$ has the same fixed nonzero magnitude, so any matching of $`\lfloor n/d\rfloor`$ disjoint sets works. With fixed positive probability even the full conditional rows on all these sets have a common fixed floor.
* The true mean absolute singleton log odds is bounded, even with a uniform exponential moment at every fixed linear exponent.
* For every fixed $`\epsilon\gt 0`$, a mixture of a bounded number of positive **quadratic** laws gives $`\max_x P_n(x)/Q_n(x)\le1+\epsilon`$, uniformly in $n$. The target family may be fixed before choosing $`\epsilon`$. For a prescribed tolerance one can instead choose the family to make one quadratic component suffice.

This disproves the proposed extension to every fixed order, including against competitors restricted to pairwise interactions. The only hidden variable is the mixture label. All coefficients, normalization, label probabilities and sampling randomness are free. The ratio bound implies $`\sum_xP_n(x)^2/Q_n(x)\le1+\epsilon`$ and $`\mathrm{TV}(P_n,Q_n)\le\epsilon/(1+\epsilon)`$ by summation and overlap.

## Centered counts

Set $`c=\lfloor n/2\rfloor`$, $`t=|x|-c`$, $`a=2^{-L}`$ for a fixed integer $`L\ge1`$. Use weights on individual words

```math
u(t)=a^{t^d},\qquad P_n(x)=u(t)/Z_u,\qquad Z_u=\sum_x u(|x|-c). \qquad (1)
```

The mixed forward difference of order $d$ of $`\log u`$ is $`d!\log a`$ on every set of $d$ sites, since only terms choosing each of the distinct bits once survive. The conditional normalizer cancels. Writing $`B=\binom nc`$, we have $`Z_u\ge B`$ and $`\Pr(t=j)\le a^{j^d}`$ by maximality of $B$. Thus $`\Pr(t=0)\ge(1+2a/(1-a))^{-1}`$. On this event every conditional entry on $d$ sites is at least $`2^{-d}a^{d^d}`$ since changing all $d$ bits shifts the count by at most $d$. By fixing $L$ large we may place the common strong-row mass above any prescribed tolerance below one.

Let $`\ell_i`$ be the log odds at bit $i$ given all other bits. On a word of count offset $t$, its magnitude is bounded by $`d|\log a|(|t|+1)^{d-1}`$ by differencing (1). For every fixed $`\lambda\gt 0`$,

```math
\mathbb E_{P_n}\exp(\lambda\max_i|\ell_i|)\le \sum_{j\in\mathbb Z}a^{j^d}\exp(\lambda d|\log a|(|j|+1)^{d-1})\lt \infty . \qquad (2)
```

This is uniform even for the maximum at a sampled word. It permits large logits on unlikely exteriors. The [adjacent-count example](../information-dec20/i20-depend-order.md) at `d183167ef` instead pays for large logits on typical words. The Hessian of (1) after multilinear reduction is no longer affine. The four-copy reduction of the cubic proof cannot apply directly. In particular the sum at opposite displacements retains fourth-degree interactions.

## Quadratic upper weights

First set $`v(t)=a^{t^2}`$. On integer offsets $`v\ge u`$, with equality at $`0,\pm1`$. Summing over all feasible offsets gives

```math
0\le Z_v-Z_u\le 2B\sum_{j\ge2}a^{j^2}\le 4B a^4 .
```

Consequently $`P_n/(v/Z_v)\le1+4a^4`$ pointwise. This already precludes an exponential lower bound at fixed positive overlap.

Now keep $L$ fixed and choose an integer $`R\ge2`$. Take the following sum of $`2R`$ unnormalized positive quadratic components,

```math
v_R(t)=a^{R^d-R^2+t^2} +\sum_{|j|\lt R} a^{j^d+R^d(t-j)^2}. \qquad (3)
```

For $`|t|\lt R`$ the term $`j=t`$ gives $`u(t)`$. For $`|t|\ge R`$ the first term dominates $`u(t)`$ since $`s^d-s^2=s^2(s^{d-2}-1)`$ is increasing for $`s\ge1`$. Each term represents a pairwise law on normalization since a squared shifted count is quadratic on bits. Normalize the entire sum, equivalently mix by the separate partition functions divided by their sum.

To check the cost, the terms with $`j=t`$ contribute at most $`Z_u`$. The remaining terms in the sum cost at most

```math
B\sum_{j\in\mathbb Z}a^{j^d}\,\sum_{h\ne0}a^{R^d h^2} \le 3B\cdot\frac{2a^{R^d}}{1-a^{R^d}}\le 6B a^{R^d-R^2},
```

since $`a\le1/2`$ and $`R\ge2`$. The common first term costs at most $`3B a^{R^d-R^2}`$. Thus after normalizing,

```math
\max_x\frac{P_n(x)}{Q_n(x)}\le\frac{Z_{v_R}}{Z_u}\le 1+9a^{R^d-R^2}. \qquad (4)
```

This yields the fixed-error conclusion even for the worst ratio. It also rules out an exponential count requirement for exponentially small TV error here by taking $R$ of order $`n^{1/d}`$.

## Why odd orders need a different test

Fix odd $`d\ge3`$. Suppose a binary log density of degree at most $d$ is invariant within each of a fixed number $p$ of populations of sizes $`m_j\ge\gamma n`$. Assume the mean absolute singleton log odds over a uniform site and true word is at most $C$. Then **every coefficient of order $d$ is $`O(1/n)`$**. The populations can also be a fixed collection of this size with arbitrary additional visible sites outside, for coefficients entirely inside the collection, provided permutation invariance holds for every fixed exterior.

Indeed write the log density as $`F(k,z)`$ in the counts $k$ and the exterior $z$. Invariance groups multilinear monomials into products of count binomials. Thus at fixed $z$ the polynomial in $k$ has degree at most $d$, and its homogeneous part $H$ of degree $d$ is independent of $z$ because a term of degree $d$ inside uses all its degree already. Write $`D(k,z)=\sum_i|\ell_i|/n`$.

First, with probability at least $`3/4`$, both bit values in every population occur at least $`\eta n`$ times for some fixed $`\eta\gt 0`$ and all sufficiently large $n$. For a uniform site in a population of size $m$, write $X$ for the bit, $U$ for the number of ones at the other sites of this population. Then for any $`M\gt 0`$ and integer $`r\ge0`$,

```math
\Pr(U+X\le r)\le C/(\gamma M)+(1+e^M)(r+1)/m .
```

Markov gives the first term. On $`U\le r`$ and $`|\ell|\le M`$ the conditional chance of one is at least $`1/(1+e^M)`$, whereas $`\Pr(X=1,U\le r)\le(r+1)/m`$ by uniform selection. Apply this to both values, first choosing large $M$ then small $`\eta`$, and union bound.

Second, on a subset of this interior event of probability at least $`1/2`$, **all** increments in a fixed forward count grid of side $d$ around the sampled point are bounded by a common constant. To see this iterate at distances $`h=0,\ldots,pd`$. For a fixed nonnegative integer shift $v$ of coordinate sum $h$, suppose all earlier visited points have $D$ bounded by constants chosen at their steps. Every step from such a point has bounded log density increment, since at least $`\eta n/2`$ sites can make it and each contributes the absolute increment to $`nD`$. The adjacent binomial multiplicity ratios are bounded above and below by constants on this enlarged interior. Consequently the probability of the starting count and exterior is at most a fixed multiple $`A_h`$ of the probability at $`(k+v,z)`$, using any shortest forward path. The translation is injective. The probability of a first failure $`D(k+v,z)\gt M_h`$ on these starts is thus at most $`A_h C/M_h`$. At $`h=0`$ use $`A_0=1`$. Choose the finitely many thresholds successively to lose at most $`1/4`$ in total. This proves the assertion, including for exteriors of very small marginal probability.

Choose one such point with $`-F(k,z)\le4n\log2`$ by the entropy bound. Interpolate $`F(k+v,z)-F(k,z)`$ on $`\{0,\ldots,d\}^p`$ by the fixed tensor product Lagrange formula. Every coefficient is bounded by a constant independent of $n$. The part of degree $d$ is still $`H(v)`$. For $v$ in this same grid and $`h=\lfloor\eta n/(2d)\rfloor`$, both shifts $`k\pm hv`$ are feasible. Since log probabilities are nonpositive and $d$ is odd,

```math
\pm h^d H(v)\le 4n\log2 + O(h^{d-1}) .
```

Hence $`H(v)=O(1/n)`$ on the grid and therefore coefficientwise by another fixed interpolation. Mixed differences of order $d$ only see this homogeneous part and multiply the relevant coefficient by fixed factorials. This proves the obstruction. It is sharp in this population model. For two equal populations of even size $m$ with centered counts $`u,v`$, take log weights $`-u^{d-1}-v^{d-1}+u^j v^{d-j}/m`$ for $`0\le j\le d`$. The last term in absolute value is at most half the sum of the two powers by $`|u|,|v|\le m/2`$. The central multiplicity is maximal, giving summable tails and bounded mean logits by differencing. The indicated mixed coefficient is $`j!(d-j)!/m`$.

This separates the count mechanism by parity. The unrestricted odd-order implication for $`d\ge5`$ remains open here. Reopening it requires either a mechanism outside fixed macroscopic counts or a way to bound the higher terms surviving the replica reduction.

## Comparison and reproducibility

The [higher-order Curie–Weiss model of Mukherjee, Liu and Bhattacharya, equation (1.1) and Theorem 2](https://arxiv.org/pdf/2403.14122v1) studies magnetization under a positive coefficient scaled by $`n^{1-d}`$. Its fluctuation theorem does not give the integer-width negative count penalty here. We use the finite count comparison directly. The local archive already contains the even law and the slice suggestion in the SYNTH handoff above. No separate novelty claim is made for either.

[Lean](j20-depend.lean) verifies the outer quadratic comparison, the normalization arithmetic and the opposite-sign height inequality under Lean 4.19.0 with trust zero and standard axioms. [Exact tests](j20-depend.py) include 606 slice envelope comparisons, 356 logit bounds, 93 even contrasts and 162 odd mixed differences. The estimates for moments, selection of an interior grid and interpolation are handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
