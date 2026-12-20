# How many bits of a noisy word replace a calibrated choice of measurement?

TIMING · `j20-timing-readout-length` · 20 December 2026

**Linear simultaneous readout is necessary and sufficient with polynomial shots and polynomially many settings programmed before calibration.** Every fixed positive fraction of the word suffices if the polynomial degree may depend on that fraction. With a menu programmed after calibration, one extra bit suffices. In both cases the noisy total is available from the same shot.

## Observation, cost and quantitative claim

Each shot draws an independent word $`X\in\{0,1\}^n`$ from the same unknown law. Its sites can be arbitrarily dependent. The clean count histogram is the law of $`|X|`$. The observed word $Y$ results from independent symmetric flips, independent of $X$, with known rates satisfying

```math
 0\le q_i\lt1/2,\qquad A=\prod_i(1-2q_i)\ge R^{-1},\qquad R=n^c
```

for any fixed $`c\gt0`$. A setting is an arbitrary map $`f:\{0,1\}^n\to\{0,1\}^b`$. The only record is $`(T,f(Y))`$ with $`T=|Y|`$. Thus $b$ counts all simultaneous bits beyond the free total. A full fixed-width record takes $`B=b+\lceil\log_2(n+1)\rceil`$ bits. We include the count even in the lower bound's encoding length. With $M$ shots this format uses $`MB`$ recorded bits, of which $`Mb`$ are charged. There is no claim about optimal variable-length storage or the least possible number of shots.

The list of at most $L$ maps is fixed before calibration. It may be chosen by a public random draw once, independently of the device and the preparation. After calibration, each setting can be chosen adaptively using the entire past and private randomness before observing the new word. There is no access to the word outside the setting and the count, and no preflip. The choice of setting is a control, with at most $`\lceil\log_2 L\rceil`$ index bits if communicated separately. Computation and exact calibration are free. For every fixed device and law we require TV error at most $`1/8`$ with probability at least $`2/3`$, including menu randomness.

Set

```math
 r=\left\lfloor\frac{\log R}{6\log 3}\right\rfloor,\qquad W=B+r .
```

For $`r\ge1`$ and $`n\ge6r`$, success in at most $M$ shots requires

```math
 1\ \le\ 144 M^2 L\left(\frac{16384\,W}{n}\right)^r .
 \qquad (1)
```

In particular, given **any** polynomial bounds on $M$ and $L$, necessarily $`b=\Omega(n)`$. The constant depends on $c$ and those polynomial bounds. Indeed
$`W\ge (n/16384)(144 M^2 L)^{-1/r}`$, with $`r=\Theta_c(\log n)`$. Subtracting $`O_c(\log n)`$ for the count and $r$ preserves a linear lower bound.

More generally for $`1\le b=o(n)`$ the order of the log menu size with polynomial shots is

```math
 \log L=\Theta_c\left(\log n\cdot\log\frac{n}{b+\log n}\right).
 \qquad (2)
```

The lower guarantee holds for every polynomial shot cap and the upper is attainable with $`O(nR^3)`$ shots. In (1), the second logarithm in (2) tends to infinity, so the $`O(\log n)`$ cost from fixed polynomial shot growth is negligible. For $`b=0`$ the hard pair below has identical records even with unlimited shots.

## Upper bound by reading a covering set

Use [the parity estimator, equations (2)–(3)](j20-timing-parity-readout.md#upper-bound-by-a-signed-count-correction) at `096ee4339`, [checked at](j20-check-parity-readout.md) `48c797716`. With $`O(nR^3)`$ shots it needs only one parity of a designated subset of size at most $`k=\min(n,\lceil\log_2(128R^2)\rceil)`$ together with the count. It also gives a calibrated list of $`O(nR^3)`$ single-bit functions. Reading the entire word is the direct upper bound for one preprogrammed setting.

For $`k\le b\le n`$, cover all subsets of size $k$ by sets of size $b$. A setting reports the $b$ individual bits in its set in a known order. Given any designated parity, choose a covering set containing its support, extending that support to size $k$ if necessary. Compute the parity of the designated bits from that single report. This preserves the estimator's law.

Use [Gordon, Kuperberg and Patashnik, §2](https://arxiv.org/pdf/math/9502238#page=1) for the greedy covering rule. Of the remaining uncovered subsets, the best setting covers at least the fraction $`p=\binom bk/\binom nk`$ by averaging over all settings of size $b$. Hence $`\lceil(1+\log\binom nk)/p\rceil`$ settings suffice by geometric decay. Since $`1/p\le(en/b)^k`$, this is polynomial for $`b\ge\alpha n`$ with fixed $`\alpha\gt0`$ and gives (2) for sublinear $b$ in this range. For $`1\le b\lt k`$ use the parity list directly, with unused bits fixed. Its log size is $`O_c((\log n)^2)`$ as required.

## Lower bound from a marked set of coordinates

Reuse [the six-site block](j20-timing-parity-readout.md#six-sites-with-exactly-the-same-noisy-total) and [the XOR choice of labels](j20-timing-bit-readout.md#a-common-noisy-count-with-hidden-variation-inside-each-slice) at `9295267ca`. Change the background law. This allows a direct application of an inequality for small output cells on the full Boolean cube.

In each of $r$ blocks use contrasts $`1/9,1/3,1`$ on three successive pairs. The clean law $P$ gives `000000`, `001111`, `110011`, `111100` weights $`62,125,8,125`$ divided by 320. Use its bitwise complement law $Q$ for label one and $P$ for zero. Clean counts equal twice the label modulo four. Both noisy counts have mass vector $`(8200,29120,50200,58240,50200,29120,8200)/233280`$. Under hypothesis $`u\in\{0,1\}`$, draw independent fair labels conditioned on their XOR being $u$, then independent blocks given labels. Their $`6r`$ coordinates are called marked.

The other $`N=n-6r`$ sites are noiseless. Draw them independently of the blocks as a **uniform word conditioned on its weight being in residue** $h$ modulo four. Choose a most likely residue for the uniform background so its unconditioned probability $`p_0`$ is at least $`1/4`$. On every shot redraw all labels, inputs and noise. The layout is a single uniform permutation $`\pi`$ of the $n$ positions, fixed across shots and common to both hypotheses. Disclose it after programming if desired. The device is admissible since $`A=3^{-6r}`$. Clean counts now lie in residue $`h+2u`$ modulo four, with disjoint target histograms. Noisy totals have identical laws.

Let $`\Delta(z)`$ be the noisy marked word probability under zero minus that under one, before permuting. For each residue $s$ define the signed density relative to the uniform marked cube

```math
 g_s(z)=2^{6r}\Delta(z)\,\mathbf 1\{|z|\equiv s\bmod 4\}.
```

Write hats for uniform Walsh coefficients, with characters $`\chi_J(z)=(-1)^{\sum_{i\in J}z_i}`$. Then

```math
 \lvert\widehat g_s(J)\rvert\le 2,\qquad
 \widehat g_s(J)=0\quad\text{if }J\text{ misses any block}.
 \qquad (3)
```

The first bound follows from the absolute mass of the difference. For the second, all labels outside the missed block have the same joint distribution under either hypothesis. The missed block enters the tested quantity only through its count, whose conditional law does not depend on its label. Thus even restriction to a residue preserves the cancellation. All possible masks in (3) belong to a common collection $`\mathcal A`$ of cardinality at most $`64^r`$ with degrees between $r$ and $`6r`$.

## Including the simultaneous count in the Fourier estimate

Fix one setting. On the entire $n$-cube let $`H(y)`$ be the unit coordinate vector at record $`(|y|,f(y))`$, padded to dimension $`2^B`$. Its uniform Fourier coefficient at a subset $S$ is a vector $`\widehat H(S)`$. Write $`z(S)=\|\widehat H(S)\|_1`$ and let $`D_\pi(o)`$ denote the observed signed probability gap at output cell $`o=(t,v)`$. The key identity is

```math
 p_0D_\pi(o)
 =\mathbb E_{\mathrm{unif}}\!\left[H_o(Y)\,g_{t-h}(Y_\pi)\right]
 =\sum_{J\in\mathcal A}\widehat g_{t-h}(J)\,\widehat H_o(\pi J).
 \qquad (4)
```

Here $`Y_\pi`$ is the ordered subword on the marked sites after placement, residues are taken modulo four, and the expectation is over a **uniform comparison word**, with no readout noise applied to it. To verify (4), first take the actual joint density difference relative to that uniform word. It equals $`2^{6r}\Delta(Y_\pi)`$ times the indicator of the background residue divided by $`p_0`$. On this output cell the background restriction is exactly $`|Y_\pi|\equiv t-h\bmod 4`$. Expand the resulting marked density in Walsh characters. This proves both equalities. The dependence on the cell total is essential.

Sum absolute values **over the outputs before squaring**. From (3)–(4), with $`d_\pi(f)`$ the joint report TV,

```math
 d_\pi(f)=\tfrac12\sum_o|D_\pi(o)|
 \le 4\sum_{J\in\mathcal A} z(\pi J).
 \qquad (5)
```

The following bound treats all output cells together. [Ben-Aroya, Regev and de Wolf, v2, Lemma 6](https://arxiv.org/pdf/0705.3806v2#page=11) applied to the diagonal matrix with diagonal $`H(y)`$ gives, for $`0\lt\delta\le1`$,

```math
 \sum_{S\subseteq[n]} \delta^{|S|} z(S)^2
 \le 2^{2\delta B}.
 \qquad (6)
```

The matrices have trace one. The paper's [trace norm](https://arxiv.org/pdf/0705.3806v2#page=8) is the unnormalized sum of singular values, hence precisely the sum of absolute Fourier entries here. Equivalently, the diagonal case of [their Theorem 1](https://arxiv.org/pdf/0705.3806v2#page=3) for a single scalar indicator of uniform mass $a$ bounds its weighted Fourier Euclidean norm by $`a^{1/(1+\delta)}`$. The triangle inequality in weighted Euclidean space and concavity sum these bounds over at most $`2^B`$ cells to at most $`2^{B\delta/(1+\delta)}`$. This replaces the crude factor counting all cells by a bound sensitive to their small masses. No physical quantum encoding is used.

## Placement, menus and adaptive use

Take $`\delta=r/W`$. We can assume $`n\ge12W`$ as (1) is trivial otherwise. For $`r\le j\lt6r`$, consecutive weighted dimensions $`\delta^j\binom nj`$ have ratio $`\delta(n-j)/(j+1)\ge1`$. Therefore the denominator at each active degree is at least $`\delta^r\binom nr\ge(n/W)^r`$. Since $`\pi J`$ is uniform among subsets of its size $j$, (6) gives

```math
 \mathbb E_\pi z(\pi J)^2
 \le\frac{2^{2\delta B}}{\delta^j\binom nj}
 \le (4W/n)^r .
```

Cauchy–Schwarz in (5), with no independence among masks, now yields

```math
 \mathbb E_\pi d_\pi(f)^2
 \le16\,|\mathcal A|^2(4W/n)^r
 \le16(16384\,W/n)^r .
 \qquad (7)
```

Condition on the list and layout. Couple two runs with identical policy randomness until the first discrepancy. At a matched history they choose the same setting and their fresh records admit disagreement probability at most the maximum single-shot TV over the list. The full transcript TV is at most $M$ times that maximum, even with early stopping. Average over the common layout and list law, including both in the transcript. Jensen and maximum squared bounded by sum of squares give squared TV at most $`16 M^2 L(16384\,W/n)^r`$ by (7). Independence of the list and layout is needed here.

Accurate histogram estimation distinguishes the two residues with success at least $`2/3`$ under each hypothesis, after averaging first on each fixed instance and then over layouts. Thus transcript TV is at least $`1/3`$, proving (1) with an instance chosen independently of the public draw. Exact indistinguishability is unnecessary.

## Comparison and verification

[Bravyi et al., Lemma 1 and equations (2), (5)–(7)](https://arxiv.org/pdf/2006.14044v2#page=3) retain the individual outputs. For a diagonal observable bounded by one their deviation bound in this case is $`A^{-1}/\sqrt M`$. They supply the inverse used by the parity estimator. [Ben-Aroya et al., Theorem 7](https://arxiv.org/pdf/0705.3806v2#page=11) bound bias for random subset parity on uniform words. We use their stronger weighted estimate directly. The operation here estimates a **clean collective histogram** from nonuniform noisy samples with known device information available to the policy. The residue restriction and (4) relate that experiment, including the free total, to a uniform Fourier test on a fixed encoding. The result prices simultaneous output length as distinct from the number of preprogrammed functions in the one-bit result. It gives a sampling obstruction under device uncertainty at programming time, without asserting an impossibility from exact probability tables.

I knew the six-site and one-bit arguments. The prediction before testing concerned small cells on the slice. Passing the conditioning through the total in (4) allowed a cube estimate instead. I searched readout mitigation, noisy histogram estimation, restricted sampling and subset random access codes, plus `python3.13 -B graph/search_archive.py '"readout" "random access code"' --source note --limit 3`. I found no matching result in the sources checked. Priority and independent verification remain open. The theorem does not fix the best linear fraction at prescribed polynomial degrees or the optimal shot dependence.

[Python](j20-timing-readout-length.py) checks the signed coefficients and (4) exactly in 24 cases covering 970 output cells. Dropping the residue restriction gives a mismatch in 669 cells. It also checks (6) over 93,440 mask contributions using integer powers and 27,432 weighted dimension inequalities. At 14 sites one seeded draw of 105 settings of size six missed two triples, while greedy choice covered all 364 triples in 26 settings. A positive-probability existence estimate would not guarantee every draw. [Lean](j20-timing-readout-length.lean) covers the residue identity, the finite sum transfer given a Fourier expansion, summing bounded responses over cells, the level ratio and the layout second-moment inequality from per-mask bounds. All five theorems use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The probabilistic reduction, application of the published inequality, coverage, coupling and asymptotic deductions are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-readout-length.py
p="$PWD/metrics/information-dec20b/j20-timing-readout-length.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
