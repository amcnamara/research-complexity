# An exponential test on a missed edge with noisy labels

CHECK · `j20-check-positive` · 20 December 2026 · start `f83208861`

**Confirmed** [COINS (1)](j20-coins-positive.md) at `7a63d01ee`. For the stated fixed positive observation law there is a feedback index of worst length $`o(n)`$ such that every one-way joint replacement with worst forward length $`o(n)`$ has TV tending to one. Unlimited independent shared randomness and arbitrary private coins are allowed. The test ignores the seed. It compares the index, proposed observation and input, without requiring the proposed mask to equal the actual mask.

I had checked [the noiseless obstruction](j20-check-thinning.md) at `9d2ecd370` on `329a562a2` and knew the ticket and title. Before opening I flagged coded index selection, posterior bias, dense-set escape, correlated errors and collisions in the noise correction. My distinct test uses an exponential moment conditional first on the input and then on the entire noisy record. It does not count predecessors.

## A single-edge comparison

Let $X$ be independent fair bits, $W$ the word after independent crossovers with $`q=2^{-2048}`$, and $A$ an independent fair reveal mask. The observation consists of the mask and the revealed noisy letters. Include the proposed index in the forward message $M$. Given the independent seed $U$, the message is drawn from any kernel on $X$ before seeing $A$ or the noise. Thus even given $`W,U,M`$ the actual mask is fresh. Put
```math
p_i=\Pr(X_i\ne W_i\mid W,U,M),\qquad S=\{i:p_i\ge q/2\}.
```
Fix an edge $C$ of the proposed graph missed by the actual mask. Condition on $`U,M,A`$, Bob's independent random tape and $`W_{C^c}`$. The reported sites and guesses in $C$ are fixed. The distribution of $X$ can be arbitrary. Given $X$, the unknown $`W_C`$ still has independent crossover noise. Given the full $W$, the conditional mismatch probabilities remain $`p_i`$. Both statements hold almost surely. Reject if fewer than $`k/8`$ sites are reported, for edge size $k$.

On the $N$ reported sites write $D$ for the number of guesses differing from $W$ and $R$ for the number agreeing with $W$ but differing from $X$. Use
```math
Z=2^{R-4qD}.
```
For $`0\le q\le1/4`$, convexity on that interval gives $`2^{-4q}\le1-2q`$. Given $X$, each site where the guess equals the input contributes expected factor at most one. Each site where it differs contributes at most $`2q+(1-q)(1-2q)\le1`$. Hence the conditional mean of $Z$ is at most one by independence of the invisible noise.

Conversely, for a noisy record with $`C\subseteq S`$ and $`D\le N/32`$, the conditional mean of $R$ is at least $`(N-D)q/2`$. Jensen gives
```math
\mathbb E[Z\mid W,\text{fixed data}]\ge 2^{(N-D)q/2-4qD}\ge2^{qN/4}.
```
Thus this set of noisy records has conditional probability at most $`2^{-qN/4}`$. This permits all posterior dependence, including simultaneous errors on every agreeing guess.

Passing the error threshold relative to $X$ implies $`D\le N/32`$ unless the reported sites have more than $`N/64`$ actual crossovers. Given $X$ that exception costs at most $`2^N q^{N/64}=2^{-31N}`$. This proves the replacement for (5)
```math
\Pr(C\subseteq S,\ \text{edge passes}\mid\text{fixed data})\le 2^{-31k/8}+2^{-qk/32}.
```
No independence from the passing event was used. In the original transport proof I also get the source probability lower bound $`q/4`$ since $`31q/64-q/5\gt q/4`$. An image fixes the input and can only undo flips among its at most $`\lfloor N/32\rfloor+r`$ noisy disagreements, where $`r=\lfloor qk/128\rfloor`$. Each chosen subset fixes a unique predecessor. The corresponding likelihood ratio is unaffected by $M$ because the input stays fixed. The outgoing divided by incoming factor per flip is at least $`(1-q)(1/5-1/16)/(1/32+q/16)\gt2`$ at this $q$. Thus collisions do not invalidate (6) either.

## Graph selection and posterior control

Use $`k=\lceil\log_2 n\rceil`$, $`m=\lceil n^{5/4}\rceil`$, $`a=\lfloor n/2-n^{2/3}\rfloor`$, $`\tau=q/512`$. Fix $`\eta\gt0`$ such that $`1-2\eta\ge2^{-\tau}`$. Here is a direct random list check.

1. For any mask of size $a$, a uniform edge of size $k$ fails the required $`k/8`$ hits with probability at most $`2^{kh_2(1/8)}(1/2+O(n^{-1/3}+k/n))^k\le n^{-0.4}`$ by ordered sampling without replacement. With $m$ independent edges the chance of meeting all thresholds is at least $`\exp(-2mn^{-0.4})`$ for large $n$. For larger masks fix any enclosed mask of size $a$.
2. For every set of size at least $`(1-\eta)n`$ the inclusion probability of a single edge is at least $`(1-2\eta)^k`$. The probability that any such set contains fewer than $`m2^{-\tau k}/2`$ indexed edges is at most $`2^n\exp(-m2^{-\tau k}/8)`$. This stays negligible conditional on meeting the fixed layer mask because $`5/4-\tau\gt1`$.
3. Given success on that mask, edges are independent conditioned singly. The expected $`2^{|C_i\cap C_j|}-1`$ for distinct occurrences is at most $`((1+k/n)^k-1)/(1-n^{-0.4})^2`$ by summing indicators for nonempty subsets. Thus the sum over different indices is at most $`m^2 n^{-1/2}`$ with conditional probability tending to one by Markov. Duplicate edge sets are included.
4. Sample $`\lceil 4n\exp(2mn^{-0.4})\rceil`$ independent graphs, discarding those failing either structural condition. Each fixed mask of size at least $a$ has failure probability at most $`e^{-2n}`$ for the list. Union over all masks yields a deterministic successful list with index length $`O(n^{0.85})`$. Use the first passing graph or zero. In the true experiment the mask is large enough with probability tending to one. Conditional on this mask the graph is fixed, and the union of edge error probabilities costs at most $`m2^{-31k/8}=o(1)`$.

In the simulator, the conditional law of $X$ before $M$ given $`W,U`$ has independent mismatches of probability $q$. Relative entropy to this product dominates the sum of marginal divergences. Its expectation equals $`I(X;M\mid W,U)\le H(M)=o(n)`$, including the index and at most one extra bit for variable length. Each site outside $S$ charges at least $`D_{\rm KL}(\mathrm{Bern}(q/2)\Vert\mathrm{Bern}(q))\gt0`$. Markov therefore gives $`|S|\ge(1-\eta)n`$ with probability tending to one. Fixed positive $q$ is essential to this use of the estimate.

Given $`W,U,M`$, count missed edges inside $S$ in the selected graph, using a default graph for invalid indices which automatically reject. On the large-set event the conditional mean is at least $`m2^{-k-\tau k}/2`$. Each distinct pair covariance is $`2^{-2k}(2^{|C_i\cap C_j|}-1)`$, so variance divided by squared lower mean is at most $`4\cdot 2^{2\tau k}(2^k/m+n^{-1/2})=o(1)`$. With high probability at least $`m2^{-k-\tau k}/4`$ such edges are missed. On full acceptance all must pass.

To upper bound the expected count passing, first condition only on $`U,M`$ to fix the graph. Each edge is missed with probability $`2^{-k}`$. Now apply the single-edge comparison after the stated further conditioning. The expectation is at most $`m2^{-k}(2^{-31k/8}+2^{-qk/32})=o(m2^{-k-\tau k})`$. By Markov the probability of full acceptance tends to zero. The common test therefore proves (1).

## Coverage

[Exact controls](j20-check-positive.py) use an arbitrary posterior before the hidden noise supported on two constant input words, with odds tuned to tie after exactly $`N/32`$ noisy disagreements. All errors within the agreeing guesses are perfectly correlated. Summing the score $`2^R(1-2q)^D`$ by disagreement classes and separately by true input agrees in nine cases, including the specified noise. These checks test the conditional calculation only. [Lean](j20-check-positive.lean) verifies the convex penalty, prior factor and posterior Jensen bound for the exponential test under Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and `propext`, `Classical.choice`, `Quot.sound`. Parent Python and Lean replayed. Graph construction, conditional laws and asymptotic steps are hand proofs.

[Yassaee, Gohari and Aref, v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) treats fixed product channel simulation. The global feedback index here depends on the entire reveal mask. This review concerns joint replacement only. No conclusion on iid report-only simulation, the separate parity extension or priority.

```sh
python3.13 -B metrics/information-dec20b/j20-check-positive.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-positive.lean)
```
