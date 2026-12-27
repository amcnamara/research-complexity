# Which simulation theorem applies to a write-only stream?

The [direct construction](compose.md) resolves the composition question left open in [SCALE's fixed-output comparison](https://github.com/amcnamara/research-complexity/blob/f8d6801feb03ac658231f08659784d708477d615/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-stream/scale.md). This note isolates the translation from the older simulation theorem and gives a sufficient condition for a cheap implementation.

## The first failed transfer

[Dvir and Wigderson, Corollary 1.5, p. 295 and footnote 4](https://theoryofcomputing.org/articles/v006a012/v006a012.pdf#page=5) give quadratic simulation time from two real-time nondeterministic work tapes to one online nondeterministic work tape. There is also an input tape. Real time means consuming a symbol each step. Online here means the input is one-way. In the [Galil, Kannan and Szemerédi technical report, Problem 2, PDF p. 5](https://mice.cs.columbia.edu/getTechreport.php?format=pdf&techreportID=1086#page=5), the same convention is explicit. Their [Theorem 2 and Corollaries 2–4, PDF p. 6](https://mice.cs.columbia.edu/getTechreport.php?format=pdf&techreportID=1086#page=6) use a fixed language accepted by a two-tape real-time machine. In [Section 2, PDF pp. 11–12](https://mice.cs.columbia.edu/getTechreport.php?format=pdf&techreportID=1086#page=11) the query answers are **part of the input**. The recognizer tests their correctness. It need not output an answer at every query. A final decision is compatible with this use of the theorem.

| Resource | Two-tape source of the simulation theorem | Two-stage control |
|---|---|---|
| Who moves a head | One control can consult both work symbols | Each stage sees just its own work symbol and its current input |
| Communication | Joint transitions may use either observation immediately | Producer can append bits, with no observation of the consumer |
| Choices | The source may branch | Both stages are deterministic |
| Timing | One input symbol per source step | The primary example emits and consumes one bit per step, also allowing pauses in the fused machine |
| Output | The lower-bound use is language acceptance | One final bit |

The first missing step is to realize a hard two-tape computation through that channel. For instance, imagine a prefix carrying two privately retained bits on the respective work tapes. A joint transition can send a command to the first head based on the second symbol. An emulation using **the same local views** for the producer cannot do that when its own state, work and input symbols agree. A different coding could have saved the missing bit. This observation only rules out the literal simulation argument. It supplies no lower bound on alternative implementations. A worst-case lower bound on the larger family does not itself select a hard member of the restricted one.

## A valid indirect use of Corollary 1.5

There is a translation through **checking** an annotated run. It changes the input language and uses the availability of a nondeterministic one-tape simulator. It explains why an unrestricted theorem about composing deterministic stages would already be too strong.

Fix a real-time two-work-tape nondeterministic source machine $M$ with one transition per input letter. Encode a proposed path of length $n$ by $n$ constant-width binary records. A record supplies the input letter, the pre-state, the two read symbols and a transition choice including the post-state, writes and moves. All alphabets and choice lists are fixed for $M$. Require a legal initial and accepting final state, and consistent neighboring states. Finite control checks the syntax and the transition relation against the **claimed** reads. A fixed amount of marker work can be represented by extra records checked against a reserved symbol. Early halts can be padded by idle scans retaining the outcome. This coding does not cover a source with arbitrary unrecorded work after the marker.

Let test $A$ simulate the first head on a blank tape, checking its actual reads against the claims. Test $B$ does the same for the second head. Both can check finite-control consistency. Each simulation uses at most one tape step per complete record for its head, with the record buffered in finite control. A tape wall, if present, is checked locally. Require complete records, reject bad encodings and handle the empty run according to the start state. Both tests are deterministic linear time on all binary inputs. By induction the two simulations accept together precisely for an accepting path on the recorded input letters. Neither simulation needs the other work tape.

The producer copies all bits of a proposed path $z$ and appends $A(z)$. The consumer accepts precisely $`z\,1`$ with $B(z)=1$. It can hold one bit in reserve, processing it as data only when the next bit exists. It rejects an empty channel. Thus even the flag boundary needs no free length. On the raw input $x$, the implication is

```math
x\in L(M)
\quad\Longleftrightarrow\quad
\exists z\text{ with letters }x:\ B(z)\land A(z).
```

Suppose a fused **deterministic** decider for this pair takes time $t(l)$ on arbitrary encodings of length $l$. A nondeterministic machine with one work tape reading $x$ guesses each next record when needed, taking the actual next letter from $x$. It holds a constant buffer and cursor while the fused machine pauses on any bit. It advances the raw input once per record, checks the marker and never gives a new guess for a paused bit. If the fused computation halts early, drain the rest and complete the unused guesses. Its total simulation time is

```math
O_M\!\left(n+1+t(an+b)\right)
```

for fixed record width $a$ and fixed overhead $b$. No extra work head or output device is used by this simulator. Completeness follows by guessing a genuine run. Soundness follows because every accepted sequence certifies both local histories. In particular an $`o(l^2)`$ upper bound for every such deterministic composition would give the excluded subquadratic one-tape nondeterministic recognizer for the hard real-time language. This implication uses the recognition lower bound, without inferring a distribution over encoded paths or claiming hardness at every encoded length from an aggregate simulation statement.

The [direct proof](compose.md#an-ordered-graph-inside-the-first-row) instead takes the graph input from Corollary 5.4. It gives a specific binary language, a single family of hard distributions, the length-preserving involution, a result at all large lengths and the marker-only producer. It does not rely on a simulator being required to reproduce intermediate answers.

## When can the two times be added?

Take any total producer and decider as in [the streaming reduction model](https://github.com/amcnamara/research-complexity/blob/f8d6801feb03ac658231f08659784d708477d615/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-stream/cut.md#model). Include all setup and final work in their separate times $T_F$ and $T_D$. A transition emits at most a fixed number of bits. Run the producer until it supplies a batch or halts. Retain the batch in finite control. Run the consumer until it needs another input bit beyond the batch. A pause keeps the same bit. Supply a permanent marker only after production has finished and the batch is exhausted. Both virtual controls may suspend so the physical input remains stationary during consumer steps. Emission has no feedback and the consumer cannot observe time. Thus suspension changes neither computation. If necessary, drain the consumer after its decision without moving its head.

Mark the two head positions on separate tracks, with origins together. At each change of active stage let $\Delta_i$ be the distance between the two virtual heads at that moment. Then a single-work-tape implementation takes time

```math
O\!\left(1+T_F+T_D+\sum_i\Delta_i\right). \qquad (1)
```

A virtual step costs constant time, including moving its head mark. The control tracks the order of the two marks, updating it on meeting or departure from a shared cell. On a switch walk in the known direction until reaching the other mark. Blank cells on unused tracks model two initially blank tapes. Any wall or start marker can be recorded separately. No output queue, free pointer lookup or free reset is needed. There are at most $`2M+O(1)`$ switches on $M$ output bits, even if their emission times are irregular. The argument permits a whole-stream delay.

In particular, bounded separation **at switches only** suffices for additive time, as does $`\sum_i\Delta_i=O(T_F+T_D)`$. For example, if both stages scan their own work tracks in the same direction by one cell per channel symbol, they can make arbitrarily long sweeps between exchanges provided each returns in time and position for the next handoff. With a finite-state consumer, its state and paused symbol fit in the producer's control, with the same additive bound regardless of producer motion.

For the concrete scans in [the obstruction](compose.md), consider a switch after a complete token in the final quarter of layer one of the first row. The producer is at least $3m/4$ cells from its origin. Page one contains only edges internal to that layer at those positions. Outstanding pushes must be popped in the remaining at most $m/4$ tokens, so the consumer is at most $m/4$ cells from its origin. A pending pop already moved its head left. There are linearly many such separated exchanges. Thus (1) charges quadratic travel for this implementation. This calculation alone would leave other implementations open. The ordered-record lower bound charges those too.

Even for two linear scans with exactly one bit crossing at every step, the simulator in (1) requires a bound on the relative positions or another way to maintain both stores cheaply. The [small-catalogue movement exclusion](https://github.com/amcnamara/research-complexity/blob/f8d6801feb03ac658231f08659784d708477d615/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-stream/travel.md) addresses the producer itself. This additional cost concerns the **composite decision**, even for a producer with a large image. It rules out treating addition of times as a general closure rule when estimating a reduction budget. A specific reduction could still carry an inexpensive implementation or admit a different direct decision procedure.
