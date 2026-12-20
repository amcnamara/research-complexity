# Every support obstruction rules out bounded mixtures

MIX · i20-mix-support · Complement to [the internal circuit bound](i20-mix-support.md), signed `d8af919f8`. This argument gives **divergence** in the case of zeros. Exponential growth in this case remains open here.

Let $p$ be a fixed probability table on a finite block of sites, $S$ its support and $`s=\min_{x\in S}p(x)`$. Suppose two lists of length $r$ have identical projections, with multiplicity, to every subset of at most $k$ sites. All entries $`a_1,\ldots,a_r`$ of the first list belong to $S$, while $`h\ge1`$ entries among $`b_1,\ldots,b_r`$ of the second lie outside $S$. For $`P=p^{\otimes n}`$ and a normalized product $Q$ of order-at-most-$k$ factors on all visible sites, including arbitrary cross-block terms and limits, put

```math
 B=\{x\in S^n:Q(x)\ge\eta P(x)\},
 \qquad 0\lt\eta\lt1.
```

Fix a density $`0\lt\delta\lt1`$ and let $`D=\mathrm{DHJ}(r,\delta)`$ be the dimension in [D. H. J. Polymath, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2). In any dimension at least $D$ a subset of the $r$-letter cube of uniform density at least $`\delta`$ contains a combinatorial line. A nonempty set of wildcard locations takes a common letter ranging over the alphabet, and the other locations are fixed. For any integer $`1\le m\le n`$,

```math
 P(B)\le\delta+\Pr\{\mathrm{Bin}(m,s)\lt D\}
 +\frac{(r+1)^m}{\eta s^m}\left(\frac{m}{n}\right)^{h/r}.
 \qquad (1)
```

**Sampling a section.** Choose $m$ distinct block positions uniformly in order. Write $J$ for the selected set. Off $J$ sample the ordinary product law. At each selected position independently activate with probability $s$ and, if active, take a uniform label from $`[r]`$ and use the corresponding $a$ word. Otherwise sample the normalized residual obtained by subtracting $s$ times the uniform list distribution from $p$. The residual masses are nonnegative, including for repeated entries. At $`s=1`$ omit the residual branch. The resulting word has law $P$.

Expose all choices except the active labels. When there are at least $D$ active slots, conditional mass at least $`\delta`$ in $B$ requires a whole line in $B$ on the active label cube. For each fixed activation pattern there are at most $`(r+1)^m`$ candidate lines. We bound the probability of success for any one fixed line before drawing the positions and frozen letters. In particular the line need not be chosen independently of these data in the final union bound.

**Changing a line.** Let $`X_j`$ be the input row with wildcard values all equal to $`a_j`$, and $`Y_j`$ the same row with the wildcard words changed to $`b_j`$. The product identity

```math
 \prod_{j=1}^r Q(X_j)=\prod_{j=1}^r Q(Y_j)
```

holds exactly. In any allowed factor collect the set of local site indices it touches in wildcard blocks. There are at most $k$ of them, possibly repeated across blocks. The list projection on that set determines the full factor table across rows, since the same list index is used at all wildcards. Constants, zero factors and limits preserve the identity.

Put $`U=\prod_{i\notin J}p(X_{1i})`$, the strictly positive common outside probability, and $`R_j=Q(Y_j)/U`$. If the line lies in $B$, every $`Q(X_j)\ge\eta s^m U`$. Hence the indicator of success is at most $`(\prod_j R_j)^{1/r}/(\eta s^m)`$.

**Averaging the random locations.** At fixed positions and selected frozen letters, averaging $`R_j`$ over the outside word cancels $U$. The resulting sum is the $Q$ mass on the specified selected entries and arbitrary supported outside entries. It is at most one. For $`b_j\notin S`$ it is at most the mass of words whose nonempty set of unsupported blocks is contained in $J$. For any fixed such word, inclusion of even its first unsupported block has probability $`m/n`$ over $J$. Therefore $`\mathbb E R_j\le m/n`$ for each of these $h$ rows. Hölder bounds the expected geometric mean by $`(m/n)^{h/r}`$, with no independence across rows assumed. The union bound over lines and the section sampling prove (1).

**Consequences.** For any $`\delta`$ first choose $m$ large enough for the binomial tail to be below $`\delta`$, then increase $n$ with $m$ fixed. Thus $`P(B)`$ tends to zero uniformly in $Q$ for fixed $`\eta`$. For a mixture of $M$ laws, on the complement of their $B$ sets within $`S^n`$ the mixture is at most $`\eta P`$. Its overlap with $P$ is bounded by $`\eta`$ plus $M$ times the right side of (1). Consequently fixed global TV error below one forces $`M\to\infty`$. The same follows at bounded reverse second moment since the single-component affinity is at most $`\sqrt{\eta}+\sqrt{P(B)}`$, and mixture affinity is at most $`\sqrt M`$ times the largest component affinity.

For instance the even and odd binary words of length $`k+1`$ give $`r=h=2^k`$ for the uniform even target. Every proper projection agrees and the internal contrast test is silent. Formula (1) applies at every fixed $k$.

By [Rauh, Kahle and Ay, Theorem 10](https://arxiv.org/pdf/0906.5462v2#page=8) applied to the matrix of visible site indicators and their products through order $k$, every table outside the single-block lower-order closure violates some circuit equation. Clear denominators to obtain lists. If both products are positive, [the internal theorem](i20-mix-support.md) gives exponential growth. If exactly one is zero, orient the lists as here. Conversely membership gives a single product of component approximations, or one law in the closure, on every repetition. Thus **bounded** mixture count at any fixed TV error below one is equivalent to single-block membership. The bound through density Hales–Jewett leaves the growth rate unresolved for obstructions solely due to support. Hand derivation, priority and independent verification separate. No class obligation changes.
