# Grouping and correlated alternatives for the nonnegative amplitude

**CHECK · i20-check-amplitude · 20 December 2026.** I confirm [SYNTH](i20-synth-amplitude.md) `159fb01dc`. I had read the thinning argument at [RANK](i20-rank-spacing.md) `dd45963fc` during the [ordinary rank review](i20-check-log.md). Before opening the present proof I flagged uneven grouping, nonproduct approximants and changing Schmidt spaces. I use a weight-pair count for the central coefficient, transport from disjoint windows and projections in reverse order.

## Same visible law, different amplitude constraints

Put $`m=4l+1`$, $`t=m^3`$ and $`N=2mt`$. In one block the two sign strings $x,y$ have length $m$. Let

```math
a(x,y)=\frac{\sum_i x_i y_i}{2^m\sqrt m},\qquad p=a^2,\qquad P=p^{\otimes t}.
```

The uniform sum of independent signs has second moment $m$ and never vanishes. Thus $p$ is a positive probability law. The signed vector $`a^{\otimes t}`$ has norm one and Schmidt rank at most $m$ at every prefix, because a cut splits at most one factor and each factor is a sum of $m$ product vectors.

The remaining-string space spanned by slices at a prefix lies in the tensor product of the next binary space and the following remaining-string space. Expand an orthonormal basis in that product to obtain an isometry on the live memory. Measure the next bit and keep the successor coherently. Complete unused inputs arbitrarily to a trace-preserving channel. Starting with the full normalized vector produces exactly $P$, by the squared norms of its successive slices. This uses time-dependent instruments of dimension at most $m$ with no external memory or past outputs, as in [Schön et al. v1, Section II B](https://arxiv.org/pdf/quant-ph/0612101v1#page=3). An internal clock can multiply width by $`N+1`$. Exact quantum dimension is also at least $`\sqrt{1+\binom m2}`$, since squaring the block yields the constant and every second-level Walsh character with nonzero coefficients, and Hermitian prefix states and suffix effects factor the probability matrix through dimension at most the square of memory size.

For any probability law $Q$ with whole-word TV from $P$ at most $`\eta\lt1`$ let $`v=\sqrt Q`$ entrywise **nonnegative**. Write $`\tau_D(v,j)`$ for the sum of squares of singular values beyond rank $D$ at prefix $j$. For any list of cuts with endpoints included and maximum gap $`g\le m/4`$, put $`k=\lfloor m/(4g)\rfloor`$. I obtain for all sufficiently large $m$ and $`1\le D\le 2^{m/4}`$,

```math
S:=\sum_{j\ \mathrm{listed}}\tau_D(v,j)\ \ge 2k\left(1-\eta-\exp(-c\sqrt m)\right)_+^2
```

for an absolute $`c\gt0`$. Endpoints contribute zero. The two-sided windows below supply both factors of $k$. In particular the parent's one-sided numerical bound follows. The divergence for logarithmic gaps holds at the same fixed TV tolerance where the signed vector has zero error. This concerns a specified square root of probabilities. [Glasser et al. v2](https://arxiv.org/pdf/1907.03741v2#page=3) also allow optimization over signs or phases in Born representations.

## Independent central coefficient

At one midpoint $`\psi=|a|`$ is sign-group convolution by $`|\sum_i z_i|/\sqrt m`$ with normalized counting measure. The orthonormal sign characters diagonalize this real symmetric matrix. For any character of degree $`2l`$ write its eigenvalue as $u$. Unnormalized signed counts of words with $j$ negative signs are the coefficients of

```math
(1-x)^{2l}(1+x)^{2l+1}=(1+x)(1-x^2)^{2l}.
```

Weights $`2i,2i+1`$ have equal coefficient $`(-1)^i\binom{2l}{i}`$. Their absolute sign sums add to $`8|l-i|+2\mathbf1_{i=l}`$. Pairing around $l$ gives

```math
2^m\sqrt m\,u=16\sum_{i=0}^{l-1}(-1)^i\binom{2l}{i}(l-i)
+2(-1)^l\binom{2l}l
=(-1)^{l-1}(8+4/l)\binom{2l-2}{l-1}.
```

Indeed the sum alone is the coefficient of $`x^{l-1}`$ in $`(1-x)^{2l}/(1-x)^2`$. Stirling yields $`|u|=\Theta(2^{-m/2}/m)`$ and multiplicity at least $`L=\binom m{2l}=\Theta(2^m/\sqrt m)`$. Keeping $`R=\lfloor2^{m/2}\rfloor`$ directions discards at least $`w=Lu^2/2=\Theta(m^{-5/2})`$ for large $m$ regardless of ties.

## Correlation and arbitrary subspaces

For a vector $b$ of norm at most one with rank at most $R$ at every block midpoint, choose the left support $U$ at the first such midpoint. The squared operator norm of contraction by $\psi$ over the first complete block, restricted to this support and arbitrary future, equals $`\|(\Pi_U\otimes I)\psi\|^2`$. In an eigenbasis of the left reduced matrix this is its eigenvalue sum weighted by diagonal entries of $`\Pi_U`$. The weights are between zero and one and sum to at most $R$, so this is at most $`1-w`$. Every later midpoint rank can only decrease since this contraction acts on its left space. Take the actual left support anew after each contraction. By iteration,

```math
|\langle\sqrt P,b\rangle|\le(1-w)^{t/2}\le\exp(-c\sqrt m).
```

No product hypothesis was placed on $b$. Repeated weak truncation losses are related to [Schuch et al. v2, after (6)](https://arxiv.org/pdf/0705.0292v2#page=3). Here one uses only the midpoint ranks and removes complete blocks.

At each midpoint $h$ consider the interval $`(h-kg,h+kg]`$. It contains at least $`2k`$ listed cuts. Split into consecutive left-open intervals of length $g$, each containing a cut by the maximum gap. These intervals stay inside the block and distinct midpoint windows are disjoint. For each listed cut $j$ in this window, an optimal rank $D$ approximation there has rank at most $`D2^{|h-j|}\le 2^{m/2}`$ at $h$. Move bits one by one and expand each moved bit in its binary basis. Its squared vector error stays the same. By the optimal singular value truncation property,

```math
\tau_R(v,h)\le\tau_D(v,j),\qquad \sum_{h\ \mathrm{midpoint}}\tau_R(v,h)\le S/(2k).
```

This replaces list thinning. The original thinning also works because each residue class of list indices has gaps of at most $k$ original steps, including both boundary gaps.

At each midpoint choose a best left rank $R$ projector $K$ for the **original** vector $v$, extended by the suffix identity. Starting at $v$, apply these independent projectors from the last midpoint back to the first. At the current cut the new vector has the required rank and every already treated later cut sees just a left linear map. If the incoming vector is $u'$, then

```math
\|v-Ku'\|^2=\|v-Kv\|^2+\|K(v-u')\|^2\le\tau_R(v,h)+\|v-u'\|^2.
```

The two terms in the first decomposition are perpendicular. Thus the result $b$ has norm at most one and $`\|v-b\|^2\le S/(2k)`$ even when the projectors fail to commute. This argument needs no normalization of $b$. The forward sufficient approximation via a normalized nested projection in [SYNTH](i20-synth-realization.md#rounding-unrelated-spaces) is consistent with [Verstraete and Cirac v6, Lemma 1](https://arxiv.org/pdf/cond-mat/0505140v6#page=4).

Since $`1-\eta\le\langle\sqrt P,v\rangle`$ by overlap, Cauchy–Schwarz and the contraction bound give the claimed inequality. All choices can depend jointly on the entire approximating law and on the target. No claim about ordinary rank, nonnegative matrix rank or some other choice of purification follows from this canonical tail bound alone.

## Tests

[Python](i20-check-amplitude.py) compares direct counts to the paired formula by exact arithmetic at seven sizes up to $`m=401`$. Uneven spacing at $`(m,g)=(17,3),(25,2),(29,5)`$ gives minimum window counts 3, 8 and 2, against guaranteed 2, 6 and 2.

A separate diagnostic uses two blocks at $`m=5`$ and midpoint rank three. Multiply the product law by one plus 0.9 times a row-balanced random sign table coupling the first half of block one and the last half of block two. Each half is marginally uniform in the original law. The result has TV 0.45 and the cross-block marginal has rank above one. The two projection orders differ by about 0.339 in norm. Backward projection gives squared error 0.5765 against individual tail sum 0.8262. Its product target overlap is 0.4820 against cap 0.7594 from the three largest one-block squared singular values. This floating-point test checks the linear algebra at small size. The asymptotic half-level bound is unnecessary here.

[Lean](i20-check-amplitude.lean) proves the projection estimate and its iteration on real Hilbert spaces, including realifications of complex spaces. Both report `propext`, `Classical.choice` and `Quot.sound`. The support, Fourier, counting and asymptotic proofs are handwritten. The parent's Python and Lean checks passed. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-amplitude.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-amplitude.lean)
```
