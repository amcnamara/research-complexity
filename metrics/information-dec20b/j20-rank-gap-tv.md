# A common reset does not restore uniform polylogarithmic scalar width

RANK · `j20-rank-gap-tv` · 20 December 2026 · start `15d7da2f1`. Hand proof conditional on the earlier finite rotation block. Independent review of this transfer and priority open.

## Claim

For every sufficiently large horizon $N$ choose a stationary real quantum instrument with 13 symbols and dimension 2593. Its average channel has a common reset of probability $`1/2`$. The minimal unobserved update has simple eigenvalue one and all its other eigenvalues have modulus at most $`1/2`$. Replace each emitted symbol independently by a uniform one with probability $`1/100`$. For the resulting law $`P^{(N)}`$ and some absolute $`a_0\gt0`$,
```math
 \inf_{\mathrm{bond}(\phi)\le 2^{a_0(\log_2 N)^{1/35}}}
 \mathrm{TV}(P^{(N)}_{1:N},|\phi|^2)\longrightarrow 1 .
 \qquad (1)
```
The competitors are normalized complex scalar open-boundary tensor trains in chronological order. They may depend on the target and horizon, with arbitrary precision, phases and separate matrices at each site. They have no free additional mixture labels. TV is half the one-norm on the full word. Thus the fixed error $`1/8`$ already excludes any uniform polylogarithmic width. Each source uses a homogeneous rule, fixed at every length. **Two probabilities vary across the family.**

The instrument is usually inactive. A long active interval is very unlikely, yet the record contains many chances for such an interval. Requiring a particular pattern of repeated observations makes hidden reentry and extra internal updates negligible even relative to the small mass of that pattern. The proof compares conditional affinities on whole windows, including the cost of observing the pattern.

## Finite input from the earlier construction

We use the following facts from [the homogeneous loader, (2)–(4) and (8)](j20-rank-homogeneous.md) `98fac7567`, [checked separately](j20-check-homogeneous.md) `18f9790b0` using [the finite repeated-flag block](j20-rank-fixed-puri.md) `a4489ee50` and [its review](j20-check-fixed-puri.md) `49fb89823`. This is the point where the analytic separation enters.

There is a fixed real instrument with letter maps $`\Phi_x`$ on dimension 216, alphabet $`\mathcal X`$ of size 11, including a reset letter. For each large integer $k$ there are
```math
 s=\Theta(k^7),\qquad \xi=2^{-\Theta(k^6)},\qquad d=2^{k-2},
 \qquad \mathcal C\subseteq\mathcal X^s
 \qquad (2)
```
with these properties.

1. Each $`x\in\mathcal C`$ starts with reset. The probability $`B(x)`$ of emitting it under the loader does not depend on the incoming density, and $`B(\mathcal C)\ge 2^{-20s-2}`$.
2. The words in $`\mathcal C`$ encode tuples of letters of a block law $`H_k`$. There is one distinct codeword per letter at each site, with length fixed for that site, concatenated between a common reset and finish. Every tuple has a code. Decoding $`B(\cdot\mid\mathcal C)`$ gives TV at most $`\xi/4`$ from $`H_k`$.
3. No normalized law obtained by squaring the Euclidean norm of a chronological complex train on these tuples with internal and terminal dimensions at most $d$ is within TV $`\xi`$ of $`H_k`$.

Specifically, in (8) of the loader take $`T_*=100000`$, $`b_0=10^7 k^5((T_*+1)k+2)`$, $`\xi=2^{-b_0}`$, $`(T_*+2)k`$ rotations of alphabet size $`2^{36 b_0}`$, and loader accuracy $`\xi/4`$. The tag length $`36b_0`$ per rotation gives the lower order of $s$ and the digit program gives the upper order. The common scaling $`\gamma=2^{-10}`$ gives property 1. Property 3 is for a vector output, including arbitrary matrices on an entire rotation as justified by the segment spans in the cited application. A lower bound against just scalar trains on the individual bits would not suffice.

## Source and gap

For the integer $s$ of (2) let
```math
 \delta=2^{-s^2},\qquad g=4s^3,\qquad \alpha=2^{-g},
 \qquad L=s^4,\qquad n=(2s+1)L .
 \qquad (3)
```
Use one inactive basis state and 12 active labels, each carrying the 216-dimensional register. The labels are a separator $`\#`$ and the loader letters. Thus the total dimension is $`1+12\cdot216`$. The output alphabet is these labels and an inactive blank. Each step emits the new label, or blank when inactive.

* From inactive, enter the separator with probability $`\alpha`$, preparing a fixed real density, and otherwise stay inactive.
* From active, reset to inactive with probability $`1/2`$. Conditional on surviving, hold the label and register with probability $`1-\delta`$. Otherwise **advance**. From the separator apply the loader and take its letter as label. From a letter return to the separator preserving the register.

These are completely positive maps by reading the orthogonal label first, applying the indicated instrument and writing the new label. The sum preserves trace. No run length is stored. The branches, including replacement noise, can all use a constant number of discarded indices, for instance by the Choi rank bound on each symbol map.

The average is $`\tfrac12\Delta+\tfrac12 V`$ where $`\Delta`$ prepares the inactive state on every input and $V$ is a channel, since $`1-\alpha\ge1/2`$. On traceless matrices the action is $`V/2`$, with spectral radius at most $`1/2`$ by bounded powers of channels. The trace quotient has eigenvalue one. Thus there is a unique stationary density, used as initialization. It is real by conjugation. The minimal future-word representation is a quotient of the reachable subspace by the invisible subspace. Both are invariant under the sum. Its spectrum with multiplicities is a sublist of the physical spectrum and it retains one by stationarity and normalization. Observation does not change the physical sum, so the same conclusion holds for both laws.

## Test in a window

Use consecutive windows of length $`g+n`$. At a common positive past before a window, **marginalize its first $g$ outputs** for a local comparison. If $p$ is the active probability, ignoring one output takes it to
```math
 p/2+(1-p)\alpha\le p/2+\alpha .
```
So just before the $n$ tested sites it is at most $`2^{-g}+2\alpha=3\alpha`$, uniformly over pasts. The first tested label is active with probability at most $`3\alpha`$, and is a fresh entry from inactive with probability at least $`\alpha/2`$.

For $`x=x_1\ldots x_s\in\mathcal C`$, let
```math
 W(x)=\#^L x_1^L\#^L x_2^L\#^L\cdots x_s^L\#^L .
 \qquad (4)
```
Here each power repeats an individual symbol. Let $E$ be the event that the observed tested part equals one of these words. There is one tested string per tuple, with no many-to-one decoding. For a specified observed letter, write $`a=99/100+1/1300`$ for the probability given a matching clean letter and $`b=1/1300`$ otherwise. Put $`\lambda=b/a`$, so $`2\lambda\lt1/2`$. A clean string with $m$ mismatches to $`W(x)`$ has observation probability $`a^n\lambda^m`$.

### Good paths

A stretch is a maximal nonempty interval of active labels inside the tested part. Count only advances between consecutive active sites inside that part. A hidden path for $`W(x)`$ is good when it has one stretch, exactly $`2s`$ advances and $`m\lt L`$.

Each of the $`2s+1`$ displayed slots contains a matching site because a completely missed slot costs $L$ mismatches. Choose one match in each. All are in the same stretch, and consecutive chosen labels differ. Thus there is at least one advance between each pair and hence exactly one, with none before the first match or after the last. The stretch therefore starts and ends at the separator, producing precisely the ordered loader calls $`x_1,\ldots,x_s`$.

For this path the mismatch count is the sum of the numbers of initial and final blanks and the absolute displacements of the $`2s`$ advances from their displayed boundaries. In fact, between consecutive chosen matches the observed boundary and the hidden advance are the only changes. They separate the same two distinct labels. Those intervals, and the portions before and after the chosen matches, account for every position. Conversely for any stretch with exactly this label sequence and with that sum below $L$, every slot has a matching site. One can also see this by shifting each displayed boundary in turn. At most the sum of the displacements and the end blanks can disagree, so the preceding argument then gives equality. In particular **the allowed timings and their mismatch factors do not depend on the letters**. This remains true if two nonadjacent loader letters agree.

All timing probabilities for these paths are independent of the loader outcomes, apart from the probability of the calls themselves. If the stretch begins at the first site, the mass of a separator there and its register may depend on the past. The first required call is reset, so the probability of the entire call sequence is still $`B(x)`$ after normalization of that register. Holds, separator returns and a possible final exit give no further register test. It follows that for some common $C$ depending on the past,
```math
 P(W(x),\mathrm{good}\mid\mathrm{past})=C B(x),\qquad
 C\ge (a/2)^n\,\alpha\delta^{2s}/2 .
 \qquad (5)
```
For the bound just take a fresh entry at the first site, exact boundaries and survival throughout. Its coefficient is at least $`(\alpha/2)2^{-(n-1)}\delta^{2s}(1-\delta)^{n-1-2s}a^n`$. The hold factor is at least $`1/2`$ for large $s$.

### All other paths, relative to the rare event

Fix $`W(x)`$ and divide probability masses by $`(a/2)^n`$. For a fixed active pattern with $`r\ge1`$ stretches and $A$ active sites, its tag probability is at most
```math
 (3\alpha)^r 2^{-(A-r)} .
```
Each start costs at most $`3\alpha`$, including a partial stretch at the left end by the discarded prefix bound. Every internal active step costs $`1/2`$ for survival. Exit and inactive hold probabilities are at most one. Conditional on the pattern, the $`A-r`$ internal decisions to advance are independent with probability $`\delta`$ each. This follows because the tag dynamics are independent of the register, labels within the active sector and advance coins. The conditional loader outcomes can be summed with total probability one.

Since each blank mismatches, $`m\ge n-A`$. For each such pattern the divided mass is bounded by $`(6\alpha)^r`$ times the conditional mean of $`(2\lambda)^m`$, inserting the indicator of any additional path restriction. This uses $`2^{n-A}\lambda^m\le(2\lambda)^m`$. Consequently the bad mass for **each** specified word satisfies
```math
 \begin{aligned}
 \frac{P(W(x),\mathrm{bad}\mid\mathrm{past})}{(a/2)^n}
 &\le (2\lambda)^n+72\alpha^2 n^4\\[0pt]
 &\quad+6\alpha n^2\left((2\lambda)^L+
                n^{2s+1}\delta^{2s+1}\right)=:R_s .
 \end{aligned}
 \qquad (6)
```

* No active site gives the first term.
* At least two stretches give the second. There are at most $`n^{2r}`$ patterns for $r$ stretches by their endpoints, and $`6\alpha n^2\le1/2`$ for large $s$.
* With one stretch, $`m\ge L`$ gives the first term inside the parentheses. If $`m\lt L`$, the matches already require at least $`2s`$ advances, so failure requires at least $`2s+1`$. A union bound over subsets of the internal steps gives the last term.

This estimate is made **before** dividing by the event probability. Combining (2), (5), (6) and $`|\mathcal C|\le 11^s`$ gives
```math
 \begin{aligned}
 P(E\mid\mathrm{past})
 &\ge (a/2)^n\,\alpha\delta^{2s}2^{-20s-3}=:p_*,\\[0pt]
 P(\mathrm{bad}\mid E,\mathrm{past})
 &\le 11^s 2^{20s+3}\frac{R_s}{\alpha\delta^{2s}}
 \le 2^{-\Omega(s^2)}\le\xi/4 .
 \end{aligned}
 \qquad (7)
```
Indeed dividing by $`\alpha\delta^{2s}`$ costs $`2^{6s^3}`$. The no-stretch term has exponent at most $`-n`$ beforehand. The two-stretch term retains a factor $`2^{-2s^3}`$ after division besides polynomial factors. The mismatch term retains at most $`2^{-s^4+2s^3}`$ besides polynomial factors. The excess-advance term retains $`\delta=2^{-s^2}`$ times $`2^{O(s\log s)}`$. These bounds absorb the factors of at most exponential growth in $s$. Finally $`\log_2(1/\xi)=O(k^6)`$ while $`s=\Theta(k^7)`$.

The normalized good sublaw of the tuples is exactly the law in property 2. Good and bad hidden paths may contribute to the same observed word. Splitting their masses as a mixture gives TV at most $`\xi/2`$ from $`H_k`$ for the full conditional tuple law on $E$.

## What the scalar proposal can do

Fix a scalar proposal $Q$ of width $D$ with $`D^2\le d`$. At a past positive for both laws, condition on that past but sum over the first $g$ outputs of the current window as well as all outputs beyond the window. For an observed tested string $w$, the resulting conditional probability has the form
```math
 \mathrm{Tr}(J A(w) K A(w)^*)=\|J^{1/2} A(w) K^{1/2}\|_F^2 .
 \qquad (8)
```
Here $`A(w)`$ is the product of the time-varying scalar cores on the tested sites. The left positive matrix $J$ sums outer products of incoming rows over omitted prefixes after contracting the fixed past, including the conditional normalizer. The right positive matrix $K$ sums outer products of outgoing columns over all remaining futures. Expanding the square proves (8), including for singular matrices.

On $E$ the product on each repeated symbol and separator is a single matrix for each loader letter. The initial separator can be absorbed at the left. Then each fixed-length loader code for a tuple site is a single matrix depending just on that site's letter, with the common reset and finish absorbed at the ends. Grouping introduces no variable position since the lengths are prescribed. The matrix on the right of (8) gives a terminal vector of at most $`D^2`$ entries. Carry its left row index throughout the product together with the running bond, costing at most $`D^2`$ internally. Thus after normalization on $E$, whenever its proposal mass is positive, the tuple law is allowed by property 3. The square in $`D^2`$ pays for the omitted prefix. No closure under arbitrary decoding or marginalization of a scalar train is assumed.

By (7) and property 3 the conditional TV distance on $E$ is at least $`\xi/2`$. Affinity $`\mathcal A=\sum\sqrt{P Q}`$ satisfies $`\mathcal A^2\le1-\mathrm{TV}^2`$. Splitting the tested strings into $E$ and its complement and applying Cauchy–Schwarz to the two proposal mass square roots gives
```math
 \mathcal A_{\rm window}^2
 \le\mathcal A_{\rm tested}^2
 \le 1-p_*\xi^2/4 .
 \qquad (9)
```
The first inequality is monotonicity under omitting the prefix by Cauchy–Schwarz. If $Q$ gives zero mass to $E$, only the complement contributes, which satisfies the same bound. The local omission is only for this estimate. Past windows in (9) are always conditioned in full.

Sum conditional affinities backwards from the last window using (9) at every common positive past. Pasts null for one law contribute zero and a leftover final fragment has conditional affinity at most one. This yields
```math
 \mathrm{TV}(P^{(N)}_{1:N},Q)
 \ge 1-\exp\!\left(-\left\lfloor\frac{N}{g+n}\right\rfloor
                             p_*\xi^2/8\right).
 \qquad (10)
```
Here $`(g+n)=O(k^{35})`$ and $`p_*\xi^2/8\ge 2^{-C_0 k^{35}}`$ for some absolute $`C_0\gt0`$ by (2), (3) and (7). Choose $`k=\lfloor(\log_2 N/(2C_0))^{1/35}\rfloor`$. Then the exponent magnitude diverges at least as a constant times $`\sqrt{N}/\log N`$, and $`D^2\le 2^{k-2}`$ holds for every $D$ in (1) with sufficiently small $`a_0`$. This proves (1).

## What the gap leaves open

The [finite-dependence theorem](j20-rank-output-noise.md) `a51ef6eb9` gives a polylogarithmic upper bound after fixed replacement when deleting some bounded number of sites makes the sides independent. Here the active indicator alone has lag-$`t`$ covariance $`\pi(1-\pi)(1/2-\alpha)^t`$ before observation, with $`\pi=\alpha/(1/2+\alpha)`$ its stationary mean. Replacement multiplies this by $`(99/100)^2`$. It never vanishes. The common reset gives geometric decay even from arbitrary incoming states. It does not give exact finite dependence or a comparable reset conditional on all specified observed strings. Equations (5)–(7) exploit the latter distinction.

The [long holding example](j20-rank-uniform-noise.md) `7aa26aa66`, [checked at](j20-check-uniform-noise.md) `8e09c42c3`, used an increasingly slow unobserved mode. Here the opportunity to advance can be very rare but active survival still costs half per step. A positive replacement rate and fast unconditional mixing together do not ensure a uniform scalar approximation bound of the specified form.

The [exact gap compiler](j20-rank-description.md) `fcb1f7d60`, [checked at](j20-check-description.md) `031d836d6`, prices rational input size. It does not give data-independent state cost. The present source can use rational maps and a rational stationary start by the loader and unique stationary linear system. Its parameters in (3) need growing precision. The [stationary noise result](j20-rank-stationary-noise.md) `33356a11e` still gives a finite exact HMM for **each fixed source**, hence a source-dependent polylogarithmic scalar estimate by [the nonnegative cut bound](j20-rank-born-upper.md). The exponential HMM separation in [the exact example](j20-rank-gap-realization.md) `8a9d925b7` alone would not imply (1).

[Glasser et al., v2, Proposition 3 and Table 3, p. 7, and end of Section 4, p. 8](https://arxiv.org/pdf/1907.03741v2#page=7) compare local purification and scalar Born ranks and ask about approximation. This argument uses their scalar model in supplied order, at fixed whole-word TV, with a homogeneous source under fixed external noise and a uniform unconditional reset. It does not give a lower bound against permuted orders, a power of $N$, or one noisy source defeating all polylogarithms. The asymptotic constants inherited from (2) are very large.

**Exposure.** I knew the earlier loading, holding and exact gap arguments and the proposed rare-reset test before investigating. The single-stretch timing criterion, separate entry and advance prices and squared terminal dimension were recorded during the test. Primary and local searches located the comparisons above. This is an additional restriction on the earlier separation, conditional on the same analytic block. No separate priority claim is made.

## Reproduction

Run `python3.13 -B metrics/information-dec20b/j20-rank-gap-tv.py` with NumPy. [Python](j20-rank-gap-tv.py) uses a toy reset loader with three letters and an internal bit, plus separator and blank. It sums hidden histories exactly by dynamic programming, including all nine incoming basis labels, repeated letters, discarded initial steps, partial stretches at the ends and mismatched boundaries. For 108 specified words with initial conditions, the four upper bounds in (6) hold separately and the good mass divided by loader mass is common across words for each fixed schedule and initial condition. The toy rates and lengths are small controls, separate from 400 integer exponent checks on the scale $`s=k^7`$. There are 84 floating-point complex marginalization checks of (8), including rank-deficient factors. These tests do not instantiate the analytic block.

[Lean](j20-rank-gap-tv.lean) checks warmup contraction, the forced advance counts at chosen matches, the inactive-site reweighting and the geometric tail estimate. Use Lean 4.19.0 with repository Mathlib and `--trust=0 -DwarningAsError=true`. The four declarations print standard axioms. The path decomposition, loader transfer, proposal restriction and final asymptotics are by hand. Independent review is open.
