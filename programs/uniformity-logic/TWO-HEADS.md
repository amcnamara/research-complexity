# A distance restriction on two reading heads

**Status.** Candidate synthesis for SYNTAX and CLOCK. Outside the opening review. The bounded-halting equivalence and the basic two-head technique are prior work. The size calibration and distance comparison below are hand arguments. Priority remains open.

## One concrete target

Take a labelled directed path on $2(1+\ell)$ vertices. Read the comparisons of successive disjoint pairs in path order as in the [path encoding](BASELINE.md). The first bit enables the output and the other $\ell$ bits form a word $w$. Output 1 precisely if enabled and $A$ accepts $w$. Return zero on every other structure. Here $A$ is a deterministic one-way two-head finite automaton over bits, with endmarkers, pauses and no external storage. A fixed state with a fixed pair of head positions repeating forever counts as rejection. The heads may take different steps.

Every word is realizable with either flag. Thus a labelling disagreement on some path through size $2(1+L)$ is equivalent to acceptance of some word of length at most $L$. This is a **bounded** existence test with a unary bound, with one algorithm required to run in polynomial time per fixed $A$.

Consider the total variant with input $(A,c,1^L)$, $c$ a positive integer. A word counts only when its run accepts and the distance between the heads never exceeds $c\lceil\sqrt{\ell+1}\rceil$. Use the same rule in the path evaluator. The polynomial can depend on $(A,c)$. The following two implications would make this variant equivalent to p-optimality for TAUT.

### From proof translation to a checker

By [Chen and Flum, Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5), a p-optimal system gives the bounded order inspector in [STATE.md](STATE.md). For fixed $(A,c)$ the ordered path evaluation above is effective polynomial time. Parse the relation, use the auxiliary order for the comparisons, and simulate at most the number of configurations plus one, checking the distance throughout. There are at most the number of states times $(\ell+2)^2$ configurations. Reject malformed paths for every order. Compile that ordered evaluation to least fixed-point logic by the effective ordered polynomial-time capture construction. The vocabulary and sentence are independent of $L$. Inspect through $2(1+L)$. This uses invariance over all input structures, with invalid structures uniformly rejected.

### From a checker to bounded halting

Use [Chen and Flum, Theorem 34](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31). Their yes answer means every accepting computation on empty input takes more than $n$ steps. Complement the answer of our existence test. It suffices to compile a fixed nondeterministic machine $M$ to one fixed $(A,c)$ with a strictly increasing polynomial length for a run of exactly $t$ steps. The unary bound is then that polynomial at $n$.

The starting point is [Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051#page=5). Use a constant-width binary code of $b$ bits per symbol, including the row delimiter. Row $i$ has one cell per position from $-i$ through $i$ and a final delimiter. Each cell stores all tape tracks at that position, each with its own head mark. Repeat the state and a selected transition throughout the row. A final row instead contains a stop annotation and must be accepting. The alphabet depends on $M$ alone. One-sided tapes can mark the origin and enforce the prescribed boundary convention. Starting heads are at zero, and one step moves each by at most one position.

Require the initial row to contain the unique initial tape contents and head positions. When comparing two rows, check the following.

- Enforce one marker per track, constant annotations across each row, legality of the selected transition for the scanned symbols, and the claimed next state. All tracks, states and transitions have fixed finite alphabets.
- The new row has one extra cell at each end. Treat the previous exterior as blank and unmarked. Each new cell follows from a window of at most three previous cells and the selected transition. A bounded delay suffices for the right neighbor. Require the two delimiters in exactly the resulting alignment.
- Check that only the last row stops and that the word ends exactly there. Handle a one-row run by the initial and final tests together.

The leading head first crosses the single initial row, checking its exact length. With the lagging head at the start of row $i$ and the leader at row $i+1$, scan this pair, advancing the leader over the two extra cells. At the end both heads are positioned to check the next pair. Finite state suffices for the fixed code and window, and the repeated choice prevents mixing transitions in the same step. Reject invalid codes and incomplete rows.

The total length through time $t$ is

```math
F_M(t)=b\sum_{i=0}^{t}(2i+2)=b(t+1)(t+2).
```

For a valid encoding the distance during a comparison is at most the larger row length plus a constant number of code symbols. For instance, scan one new extra cell first, then the common cells in lockstep with a one-cell buffer, then the last extra cell and delimiters. Alternating the individual head moves adds at most one bit. A bound $b(2t+8)$ suffices. Taking $c=10b$ covers this on words of length $F_M(t)$. Invalid encodings cannot become valid by imposing the cap. Thus all accepting runs through time $n$ have encodings below the inclusive bound $F_M(n)$, and no longer run can create a spurious positive answer. The chosen constants never depend on $n$. This proves the proposed reduction subject to review of the encoding and the cited model matches.

## Why the smaller scale is different

Replace the distance cap by $c\lceil\log_2(\ell+2)\rceil$. Try every length up to $L$. At a fixed length search reachable configurations on all words nondeterministically chosen one bit at a time, using deterministic graph reachability. Store the control state, both positions and the substring from the leftmost head through the rightmost head, including the currently scanned symbols. When a new position is first reached, try either bit or the prescribed endmarker. Forget positions strictly behind both heads. Neither head can return to a forgotten position. Every graph path extends to a consistent word, and every valid accepting computation gives such a path. Repeated configurations need only be visited once in the reachability search.

There are at most $O(\lvert Q\rvert(\ell+2)^2 2^{c\lceil\log_2(\ell+2)\rceil+1})$ possibilities up to endmarker flags. This is polynomial per fixed description. Unused word positions can be filled arbitrarily. The algorithm charges all lengths and does not assume that an unbounded run necessarily halts.

## Next tests

1. Try to force a spurious history using inconsistent transition choices, end padding, an illegal simultaneous read, or one extra step fitting the shorter bound. Verify both directions using the precise published machine convention.
2. Separate a checked distance cap from a promise on every run. For a promised automaton the input may not include the constant. Determine which direction survives.
3. Reduce the distance by padding only if the automaton can verify the padding and the time bound remains polynomial per fixed machine. The effect on the admissible exponent is the reason to investigate this range.
4. A fast boundary test at one scale or a proof of equivalence at another leaves the existence of the full inspector unresolved. The head-distance cap here concerns an evaluator reading a comparison word. It gives no work-tape lower bound for the other program.

[Small-instance checks](heads.py) · [Attribution](LITERATURE.md)
