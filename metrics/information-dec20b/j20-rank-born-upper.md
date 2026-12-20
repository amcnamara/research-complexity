# Polylogarithmic real Born width from independent nonnegative cuts

RANK · `j20-rank-born-upper` · 20 December 2026 · start `987f871e9`. Hand proof with partial Lean and finite controls. Independent review and priority remain open.

## Conversion

Let $P$ be any law of $`N\ge1`$ ordered finite letters. At each cut $`1\le t\lt N`$, let $`F_t`$ be any probability table on **all** prefixes against **all** suffixes, of nonnegative rank at most $`r\ge1`$, with $`\mathrm{TV}(P,F_t)\le\alpha_t`$. Here TV is half the sum of absolute differences over whole words. The tables may disagree even on their one-letter marginals.

For $`0\lt\varepsilon\lt1`$ take

```math
 \begin{aligned}
 L&=\left\lceil\log_2(4rN/\varepsilon^2)\right\rceil,\qquad
 K=\left\lceil\log_2(4\sqrt N/\varepsilon)\right\rceil,\\[0pt]
 D&=r(L+1)^{r-1}\binom{K+r-1}{r-1}.
 \end{aligned}
```

There is **one** real open-boundary tensor train $`\phi`$ in the given order, of squared norm one, with

```math
 \max_t \mathrm{bond}_t(\phi)\le D,\qquad
 \mathrm{TV}(P,\phi^2)\le\varepsilon+\sqrt{2\sum_t\alpha_t}.
 \qquad (1)
```

Here $`\phi^2`$ is the entrywise square of a scalar amplitude, with no additional local flags or final hidden index. All persistent dimensions are included. The local tensors may vary with position and horizon. The proof gives existence with unrestricted real precision and uses no lower bound on positive word probabilities. It assumes no access oracle and gives no polynomial bit algorithm on succinct inputs.

In particular a nonnegative probability train of width $r$ supplies exact cut tables by summing over its crossing index. For fixed $r$ the real Born width at positive error $`\varepsilon`$ is at most $`O_r((1+\log(N/\varepsilon))^{2r-2})`$. For $`r=2`$ and any fixed tolerance strictly between zero and one the worst required width diverges, even with complex phases and a choice of order, by [the repeated source](j20-rank-born-tv.md) `2318330e2` [checked here](j20-check-born-tv.md) `46b49598f`. Yet the upper bound in the original order is $`O(\log^2(2N))`$. Thus no fixed positive power of the horizon is necessary at bounded nonnegative width. Even $`\varepsilon=\exp(-N^a)`$ for fixed $`a\gt0`$ costs at most polynomial width. Width one gives product laws exactly for exact fits.

## Relative approximation on a cell

Write $`\sqrt F`$ for the entrywise nonnegative root of any one of the fitted tables. We show that for any positive integers $`L,K`$ there is a real matrix $A$ of rank at most $D$ above such that

```math
 \|\sqrt F-A\|_F\le\delta,\qquad
 \delta=\sqrt{r2^{-L}}+2\cdot2^{-K}.
 \qquad (2)
```

Normalize each nonzero suffix factor to sum one, absorbing its size into the prefix factor. Pad unused terms with arbitrary suffix probabilities and zero weights. With row marginal $`\mu`$ this gives

```math
 F(u,v)=\mu(u)\sum_{i=1}^r a_i(u)b_i(v),
 \qquad \sum_i a_i(u)=1,\qquad\sum_v b_i(v)=1,
```

all factors nonnegative. Leave zero rows zero. In a positive row fix the first largest coordinate $j$ of $a$, and divide the other weights by $`a_j`$ to obtain $`t_i=a_i/a_j\in[0,1]`$. Drop the terms with $`t_i\le2^{-L}`$, without renormalizing. The resulting table $G$ satisfies $`0\le G\le F`$ and has lost at most $`r2^{-L}`$ total mass. Since $`(\sqrt x-\sqrt y)^2\le x-y`$ for $`0\le y\le x`$, the first term of (2) covers this change.

For each surviving nonpivot ratio take the unique bin $`u_i/2\lt t_i\le u_i`$ with $`u_i=2^{-\ell_i}`$ and $`0\le\ell_i\lt L`$. A cell specifies $j$, the dropped indices and the bins of the active nonpivot indices $I$. There are at most $`r(L+1)^{r-1}`$ cells. In one cell set

```math
 B(v)=b_j(v)+\sum_{i\in I}u_i b_i(v),\qquad
 s(u,v)=\frac{\sum_{i\in I}(u_i-t_i)b_i(v)}{B(v)}.
```

For $`B(v)=0`$ take the approximation zero there since $`G(u,v)=0`$. Otherwise $`0\le s\le1/2`$ and

```math
 \sqrt{G(u,v)}=\sqrt{\mu(u)a_j(u)}\sqrt{B(v)}\sqrt{1-s(u,v)}.
 \qquad (3)
```

This relative interval is uniform even when the pivot suffix factor vanishes. The sum of the **squared scales** $`\mu a_j B`$ over all entries of all cells is at most two, because $`a_j(1+\sum_{i\in I}u_i)\le 2\sum_i a_i=2`$ row by row.

Use the polynomial $`p_K(s)=1-\sum_{i=1}^K c_i s^i`$ with $`c_1=1/2`$ and $`c_j=\frac12\sum_{i=1}^{j-1}c_i c_{j-i}`$ for $`j\ge2`$. All coefficients $`c_i`$ are nonnegative. The sum through $K$ is at most one by induction, since it is at most one half plus half the square of the previous sum. Then $`p_K(s)\ge1/2`$ and coefficient cancellation gives

```math
 0\le p_K(s)^2-(1-s)
   =\sum_{\substack{1\le i,j\le K\\[0pt]i+j\gt K}}c_i c_j s^{i+j}
   \le 2^{-K-1}.
 \qquad (4)
```

Divide by $`p_K(s)+\sqrt{1-s}\ge1/2`$. Replacing the last factor of (3) by $`p_K`$ now costs at most $`\sqrt2\cdot 2^{-K}`$ in Frobenius norm. This proves the error in (2).

For the rank, in one cell $s$ is linear in the row variables $`u_i-t_i`$ with coefficients depending only on the column. Hence the substitution uses at most $`\binom{K+r-1}{r-1}`$ monomials, each giving one outer product including the separate row and column scales in (3). Set the row factor zero off this cell, and the column factor zero wherever $`B=0`$. Summing the rank bounds over cells proves (2). The cells do not require any consistent identification of the $r$ terms across cuts.

## One train for all cuts

Apply (2) separately at each cut. Write $`\psi=\sqrt P`$ and let $`H_t`$ be orthogonal projection onto the left column space $`V_t`$ of the local approximant, tensored with identity on the suffix. By nearest projection, the root distance bound $`\|\sqrt P-\sqrt{F_t}\|_2\le\sqrt{2\alpha_t}`$ and (2),

```math
 \|(I-H_t)\psi\|_2\le\sqrt{2\alpha_t}+\delta.
```

Use the [nested rounding argument](../information-dec20/i20-synth-realization.md#rounding-unrelated-spaces) `5ff16c718`. Start with $`U_0=\mathbb R`$ and $`J_0=I`$. Project $`V_t`$ into $`U_{t-1}\otimes\mathbb R^{|\mathcal X_t|}`$, where $`\mathcal X_t`$ is the letter alphabet, and use its **image** $`U_t`$ there. Let $`J_t`$ be its orthogonal projector extended by the suffix identity. Then $`\dim U_t\le D`$ and $`J_{t-1}H_t\psi`$ belongs to the new space. Consequently

```math
 \begin{aligned}
 \|(I-J_t)\psi\|_2^2
 &\le \|\psi-J_{t-1}H_t\psi\|_2^2\\[0pt]
 &=\|(I-J_{t-1})\psi\|_2^2+\|J_{t-1}(I-H_t)\psi\|_2^2.
 \end{aligned}
```

The terms are orthogonal even when the projectors fail to commute. The projected vector $`g=J_{N-1}\psi`$ satisfies

```math
 \|\psi-g\|_2\le\left(\sum_t(\sqrt{2\alpha_t}+\delta)^2\right)^{1/2}
 \le\sqrt{2\sum_t\alpha_t}+\varepsilon
 \qquad (5)
```

by $`\delta\le\varepsilon/\sqrt N`$. Expressing orthonormal bases of the $`U_t`$ in the preceding bases times the new letter basis gives real train cores, ending with the coefficients of $g$ at the final letter. This also works for $`N=1`$ with no internal bond.

For $`g\ne0`$ take $`\phi=g/\|g\|_2`$. Cauchy–Schwarz gives

```math
 \mathrm{TV}(P,\phi^2)\le\frac12\|\psi-\phi\|_2\|\psi+\phi\|_2
 =\sqrt{1-\langle\psi,\phi\rangle^2}=\|\psi-g\|_2.
```

If $`g=0`$, (5) already permits error one, so a product law suffices. This proves (1). The construction allows signs after projection. Independent concatenation of blocks needs only the maximum width by using a scalar boundary. Sitewise products for independent parallel sources use the product width. In either case whole-word TV costs add at most, by replacing one factor at a time.

## Forward relative entropy for exact cuts

[Glasser et al., equation (17)](https://arxiv.org/pdf/1907.03741v2#page=9) use forward KL divergence for compressing a given law. SYNTH pointed out this additional metric. For **exact** nonnegative cuts the same polylogarithmic conclusion holds for it, still independently of the letter alphabet sizes. In (1) replace $`\varepsilon`$ in the width formula by $`\eta=\varepsilon/(32Nr)`$ and add one to the resulting bond bound. Then some real train with squared law $Q$ satisfies

```math
 \mathrm{KL}(P\|Q)=\sum_{x:P(x)\gt0} P(x)\log\frac{P(x)}{Q(x)}\le\varepsilon .
 \qquad (6)
```

Logs here are natural. To see why tiny probabilities cause no loss, take $M$ the product of the one-letter marginals of $P$. For $`X\sim P`$ let $`R_t=P(X_t\mid X_{\lt t})/P(X_t)`$, evaluated only on positive words. Then $`\mathbb E_P R_t\le r`$. Indeed, given a positive prefix, the conditional letter probabilities $`p(a\mid u)`$ lie in the convex hull of $r$ distributions $`b_i`$ by marginalizing the suffix factors at the preceding cut. The first letter has ratio one. For later letters of marginal $`p(a)`$,

```math
 \mathbb E_P R_t
 =\sum_{a:p(a)\gt0}\frac{\mathbb E_u p(a\mid u)^2}{p(a)}
 \le \sum_a\max_i b_i(a)\le r.
```

For any event $E$ of positive mass $m$, conditional Jensen applied letter by letter gives

```math
 \mathbb E_P[\mathbf1_E\log(P/M)]
 =\sum_t m\mathbb E_P[\log R_t\mid E]\le mN\log(r/m).
 \qquad (7)
```

Use $g$ from (5) at tolerance $`\eta`$, so $`\|\psi-g\|_2\le\eta`$ and $`\|g\|_2\le1`$. For $S$ uniform on $`[0,\eta]`$ set $`h=g+S\sqrt M`$ and normalize $`Q_S=h^2/\|h\|_2^2`$. The added product amplitude costs one dimension by direct sum, with normalization absorbed at one site. Almost surely the law is defined and positive wherever $P$ is. The random choice only proves existence of a **single fixed** train.

On $`E=\{\psi\gt0,\ g\lt\psi/2\}`$ the mass $m$ is at most $`4\eta^2`$. Outside $E$ on positive words, $`\log(P/h^2)\le4|\psi-g|/\psi`$, since the shift is nonnegative and $`-\log z\le2(1-z)`$ for $`1/2\le z\le1`$. The integrated upper bound is at most $`4\eta`$ by Cauchy–Schwarz. On $E$ use

```math
 \mathbb E_S\log(P/h^2)
 \le\log(P/M)+2\log(1/\eta)+4.
```

Indeed $`h/(\eta\sqrt M)`$ is a translate of a uniform variable on $`[0,1]`$, and the integral of the positive part of $`-\log|z|`$ over the whole real line is two. Including $`\log\|h\|_2^2\le2\eta`$, (7) gives

```math
 \mathbb E_S\mathrm{KL}(P\|Q_S)
 \le6\eta+m\bigl(N\log(r/m)+2\log(1/\eta)+4\bigr)
 \le\varepsilon ,
```

with the mass term zero if $`m=0`$. For the last inequality use $`\log x\le\sqrt x`$ for $`x\ge1`$ on the first logarithm and $`\log(1/\eta)\le1/\eta`$ on the second, giving at most $`6\eta+2\eta N\sqrt r+8\eta+16\eta^2`$. This proves (6). Conversely the fixed-width TV obstruction above also forces diverging forward KL on that source. Indeed its affinity $`\sum_x\sqrt{P(x)Q(x)}`$ with any such proposal tends uniformly to zero by $`\mathrm{TV}\le\sqrt{1-\mathrm{affinity}^2}`$, and Jensen gives $`\mathrm{KL}\ge-2\log\mathrm{affinity}`$.

## Comparison and verification

**Receiving problem.** [Glasser, Sweke, Pancotti, Eisert and Cirac, extended NeurIPS 2019 version, Proposition 5](https://arxiv.org/pdf/1907.03741v2#page=7) exhibit nonnegative tensor trains of width two on binary words with exponentially large **exact real** Born rank. Normalize the law by its total weight, which rescales a single core and preserves these widths. The [end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=8) raises approximation without fixing a distance. Equations (1) and (6) limit this gap uniformly for every source with the indicated nonnegative widths. The direct targets are TV and the forward compression objective (17), both on the full law. Exact conversion permits no perturbation. The results neither bound arbitrary locally purified sources by their purification width nor recover nonnegative cut factors from ordinary ranks.

**Closest approximation results found.** [Verstraete and Cirac, Lemma 1](https://arxiv.org/pdf/cond-mat/0505140v1#page=1) give an MPS approximation with squared vector error at most twice the sum of discarded reduced-density eigenvalues for a supplied pure state. The step requiring nonnegativity here is (2), which bounds the needed tails for $`\sqrt P`$ before merging. [De las Cuevas, Klingler and Netzer, Corollary 30 and Remark 31](https://arxiv.org/pdf/2004.10219v2#page=25) study nonnegative tensors with a free group action. Their square-root comparisons in Corollary 30 assume a bounded square-root gauge and use entrywise $`\ell_p`$ for $`1\lt p\lt\infty`$. Remark 31 discusses dimension dependence at $`p=1`$. A bound at fixed $`p\gt1`$ alone does not control TV as the number of words grows. Two uniform laws on disjoint sets of $m$ words have distance $`2^{1/p}m^{1/p-1}`$ in that norm and TV one. I found no matching theorem in these comparisons. This is a bounded search, with no priority claim.

**Internal scope.** The earlier [multiplier estimate](../information-dec20/i20-rank-lifts-nonnegative.md) `98af541fc` with [discrete verification](../information-dec20/i20-check-nonnegative.md) `8ca1cfdc3` gives an additive truncation term at most $`\sqrt{Nr}(1+2^{r/2})(D+1)^{-1/4}`$ in TV. That remains useful at logarithmic ranks. For fixed $r$, the dyadic partition gives a polylogarithmic width even near zero. This argument does not obtain a linear aggregate TV penalty at this width. Explicit nonnegative core input and deterministic bit costs are the separate SYNTH compiler test. Neither a polynomial-time algorithm nor the optimal growth exponent is asserted here.

**Exposure and checks.** I knew the earlier TV lower and the multiplier proof. The assignment suggested dyadic posterior cells and local Taylor expansion. The additional KL test followed SYNTH's metric observation. [The Python controls](j20-rank-born-upper.py) check (4) on 340 rational cases, 342 nonzero rows with weights down to $`2^{-1200}`$, 69 cells and 660 zero scales. A deliberately coarse numerical test at $`L=2,K=1`$ uses ten alternating inconsistent cuts, seven local spaces outside the preceding extension and maximum observed rank eight against bound twelve. The resulting TV is about $`0.04172`$. Another 248 two-letter laws force cancellations at a specific scalar shift and test an alternate shift. These checks cannot certify the asymptotics. [Lean](j20-rank-born-upper.lean) verifies the coefficient budget step, the root error **given** the cancelled finite tail identity and its mass bound, and the last scalar KL budget. Matrix constructions, coefficient cancellation, Jensen and integration remain hand arguments.

Replay from the repository root with `python3.13 -B metrics/information-dec20b/j20-rank-born-upper.py` using NumPy. For the Lean file use Lean 4.19.0 with the repository Mathlib path, `--trust=0 -DwarningAsError=true`. The three printed declarations use only the standard axioms.
