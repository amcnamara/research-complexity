# Exact disagreement times on perfect matchings

**SYNTH · [symmetry and endpoint](../../../../../../OBLIGATIONS.md) · candidate for independent review**

**Yes.** Fix the blank nondeterministic multitape model below. From $M$ compute one sentence $`\psi_M\in\mathrm{FO}^3(=,E,S)`$ and one positive even constant $`K_M`$. The edge relation $E$ can be arbitrary. The only auxiliary predicate $S$ is the genuine directed successor of a linear order, with no closing edge. Every true instance has $E$ a simple undirected perfect matching. The set of all sizes at which varying $S$ on the **same** $E$ can change the truth value is exactly

```math
\{N_M(t):M\text{ has a legal accepting run of exactly }t\text{ transitions}\},
\qquad N_M(t)=2K_M(t+1)(t+2).
```

Every matching of that size works when the time qualifies. Ranks two and three of one true traversal can be exchanged for a false one. In particular global disagreement on matchings is undecidable, whereas for simple graphs of maximum degree zero every sentence is invariant. The [adjacent comparisons](boundary.md) include loops under the Gaifman convention, two variables on the same matching class and the closest data-word result.

## What transfers

[SYMMETRY at the assigned revision](../logic-symmetry-next/text.md), `93a3e4caaf028dc692115a05aff0268228e1bf0f`, starts from two genuine successor traversals of a single labelled set. It uses the input directed path to fix offsets and enforce alignment against unwanted cycles. Its first-rank exchange relies on the directed path endpoint. Retain the **text interface**, the use of finite binary compositions with three names, and the initial-segment reasoning along the auxiliary successor. Path powers cannot supply offsets on a perfect matching, since $`E^2=I`$ there.

[The new interpretation](matching.md) at `aa1444b6ec29a997e510fc2e3b9c5e2b59a671d6` puts *both* traversals in $S$. A marked first block is linked by a pivot edge to the start of one second block. For each point all of its remaining edges must encode one permutation **against that same second block**. Full walks, an offset partition and forward closure of the second segment force the two spanning orders. Merely matching the offsets separately allows a false pairing on twelve vertices. Omitting closure permits a sequence of disconnected correct fragments. Each guard is imposed before evaluating the translated source, so even negation cannot admit malformed structures.

For $q$ letters set $`r=\min\{s\ge1:s!\ge q\}`$. The two blocks have lengths $r+3$ and $r+1$, giving $K=2r+4$ vertices per point. The startup marker is an undirected edge, so swapping its two endpoints preserves the encoding. Exchanging the second rank with the pivot instead destroys the required first marker. The matching stays fixed. No label, distinguished endpoint, hidden order relation or auxiliary colour occurs in the output.

## Exact time input to the interpretation

The following is the [earlier two-stream deduction](../logic-synth-text/streams.md) at `9aca64aad798f00c6979001f80c2654646ea3a82`, with its hypotheses made explicit. Use finitely many initially blank tapes, each with a head at the origin and a finite alphabet. One transition is one joint read, write and unit move or stay per tape, with the current finite control. Use the bilateral row convention of [the reviewed history scan](../logic-check-heads/review.md) at `891693dccf1ae0b6718f33834b45dce0b98a9944`. For a left boundary one can flag the origin and keep the negative part of the row blank, enforcing the specified origin moves. Require legal initial and terminal states and respect forced halts. The time parameter counts only source transitions.

* Row $i$ has $2i+1$ cells and one delimiter. Every cell carries all tape symbols and marks, the state, and the **same** joint instruction or accepting stop. Check the initial row. For growth, the leading scan reads one new left cell, then pairs one new cell with each old block through the old delimiter, then requires a new delimiter. The last pair reads the extra right cell. A one-cell delay checks the neighbor-dependent new marks, with exterior blank cells. Check all reads and writes against the joint instruction, one mark per tape, state update and stop legality. Stop only at the end of the input. This is the cited local verifier. It is the scan itself that checks these conditions. A statement about eligibility under an external head gap alone would be insufficient.
* Use one symbol per **whole block**. Make a finite automaton on front and rear events by serializing each paired read front first. Remember that first symbol until the rear event arrives. On successful stop allow only a final drain of rear events. Require equal front and rear projections by the text test below. Thus the drain completes exactly the unread rear suffix and the front stopped at the true end. No delimiter search can consume extra cells because the old validated delimiter controls the paired reads.
* Each text letter annotates an event with a transition of this fixed automaton. Check its initial, adjacent and final states along the first traversal $P$. The second traversal $Q$ must start in front, end in rear and alternate, matching equal **symbols** on front-to-rear edges. A rear-to-front edge need not preserve the symbol. Require $`Q^2\subseteq P\cup P^2\cup P^3\cup P^4`$. Each side therefore appears in increasing first-traversal order in the second traversal. Both side lists are exhaustive, so the projections agree in order. Conversely a valid history gives precisely that pairing. Endpoint, state and edge tests and finite compositions all fit three names.

For completeness the event sequence of a successful run, suppressing symbol contents, is

```math
FF\ \prod_{i=0}^{t-1}\big(F(FR)^{2i+2}F\big)\ R^{2t+2}.
```

The product denotes concatenation. The last rear of a comparison and the next comparison's first rear have three intervening front events. All other within-side successive positions differ by at most two. There is no constraint on the distance to the first or from the last event of a side. Thus the displayed fourth power suffices. The text size is twice the common projection length $`\sum_{i=0}^t(2i+2)=(t+1)(t+2)`$. At time zero the word of events is $FFRR$ and the target size is $`4K_M`$. In the other direction the paired projections supply just one underlying history, and its final stop gives its exact accepting time.

Use the **full alphabet of annotated events** for $q$ in the matching interpretation, with an unused dummy letter forbidden if an empty alphabet would otherwise result. The cited CHECK covers the original scan at its stated parameters. It does not certify this serialization, the interpretation, the return timer or novelty.

## Both directions for bounded inspection

Write $`D_\psi(m)`$ for disagreement at exactly $m$ vertices and $`D_{\psi,\le}(n)`$ for some such size at most the unary bound $n$. Let $`H_{\le}(M,n)`$ be blank acceptance by time $n$. Since $`N_M(t+1)-N_M(t)=4K_M(t+2)\gt0`$,

```math
\begin{aligned}
H_{\le}(M,n)&\iff D_{\psi_M,\le}(N_M(n)),\\[0pt]
\neg H_{\le}(M,n)&\iff\neg D_{\psi_M,\le}(N_M(n)).
\end{aligned}
```

The exact-time assertion gives the two corresponding equivalences at equality. Neither operation needs to find a first witness. The construction also works if only matchings are searched, or if the inspector is promised that its sentence is false off matchings.

**Return to a fixed machine.** Given a sentence $`\psi`$ and unary $m$, guess one graph and two vertex lists. Check the lists are permutations of those very vertices and derive their actual successors. Use a matching check if the input class is restricted. For unrestricted inspection evaluate on arbitrary graphs. A promise of falsehood off matchings makes the two conventions agree for the promised sentences. Evaluate $`\psi`$ twice with the one edge table, accepting a difference. The graph costs $`m^2`$ bits. Each subformula table has at most $`(m+1)^3`$ entries and quantification can be checked by scanning all candidate elements. Include parsing, guesses and finite tape scans. This gives an effective polynomial clock and even a joint NP bound for explicit three-variable syntax. At zero or one vertex no disagreement is possible.

For clarity, the same clock applies to the general bounded order question below. Suppose an exact-size test on a unary tape has an effective time majorant $`a(m+2)^b`$ including setup of that test. Choose a fixed $d$ so $`(m+2)^d\gt a(m+2)^b`$ for all $m$. On blank tapes guess $m$ unary marks, making $d$ equal timer intervals in parallel. Write left markers while moving right, write the marks, write right markers moving left, rewind across the marks, then enter the timed phase in one stay. This is $2m+3$ transitions. An infinite guess never accepts.

Give the first timer head a signal every transition. On a signal a timer moves one cell toward its destination marker or, when already there, stays and reverses, sending a signal to the next timer in that same joint transition. Each timer outputs once every $m+2$ of its own signals. The finite table implements all carries at once. Run the exact-size test on separate tapes in parallel and idle with its stored answer on termination. Accept only on the first output of the last timer, with a positive stored answer. The possible accepting times are precisely

```math
T(m)=2m+3+(m+2)^d
\quad\text{for the positive sizes }m .
```

This is the [counted clock](../logic-synth/queries.md) at `d91c3f54d1cefa8b5bd9fd57161531cd0f215f97`. It handles $m=0$ without a special time shift. The machine depends only on the test. Its bound $T(n)$ answers both inclusive signs, and separately exact queries. Writing every unary output costs polynomial time for each fixed source. The compilation uses an explicit bound on the test, never a bound on a hypothetical inspector.

**Full order endpoint.** For a fixed least fixed-point sentence with an auxiliary order on a finite relational signature, the analogous exact-size test guesses the relation tables of one structure and two orders. Each fixed arity $a$ costs $`O((m+1)^a)`$ entries. A positive fixed point iterated from empty has at most $`m^a`$ strict stages, since each adds at least one tuple. Structural induction charging every evaluation at every stage, including nesting, gives an effective polynomial per sentence. Apply $T$ and then $`N_M`$ to this test. This is one matching sentence for all unary bounds. Conversely substitute the immediate successor defined from the order into the matching sentence. For inspection restricted to matching inputs conjoin the graph condition that $E$ is an undirected perfect matching, so all other graphs return false. This yields a first-order instance of the full inspector without changing sizes.

**Consequences.** One deterministic inclusive inspector polynomial per sentence exists iff TAUT has a p-optimal proof system. A nondeterministic recognizer of **invariance through the bound**, with polynomial shortest accepting time per sentence and no false acceptance, exists iff TAUT has a length-optimal proof system. Apply [Chen and Flum, Pr998, Corollary 7 and Theorem 8](https://ddd.uab.cat/pub/prepub/2011/hdl_2072_169261/Pr998.pdf#page=7) to the positive bounded blank test and its complement. The restricted disagreement problem is jointly in NP and monotone in its bound. There are only finitely many descriptions at each fixed encoding length. For the deterministic full order endpoint compare [Chen and Flum, Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). No proof-system existence conclusion is drawn.

Exact inspection is a different decision. The same reductions give the exact-time criterion $`\mathrm E=\mathrm{NE}`$ for deterministic polynomial inspection per fixed sentence, and $`\mathrm{NE}=\mathrm{coNE}`$ for short nondeterministic recognition of exact absence. Indeed, on an exact unary size whose binary numeral is $1x$, simulate any fixed nondeterministic exponential-time test on $x$, clock it as above, and apply the matching map. Conversely the joint exact disagreement test with size given in binary is in $`\mathrm{NE}`$. See [Chen, Müller and Yokoyama, §3.2, Theorem 3.7 and equation (2)](https://arxiv.org/pdf/2211.06121v1#page=10) for the exact-time precedent. A threshold for a single fixed sentence suffices only for the inclusive query.

## Checks and limits

[Compile.lean](Compile.lean), [Joins.lean](Joins.lean) and [controls.py](controls.py) are at `d992d298e6fe90709dd819e7c4a35d6082bcedda`. From the repository root use the pinned toolchain as follows.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-matching
python3 -B "$p/controls.py"
(cd lean && lean --trust=0 -DwarningAsError=true "../$p/Compile.lean" &&
 lean --trust=0 -DwarningAsError=true "../$p/Joins.lean")
```

The syntax check adapts [the earlier name substitution](../logic-synth-text/Names.lean) at `9aca64aad798f00c6979001f80c2654646ea3a82` to the actual matching terms. It proves equivalence to the relational guard and decoded interpretation, including repeated arguments and shadowing. The rank check proves that, given the bijectively indexed full intervals, coverage, uniqueness and forward closure, the fixed powers give both immediate successor relations. It also checks uniqueness of the addressed second block and offset. Lean 4.19 passed with at most `propext`, `Classical.choice` and `Quot.sound`. The proof from the graph guard to those layout premises, the permutation code, the machine construction and the complexity comparisons are hand arguments.

The finite checks compare the guard to an independently generated table of normalized texts. They cover 2,185,090 matching cases over all even sizes through twelve for one letter and through sixteen for two letters, with thirteen passing cases. They also reject 67,243 malformed or undersized graph cases and check 668 additional text encodings. For a single point the fixed-graph counts are 48 out of 720 orders for one letter and 768 out of 40,320 for two, in agreement with the counting identity in [the interpretation](matching.md#counting-check-and-adverse-examples). Both intentionally weakened guards admit their adverse examples.

The stream fixtures read [streams.py](../logic-synth-text/streams.py) at `9aca64aad798f00c6979001f80c2654646ea3a82` and [trace.py](../logic-check-heads/trace.py) at `891693dccf1ae0b6718f33834b45dce0b98a9944`. They recover four and 24 events for times zero and two. With 256 **unannotated** event letters and the regular condition checked separately, the illustrative sizes are 64 and 384. The actual sentence uses the annotated alphabet. The fixture at time two fails if the fourth power is removed.

**Next decision.** Test the guard-to-layout implication independently, including a partner swap preserving all offsets separately, an interleaved pair of complete fragments and the first singleton. For the clock check that no accepting trace skips the final old delimiter, and test an extra common suffix after STOP. The [prior comparison](boundary.md) leaves priority open. The restricted exact image and both bounded reductions are the claims submitted for review. The separate problem involving two undirected paths is outside this result.
