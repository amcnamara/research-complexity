# Independent verification of the even-order energy threshold

CHECK · family 442 · `j20-check-energy` · 20 December 2026 · start `d193427f9`

**Confirmed** [DEPEND](j20-depend-energy.md) at `0b3f4b620`, (1)–(3). Fix even $`d\ge4`$. Assume a positive law on $n$ visible bits of multilinear log degree at most $d$, total true mean absolute singleton log odds at most $`Cn`$ and $`r\ge\alpha n`$ disjoint size-$d$ sets with top coefficients of magnitude at least $b$. Inside their union, suppose the sum of squares of degree-$d$ coefficients meeting multiple matched sets is at most $`C_1 n`$. For fixed positive constants and whole-word overlap at least $`a_0\gt0`$, visible log degree below $d$ requires exponentially many mixture labels. Only that label is hidden. Graphs, interactions across blocks, strengths, computation, sampling coins and precision are free. Limits follow by approximation at half the overlap. The scale is sharp as a uniform criterion over families with fixed constants. It gives no converse for an individual law above the scale.

I had reviewed [the odd-order proof](j20-depend-odd.md) at `aa963e486` in [the earlier check](j20-check-odd.md) at `e1dcbf525` and the collective examples. Exposure here was to the title and ticket before freezing the risks of a biased mask, too few rows, unbounded lower terms and slow energy divergence. I reuse the parity-independent parts of that check. My additional tests fix a single mask using the actual word law and construct a different reversible word by successively canceling polynomial powers.

## A section with small remaining energy

Suppose $`\log K=o(n)`$ along a violating subsequence for $K$ labels. Use the entropy section in the earlier check. For clarity, with all unmatched bits pinned, let $`g_m`$ be the expected conditional entropy per remaining block for a uniform $m$-subset of matched blocks, using the target law. The expected total correlation per remaining block is $`(m-1)(g_m-g_{m-1})`$ by removing a uniform remaining block first in the chain rule. The increments sum to at most $`d\log2`$. Thus for some $`1+\log K\ll m\ll r`$ the expected total correlation is $`o(m)`$ by harmonic averaging. Here $`u\ll v`$ means $`u/v\to0`$.

Sample the mask first and then pins from the normalized common part. Every top crossing term needs at least two designated matched blocks free, so the expected surviving squared sum is at most $`C_1 n m(m-1)/(r(r-1))=o(m)`$. The mask distribution is unchanged. Pinning terms using even one outside site drops their degree, and pinning any lower interaction keeps it below degree $d$. Thus the additional nonnegative budget can be included in the earlier simultaneous section selection.

Specifically, the common law conditional on pins has mean divergence $`O(1)`$ to the conditioned proposal and $`o(m)`$ to the product of the conditioned target block marginals. The second estimate costs at most the target total correlation plus one binary entropy, divided by overlap. The target total correlation and sum of true mean logits on the section have respective bounds $`o(m)`$ and $`O(m)`$ by common-part domination. After Markov selection, the [product inequality](../information-dec20/i20-mix-order.md) against the conditioned competitor forces vanishing marginal contrasts on a positive fraction of the blocks with a common marginal floor, as verified in the earlier check.

Use that check's activation with acceptance equal to the floor divided by the letter marginal, and retain a fixed positive fraction of active letters. This changes internal coefficients by subtracting marginal log weights. It cannot increase crossing energy, even for an unusual supported environment. The resulting $`N=\Theta(m)`$ letters have conditional entropy deficit $`o(N)`$ relative to uniform in mean given the environment, tight log ratios at a uniform index, internal top coefficients $`|T_i^*|\ge b/2`$ and crossing energy $`o(N)`$. This is the actual activated law, with the pins and activation data in the environment.

## One mask chosen before seeing the word

For a nonempty proper subset $S$ of the queried block $i$, put $`h=d-|S|`$. The alternating difference $`f'_{iS}`$ of the log row at zero is a tight exterior polynomial of bit degree at most $h$. Only its degree-$h$ part matters. Group those monomials by their exact support $U$ in exterior blocks, writing $`c_{iSU}(X)`$ for their summed values at the sampled word $X$. Every group has at most $`2^{dh}`$ terms, and each top coefficient occurs for at most $d$ queried blocks.

Give all blocks independent fair signs $`z_j`$, leaving positive sites free. Subtract

```math
e_{iS}(X,z)=\sum_U c_{iSU}(X)\prod_{j\in U} z_j
```

from the field at every free site. All highest terms with entirely free support cancel as polynomials. Every other highest term loses a bit on pinning. Thus the corrected field has degree at most $`h-1`$ in unpinned bits. At each **fixed** environment and word,

```math
\mathbb E_z\sum_{i:z_i=1}\sum_S e_{iS}^2=\frac12\sum_{i,S,U} c_{iSU}^2\le \frac{d\,2^{d(d-1)}}2 E_{\rm cross}^* .
```

Indeed the query is absent from its exterior supports. Distinct sets have nonempty symmetric difference, so the product of their characters has mean zero. Compare [O'Donnell, May 2021 edition, Parseval's theorem](https://arxiv.org/pdf/2105.10386#page=25). Squaring **after grouping** handles multiple bit monomials sharing a block support. No independence of word coordinates was used.

Average over the actual word and environment. Since at least $`N/3`$ sites are free with probability tending to one, a deterministic mask with at least this many free sites has expected summed error $`o(N)`$. Choose it from the law alone. Revealing its pins keeps the remaining mean deficit at most the original one by chain rule. A uniform surviving query inflates any average tail bound by at most three. The corrected polynomials are therefore tight and equivalent to the original fields in probability. The argument leaves arbitrarily large lower coefficients intact. Subsequent independent uniform restrictions preserve the equivalence because a uniform retained query remains uniform on the preceding system after averaging. The parent's random subsampling step similarly costs at most $`p/(M\Pr(\mathrm{success}))`$ times the sum of the conditional error bounds in (7), by bounding each retention indicator by the original free indicator.

## A different word for extracting the full displacement

Use (5), (6), (10) and (11) of the [substitution argument](j20-depend-odd.md#substitution-lemma), with the reduced exterior fields just obtained. The letter ratios still come from the true log rows. Tightness transports equivalence through physical overwrites, and the short-record estimate ensures the same for virtual readings. The known internal coefficient is fixed by every move.

Write $`A_t`$ for the invertible move on formal height and recorded fields at letter $`t\subseteq[d]`$, $`D_S`$ for its nonempty alternating difference and $`D=D_{[d]}`$. A product of two or more differences of total weight at least $d$ kills the height. The rightmost difference with index $S$ gives the virtual reading of $`f'_{iS}`$. If $S$ is full the next difference kills this known coefficient. Otherwise the remaining cost exceeds $`d-|S|-1`$, so the substitution lemma gives zero. The first suffix reaching that threshold suffices, within length $`2d+6`$ in substitutions. As in the earlier check, take the span of height and all difference products of weight at most $d$ applied to it. Multiplication on the left stays in the span. Every product of length at least two and weight at least $d$ is zero as an operator there, by appending the product defining a spanning vector. In particular $`D^2=0`$. Finite geometric inverses agree with the actual inverse moves there.

For an integer $k$, in any fixed order form

```math
W_1(k)=\prod_{t\subseteq[d]} A_t^{(-1)^{d-|t|}k}.
```

This is a polynomial in $k$ of degree at most $d$. Expand powers of $`I+(A_t-I)`$ by the finite binomial formula, also valid for negative integers. Each coefficient of degree $j$ uses products of weight at least $j$, because $`A_t-I=\sum_{\varnothing\ne S\subseteq t} D_S`$. The linear coefficient of the product is the alternating sum of the finite series $`\log A_t`$. In an ordered monomial $`D_{S_1}\cdots D_{S_l}`$ the alternating sum removes the term unless the union of the sets is full. All survivors of length at least two then vanish by the preceding operator identity. The only linear coefficient left is $D$.

For $`j=2,\ldots,d`$ use actual group words

```math
W_j(k)=W_{j-1}(k)^{2^j}W_{j-1}(2k)^{-1}.
```

If the previous word is $`I+c kD+k^j B`$ modulo $`k^{j+1}`$, then products between the displayed nonconstant terms vanish in this quotient, including the linear square. The new word is $`I+(2^j-2)c kD`$ there. No commutation of different moves is needed. The degree bound persists since every new word is still a finite product of the original signed powers at integer multiples of $k$. Thus exactly

```math
W_d(k)=I+kD\prod_{j=2}^d(2^j-2).
```

This comparison of polynomials is in the operator space modulo vanishing errors, at fixed $d$. The multiplier $`c_*`$ given by the product is positive. On the height the two signs of $k$ yield increments $`\pm k c_* T_i^*`$. Choose fixed $`k\gt0`$ with $`L=\exp(kc_*b/2)\gt2`$. The sum of the two exponentials capped at $L$ is at least $L$ pointwise on these representatives. Each has upper limiting expectation at most one by (11), which applies to every fixed finite word. This contradiction establishes the lower bound.

## Sharpness and verification boundary

Given any $`a_n\to\infty`$, choose $`\ell=\lfloor\min(\sqrt n,a_n^{1/(2d)})\rfloor`$ for large $n$. Use [centered count cells](j20-depend.md) at `4b31116fe` of length $`\ell`$ with mass proportional to $`2^{-(|x|-\lfloor\ell/2\rfloor)^d}`$, and fair leftover bits. The central binomial coefficient bounds each offset mass by $`2^{-j^d}`$. The one-site change is bounded by $`d\log(2)(1+|j|)^{d-1}`$, uniformly integrable in each cell. This bounds summed expectations as required, without needing a bound on the maximum across all cells. There are $`(1-o(1))n/d`$ disjoint full interactions of magnitude $`d!\log2`$. The squared top sum is $`O_d(n\ell^{d-1})=o(n a_n)`$. No monotonicity of the multiplier is required.

There are at most $`(\ell+1)^{\lfloor n/\ell\rfloor}`$ count vectors. On each vector the law is uniform. The negative sum of squared deviations from the specified cell counts is quadratic, vanishes on that fiber and is at most minus one outside. Scaling it by $`n\log2+\log(2/\epsilon)`$ bounds outside mass by $`\epsilon/2`$ for every vector even with a singleton fiber. Mixture with the true vector weights gives the desired whole-word TV at log count $`o(n)`$. This disproves a uniform superlinear extension for some fixed admissible constants.

[Python](j20-check-energy.py) verifies the conditional sign identity on 1,008 crossing sets with repeated supports, all 64 masks and 15 correlated words, then tests the ordered word and inverse on noncommuting integer matrices at orders 4, 6 and 8. The displacements are 168, 312480 and 10000609920. [Lean](j20-check-energy.lean) checks the noncommutative cancellation in the truncated quotient with the displayed zero products supplied. Trust zero, standard axioms. The parent replays passed. The section, substitution input, polynomial interpretation and asymptotics are hand arguments. Reopen on a failure of those inputs or a surviving product of total weight at least $d$ and length at least two. No priority claim or external tilt test.

```sh
python3.13 -B metrics/information-dec20b/j20-check-energy.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-energy.lean)
```
