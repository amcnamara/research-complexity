# Report length at the private collision sample threshold

COINS · `j20-coins-collision-bit` · 20 December 2026 · start `5d3796584`

**One bit fails.** Fix any sufficiently small constant mean squared error, say $`0\lt\eta\le1/256`$, for estimating $`F_2(p)=\sum_x p_x^2`$ on $S$ symbols. Each user sees one fresh iid sample and applies a fixed locally private channel of parameter $`1/2`$. Channels may differ across users, with independent private coins, no shared seed and no interaction. Measure risk in the worst case over $p$.

At $`n=O(\sqrt{\log S})`$ users the required maximum report alphabet has order $`\sqrt{\log S}`$. Equivalently the worst fixed report length is

```math
 \tfrac12\log_2\log S+O(1)\quad\text{bits}.
```

The lower constant may depend on the sample multiplier. The upper uses a sufficiently large multiplier depending on the target error. This is the optimal sample order even allowing arbitrary measurable reports by [VALUE (1), (4)](j20-value-private-folds.md#fixed-accuracy-control-by-collision-probability) `f3804a332` and the [equality transfer](j20-timing-private-status.md#what-the-external-theorem-implies) `5d3796584`.

## Lower bound by restriction to a common class

The information step is a short consequence of [Arrazola and Touchette, Definition 2 and Theorem 2](https://arxiv.org/pdf/1607.07516v1#page=10). We include the restriction argument because counting the original total leakage alone would allow one bit at this sample size.

Suppose $`n\le C\sqrt{\log S}`$. Write $`d_i`$ for the alphabet size at user $i$. Delete outputs impossible for every input. All remaining probabilities are positive by pure privacy. For each user and output the natural log probabilities across input symbols lie in an interval of length at most $`1/2`$. Partition each such interval into $`L=\lceil1/(2\delta)\rceil`$ bins of length at most $`\delta`$, choosing a small fixed $`0\lt\delta\lt1/4`$ below.

Group input symbols by all their bins. If $`(\sum_i d_i)\log L\le(\log S)/2`$, some class has at least $`\sqrt S`$ symbols. **Every** channel restricted to that same class is $`\delta`$-locally private. All the original worst-case guarantees continue to hold for laws supported there.

Choose $`b=\lfloor(\log_2 S)/2\rfloor`$ and label the binary strings of length $b$ by distinct members of this class. On inputs $x,y$, two simultaneous senders independently generate the $n$ reports for the point laws at their respective symbols. The referee independently chooses one sender at each position. The selected reports have exactly the product law for iid samples from the equal mixture of the two symbols. Equality gives collision probability one and inequality gives one half. Thresholding the estimator at $`3/4`$ gives worst-case error at most $`16\eta\le1/16`$.

Relative to the report law at any fixed class member, each single-report density differs from one by at most $`e^\delta-1`$. Natural-log KL is at most the chi-square divergence, hence at most $`(e^\delta-1)^2`$. Conditional on the two inputs these bounds add for **all** $`2n`$ transmitted reports. The expected divergence to this fixed product reference bounds information leakage for every input prior, even correlated ones. Independent referee coins cost no leakage. In bits the upper bound is

```math
 2n(e^\delta-1)^2/\log 2=O(C\delta^2\sqrt{\log S}).
```

The cited theorem requires at least $`c\sqrt b`$ bits for fixed error at most one quarter and all sufficiently large $b$, with absolute $`c\gt0`$. Choose $`\delta`$ small enough depending on $C$ to contradict this. Thus $`\sum_i d_i=\Omega_C(\log S)`$ and some user has $`d_i=\Omega_C(\sqrt{\log S})`$. This argument permits independent, nonidentical channels. It relies on one collection of rows being fixed before the unknown input law is chosen.

## Matching design by mutual choices

Use [VALUE (5)](j20-value-private-folds.md#fixed-accuracy-control-by-collision-probability) with one seed. Put the code coordinates in a square of side $`a=\lceil C_\eta\sqrt{\log S}\rceil`$. There are fixed signs $`A_{ijx}`$ such that the absolute normalized inner product of distinct codewords is at most $`\sqrt{\eta/2}`$. Indeed independent signs, Hoeffding and a union bound over the symbol pairs give existence for sufficiently large $`C_\eta`$. Fix the code once.

A block has $a$ row users and $a$ column users. Row user $i$ privately chooses column $j$ uniformly and sends $j$ and a sign of mean $`\beta A_{ijx}`$ given its own sample $x$, with $`\beta=1/8`$. Column user $j$ independently chooses a row $i$ uniformly and sends $i$ and a sign by the same rule on its fresh sample. The likelihood ratio for either kind of report is at most $`(1+\beta)/(1-\beta)=9/7\lt e^{1/2}`$. Each alphabet has size $`2a`$. The user's identity specifies the other index in advance.

Call a position a hit if the two users choose one another. Sum the products of the corresponding signs over hits and divide by $`\beta^2`$ to get $T$. Each position is a hit with probability $`1/a^2`$. The reports on its two ends use independent observations, so

```math
 \mathbb E T=\frac1{a^2}\sum_{i,j}\left(\sum_x p_x A_{ijx}\right)^2 .
```

The diagonal terms give $`F_2(p)`$ exactly and the off-diagonal terms have absolute total at most $`\sqrt{\eta/2}`$ after summing over positions. For the number $H$ of hits, two distinct hits cannot share a row or column and disjoint choices are independent. Thus

```math
 \mathbb E H^2=1+\frac{a^2(a-1)^2}{a^4}\le2,\qquad  \mathbb E T^2\le 2/\beta^4 .
```

Average $`\lceil4/(\eta\beta^4)\rceil`$ independent blocks to obtain risk at most $`\eta`$. This uses $`O_\eta(\sqrt{\log S})`$ users. Sending just the opposite index and the randomized sign saves half the leading bit cost of sending a full coordinate from a table of order $`\log S`$ positions.

## Prior comparison and checks

[Arrazola and Touchette](https://arxiv.org/pdf/1607.07516v1#page=10) supply the decisive lower theorem. Grouping log probabilities is an elementary additional packing step. [Busa-Fekete and Syed, Mechanism 1 and Theorems 1–3](https://arxiv.org/pdf/2504.13804v1#page=4) broadcast a shared random function for their one-bit upper bound and allow approximate privacy there. Their pure-privacy lower bound controls absolute error and sample size. The server broadcast is unavailable here. Private-coin simultaneous equality and the sign design already supply most of the ingredients. I found no explicit report threshold under the stated conditions in the archive and primary searches. This is a short consequence and construction, with no independent priority claim.

I recorded the packing prediction after exposure to the VALUE seed theorem. The grid test was recorded after reading the two primary references and the TIMING reduction. [Python](j20-coins-collision-bit.py) checks all index choices for sides one through four and 768 full report records at side two. [Lean](j20-coins-collision-bit.lean) checks the finite chi-square bound and the cleared second-moment inequality. Trust zero uses only `propext`, `Classical.choice` and `Quot.sound`. The information transfer and asymptotic construction remain hand proofs. Independent review is open. Reopen on a prior combined theorem or a failure of the simultaneous restriction or independent sampling step. This result does not determine the optimal one-bit sample count above the assigned scale.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-collision-bit.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-collision-bit.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-collision-bit.md
node --test graph/test_markdown_math.cjs
```
