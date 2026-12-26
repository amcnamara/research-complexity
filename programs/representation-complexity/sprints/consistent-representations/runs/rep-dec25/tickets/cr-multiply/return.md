# Products of the rank-three blocks admit polynomial compatible squares

TIMING · `rep-dec25/cr-multiply` · 26 December 2026 UTC · [simulation and witness](../../../../../../OBLIGATIONS.md) · candidate

**Yes for every positive block count and every admissible graph.** The product of $k$ consecutive-root tables on disjoint sets of $n$ bits has an exact pointwise sum of compatible real squares with total expanded edge size $`(kn+2)^{O(1)}`$. One tree grouping the blocks suffices. The bound uses real parameters with no precision or construction-time requirement. It allows sharing but even compiling the output squares separately works. Independent review remains open.

There is a cost to this consistency. On **every** tree the joint ranks of **any** exact vector sum to $`\Omega(kn\log n)`$, even if the blocks are interleaved and output length is unrestricted. The nearby control product has identical ordinary ranks at every partition and costs $`O(kn)`$ compiled edges. The lower bound for the consecutive-root product is polynomial.

## Decision and proof

The initial alternatives were a matrix acting by a scaled isometry on each block or an obstruction from multiplying the single-block rank costs. **Change the composition rule.** A scaled isometry for the whole block is unnecessary. Use four-square composition only for a family of modified factors. One correction in each term then suffices for exact equality. The direct rank test gives additive costs on a cut, compatible with this construction.

| Evidence | Step | Revision on main |
|---|---|---|
| [Product rule](product.md) | Interpolate the derivative of a product. Correct a single block per term with nonnegative weights. | `776178a1a49ddb858ffdd5b81be26f39777dfe18` |
| [Conditional parity bounds](filter.md) | Certify small values on every mismatch by coding and a sparse walk. Account for every square. | `a0287f771f3359361f872070f809adfaa3ac668d` |
| [Block construction](block.md) | Convert the bounds into the required correction, including the large block-count regime. | `fdf5bbace597534cce8311ef66ed965fb9704cd3` |
| [Arbitrary cuts](ranks.md) | Lift the simultaneous row grid with separate positive scales and count connected components once. | `b912cf654c903aa99a965242ea996d86fba44dd6` |

Write $`x=LD`$, $`L=2^n`$, with the signed octal digits of [the original block](../cr-rank-three/gap.md) at `b27044fea40b3f781ea15dd55e58df982d42d57f`. Its source is polynomial-size monotone with polynomial-bit parameters. On a tree grouping the blocks the product has ordinary ranks at most three. Set $`R=64k^4`$. In the main regime we find two pairs of signed real functions with squared norms $A$ and $B$ satisfying

```math
A-B=1+8x(x-1),\qquad A-RB=\sum_{\ell=1}^{M}c_\ell^2 .
```

The free function in the pairs is a short sum of parity signs. It equals one on digit equality. The certificates prove a small enough error on mismatch **as explicit squares** even after multiplication by $`x^2`$. The positive gap $L$ pays for the remaining constant error. If $k$ makes this insufficient, $`2^n`$ is already polynomial in $`kn+2`$ and block tabulation suffices.

For the first case, at each of $k$ interpolation nodes use the four entries of $`A+t_iB`$ on ordinary blocks. At one distinguished block use the $M$ corrected entries and the two entries of $B$, scaled as in [equation (3)](product.md#distribute-each-derivative-over-blocks). Multiplying the four-entry lists costs a constant number of operations per join on one fixed outer tree for each entry at the distinguished block. Only the distinguished block uses a long list. All terms and coefficients are fixed before the inputs are observed.

## Uniform cost check

Use $`b=2m`$ flags, $`m=64h`$ digits and $`n=130h`$ bits per block. With the notation of [the filter](filter.md), set

```math
S=2+b+t+q^{r+1}+q^a+258^t .
```

Here $a$ is the line dimension, $q$ the field size, $r$ the number of axes and $t$ the walk length. The choice $`56mR\rho^t\le1`$ with least positive $t$ gives $`t=O(\log(kn+2))`$ for fixed $`\rho\lt1`$. Because $`r\le a`$ and $`a\log a=O(\log(b+2))`$, $S$ is polynomial in $`kn+2`$ with an absolute exponent.

* For a given flag, the line tests use at most $`r q^r q^a`$ tuple squares and a constant number of extra terms for the mask mean. Each tuple expands in at most $`q^a`$ signs. A walk coordinate expands in at most $`258^t`$ signs, counting both the possible steps and the two terms of a mask. The average $Z$ therefore uses at most $`S^2`$ signs.
* One contraction step for one flag uses at most $`O(S^4)`$ squares. This allows $`S^3`$ line tests times $S$ masked coordinates, all pairs of coordinates and a fixed positive semidefinite form. Each amplitude uses $`O(S^2)`$ signs. Time summation and all flags cost two further factors of $S$. For the opposite inequality enumerate at most $`S^2`$ walks with $`O(tb+1)`$ terms each for prefixes, parities and variance.
* The local digit tests and pair differences introduce $`O(m^2)`$ further squares. Each local multiplier has constant separable length. Forming $`xZ`$ uses $`O(S^3)`$ separable terms. Thus one may take $`M=O(S^6)`$ and scalar edge bound $`E=O(n S^3)`$, including the four entries of the two pairs. Tabulation on a 65-bit group contributes an absolute constant.

The **same vector** has at most $`4k^2(M+2)`$ real outputs and joint rank at most $`O(k^2(M+2)(E+1))`$ at each edge. No output needs more than $`O(k(E+1))`$ edges before squaring. The separate self-products plus the final sum cost

```math
O\big(k^4(M+2)(E+1)^2\big)=O(k^4 n^2 S^{12}).
```

The tabulation case uses one scalar amplitude formed by multiplying the block roots, with $`O(kn2^n)`$ edges and rank at most that order on each edge, followed by one compiled square. This branch applies only if $`2^{2n}\lt20Rt`$. The estimates are structural. The spectral estimate gives a large polynomial degree.

## What the comparison changes

* The [single-block reflection](../cr-rank-three/gap.md#opposite-parity-supplies-the-upper-bounds) gives polynomial lists. Multiplying them literally raises their length to the power $k$. The [two-component control](ranks.md#every-tree-and-the-control) avoids that operation by complex multiplication. The present correction handles the consecutive-root modification even though one rank contribution per split block is unavoidable.
* The [signed bit-translation restriction](../cr-build/labels.md) at `9710b9a50d7d03281abdee22ad5db5d66bb278a7` forces at least $`2^{(N-2)/2}`$ occupied outputs on its raw path test with $N$ choices per factor and $N$ factors. Even there [changing the lists](../cr-build/lift.md#an-exact-change-of-lists) at `920affd4871ad26e48b977431fb8a757bc85bc3e` defeats the restriction. The rule here never labels all paths of the single-block decompositions by translations. A lower bound on that method has no implication for the current witness.
* The [fixed-bond conversion](../cr-joins/review.md) at `c81ba0cdc223e095732b1c2371513354502855a9` has exponent depending on nonnegative bond. Any nonnegative tree representation here needs bond $`\Omega(n)`$ at some edge on every tree. Otherwise the cut bond gives a smaller nonnegative factorization and hence a smaller joint rank at **that cut** by taking square roots of the two sides term by term. The [rank bound](ranks.md) applies to vectors even on a single prescribed cut. Ordinary output rank three on a block tree cannot be substituted for nonnegative bond.
* The [scoped comparison](../cr-scope/scope.md) at `53fe687748feab72029df70c98ab5ecc5ab58c3d` fixes the edge convention and the unrestricted target. The product here is strictly positive and varies over the cube. Support alone distinguishes none of its values.

## External scope and next decision

[Loconte, Mengel and Vergari, Definitions 1–4 and Section 6, Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) ask for the general polynomial conversion. This result excludes one candidate obstruction from that question if verified. The first missing implication for extending this particular method is a way to obtain short pairs **and** a certificate of the stronger inequality at the required scale on a common tree for general factors. Ordinary ranks give neither a construction of these data nor a price for repeating it through arbitrary sums and products. Necessity of the pairs is also unknown.

**Recommendation.** Check the affirmative proof independently, especially the two conditional filter certificates, the weight signs in the product identity and the output costs. Retire literal multiplication of the single-block list as an obstruction for this family. A distinct test of the method would remove the large digit spacing while keeping the nonnegative source and unrestricted block count. The tabulation fallback currently uses $`L=2^n`$.

**Prior work.** [Ben-Sasson and Sudan, Theorem 2.7 and following discussion](https://arxiv.org/pdf/cs/0408066#page=6) give high tensor powers of codes. [Jeronimo, Srivastava and Tulsiani, Sections 1.1–1.2](https://arxiv.org/pdf/2311.02263#page=3) use distance certificates in decoding. [Expander hitting](https://people.seas.harvard.edu/~salil/cs225/spring07/lecnotes/lec8.pdf#page=2), [four-square composition](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/c/5162/files/2018/06/Constructions-1jdsyms.pdf), [Chebyshev identities](https://dlmf.nist.gov/3.11#ii) and [Milnor's Theorem 2](https://www.math.uchicago.edu/~shmuel/QuantCourse%20/Milnor%2C%20betti%20numbers%20of%20real%20varieties.pdf#page=1) are ingredients. The steps needing assessment here are the size bounds on parity certificates in the original bits, derivative interpolation with a single exceptional list, their use for these tables and simultaneous treatment of many row grids.

The local lexical, semantic and citation screen included compatible squares, product codings, walk and distance certificates, and rank variants. The S2AG CS v2 snapshot is dated 10 November 2026, Crossref to arXiv July 2026, and arXiv metadata through 25 December. I compared records under `arXiv:2408.11778` and `10.1609/aaai.v39i18.34100`, `cs/0408066` and `10.1002/rsa.20120`, and `2311.02263` and `10.1109/FOCS57990.2023.00102`. The first pair has 33 incoming items each in the dated OpenAlex views on 26 December. The AAAI DOI alone did not resolve to a local S2AG record. The code product paper has no outgoing S2AG entries in this snapshot. The cited theorem locations use the preprints. Recent web and local checks leave proceedings variants, unindexed works and priority unresolved.

## Verification

All four scripts passed with Python 3.14. All 17 local lemmas passed with Lean 4.19.0 at trust zero and warnings treated as errors. Each note gives its commands, inputs, axiom reports and verification boundary. In particular the small three-block list evaluation uses rounded arithmetic and grouped losses. Polynomial size, exact interpolation, code and walk estimates, and the rank comparison require the hand proofs. This is a candidate result with no claim of independent confirmation.

| Check | Local evidence |
|---|---|
| Product | [Lean](Product.lean) and [Python](product.py) for the product rule and norm identity |
| Filter | [Lean](Filter.lean) and [Python](filter.py) for the mask, step and loss calculations |
| Block | [Lean](Block.lean) and [Python](block.py) for the digit and correction identities |
| Joint ranks | [Lean](Ranks.lean) and [Python](ranks.py) for separation and interleaved column tests |
