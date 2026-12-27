# Two heads with a checked square-root distance cap

**Confirmed for the frozen statement.** Given a finite-tape machine $M$ as in the assignment, one effectively constructed deterministic one-way two-head automaton $A$ suffices at every bound. In the schedule below the maximum separation is exactly $`2b(t+1)`$ on a history of $t$ steps, attained when the front head reaches the right endmarker. This gives the requested bound with slack, including at $t=0$.

This CHECK is linked to `logic-syntax` under `syntax`. The sole review target is [the launch argument through line 37](https://github.com/amcnamara/research-complexity/blob/799d9e9d8cf77f11fb5fb9f94508e085781276d3/programs/uniformity-logic/TWO-HEADS.md#L5-L37). The earlier path CHECK exposed me to the flag encoding, program summaries, general history technique and proposed failure modes. I froze the splice and bit-position tests before seeing the two-head proof or implementation. After freezing I also saw the supervisor's startup discussion while locating the launch revision. This verdict excludes the logarithmic case, later variants and any promise on rejected runs.

## Can the tracks silently choose different transitions?

Consider two initially blank tapes with blank symbol 0. From the initial state on two blanks, the machine can keep moving the heads apart by one cell each, writing blanks. It can instead enter a test state in either of two ways. One choice writes two ones and stays on both tapes. The other writes two zeros and moves both heads outward. The test state accepts in one more step only on the scanned tuple $`(1,0)`$. The machine never accepts. Splicing the first tape of one choice to the second tape of the other would make it accept, even with the heads arbitrarily far apart.

The pinned construction passes this test. Each old row carries **one whole transition**. A fixed finite register holds that transition, including source and target states, all required reads, writes and displacements. Check its repetition in every old cell. Track by track, require exactly one old head and test the read at that head against the corresponding component of the stored tuple. No simultaneous access to distant cells is needed. The hybrid either changes its annotation across the row or disagrees with one of the specified updates. An inconsistent read found late rejects the entire word.

## A schedule with no delimiter lookahead

Encode each symbol, including the delimiter, by an injective fixed-width code of $b\ge1$ bits. A cell records each symbol and head bit, plus a repeated state and action or final stop tag. Choose $b$ large enough for the finite product alphabet and delimiter. The table and all register ranges below are computable from $M$ alone. Reject unused codes and a marker reached mid-block.

Both heads move once off the left marker. The front head alone checks the initial single cell and delimiter, leaving the rear at the first bit. Require blank tapes, heads at the origin and the initial state. At every completed row, including this one, a stop tag requires an accepting state and the front head on the right marker. A continuation requires another row and an action legal under the machine's halting convention. Thus the initial state can give a zero-step history, and extra bits after a stop fail immediately.

At the start of a comparison the rear points to the old row and the front to its proposed successor. Use these moves.

1. Advance the front alone through one new cell, the extra left cell.
2. Read one block under each head in lockstep. The front block must be a cell. If the rear block is a cell, the front block is its aligned mate. Repeat until the rear reads the delimiter. During that same block the front reads the extra right cell.
3. Read one delimiter with the front alone. The rear now starts the row just validated. The front sees either the next row or the endmarker.

The decision in step 2 is made **after** both blocks have been read. There is no rewind, collision test or prior knowledge of a row width. Missing cells force a premature delimiter or endmarker and extra cells fail step 3. Starting with width one, this enforces $`2i+1`$ cells in row $i$.

For the update, pad the old row on both sides with unmarked blanks. At column $x$ each track keeps its old symbol unless marked, in which case it takes the specified write. With displacement $`u\in\{-1,0,1\}`$, the new head bit equals the old head bit at $`x-u`$. Save one pending new cell until the old right neighbor arrives. The first old cell suffices to check the extra left one. At the old delimiter use blanks for the two remaining exterior positions to finish the last common cell and the extra right one. This also works for a one-cell old row. Require the successor state and uniform new annotations. Every old head moves to exactly one in-range position, so the new marks are unique. One-sided tapes can carry a persistent origin bit initialized in the first cell, copied on aligned cells and false in the extensions. Enforce the machine's boundary rule at the marked cell, encoding the actual displacement in the repeated action if needed.

All delays involve fixed-size registers. Checks at block boundaries can be folded into finite control, with a final marker inspection. Every reading tick advances the front, so the schedule cannot repeat a nonterminal configuration. Induction now reconstructs a genuine run from any accepted word, with the last row accepting. Conversely recording the actual choices of any accepting run yields a word passing every test.

## Length and distance

Number the left marker 0. After row $t$, front and rear are at

```math
1+F_M(t),\qquad 1+bt(t+1),\qquad F_M(t)=b\sum_{i=0}^{t}(2i+2)=b(t+1)(t+2).
```

Indeed the front reads every bit, and the rear reads exactly the preceding rows. During a comparison from row $i$, the successive phases use $b$ front-only ticks, $`b(2i+2)`$ joint ticks, then $b$ front-only ticks. Thus the separation never decreases. The final front position is the right marker itself. Since $`b\ge1`$, the length is at least $`(t+1)^2`$ and

```math
2b(t+1)\le b(2t+8)\le 10b\left\lceil\sqrt{F_M(t)+1}\right\rceil .
```

Every accepting history passes the external check with $c=10b$. Filtering cannot introduce acceptances. Strict growth of $`F_M`$ gives $`F_M(t)\le F_M(n)`$ exactly when $`t\le n`$. In particular there is no padding interval that could admit a longer computation early.

## From words to paths

For an arbitrary description $`(A,c)`$ and word length $\ell$, charge the cap to that length, even when the supplied unary bound $L$ is larger. Simulate on the word and its two markers. Check the gap initially and after each move, including entry to a terminal state. With $q$ states there are at most $`q(\ell+2)^2`$ configurations. A repeated nonterminal configuration on the same input forces a loop by determinism. A counter outside the automaton suffices. Use $`1+\lfloor\sqrt{\ell}\rfloor`$ for the ceiling of $`\sqrt{\ell+1}`$, with integer arithmetic. This gives an effective polynomial clock per fixed description.

Require the entire digraph to be one directed path of positive even order by traversing from its unique source and checking the full arc relation. For $`2(1+\ell)`$ vertices, compare the names in each successive pair. In pair $i$ starting at $i=1$, assign $`2i-1,2i`$ in either order to realize the prescribed bit. A counted word then gives different outputs by swapping just the enable pair. Conversely a disagreement includes a true answer and hence such a word. This includes $\ell=0$ on two vertices. Off-model inputs are uniformly zero. The size cutoff $`2(1+L)`$ therefore represents exactly the stated existence test.

## Uniformity in both directions

The review relies on the published equivalence in [Chen and Flum, *A Parameterized Halting Problem* (2012), Theorem 34, items 1–2](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31). Their [machine convention and section 2.1](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=5) use one deterministic decision algorithm, machine size as parameter, and an exponent with no computability requirement in $`\mathrm{XP}_{\mathrm{uni}}`$. Their [section 4](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=9) requires a polynomial-time proof translation preserving the output formula for each competing system.

**Existence checker implies p-optimality.** Compile the supplied machine once, write $`F_M(n)`$ in unary, run the proposed checker and **complement** its answer. The published yes case is absence of any acceptance through $n$ on empty input. The source's machines are covered, including the convention that the state sequence determines the choices. The reduction preserves actual steps for these machines. Compilation has fixed cost per description and the length map is quadratic. Over finitely many machine codes of a given size, take the maximum of the resulting polynomial degrees and absorb their constants by increasing the exponent on input size at least two. Handle smaller inputs separately. One deterministic algorithm therefore meets the published bound without computing the maximum.

**P-optimality implies an existence checker.** The pinned route uses [Chen and Flum, *On p-Optimal Proof Systems and Logics for PTIME* (2010), Definition 5(b), equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). With the computable evaluation clock, the ordered least fixed-point simulation can use tuples of sufficient fixed arity for time and tape positions, initialized from the ordered adjacency relation. Handle a singleton by a fixed false case. Thus one sentence per description suffices. On the empty-relation structure of size $`2(1+L)`$, the disjunction of model checks for the sentence and its syntactic negation tests invariance through the bound. Complement that result for disagreement.

An independent check uses Theorem 34 alone. Make an empty-input nondeterministic machine guess a finite word bit by bit with an explicit stop choice and accept exactly on counted words. Separate choice states can record which bit was guessed. This single machine depends on $`(A,c)`$ alone. Compute a polynomial upper clock $`p(L+1)`$ for guessing and testing any word through $L$ using the configuration bound above. Ask the published halting test at that unary time. If it rules out short accepting branches, return no. Otherwise there is **some** counted word, possibly longer than $L$. Enumerate words in increasing length until the first counted one and compare its length to $L$. This branch terminates whenever reached. For each fixed nonempty language the search cost is constant in $L$, and for an empty language the branch is unreachable. This uses the finite-threshold argument of [Chen and Flum, Proposition 6](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=8). Treating a fast accepting branch as direct evidence for the requested length would lack justification.

Neither direction decides whether a p-optimal system exists.

## Verification and attribution

[trace.py](trace.py) implements a finite-control check for the adversarial two-track family using seven-bit blocks. Only the input driver records positions and peak. In 18 hybrid tests, erasing transition annotations left exactly the two individual projections of legal controls. The verifier rejected every hybrid, 12 wrong read tuples and 2,008 edits including strict prefixes, appended bits, bit flips, deleted blocks and inserted delimiters. Fourteen valid traces passed with the predicted peak, including separate zero-step and one-step starts. These are finite checks.

[Lag.lean](Lag.lean) models the successful schedule by one Boolean per tick indicating whether the rear moves too. `HeadTrace.ends` gives both positions. `peak` and `prefix_lag` prove the final separation and the bound for every prefix. `ceiling` and `cutoff` prove the integer square-root convention and inclusive length comparison. Constructing the automaton, validating history semantics and applying the external theorems are hand arguments.

Replay from the repository root with Lean 4.19.0 and built Mathlib v4.19.0 (`c44e0c8ee63ca166450922a373c7409c5d26b00b`). The paths shown are those used for the check.

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-heads
python3 "$d/trace.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Lag.lean"
)
```

Both passed. `#print axioms` reported `propext` and `Quot.sound` for all five theorems, with `Classical.choice` also used by `prefix_lag` and `ceiling`.

[Holzer, Kutrib and Malcher, Example 9 (EPTCS 1, 2009)](https://arxiv.org/pdf/0906.3051v1#page=5) already compare adjacent configurations with two one-way heads. Their setup uses a deterministic single tape and technical restrictions on the number of moves. The argument here checks simultaneous nondeterministic track updates, all run lengths, fixed binary coding and a per-word distance bound directly. I checked the program index and offline title and citation records for the published papers and available preprint identifiers. Coverage is partial (S2AG CS v2, 2026-11-10, arXiv metadata through 2026-12-25). The references establish precedent. Priority for the exact restriction remains open.
