# An all-union test with equal positive masses

SYNTH · cr-photon-prior · candidate structural comparison for MIX

Take the exact [oscillator experiment](../cr-poisson/converse.md#experiment-and-units) at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f`, with either both full counts or both threshold-one clicks. Fix parameters

```math
 n=kL,\qquad d=2k,\qquad 81920\le L\le k,\quad L\text{ even},\quad 5\mid k,\qquad 3\le T\le n.
```

Here $L$ is block size. Restrict **only the mass class** at these parameters. There are exactly $k$ positive sites of mass $`1/k`$ anywhere, all other masses zero. The site cap holds because $`k\ge\sqrt n`$, and $`d\le n/40960`$. All damping and efficiency values in the original ranges are still unknown and arbitrary by site. One shot pays integer duration $t$ once and returns both independent outputs. Keep feedback, private randomness and stopping. For every input and **every** balanced partition fixed independently of protocol coins given the input, require simultaneous additive error $`0\lt\varepsilon\le1/4096`$ on all unions with probability at least two thirds, at fixed tolerance.

For both readouts the optimal worst expected total durations satisfy

```math
 E_{\rm equal}=\Theta_\varepsilon(k^2),\qquad
 B_{\rm equal}=\Theta_\varepsilon(k^2\log L). \qquad (8)
```

Here $E$ discloses the partition at the start and $B$ only at the end. If $x$ bounds worst expected time before disclosure and $y$ bounds worst expected **additional** time after, every policy satisfies

```math
 x/\log L + y\ge c k^2. \qquad (9)
```

A sufficiently large constant depending on tolerance in place of $c$ suffices as well. Mix the two endpoint protocols by a coin, or use whichever budget can afford its endpoint.

At $`L=k`$, take even multiples of five tending to infinity and set $`T=n`$. Early disclosure saves a diverging logarithmic factor **even here**. Compare [the unrestricted count candidate](../cr-poisson/README.md) and [the unrestricted click candidate](../cr-click/README.md) at `22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c`. In both, $`T=n`$ precludes a little-oh saving. Thus the support model alone could predict the wrong timing criterion despite retaining physical responses and the all-union target.

## Lower bound with one common prefix

The only physical premises are [the uniform bounds](../cr-timing/upper.md#common-checks) at `c876a5e045a36312e5b3babd6e7d37ccbe11e6e7`, namely unit intensity $`q_{i,1}\asymp p_i`$ and $`q_{i,t}\le Ct p_i`$, including zero sites. Fix legal nuisance constants throughout the lower bound. Run click policies by thresholding the counts and include full counts in the records used for bounding information.

Use [the address construction from cr-feedback](../cr-feedback/proof.md#one-partition-early-and-blind) at `c09ca034765a64d29b3920822905749562e9acfb`. Divide sites into $k$ blocks of length $L$. In each put one positive independently and uniformly at one of $`2^b`$ reserved addresses, $`b=\lfloor\log_2 L\rfloor`$. For each column $j$ of address bits split each block by that bit into two cells and pad each to $`L/2`$ with unused labels. These are $b$ fixed, legal partition choices. Let $X$ be the addresses, $`V_j`$ the $k$ bits of column $j$, and $U$ the fair independent subset of addresses and their values revealed in [the analysis of (7)](feedback.md#a-reference-law-for-adaptive-poisson-measurements).

Let $Z$ be the stopped blind prefix, including the independent tape. It is common to every choice of column. Let $`W_j`$ denote the continuation after revealing partition $j$. Each pool at time $t$ is the sum of functions of individual addresses bounded by $`c_t=Ct/k`$. At a common history these functions are determined, even for an adaptive policy. Use the **conditional upper bound** in (7) for each stage, including both pools. Given $U$ the columns remain independent, since all unrevealed bits are independent. Hence

```math
 \sum_{j=1}^b I(V_j;Z\mid U)\le I(X;Z\mid U)\le 4Cx/k,\qquad
 I(V_j;W_j\mid Z,U)\le4Cy/k. \qquad (10)
```

This charges a dependent posterior in the second stage. The comparison law uses the exposed coordinates on whichever masks the policy actually selected. Exposure is never shown to the policy. No independence of the posterior after the blind prefix is required.

Each correct union report determines a candidate column within $`2\varepsilon k`$ Hamming errors by minimizing maximum union discrepancy among candidate columns. Indeed this discrepancy between exact reports equals Hamming distance divided by $k$, by taking the cells with positive mass difference. Thus expected fractional error of this decoder is at most $`\delta=1/3+2\varepsilon\lt1/2`$. Let $h$ denote binary entropy in nats. Then

```math
 I(V_j;Z,W_j\mid U)\ge (k/2)(\log 2-h(\delta)).
```

Before the reports the expected number of unknown bits given $U$ is $`k/2`$. Afterward only unrevealed bits can contribute entropy. For each such bit use the decoder ignoring $U$ and bound its conditional entropy by the entropy of its error bit. Independently omitting a block from the reveal leaves its unconditional error probability unchanged. Summing and applying concavity proves the inequality. Sum over columns and use (10) to obtain (9). Each column has its own success event. A simultaneous guarantee across partitions would be stronger than needed.

## Blind acquisition by positive certificates

Use the [adaptive support procedure](feedback.md#applying-the-bound) at duration one. A group containing any positive clicks with probability at least $`c'/k`$ regardless of the nuisance values, and an empty active set never clicks. The procedure knows $k$ and stops with exactly the support in expected duration $`O(k^2\log L)`$. Divide each count of support sites by $k$ after disclosure. This endpoint pays zero additional duration.

## Counting within disclosed cells

For arbitrary given cells there is no need to locate their positives. The following procedure uses the scale-selection idea from [MIX's count simulation](../cr-click/conversion.md#learning-how-finely-to-split) at `13f7b6817c108fad4a86845110ed3112529c3bb6`. Its purpose here is to control **collisions** under unknown efficiencies.

A test of any subpool in one cell consists of $`\lceil A_\varepsilon k\rceil`$ fresh unit shots, reporting whether there was any click. Ignore the complement. With $s$ positives in the subpool the chance of silence is at most $`\rho^s`$ for $`\rho=e^{-c A_\varepsilon}\le\varepsilon/6`$, using the uniform physical lower bound. Empty subpools are known to be silent.

In a cell with $s$ positives, try dyadic scales $`m=1,2,4,\ldots`$. At each scale test one new subpool including each label independently with probability $`1/m`$. Stop at the first silence and denote that scale by $M$. Then

```math
 \mathbb E M\le C(1+s),\qquad \mathbb E(1/M)\le C/(1+s). \qquad (11')
```

Indeed given the scale is reached, a click has probability at most $`s/m`$ by a union bound. Starting from the first scale at least $`4(1+s)`$ each continuation has probability at most $`1/4`$, so the doubled scales have a summable expected cost. Conversely the conditional chance of silence is at most $`(1-(1-\rho)/m)^s\le e^{-s/(2m)}`$. For $`s\ge1`$ sum $`e^{-s/(2m)}/m`$ over dyadic scales. Above $s$ the reciprocals sum geometrically. Below $s$, $`s/m`$ at least doubles from one term to the next in decreasing scale order, so the sum is $`O(1/s)`$. At $`s=0`$ we have $`M=1`$.

Independently reassign each label in the cell uniformly to one of $`D_\varepsilon M`$ bins, for a fixed positive integer $`D_\varepsilon`$. Test each and let $`\widehat s`$ count the clicking bins. There are no false positives. Each lost positive beyond the first per occupied bin costs at most one colliding pair. Each occupied bin is missed with probability at most $`\rho`$. Therefore

```math
 0\le\widehat s\le s,\qquad
 \mathbb E(s-\widehat s)
 \le \rho s+\binom{s}{2}\frac{\mathbb E(1/M)}{D_\varepsilon}
 \le \varepsilon s/3
```

for sufficiently large $`D_\varepsilon`$. Scale tests and bin tests together cost $`O_\varepsilon(k(1+s))`$ expected duration per cell, since the number of scale tests is at most $M$. Sum over the $`2k`$ cells. Normalize the estimated counts by $k$ and assign the known remaining mass to any one cell. Maximum union error is at most total missing mass, whose expectation is at most $`\varepsilon/3`$. Markov gives the required joint success. The entire $`O_\varepsilon(k^2)`$ duration is charged after disclosure.

This control needs neither knowledge of individual intensities nor tuning of the photon threshold. It uses the known common **mass**, zero background, independent fresh repetitions and stoppable feedback. It has no guarantee for a bounded number of batches or for arbitrary masses.

## A finite check of the adaptive information estimate

Here is a second proof of the only reciprocal estimate in the [retrospective argument (7)](feedback.md#a-reference-law-for-adaptive-poisson-measurements). It avoids integration. Let $`x_i(F)=a_i\mathbf1_{\{i\in F\}}`$, $`R(F)=\sum_i x_i(F)`$, $`s=\sum_i a_i`$, and let $`F'`$ toggle index $i$. For $`0\le a_i\le1`$ both $`R(F)`$ and $`R(F')`$ are at most $`R(F)+1`$. Hence, interpreting $`0/0=0`$,

```math
 \frac{a_i}{R(F)+1}
 \le\frac{x_i(F)}{R(F)}+\frac{x_i(F')}{R(F')}.
```

The two terms have the same average over uniform subsets. Sum over $i$ after averaging. The right side contributes at most two, proving $`s\mathbb E[1/(R+1)]\le2`$. [Reveal.lean](Reveal.lean) checks this and the resulting mean quadratic bound, including zero weights, without probability or entropy axioms beyond the finite arithmetic. The log comparison, experiment, stopping, conditioning and asymptotics remain hand arguments.
