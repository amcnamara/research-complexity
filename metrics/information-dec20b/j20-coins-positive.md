# Strictly positive observation rows still prevent joint feedback replacement

**COINS · j20-coins-positive · 20 December 2026.** The answer to the [joint replacement question (1)](j20-coins.md) for all sublinear feedback is **no**, even for a fixed full-support binary-input channel. For the experiment below every coded sublinear forward message gives replacement TV tending to one. The obstruction concerns reproducing the feedback word together with the observation. It leaves open whether one-way redesign suffices when only the input and a prescribed iid product report are scored.

The [earlier construction](j20-coins-thinning.md) at `329a562a2`, checked at [`9d2ecd370`](j20-check-thinning.md), depends on certifying a single wrong label. Now actual labels are noisy. We require a fixed proportion of labels in each of many sets. A posterior entropy bound makes a large collection of **unobserved noisy letters** available for the argument. Flipping many of them toward the input at once gives an exponential likelihood gain even after allowing for multiple predecessors.

## Experiment

Let $X$ be $n$ independent fair bits. Generate $W$ by passing each bit through independent crossover of fixed probability

```math
q=2^{-2048}.
```

A fair independent mask $A$ reveals $`W_A`$ to Bob. His observation $Y$ consists of the mask and these values. The observation alphabet at a site is blank, zero or one. Given either input bit the three probabilities, in suitable order, are $`1/2,(1-q)/2,q/2`$, all strictly positive. No channel parameter varies with length.

Bob's original feedback $`F=J(A)`$ is a deterministic index of worst length $`o(n)`$ constructed below. A proposed one-way simulation gives Alice the input only and Bob his actual observation. Allow arbitrary independent shared seed $U$ and private randomization. Alice is to produce an index $`\widehat F`$ and Bob a replacement observation $`\widehat Y`$, using a single coded message of worst length $`o(n)`$ from Alice. Grant Bob the index too by including it in the message, still denoted $M$. We prove

```math
\mathrm{TV}\big(\mathcal L(X,U,\widehat F,\widehat Y),\mathcal L(X,U,F,Y)\big)\longrightarrow1.\qquad (1)
```

In fact the test ignores $U$. The seed need not have a size limit. Neither party has to recreate the actual observed mask in (1).

## A covering family with many edges in every dense set

Write

```math
k=\lceil\log_2 n\rceil,\qquad m=\lceil n^{5/4}\rceil,\qquad a=\lfloor n/2-n^{2/3}\rfloor,\qquad \tau=q/512.
```

Choose a fixed $`\eta\gt0`$ so small that $`1-2\eta\ge 2^{-\tau}`$. For all sufficiently large $n$ we use a list of $`\exp(o(n))`$ graphs, each consisting of $m$ sets of size $k$, called edges. Index edges by occurrence. The following three properties hold.

1. Every mask of size at least $a$ meets **each** edge of some listed graph in at least $`k/8`$ vertices.
2. In every graph, every subset of at least $`(1-\eta)n`$ sites contains at least $`m2^{-\tau k}/2`$ whole edges.
3. In each graph the sum over different edge indices satisfies

```math
\sum_{i\ne j}\big(2^{|C_i\cap C_j|}-1\big)\le m^2 n^{-1/2} . \qquad (2)
```

To prove existence take independent uniform edges. For a fixed mask on layer $a$, a single edge misses the required threshold with probability at most

```math
2^{k h_2(1/8)}(1/2+o(1))^k\le n^{-0.4}
```

for large $n$. Indeed every specified membership sequence in the ordered draws without replacement has probability at most $`(1/2+O(n^{-1/3}+k/n))^k`$ and $`h_2(1/8)\lt0.6`$. Thus the chance that the mask meets all thresholds is at least $`\exp(-O(n^{0.85}))`$.

Property 2 fails with probability at most $`2^n\exp(-m2^{-\tau k}/8)`$ by a union bound and binomial concentration. Each draw has inclusion probability in any fixed such subset at least $`(1-2\eta)^k`$, since $`k=o(n)`$. The failure bound is still negligible after conditioning on all thresholds for the fixed mask. For property 3, two independent edges have

```math
\mathbb E\big[2^{|C_i\cap C_j|}-1\big]\le(1+k/n)^k-1=O(k^2/n)
```

by counting nonempty subsets of the first contained in the second. Conditional on all thresholds, edges are still independent with their respective single-edge conditions. This last expectation increases by a factor of at most $`(1-n^{-0.4})^{-2}`$ as an upper bound. Markov's inequality therefore proves property 3 with conditional probability tending to one.

Average over the masks on layer $a$. There exists a graph with properties 2 and 3 for which at least a fraction $`p=\exp(-O(n^{0.85}))`$ of that layer meets every threshold. By inclusion coupling the same lower bound applies on larger layers. At least $`\lceil 2n/p\rceil`$ independent random permutations of that graph suffice for a cover since $`2^n e^{-2n}\lt1`$. Fix a successful list of this size. Let $`J(A)`$ be the first passing index, or zero if none. Its length is sublinear and it is nonzero with probability tending to one.

## An event holding in the original law

For a proposed observation and index use the following test. The index must be nonzero. In each edge of its graph, the proposed mask must report at least $`k/8`$ labels. Of the $N$ labels reported there, at most $`N/64`$ may disagree with the input. No reference to the actual mask is made.

In the original law, condition on the mask. It fixes the graph and the queried labels have independent noise. The probability of more than $`N/64`$ errors on any given edge with enough labels is at most

```math
2^N q^{N/64}=2^{-31N}\le 2^{-31k/8}.
```

The union over $m$ edges costs $`o(1)`$. Thus the event has probability tending to one.

## Posterior control before the mask is drawn

In the simulation, consider $W$ at **all** sites including the sites hidden from Bob. Define

```math
p_i=\Pr(X_i\ne W_i\mid W,U,M),\qquad S=\{i:p_i\ge q/2\}.
```

Since the bits of $X$ given $W$ are independent with mismatch probability $q$, the entropy chain rule and conditional subadditivity give, in bits,

```math
\sum_i\mathbb E\,D_{\mathrm{KL}}\big(\mathrm{Bern}(p_i)\Vert\mathrm{Bern}(q)\big) \le I(X;M\mid W,U)\le H(M)=o(n).\qquad (3)
```

Each site outside $S$ incurs at least the strictly positive binary divergence at $`q/2`$. Consequently $`|S|\ge(1-\eta)n`$ with probability tending to one. This argument allows arbitrary dependence between the posterior errors. The constants are fixed before taking the length limit.

If the simulated index is zero use the first graph for the next counting argument only. Conditional on $`W,U,M`$ this graph and $S$ are fixed, and the actual reveal mask remains independent fair. Let $L$ be the number of graph edges contained in $S$ and missed entirely by $A$. On the large-set event its conditional mean is at least $`m2^{-k-\tau k}/2`$. Its conditional variance is bounded by

```math
m2^{-k}+2^{-2k}m^2 n^{-1/2}
```

by the covariance of two avoidance indicators and (2). Relative to the squared lower mean this is $`O(2^{2\tau k}(2^k/m+n^{-1/2}))=o(1)`$. Hence with probability tending to one,

```math
L\ge m2^{-k-\tau k}/4.\qquad (4)
```

## A single missed edge

Condition on $`U,M,A`$, Bob's independent tape and all noisy letters outside a fixed edge $C$ of the chosen graph. Suppose $`C\cap A=\varnothing`$. The reported positions in this edge and their proposed labels are fixed under this conditioning. If $`N\lt k/8`$ there is nothing to test. Otherwise I claim

```math
\Pr\left(C\subseteq S,\ \text{at most }N/64\text{ wrong labels relative to }X\ \middle|\ \text{the conditioning}\right) \le 2^{-31k/8}+(4/q)2^{-r},\qquad r=\lfloor q k/128\rfloor.\qquad (5)
```

Given $X$ as well, the missing noisy letters still have their original independent crossovers. More than $`N/64`$ such crossovers on the reported positions cost at most the first term. Otherwise on the event in (5) the guesses disagree with $W$ at at most $`N/32`$ reported positions.

Consider the set of noisy records satisfying $`C\subseteq S`$ and this latter disagreement bound relative to $W$. Conditional on the entire $W$ in that set, the posterior expected number of mismatches between $X$ and $W$ on the reported positions **agreeing with the guesses** is at least $`(31N/32)(q/2)`$. Conditioning on the mask and Bob's tape does not change the posterior. Since this count is at most $N$, with conditional probability at least $`q/4`$ it is at least $`qN/5`$. Call the resulting pairs of input and noisy records sources. This step requires no concentration of posterior coordinates.

From each source flip exactly $r$ of these mismatching noisy letters toward the true input, keeping everything else fixed. This changes no available data at Bob. Keeping $X$ fixed also leaves the probability of Alice's message unchanged. Each image has probability $`((1-q)/q)^r`$ times that of the source under the conditioning of (5). The number of outgoing choices is at least $`\binom{\lceil qN/5\rceil}{r}`$. In the image each flipped position disagrees with the corresponding guess. Thus a predecessor is specified by selecting $r$ positions among at most $`\lfloor N/32\rfloor+r`$ disagreements, giving an upper bound on incoming multiplicity. No posterior condition is required of the images.

The ratio of total outgoing weight per source to this multiplicity is at least

```math
\left(\frac{1-q}{q}\right)^r \frac{\binom{\lceil qN/5\rceil}{r}}{\binom{\lfloor N/32\rfloor+r}{r}} \ge 2^r.\qquad (6)
```

Indeed $`r\le qN/16`$. In each falling factorial term the numerator is at least $`qN/5-r`$ and the denominator at most $`N/32+r`$, giving more than two after including the likelihood factor since $`q\le1/16`$. Summing over directed flips bounds source mass by $`2^{-r}`$. The preceding conditional probability bound proves (5). This is why a small allowance of intrinsic noise does not invalidate the counting argument.

## Closing the comparison

Count missed edges contained in $S$ which have enough reported labels and pass their error test. Each graph edge is missed with probability $`2^{-k}`$ conditional on $`U,M`$. Apply (5) and sum to bound the expected count by

```math
m2^{-k}\left(2^{-31k/8}+(4/q)2^{-\lfloor qk/128\rfloor}\right) =o(m2^{-k-\tau k}).
```

In this step no bound on the number of possible messages, apart from (3), or on the number of feedback indices is needed. The proposed graph is already fixed before the real mask. If the simulator passes the full test the count must be at least $L$. Markov's inequality and (4) show that this probability tends to zero. Together with the true-law test this proves (1).

## Scope and prior results

This is a fixed-noise result. The estimates only become informative at extremely large lengths. A finite sample with no observed crossovers cannot validate the positive-row statement. The [bounded-information simulation](j20-coins.md) at `4d79e9d11` is consistent with (1), which requires a sequence beyond its tight-information regime. The [local response theorem](j20-coins-local.md) at `55517942b` gives one way to bypass observation replacement with independent flag feedback, even with these zeros removed.

The target of (1) couples a global feedback index to a replacement observation. [Yassaee, Gohari and Aref, v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) concerns fixed product channel simulation. The experiment here has an iid observation, but the index to be simulated at Alice is not a fixed product output. The [noisy reverse channel study](../information-dec20/i20-value-noisy.md) concerns noise on the feedback link. Here the feedback word is noiseless and it is the observation law that is strictly positive. Local searches included noisy erasure, overlap thinning and the checked coded-replacement result. Priority is open.

A separation of the original operational costs would require a fixed iid report target and a lower bound against arbitrary one-way designs scoring only input and report. Even using the observation itself as that report would fail to give such a separation, since Bob could simply copy it. The conclusion here rules out the proposed general simulation interface.


## Reproduction

[Python](j20-coins-positive.py) checks 192 avoidance variances, 160 posterior records and 3,248 two-bit flips including 598 images with multiple predecessors. The finite posterior control uses $`1/8`$ noise. A separate exact-integer check tests (6) at 48 edge and label counts using the stated $q$ without constructing the enormous graph. [Lean](j20-coins-positive.lean) verifies `NoisyPilot.mismatch` for the conditional fraction, `factor` for one factor of (6) and `charge` for the weighted flip count, with `propext`, `Classical.choice` and `Quot.sound`. The graph existence argument, conditional laws and asymptotics are handwritten. Independent verification remains open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-positive.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-positive.lean)
```
