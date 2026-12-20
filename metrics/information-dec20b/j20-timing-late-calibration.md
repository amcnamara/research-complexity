# Adaptive measurement before calibration

TIMING · `j20-timing-late-calibration` · 20 December 2026 · start `ceda5fc9f`

**Linear simultaneous output remains necessary and sufficient for polynomially many shots.** The learner can program a new measurement after every outcome with unrestricted memory and no menu limit. If calibration arrives only at final decoding, even this freedom costs $`\exp(\Theta_c((\log n)^2))`$ shots with one bit beside the count. Calibration before acquisition allows polynomial shots with the same one bit.

## Model and bounds

Use [the simultaneous readout experiment](j20-timing-readout-length.md) at `b58dc649c` with a different schedule. Each shot draws a fresh independent word $`X\in\{0,1\}^n`$ from one unknown law, possibly dependent across sites. Independent symmetric bit flips with fixed rates $`0\le q_j\lt1/2`$ give the word $Y$. Fix $`c\gt0`$ and assume

```math
 A=\prod_{j=1}^n(1-2q_j)\ge n^{-c}.
```

Before each shot the learner can choose **any** map $`f:\{0,1\}^n\to\{0,1\}^b`$ from the past records and coins independent of the instance. The only record from that shot is $`(|Y|,f(Y))`$. The count is free. No preflip, access to raw words or extra calibration shots are available. After at most $M$ shots the learner receives all rates exactly. Computation, memory, map descriptions, coins and final calibration are free. For each fixed device and preparation it must estimate the law of $`|X|`$ to TV error at most $`1/8`$ with probability at least $`2/3`$. Pad early stopping with ignored shots. Write

```math
 B=b+\lceil\log_2(n+1)\rceil,\quad k=\lfloor c\log_2 n\rfloor,\quad
 r=\lfloor k/200\rfloor,\quad W=B+k .
```

The full records use $`MB`$ fixed-width bits, with $`Mb`$ charged. For $`200\le k\le n`$, success requires

```math
 1\le 36 M^2\,16^k (W/n)^r. \qquad (1)
```

For polynomial $M$, this forces $`W\ge n(36 M^2 16^k)^{-1/r}=\Omega(n)`$. Subtracting the logarithmic overhead leaves $`b=\Omega(n)`$. The constant can depend on $c$ and the polynomial degree. Every fixed positive fraction suffices. More precisely, for $`1\le b=o(n)`$ the least worst-case shot cap satisfies

```math
 \log M_{\min}=\Theta_c\left(\log n\cdot\log\frac{n}{b+\log n}\right).
 \qquad (2)
```

Indeed $`\log(n/W)`$ diverges, so in the lower bound from (1) its product with $r$ dominates $`k\log16+\log36`$. With zero extra bits even unlimited shots fail for all sufficiently large $n$, by the [identical noisy counts on six sites](j20-timing-parity-readout.md#six-sites-with-exactly-the-same-noisy-total), padding with noiseless zeros.

## Collecting a menu in advance

A calibrated policy using at most $m$ shots from a list of $L$ settings fixed before calibration can be run after calibration on $`mL`$ precollected shots. Collect $m$ independent records for each setting. At each simulated step use the next unread record for that setting. The past only uses earlier records, so conditional on that past the new record has the intended law. The settings need no early device information.

[The covering construction](j20-timing-readout-length.md#upper-bound-by-reading-a-covering-set) uses $`m=O(n^{1+3c})`$ and covers every subset of size $`d=\min(n,\lceil\log_2(128n^{2c})\rceil)`$ by sets of size $b$ when $`d\le b\le n`$. It reads individual bits on each covering set. It uses at most

```math
 L=\left\lceil\left(1+\log\binom nd\right)\binom nd\Big/\binom bd\right\rceil
```

settings by averaging over the fraction of uncovered subsets hit. The ratio is at most $`(en/b)^d`$. For smaller positive $b$, record each parity through size $d$ in its own setting, giving $`\log L=O_c((\log n)^2)`$. These give both upper claims. With calibration from the outset one can instead [choose the one-bit parity directly](j20-timing-parity-readout.md#upper-bound-by-a-signed-count-correction) and use just $m$ shots.

## A perturbation invisible to low degrees after extracting the count phase

The fixed-list argument only hides the difference of two laws. Their common statistics might disclose enough of the device to design later measurements. Here **each** alternative is compared with the same uniform reference word, independent of the device.

Place $k$ marked sites by a uniform injection $`\pi:[k]\to[n]`$ once for the entire experiment, independently of all tapes. Their flip rate is $`1/4`$, and all others are noiseless. Thus $`A=2^{-k}`$. Use $`s_j(x)=(-1)^{x_j}`$, $`\psi(x)=i^{|x|}`$ with $`i^2=-1`$, and the splitting

```math
 1=L(s)+D(s),\qquad L(s)=\frac{9+3is}{10},\qquad
 D(s)=\frac{1-3is}{10},\qquad s\in\{-1,1\}.
```

Here $`L(s)`$ is a local factor. Expand $`\prod_{j=1}^k(L(s_{\pi(j)})+D(s_{\pi(j)}))`$ and retain only terms with at least $r$ factors $D$. Denote their sum by $`P_\pi(x)`$. The discarded part satisfies

```math
 \begin{aligned}
 |1-P_\pi(x)|
 &\le \sum_{h\lt r}\binom kh(3/\sqrt{10})^{k-h}(1/\sqrt{10})^h\\[0pt]
 &\le 32^r\left(19/20+1/96\right)^k
 \le (49/50)^k\le1/8 .
 \end{aligned} \qquad (3)
```

For the second inequality multiply each term by $`32^{r-h}\ge1`$, bound the two moduli by $`19/20`$ and $`1/3`$, and sum the binomial expansion. For the third use $`32\le(51/50)^{200}`$.

Let $K$ act on word functions by averaging over independent flips on the marks. Symmetry makes this the operator on densities relative to the uniform cube as well. When factoring out $`\psi(y)`$ at the output, the marked one-site operation on a factor $g$ is

```math
 (\mathcal T g)(s)=\frac34 g(s)+\frac{is}{4}g(-s),\qquad
 \mathcal T D=-is/5,\qquad
 \mathcal T L=3/4+9is/20 .
 \qquad (4)
```

Indeed a single flip changes the phase by the factor $`is`$. A retained product therefore contains every high site (every position of a $D$ factor) in each Walsh monomial of its transformed modulation. With $`\chi_S(y)=\prod_{j\in S}s_j(y)`$ this gives

```math
 K(\psi P_\pi)(y)=\psi(y)G_\pi(y),\qquad
 G_\pi(y)=\sum_{J\subseteq[k],\,|J|\ge r} a_J\chi_{\pi J}(y).
 \qquad (5)
```

The coefficients are independent of placement. Each has modulus at most $`9/8`$, since the averaging operator contracts sup norm and $`|\psi|=1`$. The degree restriction concerns $`G_\pi`$ after extracting the phase. It need not hold for the whole noisy signal.

## Clean probability laws and separation

Let $U$ denote the uniform cube measure. Choose $`\omega=i((1-i)/\sqrt 2)^n`$. Thus $`|\omega|=1`$ and $`\omega i^n=-\overline\omega`$. Set

```math
 h_\pi(x)=\Re\big(\omega\psi(x)P_\pi(x)\big),\qquad
 v(t)=\Re(\omega i^t),\qquad
 \frac{dP_{\pi,\pm}}{dU}(x)=1\pm\frac34 h_\pi(x).
```

Here $`P_{\pi,\pm}`$ denote the two clean laws. Complementing all bits conjugates $`P_\pi(x)`$ and changes $`\psi(x)`$ into $`i^n\overline{\psi(x)}`$. Consequently $`h_\pi`$ negates, ensuring zero mean. The unrotated real part need not have zero mean. Both densities are positive by (3). Choose the sign once, draw fresh clean samples from that law and apply the fixed device each time.

The uniform parity mean is zero, so $`\mathbb E_U v(|X|)^2=1/2`$ by expanding the real part squared. Also $`|h_\pi(x)-v(|x|)|\le1/8`$. Testing the two clean weight laws against the bounded function $v$ gives

```math
 \mathrm{TV}(w_{\pi,+},w_{\pi,-})
 \ge \frac34\mathbb E_U[v(|X|)h_\pi(X)]
 \ge \frac34(1/2-1/8)=9/32\gt1/4 .
 \qquad (6)
```

In particular the specified estimation accuracy determines the sign by the nearer histogram. Both histograms are invariant under placement.

## A fixed record compared with uniform input

The recorded cell includes the count. For a deterministic map $f$ let $`H_o(y)`$ indicate record $`o=(t,a)`$. For a mask $S$ define

```math
 \widehat H_o(S)=\mathbb E_U[H_o(Y)\chi_S(Y)],\qquad
 z(S)=\sum_o|\widehat H_o(S)|.
```

The noisy density relative to $U$ is $`1\pm(3/4)\Re(\omega\psi G_\pi)`$. Since the phase is fixed on the cell, the difference of its probability from the uniform reference probability is

```math
 \pm\frac34\Re\left(\omega i^t\sum_{J\subseteq[k],\,|J|\ge r}
 a_J\widehat H_o(\pi J)\right).
```

Let $`d_\pi(f)`$ be the TV of this record from the reference, the same for either sign. By (5) and summing over cells before squaring,

```math
 d_\pi(f)\le \sum_{J\subseteq[k],\,|J|\ge r} z(\pi J).
```

Apply [Ben-Aroya, Regev and de Wolf v2, Lemma 6, p. 11](https://arxiv.org/pdf/0705.3806v2#page=11) to the diagonal density matrix with diagonal $`(H_o(y))_o`$, padded to dimension $`2^B`$. The trace norm of the Fourier coefficient is exactly $`z(S)`$, as in [the previous fixed-encoding application, (6)](j20-timing-readout-length.md#including-the-simultaneous-count-in-the-fourier-estimate). For $`\delta=k/W`$ this gives

```math
 \sum_{S\subseteq[n]}\delta^{|S|}z(S)^2\le 2^{2\delta B}\le4^k.
```

Suppose $`W\le n`$, since otherwise (1) is automatic. For fixed $J$ of size $`r\le j\le k`$, the image is a uniform mask of size $j$, so

```math
 \mathbb E_\pi z(\pi J)^2
 \le\frac{4^k}{\delta^j\binom nj}
 \le 4^k(W/n)^r,
```

using $`\binom nj\ge(n/j)^j`$ and $`j\le k`$. Cauchy–Schwarz with at most $`2^k`$ summands gives a bound uniform in the fixed map,

```math
 \mathbb E_\pi d_\pi(f)^2\le16^k(W/n)^r. \qquad (7)
```

## Why adaptive learning cannot remove the bound

Run the policy on independent uniform reference words. Include its entire independent random tape in the comparison, fixing the choices at every history. Sample the placement just as in the real experiment and keep it hidden until the end. **Every reference history is independent of placement.** This would generally fail for a history drawn from a real alternative.

Fix the tape, placement and sign. If current history masses are $p$ under the real law and $q$ under the reference, and their respective next-record distributions there are $u$ and $v$, then

```math
 \sum_o|pu_o-qv_o|\le |p-q|+q\sum_o|u_o-v_o| .
```

Indeed subtract and add $`qu_o`$ in each cell. Even for a history of zero real probability the same chosen map has a well-defined fresh-sample law. Sum over histories, divide by two and iterate. Including the tape and the final disclosed placement, the joint law $`Q_\pm`$ of each alternative and the joint reference law $`Q_0`$ satisfy

```math
 \mathrm{TV}(Q_\pm,Q_0)
 \le\sum_{\ell=1}^M \mathbb E_{\pi,\mathrm{reference}}
 d_\pi(f_\ell)
 \le M\sqrt{16^k(W/n)^r}.
 \qquad (8)
```

In the last step $`f_\ell`$ is selected on the reference history, so (7) applies conditional on the tape and that history. Revealing all placement information only helps the final decoder. The average of the two single-shot alternatives is uniform. Their repeated-word mixture with one sign held fixed need not be the reference product law. Equation (8) avoids any such replacement.

A successful estimator distinguishes the two signs with probability at least $`2/3`$ under each, by (6) and averaging over instances independent of all tapes. Thus $`\mathrm{TV}(Q_+,Q_-)\ge1/3`$. The triangle inequality through (8) gives (1). No count of the possible maps across histories enters the bound.

## Prior scope and checks

[Bravyi et al. v2, Lemma 1 and equations (2), (5)–(7)](https://arxiv.org/pdf/2006.14044v2#page=3) use full individual outputs for the inverse and give deviation at most $`A^{-1}/\sqrt M`$ for a bounded diagonal observable of norm at most one in this model. [Ben-Aroya et al., Lemma 6 and Theorem 7](https://arxiv.org/pdf/0705.3806v2#page=11) control a fixed encoding of uniform words and subset parity. [Steinhardt, Valiant and Wager, Theorem 11, p. 11](https://proceedings.mlr.press/v49/steinhardt16.pdf#page=11) address one-way discrimination against a base distribution. With one sample per message their lower bound divides by $`2^B`$ times a spectral factor. Here even the number of distinct marked sets is only $`\exp(O_c((\log n)^2))`$. For example, the theorem's generic count factor cannot absorb $`2^{\sqrt n}`$ when the spectral factor is at least inverse polynomial. In this construction that last condition follows from a diagonal entry of the correlation matrix. The clean signed density has constant Euclidean norm under $U$ by (6), and on every Walsh character the noise multiplier is at least $`2^{-k}`$. The late disclosure also gives the decoder side information about the alternative. None of these statements supplies the needed clean pair with joint count access and hidden low degrees under physical flips.

Prior exposure included my fixed-list result and the supervisor’s suggestion to try a common reference path. The prediction before testing was that averaging local TV on that path would preserve a linear lower bound. The new step is (3)–(6), producing valid preparations compatible with a single layout-independent reference and retaining a clean histogram gap. I searched adaptive local readout, calibration after measurement, Hamming-weight estimation, restricted sample communication and parity discrimination, and `python3.13 -B graph/search_archive.py '"adaptive" "readout" "calibration"' --source note --limit 5`. I found no direct prior resolution. Priority and independent verification remain open. The model allows arbitrary unknown preparations and exact final calibration. It makes no claim for restricted devices, a calibrated reference preparation, hardware performance or access to a retained raw word.

[Python](j20-timing-late-calibration.py) checks direct noise and demodulation on 8,194 Walsh masks, the tail inequality constants, and 1,603 marked weights across four large block lengths with zero, one and two unmarked bits. Without rotation 9 of the 12 large tests had nonzero mean. Three-shot adaptive controls over 103,680 reference leaves satisfy the comparison at every depth. In all 60 placement and seed cases the repeated mixture differs from the reference despite equality on a single shot. The small controls use reduced perturbation amplitude. [Lean](j20-timing-late-calibration.lean) checks the one-site identities, paired coefficient cancellation, the complementary phase identity, scalar separation and the one-step history inequality. All five results use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The expansion, concentration, application of the published inequality, probability argument, replay and asymptotics are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-late-calibration.py
p="$PWD/metrics/information-dec20b/j20-timing-late-calibration.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
