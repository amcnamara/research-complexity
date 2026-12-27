# Prefix agreement preserves the timed splicing ceiling

**Windows · candidate.** Fix a positive length $N$ and any nonempty catalogue $`Y\subseteq\{0,1\}^N`$ of log size $`h=\log_2|Y|`$. The same order of time as in the [earlier relaxation](../tape-window-joint/closure.md) at `6664ab29de339cc2a8061b7331df8d4054eb9156` still suffices,

```math
O\left(\frac{N(1+h)}{\log_2(2+h)}\right).
```

This holds with **identical full histories up to the first unseen difference**, even after arbitrary finite iteration of the splices. One can supply a path on **every** word, including rejections, and require identical actions at every recurrence of the same whole configuration with the same scanned input symbol. No external clock is needed to select these actions. Selection may inspect the entire work tape for free. A single deterministic local transition function would be a stronger requirement.

## What the paths must obey

Use one fixed finite relation of local nondeterministic transitions, independent of length, catalogue and all parameters below. Both heads start at zero. Work cells are binary, initially zero, numbered from zero. A step observes finite control, the current input symbol and the scanned work bit. It writes at that cell, moves the work head by at most one, and either holds or advances the separate one-way input. The end marker persists. Halt with one decision on the marker, charging all steps including stays. Only nonnegative work positions are used. The current input is part of the observation, with no access past the cursor.

Select one path per word, with equal duration on the fixed length. On two words that first differ at position $j$, the complete step histories through the advance to $j$ agree. This includes all earlier observations, states, movements, writes, work contents and time, including all stalls. The newly exposed symbol at $j$ is excluded until the first test of it. For a difference at the first bit the initial configurations agree. The selector for this finite experiment may depend on the catalogue and length. The local machine receives neither as advice. There is no promise on branches outside the supply and its required closure.

As in the parent, assemble a path from one supplied donor at each **absolute step**, using the recorded reads as well as the actions. Require legal replay from the blank tape on one input. At a change of donor the public port of both paths agrees with a common supplied reference, including state, positions, time and paused input symbol. The parent also requires reference matches on transfers between visits to a cell. The proof here needs only actual work-read consistency on those links. In fact, beyond ordinary legal step matching, we use just the reference work position at interior switches of specified passes. We can choose a different reference in each block, fixed across its passes.

We will prove exact closure. Every such assembly equals the selected path on its assembled word, with the same time and full history. Thus assemblies obey prefix agreement with one another and with all original paths. Restricting to the accepting paths alone also works since every last step available from them accepts.

## A more general transition experiment

Let $`W\ge2`$ be an integer. Split inputs into $`g=\lceil N/W\rceil`$ successive blocks of $W$ bits, padding the last with zeros only in storage. Starting at $`p_0=0^W`$, prescribe arbitrary deterministic functions

```math
p_i=F_i(p_{i-1},u_i),\qquad
F_i:\{0,1\}^W\times\{0,1\}^W\longrightarrow\{0,1\}^W,
\qquad 1\le i\le g ,
```

where $`u_i`$ is the padded block. The first bit of $`p_g`$ gives the answer. Different pasts may have the same label. For a free layered branching program with at most $`2^W`$ states per layer, group the transitions on each block and put the terminal verdict in the final label. The only information needed for the free update is the previous label, current block and layer.

For a catalogue choose $`W=\max(2,\lceil\log_2(|Y|+1)\rceil)`$. At each intermediate block boundary label the distinct extendible prefixes injectively and add one dead label. At the next boundary either extend the represented prefix by the block or go dead, which remains dead. The last transition records the exact answer. There are enough names at each cut. This is a description of the selected paths, with no claim that computing the functions on a tape is cheap.

## Three regions on one tape

Put

```math
c=\lfloor\log_2 W\rfloor,\quad q=3\lceil W/c\rceil,\quad
L=1+\max(W,q),\quad d=3W+1,\quad R=L+d .
```

Use the $`3W`$ cells strictly between turn positions $L$ and $R$ as three adjacent banks of length $W$. Call their combined contents a frame. The middle bank always holds data. The outer banks alternate as old and new labels, beginning with the left bank as old. The $q$ cells immediately left of $L$ hold a unary counter initially zero. The margins used for excursions overlap this counter on the left. Excursions preserve every scanned bit.

Move from zero to $L$. Each block starts there on its first input symbol.

1. **Collect.** Walk right to $R$, writing the data bank in order. On each real data bit copy the scanned input bit and advance except at the last real bit of the block. Hold that bit from its copy through all remaining work on the block. Write zero padding where needed. All other steps of the walk preserve their cells and pause the input.
2. **Write the proposed label.** Walk left from $R$ to $L$, writing the new outer bank in reverse physical order and preserving all other cells. For the selected path use $`F_i(p_{i-1},u_i)`$. Every argument is now available. The local relation allows either write. No step used a later input bit.
3. **Read the frame.** Partition each bank separately into chunks of at most $c$ consecutive bits, using $`\lceil W/c\rceil`$ chunks in left-to-right order. For each of the $q$ chunks take one timed pass described below. Every pass reads all three banks and leaves them unchanged.
4. **Finish the block.** Walk from $L$ to $`L-q-1`$ and back, clearing the counter. Advance past the held symbol on a single stationary work step at $L$. This reaches the next block or the end marker. The newly written bank becomes old without any move of its contents.

On the marker walk from $L$ to the first cell of the last label, at distance $`j_*=1`$ for the left bank or $`j_*=2W+1`$ for the right. Read its bit and halt with that answer in one step.

### One timed pass

First walk from $L$ to $`L-q-1`$ and back. Set just the first zero of the counter encountered on the outward walk to one. The number of ones now specifies the chunk, from one through $q$. For a chunk with value $s$ in little-endian order set $`a=1+s`$ and $`b=W+1-a`$. Since $`2^c\le W`$, both distances are in $`[1,W]`$. Perform the following actions.

* Move $a$ steps left from $L$, stay once to turn, then move $a$ steps right to $L$.
* Cross from $L$ to $R$ in $d$ rightward steps. This is the measured part of the pass.
* Move $b$ steps right from $R$, stay once to turn, then move $b$ steps left to $R$.
* Walk left from $R$ to $L$ in $d$ steps.

Use distinct finite states for the different phases and directions, including the outward and inward walks at each margin and the two crossings. Change phase on the last move of a fixed walk or on the indicated turn step. The counter walk uses a flag for whether it has set a bit. The first move after returning to $L$ begins the next phase. No zero-duration transition is needed. In particular no phase holds a chunk or a counter value in the finite control.

All paths can use a single finite local relation. Allow the indicated phase changes, guesses of boundaries and bits, unit motions and stays on the corresponding scanned symbols. Equivalently include every local action between these finitely many control states, terminating only on the marker. Take actions to have no extra branch identifier. There are no new primitive operations. The supply selects the walks, offsets and writes. The relation alone could accept words on undesired branches.

### Cost

Every pass uses the same number $P$ of steps, including the counter walk. Each block costs $B$ steps independently of its data and actual length. The total through the answer is

```math
\begin{aligned}
P&=2(q+1)+2(W+1)+2+2d,\\[0pt]
B&=2d+qP+2(q+1)+1,\\[0pt]
T&=L+gB+j_*+1 .
\end{aligned}
```

The work space is $`O(W)`$ binary cells. Since $`q=O(W/\log(2+W))`$ and $`P=O(W)`$, the time is $`O((N+W)W/\log(2+W))`$. For the catalogue choice $`W=O(1+h)`$ and $`W\le N+1`$, proving the claimed order including a singleton catalogue. For $`N=2^n`$ and the [matched model](../tape-window/comparison.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e`, $`h=O(nS)`$ at fixed rational threshold exponent $`0\lt\mu\lt1`$ and $`S=\lfloor N^\mu\rfloor`$. By monotonicity of $`w/\log(2+w)`$ for positive $w$ the ceiling is $`O_\mu(NS)`$. Even a fixed polynomial in log catalogue size times $N$ would leave the threshold exponent problem. Here the original sharper order survives.

## Prefix and configuration agreement

Until the first differing input test, the two paths have the same earlier labels and have copied the same data so far. Neither the movements used to collect a block nor the writes of its earlier bits use the unrevealed remainder. Any completed label choice or timed pass is a function of completed blocks only. The schedule includes the initial and intermediate pauses. This proves equality of entire histories through first arrival, even when two completions force different decisions. A block of one bit may hold that bit for all the label work. Its first read still precedes the choice.

There is a stronger consistency property. Within the experiment fix the state, both head positions, scanned input symbol and **entire current work tape**. All occurrences have the same selected action, even without giving the selector the time or any past input. To verify this, consider the phase.

* In the monotone setup, collection, clearing and output walks, the phase, head positions and current symbols determine the actions. Every ordinary sweep has a distinct phase for its direction and purpose.
* While writing a proposed label, the input cursor is at the last real bit of the current block. These positions are distinct across blocks. Thus the layer and active bank are determined. The old label and the whole data block are still present. The same work position specifies the same bit of the same function value.
* The counter update uses the first zero and the control flag. The walk back sees the updated count. Throughout both excursions and both frame crossings the count and frame are unchanged. Hence the selected distances, phases at turns and choice of whether to clear afterward are determined. Movement on each leg is monotone, with a distinct state on the return. The single stay changes state. The same reasoning covers walks through the counter cells during the left excursion.

This defines a single function of the indicated complete configuration on the supplied paths. It is free to consult arbitrarily distant bits. It can also use head positions and the fixed parameters of the experiment. In particular nothing here asserts that an ordinary one-tape machine can evaluate that function in one step.

## Exact closure under common-reference splicing

Every path has the same absolute block and pass boundaries. A legal assembly inherits those boundaries and the fixed walks there. In a pass the head leaves the left turn position, goes out, stays once to reverse, returns to the turn position and crosses the entire frame. It then makes the right excursion and the fixed return. To see why this persists under switches, use the distinct phases. No selected step of an outward excursion can skip its turn and no returning step can turn again. A return changes to the crossing phase only at its specified end. A measured crossing always moves right and exits only at $R$. At the end of the fixed pass duration every donor is at the prescribed boundary. Consequently the assembly has the same shape, for some distances $a,b$ with $`a+b=W+1`$, even if donors switch on the excursions. The counter actions are fixed for all words and the phase flag is preserved at switches.

During all $q$ passes the assembled frame is a **single unchanged bit string** $U$. The reference frame for this block is $V$. Write $`s_i(F)`$ for the integer in chunk $i$ of a frame $F$. Number interior cells from $j=0$ through $`3W-1`$. If $`\tau_i`$ is the common time of return to $L$ after the counter walk plus one step for entry into the frame, the assembled visit time to cell $j$ on pass $i$ is

```math
\tau_i+2a_i+1+j .
```

The step supplied at that cell is from a donor visiting it at exactly that time in the same phase. Its distance must be $`a_i`$. All donors used at the interior cells of this pass therefore have the same chunk value $`a_i-1`$. A chunk has fixed length, so all its bits agree among them. Since the assembled reads at each of those positions are actual reads of $U$, it follows that $`s_i(U)=a_i-1`$. This applies to every pass.

If $`U\ne V`$, some covered bit differs. On the corresponding pass the selected distance differs from $`1+s_i(V)`$. **No internal donor change is then possible.** A switch between successive interior steps would require the reference head to be at the next interior position at that very time. Its measured crossing visits that position at a different time. The reference cannot be on the fixed return crossing at that time since all returns start together. The excursions never enter the interior. Hence one donor supplies every interior read on this pass. Its frame equals $U$ in full. When $U=V$, the reference itself supplies a witness. No independence or global distribution on donors was used.

It follows that the assembled old label, data and new label in each block form an observed transition triple. The old label is carried physically from the preceding block and the padded data are exactly the collected input. Starting with the blank label, induction forces every new label to equal the prescribed update on the assembled word. The terminal read gives the correct decision.

This also determines the entire path. The data and label writes overwrite each destination cell once, in fixed order. Thus their interim contents are fixed by the prior frame and the new frame. The two excursion distances of every pass are fixed by its chunk and the pass length. The other walks, control tags, observations and movements are now fixed as well. Donor names are absent from the machine history. The assembled path is precisely the selected path on that word. Replacing any donors or the reference by previously assembled paths preserves the claim by induction on the number of splices. In particular prefix agreement applies **after** splicing. The proof even permits a fresh reference per block. A different reference per pass would invalidate the changed-bit argument.

## Verification boundary

[Prefix.lean](Prefix.lean) uses Lean 4.19.0 and `Std`. The declaration `pack_eq` verifies binary chunk decoding for equal position lists. `Assembly.shifted` proves constancy of the donor on a shifted pass. `Assembly.supplied` and `Assembly.canonical` prove the observed-frame and excursion conclusions from read, time, coverage and seam hypotheses. `compose` lifts these to all labels for arbitrary deterministic transitions and varying bank layouts. Checked with `lean -t 0 -DwarningAsError=true PATH/Prefix.lean` from `lean/`. All five axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The passage from individual machine steps to the pass hypotheses, the history and whole-configuration properties, and the resource counts above are by hand.
