# Exact acceptance time and translation from length-only proofs

**PROOF · candidate equivalence for the [proof obligation](../../../../../../OBLIGATIONS.md).** A single ordinary Cook–Reckhow system able to translate the sound competitors below is equivalent to a single polynomial-per-description inspector for the [squared-logarithmic tape question](../../reports/2026-12-27-064540-hour-01.md). Even the competitors whose custom outputs depend only on proof length suffice. The target can also translate a larger class that reads arbitrary proof bits with bounded retreats. The existence of the inspector stays open.

## Claim and conventions

Use [these exact descriptions and encodings](windows.md). In brief, $`L(t)=\lceil\log_2(t+2)\rceil`$. A common branch $0x$ of each candidate $`D_d`$ outputs $G(x)$ for a fixed polynomial-time surjection onto TAUT. The empty string gives a fixed tautology $`\tau`$. The custom branch $1x$ has a syntactically clocked deterministic producer at length $`m=|x|`$ printing a negated CNF. It gets $m$ in binary. Violations of syntax, clocks or budgets give $`\tau`$. Only globally sound candidates are competitors.

- In **W**, work cells per tape are bounded by $`kL(m)^2`$. Each input position read is less than $`kL(m)^2`$ behind the greatest read position. The same rule separately applies to variable numbers in literal order. Repeated names always mean the same Boolean variable.
- In **U**, the producer sees only $m$, has $`kL(m)`$ work cells per tape and prints clauses of at most three literals under the same squared-logarithmic name rule. The work limit is logarithmic in the **unary proof length**. The constants, including positive integer $k$, are part of the description. Every U function is realizable in W.

For either class $C$, consider two assertions.

**Finite soundness $`S(C)`$.** One deterministic algorithm decides, for every description $d$ in the syntax including unsound candidates, whether all custom outputs through length $n$ are tautologies. This takes polynomial time in $n+1$ for fixed $d$.

**Translation $`P(C)`$.** There is one total polynomial-time surjection $V$ from binary strings onto TAUT such that

```math
 \forall\text{ sound }D_d\in C\quad
 \exists\text{ deterministic polynomial-time }T_d\quad
 \forall z\in\{0,1\}^*\quad V(T_d(z))=D_d(z).
```

This is equality of output strings. The target is unrestricted except for the ordinary proof system requirements. Translation time includes writing the entire proof. No procedure choosing translator codes or bounding their degrees is required.

**Theorem.** The following five existence assertions are equivalent.

1. One deterministic procedure decides $`H_2(M,c,n)`$ in time polynomial in $n+1$ per fixed $M,c$. This asks for an accepting computation of an initially blank nondeterministic one-sided multitape machine at some actual time $`t\le n`$ visiting at most $`cL(t)^2`$ cells on each tape, including its origin. The positive integer $c$ belongs to the description.
2. $`S(\mathrm W)`$.
3. $`S(\mathrm U)`$.
4. $`P(\mathrm W)`$.
5. $`P(\mathrm U)`$.

All numerical query bounds are unary. Every polynomial-per-description assertion requires a single algorithm for all descriptions without supplied degrees. Invalid parameters can be rejected at parsing. No uniform polynomial growth in the description is asserted.

## From inspection to one total system

The [two-window simulation and increasing clock](windows.md) give 1 to 2 and 1 to 3. For either class they produce a fixed blank machine $`N_d`$, a computable coefficient $`c_d`$ and an increasing unary query $`F_d(n)`$ computable in polynomial time per description. Negate the answer to $`H_2(N_d,c_d,F_d(n))`$. Both the input string and falsifying assignment have consistent values throughout the computation, with only two windows present. The output is parsed as it is written.

Fix either finite-soundness procedure. Define a single deterministic computation $A(d,z)$ returning $`\tau`$ on syntactically malformed descriptions, and otherwise as follows. On $`z=1x`$ inspect through length $`|x|`$. If this fails, return $`\tau`$. If it succeeds, return $`D_d(z)`$. On the fixed branches return their prescribed value. Every completed answer is a tautology, even for an unsound $d$. For example, the guard blocks the false formula from the [producer with an arbitrary first error](windows.md) at that length. All work, including generating unary queries and writing the result, is polynomial in $`|z|+1`$ per fixed $d$.

Let $V$ accept a frame consisting of $d,z$ and $s$ ones. Prefix each of the first two fields by its unary length and a zero. On such input simulate **all** of $A(d,z)$ for at most $s$ of its machine steps. Return the exact result if complete. Discard partial output and return $`\tau`$ otherwise, including invalid frames. Only decoding the frame, capped simulation of a fixed algorithm and the final release are outside the simulated computation. Hence the target has a single polynomial time bound in the actual submitted proof length. Even large clock fields in $d$ are processed inside the cap.

On input $z$ a translator with $d$ fixed runs $A(d,z)$ to completion and counts its actual steps $`s_d(z)`$ from outside the measured machine. It then prints the frame

```math
 T_d(z)=(d,z,1^{s_d(z)}),\qquad
 |T_d(z)|=2|d|+2|z|+2+s_d(z).
```

Counting, simulation and printing take polynomial time per $d$ without knowing a degree. On a sound competitor every inspection succeeds, so the equality holds on every proof. One such competitor with constant custom output $`\tau`$ exists in each class. Its fixed branch supplies surjectivity of $V$. This proves 2 to 4 and 3 to 5. Containment gives 4 to 5.

## Reflection with only the length as input

For the converse fix $M,c$ and write $`E(t)`$ for an accepting run at **exactly** time $t$ with the required cap. We effectively build one U description $`d_{M,c}`$ with

```math
 D_{d_{M,c}}(1x)=R_t\quad\text{whenever }|x|=t,\qquad
 R_t\in\mathrm{TAUT}\ \Longleftrightarrow\ \neg E(t).
 \qquad (2)
```

The producer prints $`R_t=\neg C_t`$. To define the ordinary CNF $`C_t`$, put $`s=cL(t)^2`$. Use rows $`0,\ldots,t`$. Each row contains the state, each tape's head among cells $`0,\ldots,s-1`$, and the symbol at each of those cells. Encode each field by indicators with exactly one true, using a positive disjunction and pairwise negative clauses. At each nonterminal row include one such field selecting **one joint transition** of $M$. A required choice from an empty set contributes contradictory units on a reserved slot.

- Require the actual initial state, all heads at zero and all cells blank at row zero. Require an accepting state at row $t$. At $t=0$ enforce both tests on that same row.
- For each earlier row and each transition, its selector implies the required current state and next state. For each tape and position, the selector together with that head position implies the required scanned symbol, the prescribed next symbol **there** and the prescribed next head position. Respect the original left boundary convention, including any origin tests. If the move is forbidden or leaves the represented interval, forbid that selector and head position together.
- For each tape cell and symbol, absence of the head there together with that symbol implies the same symbol next time. Only genuine nonhalting moves can continue a run. There are no waiting moves inserted at a halt.

These implications are clauses of at most three literals. Split longer positive disjunctions by fresh slots in their own row. For example replace $`a_1\lor a_2\lor B`$ with $`(a_1\lor a_2\lor z)\land(\neg z\lor B)`$ and repeat when needed. For each assignment to the old literals there is an extension exactly when the old clause is true, as seen by taking $z$ true when both first literals are false and false otherwise. If necessary include a tautological clause to keep the list nonempty.

An eligible run gives an assignment by recording its configurations, joint choices and extensions. Conversely a satisfying assignment gives exactly one configuration per row. The common selector reads the entire tuple of actual scanned symbols, makes all prescribed writes and moves, and leaves all other symbols fixed. In particular two choices writing respectively $00$ and $11$ on two tapes cannot supply a mixed write $01$. Hence each adjacent pair is a genuine transition. Unit moves on a one-sided tape starting at zero visit precisely the prefix through the greatest head position. Confinement to the first $s$ cells throughout is equivalent to the cap at time $t$. This proves (2).

The cap is imposed using the final time of this particular run, once for all its rows. For $c=1$ a machine moving right for 25 steps and then accepting and halting visits 26 cells, exceeding $`L(25)^2=25`$. Querying through 31, where $`L(31)^2=36`$, cannot rescue it. A different machine that keeps moving right and accepts only at 31 fits with 32 cells. Applying the smaller cap separately to every prefix would wrongly exclude that second run.

### Why this competitor fits U

For each row the state and joint selector use a constant number of slots for fixed $M$. Head and symbol fields use $`O_M(s)`$ in total. The long clauses arise only from the positive choice lists, including acceptance. Their total length per row is $`O_M(s)`$, so the splitting slots also fit. The quadratic list of negative pairs for uniqueness costs **output**, with no additional slots. Reserve a common row width $`r=b_M s`$ for a sufficiently large effective positive integer $`b_M`$, allowing unused slots.

Give slot $`0\le j\lt r`$ of row $i$ the variable number $`ir+j`$. Print in increasing order of $i$, with the initial units in the first block and acceptance in the last. Block $i$ emits the row conditions and, when $i\lt t$, the constraints linking it to row $i+1$. Every name printed in that block lies in

```math
 [ir,(i+2)r).
```

All earlier names also lie below the upper endpoint. Thus the retreat at any occurrence is **strictly less than** $2r$. Take $`k\ge 2 b_M c`$ for the name window. Even the head uniqueness clauses can now be printed in any order within their block.

Use loops over rows, tapes, symbols, transitions, cells and pairs of cells, with slot offsets assigned by the fixed layout. Allocate a consecutive interval to each list of auxiliary slots. All indices and offsets can be computed from a constant number of counters of $`O_{M,c}(L(t))`$ bits, including products such as $ir$. Compute $L(t)$ from the bit length of $t+1$. Emit one bit at a time. There are $`O_M((t+1)s^2)`$ clauses, with at most three names each, each taking $`O_{M,c}(L(t))`$ bits. The total bit length is $`O_{M,c}((t+1)L(t)^5)`$. The counters and ordinary arithmetic cost polynomial time in $t+1$ with an effective bound. Enlarge $k$ to cover the work tapes and choose a clock $`a(t+2)^h`$ exceeding the generation time and all variable numbers, also at zero. This fixes one legal description before any query.

In particular (2) reduces $`H_2(M,c,n)`$ directly to the complement of the finite-soundness test in U at **the same bound** $n$. Only the globally sound members of this explicit family need translations for the converse below.

## Recovering one inspector from translations

Assume 5 and fix its one target $V$. Use a fixed length-lexicographic enumeration of all binary program codes for deterministic transducers. Invalid codes give no outputs. On $(M,c,1^n)$ form $`R_0,\ldots,R_n`$ by the preceding generator. Use successive stages $`u=0,1,\ldots`$.

1. Run for $u$ steps a computation, started from scratch, that explores the finite histories at exact times $`0,1,\ldots`$ in order, checking the actual cap for each time. It stops upon finding the **least** eligible acceptance time $v$. If found, answer whether $`v\le n`$. This stream is independent of $n$.
2. Otherwise simulate the first $u$ programs for $u$ steps each on the canonical custom proofs $`10^t`$ for every $`0\le t\le n`$. Count a length only upon a completed output $y$ with $`V(y)=R_t`$, checking the entire string. If all lengths count, answer no. Otherwise advance the stage.

The second rule is sound on **every** machine since all outputs of $V$ are tautologies. By (2) it cannot certify a time with a qualifying run. Different successful codes at different lengths are harmless. The first rule handles even a discovery later than the bound, because it reports the least time.

If any eligible run exists, the first rule has a finite stopping stage depending only on $M,c$. If none exists, (2) makes the constructed $`D_{d_{M,c}}`$ a genuine competitor. Its translator has some index $i$ starting at zero, and on $`10^t`$ halts by $`a'(t+1)^{h'}`$ for suitable constants. A stage

```math
 u=i+1+a'(n+1)^{h'}
```

therefore suffices simultaneously for every $`t\le n`$. The algorithm does not need these constants. One stage pays for at most $`(n+1)u`$ capped program runs, their inputs, the capped first search and uncapped evaluations of the fixed polynomial-time $V$ on completed outputs of length at most $u$. Universal simulation and comparisons take polynomial time in $n+u+1$ per fixed description, including any cost of the formula list. Summing through a sufficient stage preserves a polynomial per description. This proves 5 to 1.

### What the equivalence leaves open

- The direction using $V$ needs an actual program that quickly produces proofs. A bound on the **length** of some proof for each $`R_t`$ gives no polynomial stopping stage by this argument. The finite test becomes a translator only after the sound construction of a common target, the complete timed simulation and the printing of its padding.
- Restricting the translation promise to sound competitors is legitimate. Restricting the **target's soundness** to trusted descriptions would invalidate the negative answer in the second rule. In particular a history of successful spot checks through earlier lengths cannot justify copying arbitrary later outputs.
- This characterizes a restricted comparison. No translation for all polynomial-time competitors follows here. A proof with unrestricted rereads, a stored copy of a polynomial output or a table for arbitrary variable names would require new space accounting. An unrestricted p-optimal system would imply this comparison by containment. No separation in the other direction is proved.
- The hypothesis about one fixed target cannot be replaced by choosing a separate system for each sound competitor. Each competitor could translate to itself by identity, and the reverse search would lack its common trustworthy checker.

## Comparison and evidence

**Earlier methods.** [Chen, Flum and Müller, Bulletin of the EATCS 138 (2022), PDF pp. 5–6](https://basics.sjtu.edu.cn/~chen/papers/EATCS.pdf#page=5) give the unary-fuel soundness guard, unary proofs of bounded assertions, and the parallel search for a first counterexample. [Chen and Flum, Theorem 34 in the author exposition](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31) compare unrestricted negative bounded halting to polynomially optimal proof systems. The unrestricted statement has no tape condition at the original stopping time. [Their Definition 22 in the logic paper](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=10) asks for more in effective p-optimality, including an effective bound on translation time.

There is a close precedent even for exact clocks. [Chen and Flum, Proposition 4.6 and Lemma 4.7 in the Infinity Project text](https://www.logic.univie.ac.at/~dsyfriedman/papers/jtf.proceedings.final.pdf#page=182) use guessed lengths with increasing times for downward monotone tests. [Theorem 2.10 there](https://www.logic.univie.ac.at/~dsyfriedman/papers/jtf.proceedings.final.pdf#page=172) measures space on the deciding side. Here the space cap applies to the **nondeterministic runs being inspected**. The inspector needs only its time guarantee. The explicit prefix and parallel clock implement increasing times within that cap. Numbering in this comparison belongs to the linked proceedings text, with the [JACM article](https://doi.org/10.1145/2339123.2339124) a separate edition.

[Bodlaender, Groenland, Nederlof and Swennenhuis, Information and Computation 300 (2024), Theorem 7](https://pure.tudelft.nl/ws/portalfiles/portal/217765945/1-s2.0-S0890540124000609-main.pdf#page=8), [Theorem 8 in preprint v2](https://arxiv.org/pdf/2105.14882v2#page=14), already use consecutive variable groups and two adjacent assignments in the weighted setting. Here the size of the entire live bit vector matters. The printed numbering, linear auxiliary slot bound, common transition across tapes and length-only generator place the **actual reflection formulas** in U. The [ordinary logspace history check of Meßner and Torán, proceedings Lemma 7](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/messnertoran.pdf#page=5) illustrates why merely limiting producer work space misses proof rereads.

**Local comparison.** The [unrestricted translation argument](../logic-proof/proof.md) motivates measured time. Its general reflection circuit need not satisfy the window bound. The [two-head check](../logic-syntax/Window.lean) also uses consistency on overlapping views. Here the input head can reverse and the second view is over printed names. The [oracle comparison](../logic-oracle-space/separation.md) permits oracle queries on a charged tape. This proof concerns ordinary machines and ordinary propositional formulas. It uses no oracle separation.

**Coverage.** I checked the program and historical index, semantic search and external searches for restricted proof systems, bounded halting, logarithmic space and chained CNFs. The historical vectors were stale. The academic graph had partial S2AG CS data dated 10 November 2026 with citing years from 2020, arXiv release 316 with updates through 25 December 2026, and Crossref-to-arXiv through July 2026. I checked citations and references for the 1998, 2010, 2011 and 2012 proof or logic records and for the chained problem under its arXiv and DOI keys. The preprint had links where the [journal DOI](https://doi.org/10.1016/j.ic.2024.105195) had no local match. Earlier records had few or no outgoing links. The [2011 listings report](https://eccc.weizmann.ac.il/report/2011/020/) was available in summary but its direct PDF fetch failed. No claim depends on its exact theorem numbers. Priority of this restricted characterization remains open.

### Replay and limits

[Windows.lean](Windows.lean) proves the local memory equivalence. [Reflection.lean](Reflection.lean) proves the retreat bound for ordered blocks and the equivalence between a global assignment and row-wise constraints under the stated indexing. It also proves correctness of every terminating stage and a polynomial bound on some answering stage, given formula reflection, target soundness, a least-hit stream and the translator time premise on globally negative descriptions. These Lean proofs do not formalize the machine encodings, the clause compiler, the actual existence of a target or the time per stage. The complete equivalence is a hand proof awaiting independent review.

Run from the repository root with the pinned Lean 4.19.0 toolchain.

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-space
python3 -B "$d/controls.py"
node graph/github_math.cjs "$d/windows.md" "$d/proof.md"
cd lean
"$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 "../$d/Windows.lean"
"$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 "../$d/Reflection.lean"
```

Printed dependencies are `propext` and `Quot.sound` for `local_iff`, `retreat` and `rows_iff`. The declaration `decision` uses `propext` alone and `stage_bound` also uses `Quot.sound` and `Classical.choice`. [Finite controls](controls.py) compare 112,347 supplied bit traces, test overflow sweeps and 1,025 increasing times with a late-error test at each length, stress 129 row schedules and check 165 toy stage decisions. These checks include a forged reread, inconsistent repeated variable, joint-write splice and both errors from using the wrong time for the space cap. They test identities and traces only.

**Decision.** Check (2) independently with special attention to the budget for auxiliary variables and the shared choice of transition. A distinct next question is whether unrestricted proof rereads can be admitted under only the printed name condition. The first missing implication is the construction of a bounded-space error witness consistent on all proof positions. The failed fresh-guess test excludes that particular construction.
