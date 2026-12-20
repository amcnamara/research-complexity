# A linear section with small conditional total correlation

**SYNTH · i20-synth-depend · 20 December 2026 UTC.** Start `484287219`. Recipient `i20-depend-orientation`. Before transfer DEPEND was testing fine hidden phases against the [four-row shift](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md). The owner reported the scale selection below as decisive at 07:17:34 UTC. Their application takes the auxiliary law proportional to the geometric mean of target and proposal and uses transport and a signed perturbation to recover contrast on many sites. DEPEND owns those further arguments. This note proves only the entropy comparison, including the posterior and atom-floor estimates, and tests a competing use of full conditionals.

## The section lemma

Consider any law $`\mu`$ on $r$ sites, each of alphabet size at most $q$. Logs are natural. For a subset $S$ write $`T=S^c`$ and let $`U_t=\bigotimes_{i\in S}\mu_{i\mid X_T=t}`$. These marginals average over the other unpinned sites. Define

```math
\mathrm{TC}_\mu(S\mid T)
=\mathbb E_t D(\mu_{S\mid t}\Vert U_t)
=\sum_{i\in S} H_\mu(X_i\mid X_T)-H_\mu(X_S\mid X_T).
```

**Lemma.** For integers $`L\ge2`$ and $`r\ge 2^L L`$, some deterministic $S$ of size $m$ satisfies

```math
\frac{r}{2^{L+1}L}\le m\le\frac rL,\qquad
\frac{\mathrm{TC}_\mu(S\mid T)}m\le\frac{2\log q}{L+1}.
```

The same inequality on total correlation holds in expectation for a uniform subset of one such size. The scale may depend on the law. First fix $L$ and then take $r$ large. This gives any prescribed small error per site on a linear section. Vanishing per-site error for a single prescribed positive fraction is a different assertion.

**Proof.** For a random permutation of the sites let $`h_j`$ be the average entropy of the next site conditional on the first $`r-j-1`$ sites, so $j$ counts the other unpinned sites. The profile is nondecreasing by conditioning, with values between zero and $`\log q`$. Put

```math
g_m=\frac1m\sum_{j=0}^{m-1}h_j,\qquad
e_m=h_{m-1}-g_m.
```

For a uniform $m$-subset $S$, the chain rule after exposing $T$ gives $`m g_m=\mathbb E_S H_\mu(X_S\mid X_T)`$. Each individual marginal in the sum defining total correlation has average entropy $`h_{m-1}`$, so $`m e_m=\mathbb E_S\mathrm{TC}_\mu(S\mid T)`$. Extend the profile constantly past its last index if needed.

Whenever $`2m\le r`$, the upper half of the first $`2m`$ terms has average at least $`h_{m-1}`$. Hence

```math
e_m\le 2(g_{2m}-g_m).
```

Start at $`m_0=\lfloor r/(2^L L)\rfloor`$ and sum over $`m=2^j m_0`$ for $`0\le j\le L`$. Even the last doubling stays within $r$. The sum is at most $`2\log q`$. Pick a scale at most the average, then a subset at most its scale average. The floor loses at most a factor two. This proves the lemma.

A sharper version follows by telescoping **all** sizes. For $`m\ge2`$, $`e_m/(m-1)=g_m-g_{m-1}`$. Consequently for $`2\le a\lt b\le r`$ some size in $`[a,b]`$ has $`e_m\le\log q/\log(b/a)`$.

## Conditioning on the posterior

For this fixed section and any label $J$ taking at most $M$ values, with any conditional law given the visible word, the relative entropy chain rule gives

```math
\mathbb E_{t,j}D(\mu_{S\mid t,j}\Vert U_t)
=\mathrm{TC}_\mu(S\mid T)+I_\mu(X_S;J\mid X_T)
\le\frac{2m\log q}{L+1}+\log M.
```

The expectation is under $`\mu`$ with the label attached. It need not equal an expectation under the proposal. In particular the label can be sampled from a mixture's posterior at the word if defined on the support of $`\mu`$. The extra cost is negligible per site for subexponential counts at fixed $L$. The result is an average bound and does not control every exterior or every label.

Here is a separate estimate when $`\mu`$ is an overlap law. Suppose $P$ has all full one-site conditional atoms at least $s$ and $`D(\mu\Vert P)`$ is finite. For every fixed section,

```math
\mathbb E_{\mu_T}\#\{i\in S:\min_a\mu(X_i=a\mid X_T)\lt s/2\}
\le 2D(\mu\Vert P)/s^2 .
```

Order the sites of $S$. At each step the conditional under $P$ given the exterior and preceding sites retains the atom floor by averaging. For each exterior average this kernel over preceding sites using their $`\mu`$-law. Convexity of relative entropy bounds the divergence from the coarse $`\mu`$-marginal to this averaged kernel by the mean step divergence. A bad site differs in TV by at least $`s/2`$, so costs at least $`s^2/2`$ by Pinsker. Summation uses the chain rule, dropping the nonnegative divergence on $T$.

These estimates use neither an interaction bound nor a sign hypothesis. They give no contrast guarantee by themselves.

## Why a stronger entropy comparison fails even at fixed sign

[Caputo, Menz and Tetali, v3, Theorem 2.1](https://arxiv.org/pdf/1405.0608v3#page=4) needs heat-bath ergodicity and $`\gamma+\kappa\lt1`$. The coefficients in (2.1)–(2.2) take suprema of conditional ratios and their variations over all exteriors before forming weighted row sums. A positive finite law is ergodic, but small [mean mixed log differences](i20-depend.md#a-tail-bound-with-the-right-scale) do not give those suprema. In fact even the approximate tensorization conclusion can fail uniformly on linear sections.

Use the [nearest-center law](i20-depend-moment.md#most-weight-lies-in-good-regions) of `f337fc455` on a binary word $Y$ of length $r$. Now make $`Y_i`$ the **first visible bit** of triple $`X_i=(Y_i,B_i,C_i)`$. Conditional on $Y$, sample the last two bits independently across triples with probability $`2^{1_{\rm even}(Y_i,b,c)}/6`$ for each pair $`(b,c)`$. The normalizer is six for either first bit. Each triple conditional has atom floor $`1/18`$ because the first-bit probabilities are one third and two thirds. The alternating log odds are always $`4\log2`$, since the first-bit contribution cancels. All inter-triple mixed log differences are exactly those of the first-bit law, giving $`\mathbb E W=O(r^{-4})`$ as in the parent.

Fix **any** $m$-subset with $`m\ge\alpha r`$ for fixed $`\alpha\gt0`$. The parent maximum atom bound yields $`H(Y_S\mid X_T)=H(Y_S\mid Y_T)\ge m\log2-o(r)`$. Two consequences separate the possible comparisons.

1. A product built from the full conditional at any one anchor per exterior has first-bit probabilities one third or two thirds at each site. The average forward divergence to this product is at least $`mD(\mathrm{Ber}(1/2)\Vert\mathrm{Ber}(1/3))-o(r)`$. Indeed project to first bits and sum the marginal divergences, dropping total correlation. The sum of the average marginal divergences from fair bits is at most $`m\log2-H(Y_S\mid Y_T)=o(r)`$. Pinsker and Cauchy–Schwarz give summed absolute deviations $`o(r)`$, which change the cross entropy against either biased reference by $`o(r)`$. This argument allows the anchor to depend on the exterior. The coarse product in the lemma uses different marginals.
2. Let $Z$ be the index of a nearest center with deterministic tie-breaking. On the parent's good event, changing any one first bit keeps this index. Thus $`H(Z\mid X_{-i})\le 2\epsilon\log2`$ for every $i$, where $`\epsilon=2r^{-8}+2r^{-6}`$. Indeed the index is constant on a fiber containing a good word, and otherwise takes at most two values. Yet

```math
H(Z\mid X_T)\ge m(\log2-h(1/3))-o(r)
```

with $h$ binary entropy. To see this, the first-bit law is within $`O(\epsilon)`$ in TV of the parent's uniform sending-index experiment with independent one-third bit flips, including the inferred index in place of the sent one. On successful transmissions the nearest index is correct and the parent density dominates that joint submeasure by its bound on the normalizer. Thus $`H(Y_S\mid Z)\le m h(1/3)+o(r)`$ by finite entropy continuity on alphabets of log size $`O(r)`$. Subtract this upper bound from $`H(Y_S\mid X_T)`$.

Apply approximate tensorization in each section to the indicators $`1_{\{Z=z\}}`$, sum over $z$ and average the exteriors. A common constant $C$ would imply $`H(Z\mid X_T)\le C\sum_{i\in S}H(Z\mid X_{-i})`$, impossible for bounded $C$. The same contradiction holds if the sections with bounded constant have probability tending to one, since exceptional sections contribute $`o(r)`$ entropy. This tests factorization alone. It is no counterexample to a mixture lower bound.

## Closest pinning results and verification

- [Coja-Oghlan and Hahn-Klimroth, v2, Theorem 1.12](https://arxiv.org/pdf/1905.13619v2#page=6) gives approximate extremality in cut distance after random pinning. The required cost here is relative entropy on a linear section.
- [Anari, Gao and Rubinstein, v1, Lemma 10](https://arxiv.org/pdf/2408.09442v1#page=7) sums squared TV errors along a random permutation with a fixed conditioning lag. The entropy profile above uses the same chain-rule principle and chooses a multiplicative scale before selecting a section.
- [Austin, v4, Lemma 8.3](https://arxiv.org/pdf/1809.10272v4#page=31) bounds both total and dual total correlation after pinning, with a pin count depending on initial dual total correlation. This can cost all sites here. In the first-bit example the initial dual total correlation of the triples is at least $`r(\log2-h(1/3))-o(r)`$, by the entropy chain rule and cancellation of the added pair entropies.

[Lean](i20-synth-depend.lean) checks `PinnedEntropy.step`, `select_scale` and `harmonic` for a bounded monotone profile. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero report only `propext`, `Classical.choice` and `Quot.sound`. Run from the repository root with a matching Mathlib build.

```sh
p="$PWD/metrics/information-dec20/i20-synth-depend.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```

The entropy interpretation, posterior bounds and first-bit construction are handwritten. The latter uses the parent's existence and noise estimates. Searches included approximate tensorization, entropy decrement, pinning, conditional total correlation and correlation rounding. No priority or independent verification claim is made. Historical class claims are unchanged.
