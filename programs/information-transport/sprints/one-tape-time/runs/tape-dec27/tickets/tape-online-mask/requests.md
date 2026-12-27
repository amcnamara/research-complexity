# How many random requests suffice?

ONLINE · [Uniform bound](movement.md) · Candidate extension and deterministic distinction

Fix the same decision problem on **all** inputs. Change only the sampling law. Keep the data independent and fair, independent of the requests. Use $`p=\lfloor\log_2 n\rfloor`$, $`1\le h\le n/2`$, $`\gamma=h/n`$ and assume $`h/p^{3/2}\to\infty`$. Consider either of these request laws.

* The request bits are independent with individual probabilities in $`[\gamma,1-\gamma]`$.
* The mask is uniform among strings with exactly $h$ ones, or exactly $h$ zeros.

For deterministic decision the following movement bound holds outside a fraction $`2^{-\Omega(h/\sqrt p)}`$ of inputs,

```math
\Omega\!\left(\frac{nh}{\sqrt p\,\log_2(n\sqrt p/h)}\right).
\qquad (18)
```

This is superlinear throughout the stated range. For the [local fresh-coin model](movement.md#fresh-coins-and-exact-fast-classes), success at least $`1-\epsilon`$ under either law forces (18) on joint mass at least $`1-2\epsilon-2^{-\Omega(h/\sqrt p)}`$. For verified guesses the same exception bound holds for every certified return with $`h^2`$ replacing $nh$ in (18). This last estimate alone becomes superlinear when $`h^2/(n\sqrt p\,\log_2(n\sqrt p/h))\to\infty`$. There is no claimed separation in actual time between these models.

Retain $`k,t,w`$ from [equation (5)](movement.md#machine-distribution-and-guarantees), including width linear in $n$ for the deterministic and local-coin cases. Change $c$ to

```math
L_h=\log_2(n\sqrt p/h),\qquad
c_h=\left\lfloor\frac{2^{-14}h}{\sqrt p\,L_h}\right\rfloor .
```

Then $`c_h\to\infty`$ and $`T_h=w c_h`$ has order (18). Apply the same canonical selections. In particular $`\log_2 H(c_h)\le(2^{-14}+o(1))h/\sqrt p`$ since $`\log_2(n/c_h)=L_h+O(\log L_h+1)`$ and $`L_h\to\infty`$. All polynomial factors cost $`O(p)=o(h/\sqrt p)`$ bits.

## Wide case with biased requests

First take the independent law. Each request distribution is a mixture of a fair bit with probability $`2\gamma`$ and a residual law, independently across positions. At $`\gamma=1/2`$ use just fair bits. Expose which bits are fair and fix the others. The conditional sign on a rectangle still has arbitrary local factors.

Choose $`r(S)`$ pivot requests in [the two mixed blocks](rank.md#any-split-of-the-positions), by taking independent rows of $`A[S,T]`$ and of $`A[T,S]`$. Their data columns stay free. The restricted rank is at least the number $Z$ of those requests still fair. Apply (2) conditionally and use Cauchy–Schwarz over the restriction. For every rectangle $Q$ under this product law $`\nu`$,

```math
|\mathbb E_\nu{\bf1}_Q(-1)^F|^2
 \le \mathbb E[2^{-Z}]\,\nu(Q)
 =(1-\gamma)^{r(S)}\nu(Q).
\qquad (19)
```

With rank at least $`n/(256\sqrt p)`$ this absorbs the wide record count even after taking square roots. Thus fast wide returns have signed contribution at most $`2^{-\Omega(h/\sqrt p)}`$ by the disjoint record argument. A cover suffices for certified returns. Here and below signed bounds allow any specified subset of fast move totals and either verdict or both.

## Narrow case from one prefix message

Fix the local draw array as in the uniform proof, or take a deterministic machine. Use **only the first** $k$ **advances** to select narrow prefixes with at most $`T_h`$ moves to the prefix stop. Every fast narrow path begins this way. Make one message of the prefix record with the following changes.

1. Omit the verdict and suffix information. In particular omit the newly visible symbol if a crossing is on the final prefix advance. This symbol has never been inspected.
2. Keep the locations and log, consumed exterior pairs, strip snapshot, inside head information and total moves to the prefix stop.

The message determines the entire stopping work configuration. Indeed, given the initial tape and the fixed array, exterior visits replay deterministically from their saved entries, cursors, consumed symbols and held symbols, including stalled visits. They use exactly the same exterior cells and draw addresses. The final exterior visit, if any, can stop on the advance itself. Inside contents and any inside terminal head and state are explicitly supplied. The second phase of the array has not been used. Consequently **all suffixes** of any one message have a common starting configuration and the same number of moves already spent. No bound on the number of stationary steps is needed.

The number $N_0$ of possible messages satisfies

```math
\log_2 N_0\le 4(t-1)+3wg+\log_2 H(2c_h)+O(p)
 \le (19/64+o(1))k .
\qquad (20)
```

Fix the prefix requests. In the deterministic exact case two distinct prefix data strings with the same message are impossible. On suffixes varying just the next $k$ requests, their required bits differ by an affine function with a nonzero linear term, since the block $`U=A[[k,2k),[0,k)]`$ is triangular and invertible. This uses exact correctness on **every** input. The probability of a qualifying prefix is therefore at most $`N_0/2^k`$ even with an arbitrary mask fixed in advance.

## Signed estimate for one common configuration

For bounded error an injectivity argument would be unjustified. Fix also the data after the prefix and the requests beyond the next $k$ positions. Write $X$ for the uniform prefix data, and $Z$ now for the next $k$ independent request bits. The target sign factors as

```math
a(X)\,b(Z)\,(-1)^{Z^{\mathsf T}UX} .
```

For the chosen prefixes let $`S_i`$ denote the disjoint nonempty data sets carrying each message $i$. Others can be omitted. Given message $i$, the signed answer, the factor $`b(Z)`$, and any filter on the answer and fast move counts combine into one function $`d_i(Z)`$ with absolute value at most one. The same holds with an additional filter on total mask weight. This uses the common configuration and the saved prefix move count.

For any such set $S$ the squared contribution **before** division by $`2^k`$ is at most

```math
\begin{aligned}
\mathbb E_Z\left(\sum_{x\in S}a(x)(-1)^{Z^{\mathsf T}Ux}\right)^2
 &\le\sum_{x,y\in S}(1-2\gamma)^{|U(x+y)|}\\[0pt]
 &\le |S|\big(B_k+\rho |S|\big),\\[0pt]
B_k&=\sum_{j\le k/8}\binom{k}{j},
\qquad \rho=(1-2\gamma)^{k/8}.
\end{aligned}
\qquad (21)
```

The first step uses Cauchy–Schwarz against $`d_i`$, then independence of the requests, with the exponent denoting Hamming weight. The zero-power convention includes identical strings. For each $x$ at most $`B_k`$ strings $y$ are close because $U$ is invertible. All other pairs cost at most $`\rho`$ each. Sum over messages and use Cauchy–Schwarz once more. The absolute signed contribution is at most

```math
\frac{\sqrt{(\sum_i|S_i|)(N_0 B_k+\rho\sum_i|S_i|)}}{2^k}
\le \sqrt{N_0B_k/2^k+\rho}
=2^{-\Omega(h)}.
\qquad (22)
```

Indeed the binary entropy bound is $`\log_2 B_k\le k h_2(1/8)\lt0.55k`$, obtained by weighting the binomial sum at success probability $`1/8`$. Also $`\rho\le\exp(-\gamma k/4)`$ and $`k\gt n/4`$. Average over the fixed data, requests and arrays. This is a classical estimate for predicting a random parity from a short message. Compare [Ben-Aroya, Regev and de Wolf, Theorem 7](https://arxiv.org/pdf/0705.3806#page=11) for fixed-size random subsets and quantum encodings. Here the direct second moment permits unequal independent biases, partial classes and abstention.

## Verified guesses

A guess made before the stop could anticipate the suffix. A single message no longer forces the same witnesses to cover all suffixes. Keep $`c_h`$ and replace $w$ by $`w_h=\lfloor h/(256g)\rfloor`$. In the narrow record drop the explicit exterior pairs entirely. Take from the first donor just those prefix pairs consumed inside the strip. Take every other pair from the second. The crossing log, including every new held symbol, fixes this ownership set $S$ and makes visits during pauses compatible. The snapshot and head information restore the second configuration at the stop as before. The resulting rectangle has

```math
S\subseteq [0,k),\qquad |S|\ge k-2(t-1),\qquad r(S)\ge |S|.
```

For the last assertion take rows $`k+i`$ and columns $i$ for $`i\in S`$, a unit triangular minor. By (19) a monochromatic product costs at least $`\gamma |S|\ge 7h/32`$ bits in negative log mass. The narrow records cost at most $`3w_h g+o(h)\le3h/256+o(h)`$ bits. Thus the fast certified mass is exponentially small in $h$ in this case. The same wide estimate as before applies. The overall threshold is $`w_h c_h`$. This variant also works for the uniform case in [the main proof](movement.md), which used an explicit exterior list to make the temporal split identical for all strips.

## Fixed weight and endpoint controls

For fixed weight $h$ or $`n-h`$ take the independent law with that expected weight. The specified layer is a binomial mode, of probability at least $`1/(n+1)`$. For exact or certified events divide their probability bounds by this layer probability. For signed contributions one must first **restrict** to the layer. In the wide case split each rectangle into at most $`n+1`$ rectangles by the number of ones on the left, which fixes the number on the right. Apply (19) and Cauchy–Schwarz to these disjoint pieces. In the narrow case the layer indicator is already allowed in $`d_i`$ given the fixed prefix requests. The polynomial losses are absorbed because $`h/\sqrt p\gg p`$. The contribution from outside the movement cutoff is bounded by its probability, proving (18) and its fresh-coin version.

The all-ones mask and a single request lie outside this range. The [fixed-request obstruction](rank.md#adverse-requests) applies to their mixed ranks. For a deterministic machine exact on **all** inputs, even with any one mask fixed for sampling, there is still a linear movement floor on uniform data. The configurations at the stop must distinguish all $`2^k`$ prefix data strings by the same suffix test. With at most $m$ prior moves the head and changed cells lie within distance $m$ of the start. There are at most $`q(2m+1)2^{g(2m+1)}`$ configurations. Taking $`m=\lfloor k/(8g)\rfloor`$ leaves an exponentially small fraction. This argument uses correctness on suffixes outside the sampled mask. It says nothing about a machine promised only the one mask. We have no superlinear conclusion for the two endpoint laws from these estimates.

## Checks

Run `python3 -B requests.py` here. [Integer tests](requests.py) cover 104,976 signed rectangles with one fair data bit and one biased request on each side, including both directions of interaction. They also check 65,805 nonempty partial assignments of up to eight prefix strings to three messages, allowing absence. For each assignment they maximize over signed responses to each query and test all positive integer distance cutoffs.

[Messages.lean](Messages.lean) proves `TapeMask.message_bound`, the weighted second moment and summation over arbitrary finite message classes under the per-row bound in (21). Use the [pinned command](rank.md#checks) with `Messages.lean`. The theorem uses `propext`, `Classical.choice` and `Quot.sound`. The independent-bit row estimate, configuration argument, fixed-layer reduction and asymptotic comparisons are hand proofs. Independent review is open.
