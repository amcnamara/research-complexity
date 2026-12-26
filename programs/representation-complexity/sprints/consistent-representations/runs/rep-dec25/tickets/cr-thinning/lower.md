# Intact windows under visible thinning

RANK · `cr-thinning` · 26 December 2026 UTC · Candidate hand proof

## One source and two lower bounds

Use exactly the [six-bit source](../cr-noise/lower.md#a-stationary-instrument-with-a-separator-that-survives-noise) at `925ef7dcfbc1ec4b4d7c686079157a6dccae9ed1` before observation. Its real register has dimension 216. Each outcome consists of a five-bit address and one data bit. Its unobserved map is $`\Delta(X)=\mathrm{tr}(X)I/216`$, its all-zero outcome has map $`\Delta/2`$, and each active gate has its specified raw map times $`\gamma^2`$ with $`\gamma=2^{-12}`$. Start the frame process at $`I/216`$. Emit the six bits in order and initialize at the stationary mixture of the six phases, including pending bits. The start label and $`5\cdot64`$ pending labels cost total dimension $`216(1+5\cdot64)=69336`$. Nothing in this source depends on a length or a channel. A visible erasure channel on each physical bit with survival probability $r$ leaves this memory dimension unchanged. Any local flags, including the unobserved bit, are on the source side.

At length $N$ approximate its observed law on $`\{0,1,*\}^N`$ in whole-word TV at most $`0\le\delta\lt1`$ by

```math
 Q(w)=\frac{\sum_{j=1}^M |f_j(w)|^2}{\sum_{x,j}|f_j(x)|^2},
```

with positive denominator. Each complex scalar term has a separate subcubic tree of edge dimensions at most $W$, one physical observation per labelled leaf. Allow arbitrary order, precision and entries, fixed along with the trees before the data. There are no discarded indices within a term. The external label costs $`\lceil\log_2 M\rceil`$ bits. For $`0\lt r\le1`$, absolute positive constants $`c,C`$ and natural logarithms, the bound is

```math
 \log M\ \ge\ cN\exp\left[-C(1+\log(1/r))\log^u(2W)\right]
      - C + 2\log(1-\delta).
 \qquad (1)
```

| Available terminal test | Arbitrary trees | Chronological trains only |
| --- | --- | --- |
| [Reviewed finite grid](../cr-segments/rotation.md) at `f9904e97f290568778e0a223f9b663f66b8be43f` | $`u=8`$ | $`u=7`$ |
| [Pointwise response](../cr-noise/response.md) at `660c4b8c42f6272e3ce9fa19bd9fd5a320ba0abb` | $`u=3`$ | $`u=2`$ |

The second line requires the stronger response lemma. Both applications here await independent review. For chronological trains count internal state width. Physical leaf conversion costs at most an additional constant factor since the alphabet has size three.

In particular set $`s_N=\log N/(1+\log(1/r_N))`$ for positive survival and zero otherwise. For $`\log M\le N^{1-\eta}`$, $`0\lt\eta\lt1`$ and fixed TV below one, (1) gives

```math
 \log(2W)\ge c_\eta s_N^{1/u}
 \qquad (2)
```

for all sufficiently large $N$. Indeed the leading term in (1) is then at most $`2N^{1-\eta}`$. Along any sequence with $`s_N/(\log\log N)^u\to\infty`$, every polylogarithmic width requires $`\log M\ge N^{1-o(1)}`$ and the allowed lists have TV tending to one. Unbounded ratio suffices to preclude a polylogarithmic bound along the whole sequence by choosing a subsequence.

## The clean one-window implication

We specify the clean input to avoid any dependence of hidden constants on $r$. In particular the [fixed-support result](../cr-support/result.md) at `521eea0a7bc5b6594c3600dd7203a0cc0e744c13` as a black box does not give (1). Here the retained bits are used directly. No pair encoding or subsequent channel acts on a successful interior.

For sufficiently large integer $k$ with $`W^{T+1}\le d`$, put

```math
 T=100000,\quad d=2^{k-2},\quad S=(T+2)k,\quad D_0=72,\quad
 \ell=2+b\big(1+2D_0(3D_0+1)\big).
```

Take $`n=12kS`$ slots on arbitrary trees, or $`n=S`$ on chronological trains. One window has $`P=2+n\ell`$ clean frames in their original order. Write $`\rho=\gamma^{2P}`$. The parameters for the two lines of the table are

```math
 \begin{aligned}
 b_0&=10^7 k^5((T+1)k+2),&
 b&=3b_0,& \beta&=\rho^2 2^{-4b_0},\\[0pt]
 m&=2^{10^{12} k},&
 b&=200000\log_2 m,& \beta&=\rho^2 m^{-160000k}.
 \end{aligned}
 \qquad (3)
```

Let $H_P$ be the clean window law starting at $`I/216`$ and ending by trace. We use the following inequality for $j$ independent copies against a single normalized scalar term of the stated type, with $`A(P',Q')=\sum_w\sqrt{P'(w)Q'(w)}`$.

```math
 A(H_P^{\otimes j},Q_1)^2\le e^{-\lambda j},\qquad
 \lambda=\min\left\{\frac{\alpha}{4},
      \frac{\beta}{\max(1,8\log(W)/\alpha)}\right\},\qquad \alpha=\rho/4 .
 \qquad (4)
```

Here is the verification, using the program proof of [cr-support (5)–(11)](../cr-support/proof.md#one-program-control-for-the-chosen-slots) at `819a46c4c4be4518f2488c5c5970fe4620cd0ca3`. It is important to distinguish a tested edge from all the simultaneous restrictions.

**Arbitrary trees.** Use all address bits as controls. For either parity of adjacent data-bit pairs, pin addresses to Prepare then Test for each matched pair and to Prepare on any singleton. The control probability is $`\rho 2^h`$ for $h$ groups. The clean data are independent fair bits per group, copied in each pair. Every nontrivial data split separates a pair for some parity, so the mean squared operator norm of the conditional probability root is at most $`1-\rho/2\le e^{-\alpha}`$.

In a rooted data tree with a terminal leg of dimension at most $W$ counted in degree three, if any edge crosses more than $`4k`$ physical data adjacencies, one control splits more than $`2k`$ independent pairs. Squared affinity of a rooted squared vector norm to the conditional law is at most $`W2^{-2k}\le1/2`$ by [the rank estimate](../cr-width/amplification.md#one-packing-gives-both-tests), with the output index on its side of the edge. The mean loss exceeds $`\beta`$.

Otherwise each edge meets at most $`4k`$ slot hulls since each such hull supplies a distinct crossed internal adjacency. At most $`6k`$ hulls meet any vertex, by counting incident edges. Pick a hull whose point nearest the output is deepest and delete every intersecting hull. These all contain the picked top by comparability on a path from the output. Repeat to obtain at least $`2S`$ disjoint hulls. Contract them to marked vertices and span them and the output by a minimal tree. A degree sum leaves at least $S$ marked vertices of degree at most two, since unmarked internal vertices have degree at least two. Keep $S$ such slots in chronological order, fixing data everywhere else. For each segment of at most $`T+1`$ retained slots, cutting the exits of its hulls gives dimension at most $`W^{2(T+1)}\le d^2`$ for the span of functions of the complementary rotations **and terminal index**. No cut splits any retained slot.

**Chronological trains.** Keep all $S$ slots. At one conditional window, consecutive slots are one interval, so the two boundary bonds give span dimension at most $`W^2\le d^2`$ immediately. There is no selection overhead. The terminal leg can be kept at the chronological end.

**Common program.** First Reset, then the slots, then Finish. Skipped slots apply Clear throughout. The retained slots load the rounded matrices for $k$ rotation layers as in [the raw implementation](../cr-noise/lower.md#raw-rotation-transfers). Half, signed quarter additions in pairs and input and buffer cycles load $b$ signed binary digits from least to most significant. Clear and Read delimit a slot. This costs exactly $`\ell`$ frames. The addresses are fixed across all rotation values after the slots are chosen. Sign choices use only the data bits. Reading the two banks sums the local flag incoherently. For the one program control of probability $`p_*`$ and the prescribed data string $`w(v)`$ for rotation tuple $v$, the joint probability is $`\rho\widetilde F(v)`$, the clean rounded transfer of [cr-support (6)–(8)](../cr-support/proof.md#one-program-control-for-the-chosen-slots) with certificate factor one.

If conditional affinity $a$ satisfied $`p_*(1-a^2)\le\beta`$, multiplying the normalized conditional vector by $`\sqrt{p_*/\rho}`$ and substituting $`w(v)`$ would approximate $`\widetilde F(v)`$ in squared norm to $`\sqrt\beta/\rho`$ at **every** tuple by the TV event bound. The previous paragraph gives the same simultaneous segment bounds used in that argument. For the first line of (3), rounding costs at most $`2^{-2b_0}`$ on the uniform rotation grid, and the additional error is at most $`2^{-2b_0}`$. Normalizing on that grid, where the ideal mean is at least $`\exp(-O_T(k))`$, contradicts the [finite terminal test](../cr-segments/rotation.md#the-terminal-test) at tolerance $`2^{-b_0}`$. For the second line, each rescaled center layer has operator error at most $`m^{-120000}`$ and annihilates every input in the ideal program. The additional rescaled error from the proposal is at most $`m^{-19000k}`$ even scaling all $k$ layers. This gives the [pointwise contradiction](../cr-support/proof.md#pointwise-test-giving-the-stronger-exponent). Both tests concern one substituted function, with no injectivity assumption. Taking the supremum over all entries at each control gives mean squared affinity at most $`1-\beta\le e^{-\beta}`$.

Thus [independent-copy amplification](../cr-width/amplification.md#statement) at `b3668b1cb35d9da71248c3bd95af031a2cac651c`, [checked](../cr-amplify/review.md) at `cb0cde52ac49f258a5e3d82db2fc85009f388d48`, gives (4) for arbitrary trees. For the shorter chronological window use the following direct argument. After any fixed history of earlier copies of positive proposal mass, summing squared moduli over all later copies gives a positive semidefinite form on the current outgoing bond. Its positive square root realizes the conditional marginal with a terminal vector of dimension at most $W$. Conditioning further on the current addresses only pins individual physical sites. Cauchy–Schwarz on the address probabilities gives squared conditional affinity at most $`e^{-\beta}`$ by the program test. In the chain rule for affinity sum out the last copy first, bounding this factor uniformly in its history, and repeat. The result is $`e^{-j\beta}`$ in squared affinity, sufficient for (4). Zero proposal cells contribute nothing.

## Paying for masks, phases and trials

At a fixed phase there are at least $`F_N=\max(0,\lfloor N/6\rfloor-1)`$ complete frames. Use $`J=\lfloor F_N/(P+2)\rfloor`$ disjoint trials of $`P+2`$ frames each. A success requires all $`6(P+2)`$ sites visible and an all-zero frame at each endpoint. For every retained interior $w$ the success map is

```math
 \sigma H_P(w)\Delta,\qquad \sigma=\tfrac14 r^{6(P+2)} .
 \qquad (5)
```

Indeed visibility multiplies the unnormalized map by exactly its mask probability. Both separators have clean map $`\Delta/2`$. Summing over $w$ gives $`\sigma\Delta`$, and failure summed over its full words gives $`(1-\sigma)\Delta`$, since the unconstrained trial has map $`\Delta`$. This identity works with partial frames at either end of the full observation.

Partition by success locations, all failure words and all sites outside the trials. A successful trial pins just its endpoint symbols and restricts each interior site separately to the two visible letters. These are Cartesian restrictions. In particular a proposal is still a scalar tree term of the same width on that cell after pinning, restricting physical alphabets and normalizing once. No summation over erased locations has been performed on the competitor. The same holds in chronological order. By (5), on every positive target cell with $j$ successes the interiors have law $`H_P^{\otimes j}`$. Before revealing the complete failure words the count is binomial with parameters $`J,\sigma`$ by the two aggregate maps.

By Cauchy–Schwarz over cells and (4), the squared affinity to any one normalized term at this phase is at most

```math
 \mathbb E e^{-\lambda j}=(1-\sigma+\sigma e^{-\lambda})^J
 \le e^{-J\sigma\lambda/2}.
```

This includes zero for missing proposal cells. In either argument squared affinity to a mixture is at most the sum of the component squared affinities, by subadditivity of the root and Cauchy–Schwarz with the mixture weights. Normalize nonzero terms individually with weights proportional to squared norms. Pay the six possible phases and the $M$ terms to get

```math
 (1-\delta)^2\le6M\exp(-J\sigma\lambda/2).
 \qquad (6)
```

Take $`k=\max(k_0,2+\lceil(T+1)\log_2 W\rceil)`$. In each respective case $`P=O(k^u)`$ and $`\log(1/\lambda)=O(k^u)`$ by (3)–(4). Thus $`\log(1/(\sigma\lambda))=O(k^u(1+\log(1/r)))`$ with absolute constants. Inserting $`J\ge N/(6(P+2))-3`$ into (6) proves (1), including floors. In particular the adverse event of seeing no success has not been ignored. If $`J\sigma`$ is tiny, dropping all successes costs at most $`J\sigma`$ in TV, and (6) makes no effective claim.

## Scale comparison

For $`r_N=\exp(-(\log N)^\nu)`$ with $`0\lt\nu\lt1`$, we have $`s_N\sim(\log N)^{1-\nu}`$. At every fixed $`0\lt\eta\lt1`$, (2) with $`u=8`$ alone rules out polylogarithmic width even on independent trees. For $`r_N=N^{-a}`$, $`0\lt a\lt1`$, $`s_N`$ tends to $`1/a`$. Equation (2) then gives only a constant lower bound, and [one real chronological amplitude](upper.md) has polylogarithmic width. In both examples the expected number of survivors diverges. A count of survivors alone in place of their local arrangement does not justify the trial calculation.

## Reproduction

Run `python3.13 -B windows.py` with NumPy. The [exact control](windows.py) uses the two-state gate diagnostic from [shells.py](../cr-noise/shells.py) at `925ef7dcfbc1ec4b4d7c686079157a6dccae9ed1`. Summing over all clean explanations and all masks checks the map of an unrestricted frame, full visibility and exactly one missing bit. At five rates including both endpoints it checked (5) on 20,480 two-frame interiors and the complete binomial maps over seven trials. These finite tests do not establish the analytic rotation bounds, the asymptotic scales or their tree application.
