# One exceptional position in an otherwise common report

**VALUE · i20-value-anchor · 20 December 2026.** Seat 3, starting at `ab046c5fa`. In arbitrary finite experiments the exact price is the cost of one response map with **exact baseline rows and the prescribed TV slack on exceptional rows**. The proof uses all path overlaps without assuming independent errors. It removes the regularity, component independence and erasure assumptions of [the exceptional-block example](i20-value-masked.md).

## Operational rate

Fix finite nonempty alphabets and three stochastic matrices on one state space $`\mathcal X`$. The observation is $`A_x(y)`$, the baseline report is $`B_x(z)`$ on $`\mathcal Z`$, and the alternative is $`C_x(v)`$ on $`\mathcal V`$. Alice sees an arbitrary word $`x^n`$. Bob alone sees independent observations with rows $`A_{x_i}`$. There is one fixed-length message before Bob learns the exceptional position $j$. Private coins and unlimited independent shared uniform bits are free. Bob then returns the whole word. For path $j$ the target is

```math
T_{j,x^n}=\bigotimes_{i=1}^n
\begin{cases} C_{x_i} & i=j, \\[0pt] B_{x_i} & i\ne j. \end{cases}
```

Maximize marginal TV over all words and positions after averaging coins and observations. Require limsup at most $`1-\beta`$, for $`0\lt\beta\le1`$. This imposes no joint law across paths or with the observation. The exceptional position is a fixed parameter of each test. Allow $`nR+o(n)`$ bits at rate $R$. All logs use bits.

Let $F$ range over pairs of functions from $`\mathcal Y`$ to $`\mathcal Z`$ and $`\mathcal V`$. At state $x$ sample $F$ from a kernel $`K_x`$ independently of $Y$ given $X$. Write $`B^K_x,C^K_x`$ for the individual laws of its two outputs at $Y$. Then

```math
\boxed{
R(\beta)=\max_\pi\min_K I_\pi(X;F\mid Y),\qquad
B^K_x=B_x,\quad \mathrm{TV}(C^K_x,C_x)\le1-\beta\quad(\forall x).
} \qquad (1)
```

The feasible set is fixed, compact and nonempty by random constant functions. The minimum varies continuously in the prior. The order of maximum and minimum also interchanges by finite-dimensional convex minimax, since conditional mutual information is convex in the kernel at fixed prior by log-sum and concave in the prior at fixed kernel by $`H(F\mid Y)-H(F\mid X)`$. Thus a single feasible kernel can attain the worst-prior value.

**Upper bound.** Apply the [shared map transmission construction](i20-value-union.md#constructing-one-message) of `2a42d260a` to this kernel. Alice transmits the input type. On the independent map word she uses the product target of the kernel rows and Bob uses the product of map posteriors at his observations under the type prior. The shared exponential race with $M$ labels disagrees with the ideal map word with probability bounded by the average target-to-proposal ratio divided by $M$, clipping at one before averaging. The log ratio has mean $`nI_\pi(X;F\mid Y)`$ for the type $`\pi`$ and variance $`O(n)`$ uniformly by the [finite-alphabet second moment bound](i20-value-growing.md#one-code-for-all-the-choices). Payload overhead $`2n^{3/4}`$ bits suffices by Chebyshev, and dyadic approximation costs vanishing TV. Independent ideal maps evaluated along any path give the exact baseline product on the other sites independently of one $`C^K_{x_j}`$ sample. Only that sample contributes TV before the transmission error.

## Selecting an anchor without losing the exception

Fix a prior $`\pi`$ and feed the protocol independent inputs from it. At length $n$ denote the minimum row overlap by $`\beta_n\gt0`$ and message bits by $b$. Sample the outputs for **every** path from the same message, observation and shared seed, using private coins as needed. For path $j$ let $`O_{j,x^n}`$ be its marginal law at the input. Attach a flag $`H_j`$ of conditional probability

```math
\min\{1,T_{j,x^n}(w)/O_{j,x^n}(w)\}
```

at a sampled word $w$ of positive probability. These events are for analysis only and may use the actual input. Given each input, the unnormalized flagged output law is the pointwise minimum of the two rows and has mass at least $`\beta_n`$. No conditioning on observation values enters the ratio.

Let $`G=\bigcup_j H_j`$ and $`\alpha=\Pr(G)\ge\beta_n`$. Define a changed law $Q$ by conditioning on $G$. Take the first flagged path as the **anchor**, keep its baseline letters and fill its exceptional hole with an independent draw from the true baseline row at that state. Call this completed word $`Z^n`$. For $`V^n`$ take at every $j$ the exceptional output of path $j$, regardless of whether that particular flag was set. Write $`P_{XY}=\pi A`$, $`P_B=\pi B`$ and $`P_C=\pi C`$ for the pair laws including the state.

Three estimates hold together.

1. Let $P$ be the original protocol law with no restriction, choosing a uniform independent anchor and filling its hole with an independent uniform baseline letter. Keep the input, observation, shared seed, message and the two output words. Then

```math
Q\le \frac{n|\mathcal Z|}{\alpha}P. \qquad (2)
```

Indeed for each full preselection record the selected index and dummy value have joint subprobability at most one before dividing by $`\alpha`$. Their reference probability is $`1/(n|\mathcal Z|)`$. Projecting preserves the bound. Under $P$ the two reconstructed words together still use only decoder information.

2. For the completed baseline,

```math
Q_{X^n Z^n}\le\frac n\alpha P_B^{\otimes n}. \qquad (3)
```

For each anchor index, selection implies its flag. Drop the other flag conditions, marginalize its exceptional letter from the dominating target and insert the true baseline row there. Sum over $n$ choices. This is why the dummy distribution under $Q$ differs from the reference. It preserves the target support even at singular rows.

3. For each position $j$, let $`\nu_j`$ be the **original unnormalized** law of the pair $`(X_j,V_j)`$ on $`H_j`$. Then

```math
\nu_j\le P_C,\qquad
\nu_j\le \alpha Q_{X_j V_j}\le Q_{X_j V_j},\qquad
\sum_v\nu_j(x,v)\ge\beta_n\pi(x). \qquad (4)
```

The second comparison holds because every flag implies the union. The last uses the guarantee for every input word before averaging over the other sites. Thus the averaged exceptional marginal under $Q$ and the true target still dominate a common submeasure with the required statewise masses. Dividing the flag submeasures by $`\alpha`$ could break target domination. Conditioning only on a particular anchor could discard another path entirely. For example, a fair shared bit could choose which of two paths receives its deterministic target, giving the opposite exceptional value to the other. Conditioning on path one succeeding loses all the successful mass for path two.

## Extracting a response map

Set $`\kappa=n^{-1}\log(n|\mathcal Z|/\beta_n)`$, $`s=\sqrt{(\ln2)\kappa/2}`$. Write $`D`$ for the shared seed, $`M`$ for the message and $`J=(D,M)`$. Under $Q$ choose an independent uniform position $I$. Let $q$ denote the law of

```math
X=X_I,\quad Y=Y_I,\quad U=(I,J,X_{\lt I},Y_{\gt I}),\quad W=(Z_I,V_I).
```

For clarity, the random index $I$ is independent of the anchor. By (2) and the [mixed-coordinate calculation](i20-value-union.md#why-simultaneous-service-is-necessary) from `2a42d260a`,

```math
\begin{aligned}
D_{\rm KL}(q\Vert P_{XY}q_{U\mid X}q_{W\mid UY})&\le\kappa,\\[0pt]
I_q(X;U\mid Y)&\le b/n+\kappa.
\end{aligned} \qquad (5)
```

Here are the details. Put $`D_0=D_{\rm KL}(Q_{X^nY^n}\Vert P_{XY}^{\otimes n})`$ and use $`W^n=(Z^n,V^n)`$. Under the reference $P$ the encoder is independent of the observation given the input, and the decoder is independent of the input given $J$ and the observation. By the divergence chain rule,

```math
D_0+I_Q(Y^n;J\mid X^n)+I_Q(X^n;W^n\mid J,Y^n)\le n\kappa.
```

The left side expands to

```math
n\mathbb E_q[-\log P_{XY}(X,Y)]-H_Q(X^n)
+H_Q(X^n\mid J)-H_Q(Y^n\mid J)-H_Q(X^n\mid J,Y^n,W^n).
```

The middle difference telescopes by replacing observations with inputs in order, giving $`n(H_q(X\mid U)-H_q(Y\mid U))`$. Bound the two subtracted entropies above by $`nH_q(X)`$ and $`nH_q(X\mid U,Y,W)`$ by chain rule and dropping conditioning. The resulting lower bound is exactly $n$ times the divergence in (5). For the message bound use

```math
n I_q(X;U\mid Y)
\le nH_q(X\mid Y)-H_Q(X^n\mid J,Y^n)
\le D_0+I_Q(X^n;D\mid Y^n)+b.
```

The first step again drops earlier observations. The second compares the entropy without $J$ to cross entropy against the product input posterior. The first two terms on the right cost at most $`n\kappa`$ by (2) and the reference seed independence.

Replace $q$ by the reference on the left of (5), completing null rows arbitrarily. Pinsker gives TV at most $s$. On the replacement law sample both output functions given $U$ by separately drawing the pair $W$ at each possible observation from $`q_{W\mid UY}`$. Keep just the resulting function pair as auxiliary. Its conditional information cannot increase by data processing. Denote the resulting kernel by $K$. When $`s\le1/2`$ we get the finite bounds

```math
\begin{aligned}
I_\pi(X;F\mid Y)&\le b/n+\kappa+2h_2(s)+2s\log|\mathcal X|,\\[0pt]
\sum_x\pi(x)\mathrm{TV}(B^K_x,B_x)&\le2s,\\[0pt]
\sum_x\pi(x)\left[\beta_n-\sum_v\min(C^K_x(v),C_x(v))\right]_+&\le s.
\end{aligned} \qquad (6)
```

For the first inequality apply continuity to the two conditional entropies of $X$. Splitting the laws into common and residual parts bounds each change by $`h_2(s)+s\log|\mathcal X|`$, independently of the size of $U$. For the second, (3) implies divergence at most $`n\kappa`$ to the product baseline pair law, so the uniform-coordinate pair has divergence at most $`\kappa`$ by subadditivity and convexity. Add its Pinsker error to the replacement error. Finally, the averaged $`\nu_j`$ in (4) is dominated by both $`q_{XV}`$ and $`P_C`$. Upon replacement, intersect this submeasure with the new pair law. The total mass lost across all rows is bounded by the positive part of the old law minus the new law, summed over cells, at most $s$. This proves the rowwise deficit inequality even if some target cells vanish.

As $`\liminf\beta_n\ge\beta\gt0`$, the slack vanishes. Compactness on the fixed pair-map alphabet gives a feasible limiting kernel on every positive-prior row for each fixed prior. At zero-prior states use random constant functions producing the two exact rows at no cost. This proves the converse to (1).

## A common state with incompatible deterministic labels

Let the state be one of three values $`0,1,2`$, the observation constant, and the respective report values $`B=(0,1,1)`$ and $`C=(0,0,1)`$. Set $`r=1-h_2(\max(\beta,1/2))`$. Then

```math
R(\beta)=\log(1+2^r).
```

Give the pair of states $`1,2`$ prior mass $u$ split equally. The baseline costs $`h_2(u)`$. Conditional on that pair, the exception distinguishes a fair bit with accuracy at least $`\beta`$, costing at least $r$ by the binary error entropy bound. The sum $`h_2(u)+ur`$ is achieved at that prior and bounds the cost above for any split, by using a symmetric flip with error $`\min(1-\beta,1/2)`$ on the pair and outputting zero on state zero. Maximizing over $u$ gives the formula. This interpolates between one bit and $`\log 3`$ without an independent product decomposition of the labels.

## Scope and checks

[Wyner and Ziv, 1976, Theorem 1](https://web.mit.edu/6.962/www/www_fall_2001/kusuma/wynerziv.pdf#page=3) price a fixed iid law with expected distortion. [Tyagi and Watanabe, v2, Theorem 4 and Corollary 5](https://arxiv.org/pdf/1805.04625v2#page=11) treat excess distortion by a change of measure. Here the tilted law retains a near-product baseline in normalized divergence and an unscaled exceptional submeasure in every state. A single expected distortion bound would not imply (4). The [fixed-menu lottery](i20-value-union.md) instead permits a whole report channel to be selected across the word. Here one exceptional coordinate is chosen and the rest must be returned as well.

[Python](i20-value-anchor.py) checks 64 combinations of input and decoder couplings at length three, including singular rows, 168 fractional flag probabilities and 118 path instances where retaining just the chosen anchor loses flagged mass. [Lean](i20-value-anchor.lean) verifies the summed baseline domination and the unscaled exceptional mass bound after replacement, using only `propext`, `Classical.choice` and `Quot.sound`. The coding, tilted law, entropy identities, finite information bound and limit are handwritten. No independent verification or priority claim. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-anchor.py
file="$PWD/metrics/information-dec20/i20-value-anchor.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```

A fixed block can be treated as a single enlarged position. Several exceptional positions chosen arbitrarily need control of a joint exceptional marginal, which (4) alone does not give.
