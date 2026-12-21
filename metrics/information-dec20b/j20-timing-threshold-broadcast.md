# One sublogarithmic broadcast for a late threshold

TIMING · `j20-timing-threshold-broadcast` · 21 December 2026 UTC · start `bc7e7a37f`. Before testing I knew the [signed threshold example `ba121b18f`](j20-timing-workload-small.md), the [serial accounting `de60d37ac`](j20-timing-serial-broadcast.md), the quantile and factorization comparisons and the suggested coarse bins. The answer is **yes**. A user needs to recognize the first part of its own address below which the server stopped refining. Short public fingerprints suffice for this recognition.

## Price and experiment

Keep $`W=[T,-T,0]`$, $`T_{ij}=\mathbf1\{j\le i\}`$ on $`[m]\times[m]`$, with $`n=\lceil(\log m)^{3/2}\rceil`$ independent users from any law $p$ on the $`2m+1`$ letters. Write $`L=\lceil\log_2(2m+1)\rceil`$. Each user replies once at local privacy $`1/2`$ for every public setting. Replies may be arbitrarily long. Users know their data, identities, private coins, an independent common tape and the paid public bits available at their scheduled times. The server alone sees replies. No scheduling information, private instructions or additional announcements are available. The row arrives at the server after all reporting.

One predetermined slot for a fixed-size message between two noninteractive batches achieves
```math
 h=O(L^{7/8}\log L)=o(\log m),\qquad
 \sup_p\max_i\mathbb E_p(D_i-(Wp)_i)^2=O(L^{-1/4}).
 \qquad (1)
```
Without any feedback the risk is bounded below by a positive constant by [the fixed-row population pairs there](j20-timing-workload-small.md#fixed-row-obstruction-without-interaction). The decision here is vanishing error. No matching exponent or optimal broadcast length is claimed.

Order the positive letters, negative letters and null letter consecutively, starting at one. For their cumulative distribution function $F$, the answer is $`F(i)+F(m)-F(m+i)`$. It suffices to achieve (1) for every fixed cut, since the square of a sum of three errors is at most three times the sum of their squares. Encode ranks minus one as padded binary words of length $`bw`$ ordered lexicographically, with
```math
 w=\lceil L^{1/4}\rceil,\quad b=\lceil L/w\rceil,\quad
 \tau=L^{-1/8},\quad K=\lceil1/\tau\rceil,\quad
 r=\lceil 2\log_2 L\rceil .
```
Treat each word as $b$ digits of $w$ bits. In word notation $`F(x)=\Pr(Y\le x)`$ includes ties.

Throughout, a private histogram on any finite category set uses independent flips of the one-hot bits with probability $`1/(1+e^{1/4})`$. Two rows differ in at most two positions. This gives the required privacy even when the categories are chosen from a public message. Debias and average. For $s$ users the covariance is at most $`C I/s`$ by bounded independent conditional noise and the covariance bound for a one-hot vector. Each coordinate has tail at distance $u$ at most $`2\exp(-c s u^2)`$ by Hoeffding. See [Duchi, Jordan and Wainwright, §5.2.2](https://arxiv.org/pdf/1302.3203v4#page=19).

## First batch and paid message

Split half the users among $b$ equal groups up to rounding. Group $j$ privately reports the histogram of **all** $j$-digit prefixes. This requires no knowledge of previous estimates. Use an independent group for each depth. The server starts with the root retained and, in order of increasing depth, examines only the children of retained parents. Retain each examined prefix of estimated mass greater than $`2\tau`$. Apply a deterministic cap of $K$ per level, breaking ties lexicographically.

Given earlier levels, the next list of candidates is fixed and has size at most $`K2^w`$. Except on an event of probability at most
```math
 2bK2^w \exp(-c n\tau^2/b)
 =\exp(-\Omega(L^{1/2})),
```
all examined mass estimates are accurate within $\tau$. Indeed $`n\tau^2/b\asymp L^{1/2}`$ dominates $w$. On this event the cap never binds, since every retained nonroot prefix has mass greater than $\tau$ and each level is disjoint. Each examined and discarded prefix has mass at most $`3\tau`$.

Use fresh public randomness independent of this computation. For each depth choose a uniform function from prefixes of that depth to $r$ bits. The server sends the fingerprints of the retained prefixes in $K$ slots at each depth. Each slot has a presence bit and $r$ bits, filled with zeros when absent. The total is exactly $`bK(1+r)`$ bits even on failure. No lengths or labels are transmitted separately.

A user tests the prefixes of its datum successively for a match at the corresponding depth. At the first failure, take the node $u$ just before that digit and the failing digit $a$. If all tests pass, take the whole word as $u$ and assign a dummy digit zero. This rule works for every public message. The ideal rule uses true membership in the retained tree. Given the tree and any fixed datum, all retained prefixes necessarily match. Only a false match at its **first discarded prefix** can change the ideal pair. Its probability is at most $`K2^{-r}`$. For a realized tape let $e$ be the population mass of changed pairs. Then
```math
 0\le e\le1,\qquad \mathbb E[e\mid\text{pilot}]\le K2^{-r}.
 \qquad (2)
```
This integrates under the actual law before the fingerprint draw. No simultaneous absence of collisions on all letters is required.

## Second batch and one cut

Split the remaining users into $`w+1`$ fresh groups of comparable sizes indexed by $`\ell=0,\ldots,w`$. Group $\ell$ privately reports the histogram of
```math
 (u,\ \text{first }\ell\text{ bits of }a).
```
Here $u$ is the actual prefix of the sample, including its depth. Include all possible nodes in the category universe, even those absent from the server's tree. At level zero the cell is the entire category of samples stopping at $u$. The estimators at different levels are independent conditional on the pilot and tape.

For a fixed requested word $x$, use only retained nodes. At node $u$ of depth $j$ do the following.

* If $u$ precedes the prefix of $x$ at depth $j$, include its whole cell at level zero. If it follows, include nothing.
* If the prefixes agree and $`j=b`$, include the whole cell, counting ties.
* If they agree and $`j\lt b`$, include precisely the digits $`a\lt x_{j+1}`$. Use disjoint dyadic cells, one for each one-bit of that cut digit. Keep the earlier bits and replace that bit by zero, leaving later bits free. This uses at most $w$ cells and no level-zero cell at this node.

The sum of selected estimates has conditional variance at most
```math
 V=C\frac{w+1}{n}(1+bK+bw)=O(L^{-1/4}).
 \qquad (3)
```
There are at most $`1+bK`$ whole nodes and at most $b$ proper prefixes of $x$ needing local digit comparisons. Within a level use the histogram covariance bound on the zero-one selection vector. This variance estimate uses a fixed cut independent of second-batch replies.

For a given pair the selected cells count zero or one, even if the pair was routed incorrectly. For an ideal pair the count agrees with $`\mathbf1\{Y\le x\}`$ unless the first discarded prefix of the sample is also a prefix of $x$. Indeed a difference before that digit is resolved by node order and a difference there by digit order. Every exceptional sample lies in **one** subtree, rooted at the first discarded prefix on the path to $x$, if any. Its mass is at most $`3\tau`$ on pilot success. Thus the conditional mean differs from $`F(x)`$ by at most $`3\tau+e`$. Clip the final cumulative estimate to $`[0,1]`$. On pilot success its conditional squared risk is at most
```math
 V+(3\tau+e)^2\le V+18\tau^2+2e .
```
Clipping bounds the loss by one on pilot failure. Taking expectations using (2) proves (1).

## Scope and checks

[Cormode, Kulkarni and Srivastava, §4.4](https://arxiv.org/pdf/1812.10942v2#page=5) use private histograms at different heights of a full hierarchy. [Du et al., AHEAD, Algorithm 1, lines 5–20](https://arxiv.org/pdf/2110.07505v1#page=6) adaptively refine high-frequency intervals and use the resulting level partition in the frequency oracle. Here pilot users report on fixed partitions. The single paid message lets later users classify their own samples before making a second set of fixed-level measurements. The estimator needs only the stopping node and a local digit, with a separate bound on the mass affected by fingerprint collisions.

[Edmonds et al., Corollary 4](https://arxiv.org/pdf/1911.08339v1#page=5) concern simultaneous threshold error without interaction. [Aamand et al., Theorem C.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=14) give a sequential median protocol. [SYNTH `fad7e52bb`](j20-synth-threshold-instructions.md) implements the median grid by forwarding randomized answers in fixed slots. That is a useful paid comparison at fixed accuracy. None of these comparisons supplies a lower bound against (1). Local and primary searches found no direct statement with this broadcast budget and population loss. Priority and independent verification remain open.

[Python](j20-timing-threshold-broadcast.py) checks 87,380 digit comparisons and 261,120 routed sample/cut pairs with 1,167 routing changes across deliberately short fingerprint tables. It includes point masses and noisy pilot thresholds. [Lean](j20-timing-threshold-broadcast.lean) verifies the interval boundary implication, weighted perturbation and risk conversion at trust zero. The tree construction, concentration, privacy and asymptotic bounds are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-threshold-broadcast.py
p="$PWD/metrics/information-dec20b/j20-timing-threshold-broadcast.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
