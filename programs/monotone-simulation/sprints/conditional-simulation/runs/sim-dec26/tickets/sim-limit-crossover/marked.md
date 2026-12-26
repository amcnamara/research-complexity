# A signed estimate at the crossover

Use the [two-stage experiment](range.md) with $`1\le q=O(\log N)`$, $`\ell=\log_2 N`$, $`a=\min(q,\lfloor\log_2\ell\rfloor)`$, $`r=q-a`$, $`M=2^a-1`$ and $P$ the ordinal of the initial $a$ answers. Define

```math
C=M+\ell\sqrt r,\qquad B=M+\ell r . \qquad (4)
```

Here $B$ is of the order of the [transition count](../sim-limit-adaptive/levels.md#matching-examples) at `dc9018452b80c90e65647525126fa18dd97fe2f2`. The quantity $C$ will control the signed cost. We use arbitrary bounded responses to the complete input.

## Conditional bias and a replacement for the read set

**Test that fails.** Suppose the first answer is a bit $x$ and the next guard is the OR of $x$ and the first NOT output. Freezing the first answer at zero gives one. Freezing it at one gives $x$. A fresh query procedure on the suffix, for a mask retaining the position, therefore reads that bit exactly when $`x=1`$. This is a valid circuit, even though one could simplify the actual second answer to a constant. At $`p=1/4`$, conditioning on reaching the second prefix value gives squared centered answer $`9/16`$ instead of the usual variance $`3/16`$. Even the decision to use the position now depends on its own value.

At a fixed final mask let $`Q_t(X)`$ be the set of live queries of the fresh suffix procedure for prefix $t$. It starts with only the bits fixed by the restriction, **without using any prefix query history**. Write $`T(X)`$ for the entire transcript. Let $`X^{e=i}`$ set the bit at $e$ to $i$. Mark the following positions, merging duplicates.

```math
\begin{aligned}
U(X)&=\{e\text{ live}:P(X^{e=0})\ne P(X^{e=1})\},\\[0pt]
Q(X)&=U(X)\cup Q_{P(X)}(X),\\[0pt]
b_e(X)&=\Pr(e\in Q(X)\mid X,p,\text{draw})/\theta .
\end{aligned} \qquad (5)
```

These are analytic weights. The combined set need not be a stopped query process. The following properties suffice.

* For each mask, membership of $e$ in $Q$ is independent of its own bit with all other bits fixed. If fixed by the mask it is absent. If live and the two prefix values differ, the union includes it in both cases. Otherwise the same fixed-prefix tree runs on both inputs and paths agree until the first read there, or terminate together.
* Thus $`0\le b_e\le1`$, independent of $`X_e`$ in this sense. Moreover $`b_e=1`$ whenever $`T(X^{e=0})\ne T(X^{e=1})`$. Either $e$ is a prefix pivot or a fixed-prefix suffix procedure must query it on every mask keeping it live in order to produce different suffixes.

For **each** $`p\in[1/8,1/4]`$ one still has

```math
\mathbb E_p|Q|=O(\ell),\qquad
\Pr_p(|Q|\gt C_1\ell)=O(N^{-6}) \qquad (6)
```

with $`C_1`$ large enough. Indeed every position in $U$ must be read by a canonical tree computing the prefix from scratch under the same mask. For this tree apply [the path bound (14)](../sim-limit-adaptive/influence.md#switching-along-the-path) with $a$ tests, taking the all-live procedure on failure. For $`Q_{P(X)}`$ apply the fixed-bias tail following [(3)](range.md#a-switching-code-with-a-signed-offset). The expectation follows from the tail since there are $L$ positions in total.

On averaging the density uniformly over $`I=[5/32,7/32]`$ we get

```math
\mathbb E|U|\le \theta M/|I|,\qquad
\mathbb E\sum_e b_e\le O(M+r/\theta)=O(B). \qquad (7)
```

Indeed the expected number of prefix pivotal positions at $p$ is at most $`F'(p)`$ for $`F(p)=\mathbb E_p P(X)`$, by differentiating the finite product and using the fact that every nonzero increment of $P$ is at least one. Each such position is independently retained with probability $`\theta`$. Integrate using $`0\le F\le M`$, then bound the mean suffix query count by [(2)](range.md). This is enough for the unsigned count.

## Use the moments before selecting a prefix

Condition on $p$, the draw and both restriction stages including all revealed bits. Write $`K=|\mathcal T_\rho|=D_\rho+1`$ and let $H$ be the maximum suffix depth from [(2)](range.md). The live bits are still independent product bits. For each fixed $`t\in\mathcal T_\rho`$ let

```math
Z_t=\sum_{e\in Q_t(X)}(X_e-p).
```

The stopped second moment [verified for a fixed tree](../sim-limit-advantage/Bias.lean) at `28671e5f1665534ec0cc6654c357d9a27845a4c8` is $`p(1-p)`$ times its expected number of reads. Each new answer is unbiased after centering, so cross terms vanish when conditioning on previous reads. With $`\mathbb E_\rho`$ denoting expectation in the conditional live-bit law,

```math
\mathbb E_\rho Z_{P(X)}^2
\le\sum_{t\in\mathcal T_\rho}\mathbb E_\rho Z_t^2
\le KH .
```

The selected prefix can depend on every live value. The bound only uses membership in the indicated range. Take a square root **within** this conditioning, then use Cauchy–Schwarz outside it.

```math
\mathbb E |Z_{P(X)}|
\le\mathbb E\sqrt{KH}
\le\sqrt{\mathbb E K\,\mathbb E H}
=O(\sqrt r). \qquad (8)
```

This uses (1) and (2) separately. It avoids a bound on the mean of the product $KH$. With $`r=0`$ the suffix contribution vanishes. Adding $U$ can change the centered sum by at most $`|U|`$, so

```math
\mathbb E\left|\sum_{e\in Q}(X_e-p)\right|
\le O(\theta M+\sqrt r).
```

For any response $`Y(X)`$ independent of the masks given the input, bias and draw, write $`\Delta_e Y=Y(X^{e=1})-Y(X^{e=0})`$. Dependence on the actual guard transcript is allowed. At fixed bias and draw,

```math
\theta p(1-p)\mathbb E_p\sum_e b_e\Delta_e Y
=\mathbb E_p\left[Y(X)\sum_{e\in Q}(X_e-p)\right].
```

This follows by pairing the two settings of each bit using (5). There is no variance assertion about the combined marked set. If $`|Y|\le t`$, the last absolute moment bound gives

```math
\mathbb E_{p,\text{draw}}\left|\mathbb E_{X\mid p,\text{draw}}
                  \sum_e b_e\Delta_e Y\right|
\le O(t(M+\sqrt r/\theta))=O(t C). \qquad (9)
```

The improvement is integrated over the density. The response may change with $p$ in (9), but the distribution of the draw, the frozen tests and the constant pins must remain fixed when deriving (1) and (7).

**Weighted use.** For the specific [alignment argument](../../reports/2026-12-26-132218-alignment.md#why-the-signed-estimate-survives) at `2fd124adb3ee8f036fa37e1c30e7e2164f6b4ead` take $`Y=y(X)f(W)`$ with $`0\le y\le1`$, $W$ the auxiliary completed weight, $`|f|\le t`$ and $`|f(w+1)-f(w)|=O(t/m)`$. Since one of the two settings has weight $W$,

```math
|\Delta_e Y-f(W)\Delta_e y|\le O(t/m).
```

Consequently replacing the difference inside (9) by $`f(W)\Delta_e y`$ costs $`O(t B/m)`$ by (7). If $m$ grows as a fixed positive power of $N$ this is $`o(t)`$, since $`q=O(\ell)`$. Independence of the final data subset is still needed to use its marginal inclusion factor. There is no new dependence on the response in the prefix step. This verifies the signed estimate required in that application, without reviewing its remaining embedding claims.

## Transfer to exact positive bands

Suppose that at every sufficiently large order $V$ of native HALF-CLIQUE, $`N=\binom V2`$, a finite input-independent law has success probability at least $`(1+\gamma_N)/2`$ at each word of weight in $`[N/3,2N/3]`$. Use binary AND and OR, charge every unary NOT including input negations, and allow free constants, wires and shared gates. Use the depth-two frozen-test assumption of [the experiment](range.md#experiment) at every prefix, polynomial mean total description size and polynomial mean binary gate cost, with one fixed polynomial for all orders. The continuation after freezing all NOT outputs is positive and may have arbitrary depth.

Use [the band theorem and experiment](../sim-limit-raw/bands.md) at `4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d`. With a possibly larger fixed integer $A$, replace draws of cost plus total description size above $`V^A`$ by zero, losing at most $`V^{-10}`$ mass. Take $`\lambda,\beta`$ as in [the two-anchor comparison (1)](../sim-limit-raw/anchor.md), in particular $`4\beta\lt\lambda`$ and $`1/\beta`$ is a fixed integer. At desired order $v$ use

```math
V=v^{1/\beta},\qquad n=\binom v2 .
```

If $`\gamma_N\ge1/N`$, one polynomial degree suffices for every band of $d$ consecutive data weights at every start, where

```math
1\le d\le n+1,\qquad
(d-1)C(N,q)\le c_0 N\gamma_N . \qquad (10)
```

Here $`c_0\gt0`$ depends only on the fixed polynomial bounds, including the bound on $`2^q`$. Neither an ordinary circuit for the target nor a supplied layer representation is assumed.

**Why the new marks suffice.** Retain the old pool and embedding. A forced clique of $`\lceil V/2\rceil-\lceil v/2\rceil`$ vertices joins the whole pool of $`\lfloor V/4\rfloor`$ vertices, with all others isolated. Choose a uniform set $S$ of $v$ pool vertices independently of the auxiliary product graph $X$ and masks. Then $`L=\Theta(N)`$ and a pool edge belongs to $`E(S)`$ with probability $`n/L`$. The old proof now has the following inputs.

1. The mean of $`\sum_{e\in E(S)} b_e\Delta_e y`$ has absolute value $`O(nC/N)`$ by (9) and independence. Here $y$ is the actual truncated output on the product completion.
2. The joint exception [in (5)–(7)](../sim-limit-raw/reads.md#the-continuation-at-a-queried-edge) remains $`J=O((n/L)V^{-\lambda}\ell^4)`$ with $`b_e`$ in place of the old read probabilities. To check this, let $`A_e`$ indicate variation of a continued branch off $e$ on the data cube at one of the two settings, choosing the branch at that setting of $X$. Condition on the graph and marks, then plant the data set containing the endpoints of a marked edge. The comparison (2) there applies to both frozen continuations. The return to the actual bit in (6) uses exactly the invariance of membership proved in (5) here. Enlarging the shifts to the whole pool gives a common bound for every marked position, even if correlated with the marks. Their total gap is bounded by the common gap times $`C_1\ell`$ using our (6), with exceptional contribution $`O(LN^{-6})`$ before the factor $`n/(L\theta)`$. For transcript changes at any bias in $`[1/8,1/4]`$ the sum of pivotal probabilities is at most $`\mathbb E_p|Q|/\theta=O(\ell^2)`$ by forcing and (6). Integrating across the two short shifts thus bounds the gap in the old (7) by $`O(V^{-\lambda}\ell^2)`$ in mean. These steps give the stated $`J=\mathbb E\sum_{e\in E(S)} b_e A_e`$, with $`nJ=o(1/N)`$. In particular no decision-tree interpretation of the **combined** set was used in this estimate.

3. The [support estimate (9)](../sim-limit-raw/bands.md#restrictions) still holds. Each actual answer is a constant-depth signed circuit after expanding the polynomially many frozen paths. The mass $`\eta`$ on which $`T_S`$ depends on two or more positions satisfies $`n\eta=o(1/N)`$ by the same thinning. If $`T_S`$ depends on just $e$ but $`y_S`$ has at least two relevant positions, then $`b_e=A_e=1`$. Discarding these two types of draws costs at most $`\eta+J`$.
4. On remaining literal outputs replace a falling literal by one and a rising one by zero with probability $`b_e`$. A fall forces a transcript change and hence $`b_e=1`$. The signed coefficient $u$ of the correction is respectively $`-1`$ and $`b_e`$, and is zero elsewhere. A surviving nonliteral, nonconstant output has constant transcript and witnesses $`A_e=1`$ at every position. Thus [the signed approximation (11)](../sim-limit-raw/bands.md#compare-to-the-signed-sum) gives

```math
\mathbb E\left|u-\sum_{e\in E(S)}b_e\Delta_e y\right|
\le n(\eta+J)+J=o(1/N).
```

The good embedding event preserves the target on the full smaller cube and has superpolynomially small failure. Conditioning on it preserves $`|\mathbb E u|=O(nC/N)`$ since $`|u|\le1`$. The independent final permutation therefore makes the signed correction a common linear function of data weight with absolute slope $`O(C/N)`$, up to truncations and discards of mass $`o(1/N)`$. On any band satisfying (10), choose $`c_0`$ sufficiently small to leave separation at least $`\gamma_N/2`$. As in [the fixed-list argument](../sim-limit-raw/bands.md#from-the-mean-to-a-fixed-positive-answer), $`m_0=\lceil 2^{10}(n+1)/\gamma_N^2\rceil`$ independent draws admit a fixed list simultaneously within $`\gamma_N/8`$ of the corrected means by Hoeffding and a union bound. An integer count threshold separates the labels. One-label bands use constants. All positive costs together are $`O(m_0(V^A+1)+m_0^2)`$, polynomial in $n$ with a degree independent of $q$ within the stated range.

## Checks

[Marked.lean](Marked.lean) checks membership invariance, mandatory marking, the cost of adding a centered bit, the finite selected second moment and its consequence $`2b\,\mathbb E_\rho|Z_{P(X)}|\le H+b^2K`$ for any real $b$. The last form also gives (8) by averaging and optimizing $b$. The five axiom reports are within propext, Classical.choice and Quot.sound under the [pinned setup](range.md#why-record-the-offset). [marked.py](marked.py) uses exact product probabilities on every subcube for four choices of prefix and four biases. It checks the fixed-prefix moments, selected bound, signed identity and mandatory marking. The tests include 1,296 conditional cases and 2,048 toggles, of which 316 changed membership before the correction and none after. The global probability bounds, circuit transfer and integrated estimates are hand proofs.
