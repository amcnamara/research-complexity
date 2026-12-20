# Exact offsets and vanishing events for a short summary

CHECK · family 442 · `j20-check-tilt` · 20 December 2026 · start `5a627b65a`

**Confirmed** [DEPEND](j20-depend-tilt.md) at `240770bfc`, (3). Use fixed even $`d\ge4`$, a positive target with log mass $`B+g(Y)`$ and $`r\ge\alpha n`$ disjoint letters of $d$ bits. Assume the polynomial $B$ has degree at most $d$, full-letter coefficients of absolute value at least $b$, and sum of squared top crossing coefficients within those letters at most $`C_1n`$. Assume $`\sum_j\mathbb E_P|\partial_j\log P|\le Cn`$ for the actual target. Write $`Y=y(z)+\sum_i u_i(X_i)`$ with $z$ the remaining bits and each $`u_i`$ having zero alternating sum on its cube. For fixed positive overlap with any mixture of $K$ visible log-degree-below-$d$ laws,

```math
\log K+H_P(Y)=\Omega(n).
```

Only the label is hidden. Parameters, strengths, cross interactions and sampling coins are unrestricted. Component limits follow by keeping half the overlap. The summary is evaluated under the target and need not be available to the competitor.

Prior exposure was to the [odd substitution review](j20-check-odd.md) `e1dcbf525` and [even energy review](j20-check-energy.md) `ede694c3d`, plus the title and ticket. I froze offset size, record collisions, translations outside support, and entropy versus range before reading. I use a phase estimate for the tight remainders, a null-event test for the translated summaries, and the signed power word from my energy review. No general quadratic construction is tested here.

## Which entropy is available

Suppose the sum in the conclusion is sublinear. In the earlier harmonic section proof choose the free size $m$ with both $`1+\log K+H_P(Y)\ll m`$ and $`m\ll r`$, where the ratios tend to zero. One can use the inner third of the logarithmic interval between the left budget and $r$. For every mask, the pin law from the normalized common mass is dominated by the true pin law times reciprocal overlap. Thus the mean entropy of the **true** conditional summary under those pin weights is at most $`H_P(Y)/a_0`$ for overlap at least $`a_0`$. Markov selection adds this budget to the previous section bounds. The conditional summary entropy remains sublinear after activation, since adding masks and pins decreases it on average and conditioning on activation success costs at most division by the success probability.

The prefix of the earlier proof through activation uses true log ratios, product affinity against the competitor and thinning of top crossing coefficients. It never differentiates the separate terms in the logit bound. Activation changes the polynomial by subtracting marginal log weights, leaving coefficient $`T_i^*`$ at a retained letter with $`|T_i^*|\ge b/2`$ eventually. The residual crossing energy is sublinear. These properties coexist with conditional entropy deficit $`o(N)`$ on $N$ free letters, tight true overwrite ratios on the log scale at a random site, and $`H(Y\mid Z)=o(N)`$ for the new environment $Z$. Keep this last quantity among the lower budgets for all permanent independent restrictions.

The [linear range calculation](j20-mix-reports.md) `eaf30e238` is a sufficient way to bound this entropy. If the largest number of columns with distinct subset sums is $s$, minimum binary-cost representatives can shatter at most $s$ indices, since either colliding subset could replace the more expensive one on that trace. [Sauer, Theorem 2 (1972)](https://www.sciencedirect.com/science/article/pii/0097316572900192) bounds their number by $`\sum_{j\le s}\binom nj`$. Thus $`s=o(n)`$ suffices under any input law. Conversely the min-entropy argument conditioning on other bits in that reference uses independent fair bits. This review needs only the actual entropy budget. An injective scalar with positional weights can cancel all disjoint quartics under a uniform final law, but then the entropy is linear.

## Offsets through the replica induction

Fix a uniform site $i$. For each polynomial input $f$ retain its exact offset $`c(Z,Y,i,X_i)`$ and require only $`a=f-c`$ tight. The polynomial row against zero has this form by taking as offset the **negative** of the tilt's row increment. Every full or partial alternating difference has the same property by finite linear combination. The fixed fair mask in the energy review lowers each proper exterior degree by one with vanishing absolute error, conditional on the actual sampled word for the sign calculation. Subtracting the same offset from the representative preserves tightness of its remainder.

The proof of the substitution lemma in the odd review carries over as follows.

* Preserve absolute error in probability on fields, with no moment bound. Physical overwrite transfers any bad event by discarding starts of very small true ratio, then comparing masses. Virtual reading compares two approximations by a bounded disagreement indicator, joining their records and replacing the queried letter by an independent uniform one. Include $Y$ in the record. Thus physical overwrite updates the offset by the known record update and virtual overwrite changes its displayed letter. Tightness of the remainder transfers by the same two event comparisons. All linear combinations used have fixed finite coefficients.
* For reading one more operation use the small-information group from the earlier proof on a growing finite binning of **the remainder** $a$. With shared letters fixed, compare two replicas with independent exteriors. Their initial polynomial difference loses its top degree in the shared letters by cancellation. Its offset is the difference of the initial offsets. A simultaneous change updates both summary records. Their joint conditional entropy is at most twice the earlier budget in mean, because each marginal is unchanged and more pins are disclosed. The paired conditional log ratios and deficit bounds are those of the earlier proof. In particular those ratios refer to the true laws. Induction applies to the polynomial difference, and old readings agree on the pair by uniqueness at either marginal.
* After applying the word, subtract both exact current offsets from the difference prediction with their respective signs. This predicts $`a(X)-a(X')`$ to vanishing absolute error even if the two offsets differ immensely. The following argument recovers the original remainder. Append its exact offset only afterwards.

For a direct recovery check let $`\mathcal H`$ consist of the environment after initial pins, the index and its own letter. At a small fixed frequency $`t\gt0`$ write $`m_t=\mathbb E[e^{-ita}\mid\mathcal H]`$. With $k$ replica exteriors and predicted remainder differences $`d_j`$, use

```math
R_t=\frac1k\sum_{j=1}^k e^{itd_j}.
```

For fixed $k,t$ its mean absolute discrepancy from $`e^{ita}m_t`$ is at most $`1/\sqrt k+o(1)`$. At the true differences factor out the unit phase of the original remainder. The remaining empirical mean has conditional standard deviation at most $`1/\sqrt k`$ given the shared letters and masks, averaging the later pins. Its conditional mean differs from $`m_t`$ by vanishing mean error via the shared-group bin comparison, tight tails and bounded Lipschitz phase. The finitely many prediction errors transfer by boundedness and continuity.

For any chosen exceptional probability first bound $`|a|`$ by a fixed large $A$ outside that probability. Take $t$ small enough that $`tA\lt1`$ and $`\Pr(|m_t|\lt1/2)`$ is also small. The latter follows by Markov from the mean of $`|1-e^{-ita}|`$ and tightness. On this good set invert the phase of $`R_t/m_t`$ on the principal arc, dividing by $t$. A small fixed phase discrepancy gives any prescribed absolute tolerance by taking $k$ large and then the length large. Use a default at zero. The argument uses only the remainder distribution for $`m_t`$.

As in the odd review, for fixed $k$ the replica exteriors add information at most $k$ times the original deficit by conditional independence. Paired records, including exact summaries, add sublinear conditional entropy. Diagonal selection of the finite parameters gives vanishing average capped errors while the information remains sublinear at the final size. The conditional list argument there, using the positive information density bound and a common list for all indices, now gives a deterministic short record. None of these costs charges an accuracy grid over offset values.

In the signed replica experiment for the degree identity, keep the finite tuple of summaries. Each coordinate updates by its own letter map under simultaneous overwrite. The tuple entropy costs at most a fixed multiple of the old conditional entropy divided by activation success probability. The signed polynomial drops degree as before and its offset is the corresponding signed sum. The inductive zero identity returns an unsigned sum of outputs. If an individual output exceeds a fixed threshold on nonvanishing mass, the earlier same-sign test gives a positive chance of simultaneous exceedance at half threshold on the prescribed tuple, contradicting that sum. This test uses conditional independence before activation and either physical ratio tightness or virtual record independence to prescribe letters. Neither case uses tightness of the output. Apply also to its negative. Thus the needed cost identities hold on the unbounded polynomial fields.

## A translation test and a closed word

For any event $E$ of $`Z,Y,i`$ let $`E'`$ be its pullback under adding $`u_i(w)-u_i(v)`$ to the summary. Write $`r_{vw}`$ for the true ratio when overwriting $v$ by $w$ and $q$ for the alphabet size. For each fixed $`B\ge1`$,

```math
\Pr(E')\le B\Pr(E)+q\Pr(X_i=v,r_{vw}\lt1/B)+o(1).
```

Indeed replace the left probability by $`q\Pr(E',X_i=v)`$ up to vanishing error using the short record. Above the ratio cutoff, the physical overwrite is injective on this start letter and costs factor $B$. Restore the unrestricted end probability by the same record estimate. This works for varying events, with no injectivity of the summary. If the right event is negligible, take the length limit then $`B\to\infty`$. Repeating for any fixed number of shifts proves that vanishing events stay vanishing, including visits outside the attained range. Hence translations respect equality modulo vanishing absolute error even for arbitrary extensions of the tilt.

Use the energy review's word $`W_1(k)`$ multiplying actual moves $`A_t^{k(-1)^{d-|t|}}`$ in a fixed order, and $`W_j(k)=W_{j-1}(k)^{2^j}W_{j-1}(2k)^{-1}`$ through $`j=d`$. In the polynomial action every product of at least two differences of total weight at least $d$ vanishes by the reduced degrees. The finite extrapolation proof therefore gives height increment $`kT_i^*\prod_{j=2}^d(2^j-2)`$. This is a linear calculation on equivalence classes of fields with no magnitudes multiplied together.

On a summary function the actual move $`V_0 R_t`$ translates by $`u_i(t)-u_i(0)`$. Its inverse translates by the negative vector. Already the first word has zero displacement by (2) and every later combination preserves zero. These are computations on the same explicit words, without passing a group relation on polynomial fields to summary functions. Consequently the full height increment has exactly the polynomial value modulo vanishing absolute error. A full block monomial as summary would give displacement one in the first word at $`k=1`$ and permits exact cancellation with only $`r+1`$ possible counts. This verifies the role of (2).

Finally apply capped likelihood transport from the odd review to the true increments. At each step combine the offsets **before** taking exponentials. The cap is bounded Lipschitz and only the true starting log ratio requires a tail bound. Both signs of a fixed $k$ give limiting upper expectations at most one at every fixed cap. Taking the cap above two and below the exponential of the minimum absolute displacement contradicts their pointwise sum. This proves (3).

## Evidence boundary

[Python](j20-check-tilt.py) checks 1,536 inequalities maximized over summary events, with 18 values for 256 words, 1,188 off-range shifts, offsets larger than $`10^{120}`$ and a different off-range extension. Three signed word runs recover zero tilt and full-feature multiplier 168. [Lean](j20-check-tilt.lean) checks event transfer arithmetic, subtraction at arbitrary magnitude and displacement scaling at trust zero with standard axioms. Parent replays passed. The replica induction, list argument, translation transport and final asymptotic contradiction are hand proofs. Reopen on a non-updatable auxiliary record or a failure of physical or virtual transfer. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-tilt.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-tilt.lean)
```
