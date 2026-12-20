# Total replies via the reference leaf distribution

CHECK · `j20-check-total` · 20 December 2026 · start `94bbb9d89`

**Confirmed** [VALUE (1)–(5)](j20-value-total-interleaved.md) at `03654920b`, including arbitrary revisits. For hidden count learning at fixed TV $`1/16`$ and confidence $`3/4`$, the total worst-case reply cost is $`\Theta_d(n^2\log n)`$ up to a small positive multiple of $`n\log n`$ words per observer, and $`\Theta_d(n\log n)`$ above a sufficiently large multiple. These orders assume sufficiently many observers for the upper bounds. The lower bounds are independent of pool size.

I knew the ticket and earlier count, query and protocol comparisons. This is retrospective verification. Before reading I froze the shared parameter, interleaved local restrictions, rare branches and repeated-index risks. Before testing I recorded a reference-leaf bound, a multiplicative envelope and a public first-arrival comparison for the two group regimes.

## Account at leaves even when an observer returns

Given uniform parameter $i$ among $J$, independent observers receive whole groups with law $`P_i`$ dominated by $Q$. Suppose every subset of size $r$ has mean likelihood with $`L^t(Q)`$ norm at most $A$, for integer $`t\ge2`$. Conditional expectation under common postprocessing contracts each norm. For a local event $E$, the mean of the **largest** $r$ probabilities $`P_i(E)`$ is at most $`A Q(E)^{1-1/t}`$ by Hölder. This proves (3) for every event chosen along a fixed path. The exceptional indices can change arbitrarily between events.

Fix the random tapes independently of inputs and parameter. Consider the binary reply tree, including signaling by termination. The referee has no direct samples. Speaker, query and all free controls on any fixed prefix are determined. Even with persistent local computations, each observer's restriction is an intersection of events on its own original data. Thus reference prefix probability $`q_v`$ is the product of the local probabilities. The parameter experiment also factors. Zero reference prefixes have zero probability under every alternative.

At a positive prefix $v$ put $`f_v=A^{d_v}q_v^{-1/t}`$ with $`d_v`$ its depth. This increases down each path since $`A\ge1`$. While all local restrictions have passed (3) from the start, reach probability under $i$ is at most $`q_v f_v`$ by multiplying over the at most $`d_v`$ distinct speakers. Each child changes just one factor. At most $`r-1`$ indices can first violate the bound on that edge. For these charge the parent probability instead of comparing two small conditional masses. For both edges this costs at most $`2(r-1)q_v f_v`$ before division by $J$.

Write $`\mathcal L`$ for the positive leaves. Spread each parent charge over its descendant leaves by replacing $`q_v f_v`$ by $`\sum_{\ell\succeq v}q_\ell f_\ell`$, an upper bound. Each leaf has at most $B$ strict ancestors. At a regular leaf at most one parameter can be correct, adding at most $`q_\ell f_\ell`$. Hence

```math
J\Pr(\mathrm{correct})\le \sum_{\ell\in\mathcal L} q_\ell f_\ell [1+2d_\ell(r-1)]\le [1+2B(r-1)]A^B 2^{B/t}.
```

The last inequality uses concavity of the power $`1-1/t`$ and at most $`2^B`$ leaves. Averaging tapes proves (2). No factor for an observer number can enter unless scheduling itself is an uncharged information channel. The leaf calculation handles visits separated by an arbitrary number of other speakers.

**Adverse test.** For four parameters take reference masses $`(e^2,e^2,e^2,e^2,e-4e^2,1-e)`$. Parameter $i$ puts one quarter on its marker and the rest on the last atom. For $`r=t=2`$ every pair gives $`A^2=1/(32e^2)+9/(16(1-e))`$. Ask two observers whether their marker or the filler occurred. Revisit both to ask about the marker indexed by the first two replies. A reference event of mass $e$ can shrink to $`e^2`$ while its alternative mass stays one quarter. At $`e=2^{-1024}`$ the first-exit probabilities are exactly $`0,3/16,3/16,1/16`$ respectively. Uniform conditional likelihood estimates would miss this effect.

## A moment envelope for repeated indices

Use the pin's one-word reference $U$, densities $`p_i\le M`$ and absolute centered cross correlation at most $`\rho`$ for distinct indices. Within one group of $h$ records the same hidden index is used each time. On expanding the moment of order $t$ of the mean group likelihood for any subset of size $r$, choose $t$ indices iid uniformly from it. For $`W_j=\prod_{a\le j}p_{i_a}`$ and $`C_j=\mathbb E_U W_j`$, the result is $`\mathbb E C_t^h`$. The power $h$ is inside the outer expectation because the tuple is shared across all records. This verifies (5).

Given any tuple prefix, call the next index exceptional if $`C_{j+1}\gt C_j+\delta`$. On a nonempty set of $u$ exceptional indices the mean centered density has squared norm at most $`M/u+\rho`$ by expansion over distinct indices and $`\mathbb E_U p_i^2\le M`$. Its inner product with $`W_j`$ exceeds $`\delta`$. Therefore $`\delta^2\le M^{2t}(M/u+\rho)`$. Under $`2 M^{2t}\rho\le\delta^2`$ the conditional exceptional probability is at most $`s=2M^{2t+1}/(r\delta^2)`$. This use of the exceptional set permits signed Gram entries. Tuple repetitions were never discarded.

With $`b_j`$ exceptional steps through index $j$, induction gives

```math
C_j\le D_j=(1+\delta)^{j-b_j} M^{b_j}.
```

Indeed $`D_j\ge1`$, so ordinary additive growth is absorbed by a factor $`1+\delta`$ and on exceptional steps nonnegativity gives the factor $M$. The conditional expected multiplier of $`D_j^h`$ is bounded by $`(1+\delta)^h+sM^h`$. Iteration gives (4) without dividing by any $`C_j`$, which may vanish. On two fair signs $x,y$ take densities $`1+x,1+y,1\pm xy`$. Centered pairwise products have zero mean, while the triple product has mean two or zero. Repeating the first density three times gives mean four. Replacing the higher moment by pairwise products would fail.

[Dagan and Shamir, COLT 2018, Definition 3 and Theorem 4](https://proceedings.mlr.press/v75/dagan18a/dagan18a.pdf#page=7) require a centered family with relative bias shrinking as the inverse square root of group size times log family size, together with an additional subset-product bound. For any center their Definition 3 bounds pairwise TV by twice that bias, incompatible with fixed separation below. The small centered **correlation** used here permits fixed relative bias.

## Check both regimes on one experiment

Each fresh word consists of $`dn`$ labeled bits with an unknown partition into $n$ blocks of fixed size $`d\ge2`$. Conditional on the count of all-one blocks the word is uniform, with arbitrary count law. No informative reading is given. A fitted word law also simulates one fresh word for later adaptive questions with no increase in TV by data processing.

For the hard subfamily in [`1779787cb`](j20-value-hidden-count.md), assign one bit to each fixed prefix group of size $`d-1`$ by a permutation. Greedy Hamming packing at distance at least $`n/2`$ gives $`H=\log_2 J=\Theta(n\log n)`$ since the excluded count per step is at most $`(n+1)n^{n/2}`$. For two distinct parity functions $`f_i=(-1)^{K_i}`$, averaging over the assigned bits requires the prefix indicators to be constant on each relative cycle. Their iid mean is $`a=2^{1-d}`$. Each cycle of length $l$ has agreement probability at most $`(1-a)^{l-1}`$, giving overall correlation at most $`(1-a)^{n/4}`$. Removing the low-order block terms through $`\lfloor\kappa n\rfloor`$ changes the function uniformly by at most

```math
(1-a)^{(1-\kappa)n} 2^{n(\kappa+h_2(\kappa))}
```

by the centered block expansion, exponentially small for fixed sufficiently small $`\kappa\gt0`$. This removes the mean. The corrected function still depends only on the count. Adding half of it to density one gives $`M=2`$ and $`\rho\le 2^{-a_d n}`$ for some $`a_d\gt0`$. Distinct laws have TV approaching $`1/4`$ uniformly since $`|f_i-f_j|=1-f_i f_j`$. Thus one learned law at accuracy $`1/16`$ identifies at most one parameter.

For $`r=\lceil J^{1/4}\rceil`$, $`t=\lfloor cn\rfloor`$, $`\delta=2^{-cn}`$ and $`0\lt c\lt a_d/8`$, the absorption condition holds eventually. With $`1\le h\le H/8`$, (4) gives

```math
A\le(1+2^{-cn})^h+2^{4cn+1-H/8}=1+2^{-\Omega_d(n)}.
```

At $`B\le tH/4`$ the logarithm base two of (2) is at most $`-H/2+O(\log H)`$. Truncating at four times expected total communication under the same prior loses at most one quarter in success, so expected total cost also has the lower order bound. Forwarding just one word from each of $`O_d(n\log n)`$ observers costs $`O_d(n^2\log n)`$ bits, matching this bound. This does not rely on the one-visit streaming reduction at [`f8a5dc796`](j20-value-total.md).

For the large-group control, take a list of all partitions with count masses rounded to denominator $`D=\lceil 32(n+1)/\eta\rceil`$ where $`\eta=(1/16)/1024`$. It has log size $`O_d(n\log n)`$ and a member within TV $`\eta/16`$. Each observer with $`C_d n\log n`$ words, for sufficiently large $`C_d`$, minimizes maximum discrepancy of empirical frequencies to a list member on all pairwise likelihood comparison events. Hoeffding and union bound give all frequency errors at most $`\eta/16`$ except with probability $`\eta/2`$. The chosen member and the approximating member each have discrepancy at most $`\eta/8`$, so their TV is at most $`\eta/4`$ on their own comparison event. Thus expected TV to truth is at most $`\eta`$. This also verifies the offline fit needed by forwarding.

Here is an independent one-bit implementation of the transfer in [`5deea4ead`](j20-value-offline.md). Round every list law once to a multiple of $`1/M'`$ with $`M'=\lceil 2^{dn}/\eta\rceil`$, by rounding down and distributing the leftover units. This costs at most $`\eta`$ in TV. Lift each rounded law $R$ to a set with $`M' R(x)`$ initial slots over each word $x$. Give each observer and referee a fresh shared random order of the whole slot universe and independent fair bit per slot. This order is equivalent to ordering independent exponential clocks. Send the bit on the earliest slot in the fitted set, using a fit independent of that order. For two rounded laws at distance $z$, the earliest slot of their union lies outside the intersection with probability $`2z/(1+z)`$. The probability of bit disagreement is therefore $`z/(1+z)`$, between $`z/2`$ and $z$. This is the finite minimum-hash comparison in [Bavarian et al. v3, page 3](https://arxiv.org/pdf/1612.01041v3#page=3) followed by one random bit.

Against the observer replies the near member has expected disagreement at most $`4\eta`$. Any list member farther than $`1/16`$ has expected disagreement at least $`(1/16-3\eta)/2`$. Independent groups and a union bound give success at least $`3/4`$ by minimizing empirical disagreement with $`O_d(n\log n)`$ replies. This uses public coins and unrestricted work, with no need to synchronize fitted partitions. A finite random order can be sampled exactly with expected exponential work. The hard packing still needs at least $`H+\log_2(3/4)`$ bits by leaf counting for any group size. These arguments establish the two constant ranges without specifying the transition constant, a per-observer expected charge or a weak-signal threshold.

## Evidence

The archive searches for interleaved observers and large subfamilies recovered the original moment test. The pinned Mathlib Hölder material does not supply the adaptive charge. [Python](j20-check-total.py) checks three 31-node trees through reference masses $`2^{-2048}`$, 1,440 product paths and 131,840 exact bit comparisons. [Lean](j20-check-total.lean) checks the ancestor sum, path update and multiplier inequality at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The parent scripts passed. The moment, communication and learning arguments are handwritten. No priority or efficient local fitting claim.

```sh
p="$PWD/metrics/information-dec20b/j20-check-total"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
