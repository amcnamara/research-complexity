# What the transcript costs in one circuit

MERGE · [Exact threshold and basis](answer.md) · [Cylinders before the answer](guard.md) · [Prior cut argument](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/cuts.md). Write $`s=n^2`$, $`N=2^n`$, $`t=\lfloor n\log n/8\rfloor`$, $`K=\log|Y|`$, $`L=s\log s`$ and $`\Delta=s\log\log s`$. All logs except $`\ln`$ are binary. All protocols, inspections and circuits here are deterministic and exact in their respective tasks. A protocol has unrestricted local computation. A fixed wire means one designated physical signal, possibly a raw input, on every evaluation.

**Verdict.** A fixed vector that determines suitable transcripts on a cover recovers the sparse input. One bit of feedback can determine a cell containing no cylinder in the guaranteed range. Adaptive identification on accepted inputs permits a small inspection depth alongside a minimum union of $N$ distinct wire names. These resources must be charged separately.

## A boundary that does recover the input

Prune unused gates. For a block $P$ take the distinct signals with nonempty syntactic support in $P$ that feed a gate with support escaping $P$. Include a final output supported in $P$ and every raw bypass. Empty-support signals are public, with their original gate costs retained. This is [the one-way boundary](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/cuts.md#all-bypasses-included). Given the boundary and the outside inputs, the outside can finish the computation in topological order. The pre-answer outside cell is the full outside space.

* For prefix $p$ of length $h$ with $`\binom h{|p|}\gt K`$, every row admitting a positive completion is alone in its decision residual class, by the [prefix orbit argument](https://github.com/amcnamara/research-complexity/blob/a9cd91032731962ef6b95e59ead42905e0f9f3d1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-035444-prefix.md). Briefly, fix the prefix in a witness for the completion, propagate constants, and repeat the row across all prefixes. For a constant row use one gate. A second row with the same residual would allow independent replacements on every prefix of that weight by relabeling variables. This contradicts the count of positives.
* In a feed-forward simulation with some mixed gates, suppose the outside can compute **all** mixed gates given the visible pure local messages, the outside input and $e$ further distinct pure local operands. Appending the $e$ signals restores a sufficient one-way boundary. For arbitrary gates with no return dependency into the local module, one can simply transmit all missing local operands, once per source. If the local messages themselves depend on unreported replies, this reasoning needs another hypothesis.

For an interactive version take the partition into all blocks at either choice of $h$ in the question. Use a pre-answer transcript on each block as in [the erasure result](feedback.md#guarantees-and-limits), or on the typical prefixes as in [the guard, equation (5)](guard.md#a-quantitative-guard-for-arbitrary-prescriptions). Suppose **one fixed vector of physical signals** determines every one of these transcripts, possibly by different postprocessing, on inputs of weight at most $t$. Alternatively take the one-way boundaries just described. Include the exceptional raw addresses, numbering $`O(N/n^2)`$. Every projected input has local weight at most $t$. Equal vector values therefore force identical local inputs by the guard or the orbit result, and identical exceptional bits by the raw observations. This proves joint injection. The same argument works for any cover meeting those hypotheses. If $e$ additional binary signals in total would restore injection, each observed value already has at most $`2^e`$ compatible sparse inputs.

Let $D$ be the number of distinct observed signals including any required extras, and $S$ the number of ordinary gates in the **union** of their ancestor sets. Overlap between gates, levels or trees is paid once. If a separate circuit selects the observed values, include its gates too. Arbitrary decoding after the fixed outputs is free for injection. In particular, recovering the full input from child witnesses on disjoint parts suffices. A final decision bit has just one value on the entire ball.

By [Zhang v1, Theorem 1.1, pp. 2–3](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=3), applied as in [SYNTH's transfer](https://github.com/amcnamara/research-complexity/blob/9561db577c33ede7dcb5e2eb922c16ba67c7a0c2/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth/recovery.md#a-conditional-lower-bound-for-a-shared-vector), for $`D=o(N)`$ this implies
```math
S\ge 3N-4D-1-(1/2+o(1))Nn/t=(3-o(1))N .
```
A charged gate becomes at most one full binary gate with dummy or repeated arguments. In the list version, for fixed $`0\lt\delta\le1`$, $`S\le(3-\delta)N`$ and $`\delta N\ge100(D+t+1)`$, [Theorem 4.6, p. 12](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12) gives $t$ free positions whose images for **every** outside fixing have size at most $`2^{t-J}`$ with
```math
J=\left\lfloor t/(12\lceil64n/\delta\rceil)\right\rfloor=\Theta(\log n).
```
Take the outside zero. One fiber contains at least $`2^J`$ positives. A worst-case list of length $`n^{o(1)}`$ would thus also require $`(3-o(1))N`$ gates for sublinear fixed width. These are conditional uses of an external preprint. For comparison, [Thistlethwaite v3, Theorem 1.1](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=2) covers the unrestricted decision comparison $`72N/35`$ eventually in this basis. Neither external proof is certified here. No new unrestricted coefficient follows.

## Feedback and the cost of simulating mixed gates

Fix $`U\subset P`$ with $`|U|=t`$. Send the OR on $`P\setminus U`$ to the outside. Combine with the OR of the outside by one mixed OR and return the bit $G$. For each $`i\in U`$ replace $`x_i`$ by $`x_i\land G`$. Feed the resulting word to any exact decider of size $S$. This is exact because the replacement changes only words supported in $U$, all accepted along with zero. The two local OR trees and one mixed OR cost $`N-t-1`$, the masks cost $t$, and the total is $`S+N-1`$. On this entire $`2^t`$-word cube all **gate outputs** are constant. The raw signals of $U$ still enter the masks and occur on the pure one-way boundary. A single reply can depend on all $m$ outside bits. In this branch the outside is forced to zero.

In a communication implementation let $`w=\lceil\log(|Y|+1)\rceil`$. After the OR exchange send the projection index of the masked block among projections of $Y$, with a failure symbol. The outside can decide privately. This gives a pre-answer transcript of at most $`w+2`$ bits, constant on the cube. Recording the decision adds one bit. Computing that index cheaply inside an arbitrary given ordinary decider is a separate requirement. Even the simpler one-bit outside test in [the global counterexample](answer.md#the-two-transcript-tests) distinguishes only zero from nonzero and can hide all sparse rows at zero.

The general [entropy inequality (6)](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/cuts.md#arbitrary-cuts-and-a-common-input-law) survives this example. For the **same** positive distribution $X$ from [the common family calculation](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/common.md), every fixed subset $P$ satisfies $`H(X_P)\ge\min(|P|,L)-O(\Delta)`$. If the accepting part of each transcript $T$ is a rectangle, independently resampling the sides conditional on $T$ stays positive and preserves $T$. Hence
```math
H(T)+H(X_P\mid T)+H(X_{\bar P}\mid T)\le K,
\qquad
H(T)\ge H(X_P)+H(X_{\bar P})-K.
```
If both sides have size at least $L$, this gives $`H(T)\ge L-O(\Delta)`$. Two such transcripts on the same word even satisfy $`I(T;T')\ge L-O(\Delta)`$ by determinism and $`H(X)\le K`$. The argument allows rare large fibers on another family. On disjoint coordinate subcubes of size at least $L$, [the common family, equation (1)](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/common.md) additionally gives one simultaneous diagonal test for either merge tree. Equal-index pairs extend and different indices cannot extend. Its use at many cuts does not multiply the gate count.

For a separator simulation, a mixed AND or OR can be reported by stopping on a forcing first operand and sending the other only when needed. There are three outcomes, all rectangular conditional on the past. Just revealing the output may already fail rectangularity, as on the three pairs giving OR equal to one. A mixed oracle can be simulated by sending the shorter private operand list and returning one bit. The charge can grow with arity. The [separator inequality (7)](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/cuts.md#the-first-gate-inequality-that-fails-for-oracles) counts each separator vertex once. Neither simulation ensures an outside cylinder from message length alone.

## Global adaptive inspection

The [SYNTH candidate, revision 9d63cdc75](https://github.com/amcnamara/research-complexity/blob/9d63cdc7594f9af8198115edb47ba4642a24edcb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/adaptive.md) distinguishes $`M=|Y|`$ accepted inputs on an existing exact DAG by reading one physical wire at a time, raw bits included. It bounds worst path length by $`\min(N,4\sqrt{W\ln M}+1)`$. With $G$ ordinary gates, $Q$ one-bit oracle gates of arity at most $u$, one may take
```math
W=N+7G+(1+u(u+1))Q.
```
This is still $`\sqrt N\,n^{O(1)}`$ depth at polynomial arity and linear size. The choice of the next wire, tree description and leaf decoding are unpriced. Rejected inputs can share a leaf with an accepted one. Reading the decision first removes that ambiguity.

The accepted part of each live leaf is a singleton, so there is a trivial rectangle on the accepted set at that leaf and the leaf itself has entropy $`H(X)`$. This alone does not implement a two-party protocol of the same depth. A global question such as a mixed XOR can split a rectangle into nonrectangles. Even a completed identification tree followed by a decision answer can have nonrectangular rejecting fibers. The path length bound gives no sublinear bound on how many different wires must coexist across paths. Simulating the gates that produce the answers, or building a circuit to select and emit the sequence, has a cost outside the inspection theorem.

### An exact decider with short paths and full union

The following realizes near-minimum adaptive depth and maximum necessary union **in the same exact MCSP example**. The mask is the two-group case of [SYNTH's completed redesign](https://github.com/amcnamara/research-complexity/blob/329f7b6c46732de6523a107f4344d905458e4bc1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/redesign.md). That result also treats many groups to force long paths. Here we use two children at the top of each balanced tree, allow the empty choice in each factor for the list estimate, and supply a positive index for the remaining inputs.

Partition positions into $t$ sets of sizes $`m_i`$ differing by at most one. All are at least two. Within each set build a height-balanced binary tree. Make activity ORs at every internal node **except** the root. At every internal node, including the root, AND its two child activities to detect a pair of ones. Leaves use raw bits. Take the OR of all pair detections to get $G$. By the lowest common ancestor of any pair, $`G=0`$ exactly on the product
```math
E=\prod_{i=1}^t\{\text{empty or one position in set }i\}\subseteq Y.
```
Mask all raw bits by $G$ and use an exact decider on the masked input. The added ordinary count, including one mask per input, is
```math
(N-2t)+(N-t)+(N-t-1)+N=4N-4t-1.
```

On $E$ the entire downstream circuit sees zero. The only varying wires are raw bits and subtree activities. In each set their supports are laminar. On the empty choice or a unit choice, $`d_i`$ taps have at most $`d_i+1`$ outcomes. A nonempty hit pattern is determined by the smallest hit support since all other hits contain it. Thus any fixed separating collection must have $`d_i\ge m_i`$ in every set. Its minimum size is exactly $N$, attained by raw bits. The union of wires asked over accepted paths of **any** successful inspection tree also separates all positives, since equal answers on the union imply equal paths. This proves the same lower bound on the union.

More generally $D$ fixed taps leave a fiber on $E$ of size at least
```math
\prod_i\frac{m_i+1}{d_i+1}
\ \ge\ \left\lfloor\frac{N+t}{D+t}\right\rfloor^t .
```
For $g$ equal to the floor, the integers $`g(d_i+1)`$ sum to at most $`N+t`$. The balanced integers $`m_i+1`$ maximize the product with that total. This supplies a list obstruction even though branching on replies can greatly reduce path length.

For the downstream decider compute the **whole positive index** on the masked word in $w$ bits, using zero for failure, and OR those bits. This is a particular implementation. Here are two cost bounds.

* Ordinary gates suffice at cost $`O(N|Y|)`$ before the guard. Share literal negations, compute one exact test per positive word, and OR the appropriate hits per output bit. This includes $`O(w|Y|)`$ index gates and $`w-1`$ final ORs. No small ordinary indexing circuit is assumed.
* With one external oracle use [the grouped projection construction](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/decision.md#smaller-oracle-interface). Let $a$ be the largest power of two at most $s$ and use bottom blocks of the largest power of two at most $`aw`$. Compute the $w$-bit projection index or failure at **every** node, including the root. Merge up to $a$ indices per parent. There are $`O(N/(aw))`$ nodes, so $`Q=O(N/s)`$ Boolean queries, arity $`O(s^2\log s)`$ including $`O(n+\log w)`$ header bits, $`O(Ns\log s)`$ pins and query depth $`O(n/\log s)`$. A single language can distinguish the block, output bit and level by the header. Add at most two shared constants, the final $`w-1`$ ORs and the stated guard. This costs $`O(N)`$ gates in this outer model. The inner predicate is unchanged.

Ask $G$ first. If true, read the $w$ root index bits of the unchanged word. If false, inspect the two root child activities of each set until a one appears or both are zero. After a hit descend with one child question per remaining level. The number of further questions is at most
```math
\sum_i(1+\lceil\log m_i\rceil)\le t(n+2)=(1/16+o(1))L .
```
By [the stored subcube, (3) at zero local weight](profiles.md#the-paid-extension-estimate), $`K\ge L-O(\Delta)`$. Thus for large $n$ the worst path uses at most $`1+w\le\lceil K\rceil+2`$ questions, against the elementary lower bound $`\lceil K\rceil`$. At the same time $N$ named wires are necessary across paths. A root index here is deliberately computed **after** masking. Exposing it alone loses the product $E$.

## Checks

[Taps.lean](Taps.lean) checks existence of a smallest hit and the injection from unit positions to selected taps assuming laminarity and separation from zero. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for both theorems. The circuit constructions, product estimate and uses of external theorems are hand arguments.

[controls.py](controls.py) exhausts 29,296 sets of guard prescriptions with 115,216 labelings and 46,390 target copies, and finds 35 mutually incompatible unit prescriptions. A toy predicate containing the sparse ball gives 23 rectangles on 256 inputs in the OR example. The tree checks cover 15 partitions, 6,372 words, 1,679 accepted words including 744 in the hidden products, and 372,372 choices of varying taps. They test the cost, masks, exact decision, reconstruction paths and fiber inequalities. The predicates in these finite controls are illustrative. The asymptotic MCSP claims use the proofs above.

```sh
P=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback
python3 -B "$P/controls.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$P/Taps.lean")
```
