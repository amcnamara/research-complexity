# Deciding lengths singled out by positive observations

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Finite crossing test](crossing.md) · [Lean](Containment.lean) · [Checks](containment.py)

**A length-specific consequence.** Use the graph premise (22), equivalently the fixed-table density statement of [mean.md](mean.md#objects-and-statements). On each dyadic $`I_N`$ let $A_r$ be the event on a uniform $2N$-bit word that a fixed table $v$ succeeds on its unchanged first $r$ bits by tick $32N$ inclusive. This is the same [selection setting](crossing.md#criterion). Call its measure $p_r$. The following condition is on the **actual events**. Other labels may have any fractions, even a dense family approaching the high promise.

Let $`T_m`$ be the number of different membership vectors of the events on $m$ independent words. Suppose on the blocks in question

```math
 \lim_{m\to\infty}\limsup_{N\to\infty}\frac{\mathbb E\log T_m}{m}=0 .
 \qquad (17)
```

For a length $r$ and fixed $`\epsilon\gt0`$ count the lengths whose events miss at most $\epsilon$ of its mass,

```math
 L_\epsilon(r)=|\{s\in I_N:\ \mu(A_r\setminus A_s)\le\epsilon\}|.
 \qquad (18)
```

Count literal lengths, including $r$, even when some events coincide. No family or tolerance is supplied to the estimators.

* On any such block sequence, for every fixed positive $\epsilon$ and fixed integer $`b\ge1`$, the [same single bit sequence as in (9)](crossing.md#what-a-single-sequence-can-do) estimates **all word cuts of every fixed target** with vanishing maximum normalized error on $`r\in I_N`$ satisfying $`L_\epsilon(r)\le b`$, throughout every fixed bounded linear deadline range. The selecting table can be different from the target. This includes correctness of the promised bit at each such length of $v$ by comparing its own predicted fraction with half.
* Even if **only the high lengths** meet this test, one deterministic bit procedure gets **all** promises eventually correct for every fixed table for which (17) and that high-length condition hold on the whole tail with some fixed parameters. This second conclusion uses a separate choice by bounded refutations. It needs no ceiling on the middle lengths bounded away from $2/3$.
* Under (17) the bounded count in (18), for some fixed tolerance and cap, characterizes a positive lower bound on the probability of retaining a particular length using a fixed increasing test on independent observations. This last characterization concerns those experiments. It puts no restriction on algorithms exploiting the syntax or changing the selection relation.

## When one length can appear in a short list

For each block let $D_N$ be any set of designated lengths, possibly all the high ones. The set is used only in the proof. Consider the following properties quantified uniformly over $`r\in D_N`$ on sufficiently large qualifying blocks.

1. Some fixed increasing Boolean function on $k$ independent observations, the same function at every label, gives $`\Pr(r\in S,\ |S|\le b)\ge\delta`$ for some fixed positive $\delta$ and integer $`b\ge1`$. Here $S$ is its list of successful labels. Membership of $r$ in the retained list matters, even if overflow is large.
2. The same holds with unanimity as the function.
3. For some fixed $`\epsilon\gt0`$ and $`b\ge1`$, $`L_\epsilon(r)\le b`$.

**1 implies 2 without (17).** Write $C_s$ for label $s$'s set of positive sample positions. When $N\gt b$ a function accepting the empty mask is useless since it accepts all masks. Otherwise passage at $r$ implies at least one hit, so $`p_r\ge\delta/k`$. For this fixed $r$ independently replace each word outside $A_r$ by a fresh draw conditional on $A_r$. The resulting words are independent draws from that conditional law. Every label unanimous on the new sample contains all positions in $C_r$ on the old sample. When $r$ passed originally, monotonicity therefore puts each new unanimous label in the old list. This argument needs no independence across labels.

Consequently, conditional on all $k$ original independent words hitting $A_r$, the probability that at most $b$ labels are unanimous is at least $\delta$. Returning to independent unconditioned draws, the retained probability for $r$ is at least $`\delta(\delta/k)^k`$. The sample count and cap stay unchanged. Conversely 2 is a special case of 1.

**1 implies 3 without (17).** If $b$ other events each miss at most $\epsilon$ of $A_r$, the chance any of them misses any position in $C_r$ is at most $`bk\epsilon`$. Otherwise passage at $r$ forces all those $b$ labels in as well. Taking $`\epsilon=\delta/(2bk)`$ contradicts retention with probability $\delta$. This proves 3 with the same cap.

**3 implies 2 under (17).** Eventually $N\gt b$ implies $`p_r\gt\epsilon`$ for every designated length. Use the ranges $`A_i\setminus A_s`$ on **all** ordered pairs. On any $k$ words the number of their traces is at most $`T_k^2`$. By [the finite estimate (2) for changing trace families](https://github.com/amcnamara/research-complexity/blob/b1885c6b0eb4dd1769ac086ed0ee4090ce35f2ab/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-traces/entropy.md#independent-samples), the expected largest absolute error of their empirical frequencies is at most

```math
 2\sqrt{2(\log 2+2\mathbb E\log T_k)/k}.
```

Indeed symmetrization with a second sample and independent swaps gives twice the expected maximum signed average. Conditional on the first words, sum the exponential moments over at most $`2T_k^2`$ signed choices, using $`\cosh x\le\exp(x^2/2)`$, and optimize the scalar parameter after taking expected logarithms. Thus by (17) take one sufficiently large fixed $k$ and then all sufficiently large blocks. With probability at least half the sample hits every difference of mass greater than $\epsilon$. This is the usual random net argument applied to the directed differences.

Apply the preceding replacement operation for each designated $r$ in its **own probability calculation**. A hit in $`A_r\setminus A_s`$ can never be replaced. With probability at least half, the unanimous list for conditional draws therefore contains only lengths counted in (18) and contains $r$. Returning to unconditional draws gives a retained probability at least $`p_r^k/2\ge\epsilon^k/2`$. Requiring the original sample to hit every difference and also to lie in $A_r$ by subtracting failure probabilities would not give this bound. No conditional sampling is required of any machine.

An illustrative failure of 3 implying 2 without the entropy control uses $N$ independent fair columns on the first $N$ bits, one per label. Then $`L_\epsilon(r)=1`$ for any $`0\lt\epsilon\lt1/4`$, yet every fixed nontrivial increasing experiment has a positive passage probability independently at each label. Overflow tends to one for every fixed cap. This is one deterministic table, reading bit $r-N$ with zero-based indexing after recovering $N$ by doubling. The easy table itself poses no computational barrier.

## Isolating the retained probability with disjunctions

Use the same [ordered trial guarantee](https://github.com/amcnamara/research-complexity/blob/104cd0ec82bbe6afa670f75a72df2500e4588f58/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-crossing/scan.md#result) as in [the global argument](crossing.md#from-independent-words-to-a-selectable-list). Here global overflow need never be small. Fix a designated $r$. Choose a fair independent subset of all labels **other** than $r$. Subtract the probability of a success in the subset from that in the subset enlarged by $r$. Averaging the differences over subsets gives

```math
 J_r=\mathbb E\!\left[{\bf1}_{\{r\in S\}}2^{1-|S|}\right].
 \qquad (19)
```

The good trial approximates $J_r$ uniformly in $r$ within twice its disjunction error. This uses analytical averaging over subsets, free of any extra seed or length in the experiment. Under property 1 the independent $`J_r\ge2^{1-b}\delta`$. For any list law and any cap $B$, $`J_r\le\Pr(r\in S,\ |S|\le B)+2^{-B}`$. Choose $B$ sufficiently large and fixed. The good trial therefore retains every designated length with probability bounded below by a positive constant on the qualifying blocks. This is also a consequence of [the stronger joint list estimate](https://github.com/amcnamara/research-complexity/blob/0f0b03878f9eeababe09653f87aead84f609c825/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/lists.md#keep-the-list-or-report-overflow).

Apply [equation (14)](crossing.md#one-fit-with-no-known-good-tests) with this fixed selection test. For the target $e$ each cut error tends uniformly to zero in the normalized maximum of (1) over $D_N$. This proves the first assertion. The proof actually uses only property 1 for this step. Every choice of $v$ and every such experiment is already covered by the same procedure. The fixed trial and its increased cap use only the earlier common clock.

In particular, if the sequence's estimates on one fixed target have a nonvanishing cut error along lengths $`r_N`$ with bounded deadline ratio, pass to a subsequence with error bounded below. On this subsequence every fixed increasing experiment for every fixed selecting table has retained probability tending to zero at $`r_N`$ for **every** fixed cap. A further subsequence with a positive lower bound would contradict the first assertion. For every selecting family satisfying (17) there, $`L_\epsilon(r_N)\to\infty`$ for every fixed positive $\epsilon$. This is a necessary condition for missed coordinates of this construction, with no diagnosis of the complexity of a particular label.

## High lengths alone and an unknown tolerance

In fact assume only that for all sufficiently large blocks every high length of the input table is retained with probability at least $c\gt0$ by some **one fixed** linear-time selection relation and a fixed cap. This relation need not be the high predicate. The foregoing transfer gives this for (17) with bounded (18) at the high lengths. It suffices also that the high lengths be covered by a fixed finite collection of such tests, with the successful test allowed to change from length to length.

For each of the fixed tests use (12) with the selecting input table as target, the empty word prefix and the original deadline. Compute

```math
 Y_r=(\widetilde D_r-\widetilde W_r/2)_+ .
```

Each low length gives $`Y_r=o(1)`$ uniformly, even if selected. Each high length covered by this test gives $`Y_r\ge c/6-o(1)`$. Take the maximum with the earlier summable test weights over **all** currently admitted tests. On low lengths this still vanishes uniformly by the geometric tail. On high lengths the finitely many successful tests have a fixed positive minimum weight, so the maximum stays above some positive constant. Thus some fixed dyadic threshold $`2^{-l}`$ on this maximum returns all promised bits correctly eventually. The constant may be unknown and table dependent.

Use the [bounded refutation method](https://github.com/amcnamara/research-complexity/blob/3e358d952717ae098b485a1b107c1b05189c2f88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-gap/selection.md#the-two-directions). Enumerate pairs $`(l,n_0)`$ in order of sum for positive $l$ and nonnegative $`n_0`$. A candidate fails if at some length $`n\ge n_0`$ its threshold gives an incorrect promised answer. Dovetail the finite tests of triples in order of sum. A comparison with the truth eventually finishes by finiteness of the word and path populations and the total procedure. On input $r$ run only the first $r+1$ steps of this fixed enumeration from scratch, charging **every** step, and choose the least unrefuted pair among the first $r+1$, with default zero. Run the current maximum and threshold at $r$. On the indicated tables a true pair exists. Each earlier false pair eventually disappears. The procedure eventually uses the least true pair above its claimed onset. Raw scans, restart, pair indices, dyadic comparisons and estimates cost $`2^{O(r+1)}`$ in total with one exponent, also off class. A finite test has no free access to the truth.

This proves the second assertion. On arbitrarily chosen **subsequences** the first assertion still holds. The last elimination argument alone cannot learn a threshold required only on an unidentified subsequence of blocks.

## A fixed table at the endpoint

Take the common background $B$ obtained by strict comparison of the first $N$ bits with the first $N$ alternating bits $`1010\ldots`$. Its fraction is $`\lfloor 2^N(2/3)\rfloor/2^N`$, strictly below $2/3$ and tending to it. At $r=N$ instead accept unless the first two bits are both zero. At $r=N+1$ reject everything. Use the background everywhere else. Small cases can default. This is a single CLOCK table by geometric doubling, a length comparison, a scan and [paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) with its fixed linear bound.

There are at most three traces on any sample. The only high event has measure $3/4$ and includes the complement of $B$, of measure greater than $1/3$. Thus its count in (18) is one for $`\epsilon=1/4`$. Nevertheless every fixed increasing test overflows every fixed cap whenever the repeated background passes, for all large blocks. Its limiting overflow is at least $`g_f(2/3)`$. This violates [the strict condition (7)](crossing.md#criterion) at the high endpoint. The new route through positive observations and bounded refutations still answers all promises. This distinguishes the criteria at actual prefixes. The exceptional positions here are easy to locate by other means.

## Verification

The [finite proofs](Containment.lean) check the mask inclusions for resampling, a missed-position witness, disjunction subtraction and the retained-probability transfer inequality. Lean 4.19.0 and the [same Mathlib](mean.md#checks-and-scope) report `propext` and `Quot.sound` for `preserves` and `isolate`, plus `Classical.choice` for `hit`, `missing` and `transfer`. [The replay](containment.py) uses [the increasing-function enumeration](crossing.py) on every three-event system on three equally likely atoms through three observations. It checks 23,552 unanimity comparisons, 2,304 directed hit bounds, 76,544 converse bounds, 1,538 thinning identities and 115 repeated-background cases. The probabilistic, asymptotic, learning and machine arguments are by hand.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mean
python3 -B "$D/containment.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true "../$D/Containment.lean"
)
```
