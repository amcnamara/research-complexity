# Verified padding for two heads at every fixed positive power

**CLOCK · candidate for [clock](../../../../../../OBLIGATIONS.md).** For every fixed integer $`d\ge 2`$, a bound of $`\lfloor\ell^{1/d}\rfloor`$ on the distance between two heads on a word of length $`\ell`$ suffices for the unary halting comparison. The constructed automaton meets the bound **on every input**, even an incomplete history. The construction uses a verified counter between successive simulated steps. The number of bits for a run of $t$ steps is $`\Theta_{M,d}((t+1)^d)`$. The degree is necessary for this scan at this distance.

Two ways of asking about accepted lengths yield different equivalence statements. Both take a unary bound and use the same automaton for every bound.

| Question about accepted words | Existence of a single deterministic checker polynomial per fixed automaton |
|---|---|
| Some length at most $L$ | Equivalent to a p-optimal propositional proof system for TAUT |
| Length exactly $L$ | Equivalent to $`\mathrm E=\mathrm{NE}`$, even if one starts with a separate polynomial algorithm per automaton |

These are equivalences, with no assertion that either condition holds or that they differ in truth value. The input model and proof dependencies below matter. In particular the row interface is a published project candidate awaiting independent review. The clock argument is a hand proof supported by Lean checks of the [clock](Clock.lean) and [counter](Counter.lean), [finite controls](padding.py) and a [test with the published row program](interface.py). A [separate criterion](caps.md) treats irregular caps and gives an example where the all-input promise forces synchronous motion while the checked version retains both reductions.

## Inputs and the row interface

Use a deterministic one-way two-head automaton on one immutable binary word, finite control, endmarkers, simultaneous moves of zero or one cell per head, and no position or coincidence test. Both heads start on the left marker. A move past the right marker stays there. Include both markers and terminal configurations in the distance test. A loop rejects. In the **checked** problem only words meeting the cap throughout their run count. In the **promise** problem the given automaton already respects it on every word. Treat $d$ as fixed in each problem.

Let $M$ be a finite-branching nondeterministic multitape machine on empty input, with a fixed finite alphabet, one head per tape, and one joint read, write and unit move or stay per transition. Time counts transitions. Let $`S_M`$ be the set of times of legal accepting stops, allowing zero. Respect forced halts. For a source convention in which accepting means entering a halting state, keep only those stops and no further transitions there. No change of tape model or time scale is needed.

Use [the SYNTAX row scan](../logic-syntax/rows.md) at `8fbddf57e266da9570d301865d710ef3ff69ec3d`, sections “Model and compiler” and “A scan that needs no row counter”. Here are the precise inputs to the padding argument.

* Logical row $i$ has $`r_i=2(i+1)`$ blocks, including a final delimiter. The other blocks give tape cells from $`-i`$ to $i$, marks and the same joint transition or accepting STOP tag. An initial check consumes two blocks with the leader alone.
* After a check the trailer is at the start of the validated row and the leader is just past its delimiter. A transition check consumes one new cell with the leader, then a pair of blocks per old block through the **old** delimiter, then the new delimiter with the leader. All paired reads move in lockstep. A malformed input can cause early rejection, never an unbounded search ahead. The data check is necessary and sufficient for one legal step.
* Retain the tag of each validated row. Separate the check that STOP is legal from the check for physical EOF. Defer EOF until the last copy of the STOP row. A transition is permitted only from the last copy of a non-STOP row.

The first two items are the imported local verifier. The third is the change to its control. In the [unmodified calculation](../../../../../../TWO-HEADS.md) at `8f1243b20475564124ce5ec3b8fdce1a4ebe93e6`, with $`b_0`$ data bits per block, the inclusive word cutoff is $`F_M(n)=b_0(n+1)(n+2)`$, since it sums $`b_0r_i`$ through row $n$. The first longer run costs an additional $`2b_0(n+2)`$ bits. We change both the block width and the repetition count.

## A finite-state clock on copies of one row

Fix the following constants **before** reading any bound.

```math
k=d-2,\qquad b=b_0+k,\qquad C=(16b)^d .
```

Every block now contains its data code and $k$ marker bits, including on the delimiter. Use a header of exactly $C$ zero bits read synchronously by both heads, starting together. Then the trailer waits while the leader validates the first row. A header position, a cycle number below $C$, and registers for a bounded number of blocks can all be expanded into finite states. The large constant costs description size and unary output. It is independent of $n$.

For a row of width $r$, number the columns from zero through $`r-1`$. Each marker track has exactly one set bit. Its position is one digit in base $r$. Track zero is least significant. In the first copy of the row every marker is in column zero. Require the data projection, including the tag and delimiter, to be identical in successive copies of this logical row. Run the digit counter from all zero to all $`r-1`$ exactly $C$ times. The cycle number in control serves as the high digit. With no tracks, a cycle is a single copy.

No head needs to know $r$. Save the marker mask of the delimiter when the leader finishes a copy. This gives precisely the digits at their last position. The next action is determined before either head starts the next comparison.

1. If some digit is short of its last position, take the least such digit. Reset lower digits to column zero, shift that digit one column right and keep higher digits unchanged. The new bit of a shifted track is zero at the first column and thereafter the preceding old bit. A reset uses just a first-column flag. Copy the other bits in lockstep. Check through the simultaneous delimiters.
2. If every digit is last and another cycle remains, increment the cycle number and require the all-zero digit vector in the next copy, still with identical data.
3. If every digit is last in the last cycle, require immediate EOF for STOP. Otherwise compare against the first copy of the next logical row using the transition check. Require all digits reset there and restart the cycle count.

The immutable old copy has already passed validation. The prescribed new bits therefore preserve one marker per track, including shifts onto the delimiter. They also fix the width of every copy. A first copy made by growth has exactly two additional blocks. Each successful comparison restores the two head positions needed for the next one. Reject a missing block, bad code, wrong marker, wrong tag, shifted delimiter, early EOF or trailing bit. Draining the trailer after a successful EOF check can only decrease the distance.

For a cycle number $`0\le j\lt C`$ and digit positions $`a_u`$, the rank is

```math
j r^k+\sum_{u=0}^{k-1} a_u r^u .
```

The first rank is zero. A within-group comparison increases rank by one, including a carry to the cycle number. Only rank $`Cr^k-1`$ permits a group boundary. Every smaller rank has a successor. Thus exactly $`Cr^k`$ copies are possible and required. Even deleting a complete cycle of repeated data leaves the state expecting more copies. This is the claim `InterleavedCounter.exact_copies` after the column checks. Induction on the groups now gives both directions. Projecting an accepting word to one data row per group gives a legal accepting run. Conversely every legal accepting run has a complete expansion.

## Length and distance, including rejecting prefixes

The resulting automaton $`A_{M,d}`$ has accepted length set $`\{G(t):t\in S_M\}`$, where

```math
\begin{aligned}
G(t)&=C+Cb\sum_{s=1}^{t+1}(2s)^{d-1},\\[0pt]
G(n+1)-G(n)&=Cb(2n+4)^{d-1}\gt0,\\[0pt]
G(t)&\le (C+Cb\,2^{d-1})(t+1)^d .
\end{aligned}
```

Indeed, each group contributes $`br\cdot Cr^{d-2}`$ bits. In particular $`G(0)=C+Cb\,2^{d-1}`$ includes a whole initial group even for immediate acceptance.

Let $g$ be the gap at any instant and $m$ the number of word bits already crossed by the leader. During the header $`g=0`$. During the first attempted row use $`i=0`$. During later comparisons use the index $i$ of the validated old row. Even before a malformed comparison, the complete groups strictly before $i$ have already passed, so

```math
m\ \ge\ P_i=C+Cb\sum_{s=1}^{i}(2s)^{d-1}.
```

On a copy the gap stays $`br_i`$. On growth the two leader-only reads add at most $`2b`$ in total, because the old delimiter ends the paired reads. Partial blocks cannot increase this allowance. The first attempted row adds at most $`2b`$. Thus $`g\le 8b(i+1)`$ suffices in all cases, including arrival at a marker. Hold the heads still on rejection.

For $`d\ge 2`$, $`s^d-(s-1)^d\le d s^{d-1}\le (2s)^{d-1}`$. Summing gives $`P_i\ge C i^d`$. When $`i\ge 1`$, use $`8b(i+1)\le 16bi`$. When $`i=0`$, the header alone covers $`(8b)^d`$. Consequently

```math
g^d\le m\le\ell
```

throughout every run. This proves the unit bound even with rounding down. Padding only the end would leave the early gap exposed to truncation. For example, stopping immediately after an unpadded first row can give $`g=\ell=2b`$.

The actual peak on a valid encoding is $`2b(t+1)`$, reached as the leader finishes the first copy of the final row. Any padding retaining such a linear gap and enforcing $`g^d\le\ell`$ needs $`\Omega(t^d)`$ bits. This matches the degree above. More generally, if a fixed scan must realize arbitrarily late stops with linear gap, a cap $`f(\ell)=\ell^{o(1)}`$ cannot work at polynomial length. For any fixed positive degree $q$ and $`\ell=O((t+1)^q)`$, eventually $`f(\ell)\le\ell^{1/(2q)}=O(\sqrt{t+1})`$ for growing lengths. One machine can loop nondeterministically before stopping. This obstruction requires preservation of unboundedly many times for that machine. A reduction preserving only the first accepting time, or a scan with a different gap, need not have this property.

## Which problems reduce to which?

Write $`W(A,L)`$ for a qualifying word of length at most $L$ and $`X(A,L)`$ for one of length exactly $L$. The same fixed output of the compiler gives, for all $`n\ge0`$,

```math
\begin{aligned}
W(A_{M,d},G(n)) &\iff \exists t\in S_M,\ t\le n,\\[0pt]
\neg W(A_{M,d},G(n)) &\iff \forall t\in S_M,\ t\gt n,\\[0pt]
X(A_{M,d},G(n)) &\iff n\in S_M .
\end{aligned}
```

These follow from the length set and the positive first difference. The second line includes $`S_M=\varnothing`$ and is the YES polarity in [Chen and Flum, pp. 3–6 and Theorem 34](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31). The first is the inclusive YES polarity in [Chen, Müller and Yokoyama, pp. 1–2](https://arxiv.org/pdf/2211.06121v1#page=1). Deterministic answers can be complemented at constant extra cost. An equality query is different. For instance $`S_M=\{1\}`$ and $`S_M=\{1,2\}`$ have identical inclusive answers for every cutoff, yet differ at time two. Differencing consecutive inclusive answers detects only a first acceptance. This example concerns the answer sequence alone.

For paths, produce the flag and comparison word as in the [path construction](../../../../../../BASELINE.md) at `8f1243b20475564124ce5ec3b8fdce1a4ebe93e6`. Use the exact vertex map $`2(1+G(n))`$ in the three lines, respectively with bounded disagreement, bounded agreement and disagreement at that size. Every word occurs with either flag by assigning successive pairs of labels in the specified orientations. A true answer can be disabled by exchanging names 1 and 2 in the first pair. Conversely any disagreement needs a true answer. Return zero on all nonpaths, odd sizes and the empty input. This makes the vertex version equivalent to the word version. For a vertex cutoff $v$ below two there is no disagreement, and for larger cutoffs use $`\lfloor v/2\rfloor-1`$ as the word cutoff. Odd exact sizes always fail.

### Direct return clock

The converse can be proved without obtaining a time exponent from a hypothetical inspector. For an arbitrary automaton, a deterministic **word verifier** has an effective polynomial clock. Simulate it on the given word through at most $`\lvert Q\rvert(m+2)^2+1`$ configurations for length $m$, where $Q$ is the state set. Check the distance, including terminals, by integer powers. Repetition precludes eventual acceptance. Finite tape scans, comparisons and multiplication have explicit polynomial bounds for fixed $d$. For the promise variant use the uncapped simulation, which remains clocked even off promise. More generally take a fixed verifier with known bound $`a(m+2)^h`$, $`a\ge1`$, including input handling. The simulation below also works for a clocked nondeterministic verifier, using its own choices.

Compile one nondeterministic machine $N$ on empty input. On a branch guessing a word of length $m$, put $`r=m+2`$. Use a private input tape, the verifier’s work tapes and $h$ timing tapes. Its input head starts the verification phase on the left marker. All work tapes remain blank during setup. All moves below take one joint transition. Heads may stay.

1. Write left markers and advance. For each guessed bit write that bit on the input tape and a unary mark on each timing tape, then advance. Instead of another bit, write right markers and stay. Move the input and timing heads back to the left markers and take one stationary entry transition there. This takes $`1+m+1+(m+1)+1=2r`$ ticks. A branch that never ends its guess never accepts.
2. Run the verifier on separate tracks for the following number of ticks, retaining any terminal answer and idling after it. The bottom timer takes $a$ stationary timing ticks. Each higher level uses one more timing tape, initially on its left marker. At each of its $r$ positions, run the lower timer and spend one tick advancing or switching to rewind at the right marker. Rewind in $`r-1`$ moves and spend one tick on the left marker to return. Every timer finishes with its timing heads reset. The nesting is finite and inlined into control. Each tick also performs a verifier step or an idle step.
3. Spend one transition releasing the saved decision. No earlier machine state is accepting.

The exact step counts, including when $`m=0`$, are

```math
T_0(r)=a,\qquad T_{j+1}(r)=r(T_j(r)+2),\qquad
H(m)=2r+T_h(r)+1 .
```

Thus $`T_h(r)\ge ar^h`$, and $H$ is a strictly increasing polynomial effectively obtained from the verifier. A timeout may reject and is unreachable under the stated clock. Each finite accepting branch costs exactly $`H(m)`$. Any nondeterministic actions that need distinct successor states can use finitely many tagged copies of the target state with the same future instructions. This needs no additional transition.

It follows that $`W(A,L)`$ is acceptance of $N$ by $`H(L)`$, while $`X(A,L)`$ is acceptance of $N$ **at** $`H(L)`$. For the negative polarity simply take absence. This gives a return for the same machine convention and explicit unary maps in both directions. It spells out a standard exact timing step used by [Chen and Flum on pp. 11–12 and 20](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=11).

### Uniformity and the two consequences

The inspector requirement is one computable deterministic algorithm $I$ with

```math
\forall D\ \exists B_D,e_D\ \forall L\qquad
\mathrm{time}_I(D,1^L)\le B_D(L+2)^{e_D}.
```

Here $D$ denotes the fixed description, restricted to the promised domain where applicable. Compiling on each invocation costs a computable amount depending only on the source description. Compute $G$ by adding its displayed terms and writing the result in unary. The arithmetic uses $`O_{M,d}(\log(n+2))`$ bits per integer and the output has polynomial length. For fixed $M,d$, the one inspector call has cost $`O_{M,d}((n+2)^{d e_{A_{M,d}}})`$. In reverse the effective polynomial $H$ composes in the same way. No computation of $`e_D`$ occurs. For a parameter equal to description length take a finite maximum of the necessary bounds at that length, absorbing constants into the exponent with input size at least two. This gives the uniform XP convention of the cited Theorem 34, which allows a noncomputable bounding function.

Making a new description for each $n$ loses control of the exponent and constants. Writing superpolynomially many unary symbols on a fixed slice also breaks the reduction. Neither occurs here. For any fixed positive rational $`\alpha`$, choose a fixed integer $`d\ge 2`$ with $`1/d\le\alpha`$. The same proof applies to the checked cap $`\lfloor \ell^\alpha\rfloor`$, using integer powers in the reverse verifier. It also covers $`c\lceil(\ell+1)^{1/d}\rceil`$ with a supplied positive integer $c$ by emitting $`c=1`$, or an all-input promise with an unspecified multiplier by ignoring the multiplier in the reverse simulation. Nothing licenses a degree that grows with the unary bound.

**Inclusive consequence.** The two clock maps and [Chen and Flum, Theorem 34, items 1 and 2](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31) give the first line of the table. Their proof simulation is polynomial-time translation for each competing system, beyond a length bound alone. For the [full order inspector](../../../../../../STATE.md) the link is [Chen and Flum, Definition 6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). Test the sentence and its negation on an empty-relation structure at the bound and take the disjunction. In reverse, inspect then evaluate on one order. This uses all smaller sizes and one algorithm polynomial per fixed sentence. For any one automaton alone, hardwiring its least qualifying length or the absence of one would already solve its inclusive slice.

**Exact consequence.** A single first acceptance cannot answer all equality queries. Here $`\mathrm{E}`$ and $`\mathrm{NE}`$ refer to deterministic and nondeterministic time $`2^{O(n)}`$, respectively. Compare [Chen, Müller and Yokoyama, Theorem 3.7 and the proof after it](https://arxiv.org/pdf/2211.06121v1#page=10). Their theorem concerns fixed-parameter tractability of exact halting. Here is the argument for our quantifiers.

* For a language in $`\mathrm{NE}`$ on binary strings, encode $x$ by the positive integer $m$ whose binary digits are a leading one followed by $x$. A fixed nondeterministic verifier on a guessed word of length $m$ ignores the bits, reconstructs $x$ from $m$, and runs the given machine. Reject zero length. The time $`2^{O(|x|)}`$ is bounded by a known polynomial in $`m+2`$ after fixing a machine and witnessing time bound for this language. Apply the return timer and then the row compiler. The resulting **single** automaton for this language has a word at exactly $`G(H(m))`$ iff $x$ belongs to the language. Even a separate polynomial algorithm for that automaton yields deterministic time $`2^{O(|x|)}`$ including unary output. Thus $`\mathrm{NE}\subseteq\mathrm E`$.
* Conversely encode the explicit transition table and any supplied multiplier together as $D$, followed by $L$ in binary, using a self-delimiting pair of total length $`O(|D|+\log(L+2))`$. Guess $L$ bits and apply the word verifier. For a fixed power its time is polynomial in $`|D|+L+2`$ using direct table lookups or scans. This binary problem belongs to $`\mathrm{NE}`$. If $`\mathrm E=\mathrm{NE}`$, one deterministic algorithm takes $`2^{O(|D|)}(L+2)^{O(1)}`$ time after unary conversion. For the promise problem use the total uncapped verifier on all descriptions.

An exact inspector would give the bounded one by a loop over lengths. No reverse implication between the two existence statements follows here.

## Verification and failure controls

Run from the repository root with Python 3.12 or later and the toolchain pinned in `lean/lean-toolchain`.

```sh
run=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27
dir="$run/tickets/logic-clock"
(cd lean && "$HOME/.elan/bin/lean" "../$dir/Clock.lean" &&
  "$HOME/.elan/bin/lean" "../$dir/Counter.lean" &&
  "$HOME/.elan/bin/lean" "../$dir/Envelope.lean")
python3 -B "$dir/padding.py"
python3 -B "$dir/interface.py"
node graph/github_math.cjs "$dir/clock.md" "$dir/caps.md"
node --test graph/test_markdown_math.cjs
```

[The interface control](interface.py) checks the hash of [SYNTAX rows.py](../logic-syntax/rows.py). If the sibling copy changes, select the exact input with these additional commands.

```sh
tmp=$(mktemp -d)
git show "8fbddf57e266da9570d301865d710ef3ff69ec3d:$run/tickets/logic-syntax/rows.py" > "$tmp/rows.py"
python3 -B "$dir/interface.py" "$tmp/rows.py"
```

* **Lean 4.19.0.** [Counter.lean](Counter.lean) proves `carry` and `exact_copies` for positions of validated markers, including the case of zero tracks. [Clock.lean](Clock.lean) uses $`p=d-1`$. It proves `paid_lag` assuming the prefix and local bounds, `polynomial`, `first_longer`, `reflects`, and the three transfers `inclusive`, `absence` and `exact_length` assuming the accepted length set. [Envelope.lean](Envelope.lean) checks the separate [cap criterion](caps.md) under its stated trace and growth hypotheses. The displayed `#print axioms` results use at most `propext` and `Quot.sound`. The automata, implementation of the marker tests, reverse machine, resource composition and external theorems remain outside Lean.
* **Count and bit controls.** [padding.py](padding.py) compares 5,630 carry transitions against independent tuple enumeration. A toy data projection distinguishes continuation, stop, delimiter and unused codes. At reduced constants it checks 32,766 words exhaustively through length 13 over two settings and 3,784 truncations, substitutions, insertions, deletions or copy edits. With the actual constants the quadratic and cubic examples have lengths 25,600 and 6,746,112, both at peak gap 12. It separately matches 100 timer schedules to the expanded polynomial, including zero-length guesses and rewinds.
* **Composition with the row verifier.** [interface.py](interface.py) keeps the SYNTAX transition program unchanged. Its driver verifies all remaining copies after a first-copy delimiter, before the next read or EOF test. At reduced counts, four depths cover an immediate accepting stop, a stationary move, four misplaced successor marks and 32 hostile edits. Instrumentation measures positions and checks the cap on the full-scale examples. No position is available to the finite control.
* **First longer run.** In the full cubic interface test the machine can accept only after one stationary move. Here $`b_0=3`$, $`b=4`$, $`C=262144`$, $`G(0)=4456448`$ and $`G(1)=21233664`$. The genuine peak is 16. Keeping the header but requiring only one cycle in each group produces a word of length 262,224. It passes the weakened check **including** the cubic distance test and would falsely witness acceptance by time zero if used with the original cutoff. The proper verifier rejects it, rejects the genuine word truncated at the smaller bound and accepts the full word. The numerical experiment exercises the interface and does not enumerate the compiled state table.

## Attribution and remaining decision

* The external equivalences used here are the published Chen–Flum results. The locators are from the 2012 [Fellows volume](https://doi.org/10.1007/978-3-642-30891-8_17) author PDF `3hal-fel.pdf` (SHA-256 `e5950fcb7eccfed88813ca1ccf12a0f27a1e8cc02b16940d72936d3d9f40bf81`) and the 2010 [ICALP](https://doi.org/10.1007/978-3-642-14162-1_27) author PDF `enum.pdf` (`176cdf2a95d5563b1a803d353252e23d43498e75f9f1cdba8ce17bed461ada40`). The authors explicitly discuss robustness of the parameterized problem to tape and branching conventions on p. 4 of the former. The exact maps here use the specified multitape convention throughout. The related [2012 JACM article](https://doi.org/10.1145/2339123.2339124) was traced bibliographically. The author link for that revision was unavailable. No theorem numbering is transferred between versions.
* [Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051v1#page=5) (EPTCS, 2009) already compare adjacent configurations. [Ibarra and Tran, section 7, Theorems 14 and 16](https://doi.org/10.1016/j.tcs.2012.04.006) (TCS, 2012, [author text](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata)) already use growing configurations to study all-input synchronization by a constant. The project’s SYNTAX result already treats the square-root promise. The present calculation adds verified interleaving, the prefix estimate at every fixed root and its cost for a linear-gap scan.
* The exact-halting comparison follows the fixed-machine idea of [Chen, Müller and Yokoyama, Theorem 3.7, proof of Theorem 1.2 and Remark 3.8](https://arxiv.org/pdf/2211.06121v1#page=10), arXiv v1, 11 November 2022, [published version](https://doi.org/10.1017/jsl.2024.44). Their low-depth equivalence concerns another inspector resource. The exact-word application here uses ordinary deterministic running time.
* The project index and academic graph were checked under head distance, multihead synchronization, and parameterized halting, including preprint and publication citation searches. Coverage includes S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref–arXiv of July 2026 and arXiv 316 with changes through 25 December 2026. Some early reference lists were empty. The local historical index reported staleness. Priority remains open.

**Decision.** Subject to the cited row interface, every fixed positive rational power preserves the clock comparison. Seek an independent review of the interface and the new all-input estimate before crediting the combined theorem. For a subpower cap, a decisive new input would be a different representation avoiding the linear gap, or a reduction justified solely for first acceptance. Growing the padding degree with the unary bound would forfeit the polynomial guarantee.
