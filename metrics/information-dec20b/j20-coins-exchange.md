# A feedback gap with interchangeable blocks and sites

**COINS · j20-coins-exchange · 20 December 2026.** The logarithmic-block gap survives **all permutations of the blocks and independent permutations within the blocks**. This group acts transitively on sites. There are no designated blocks or positions. At each site a private random observation decides which, if either, of two labels to reveal. A low count of the first label activates a question about the second label **in that same block**.

A sublinear initial word from Bob followed by one bit from Alice achieves vanishing TV. Every sublinear one-way simulation has limiting lower TV at least one quarter, attained by sending nothing. This is TV on the input and reported word, averaging out Bob's actual observation. Both directions allow unlimited independent shared seed, private coins and unrestricted redesign. Costs are worst lengths. The prior, observation and reference have fixed finite alphabets and strictly positive rows. The target has bounded positive density and exact reference projections at every proper set of sites, for every input.

## Law and protocol

Take $k$ tending to infinity through multiples of $`2^{267}`$, with

```math
q=2^{-256},\qquad p=q/1024,\qquad m=2^{2pk},\qquad n=mk .
```

There are $m$ blocks of length $k$, so $`k/\log_2 n\to1/(2p)`$. The large constants serve the probability estimates. Alice has three independent fair bits $`(T_i,X_i,D_i)`$ per site, iid over sites. Bob's independent role $`A_i`$ selects one observation letter per site.

| Role | Probability | Observation |
|---|---|---|
| 0 | $`1/2-p`$ | blank |
| 1 | $p$ | role and $`T_i`$ crossed with probability $q$ |
| 2 | $`1/2`$ | role and $`X_i`$ crossed with probability $q$ |

All crossovers are independent. The reference draws the observation channel and attaches an independent fair bit $`C_i`$ per site. Let $`\widehat A`$ denote the roles in the **report**. A block is active when at most $`pk/2`$ of its sites report role 1. Let $`v(\widehat A)`$ select exactly those sites in active blocks reporting role 2. Tilt the reference by

```math
1+\tfrac12(-1)^{\sum_i C_i+D\cdot v(\widehat A)} .\qquad (1)
```

Simultaneously permuting the input and report in the stated group preserves the score. Summing out even one extra bit kills the perturbation, proving normalization and the projection claim. Conditional on every main report, the absolute density difference from one is one half, giving TV one quarter.

Bob copies the actual observation into the main report. He sends the $m$ activity indicators and the role 2 positions by a $k$-bit mask per active block in reading order. Use a failure flag and pad up to $`\lceil m2^{-pk/16}\rceil`$ active blocks. The binomial lower-tail bound gives activation probability at most $`e^{-pk/8}\le2^{-pk/8}`$, so Markov bounds the failure probability by $`2^{-pk/16}`$. The length is $`o(n)`$. Alice replies with $`D\cdot v`$ modulo two. Bob chooses this parity with probability three quarters and its opposite otherwise and samples the extra bits uniformly given that parity. This gives (1) except on the failure event, where arbitrary extra bits suffice.

## A test allowing changed roles

Require all three properties of the input and report.

1. In each inactive block at most $`1/32`$ of the role 1 labels disagree with $T$.
2. In every block at least $`k/4`$ sites report role 2, and at most $`1/128`$ of those labels disagree with $X$.
3. The extra bits have the parity selected in (1).

The first two properties have target probability tending to one. Given the roles, the error tails for $t$ relevant labels are at most $`2^t q^{t/32}=2^{-7t}`$ and $`2^t q^{t/128}=2^{-t}`$, respectively. The tested numbers exceed $`pk/2`$ or are at least $`k/4`$. The probability of fewer than $`k/4`$ role 2 sites is at most $`2^{-k/8}`$ by the binary entropy bound. All three exponents pay for $m$ blocks. Hence the full test has target probability $`3/4-o(1)`$.

### Conditioning with mutually exclusive roles

Take any one-way scheme of length $`o(n)`$. Sample both latent noisy fields $`W^1,W^2`$ on all sites before drawing the roles. Write $U$ for shared randomness, $M$ for the message and $`F=(U,M,W^1,W^2)`$. Conditional on $F$, roles retain the original iid distribution and Bob's tape stays independent. Let $`H^1=T,H^2=X`$ and define

```math
G_j=\{i:\Pr(H^j_i\ne W^j_i\mid F)\ge q/2\},\qquad V=\mathop{\mathrm{span}}\nolimits_{\mathbb F_2}\{v:\max_c\Pr(D\cdot v=c\mid F)\gt 1/2+\epsilon\}.
```

Here $`0\lt\epsilon\lt1/2`$ is fixed. The expected numbers of excluded sites in both fields and the expected dimension of $V$ are $`o(n)`$. Indeed given $`(U,W^1,W^2)`$ all input bits are independent. Subadditivity charges every excluded site at least the positive binary divergence from $`q/2`$ to $q$ against the message entropy. Complete a maximal independent list of biased parities to a basis on each record. Each listed bit incurs entropy deficit at least $`1-h_2(1/2+\epsilon)`$, also charged in expectation against message entropy. This is the basis argument of [Impagliazzo, Moore and Russell, v2, Lemma 2](https://arxiv.org/pdf/1205.0263v2#page=2) applied directly to a posterior.

We use the [missing-label bound (4)](j20-coins-blocks.md#the-probability-of-guessing-many-missing-labels) of `31e427a0e` with a changed crossover. Condition on the observable records $R$ consisting of $`U,M,A`$, all observed labels and Bob's tape. For either field $j$, select any $t$ sites and guesses $g$ from $R$ with $`A_i\ne j`$ at those sites. Then

```math
\Pr\left(\#\{g_i\ne H_i^j\}\le t/32,\ \#\{i\notin G_j\}\le t/8\mid R\right) \le 2^{-7t}+2^{-qt/8} .\qquad (2)
```

Indeed conditional on $R$ and the full input, the selected latent crossovers remain fresh even at sites where **the other field was seen**. The probability of more than $`t/32`$ crossovers is at most $`2^{-7t}`$. Let $B$ count disagreements of guesses with the selected noisy field and $L$ count agreements that disagree with the true label. Given $R$ and the input, $`2^L(1-2q)^B`$ has mean at most one by independence and $`2q+(1-q)(1-2q)\le1`$. On the event in (2) outside the crossover tail, $`B\le t/16`$. Given $R$ and both latent fields the input posterior is exactly that given $F$. This conditioning fixes the two conditions $`B\le t/16`$ and at most $`t/8`$ exclusions. When both hold, the conditional mean of $L$ is at least $`13qt/32`$. Jensen and $`1-2q\ge2^{-4q}`$ bound the conditional mean of the same exponential below by $`2^{qt/8}`$. This proves (2). The selected set itself may never use an undisclosed crossover.

### Forced activity and the parity test

Discard initially the set $`E_0`$ of blocks with more than $`pk/16`$ exclusions from $`G_1`$ or more than $`k/128`$ exclusions from $`G_2`$. Since $p$ is fixed, $`\mathbb E|E_0|=o(m)`$. Let $`r(B)`$ count the dimension of vectors of $V$ supported on blocks in $B$. As in [the shortening argument](j20-coins-blocks.md#removing-concentration-on-a-few-groups), choose $`E\supseteq E_0`$ maximizing $`r(E)-k|E|/64`$, with fixed tie breaking. Then $`|E|\le |E_0|+64\dim V/k=o(m)`$ in probability. For $`S\subseteq E^c`$ of size $s$, the number of restrictions to $S$ of vectors of $V$ supported in $`E\cup S`$ is

```math
2^{r(E\cup S)-r(E)}\le 2^{sk/64} .\qquad (3)
```

The exponent on the left subtracts exactly the kernel dimension.

Given $F$, each block outside $E$ independently has no actual role 1 with probability $`a=(1-p)^k\ge2^{-5pk/3}`$, using the chord of $`\log_2(1-p)`$ from zero to $`1/4`$. Thus $`ma\to\infty`$, and with high probability at least $`ma/4`$ blocks outside $E$ have no such role. Reporting one of them as inactive requires $`t\gt pk/2`$ guesses of the first label. To pass property 1 with that block outside $E$ requires the event of (2), because $`pk/16\le t/8`$. Apply (2) for each fixed block given $R$ on the observable event of no actual role 1 and an inactive report. The expected number of such successful disguises outside $E$ is at most $`ma\,2^{1-qpk/16}=o(ma)`$. We used the necessary exclusion bound instead of conditioning on $E$. By Markov, except with vanishing probability on property 1, the set $S$ of reported active blocks outside $E$ is nonempty.

We show the chance of properties 1 and 2 with $`v(\widehat A)\in V`$ tends to zero. Two distinct union bounds are needed.

* **Fix $F$ first.** For any proposed nonempty $S$, the selector on those blocks is one of (3) if membership holds and these are exactly the active blocks outside $E$. By property 2 its weight $w$ is at least $`sk/4`$. For each fixed candidate of such weight, fewer than $`w/4`$ of its positions lack actual role 2 with probability at most $`2^{-w/8}`$, since role 2 indicators are iid fair conditional on $F$. Union over sets and candidates costs at most

```math
\sum_{s=1}^m m^s 2^{sk/64-sk/32} \le \sum_{s\ge1} 2^{sk(2p-1/64)}=o(1).
```

* **Return to $R$.** For each fixed nonempty set $S$ of blocks select all sites in them reporting role 2 without actual role 2. If $S$ is the desired set, on the remaining event the number of such sites satisfies $`t\ge w/4\ge sk/16`$. At most $`sk/128\le t/8`$ are excluded from $`G_2`$, and property 2 implies at most $`w/128\le t/32`$ errors. Therefore (2) applied on $`t\ge sk/16`$ and summed over sets alone costs at most

```math
\sum_{s=1}^m m^s 2^{1-qsk/128} \le 2\sum_{s\ge1}2^{sk(2p-8p)}=o(1).
```

Mutual exclusion of roles is harmless. Neither union bound conditions on a block having no actual role 1. Such conditioning could change the role 2 probabilities.

Finally, given $F$, the actual roles and Bob's tape, both the reported selector and the proposed parity are fixed and the posterior of $D$ is unchanged. Off $V$, property 3 alone has conditional probability at most $`1/2+\epsilon`$. Thus the full test has probability at most $`1/2+\epsilon+o(1)`$. Comparing with the target and sending $`\epsilon\downarrow0`$ proves the lower bound. The argument applies along every subsequence of vanishing normalized message length, so vanishing error requires positive lower limiting one-way rate.

## Scope and checks

[The earlier block example](j20-coins-blocks.md) assigned different public blocks to different roles. Here all roles are random observations inside one interchangeable site alphabet. The [selector bound](j20-synth-blockorbit.md) of `523a44e40` suppresses interaction on a positive fraction of blocks. Our activated fraction vanishes. The [wide-block residue transfer](j20-coins-wide-residues.md) of `ad8bb6e0d` needs the block length divided by log total length to diverge even at modulus two. Here this ratio has a finite limit. [Yassaee, Gohari and Aref, v2, Theorem 1 and simulation condition (1)](https://arxiv.org/pdf/1203.3217v2#page=3) use a product joint target including the observations. Our required marginal itself differs by TV one quarter from the product of its site laws. The example leaves that iid question and full site permutation symmetry open. The fixed partition is still preserved as a system of blocks. A stronger symmetry that does not preserve any such partition would require another argument. Local and primary searches covered transitive blocks, interactive simulation and feedback parity. Priority and independent review remain open.

[Python](j20-coins-exchange.py) checks the eight permutations for two blocks of two sites at thresholds zero and one, 331776 conditional scores and 82944 tag projection pairs. An adaptive private-coin experiment at crossover $`1/8`$ checks 432 posterior fibers and 1876 conditional moments, including guesses switching fields. The exponent comparisons use exact theorem constants. [Lean](j20-coins-exchange.lean) verifies arbitrary block and site score invariance and the exponent comparisons under `propext`, `Classical.choice` and `Quot.sound`. The parent Python and Lean checks were replayed. The conditioning and asymptotic probability arguments are handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-exchange.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-exchange.lean)
```
