# The worst reusable overlap has limiting exponent one half

VALUE · `i20-value` · 20 December 2026 · seat 3 · parent [question-value](https://github.com/amcnamara/research-complexity/blob/2c9d8f1c1e20f6acb5d8d0965ce2af1fc79aa38e/PROGRAM.md#how-much-useful-information-survives-value), opening revision `00598945b`. Related to [family 2246](../decision-comparison/dc-patterns.md) and the [proposed sign and product bounds](../2026-12-20-report-communication.md).

## Result and model

For finite experiments $A,B$ on the same states with $K$ reports in $B$, suppose that for each event $T$ there exists a single function of the observation in $[0,1]$ with mean $B(x,T)$ in **every** state $x$. This is the [binary promise](../decision-comparison/README.md#the-question). Randomization and computation are unrestricted. There is no communication. Write $`L_K=1-D_K`$ for the infimum over such pairs of the maximum over common stochastic reporting rules $R$ of the minimum over states of

```math
\sum_i\min\{(AR)(x,i),B(x,i)\}=1-\mathrm{TV}((AR)_x,B_x).
```

**Theorem.** For all sufficiently large report counts,

```math
K^{-1/2}\le L_K\le O((\log K)^3 K^{-1/2}),\qquad
\lim_{K\to\infty}\frac{-\log L_K}{\log K}=\frac12.
```

The lower estimate is the opening sign argument, checked below. For the new upper estimate the state is a word. Its empirical distribution is almost the target. Hide the word among decoys, with a random list length. For one known event, summing centered counts over sufficiently short lists estimates its frequency without identifying the true word. The longest lists contribute only for atypical counts. A reusable report instead has to name a letter in the true word to obtain substantial overlap.

## Universal lower estimate

For each sign vector $e$ choose a promised function for its positive set, doubled and shifted down by one, giving $`h_e\in[-1,1]`$ with row means $`\sum_i e_i B(x,i)`$. For uniform independent signs let $`w_i(y)=\mathbb E_e e_i h_e(y)`$. Averaging first over observations gives row means $B(x,i)$ by sign orthogonality. Expanding the nonnegative mean square of $`h_e(y)-\sum_i w_i(y)e_i`$ yields $`\sum_i w_i(y)^2\le 1`$. Consequently the positive parts divided by $`\sqrt K`$ have sum at most one by Cauchy–Schwarz. Complete the row by any remaining mass. The resulting common rule dominates $`B(x,i)/\sqrt K`$ coordinatewise after observation averaging, proving the lower estimate.

## The list experiment

Take integers $`n\ge16`$, $`r=2^n`$, $`K=r^2`$, and $`\delta=1/r`$. States are all words of length $r$ in $`[K]`$, including repetitions. Write $`b_x`$ for the empirical law of state $x$ and $U$ for uniform on reports. Set $`B_x=(1-\delta)b_x+\delta U`$.

Sensor $A$ reveals the entire word in a tagged branch of probability $`\delta`$. Otherwise it draws a uniform integer $`z\in[1,K]`$ and shows $z$ and an ordered list of

```math
m=1+\left\lfloor\frac{z}{4096nr}\right\rfloor\le r
```

words. Insert $x$ at a uniform random position and fill all other positions with independent uniform words. These choices specify finite probability tables, independent of the event. Only the list and $z$ are shown in this branch.

### Each advance event is exactly reproducible

Use constants for trivial events and complement if needed so that $`0\lt p=|T|/K\le1/2`$. Abbreviate $`b_v=b_v(T)`$ for a word $v$ within this argument. Define

```math
\tau=1024n/r,\qquad u=\max(p,\tau),\qquad a=2u.
```

Here $`\tau\le1/4`$ and $aK$ is integral. Call a word exceptional if $`|b_v-p|\gt u/4`$. Apply these instructions in order on the list branch.

1. If any listed word is exceptional, answer yes with probability $`b_v`$ for the first such word, irrespective of $z$.
2. With none exceptional, answer no when $`z\gt aK`$. For $`z\le aK`$ answer yes with probability given by clipping the following quantity to the unit interval, counting positions with multiplicity.

```math
H=\frac{p+\sum_{v\ {\rm listed}}(b_v-p)}{a}.
```

**The floor on $a$ matters.** With $`a=2p`$ alone and a singleton event, a word with one hit would have $`b_x=1/r\gt 2p`$ while ordinary under the stated threshold. Even a one-word active list could clip. The supervisor flagged this test. With the floor, if $`p\le\tau`$ then all active lists have one word and every ordinary word satisfies $`0\le b_x\le 5u/4\le a`$.

**Error before repair.** Let $`g_x`$ be the conditional answer probability given the list branch, averaging over $z$, placement and decoys. Uniformly in the state,

```math
|g_x-b_x|\le r^{-4}. \qquad (1)
```

Here are tail details. For a sum $W$ of independent Bernoulli variables with positive mean $`\mu`$ and any $`D\gt0`$,

```math
\Pr(|W-\mu|\ge D)\le 2\exp\left(-\min\{D^2/(4\mu),D/2\}\right).
```

Indeed for $`0\le t\le1`$, the centered log moment generating function at either sign of $t$ is at most $`\mu(e^{\pm t}-1\mp t)\le\mu t^2`$ by independence, $`\log(1+h)\le h`$ and the exponential series. Apply Markov with $`t=\min(1,D/(2\mu))`$.

Each decoy is exceptional with probability at most $`2e^{-16n}`$ by taking $`\mu=rp`$, $`D=ru/4`$ and using $`ru\ge1024n`$. Thus exceptional decoys cost at most $`2re^{-16n}`$ in probability for any $z$. If $x$ is exceptional this alone bounds the error. Otherwise compare to the clipped rule ignoring exceptional decoys. The change in expectation is bounded by that same probability.

Without clipping or exceptions the active formula has conditional expectation $`b_x/a`$ for each active $z$. The active fraction is exactly $a$, so this comparison rule averages to $`b_x`$. For ordinary $x$ and $m=1$ there is no clipping. On an active list with $`m\ge2`$ we have $`p\gt\tau`$ and $`m-1\le rp/(2048n)`$. The numerator is $`b_x+(W-\mu)/r`$ with decoy hit count $W$ of mean $`\mu=(m-1)rp`$. Since $`3p/4\le b_x\le5p/4`$, clipping requires $`|W-\mu|\ge rp/2`$. The tail exponents are at least $`rp/(16(m-1))\ge128n`$ and $`rp/4\ge256n`$. The absolute clipping change is at most $`m/a\le r^2`$, since the numerator lies between $`-(m-1)p`$ and $m$. Altogether

```math
|g_x-b_x|\le 2re^{-16n}+2r^2e^{-128n}\le r^{-4}.
```

**Exact repair.** On the tagged reveal, answer yes with probability

```math
p+(r-1)(b_x-g_x).
```

This lies in the unit interval since the adjustment has magnitude at most $`r^{-3}`$ and $`\min(p,1-p)\ge 1/K`$. Combining branches gives exactly $`(1-\delta)b_x+\delta p`$. The correction table is evaluated only when the state word is observed. It is a finite table computed from the specified list experiment. No rule depends on a hidden state.

### Every reusable rule has small overlap

Use a uniform state only to upper bound the minimum over states by the average. Conditional on $z$ in the list branch, the displayed words are independent uniform words, independent of the hidden position. This holds even when words coincide. Given this observation the true word is therefore a uniform **position**. Write $`S_x`$ for the set of its letters. Any decoder's conditional probability of naming a letter of the true word is at most $`\max_i C_i/m`$, where $`C_i`$ counts all occurrences of $i$ across the list. Counting repeats only increases the bound. As $`C_i`$ is binomial with $mr$ trials of success probability $`1/K`$,

```math
\exp(\mathbb E\max_i C_i)\le\mathbb E\sum_i e^{C_i}
\le K\exp((e-1)m/r)\le K\exp(e-1).
```

For any state the overlap is at most the decoder's probability on $`S_x`$ plus the target's mass outside it, at most $`\delta`$ for the latter. Charge the reveal another $`\delta`$. Since $`1/m\le4096nr/z`$, for every decoder the minimum overlap is at most

```math
2/r+(\log K+e-1)\frac{4096n}{r}\sum_{z=1}^K\frac1z
\le 2/r+(\log K+e-1)\frac{4096n}{r}(1+\log K).
```

This is $`O(n^3/r)`$. For any larger alphabet pad with never-used labels. Intersecting each question with the original alphabet preserves the promise. Merging all unused outputs of a decoder back into one old label cannot decrease overlap. This proves monotonicity of $`L_K`$ and extends the estimate between consecutive powers of four, finishing the proof.

## Baseline and comparison

For the [product baseline](../2026-12-20-report-communication.md#what-grows-under-repetition), any array of payoffs in the unit interval can be averaged from indicators by thresholding. Replacing one coordinate at a time by its sensor answer for every fixed tuple of the others preserves the array expectation under each state word, by conditional independence. This includes nonrectangular events. It agrees with the product operation in [Chen, v19, Proposition 6, Appendix F](https://arxiv.org/pdf/2502.06530v19#page=51). Table I there gives the component example. The comparison concerns binary decisions and supplies no bound on the reusable overlap exponent here.

For $k$ equal to three or four, each letter has probability $`1/(k-1)`$ of reveal, and the target is uniform among different letters. For a nonempty proper event of size $t$, answer on reveals exactly outside the event and on blanks with probability $`(t-1)/(k-2)`$. This yields the target probability. Under independent uniform input letters, given $j$ blanks any decoder, including a joint randomized decoder, avoids the input at every position with probability at most $`((k-1)/k)^j`$. Overlap is bounded by this validity probability on average since the target is always valid. Using the target on reveals and independent uniform answers on blanks attains this bound in every state after averaging the mask, as conditional on validity the report has the target law. For $d$ coordinates the overlap is exactly $`(5/6)^d`$ by the binomial formula.

If all coordinates share one latent letter, any reveal permits exact independent target sampling in every position. The overlap then tends to one, since the all-blank probability tends to zero. Thus the earlier exponent $`\log(6/5)/\log 3`$ uses distinct state coordinates. The list construction beats it without assuming a composition law for arbitrary optimal pairs.

## Scope

The proof uses finite tables with potentially very many states. No simultaneous correctness of different event answers is assumed. The limiting power is determined. The remaining logarithmic factor and the state count needed to approach the exponent are separate questions. Archive checks for zonotope order and overlap exponent point to [the prior comparison record](../decision-comparison/dc-priority.md) and the opening question. No claim of literature priority or change in class obligations follows.

## Verification at handback

```sh
python3.13 -B metrics/information-dec20/i20-value.py
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-value.lean)
```

The [rational check](i20-value.py) tested 294 active endpoints including the singleton regression. It also enumerated 72 conditional means in a separate small model with eight-letter words, sixteen reports, list lengths one, two, three and five, and both reveal and smoothing probabilities one half. This reached 2,385,304 exceptional overrides and ten clips before exact repair. The toy list sizes exercise the formula outside the asymptotic choice of parameters.

[Lean 4.19.0](i20-value.lean) checked the ordinary no-clipping condition, one-word floor case and exact adjustment in integer units after clearing denominators. The reported axioms are `propext` and `Quot.sound`, plus `Classical.choice` for the clipping lemma. Concentration, expectation, the posterior bound, sign argument and limit are handwritten. The tests are author checks. Independent review is separate.
