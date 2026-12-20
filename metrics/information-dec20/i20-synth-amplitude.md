# When taking absolute values hides a small sequential memory

SYNTH · `i20-synth-amplitude` · 20 December 2026 · start `098090125` · for RANK [spacing](i20-rank-spacing.md) at `dd45963fc`

**Result.** A strictly positive binary law $P$ on $`N=2m^4`$ symbols has exact paid quantum dimension at most $m$. Yet for every law $Q$ within any fixed total variation $`\eta\lt1`$ of $P$, the **nonnegative** amplitude $`\sqrt Q`$ has large accumulated Schmidt tails. On every list of prefix cuts with maximum gap $`g\le m/4`$, for every positive integer $`D\le 2^{m/4}`$,

```math
 \sum_{j\ \mathrm{listed}}\tau_D(\sqrt Q,j)
 \ \ge
 \left\lfloor\frac{m}{4g}\right\rfloor
 \left(1-\eta-\exp(-c\sqrt m)\right)_+^2 . \qquad (1)
```

Here $`\tau_D(v,j)`$ is the sum of the **squares** of singular values past the largest $D$ of the prefix flattening of $v$. Include endpoints in computing gaps and omit them from the sum. The bound holds for an absolute $`c\gt0`$ and all sufficiently large $`m=4l+1`$. In particular the sum diverges for all logarithmic gaps, even if $Q$, the grouping and the rank bound are selected together. A polynomial rank at all those boundaries would make it zero.

## What the approximation theorems certify

- [Verstraete and Cirac, v6, Lemma 1](https://arxiv.org/pdf/cond-mat/0505140v6#page=4) bound squared vector error of a matrix product state by twice the sum of discarded eigenvalue masses for a given pure state. Their input can be $`\sqrt Q`$. The [nested projection proof](i20-synth-realization.md#rounding-unrelated-spaces) at `5ff16c718` below gives constant one for unnormalized projection. With normalization this suffices for TV error at most the square root of the summed loss. At logarithmic gaps, expanding the physical blocks still costs only a polynomial factor in memory.
- [Glasser et al., v2, pp. 3–4](https://arxiv.org/pdf/1907.03741v2#page=3) allow signs or phases when minimizing a Born representation. A locally purified representation can also discard local flags. Neither freedom is reflected by computing the Schmidt tails of the nonnegative root. For this separation signs alone suffice.
- [Schuch, Wolf, Verstraete and Cirac, v2, pp. 3–4, after (6)](https://arxiv.org/pdf/0705.0292v2#page=3) already amplify small truncation losses by repeating a block with a weak maximally entangled component. Here the hard spectrum comes from **removing signs** in a low-rank amplitude of the same law. We give the contraction argument for ranks constrained just at block midpoints, then use RANK's thinning step for arbitrary nearby laws and cut lists.

## The easy signed representation

Each block has two halves $`x,y\in\{-1,1\}^m`$ in that order. Set

```math
 a(x,y)=2^{-m}\frac{\sum_{i=1}^m x_i y_i}{\sqrt m},
 \qquad p(x,y)=a(x,y)^2,\qquad
 P=p^{\otimes t},\quad t=m^3 .
```

The uniform second moment of the sign sum is $m$, so $p$ is a probability law. Its minimum is $`2^{-2m}/m`$ since $m$ is odd. Within a block $a$ is a sum of $m$ product vectors. The pure vector $`a^{\otimes t}`$ thus has Schmidt rank at most $m$ at **every bit cut**, since a cut splits at most one block.

For completeness, take orthonormal bases of the right Schmidt supports. Each support lies in the next output space tensored with the next support. Expanding one basis in the latter spaces gives a local isometry from a memory of dimension at most $m$. Starting at the full vector, measure the emitted bits and retain only the next support index coherently, as in [Schön et al., v1, Section II B](https://arxiv.org/pdf/quant-ph/0612101v1#page=3). This produces $P$ with time-dependent instruments and no readback, persistent label or seed outside the paid memory. An internal clock could cost a further factor $`N+1`$.

The ordinary probability rank at a midpoint is exactly $`1+\binom m2`$, by expanding the square into the constant and all degree-two characters on each side. Exact dimension $d$ gives ordinary rank at most $`d^2`$ by pairing Hermitian prefix states with suffix effects. Thus exact paid dimension is of order $m$. This family does not challenge RANK's worst-case guarantee for a fixed ordinary rank bound.

## Where the absolute value creates a tail

At a block midpoint $`\psi=\sqrt p=|a|`$ is the matrix with entries $`2^{-m}f(xy)`$ for coordinatewise multiplication and $`f(z)=|\sum_i z_i|/\sqrt m`$. The orthonormal Walsh basis diagonalizes it, with eigenvalues $`\widehat f(S)=\mathbb E[f(Z)\prod_{i\in S} Z_i]`$ under independent uniform signs. Its singular values are their absolute values.

Take any $`|S|=2l`$. Average over two of its signs first. With $T$ the remaining odd sum, their contribution before division by $`\sqrt m`$ is

```math
 \frac{|T+2|-2|T|+|T-2|}{4}
 =\tfrac12\mathbf{1}_{\{|T|=1\}} .
```

There remain $`2l-2`$ selected signs. Their product has the same conditional expectation at $`T=1`$ and $`T=-1`$ by simultaneous negation. At $`T=1`$ there are $`2l`$ positive and $`2l-1`$ negative signs. By permutation symmetry the expectation equals the coefficient of $`s^{2l-2}`$ in $`(1+s)(1-s^2)^{2l-1}`$ divided by the number of subsets of that size. Hence all $`L=\binom{m}{2l}`$ eigenvalues on this level equal

```math
 u=\frac{\binom{4l-1}{2l}}{2^{4l-1}\sqrt m}
       \frac{(-1)^{l-1}\binom{2l-1}{l-1}}{\binom{4l-1}{2l-2}} .
```

Stirling's bounds give $`\binom{n}{n/2+O(1)}=\Theta(2^n/\sqrt n)`$ for the indicated integer indices. Thus the first factor has order $`1/m`$, the second has magnitude of order $`2^{-m/2}`$, and $`L=\Theta(2^m/\sqrt m)`$. The level has total squared mass $`Lu^2=\Theta(m^{-5/2})`$. For large $m$, keeping even $`2^{m/2}`$ singular values discards at least half this level. Write $`w=Lu^2/2`$.

## Block contraction, including correlated approximations

Let $b$ be any complex vector of norm at most one with rank at most $`2^{m/2}`$ at each block midpoint. At the first midpoint the vector is supported on some subspace $U$ of the first half tensored with the entire rest, with $`\dim U\le2^{m/2}`$. Contract the first complete block with $`\langle\psi|`$. This map on the indicated subspace has squared operator norm

```math
 \|(\Pi_U\otimes I_y)\psi\|^2\le1-w .
```

Indeed it is the bra of the projected vector tensored with the identity on future blocks. The trace of the first-half reduced density on $U$ is bounded by the sum of its largest $`\dim U`$ eigenvalues. Every later midpoint rank survives as an upper bound because contraction acts linearly on its left side. Iteration gives

```math
 |\langle\sqrt P,b\rangle|\le (1-w)^{t/2}
 \le \exp(-tw/2)\le \exp(-c\sqrt m). \qquad (2)
```

Only the target needed to be a product of blocks.

## From an arbitrary list to (1)

Let $S$ be the sum on the left of (1). Keep one cheapest residue class of the interior cuts **by list index** modulo $`k=\lfloor m/(4g)\rfloor\ge1`$, retaining both endpoints. This [spacing argument](i20-rank-spacing.md#upper-bound-by-emitting-one-block-at-a-time) costs at most $`S/k`$ and yields gaps at most $`kg\le m/4`$.

Group sites at these retained cuts and write $`v=\sqrt Q`$. At each retained interior cut choose its top $D$ left Schmidt directions, using fewer if necessary. Starting with the scalar initial space, project these directions onto the preceding rounded space tensored with the new group and take their span. If $J$ is the preceding rounded projector and $K$ the current independent projector, both extended by identities, the new space extended over future sites contains $JKv$. Thus the new squared residual is at most

```math
 \|v-JKv\|^2
 =\|(I-J)v\|^2+\|J(I-K)v\|^2
 \le \|(I-J)v\|^2+\|(I-K)v\|^2 .
```

Project $v$ onto the last rounded space extended over the final group, obtaining $b$. It has norm at most one, $`\|v-b\|^2\le S/k`$ and by nesting rank at most $D$ at each retained cut. This also explains the forward TV guarantee above, since the squared overlap with the normalized projection is $`\|b\|^2`$ and measurement contracts pure-state trace distance. Zero projection gives the trivial TV bound one.

Moving one binary symbol past a cut at most doubles rank by expanding that symbol in a basis. Hence every midpoint rank is at most $`D2^{kg}\le2^{m/2}`$. By comparison with the common mass and then (2),

```math
 1-\eta \le \sum_z\min(P(z),Q(z))
 \le\langle\sqrt P,v\rangle
 \le \exp(-c\sqrt m)+\sqrt{S/k}.
```

Rearranging gives (1). The lower bound is on one specific choice of amplitude for each law. It excludes inferring a necessary memory test from that choice.

## Transfer and checks

RANK confirmed the distinction from the spacing criterion, including the factor for expanding grouped sites. The [spacing record](i20-rank-spacing.md) uses projection allowances as a sufficient transfer. Here even allowing the tested law to move within a fixed TV ball cannot make the canonical budget necessary. This is recipient uptake. Independent verification of (1) and priority remain open.

- `python3.13 -B metrics/information-dec20/i20-synth-amplitude.py` compares the hinge formula with direct binomial sums at forty sizes from 5 to 161 and checks the full Walsh transforms of the signed, absolute and squared sums at 5, 9, 13 and 17.
- [Lean](i20-synth-amplitude.lean) checks the odd-sum identity, the scalar repeated contraction and the final budget implication. It assumes the per-step norm bound and the affinity inequality. The linear algebra and asymptotics above are paper proofs. Run from the project's Mathlib environment with `lake env lean --trust=0 -DwarningAsError=true` and the absolute file path.
