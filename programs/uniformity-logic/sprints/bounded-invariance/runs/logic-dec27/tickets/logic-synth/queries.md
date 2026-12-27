# Exact lengths and the descriptions an inspector can query

SYNTH for CLOCK · endpoint · 27 December 2026 UTC

**Decision.** If a two-head verifier preserves *exact* history lengths, its exact-length problem can encode all of $`\mathrm{NE}`$ at one fixed description. On that description, a polynomial-time reduction to inclusive inspection using only finitely many target descriptions would already give $`\mathrm E=\mathrm{NE}`$. Allowing the description to vary with the bound makes one call sufficient. These are conditional characterizations. They prove no separation.

## Statement and assumptions

Use deterministic one-way two-head finite automata on binary words, with both heads starting on the left marker, simultaneous moves or pauses, and a repeated configuration counted as rejection. Count the absolute gap including both markers. Initially take a checked cap $`c\lceil\sqrt{\ell+1}\rceil`$ on a word of length $`\ell`$. The description $a$ contains the transition table and positive integer $c$. Write $`S_a`$ for the set of lengths having at least one accepted word within the cap.

* Exact inspection asks if $`L\in S_a`$. Inclusive inspection asks if $`S_a\cap[0,L]\ne\varnothing`$. The input bound is unary. The enabled path version at exactly or through $`2(1+L)`$ vertices, respectively, gives the same questions by the free flag and realizability of each comparison word.
* **Row premise.** For any fixed nondeterministic blank-input machine $M$ in the exact-time construction below, there is a fixed $a$ and a strictly increasing positive integer map $F$ computable in polynomial time on unary input, with polynomially bounded values, such that for every $t$

```math
F(t)\in S_a\quad\Longleftrightarrow\quad
M\text{ has a run accepting at precisely step }t .
```

The [SYNTAX candidate, exact bounds](https://github.com/amcnamara/research-complexity/blob/8fbddf57e266da9570d301865d710ef3ff69ec3d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/rows.md) supplies $`F(t)=b(t+1)(t+2)`$ and $c=2b$ by requiring the final delimiter to meet the endmarker. This application depends on the exact transition count and machine convention used there. It does not rely on the additional all-input claim. The same deductions apply for any other fixed polynomial-time cap rule with polynomial joint verification and the row premise. CLOCK can test that premise on internally forced padding.

**One fixed instance family.** Under this premise there exists a single $`a_*`$ for which the following conditions in each row are equivalent. The complement of a unary language below is relative to unary inputs. An absence recognizer is nondeterministic with a polynomial bound on the *shortest accepting* computation on true absence instances.

| One fixed description | All descriptions with one algorithm polynomial per description | Class condition |
|---|---|---|
| $`\{1^L:L\in S_{a_*}\}\in\mathrm P`$ | Deterministic exact inspection | $`\mathrm E=\mathrm{NE}`$ |
| $`\{1^L:L\notin S_{a_*}\}\in\mathrm{NP}`$ | Recognition of exact absence | $`\mathrm{NE}=\mathrm{coNE}`$ |

In particular even **separate** polynomial algorithms for every fixed description would suffice in the exact deterministic row. Every fixed inclusive slice already has a linear algorithm with a hardwired first length or an empty-set bit.

## Why one description suffices

[Chen and Flum, LNCS 6300 (2010), §5, Theorem 2 and Lemmas 4–5, pp. 268–269](https://shelah.logic.at/files/95653/953.pdf#page=277) already characterize exact blank-input acceptance at unary time. Even nonuniform XP there implies $`\mathrm E=\mathrm{NE}`$, and equality gives FPT. Their proof credits Aumann and Dombb for the earlier XP implication. The published coding of a binary input as an exact time $`\mathrm{num}(x)^h+1`$ is in [Chen, Müller and Yokoyama, JSL 90 (2025), §3.2, equation (2)](https://doi.org/10.1017/jsl.2024.44), also [arXiv v1, pp. 10–11](https://arxiv.org/pdf/2211.06121v1#page=10).

We use the same coding idea. To audit timing on the specific SYNTAX machine model, the following independent count uses a slightly different polynomial. For each fixed binary language $`U\in\mathrm{NE}`$ there is a fixed nondeterministic blank-input machine $M$ and an integer $`d\ge1`$ such that

```math
N=\mathrm{num}(x),\qquad \mathrm{bin}(N)=1x,\qquad
T(x)=2N+3+(N+2)^d,
```

and $`x\in U`$ iff $M$ accepts at exactly $T(x)$ transitions. The separate [spectrum comparison, Durand et al., Theorem 5.5 and Corollary 5.6](https://webusers.imj-prg.fr/~arnaud.durand/papers/DJMMbsl11.pdf#page=25) gives the classical context for the complement row.

**Counting every transition.** Use the SYNTAX convention of a fixed finite number of independent tapes with simultaneous read, write and unit move or stay. From a marked unary tape of size $N$ between distinct markers a fixed nondeterministic procedure can recover the binary numeral, remove its initial 1 and recognize $U$. Reject zero. This costs polynomial time in $N+2$ since $`2^{\lvert x\rvert}\le N`$. Choose $d$ with $`(N+2)^d`$ strictly larger than this bound, including setup of the simulated computation and any small cases. The procedure starts at the left marker and uses its own work tapes. A timeout is permitted on unsuccessful branches.

1. Prepare one data tape and $d$ timer tapes in parallel. Write a left marker at zero and move right. Nondeterministically write $N$ unary marks moving right, then a right marker moving left. Return across the marks. At the left marker stay one step to enter the timed phase. This takes $`1+N+1+N+1=2N+3`$ transitions. A branch that keeps writing forever never accepts.
2. Each timer head starts at the left marker directed right. On a signal it moves one cell in its current direction unless it reads the destination marker. At that marker it stays, reverses direction and signals the next head in the **same transition**. Without a signal it stays unchanged. Signal the first head at every tick. Because $d$ is fixed and the transition reads the whole symbol tuple, the carry through any number of heads is one finite table lookup. Traversal takes $N+1$ moves and reversal one stay. The first output and every subsequent output therefore cost exactly $N+2$ incoming signals in either direction. By induction the last head first emits at tick $`(N+2)^d`$.
3. Run one procedure step in parallel per tick. Store any earlier acceptance in a control bit and idle after halting. The first output of the last head enters the terminal state, accepting precisely with this bit set. There is no earlier accepting state. The strict slack covers a final tick reserved for testing. Distinct choices of $N$ have strictly increasing total times. Thus no other choice gives a false acceptance at $T(x)$, even for the empty binary string with $N=1$.

Choose $U$ once. Its valid inputs encode $`(P,w,1^s)`$ and ask whether machine $P$ has an accepting computation on $w$ within $`2^s`$ transitions. Use unary lengths followed by delimiters and the raw bits for the first two fields, then the unary tail. Reject malformed encodings. This is in $`\mathrm{NE}`$ by universal simulation with polynomial overhead in the description and simulated time. Every $`K\in\mathrm{NE}`$ reduces to it with linear output length by using its fixed machine and $`s=k(\lvert w\rvert+1)`$ for a sufficiently large constant $k$.

Apply the counted coding and the row premise **once to this language**. The composed map $`x\mapsto 1^{F(T(x))}`$ costs $`2^{O(\lvert x\rvert+1)}`$ including writing every symbol. The description $`a_*`$ is independent of $K$, $P$, $w$ and $s$. Membership is preserved exactly. A polynomial deterministic test on this slice puts every such $K$ in $`\mathrm E`$. A nondeterministic polynomial-time test for absence puts every complement of such a $K$ in $`\mathrm{NE}`$. In the latter case one may time out after an existentially chosen polynomial for this one slice, since only the shortest accepting run matters.

Conversely the joint exact problem with **binary** length is in $`\mathrm{NE}`$. Guess the word and simulate at most $`\lvert Q\rvert(L+2)^2+1`$ configurations, where $Q$ is the finite state set. Charge all bits of the description and cap arithmetic. The computation is polynomial in $`\lvert a\rvert+L+2`$, hence singly exponential with linear exponent in the binary input size. Each indicated class equality gives the corresponding uniform algorithm with cost $`2^{O(\lvert a\rvert)}(L+2)^{O(1)}`$ after the unary conversion. This completes both rows.

**Reverse translation for CLOCK.** Applying the counted coding directly to that joint binary language gives a single exact-time target machine as well. Encode $a$ by a self-delimiting prefix of length $`2\lvert a\rvert+1`$ and append the canonical binary length, with zero encoded by the empty string. The encoded number with leading 1 strictly increases with $L$ for fixed $a$, and the resulting unary time has the same fixed-degree cost form. Earlier times may encode *other* descriptions. This argument gives no inclusive reduction with a single global target machine.

## Which queries preserve the comparison?

Take a deterministic reduction with polynomial work per fixed source including writing the unary queries, with exact yes/no answers at unit cost. It can query adaptively. Suppose the set of target descriptions on its **actual** runs, over all bounds for one fixed source, is finite. No computable list is required.

1. For any target inspector polynomial per fixed description, literal substitution costs a polynomial for that source. Take the maximum of the finitely many degrees and constants, and charge every invocation. This includes the disjunction on a sentence and its negation and the loop over all exact lengths through a unary bound. For the analogous nondeterministic simulation, assume both answers can be verified nondeterministically in polynomial time per description on a shortest accepting branch. Guess and certify each answer. The first false answer has no accepting certificate and the true transcript has polynomial total certificate cost. For checked words, positive answers have word certificates. An arbitrary one-sided oracle need not supply both.
2. Even with a **free** inclusive oracle, the exact problem above has such a reduction only if $`\mathrm E=\mathrm{NE}`$. Specialize to $`a_*`$. Hardwire a threshold or emptiness bit for each of the finitely many targets. Simulate by comparisons, answering arbitrarily beyond the list. Induction on the transcript shows that those extra cases never arise. This decides the fixed slice in polynomial time. The converse follows from the uniform upper bound, with no queries at all.
3. With varying descriptions, compile the requested length $L$ into an extra counter of states $`0,\ldots,L+2`$, saturated at $L+2$. Count advances of head one from the left marker, ignoring attempts to leave the right marker. Simulate $A$ and reject on rejection. On acceptance drain both heads towards the right marker together, clamping there. This never increases their distance. Accept only when both are there and the count is $L+1$. An infinite original run cannot enter this phase. The wrapper accepts exactly the original accepted words of length $L$, including for $L=0$. The same checked cap applies on the actual word. A single inclusive query at $L$ now suffices, with $`O((L+3)(\lvert Q\rvert+1))`$ states. The query violates the finite-description hypothesis.

**Why the finiteness condition matters even apart from thresholds.** For fixed truthful decision semantics admitting some inspector $I$ as above, finite description range is *necessary* if literal sequential substitution must be polynomial for **every** admissible implementation. Assume unbounded query-description lengths at one fixed source. For each integer $k$ compute $m(k)$ by enumerating unary bounds from zero and replaying the reduction with $I$ until it first asks a description of length at least $k$. Record that bound. This halts for every $k$. Replace $I$ by a checker which, on a description of length $k$, computes $m(k)$ this way using the original $I$, waits $`(m(k)+2)^k`$ steps, then uses $I$. This slowdown is constant for each description. At infinitely many new records of query length $k$ the current bound is exactly $m(k)$, and $k$ is unbounded. Thus no polynomial bounds the substituted computation. This observation concerns sequential black-box calls with no timeout, timing feedback or bypass. It does not exclude a faster implementation or an algorithm exploiting the code.

**Nearest query precedent.** [Chen and Flum, §8, Definition 3, Theorem 6 and Proposition 9, pp. 274–275](https://shelah.logic.at/files/95653/953.pdf#page=283) use bounded target parameters and enumerate possible threshold tables to turn a witness-producing reduction into a decision algorithm with an effective exponent. Their positive uniform construction asks once and searches for a first accepting run with a machine-dependent cost. The same distinction applies to a shortest checked word. Here the exact-length test has no witness-producing requirement. We specialize at one description and use finite thresholds nonuniformly. We do not infer a computable clock.

## Controls and limits

Run `python3 -B queries.py` here. [The wrapper control](queries.py) uses [the original fixed-word simulator](https://github.com/amcnamara/research-complexity/blob/799d9e9d8cf77f11fb5fb9f94508e085781276d3/programs/uniformity-logic/heads.py) on all words of lengths zero through seven, thirty tables including stalls and early halts, eight requested lengths and three cap rules. It checked 183,600 word cases, 7,605 positive, and 720 bounded answers. The clock control separately checked the first output at each of 463,862 ticks over 68 combinations of $`0\le N\le16`$ and $`1\le d\le4`$. It simulates the counter, leaving the language procedure abstract. The class implications are hand deductions.

A source accepting only at time 1 illustrates the failure of the [arbitrary suffix construction](cutoff.md) for equality. Its first word can be extended to the cutoff for time 2 and still passes the increasing cap. That construction preserves the first occurrence only. An internally checked exact length can preserve the full set of times, even when both constructions answer the same inclusive question. No implementation of the class equalities, independent review or priority determination is claimed.
