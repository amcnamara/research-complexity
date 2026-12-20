# One classical generator for every prescribed order of paired groups

MIX · `j20-mix-consistent` · start `6b15f2dd6` · 20 December 2026. Handwritten theorem with partial formal and exact finite checks. Independent review and priority open.

## Result

Take the uniform law $U$ on $m$ pairs of groups of $r$ signs. Let $`A_i,B_i`$ be the group sums. The law to generate is

```math
 T=\sum_{i=1}^m A_iB_i,\qquad S=r\sqrt m,\qquad P=U(\cdot\mid |T|\le w),\qquad s=\min(\sqrt r,S/w).
```

Assume $`m,r\to\infty`$, $`1\le w=o(S)`$ and fixed $`0\lt\epsilon\lt1`$. Give the entire order of the $2m$ groups before generation starts. An unfinished pair has exactly one group already emitted. Scan the order and let $K$ be the maximum number of unfinished pairs. Assume $`K\ge c m`$ for some constant $`c\gt0`$.

At each step one classical state and fresh private coins determine the next **whole group** and next state jointly. There is no other persistent store or access to earlier outputs. Transition tables may depend on time, horizon, order and target. Their description and the work within a step are separate costs. Even a persistent position counter is included below. Let $`W_\epsilon`$ be the least peak number of states for a single generator achieving whole-word TV at most $`\epsilon`$. No prefix law is prescribed.

```math
 \log W_\epsilon=(1+o(1))K\log s .\qquad (1)
```

In fact the approximating joint law in the construction is the same up to permutation for **all** the orders. The tables can differ. An order chosen adaptively during emission would be another problem.

### What was predicted

The [one-cut proof](j20-mix-memory.md) at `6b15f2dd6` already gave the lower test and a local encoder. The first checkpoint predicted (1) from that exposure, with a candidate construction using rounded group sums, rounded updates to a scalar score and final conditioning. Failure could arise from moving prefix marginals, accumulated errors or a hidden $`\log r`$ cost at large widths. The modification here is to put both ends of each pair on one grid, so no score update needs rounding. We keep a single budget for all squared grid indices. This makes the acceptance rule independent of order.

The [shared decoder comparison](j20-check-transfer.md) at `c11ce81ac` supplies no consistency of separately chosen decoders. At the cut attaining $K$, however, the two parts of any realized generator are independent given its state. Thus its joint law is a mixture of at most $`W_\epsilon`$ products there. The [overlap converse](j20-mix-memory.md#lower-bound-with-unrestricted-suffix-decoders) in `6b15f2dd6` explicitly allows the fit to move the prefix marginal. This proves the lower bound of (1) without a marginal repair. The converse is handwritten and uses [the checked slab estimate](j20-check-resolution.md) at `6668d3182`.

## A single terminal test

Work first with a trial process. Write $`p=U(|T|\le w)`$. The fair estimates of [the independent resolution check](j20-check-resolution.md#two-choices-of-reference) suffice. For $`w\le\sqrt{mr}`$ we have $`p\ge c_0/(r^2\sqrt m)`$. For $`w\gt\sqrt{mr}`$, $`p\asymp1/s`$, and every interval of length $`\ell`$ costs at most $`C\ell/S+o(1/\sqrt r)`$ under the score law. This uniform interval estimate follows by subtracting two conditional normal CDF approximations in [the construction check](j20-check-resolution.md#construction-and-order-of-limits), using the bounded mean reciprocal norm and the negligible zero vector. In either case $`\log(1/p)=o(m\log s)`$.

Call a word good when

```math
 \sum_i (A_i^2+B_i^2)\le C_0 mr\log s.
```

For each group the fair exponential moment of its squared sum divided by $4r$ is at most $`\sqrt2`$, by integration against a standard normal and the sign moment bound. Thus failure costs $`\exp(-\Omega(m\log s))=o(p)`$ for large fixed $`C_0`$.

Emit the trial groups as fair signs. For $`w\le\sqrt{mr}`$ use grid step $`h=1`$ and keep every group sum exact. Otherwise fix a small constant $`\delta\gt0`$ and choose a power of two $h$ satisfying

```math
 \frac{\delta\sqrt r}{2s\sqrt{\log s}}\lt h\le \frac{\delta\sqrt r}{s\sqrt{\log s}} .
```

Conditional on the word round each group sum independently to a neighboring multiple of $h$, choosing the two neighbors with probabilities giving the original mean. This is done once per group. Write the resulting values as $`h u_i,h v_i`$ with integer indices $`u_i,v_i`$. Use the integer budget and final event

```math
 L=\lceil C_\delta m s^2(\log s)^2\rceil,\qquad F=\left\{\sum_i (u_i^2+v_i^2)\le L,\quad \left|h^2\sum_i u_i v_i\right|\le w\right\}.
```

Choose $`C_\delta`$ large enough that every rounding of a good word stays in budget. Indeed the sum of squared indices is at most $`2 C_0 mr\log s/h^2+4m`$ there, and $`s^2=r`$ in the exact regime.

In that exact regime the probability of changing the target event is at most $`o(p)`$. In the other regime write $`V_i,W_i`$ for the conditional rounding variances of the two sums in pair $i$. Each is at most $`h^2`$. The rounded score $`\widehat T=h^2\sum_i u_i v_i`$ has conditional mean $T$ and on every good word has conditional variance

```math
 \sum_i(A_i^2 W_i+B_i^2 V_i+V_iW_i) \le C_0 h^2 mr\log s +m h^4\le C\delta^2 w^2 .
```

The equality uses independence conditional on the full word. This is the only accumulation of rounding error. For $`d=\big||T|-w\big|`$ and $`j\ge0`$, the membership error on good words at $`2^j\delta w\lt d\le2^{j+1}\delta w`$ is at most $`C4^{-j}`$ by Chebyshev. Charge probability one at $`d\le\delta w`$. The uniform interval bound gives shell masses at most $`C2^j\delta w/S+o(1/\sqrt r)`$ and the corresponding estimate with $`j=0`$ for the central strip. The weighted series converges. Since $`1/\sqrt r\le1/s`$ and the bad words cost $`o(p)`$, we obtain in both regimes

```math
 \Pr\big(F\mathbin{\triangle}\{|T|\le w\}\big)\le C\delta p+o(p).
```

On the space including the rounding coins, TV between the two conditional laws is bounded by the symmetric difference probability divided by $p$, by direct overlap. Projecting to signs can only decrease TV. For $`\delta`$ sufficiently small the law conditioned on $F$ therefore exists and meets the required whole-word accuracy. No error budget was divided among the $2m$ steps.

## One state update and its deployment

The trial state at step $t$ stores the position, the vector of unfinished indices, the cumulative sum of all squared indices so far and the signed sum of index products for completed pairs. The set of unfinished pairs is determined by time and the specified order, so no persistent list of their names is needed. On opening a pair append its index in the prescribed slot. On closing a pair add the product to the score and release the slot. Increase the square budget used at both kinds of step. Discard transitions exceeding $L$. The score magnitude stays at most $`L/2`$ since $`2|u v|\le u^2+v^2`$. The final test depends only on the terminal state.

At each position pad the unfinished vector with zeros to dimension $K$. Its norm is at most $`\sqrt L`$. Disjoint unit cubes around the integer vectors lie in a ball of radius $`\sqrt L+\sqrt K/2`$. Comparing volumes gives at most $`[C(1+\sqrt{L/K})]^K`$ vectors. Including the two integer counters and even disjoint states for different positions gives at most

```math
 (2m+1)(L+1)^2 [C(1+\sqrt{L/K})]^K \le (2m+1)(L+1)^2(C_{c,\delta}s\log s)^K
```

states. The logarithm is at most $`(1+o(1))K\log s`$ since $`\log(mL)=o(K\log s)`$.

To emit from the first group onward without rejection use probability weight pushing, [Mohri, Weighted Automata Algorithms, Section 6.3, (35)–(40) and Proposition 7](https://www.cs.brandeis.edu/~cs136a/CS136a_docs/Mohri_WeightedAutomataAlgorithms_Handbook.pdf#page=29). The finite calculation also handles zeros. Give each trial edge $e$ its mass $`q(e)`$ and the corresponding emitted group. Set $`H(z)`$ on terminal states to the acceptance indicator, and otherwise to $`\sum_{e:z\to z'} q(e)H(z')`$, summing over all outgoing edges. These finite acyclic sums are the continuation probabilities. Keep states with $`H(z)\gt0`$ and transition probabilities

```math
 q^*(e)=q(e)H(z')/H(z).
```

They sum to one. Their product along an accepted path equals its trial probability divided by the starting potential $`\Pr(F)`$, since every intermediate potential cancels. Zero continuations are never visited. The deployed generator retains just the paid state, samples these transitions with fresh coins and attains the conditional law exactly. This is the classical version of terminal filtering. The [related archive calculation](j20-synth-condition.md) concerns rational instruments. Here the changing approximation across the cuts is avoided by using the **same** path event from the outset.

### Description, timing and a boundary

The input order costs $`O(m\log m)`$ bits in addition to $`O(\log(mr))`$ bits for the parameters, taking the integer part of $w$ without changing the original event or leading rate. Alternatively retain the real threshold in the analysis and supply the two integer cutoffs for $T$ and the final grid score. In each row, collect the outcomes by the $`r+1`$ possible sums, each having at most two rounding edges. Within a sum the word is uniform. The trial denominators divide $`2^r\max(1,h)`$ since $h$ is dyadic of the form $`2^j`$ with integer $j$. Continuation masses have common denominators dividing this number to the power $2m$, hence normalized transition probabilities take $`O(m(r+\log(2r)))`$ bits per entry for fixed error. A table with at most the displayed state bound times $`2(r+1)`$ entries and their destination indices suffices, computable by backward summation. It may be large. This prices persistent memory without claiming polynomial compilation in the short input description. The [separate polynomial sampler](j20-mix-simulate.md) has no such order constraint.

For one sign per step within each consecutive group, first sample the group sum and next paid state, then emit a uniform word of that sum by sampling without replacement. Holding remaining length and remaining plus count adds $`O(\log r)`$ bits. The same lower bound applies by cutting at the peak between groups. This yields the same asymptotic log width when $`\log r=o(K\log s)`$. For example $`r=2^{m^3}`$ and $`w=\lfloor S/\log m\rfloor`$ have $`s\sim\log m`$. Our whole-group construction uses order $`m\log\log m`$ bits, whereas an exact group counter uses order $`m^3`$ bits. The latter is a cost of that implementation. Whether the extra memory is necessary for individual signs in this regime is open here.

## Composition and scope

* Relabeling pairs, exchanging mates or reversing the prescribed order preserves $K$. In a fixed interleaving of several independent instances the unfinished counts at a cut add at the induced local cuts. Their peak lies between the largest local peak and the sum of the peaks. It equals the largest peak under concatenation.
* For independent targets, run the generators with independent coins. The widths multiply in parallel and whole-word TV errors add as upper bounds by coupling. In series reuse states after completing each instance, with disjoint position labels costing at most the sum of state counts. A product lower bound does not follow. For two independent copies run in series, the first copy alone gives the matching lower rate by TV contraction to its prefix. Allocating half the error to each gives leading log width $`K\log s`$ for the entire serial task. As a separate comparison place a **single** band on their combined score, scaling its width by $`\sqrt2`$ to preserve $s$. For this fixed new target the serial order still has leading log width $`K\log s`$ by (1). Synchronizing the two peaks by interleaving now costs $`2K\log s`$ to leading order, again by (1). Both uses have peak proportional to the total pair count.
* For the same single band the [checked visible pairwise mixture cost](j20-check-resolution.md) has log asymptotic to $`m\log s`$, independent of the order. At the order separating the two sides its leading log cost agrees with the sequential price. At adjacent mates the [exact interleaved control](j20-mix-memory.md#complete-pairs-on-both-sides) needs only $`O(\log(mr))`$ bits. This is outside (1). The one-cut lower proof and the path construction match in (1) because the score adds independently rounded pair contributions, with all acceptance decided once. Separate factorizations of individual cuts alone do not supply such an update.

## Verification

[Exact Python controls](j20-mix-consistent.py) run with `python3.13 -B metrics/information-dec20b/j20-mix-consistent.py`. A direct joint enumeration was compared with forward emissions under the normalized kernels on 48 cases covering 87,198 cells of group sums. These include all 15 pairing patterns on six groups and all three on four. All agree, with 5,144 normalized rows, 1,730 zero continuation states before the terminal step and 8,100 edges removed by the budget. The exact control had zero TV. Deliberately coarse controls had positive TV between 0.16 and 0.24, exercising the normalization and the error comparison. These small grids test deployment, without an asymptotic accuracy inference.

[Lean checks](j20-mix-consistent.lean) prove the two-factor conditional second moment calculation from its marginal moment identities, normalization of a positive row and telescoping on a productive path. All three pass with trust zero and standard axioms. The concentration, support count, one-cut converse and full theorem remain handwritten. No inference about an unknown order or unknown distribution is made.
