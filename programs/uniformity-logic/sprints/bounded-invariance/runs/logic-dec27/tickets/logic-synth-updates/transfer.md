# What can be transferred without regenerating the stream?

## Conventions

For $j=3,4$ write $`A_j,J_j`$ for the [raw criteria](https://github.com/amcnamara/research-complexity/blob/eaf16b5b2cb201a035b41449038415792a0fe5f8/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-length/data.md#one-word-versus-every-word) with $`g_j(n)=L(n)^j`$. A blank nondeterministic machine gets the same two-way read-only word $x$ throughout, with no input $n$. An error through $n$ means an accepting halt at some actual $`s\le n`$ with at most $`cL(s)^2`$ visited cells per work tape, including origins and the last move. Query only $`|x|\le g_j(n)`$. $`A_j`$ asks for one nondeterministic recognizer of absence on the supplied word. It must be correct everywhere and have polynomial shortest accepting time per description, uniformly over words at **clean bounds**. A bound is clean when every allowed word is good there. $`J_j`$ recognizes cleanliness itself under the corresponding shortest-time convention. Horizons are unary. The first failure persists since the actual-time cap is unchanged.

Keep the [forward stream conventions](pages.md) and the [exact proof rules](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/interface.md#quantifiers). For comparison let $`B_j`$ be the external test requiring $t$ identical consecutive copies of one $`L(t)^j`$-bit word at custom length $`tL(t)^j`$, $`t\ge1`$. Let $D$ be full adjacent matching at the short width in [pages.md](pages.md). The latter permits arbitrary changes. These fixed predicates are polynomial-time decidable and are not free tests of a forward producer in the absence of the stated guard.

## Comparisons

```math
\begin{aligned}
\mathcal A_{B_j}&\iff A_j,\qquad \mathcal J_{B_j}\iff J_j,\\[0pt]
 A_4 &\Longrightarrow \mathcal A_Y\Longrightarrow A_3,\qquad
 \mathcal A_D \Longrightarrow \mathcal A_Y,\\[0pt]
 J_4 &\Longrightarrow \mathcal J_Y\Longrightarrow J_3,\qquad
 \mathcal J_D \Longrightarrow \mathcal J_Y.
\end{aligned}
```

These implications have the same directions for deterministic versions. For each test the joint statement implies its pointwise version. Run a joint branch and an exhaustive branch for the particular input, or dovetail them deterministically. At a mixed bound the second branch can be necessary. These definitions use no computable degree bound.

**Immersion of a raw word.** For $`B_j`$ use $`t=(n+2)^8`$ and the repeated row $`1^{|x|}0x`$ padded with zeros. Check length, padding and image type. Each copy gives one addressed read for one transition. The same procedure works for $Y$ at $j=3$ by requiring equality within every pair through the very end. This and matching enforce a single immutable row. There is room since $`L(t)\ge4L(n)`$ and $`w(t)\ge 8L(n)^3`$. Buffer the simulated head address, work prefixes through $`cL(n)^2`$ and actual extents. Test $`cL(s)^2`$ on acceptance at $s$, including zero. Finish validation even on early halt. Any earlier encoded error is still an error at $n$, and all errors at $n$ have such encodings. This is the [repeated-read calculation](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/rows.md#from-an-immutable-word-to-a-repeated-stream). In particular a new independent guess on return would be unsound.

**Reduction to supplied data.** Supply a scale field $`1^{L(t)}0`$ followed by $t+1$ in exactly $L(t)$ binary bits. For $`B_j`$ append the repeated word just once. For $Y$ append the entire initial row and one bit per update opportunity, giving $`w+b\le 2L(t)^4`$ bits after the scale. All these descriptions determine a unique stream. In row $i$, column $h$, use the last update at an index $`a\lt\min(i,b)`$ congruent to $h$ modulo $w$, or the initial bit if none exists. Repeated scans recover each bit exactly with logarithmic address work. This method uses free rereads of the **quartic** data.

Use the [increasing parallel clock](https://github.com/amcnamara/research-complexity/blob/7be3c90d3bfa98fcb51e232a3c2546e0284ea21c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-space/windows.md#exact-synchronization-with-a-unary-query). Guess $t$ by synchronized increments, rejecting zero. Check the scale and exact word length and then simulate the given forward error tester with the correct length, work and clock. Reject overlong fields at the first excess bit. The sole possible accepting time is

```math
 T(t)=P(t)+(2L(t)+1)2^{eL(t)}
```

with $P(t)$ the strictly increasing increment cost leaving $L(t)$ digits. Run the calculation beside the full-sweep counter, freezing its result until overflow. Choose $e$ effectively so all computations finish by then and the word fits $`L(T(t))^j`$, taking $j=4$ for $Y$. This is possible by $`L(T(t))\ge eL(t)`$. Work including the timer is $`O(L(t)^2)`$ per tape and hence fits an effective coefficient at that actual stop. Time and writing the unary query are polynomial per description since $`2^{L(t)}\lt2(t+2)`$.

For a stream horizon take the greatest parameter it covers and ask through its timer value. Accept directly if none fits. Strict increase and the unique scale field exclude both future errors and spurious words at the same time. Every earlier error has an eligible encoding. This proves the joint transport. For a particular valid word query its encoding through that time, with the same clean-prefix guarantee. Invalid words are answered directly. Exactness on each coded word includes mixed bounds.

**Restriction from matching.** On matched input check the extra $Y$ condition with a pair buffer and column counter, even after a saved halt. Other input behavior is immaterial when the guard fails. This gives exactly the errors on the restricted domain at each length, so clean horizons transfer too.

## An ordinary positive result with a cubic word

The following hypothesis concerns only the **error predicate**. It makes no requirement on how many bits of the supplied stream are echoed in a producer's output.

At each scale write $z$ for the $w+b$ independent bits in chronological order and $R(z)$ for the final row. Suppose a fixed, effectively presented family of tests has this form.

1. A deterministic scan of $z$ in order with polynomial time and $`O(L(t)^2)`$ work computes a summary $H(z)$ of at most $`C L(t)^3`$ bits on write-only output. A nondeterministic transducer with the same bounds and a unique possible completed output on each $z$, with at least one completion, suffices if the value is also obtainable in deterministic polynomial time by the **unrestricted** encoder.
2. There is an effective bounded nondeterministic test $V$ of an error on the single immutable input $`(t,R,H)`$, using polynomial time in $t+1$ and squared-logarithmic work. The original stream is erroneous exactly when this test has a legal accepting run on its actual pair. It may handle infeasible pairs arbitrarily.

All bounds are supplied with the construction. For such testers $`A_3`$ suffices pointwise and $`J_3`$ jointly. To see this, supply $`(t,R,H)`$ with canonical lengths on one raw word. The raw error machine first guesses $z$ in order, runs the summary scan and checks its output against the field bit by bit. While guessing, check each final bit against $R$ when its last contributing bit occurs. The contributing indices are functions only of $t$ and the column. Each can be found by counters. Only on a completed match run $V$. Use the timer above with a larger fixed exponent if needed. The seed has cubic-logarithmic size. The simulation never stores the log or has to regenerate the expanded stream.

On a supplied actual input the chosen summary is feasible, so the tested answer agrees **exactly**, including at mixed bounds. Globally every accepting pair must really occur. Checking feasibility is needed for the time guarantee on clean descriptions and for joint correctness. A test accepting only impossible summaries would otherwise cause a false joint error. If only the existential projection over a group is preserved, the [exhaustive escape](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/rows.md#from-a-stream-to-one-word-describing-a-group) is still available for a good word in a bad group. It cannot repair a spurious error on every representation at a clean scale.

This gives equivalence with the cubic criteria for the family when it includes all the terminal-row tests. Indeed the terminal row is freely prescribable, for instance by constant histories. A forward tester can use the repeated tail for the raw simulation at $`t=(n+2)^{64}`$ with $`t-b(t)\ge n+1`$. It checks the terminal code while scanning and simulates the same $n$ steps. Its answer depends on the terminal row alone. Every accepted error has a raw origin and every needed row occurs.

**Example using the full history.** Compute a sum of position-dependent weights of the bits in the **expanded** stream, modulo a fixed or logarithmic-bit modulus. Each weight is computable in logarithmic work and polynomial time from scale, position and bit. While consuming one independent bit enumerate its uses via the last-update formula, accumulating all its contributions and then forgetting it. This gives the same sum by reordering. It allows, for example, the terminal test to branch on the sum of the one-based positions of all ones modulo seven. It reads information from all sweeps even when the final page is fixed. The argument also works for a list of such sums within the stated resources, or any scan satisfying the two hypotheses. It supplies no general summary algorithm for arbitrary testers.

[fold.py](fold.py) compared the sum and final row on 4,866 histories with 958 feasible summaries. In 178 terminal groups the last row alone lost information. In a one-bit overwrite example the script checked every one of 16,384 predicates on the final bit and residue. Dropping feasibility introduced 1,023 false joint errors.

## Proof length, writers and exact outputs

Use $F[G]$ for the forward producers under external test $G$. The [forward reflection](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/interface.md#reflecting-a-forward-computation-on-its-actual-stream) gives, separately for $`G=B_3,B_4,Y,D`$,

```math
\mathcal A_G\iff O(F[G])\iff\mathcal U_G,\qquad
\mathcal J_G\iff S_N(F[G]).
```

$O$ uses a single unrestricted deterministic polynomial-time surjection onto TAUT. For **each globally sound** competitor there must be a polynomial bound on the length of **some proof of the exact output string on every full input**. $`\mathcal U_G`$ uses one system for the parent's padded language on the values of all globally valid logarithmic-work forward generators. $`S_N`$ asks for polynomial shortest accepting time per description for joint soundness through the unary bound, including clean prefixes of unsound descriptions.

For clarity, the reflection schedules a block of slots at each input position including both markers, one per possible original time step. A departure waits at the next boundary. Real steps decrease one common clock. A successful halt persists through the suffix. Transition clauses use adjacent configuration rows of squared-logarithmic width. The guard applies to the entire word. Thus absence is equivalent to the reflected tautology on that word. Guessing and verifying a short exact proof gives pointwise recognition on a globally clean tester. Surjectivity and finite clean prefixes cover testers with a first error. In the other direction, refute the producer by one assignment within the live name window and check every clock, output and host condition. A total unrestricted target verifies an accepting absence branch under unary fuel before releasing the actual producer output. The pointwise hypothesis suffices.

In particular, for a producer whose error has the above summary description, the unrestricted frame must **also carry the original proof**. It computes the summary from that proof, checks the absence certificate and releases the original filtered string. Returning a default on an invalid frame alone does not protect against a dishonest description claiming a false factorization. Use this shortcut for a syntactically certified construction, or use the following form of the argument.

* For one effectively specified family with a proved uniform factorization, the target compiles the raw description and summary from the family code itself. Soundness of the shortcut must hold on **every** code the target admits. A bare semantic promise with arbitrary purported witnesses does not justify this release.
* Even without any promise about general producers, the pointwise recognizer statement above applies to the explicitly parameterized error tests. An unrestricted checker of the output may use the exact proved link for that parameterization. Failed custom inputs give the fallback and the empty and complete branches are retained.

A [deterministic writer](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/comparison.md#deterministic-writers-are-a-separate-assertion) would instead correspond to a deterministic pointwise decider fast at clean bounds. Such a decider lets a translator measure enough fuel on the actual input. Conversely dovetail programs on that input checking their exact target values, in parallel with exhaustive decision. For a globally clean tester the translator of its reflected producer has one fixed program index and a polynomial stage bound. No argument selects a writer from mere proof length.

### Why supplying the output separately matters

A single sound $F[Y]$ producer can distinguish all $`2^{w+b}`$ admissible inputs at scale $t$ by its strings. Print the negation of a conjunction of units. Start with both signs of $`X_0`$. Encode each independent bit by a signed $`X_0`$ unit in the order read, first the initial old row then the new bits at update opportunities. Save the first update bit until the initial row has been printed. Finish with positive units $`X_1,\ldots,X_t`$. This runs in polynomial time with logarithmic work, monotone indices, and the prescribed append and final checks. The initial contradiction ensures truth. All these strings are distinct and differ from the fallback.

Suppose a direct representation is to cover these exact outputs using $M(t)$ producers from $`F[B_3]`$ with input lengths at most a fixed polynomial in $N(t)+1$. The [common padded branch](https://github.com/amcnamara/research-complexity/blob/79a3d2e5a899923a6b2e4859ec1953f2d94ee06e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof/sparse.md#source-and-costs) needs at least $`2^{t+1}`$ truth-table rows for each string, so is too long eventually. For one producer there are only polynomially many scales under this length cap, with at most $`2^{O(L(t)^3)}`$ inputs at each. All failed guards return the same fallback. Therefore

```math
 M(t)\ \ge\ 2^{w+b-O(L(t)^3)} .
```

The implicit constant depends only on the common input-length cap. Thus even a polynomial number of such competitors cannot directly cover the exact outputs. A list of competitors indexed by the data would separately need bounds uniform over that list. The original hypothesis gives just one polynomial **per fixed competitor**. The example itself has an easy unrestricted target. It excludes a direct range cover and says nothing adverse about a target verifying a relation before returning a string supplied through a different field.
