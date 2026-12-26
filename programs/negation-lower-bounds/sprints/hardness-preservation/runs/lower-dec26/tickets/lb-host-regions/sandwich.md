# Testing only short lists of symbols

**HOST · family · auxiliary estimate.** We use a form of the [Bazzi and Razborov argument, Lemma 6 and Theorem 7 with the final remark](https://people.cs.uchicago.edu/~razborov/files/bazzi.pdf#page=3). The estimate below counts input **symbols**, even when one symbol can have many values. We keep track of the effect of small nonzero character expectations. The [application](swap.md) uses symbols for raw bits alongside symbols for the actual linear measurements.

Take $N$ symbols in finite cyclic groups of order at most $m$, with the uniform product law $`\mu`$. A character is a product of the usual complex exponentials, using a frequency modulo the order of each coordinate. Its degree is the number of nonzero frequencies. Let $`\sigma`$ be any other law satisfying

```math
 |\mathbb E_\sigma \chi|\le\delta
 \quad\text{for every character of degree from }1\text{ through } q .
```

Let $F$ be a conjunction of $`H\ge1`$ constraints, each **any** Boolean function of at most $`w\ge1`$ symbols. Symbols may occur many times. For $`q/w`$ sufficiently large,

```math
 |\mathbb E_\sigma F-\mathbb E_\mu F|
 \le H^3\exp(-\Omega(q/w))
       +8H^3 (1+Nm)^{3q}\delta .
 \qquad (1)
```

The constants are absolute. A zero-constraint conjunction is constant. The second term is intentionally loose. We will have much smaller error per character than the number of low degree characters costs.

## Fourier tail under the product law

For a conjunction or its complement $f$, the sum of squared absolute Fourier coefficients at degrees at least $r$ is at most $`\exp(-\Omega(r/w))`$ when $`r/w`$ is large. Here is a proof including the passage to symbols.

For each symbol independently draw two independent values from its uniform law. Evaluate $f$ using a fresh Boolean variable per symbol to select between them. For each fixed draw we have a Boolean cube function, still a conjunction of constraints on at most $w$ bits apiece or its complement. Expand each constraint as a signed CNF by forbidding its false assignments. There is no size charge in this Fourier estimate.

For clarity, leave each bit independently free with probability $`\tau=1/(128w)`$ and fix all others uniformly. The restricted function has a decision tree of depth less than $t$ except with probability at most $`\sum_{j\ge t}(16w\tau)^j`$. Use the [partial witness decoder](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md#decoding-without-seeing-the-live-set) without any truncation. Take whole blocks through the first block reaching depth $t$. With $j$ queries, each query records three bits for the block end, answer and old bit, plus the ordinal in its clause among **all** literals. This also gives the sign during decoding. At uniform bias the overwritten full word costs the same as the old word. Hence even $`(8w\tau)^j`$ suffices. Taking a complement preserves the depth bound.

The expected Fourier mass at degrees at least $t$ after this restriction is the old squared coefficient sum weighted at degree $i$ by $`\Pr[\mathrm{Bin}(i,\tau)\ge t]`$. Indeed, for fixed live positions the cross terms with equal live part and different fixed part average to zero. A tree of depth less than $t$ has zero such mass by expansion in leaf indicators, and the mass never exceeds one by orthogonality. Taking $`t=\lfloor r\tau/8\rfloor`$, each degree at least $`r/4`$ has weight at least $`1/2`$ eventually by the binomial variance bound. This proves the Boolean estimate at threshold $`r/4`$.

Now average the Boolean estimate over the two choices for each symbol. For a character on one coordinate let its evaluations be $`u,v`$. Its constant and linear coefficients on the choice bit are $`(u+v)/2,(u-v)/2`$. For a nonconstant character each has expected squared magnitude $`1/2`$, by independence and mean zero. For a constant character only the constant coefficient survives. At each fixed Boolean Fourier index the cross terms between different original characters average to zero, by orthogonality at a differing coordinate. Thus the expected Boolean mass at degrees at least $`r/4`$ equals the original squared coefficient sum weighted at degree $i$ by $`\Pr[\mathrm{Bin}(i,1/2)\ge r/4]`$. This is at least $`1/2`$ for $`i\ge r`$ eventually. The claimed tail follows.

## Make pointwise bounds

Let $`A_i`$ indicate failure of constraint $i$ and $`D_i`$ the OR of $`A_j`$ for $`j\lt i`$. Then $`1-F=\sum_i A_i(1-D_i)`$ by first failure. Write $`d=\lfloor q/4\rfloor`$. Truncate each $`D_i`$ in the product Fourier basis through degree $d$, obtaining a real function $`P_i`$ since conjugate indices are retained together. Put

```math
 g=\sum_i A_i(1-P_i),\qquad U=(1-g)^2,\qquad
 V=\left(1-\sum_i A_i\right) U .
```

If $`F=1`$, then $`g=0`$ so $`V=U=1`$. Otherwise $`V\le0\le U`$. Consequently $`V\le F\le U`$ everywhere. By the tail bound and Cauchy-Schwarz,

```math
 \mathbb E_\mu (U-V)
 \le H\,\mathbb E_\mu (1-F-g)^2
 \le H^2\sum_i\mathbb E_\mu (P_i-D_i)^2
 \le H^3\exp(-\Omega(q/w)).
```

Both bounds have degree at most $`2d+3w\le q`$. With $`C=1+Nm`$, each truncated $`P_i`$ has absolute value at most $`C^d`$ by counting characters and bounding each coefficient by one. Thus $`|1-g|\le 1+H(1+C^d)\le3H C^d`$. More precisely when $`N\ge1`$ has a nontrivial symbol and $`d\ge1`$, $`1+H(1+C^d)\le2H C^d`$. Hence both bounds have absolute value at most $`4H^3 C^{2d}`$, also bounding each coefficient. If all symbols are trivial there is no error. There are at most $`C^q`$ coefficients, so the change of either bound in expectation is at most $`4H^3 C^{2d+q}\delta`$. Using the two pointwise inequalities gives (1).

This proves the estimate for arbitrary dependencies in $`\sigma`$ subject to the short character bounds. It does not charge the expansion of constraints into bits against the original cover, and the argument makes no claim of novelty for sandwiching or the Fourier tail method. The pointwise comparison is checked in [Swap.lean](Swap.lean). The average over binary choices and both pointwise bounds have a finite [control](swap.py). The Fourier and switching estimates remain hand arguments.
