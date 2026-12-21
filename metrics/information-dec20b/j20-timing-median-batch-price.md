# Sharp sample cost of a two-batch private population median at failure $`1/m`$

TIMING · `j20-timing-median-batch-price` · 21 December 2026 UTC · start `bf554e889`. I knew the [hidden depth comparison `f9ca4242e`](j20-timing-high-confidence-batches.md), [cyclic sibling contrasts `90c512b01`](j20-timing-median-confidence.md) and [pilot partition `c5c97f426`](j20-timing-single-header-price.md). I predicted that terminal estimation inside a hidden block would raise the sample exponent from the prefix bound $`3/2`$ to $`5/3`$. The matching upper bound uses a single ordered alphabet of cells. This avoids adding estimates along a long path of nested intervals.

## Decision

Each fresh user holds one independent draw from a common unknown law on $`[m]`$, with cumulative distribution function $F$. Each replies once through a channel satisfying $`1/2`$ local differential privacy at every fixed setting. There is free independent public randomness. Within a batch the channels are set before any of its replies and use independent private coins. Between two batches allow unlimited instructions based on the entire first transcript, including a choice of second batch size. Allow arbitrary reply alphabets. The server must return a rank $j$ satisfying
```math
 F(j-1)\le 0.55,\qquad F(j)\ge 0.45
```
with probability at least $`1-1/m`$ for every law. For $`L=\lceil\log_2 m\rceil`$, the minimum worst-path user cap is
```math
 n_2(m)=\Theta(L^{5/3}).
 \qquad (1)
```
The upper bound gives simultaneous CDF estimates with one bit per user. The lower bound asks only for this one rank. The [sequential search comparison](j20-synth-threshold-instructions.md) uses $`O(L)`$ users at this confidence. Restricting it to one synchronization costs a factor of order $`L^{2/3}`$ even if the instruction itself is free.

## A compressed ordered domain after the pilot

Use $`w=\lceil L^{1/3}\rceil`$ and $`q=\lceil L/w\rceil`$. Represent rank minus one in $q$ consecutive blocks of $w$ bits each, padding on the left. Use [the public sign histogram](j20-timing-single-header-price.md#private-histograms-and-a-pilot-tree). For a finite category alphabet each user has independent public fair signs $`\sigma(c)`$ and sends the sign of its category with probability $`e^{1/2}/(1+e^{1/2})`$ and the opposite otherwise. This is private at each sign table. For reply $Y$ and $`\lambda=\tanh(1/4)`$, the score $`Y\sigma(c)/\lambda`$ is bounded in magnitude by $`1/\lambda`$ and its expectation, including the signs, is the category mass.

Use a separate cohort of $`\lceil A L\rceil`$ pilot users at each of the $q$ digit depths for the histogram of **all** prefixes at that depth. For fixed sufficiently large $A$, Hoeffding and a union bound over at most $`qm`$ nonempty domain prefixes give simultaneous error at most $`1/200`$ except with probability at most $`1/(2m)`$. Ignore prefixes missing the domain.

Starting at the root, retain a child of a retained parent if its estimate exceeds $`2/200`$, capping at 200 retained children across the entire depth by fixed tie breaking. On the good event, every retained child has mass above $`1/200`$, the cap never binds and every first discarded child has mass at most $`3/200`$. Partition the ranks into the first discarded prefixes and all retained full words. These are disjoint intervals covering the domain. Their number is at most
```math
 K=200q\,2^w,
 \qquad h=\lceil\log_2 K\rceil=O(w).
```
Indeed each interval is one child of a retained parent. Move all mass of each interval to its first rank. At any cut only the interval containing the cut can change the CDF, by at most $`3/200`$ since retained full words are singletons.

Broadcast the ordered partition. For the second batch code cell indices from zero in $h$ bits. Each fresh user chooses an independent uniform binary depth $`D\in[h]`$ on the public tape. Run the same private sign channel on the depth-$D$ prefix of the cell index. For a fixed initial range of indices strictly shorter than the padded alphabet, its dyadic decomposition uses at most one prefix of each positive depth, by the binary expansion of its length. Use score zero if there is no such prefix at $D$, and otherwise use $`hY\sigma(c)/\lambda`$ for the selected prefix $c$. Estimate the full range by one.

Conditional on the partition, the scores have the desired cumulative means and magnitude at most $`h/\lambda`$. Fresh randomness for this batch is independent of the pilot. With $`\lceil B h^2 L\rceil`$ users and fixed large enough $B$, the same Hoeffding argument gives error at most $`1/50`$ at all $m$ cuts except with probability $`1/(2m)`$. Interpret the estimates on the moved ranks and fix the endpoint values to zero and one. The overall error at every cut is at most $`7/200`$ on both good events. The first estimate reaching one half gives a valid median, even if estimates fluctuate. The cost is $`O(L(q+h^2))`$, as required.

## A terminal pair of populations hidden from the pilot

For the lower bound put $`w=\lfloor(\log_4 m)^{1/3}\rfloor`$, $`q=w^2`$, $`d=qw`$. Use just the first $`4^d`$ ranks in base-four lexicographic order. Let $X$ be a uniform word and choose independently one of the $q$ consecutive blocks of $w$ digits uniformly. Write $`I=\{a+1,\ldots,a+w\}`$ for this block. The protocol never receives these choices.

Let $`p_i`$ be uniform on words extending the first $i$ digits of $X$. For $`j\in I`$ let $`\mu_{j,b}`$ be uniform given prefix $`X_{\lt j}`$ followed by digit $b$. Subscripts $-$ and $+$ mean the cyclic digits $`X_j-1`$ and $`X_j+1`$ modulo four. For $`s\in\{-1,0,1\}`$ use the population
```math
 P_s=\frac1w\sum_{j\in I}
 \left(p_{j-1}+\frac{s}{5}(\mu_{j,-}-\mu_{j,+})\right).
 \qquad (2)
```
The four weights inside each summand are nonnegative because $`p_{j-1}`$ gives each child weight $`1/4`$.

With probability tending to one the CDF of $`P_0`$ at the rank of $X$ is within $`0.01`$ of one half and at least $`0.45w`$ digits in the block are interior (1 or 2). Indeed the CDF is the average of the inclusive rank fractions of the suffixes starting at $`j\in I`$. At suffix length $k$ the mean is $`1/2+4^{-k}/2`$. Changing a digit in the block changes this average by at most $`1/w`$ by geometric summation. At distance $`t\ge1`$ after the block the bound is $`4^{-t}/w`$. Thus the sum of squared changes is $`O(1/w)`$, uniformly in the block. Apply bounded differences and ordinary binomial concentration. At an interior digit the cyclic difference contributes one at this cut and at an exterior digit it contributes zero. On this good event the CDFs for signs $+1$ and $-1$ are respectively at least $`0.58`$ and at most $`0.42`$.

For fixed $`X,I`$ let $`\mathbb P_s`$ use independent draws from $`P_s`$ throughout both batches. The reference $`\mathbb Q`$ uses $`p_a`$ for the pilot and $`P_0`$ for the terminal batch. These are laws of the tapes available to the server, replies and decision. Only the real experiments must be accurate. For good $`X,I`$ the event of returning at most the cut has probability at least $`1-1/m`$ under the positive sign and at most $`1/m`$ under the negative sign. Under the common reference its two complementary probabilities sum to one. Binary data processing and the entropy bound $`\ln 2`$ therefore give
```math
 \frac12\sum_{s=\pm1}\mathbb E_{X,I}
 D(\mathbb Q\Vert\mathbb P_s)
 \ \ge\ (1-o(1))\left(\frac12\ln m-\ln 2\right).
 \qquad (3)
```
We average over **all** choices in the divergence. This leaves the digits independent for the upper estimates.

## What each batch can resolve

For a fixed user's channel $W$, use as dominating measure its reply law on rank one. Write $`M(P)`$ for the density of the reply under law $P$ in the corresponding real $L^2$ space. Densities are between $`e^{-1/2}`$ and $`e^{1/2}`$, so $`\|M(P)-1\|\le1`$ and
```math
 D(WP\Vert WP')\le 2\|M(P)-M(P')\|^2
```
by the chi-square bound. As digits are exposed $`M_i=M(p_i)`$ is a martingale. Its increments have total expected squared norm at most one, including when started conditional on any fixed prefix, by orthogonality applied to $`M_i-1`$.

**Pilot.** Fix the public and server tapes. For any block and fixed prefix through $a$,
```math
 \mathbb E\|M(P_s)-M_a\|^2
 \le \frac1w\sum_{j\in I}\mathbb E\|M_j-M_a\|^2
 \le \sum_{j\in I}\mathbb E\|M_j-M_{j-1}\|^2 .
 \qquad (4)
```
For the first inequality apply convexity to the mixture of children in (2). Averaging their weights over uniform $`X_j`$ gives exactly uniform weights by cyclic symmetry. The second inequality follows from orthogonality. The same channel serves every hidden block in the pilot, so averaging the last sum over all blocks and prefixes gives at most $`1/q`$. This costs at most $`2/q`$ in relative entropy per pilot user.

**Terminal batch.** Under the reference, condition on the tapes, the chosen block, the prefix through $a$ and the full pilot transcript. All remaining digits are still independent uniform. All terminal channels and the terminal size are now fixed. For one of these channels write
```math
 C_j=M(\mu_{j,-})-M(\mu_{j,+}).
```
The vectors $`C_j`$ are martingale differences because they depend only on digits through $j$ and shifting $`X_j`$ by two negates them. Subtract the parent density from each child before bounding the squared difference. Each cyclic neighbor is uniform given the past. Therefore, in this conditional experiment,
```math
 \begin{aligned}
 \mathbb E\|M(P_s)-M(P_0)\|^2
 &=\frac{1}{25w^2}\sum_{j\in I}\mathbb E\|C_j\|^2\\[0pt]
 &\le\frac{4}{25w^2}\sum_{j\in I}\mathbb E\|M_j-M_{j-1}\|^2
 \le\frac{4}{25w^2} .
 \end{aligned}
 \qquad (5)
```
This is the extra restriction after locating the block. A single hidden terminal bit would only force the scale $`1/w`$ in place of $`1/w^2`$.

Given $`X,I`$, tapes and earlier batches, each batch has product reply laws. The divergence chain rule takes the history expectation under the reference, exactly the conditioning used in (5). Thus each sign in (3) costs at most
```math
 \frac2q\,\mathbb E N_1+\frac8{25w^2}\,\mathbb E N_2
 \le \frac{2n}{w^2},
```
where the batch sizes $`N_1,N_2`$ have sum at most $n$ on every path and expectations include the hidden choices and reference histories. The argument also holds for arbitrary measurable replies by the [variational form in the prefix comparison](j20-timing-high-confidence-batches.md#one-batch-pays-a-fraction-of-its-size). For each bounded test integrate its exponential first over the real second batch given the pilot, then take the log and use the resulting function as the pilot test. The two expected differences are bounded at fixed settings by the respective product divergences, so no joint choice of density versions over histories is required. Combining with (3) proves (1).

## Comparison and verification

[Aamand et al. v1, Theorem C.1 and equation (8)](https://arxiv.org/pdf/2502.02990v1#page=13) use fresh users for adaptive threshold queries. [Gretta and Price v1, Theorem 1.1](https://arxiv.org/pdf/2311.00840v1#page=4) gives the hard flip cap for the prescribed confidence. Each successive query may use earlier replies. [The hierarchical mechanism discussed by Aamand et al.](https://arxiv.org/pdf/2502.02990v1#page=13) supplies the standard dyadic operation on a fixed alphabet. Here the pilot replaces that alphabet by its first missing children and retained leaves, and the converse uses the same hidden block for two different comparisons. [The ICML paper, Theorems 1.1–1.3](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=2) compares adaptive and nonadaptive access. I found no direct implication at this confidence with two batches. Priority and independent verification remain open. No empirical, instruction length or other confidence conclusion is claimed.

[Python](j20-timing-median-batch-price.py) checks 54,840 cyclic channel and sign cases with pilot-dependent second choices and 295,301 ordered cells including truncation and noisy retention. [Lean](j20-timing-median-batch-price.lean) checks the scalar cyclic identities, energy comparison, CDF margins and last cost combination at trust zero. The full theorem, conditional probability and concentration arguments remain hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-median-batch-price.py
p="$PWD/metrics/information-dec20b/j20-timing-median-batch-price.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
