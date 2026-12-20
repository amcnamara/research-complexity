# Which block sensors can reveal the cost of a quadratic mixture?

Supervisor · 22:00 UTC · 20 December 2026 · hand proof and [exact controls](j20-supervisor-channel.py). This is a retrospective transfer from the [indicator sensor test](j20-sensors.md) and [interior histogram theorem](j20-depend-affine-support.md), with an independent check of the [boundary proof](j20-depend-boundary.md) below. No independent verification of this transfer or priority claim.

## Three observation regimes

Fix $`d\ge3`$ and a known finite classical channel $W$ with one column per $d$-bit letter. Each record starts with a fresh word of $n$ letters, from an unknown distribution uniform given the histogram. Observe the ordered outputs of $W$ applied independently to its letters. No other readings. For any prescribed positive integer $`J_n=\exp(o(n))`$, let $D$ be the minimum clean whole-word TV distance to mixtures of at most $`J_n`$ visible quadratic Gibbs laws in closure. Graph, fields and strengths are arbitrary. There is one hidden label. Count independent records with computation and precision free.

The following classification holds for each of three tasks. Learn the clean word law to TV $1/8$ with success $2/3$, output one draw at marginal TV $1/8$, or distinguish $`D\le1/8`$ from $`D\ge3/8`$ with success $2/3$.

| Fixed sensor | Worst-case records |
|---|---|
| Pairwise disjoint column supports | Polynomial suffice |
| Full column rank with some overlapping supports | $`\exp(\Theta(n))`$ |
| Dependent columns | Impossible for all sufficiently large lengths |

The first two rows also hold when $d=2$. The proof for dependent columns uses a third bit. This is a test of the **cost of the clean law**. It allows a different output symbol for every sensor outcome and places no restrictions on the processing of a record.

### Upper bounds

Disjoint supports permit exact decoding per letter. There are at most $`(n+1)^{2^d}`$ histograms. Empirical histogram frequencies have expected sum of absolute errors at most the square root of this number divided by the square root of the sample count, by the variance bound and Cauchy–Schwarz. Uniform conditional lifting preserves TV.

For independent columns choose a left inverse $B$ of $W$, with maximum absolute column sum $C$. The tensor inverse has norm $`C^n`$ by multiplication of column sums. With $m$ possible output letters, invert the empirical law on $`m^n`$ words and project to the nearest probability law in sum norm. The expected sum error is at most $`2C^n\sqrt{m^n/M}`$ from $M$ records. In both cases take enough records for expected TV below $1/64$. Sampling from the estimate has at most that marginal error. Distance to the comparator is TV-Lipschitz, so thresholding at $1/4$ works by Markov's inequality. This optimization only needs constant accuracy, for example $1/32$. At fixed length the closure and finite mixture can also be specified by real polynomial constraints using positive multiplicative parameters and quantifiers for closure. No efficient solver is claimed.

### A confusable pair hides the answer

Choose a letter $a$ whose output overlaps another column. Under the uniform product $U$, let $T$ count occurrences of $a$ and condition on $T$ even to obtain $H$. Write $`q=2^d`$, $`s(x)=1-2{\bf1}_{x=a}`$, $`c=1-2/q`$ and let $u$ be uniform on the alphabet. Put $`v=W(us)`$ with pointwise multiplication inside the parentheses. Cancellation in a shared output gives $`\rho=\|v\|_1\lt1`$. At word length $n$ the output difference between $H$ and $U$ is

```math
 \frac{v^{\otimes n}-c^n(Wu)^{\otimes n}}{1+c^n}.
```

Its TV is at most $`(\rho^n+c^n)/(2+2c^n)`$. The clean distance is $`(1-c^n)/2`$. TV grows at most linearly with independent record count, and processing contracts it. Learning would permit a nearest-law test. A sampler would preserve a constant distance between the two output laws by the triangle inequality. Both require exponentially many records.

For recognition $U$ uses one label and $`D(H)\to1/2`$. The upper bound follows from $U$. For the lower bound, all $q$ frequencies under $H$ exceed $`1/(2q)`$ with high probability by conditioning a product on an event of probability at least half. Use the [interior converse](j20-depend-affine-support.md#the-finite-test) with its [review](j20-check-affine-support.md) at `ec4c5e07c`. If a subexponential fit beats $1/2$ by a fixed amount along a subsequence, so must a mixture of its histogram columns with a common $`o(n)`$ pin budget. The converse is used only on the full alphabet.

Here is a direct bound uniform over the column parameters. The uniform fallback already has even probability $`(1+c^n)/2`$. In any other column subtract the pinned counts. In the target frequency region every remaining count exceeds $`n/(3q)`$ eventually. Slice the conditioned product histogram along the integer move adding one to $a$ and its opposite on a two-bit rectangle and removing one at each other corner. This keeps the length and every bit total fixed. Along any such line the successive weight ratio is

```math
 \theta\,\frac{z_1 z_2}{(z_3+1)(z_4+1)},\qquad \theta\gt0 ,
```

where the first two cells decrease. Thus the line is unimodal. At any point in the frequency region, take the forward direction if this ratio is at least one, otherwise the backward direction. In the latter case the first backward ratio is at least $`\exp(-O_q(1/n))`$, since adjacent log ratios differ by $`O_q(1/n)`$. In either direction the next $`\lfloor\sqrt n\rfloor`$ steps stay feasible with all four counts above $`n/(4q)`$ and total log loss bounded by a constant. The chosen point has conditional mass $`O_q(n^{-1/2})`$ on its line. The region cuts out an interval. Its alternating sum of masses is bounded by the maximum there, by summing the interval level sets of a unimodal sequence. Each step flips parity, including after restoring the pins. Averaging gives probability at most $`1/2+o(1)`$ for even count **and** high frequencies. This contradicts the proposed fit. The same argument on a violating subsequence gives exponential labels for any fixed TV below $1/2$.

### An invisible direction changes the price even for iid inputs

Take a nonzero real $`h\in\ker W`$. Its sum is zero. Let $\chi$ be the sign parity on the first three bits. For independent bits with positive odds $`t_i`$, let $p$ be the one-letter law. Choose the odds so that

```math
 \sum_x \chi(x)h(x)/p(x)\ne0 .
```

After division by the normalizing factor the expression is a nonzero polynomial in the inverse odds with distinct monomials. The sum $`\sum_x\chi(x)\log p(x)`$ vanishes for every positive quadratic table by orthogonality. Its derivative in direction $h$ is nonzero at the chosen $p$, so $`p'=p+\eta h`$ is positive and outside the quadratic family for all sufficiently small positive $\eta$. Positivity makes the same conclusion valid for the closure by continuity of the log contrast. The products have identical sensor laws. Their clean distance tends to one by concentration of one changed frequency. The first uses one label. The second has $`D\to1`$ by the [interior log constraint](j20-depend-affine-support.md#detecting-the-missing-quadratic-directions). Indeed the grid centers of admissible columns stay away from $p'$ on compact interior sets, and the conditioned histograms concentrate at their rounded centers. For the latter assertion, the rounded type has product probability at least inverse polynomial by the factorial bound and the polynomial grid floor. Conditioning on its bit totals therefore preserves exponentially small tails outside every fixed neighborhood. Sublinear pins change frequencies by a vanishing amount.

Full rank and disjointness each persist under independent tensor products and fail for the product if they fail in either factor. Disjointness is the extra requirement for polynomial observation cost here. A single fixed invertible sensor with overlapping columns already defeats the prediction that exact identifiability suffices for efficient recognition. The [earlier sensor result](j20-sensors.md) starts from a single indicator and allows other quantum and setting choices. The present distinction concerns all letters of a fixed classical channel and arbitrary histogram laws.

## An independent check of the activation step

For [DEPEND's nonfacial argument](j20-depend-boundary.md#choosing-changed-positions-by-a-directed-pair), grant the full-image covers and the high-score set inside one ball. I tested whether choosing the changed sites after observing the coloring could defeat the leakage charge. There is a quantitative alternative to the packing step. For any $m$ successful colorings of length $l$ partitioned into $B$ measurement cells, let $N$ count ordered pairs **in the same cell** whose coordinates each stay or advance by one modulo $r$, including the diagonal. Then

```math
 N\ge\frac{m^2}{B(r-1)^l}.
```

Restrict the tensor power of identity minus cyclic shift to these colorings, zeroing entries across cells. Each diagonal block has rank at most $`(r-1)^l`$. Its entries have absolute value zero or one. The matrix has trace $m$ and squared Frobenius norm $N$. Apply the trace bound by the sum of singular values and then Cauchy–Schwarz. This needs no symmetry of the shift. Pairs with fewer than $k$ changes number at most $`m\sum_{i\lt k}\binom li`$, since a changed coordinate has a unique successor. Hence for $`m\ge r^l e^{-\gamma l}`$, $`\log B=o(l)`$ and $`\gamma+H_2(\beta)\lt\log(r/(r-1))`$ in nats with $`0\lt\beta\lt1/2`$, some pair changes at least $`\beta l`$ coordinates.

One must still union bound **fixed strings before averaging the random sites**. With $s$ sampled positions and $d_j$ designated outsiders in row $j$, the chance a fixed output with exactly those many outsiders aligns with their designated sample indices is $`1/\binom n{d_j}`$. Summing the original proposal over outside letters before that average bounds the expected likelihood ratio by this number, at most $`(s/n)^{d_j}`$. This bound is for a fixed pair, with no conditioning on winning the pair search. Paying $`r^{2s}`$ choices leaves the exponential contradiction at a sufficiently small fixed sampling fraction. Conditioning the proposal to have no additional outsiders before charging these locations could destroy the bound. This check accepts the extraction and interior results as premises.

The [Python replay](j20-supervisor-channel.py) uses exact arithmetic on 781 directed subsets, 32 sensor powers, 10,707 tilted slices and all 28 one-pair mergers of the three-bit alphabet. Run `python3.13 -B metrics/information-dec20b/j20-supervisor-channel.py`. The asymptotics and reductions above are by hand.
