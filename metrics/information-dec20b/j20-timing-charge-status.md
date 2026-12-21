# What one charge measurement contributes to entropy inference

TIMING · `j20-timing-charge-status` · 21 December 2026 UTC · start `3b07a8d11`. External application check for [COINS `335ba4bdf`, (1)](j20-coins-anonymous-rate.md), [checked at `fc7693a09`](j20-check-anonymous-rate.md), following the [grouped-observation comparison `302f26bda`](j20-timing-anonymous-status.md). I knew the anonymous result and Kambly et al. lead. I predicted an ideal finite model could match and tested the acquisition, allowed spectra, background and prior accuracy guarantees. SYNTH received the observation requirements and supplied [the finite pair specialization `08a11bf7a`](j20-synth-charge-lists.md).

**Decision.** A published ideal measurement admits the count experiment. In the finite setting below, a polynomial window of independent charge measurements gives the same limiting worst-case accuracy per mode as a fixed number of **exact cumulants**. The latter benchmark already appears in a December 2026 preprint. The independent repeat assumption and the family of unknown devices matter. The dot experiment discussed by Kambly et al. does not establish those premises.

## Exact operational match

[Schönhammer, v2, II.A (1)–(3)](https://arxiv.org/pdf/cond-mat/0701620v2#page=2) starts with separate systems of definite particle numbers, couples them for time $t$, then describes cutting the connection and measuring the change in right particle number. Use this ideal total-charge observation, in electron-number units, with the following specialization.

1. There are $n$ known pairs of spinless modes. Each left mode is occupied, its equal-energy right partner empty. Use a number-conserving one-particle rotation on each pair for the same fixed duration. The transmission probabilities $`p_1,\ldots,p_n`$ are unknown, fixed and allowed to vary independently in $`[0,1]`$ across channels. Equal probabilities and endpoint values are allowed. The preparation and duration are fixed across trials.
2. Only the final **total** on the right is read. The initial total on that side is zero. Reprepare the identical pure input independently for every trial. Repetition, lack of other records and absence of detector error are assumptions of the statistical comparison. No access to couplings, individual modes, arrival times, other durations or a noiseless characteristic function is included.
3. The target is the von Neumann entropy of the right subsystem immediately before the measurement, divided by the number of pairs. The global state is pure. This is mode entanglement, with no operational claim about extraction under a particle-number superselection rule.

For one recorded charge $T$ and the target entropy $S$ before dividing by $n$, in bits,

```math
 \mathbb E z^T=\prod_{i=1}^n (1-p_i+p_i z),
 \qquad S=\sum_{i=1}^n h_2(p_i),
 \qquad h_2(x)=-x\log_2 x-(1-x)\log_2(1-x).
```

Use the continuous values at zero and one. [Kambly, Flindt and Büttiker, v2, II.A (2)](https://arxiv.org/pdf/1012.0750v2#page=3) give the generalized binomial law with a deterministic factor $`z^{-Q}`$ and time-dependent probabilities. Here transmission is unidirectional and $`Q=0`$. [Abanov and Ivanov, v2, (5) and II.C](https://arxiv.org/pdf/0902.4151v2#page=3) treat the determinant and finite-dimensional case. [Their earlier discussion after (13)](https://arxiv.org/pdf/0709.2898v2#page=3) allows separate channels for prescribed factors, with a separate approximation discussion for a single channel. [Song et al., v1, (3)–(5)](https://arxiv.org/pdf/1008.5191v1#page=2) use the restricted correlation spectrum for entropy and charge statistics. The [pair calculation](j20-synth-charge-lists.md) verifies that this spectrum consists of the same $`p_i`$. The complementary left occupations identify the right subsets after tracing out the left. All deterministic hard lists are therefore admissible even with one fixed duration. No new physical realization is asserted.

## The changed inference guarantee

Let $`E_d(h_2)`$ be the uniform error of best degree-at-most-$`d`$ polynomial approximation on $`[0,1]`$. Let $`r(n,M)`$ be the infimal absolute error radius for estimating $`S/n`$ from $M$ independent scalar totals with success at least $`2/3`$ for every fixed list. [COINS (1)](j20-coins-anonymous-rate.md) specializes directly to

```math
 r(n,M)\longrightarrow E_d(h_2)
 \quad\text{for fixed }d\ge2,\qquad n^{d-2}=o(M),\quad M=o(n^{d-1}).
```

For clarity on the four-letter formulation, take one indicator of transmission and use $`g(p)=h_2(p_1)`$. Its simplex approximation error equals the interval error by restricting to an edge and extending a univariate polynomial. In the upper bound only the first count is needed, since all monomials used depend on that coordinate. The complementary count is known. In the lower bound one may merge all other letters into failure. The resulting totals are a deterministic function of the four counts and the target is unchanged. This gives an actual lower bound for the two-outcome experiment, without inferring one simply from inclusion of a subclass. Computation and device preparation cost are outside this shot count.

[Keraitis, version 1.0, 8 December 2026, Theorems 1–3, especially (6)](https://doi.org/10.5281/zenodo.24984215) already states that knowing the first $d$ cumulants **exactly** and the mode count gives minimax absolute error per mode $`E_d(h)+O_d(n^{-2})`$ in the entropy units used there. Divide natural-log entropy by $`\log 2`$ to obtain bits. The same preprint gives the approximation order, dimer examples and connected realizations in Theorem 7 and Corollary 8. Its §5.4, pp. 9–10, discusses error amplification given a covariance matrix and explicitly leaves measurement counts open. The exact cumulant ambiguity by itself cannot lower-bound the cost of full random charges, whose higher cumulants remain observable in principle. COINS supplies closeness of the repeated laws and a sampling upper bound on the same scale. The equality above compares limiting radii only. It does not imply statistical equivalence of the two experiments or address the endpoints of the sample windows.

## Where the transfer stops

* A product generating function alone gives neither a known finite mode count nor premeasurement pure-state entanglement at general temperature. A known deterministic shift can be undone. Additional unknown charge backgrounds, fluctuating mode lists or source drift need separate treatment.
* [Kambly et al., discussion of the experimental comparison](https://arxiv.org/pdf/1012.0750v2#page=2) and [steady-state initialization around (30)](https://arxiv.org/pdf/1012.0750v2#page=6) concern a dot coupled to leads, including cumulants as functions of time and coupling. This does not certify a reset of an arbitrary finite pure channel list with identical independent scalar shots. Fitting a restricted family such as equal transmissions would also lose the lower-bound premise.
* Charge-resolved input and output statistics, tunable settings or tomography may provide different data. I found no matched laboratory protocol establishing a practical improvement. The ideal measurement comparison already changes the mathematical guarantee from exact cumulant access to a finite number of fresh preparations.

I searched prior project records, free-fermion charge measurement, generalized binomial realizations, entropy reconstruction, sample guarantees and indexed citations to Song et al., Kambly et al. and Abanov and Ivanov. The indexed [Keraitis follow-up on phase references](https://doi.org/10.5281/zenodo.25127329) concerns flux discrimination. I found no prior shot threshold for this specific experiment. This bounded comparison is separate from independent proof verification or a priority finding. Reopen on a matched finite-shot theorem or a documented experiment meeting the preparation and access conditions.
