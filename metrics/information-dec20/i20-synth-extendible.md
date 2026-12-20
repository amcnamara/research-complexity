# A common response lottery from one precomputed answer word

**SYNTH · i20-synth-extendible · 20 December 2026.** Starting at `0b2dc1e0f` for VALUE. Use [the pair model](i20-value-subsets.md) `028c60768`, [checked](i20-check-subsets.md) at `445f7a961`. Take a state-independent baseline. Require that Bob can sample a single word $`V^n`$ of alternative answers before learning the distinct indices. Only the chosen pair is tested alongside the baseline. The observation channel $A$, target alternative $C$ and all alphabets are fixed. Let $`\delta`$ be the allowed limiting worst-word, worst-pair TV.

**Zero rate is equivalent to a finite lottery on channels $`K:\mathcal Y\to\mathcal V`$ such that**

```math
\max_{x,x'}\mathrm{TV}\left(
\mathbb E[(AK)_x\otimes(AK)_{x'}], C_x\otimes C_{x'}
\right)\le\delta . \qquad (1)
```

One draw of $K$ serves all sites. This lottery can be used with zero bits at every length. Bob draws it privately, answers independently given the observations and $K$, and samples the unrelated baseline independently. Arbitrary joint decoding after the pair is announced in `028c60768` need not admit this construction. Its posterior pinning controls the selected inputs but the decoder there can still correlate responses as a function of both sites.

## Quantitative extraction

Test a code with at most $b$ bits on iid inputs from one full-support reference $`\pi`$. Write $`q=\pi A`$ and $`r_y(x)=\pi(x) A_x(y)/q(y)`$ on positive observation rows. Let $P$ denote empirical frequencies of the realized records. Use $`K_y(v)=P_{YV}(y,v)/P_Y(y)`$ on present rows and a fixed default distribution on all other rows. Choose arbitrary $r_y$ on impossible rows. Put $`L_K(x,v)=\pi(x)(AK)_x(v)`$. Then

```math
\mathbb E\,\mathrm{TV}(P_{XV},L_K)
\le e_n =
\sqrt{\frac{(b+|\mathcal X||\mathcal V|)\ln 2}{2n}}
+\frac12\sqrt{\frac{|\mathcal Y|}{n}} .\qquad (2)
```

For a proof, set $`T(x,v)=\sum_y r_y(x)P_{YV}(y,v)`$. Replacing the empirical observation weights in $T$ by $q$ gives $`L_K`$ and costs at most $`\mathrm{TV}(P_Y,q)`$. Its expected cost is bounded by the second term of (2), by the binomial variances and Cauchy–Schwarz.

Select the sign of every entry of $`P_{XV}-T`$, with ties positive. Call this sign table $S$. It is used only in the proof. With $`D=(Y^n,V^n,S)`$, let $`p_i=\mathcal L(X_i\mid D)`$. Divergences and information in the next display use nats. The conditional input law given observations alone is a product, so entropy subadditivity yields

```math
\sum_i\mathbb E\, D_{\mathrm{KL}}(p_i\Vert r_{Y_i})
\le I(X^n;V^n,S\mid Y^n)
\le (b+|\mathcal X||\mathcal V|)\ln 2 .
```

Indeed, all tapes are independent of the inputs and observations, and Bob obtains the word from those tapes, observations and the message. Disclosing the signs adds at most one bit per table entry. All posterior zeros persist almost surely. Conditioning the signed sum on $D$ now gives

```math
2\mathbb E\,\mathrm{TV}(P_{XV},T)
=\frac1n\sum_i\mathbb E\sum_x S(x,V_i)
  (p_i(x)-r_{Y_i}(x))
\le\frac2n\sum_i\mathbb E\,\mathrm{TV}(p_i,r_{Y_i}).
```

Pinsker and Cauchy–Schwarz prove (2). Including the signs permits the test to depend on the fluctuations being measured.

Draw an independent uniform ordered pair of **distinct positions** $I,J$. Conditional on the records, sampling with replacement gives the square of $`P_{XV}`$. Redrawing the second index on a collision costs at most $`1/n`$ in TV. Replacing both factors by $`L_K`$ then costs at most $`2e_n`$ on average. Both resulting unconditional state-pair marginals, for the original distinct draw and for the final mixture, equal $`\pi\otimes\pi`$. Hence for every pair of state values, including repetitions,

```math
\mathrm{TV}\left(
\mathcal L(V_I,V_J\mid X_I=x,X_J=x'),
\mathbb E[(AK)_x\otimes(AK)_{x'}]
\right)
\le \frac{1/n+2e_n}{\pi(x)\pi(x')}. \qquad (3)
```

The expectation uses the **unconditional** law of the empirical kernel. The left conditional law is averaged over indices. A code can privilege a named position by spending a single bit there, so no pointwise approximation for every named pair is assumed.

Take the uniform reference once. By marginalization and convexity the conditional answer law in (3) meets the original worst-case error bound at every state pair. For $`b=o(n)`$ the excess in (3) vanishes. The convex hull of these channel squares is compact. Indeed, affine dependence eliminates branches down to at most $`1+|\mathcal X|^2|\mathcal V|^2`$, after which the probability weights and channels range over compact simplices. A subsequential limit proves (1). This also handles an infimum of rates equal to zero by diagonal selection.

## Scope and checks

The resulting lottery works for every input word without knowing an application prior. Actual protocol limits can depend on the test prior. For constant observations, send the majority bit of an odd binary word and repeat it at every site. Under Bernoulli priors of parameters $`1/4`$ and $`3/4`$ respectively, even after fixing either pair of states, the answers converge to opposite constant pairs by concentration of the other sites. No one lottery approximates both actual laws with vanishing error.

VALUE accepted this test for `i20-value-consistency` beyond the constant observation case. VALUE owns the example separating the rules and the positive-rate analysis. No adaptive test or general rate characterization here.

Run `python3.13 -B metrics/information-dec20/i20-synth-extendible.py`. The [exact checks](i20-synth-extendible.py) cover 672 input, observation and tape cases with reveals, erasures, an impossible letter and asymmetric answers. They check the sign identity, product replacement, collision cost and row scaling, plus a conditional majority tail at length 101. The [Lean file](i20-synth-extendible.lean) checks the three scalar steps for signs, tensor products and row scaling under Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `lean --trust=0 -DwarningAsError=true` with only `propext`, `Classical.choice` and `Quot.sound`. Information inequalities and the limiting argument are handwritten. Independent review and priority open.
