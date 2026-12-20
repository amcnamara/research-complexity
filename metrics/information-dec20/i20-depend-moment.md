# Vanishing mean interaction permits a subexponential second moment

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [tail bound and first counterexample](i20-depend.md) at `7124c3029` · [section check](i20-check.md) at `8abd95d9b`. Author proof with partial formal checks. Independent review and priority remain open. Class obligations are unchanged.

## Negative answer

Keep the [same local mixed differences](i20-depend.md#a-tail-bound-with-the-right-scale) of the natural log density, maximized over each pair of triples at the actual exterior. Let $W$ denote their sum. For every sufficiently large $r$ there is a positive law $P$ on $r$ visible binary triples such that

- for **every** block and **every** exterior the smallest conditional atom is $`1/12`$ and the absolute alternating log odds are $`4\log 2`$,
- $`\mathbb E_P W=O(r^{-4})`$,
- for the uniform visible law $Q$,

```math
\sum_x P(x)^2/Q(x)\le\max_x P(x)/Q(x)\le 2^{O(\sqrt{r\log r})}.
```

This uses one pairwise Gibbs component, all factors constant, no hidden variables and no input-dependent choices. The target is a fixed finite table, chosen by existence. Its construction may use exponentially many centers. They impose no resource cost on the proposal. The error measure is global. There is no sampling-time or representation guarantee for the target.

The earlier plateau left a rare region of overlap with uniform, which controlled TV alone. This construction caps the likelihood ratio **everywhere**. The conditional contrast can change sign with the exterior. A condition fixing its orientation would require a separate argument.

## A law from distances to even centers

Use the parity vector $y$ of the $r$ triples. Given $y$, distribute mass uniformly among its $`4^r`$ visible preimages. Density ratios against uniform are then exactly those on parity vectors. Fix a nonempty list of even Hamming weight centers in the parity cube. Let $`D(y)`$ be the smallest Hamming distance to a listed center. For an integer $L$ set

```math
w(y)=2^{-|D(y)-L|},\qquad Z=\sum_y w(y),\qquad p(y)=w(y)/Z .
```

Adjacent parity vectors have nearest distances differing by at most one by the triangle inequality. All distances to even centers have the parity of the input weight. Hence the nearest distances differ by exactly one, even at ties. Taking absolute distance from the integer $L$ preserves this unit step. The two parity probabilities in any block conditional are $`1/3`$ and $`2/3`$. Splitting each among four visible atoms gives the stated floor and contrast.

Suppose a word has distance $d$ to one center, $`L+2\le d\le U`$, and distance greater than $`U+4`$ to every competitor. Call it good. Changing any two parity bits leaves that center uniquely nearest and the new distance at least $L$. On this entire neighborhood $`\log_2 w`$ is $L$ minus distance to the same center, an affine function of the parity bits. Consequently every mixed difference vanishes there at the original word. On any word each mixed difference is at most $`2\log 2`$ by the unit step.

## Most weight lies in good regions

Write $`V=(3/2)^r`$, the sum of $`2^{-d}`$ over distances to any fixed center with multiplicities. Set

```math
\begin{aligned} a&=3+\left\lceil\sqrt{4r\lceil\log_2 r\rceil}\right\rceil,\quad L=\lfloor r/3\rfloor-a,\quad U=\lfloor r/3\rfloor+a,\\[0pt]
M&=\left\lfloor\frac{2^r}{2^{U+4} V r^6}\right\rfloor . \end{aligned}
```

For large $r$ the radius $L$ is positive and $M$ grows exponentially since $`1-1/3-\log_2(3/2)\gt 0`$. Draw $M$ centers independently and uniformly from even words, allowing repeats.

Choose a uniform sending index and flip each bit of its center independently with probability $`1/3`$. A particular received word at distance $d$ has conditional probability $`2^{-d}/V`$. Hoeffding's inequality bounds the chance of leaving $`[L+2,U]`$ by $`2\exp(-2(a-3)^2/r)\le 2r^{-8}`$. For every received word, the number of possible competitors within distance $`U+4`$ is at most $`2^{U+4}V`$, since each contributes at least $`2^{-U-4}`$ to the distance sum $V$. The other centers remain independent uniform even words. Their total collision probability is at most

```math
(M-1)\,2^{U+4}V / 2^{r-1}\le2r^{-6}.
```

Fix a list with failure probability at most $`\epsilon=2r^{-8}+2r^{-6}`$ under the uniform sending index and noise. A success identifies the sending index uniquely. Repeated centers cannot succeed. Put $`b=M2^L V`$. On a success the weight is $`2^{L-d}`$, precisely $b$ times the joint probability of that sending index and received word. For all words

```math
w(y)\le2^{L-D(y)}\le\sum_{j=1}^M 2^{L-d(y,c_j)}.
```

Summing on successes for the lower bound and over all words for the upper gives

```math
(1-\epsilon)b\le\sum_{y\text{ good}}w(y)\le Z\le b.
```

In particular $`p(\mathrm{bad})\le2\epsilon`$ for large $r$, so $`\mathbb E_P W\le2\epsilon r(r-1)\log2`$. The weight cap $`w\le1`$ gives

```math
\max_x\frac{P(x)}{Q(x)}\le\frac{2\cdot2^r}{b} \le 2^{2a+6} r^6.
```

The last bound uses $M$ at least half its unfloored value. This proves the claim. Increasing the coefficient in $a$ and the power of $r$ in the denominator of $M$ permits any fixed polynomial decay of the exceptional probability at the same order of log cost.

## Why a stationary sweep can mislead

Start at $`Y\sim p`$ and fix any ordered set $S$ of $m$ distinct positions. Update each exactly once by sampling from the current full conditional, using fresh randomness. Denote the result by $`Y'`$. Each update preserves $p$. The union bound gives probability at most $`2(m+1)\epsilon`$ of ever seeing a bad state, including the endpoints. Throughout any all-good trajectory the nearest center stays the same. Thus the sweep almost always sees only neighborhoods with zero mixed differences.

Nevertheless in bits, writing $`T=S^c`$ and $`h_2`$ for binary entropy,

```math
\begin{aligned} H(Y'_S\mid Y_T)&=H(Y)-H(Y_T)\ge m-2a-6-6\log_2 r,\\[0pt]
H(Y'_S\mid Y)&=m h_2(1/3),\\[0pt]
I(Y'_S;Y_S\mid Y_T)&\ge m(1-h_2(1/3))-2a-6-6\log_2 r . \end{aligned}
```

The first inequality uses the largest atom bound. The second follows by the chain rule since previous draws and the input determine each current configuration, and every draw has the same binary entropy. In particular the conditional information retained is linear for a fixed positive fraction of refreshed blocks. It equals the mean relative entropy between the sweep output given its full input and the stationary conditional law given just the exterior. Even a locally stable starting point can therefore cost a linear number of bits in a comparison with that exterior law. In the [positive tail theorem](i20-depend.md#sample-indices-and-skip-large-changes), the comparison instead uses one product on every retained section and controls its likelihood ratio uniformly over completions.

## Reuse and checks

The [family 442 product theorem](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md) and the conditional section result use products with a common reference in each retained section. The present failure concerns replacing their hypotheses by a true-law average. [Austin, Theorem A, v3](https://arxiv.org/pdf/1810.07278v3#page=4) controls products based on discrete gradients through a partition of small within-part oscillation, paying for partition entropy. The mean local mixed differences alone give no such small entropy guarantee. [Polyanskiy, Poor and Verdú, Theorem 16 (2010)](https://web.mit.edu/~medard/www/Itpaperaward/Channel%20Coding%20Rate.pdf#page=6) give the random-coding union bound for average error. Here the same conditioning argument counts competitors within a fixed radius with four extra units of clearance, and the absolute-distance weight enforces the density cap. The calculations above give the needed estimates directly.

From the repository root, with `MATHLIB` pointing at a built Mathlib v4.19.0 checkout (`c44e0c8ee63ca166450922a373c7409c5d26b00b`), run

```sh
python3.13 -B metrics/information-dec20/i20-depend-moment.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-moment.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Lean](i20-depend-moment.lean) proves the integer fold step from parity and distance bounds, stability under two changes, and the bad-mass and squared-density estimates given an embedded good submeasure. Pinned Lean 4.19.0 with prebuilt libraries passed at trust zero. Axioms are confined to `propext`, `Quot.sound` and `Classical.choice`. The construction, random list selection, entropy argument and connection to visible triples are handwritten.

[Exact checks](i20-depend-moment.py) cover 46,520 parity vectors across choices of centers and folds, including all nonempty even-center subsets through four blocks. Integer counts check the binomial tails, ball sizes, list bounds and likelihood estimates at 16,384, 24,577 and 32,768 blocks. No explicit large list is needed for the existence proof. The example leaves open the least possible growth of the reverse second moment under the same mean criterion.
