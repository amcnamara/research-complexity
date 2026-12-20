# One arbitrary bit beside the noisy count

TIMING · 20 December 2026 · `j20-timing-bit-readout`

**A bit that mixes arbitrarily many parities still faces the calibration barrier.** For reciprocal contrast budget $`R=n^c`$ with $`c\gt0`$ fixed, a menu frozen before calibration needs $`\exp(\Theta_c((\log n)^2))`$ available settings for polynomially many shots. A menu programmed after calibration can use polynomially many. Each setting may compute any Boolean function of the entire noisy word. The same-shot noisy count remains available for free.

## Experiment and finite statement

A fresh independent clean word $`X\in\{0,1\}^n`$ on each shot has an unknown common law with arbitrary dependence across sites. The target $w$ is the full probability histogram of $`|X|`$. Symmetric independent flips with fixed rates $`0\le q_i\lt 1/2`$ give $Y$. Calibration provides all rates exactly, subject to

```math
 A=\prod_{i=1}^n(1-2q_i)\ge 1/R,\qquad 1\le R\le n^c .
```

One setting $`f:\{0,1\}^n\to\{0,1\}`$ supplies only $`(T,f(Y))`$ for $`T=|Y|`$. Neither a preflip nor any other information from that shot is available. A list of at most $L$ functions is fixed before calibration, possibly by one public random draw independent of device and law. The adversary must choose an instance independently of that draw. Given calibration, the policy can choose among the functions before each shot based on the entire past, with private randomness and free computation. The goal is TV error at most $`1/8`$ with probability at least $`2/3`$ for each admissible device and law, averaging over all randomness.

Write $`r=\lfloor\log R/(6\log 3)\rfloor`$. For $`r\ge1`$, $`n\ge20r`$, and at most $M$ shots, success requires

```math
 9 M^2 L\,64^r \ \ge\ \binom nr .
 \qquad (1)
```

Consequently, for any polynomial shot cap and $`R\to\infty`$, $`\log L=\Omega_c(\log n\log R)`$. Indeed $`\binom nr\ge(n/r)^r`$, $`r=O_c(\log n)`$, and $`2\log M=O(\log n)`$. This applies on any diverging subsequence. It counts available functions even if a run selects few of them. Giving a function free calibration-dependent coefficients after programming would change this resource.

For the matching order, [the parity result, (2)–(3)](j20-timing-parity-readout.md#upper-bound-by-a-signed-count-correction) at `096ee4339`, [independently checked](j20-check-parity-readout.md) at `48c797716`, already supplies admissible bits. With $`O(nR^3)`$ shots, a fixed list of all subsets through size $`\min(n,\lceil\log_2(128R^2)\rceil)`$ suffices using the parity of the selected subset. Its log size is $`O(\log n\log(2R))`$. A deterministic list programmed with calibration needs only $`O(nR^3)`$ entries. Thus polynomial menus together with polynomial shots before calibration are possible exactly for bounded $R$ in this regime. The parity lower bound applied with unlimited shots. Equation (1) permits a trade between shots and settings and makes no claim of optimality for the power of $M$.

## A common noisy count with hidden variation inside each slice

Use [the six-site identity (4)](j20-timing-parity-readout.md#six-sites-with-exactly-the-same-noisy-total). On three consecutive pairs the contrasts are $`1/9,1/3,1`$ per member. The clean block law $P$ gives words `000000`, `001111`, `110011`, `111100` masses proportional to $`62,125,8,125`$. Let $Q$ complement every bit. The weights under $P$ are zero modulo four and under $Q$ two modulo four. Both noisy counts have masses

```math
 (8200,29120,50200,58240,50200,29120,8200)/233280 .
```

Use $r$ disjoint such blocks. The remaining $`N=n-6r`$ positions are noiseless. Draw their background uniformly from words of weight $`h=\lfloor N/2\rfloor`$, independently of all block draws. Draw $r$ fair labels conditioned on their XOR being $b$ for hypothesis $`b\in\{0,1\}`$. Given the labels, independently use $P$ for zero and $Q$ for one. Redraw the labels, words and flips every shot. Choose a uniform random permutation $`\pi`$ of all sites **once**, common to both hypotheses, to specify the fixed layout of device and law. We may disclose the layout to the policy after programming.

The device obeys $`A=3^{-6r}\ge1/R`$. The clean weight is $`h+2b`$ modulo four, so the two histograms have disjoint supports. The noisy count has the same distribution $`(p_t)_t`$ under both hypotheses for every layout. Conditional on $`T=t`$ of positive probability, write $`\nu_t`$ for the uniform measure on the slice of weight $t$, and $`D_t`$ for the difference of the two conditional probability densities relative to $`\nu_t`$ at the unpermuted layout. All inner products below use $`\nu_t`$.

**Density bound.** Each individual conditional density is bounded above by

```math
 \frac{\binom nt}{\binom Nh}\le 2^{6r}.
```

Indeed the background stays uniform given the marked word and total. Each full word has conditional probability at most $`1/\binom Nh`$. In the count of all words of weight $t$, each of the $`2^{6r}`$ marked words has at most $`\binom Nh`$ completions by maximality of the central binomial coefficient. Thus

```math
 \|D_t\|_2^2\le 2\cdot 64^r
 \qquad (2)
```

by bounding the squared difference by $`64^r`$ times the sum of the densities.

**Missing low degrees.** A monomial involving fewer than $r$ coordinates misses an entire block. Under either XOR condition the labels outside that block are independent fair bits. The missing block enters the joint law of the monomial and $T$ only through its noisy count, whose law is independent of its label. Thus the joint law agrees under both hypotheses, even though the missing label is determined by the others. In particular $`D_t`$ is orthogonal to every polynomial of degree less than $r$ on the slice.

## Why one nonlinear bit has little signal on a random layout

The slice has Johnson levels $`j=0,\ldots,\min(t,n-t)`$. Use [Filmus v2, Lemma 2.2](https://arxiv.org/pdf/1406.0142v2#page=4), [Definition 3.2](https://arxiv.org/pdf/1406.0142v2#page=5), [Theorem 4.1](https://arxiv.org/pdf/1406.0142v2#page=10) and [Lemma 4.3](https://arxiv.org/pdf/1406.0142v2#page=12). They give an orthogonal basis grouped into levels of dimensions

```math
 m_j=\binom nj-\binom n{j-1},
```

with the second term zero for $`j=0`$. A basis vector at level $j$ is a sum of products of $j$ differences $`y_a-y_b`$ on disjoint pairs. Matrices whose entries depend only on intersection size act by a scalar on each level. Above the middle slice use complementation, which carries those differences to their negatives and preserves permutation symmetry.

The low-degree observation eliminates all levels below $r$. Levels above $`6r`$ vanish as well. Every such product then has a pair of background positions. Swapping that pair preserves $`D_t`$ and uniform slice measure and negates the product. This is where using a **uniform** central background helps.

Write $`D_t^\pi(y)=D_t(\pi^{-1}y)`$. The positive semidefinite operator

```math
 C_t g=\mathbb E_\pi\big[D_t^\pi\langle D_t^\pi,g\rangle\big]
```

has trace $`\|D_t\|_2^2`$. Permuting rows and columns together preserves its matrix, so entries depend only on intersection size. The two vanishing arguments apply to every permuted layout. Consequently its only possibly positive level eigenvalues $`\lambda_j`$ have $`r\le j\le6r`$. For each such level,

```math
 m_j=\binom nj\left(1-\frac{j}{n-j+1}\right)
 \ge \tfrac12\binom nr ,
```

since $`n\ge20r`$. The trace in (2) bounds $`m_j\lambda_j`$ from above. A fixed bit has variance at most $`1/4`$ under $`\nu_t`$, and constants are killed. Hence

```math
 \mathbb E_\pi\langle D_t^\pi,f\rangle^2
 =\langle f,C_t f\rangle
 \le\frac{64^r}{\binom nr}.
 \qquad (3)
```

For one setting let $`d_\pi(f)`$ be TV between the two laws of the joint report. Within a count slice the two outcomes have opposite probability gaps. It follows that

```math
 d_\pi(f)=\sum_t p_t\,\lvert\langle D_t^\pi,f\rangle\rvert,\qquad
 \mathbb E_\pi d_\pi(f)^2\le\frac{64^r}{\binom nr}.
 \qquad (4)
```

The second bound is Jensen followed by (3). This uses the actual pair of observations, allowing the bit to have completely different behavior at different counts.

## From the list to the whole experiment

Condition first on the drawn menu $`\mathcal L`$ and the layout. At any matched history use the same policy randomness in both experiments. The chosen setting agrees and fresh records can be coupled to disagree with probability at most $`\max_{f\in\mathcal L}d_\pi(f)`$. The probability of a first disagreement by shot $M$ is at most $M$ times this maximum. Early stops can be padded. This bounds transcript TV even if the layout determines the policy.

The menu and layout have a common joint distribution under the hypotheses. Include them in the transcript. Its TV $D$ is bounded by the average conditional bound. Jensen, maximum squared bounded by sum of squares, independence of layout from the list, and (4) give

```math
 D^2\le M^2\mathbb E_{\mathcal L,\pi}\sum_{f\in\mathcal L}d_\pi(f)^2
 \le M^2 L\,\frac{64^r}{\binom nr}.
```

Classifying by which residue receives greater estimated mass succeeds whenever histogram estimation succeeds. Since the required success holds on every fixed instance after averaging over list randomness, both average success probabilities are at least $`2/3`$. This implies $`D\ge1/3`$ and proves (1). The argument allows a worst instance chosen independently of a public draw. It never chooses a new device or preparation in response to the realized menu.

## Scope and prior work

[Bravyi et al., Lemma 1 and equations (2), (5)–(7)](https://arxiv.org/pdf/2006.14044v2#page=3) use all individual outcomes to achieve standard deviation at most $`A^{-1}/\sqrt M`$ for a bounded diagonal observable in this symmetric case. Their inverse is also the source of the calibrated parity upper bound. Full strings permit every setting to be evaluated later. [Feldman, §B.2 and Theorems B.4–B.5](https://proceedings.mlr.press/v65/feldman17c/feldman17c.pdf#page=43) discuss statistical query simulations of functions returning limited bits on a fresh sample. Those operations allow the queried function to be selected freely. In the present model arbitrary free choices after calibration would allow the calibrated upper bound on every device. Our restriction is the set of choices programmable before calibration. Filmus supplies the spectral facts, with no claims about this experiment.

The implication for observing collective variables concerns **sampling and approximate identification** of a clean count law. Neither exact knowledge of the law of each record nor learning the physical error rates is assumed. Calibration is supplied and may be used in all decoding. The result concerns processing an observed word before discarding it, with no assumption that a count-only detector can implement such a processor. The lower bound reflects the cost of reusing one repertoire across devices. It is compatible with polynomial cost on every given device once that repertoire can depend on the device.

I knew the earlier six-site construction and its check. The assignment suggested testing Filmus levels with a uniform central background. I predicted that low levels vanish even after conditioning on total. The change from parity is the second moment over layouts and its conversion into a finite adaptive TV bound. The literature check covered readout mitigation, population histograms, one-sample query models and the slice basis, plus `python3.13 -B graph/search_archive.py '"readout" "Johnson" "histogram"' --source note --limit 5`. I found no matching operational theorem. Independent review and priority remain open. Revisit the tradeoff if a converse or construction determines the shot cost for fewer settings.

## Reproduction and limits of verification

[Python](j20-timing-bit-readout.py) evaluates the six-site channel directly. It then computes ordered pairs of marked outcomes grouped by both weights and their intersection, taking products of signed block laws. The conditional signed difference for a total of marked weight $m$ uses the difference product divided by $`2^{r-1}`$ and the common probability of $m$. Two independent background words contribute a hypergeometric intersection size. If $`a_\ell`$ is the signed pair mass at intersection $`\ell`$ after conditioning, each matrix entry of $`C_t`$ in the ordinary action on vectors of values is

```math
 \frac{a_\ell}{\binom t\ell\binom{n-t}{t-\ell}}
```

for a feasible intersection. This follows from transitivity on ordered pairs and the uniform inner product. Evaluating the operator on a product of disjoint differences at a word selecting every first member yields its level eigenvalue. The check covers 192 slices with one through four blocks, 7,206 level eigenvalues including 1,672 positive ones, positivity, trace, vanishing and the multiplicity estimate. A separate direct enumeration of all 40,320 layouts at eight sites, below the theorem's size threshold, checks the moment formulas for three nonlinear bits and the maximum over their menu. Two bits have nonzero one-shot TV on every layout there. The sparse bit has nonzero TV on 9,216 layouts.

[Lean](j20-timing-bit-readout.lean) verifies background swap cancellation, the scalar density and variance bounds, the finite trace-to-energy estimate, weighted mixing and the final list inequality from its moment premise. All six use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The Johnson decomposition, its application to the conditional densities, statistical coupling and asymptotic comparison are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-bit-readout.py
p="$PWD/metrics/information-dec20b/j20-timing-bit-readout.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
