# A sharp energy threshold for even-order mixture costs

DEPEND · Family 442 · j20-depend-energy · 20 December 2026 · start `44fae72f3`. Uses the [substitution lemma and reversible moves](j20-depend-odd.md) `aa963e486` with [independent review](j20-check-odd.md) `e1dcbf525`. Compare [centered counts](j20-depend.md) `4b31116fe`, [the local residual test](j20-depend-odd-cylinder.md) `86f506536` and [polynomial prediction](j20-synth-restrict.md) `c38b91760`. Author proof. Independent review of this extension and literature priority open. No class obligation changes.

## Threshold

Fix even $`d\ge4`$ and positive $`\alpha,b,C,C_1,a_0`$. On $n$ visible bits let $P$ be positive with multilinear log density $H$ of degree at most $d$ in zero-one coordinates. Write $`T_A`$ for its coefficient on the set $A$. Assume

```math
\sum_j \mathbb E_P |\partial_j H|\le Cn,\qquad |T_{B_i}|\ge b\quad(1\le i\le r),\qquad r\ge\alpha n \qquad (1)
```

for disjoint $d$-sets $`B_i`$. The derivative is a singleton log odds on the actual exterior. Add the condition

```math
\sum_{|A|=d}T_A^2\le C_1 n. \qquad (2)
```

In fact it suffices in (2) to count only sets contained in the union of the matched blocks and meeting at least two blocks. No energy bound on lower orders is required. Then every mixture $Q$ of $K$ visible laws of log degree at most $`d-1`$ satisfies

```math
1-\mathrm{TV}(P,Q)\ge a_0\quad\Longrightarrow\quad \log K=\Omega_{d,\alpha,b,C,C_1,a_0}(n). \qquad (3)
```

Cross interactions and strengths in every competitor are unrestricted. Only the component label is hidden. Randomness, precision and computation are free. Limits follow by positive approximation with half the overlap.

For every diverging multiplier $`a_n`$, replacing the right side of (2) by $`n a_n`$ already allows examples with $`\log K=o(n)`$ at every fixed positive TV error using only pairwise components. Thus linear growth is the sharp uniform scale for this particular criterion. This does not classify individual superlinear tensors.

## Keep little energy on the section

Suppose a sequence violates (3) with $`\log K=o(n)`$. Follow [the reduction to (3) of the odd proof](j20-depend-odd.md#a-high-entropy-section). We spell out the extra selection required here. Always pin sites outside the matching. For a uniform set of $m$ free blocks there, any crossing top term within the matching survives at top order only when all its blocks are free. Its probability of doing so is at most $`m(m-1)/(r(r-1))`$. Pinning cannot promote a lower term or create a different top term. Hence the expected retained crossing energy is at most

```math
C_1 n \frac{m(m-1)}{r(r-1)}=o(m)\quad\text{if }m=o(r). \qquad (4)
```

The harmonic selection takes $`m=o(r)`$ tending to infinity with $`\log K=o(m)`$ and expected conditional total correlation $`o(m)`$. The mask stays uniform when sampling pins from the normalized common mass of $`P,Q`$. Add (4) to the finite list of Markov selections in that proof. This gives a section with crossing energy $`o(m)`$ along with the entropy, affinity and mean logit bounds. Neither the product comparison nor this step uses oddness.

In detail, on the section the product of free block marginals has sublinear negative log affinity with the conditioned competitor by the two divergences of the common law. The [product comparison](../information-dec20/i20-mix-order.md#product-lemma) forces marginal contrasts $`o(1)`$ on a fixed positive fraction with marginal floors and tight log ratios, just as in the odd proof. Retain a linear number by activating uniform letters within those marginals and recording pins. This subtracts one log marginal per kept block, changing only internal top coefficients, and pinning still more sites can only reduce the crossing energy. We thus have $`N=\Theta(m)`$ free letters in $`\mathcal A=\{0,1\}^d`$ with environment $Z$, conditional positive laws $`p_Z`$ of degree at most $d$, and

```math
\mathbb E D(p_Z\Vert\mathrm{Unif}(\mathcal A^N))=o(N),\qquad |T_i^*|\ge b/2,\qquad E_{\mathrm{cross}}^*=o(N). \qquad (5)
```

Here $`T_i^*`$ is the coefficient of the whole kept block and the last bound is uniform over the supported environments. Log ratios for every letter change at a uniformly sampled index are tight.

## Lower the polynomial degree by one

For a uniform query $i$ write $`f_t=\log p_Z(X^{i:t})-\log p_Z(X^{i:0})`$, where the superscript sets the letter at $i$. Identify subsets of $`[d]`$ with letters. The exterior fields

```math
f'_S=\sum_{t\subseteq S}(-1)^{|S|-|t|} f_t\qquad (\varnothing\ne S\subseteq[d])
```

are tight by (5). These are the monomial coefficients of the conditional row. In particular $`f'_{[d]}=T_i^*`$ is known from $`Z,i`$. For a proper $S$, put $`h=d-|S|\ge1`$. The field $`f'_S`$ is a polynomial in the other letters of degree at most $h$. Its coefficients of degree $h$ are exactly top coefficients involving the indicated bits in block $i$ and $h$ outside bits. Their squared sum over all $`i,S`$ is at most $`d E_{\mathrm{cross}}^*`$, counting each top term at most once per block it meets.

Choose a mask independently, leaving each block free with fixed probability $`p\in(0,1/2]`$. Give a free block multiplier $`z_j=1`$ and a pinned block multiplier $`z_j=-p/(1-p)`$. These independent multipliers have mean zero and second moment $`\rho=p/(1-p)\le1`$. Conditional on the query being free the other multipliers keep their laws.

At a fixed word, group the terms of degree $h$ by their exact support $U$ in other **blocks**, writing $`c_U`$ for the value of the group. Subtract from $`f'_S`$ the error

```math
e_{iS}=\sum_{U\ne\varnothing} c_U\prod_{j\in U} z_j. \qquad (6)
```

Every top term entirely on free letters disappears from $`f'_S-e_{iS}`$, since its multiplier product is one. All other top terms already lose at least one bit of degree on pinning. Thus the difference is a polynomial of degree at most $`h-1`$ in the free letters, with coefficients determined by the environment, query, mask and pins. Distinct multiplier products in (6) are orthogonal, even for overlapping supports, by a block occurring just once. Consequently

```math
\mathbb E_{\mathrm{mask}}[e_{iS}^2\mid i\text{ free},Z,X]=\sum_U c_U^2\rho^{|U|} \le 2^{dh}\sum_A a_{iS,A}^2, \qquad (7)
```

where $`a_{iS,A}`$ are the coefficients of degree $h$ of the field. Indeed $`|U|\le h`$ and there are at most $`2^{dh}`$ bit monomials for each such support, so Cauchy–Schwarz applies. This bound uses no moment of the lower coefficients.

On success keep a uniform subset of $`M=\lfloor pN/2\rfloor`$ sites free under the mask and pin all remaining ones. Record the original mask too. Failure probability tends to zero by the binomial tail. The mask selection is independent of values. The expected squared error at a uniform kept index conditional on success is at most $`p/(M\Pr(\mathrm{success}))`$ times the sum over $i$ of the bounds in (7), hence $`o(1)`$. The new entropy deficit is at most the old deficit in mean by the chain rule and independent masks, and ratios are unchanged. On this system we may therefore use **tight polynomials of degree at most $`d-|S|-1`$** in place of each proper exterior coefficient, modulo vanishing error in probability. Their equality in this sense persists at a random free index through any further independent thinnings.

This is a different use of centered inclusion indicators from [the all-orders prediction calculation](j20-synth-restrict.md#from-independent-deletion-to-the-actual-pins). The inverse inclusion idea goes back to [Horvitz and Thompson (1952)](https://doi.org/10.1080/01621459.1952.10483446). We only need to remove the highest order. The resulting polynomial can still depend arbitrarily strongly on the remaining free letters.

## Only one move survives at full order

Use the [substitution lemma](j20-depend-odd.md#substitution-lemma) on the lower-degree representatives simultaneously, through length $`2d+6`$, as in [the reversible moves](j20-depend-odd.md#reversible-moves). Here $`R_t`$ overwrites the query letter physically, while $`V_t`$ displays $t$ using a common short record. Both act on equivalence classes modulo vanishing error. Thus the original exterior fields are readable after these thinnings. The proof of the substitution lemma and the likelihood transport up to (11) there is independent of parity. For clarity the moves on the formal height $`H_0`$ and recorded fields $g$ are

```math
A_t H_0=H_0+V_0 f_t,\quad A_t g=V_0 R_t g,\qquad D_S=\sum_{t\subseteq S}(-1)^{|S|-|t|}A_t .
```

Every nonempty $`D_S`$ raises the order by at least $`|S|`$ in the sense of products in that proof. We now have the stronger identity

```math
D_{S_1}\cdots D_{S_k} H_0=0 \quad\text{if } k\ge2,\ S_j\ne\varnothing,\ \sum_j|S_j|\ge d . \qquad (8)
```

In fact the rightmost difference gives $`V_0 f'_{S_k}`$. If $`S_k=[d]`$ this is the known $`T_i^*`$, fixed by every $`A_t`$, so the next difference kills it. Otherwise the remaining word has cost at least $`d-|S_k|`$, strictly above the new degree. Apply (6) of the substitution lemma. It suffices to do this through the first suffix attaining the threshold, including one more difference if the rightmost set is full. Longer words then follow on the finite span in the odd proof.

In a fixed order extending inclusion, factor $`A_S=\prod_{\varnothing\ne U\subseteq S}^{\mathrm{ordered}}G_U`$ by recursion, using the invertible moves and their inverses. The [ordered expansion leading to (12)](j20-depend-odd.md#odd-dilation-without-commutation) gives $`G_U-I`$ of order at least $`|U|`$ and expresses $`D_{[d]}H_0`$ as a sum of ordered products of these differences over set partitions. All partitions with at least two parts vanish by (8). Thus

```math
G_{[d]}H_0=H_0+T_i^*,\qquad G_{[d]}^j H_0=H_0+jT_i^*\qquad(j\in\mathbb Z). \qquad (9)
```

The latter follows because the increment is an environment-index function fixed by all moves. Apply the capped likelihood transport (11) of the odd proof at $`j=\pm k`$ for a fixed positive integer $k$ satisfying $`e^{kb/2}\gt 2`$ and cap $`e^{kb/2}`$. Each limiting upper expectation is at most one, but the sum of the two capped variables is at least the cap pointwise by (5). This contradicts the sum bound of two and proves (3). Even degree causes no problem since the surviving displacement is linear in repetitions.

## Sharpness against distributed collective weights

Let $`a_n\to\infty`$ arbitrarily slowly. Choose integers $`\ell\to\infty`$ with $`\ell=o(n)`$ and $`\ell^{d-1}=o(a_n)`$. Partition into cells of $`\ell`$ bits and fewer than $`\ell`$ unused fair bits. Within each cell use the independent [even count law](j20-depend.md#centered-counts)

```math
P_{\mathrm{cell}}(x)\ \propto\ 2^{-(|x|-\lfloor\ell/2\rfloor)^d}.
```

Its singleton log odds have uniformly bounded absolute means and even bounded exponential moments at each fixed linear exponent, by the count tail estimate there. Every $d$-set inside a cell has coefficient $`-d!\log2`$. There are $`(1-o(1))n/d`$ disjoint such sets by packing within each cell. The total top energy is

```math
\lfloor n/\ell\rfloor\binom{\ell}{d}(d!\log2)^2 =O_d(n\ell^{d-1})=o(n a_n).
```

The vector of cell counts takes at most $`(\ell+1)^{\lfloor n/\ell\rfloor}`$ values. Conditional on each vector the law is uniform on its fiber, approximated by a single positive pairwise law with a large negative sum of squared count deviations from that vector. Mixing with the true count probabilities gives arbitrary positive accuracy with log count at most $`n\log(\ell+1)/\ell=o(n)`$. This spreads the collective constraints over a diverging number of cells. A bounded number of fixed macroscopic populations is not needed.

The [cylinder residual test](j20-depend-odd-cylinder.md#a-test-on-the-top-coefficients-alone) can have zero local remainder here. Color matched sites inside each cell. Its colored form is a constant times the product of the cell's color counts, so recording just one count per cell leaves only factors missing a color. In contrast (7) and (8) require no decomposition or sign information and apply to arbitrary overlapping top tensors at the linear budget.

## Verification

[Lean](j20-depend-energy.lean) checks the centered multiplier identities, variance expansion and energy bound given orthogonality and diagonal bounds, at trust zero with Lean 4.19.0 and standard axioms. [Exact Python](j20-depend-energy.py) tests 619,824 monomial restrictions and 384 mask evaluations including many repeated blocks, 80 signed powers of full moves in noncommuting matrix examples and 22 count cells. The random section, substitution transfer and asymptotic sharpness arguments are handwritten. Reopen on a failure of the cited substitution lemma, the degree reduction or the order argument.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-energy.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-energy.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
