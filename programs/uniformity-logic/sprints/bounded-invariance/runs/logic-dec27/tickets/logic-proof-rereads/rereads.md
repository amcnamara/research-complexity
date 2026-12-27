# Repeated proof scans separate two requirements

**PROOF · candidate results for the [proof obligation](../../../../../../OBLIGATIONS.md).** With a fixed bound on the number of sweeps, the squared-logarithmic inspector suffices for translation. With arbitrary rereads the **finite soundness** test already recovers unrestricted bounded halting, even for a producer with two possible custom outputs. Those two outputs make **translation** trivial for all sound members of that example. For the actual varying-output question the ordinary implication remains open. A [shared-oracle separation](barrier.md) rules out a proof that also works with the stated oracle access.

The ordinary characterization below moves the open implication to one specific language of padded, ordered formulas. The [graph lemma](splice.md) and [oracle construction](barrier.md) explain why checking those formulas on arbitrarily supplied inputs can differ from inspecting a blank machine.

## What changes

Use the [exact W convention](../logic-proof-space/windows.md) at `7be3c90d3bfa98fcb51e232a3c2546e0284ea21c`. A candidate $`D_d`$ returns a fixed tautology $`\tau`$ on the empty proof and $G(x)$ on $0x$, for the fixed padded truth-table surjection onto TAUT. On $1x$ it has binary access to the length $`m=|x|`$ and one read-only two-way head on the marked proof string $x$. Write

```math
 L(m)=\lceil\log_2(m+2)\rceil,\quad q=a(m+2)^h,\quad w=kL(m)^2.
```

The positive integers $a,h,k$ and the finite deterministic producer are in $d$. Enforce $q$ steps, at most $w$ visited cells per work tape, and an append-only output of at most one bit per step. The output must be a negated flat CNF with nonempty clause list and nonempty clauses. Every variable number $j$ is in $`[0,q)`$ and the running maximum $H$ in printed literal order must satisfy $`H\lt j+w`$. A timeout, invalid description, fault or malformed final output gives $`\tau`$ on the custom branch, with partial output discarded. **R** drops only the corresponding retreat test on proof positions. A globally sound candidate is already complete.

Write $S(C)$ for one deterministic polynomial-per-description test on **all** candidates in $C$ for soundness of every custom proof through unary length $n$, including length zero. Write $P(C)$ for the existence of one total polynomial-time surjection $V$ onto TAUT such that for every sound candidate $`D_d`$ in $C$ some polynomial-time translator $`T_d`$ satisfies $`V(T_d(z))=D_d(z)`$ on every full proof $z$, as exact strings. No translator selector, common degree or supplied bound for the inspector is assumed.

In $`H_2`$ one deterministic algorithm decides, in polynomial time per fixed description $M,c$, whether some initially blank nondeterministic one-sided multitape computation first accepts at actual time $`t\le n`$ visiting at most $`cL(t)^2`$ cells per tape including the origin. The positive integer $c$ belongs to the description. Write $`H_\infty`$ for the same existence assertion about a single inspector without the visited-cell test. All query bounds are unary.

| Access to the custom proof | Finite soundness | Translation into one system |
|---|---|---|
| Fixed crossing bound at each cut | Equivalent to $`H_2`$ | Equivalent to $`H_2`$ |
| Arbitrary rereads with only the two outputs below | Equivalent to $`H_\infty`$ | Identity always works on the sound competitors |
| Arbitrary rereads with the R output convention | Equivalent to $`H_\infty`$ | Equivalent to p-optimal proofs for the padded language $Z$ below |

## A fixed number of sweeps suffices

More generally fix a positive integer $b$ per description. Count crossings in **both** directions together, at each cut between consecutive positions on the marked proof, including the cuts next to its two endmarkers. Filter outputs to $`\tau`$ on a run crossing any cut more than $b$ times. Call this class $`C_b`$. A fixed number of complete alternating sweeps with pauses is included. Charge the return walks as well. A last partial traversal uses at most one more crossing per cut. The result covers all original producers respecting this bound even if the bound is only a promise about their runs. The filter protects the target on arbitrary descriptions. It is a polynomial-time operation for a fixed description. If desired an R producer implements it by replaying for each cut separately before printing anything, then replaying once to print, with enlarged clock and constants.

**Claim.** $`H_2`$ implies $`S(C_b)`$ and hence $`P(C_b)`$, even with $b$ supplied in the fixed description. Since the [length-only reflection producers](../logic-proof-space/proof.md) make no proof head movements, either of the latter assertions also gives $`H_2`$ by the pinned construction.

### A local test with one consistent proof

At a guessed length $m$ seek one false custom output. Combine the producer with the [streaming output check](../logic-proof-space/windows.md). Each simulated producer step reads its current proof symbol, updates the other tapes and may emit a bit, which the parser processes before the next step. Include in a configuration all control states, work tapes and positions, the step count, proof and length-track head positions, the partially read token including any subscript prefix, syntax state, disjunction and conjunction flags, running maximum name and a refuting assignment window of $w$ bits. In the oracle model also include all pending query information. Every update uses $`O_d(L(m)^2)`$ cells. The proof content itself is external to this configuration.

For clarity, when a name increases the maximum, retain the bits for addresses still live and guess the new ones. For a printed literal read the bit at its offset from the maximum. Reject forbidden names. Once a name falls out it cannot legally recur. The [buffer lemma](../logic-proof-space/Windows.lean) gives one assignment to all names exactly when the legal successive buffers agree on overlap. Require an in-budget halt with a complete legal output and a true inner CNF. All fallback cases reject as error witnesses. A literal or even a binary digit code can straddle a turn. Comparing just the producer's work tapes, or starting the refuting buffer over on a new sweep, would lose this guarantee.

Decorate each proof cut by a chronological list of at most $b$ tokens. A token is a crossing direction, the time of the move counted **after** the step and the full configuration after that step. The proof position must be the arrival cell. Require times from 1 through $q$, strictly increasing in each list. Use the same list on the two sides of a cut. Add an initial arrival at the prescribed starting cell with time zero and the true initial configuration. Guess a single terminal cell and halt time $`u\le q`$. Put a terminal token there at virtual time $u+1$, external to the crossing lists. No crossing time may exceed $u$.

Scan cells from left to right. Guess a data bit once at that cell, or take the fixed endmarker. Store only the previous and next cut lists. The exterior lists must be empty. For each cell require the following local conditions.

1. Treat each incoming token as an arrival and each outgoing token as a departure. Merge the two cut lists by time and include the special tokens. Reject local ties. Require an alternating sequence of arrival and departure pairs starting with arrival and ending with departure, or the empty sequence. The terminal token counts as the last departure there.
2. From each arrival, simulate with **this same cell symbol**. Up to the paired ordinary departure all preceding steps stay on the cell. The last step crosses the indicated cut in the required direction and produces exactly the recorded time and configuration. Check every step and all budget and buffer rules. In particular no earlier halt is allowed.
3. A visit ending in the terminal token takes only stationary proof-head steps through time $u$. Require precisely the accepting error check then. It may take zero such steps if the move onto the cell halted. The virtual tick makes its endpoint strictly later without adding to the actual simulation clock.

Each real crossing is now both a checked departure and the identical arrival at its neighbour. After fixing the chosen bits and local computations, follow successors from the initial token. Every token except the terminal has a single successor, every token except the initial one has a predecessor and stamps strictly increase along visits. Following predecessors must lead back to the initial token. Thus every token belongs to the same finite run, with no disconnected tours. The shared outgoing and incoming configurations make all the visits concatenate, including those made in the opposite direction to the checking scan. This proves soundness. Conversely take the proof bits, cut records and refuting assignment from any genuine bad output surviving the filter. The local checks accept, proving completeness.

The total stored list data are $`O_d((b+1)L(m)^2)`$ bits. Reuse prefixes of the blank work tapes for every new cell. There are $m+2$ cells and at most $2b+2$ incident tokens per cell. Each local simulation lasts at most $q$ producer steps with polynomial overhead for bounded copies, parser updates and arithmetic. These loop bounds give an effective polynomial majorant per description. The [increasing prefix and parallel clock](../logic-proof-space/windows.md) therefore compile the test to one blank machine with an effective cap coefficient absorbing $b$. Its accepting time $`F_d(m)`$ is increasing, at least $m$, independent of the successful branch and polynomial in $m+1$ for each fixed description. The visited bound at that **actual** time holds. Negating the inspector at $`F_d(n)`$ gives exact soundness through $n$.

The [timed system construction](../logic-proof-space/proof.md) now applies with this filter. On a framed description, proof and unary fuel, time the entire operation including decoding the description, inspection through the custom length, the actual filtered producer and output. Return $`\tau`$ on failure or timeout and preserve the fixed complete branch. On a sound filtered description the translator runs this operation while counting its steps and prints the frame with exactly that fuel. This is polynomial per competitor, even with no supplied degree. Checking the filter on the requested proof is essential when the trace search ignores other proofs exceeding $b$.

## Arbitrary rereads recover full finite soundness

**Claim.** $`S(\mathrm R)`$ is equivalent to $`H_\infty`$. The implication to unrestricted inspection already needs only two possible custom outputs

```math
 \tau=\neg\big((X_0)\land(\neg X_0)\big),\qquad
 \rho=\neg\big((X_0)\big).
```

Here $`\rho`$ is false when $`X_0=1`$.

Given an unrestricted blank nondeterministic multitape machine $M$, produce a single description for the following R producer. A possible proof $x$ of length

```math
 m=J_M(t)=b_M(t+1)(t+2)
```

records $t+1$ rows. Here $`b_M`$ is a fixed sufficient block length. A row has a header block for state and one selected joint transition, or a terminal tag on the final row. Then come $t+1$ cell blocks at positions zero through $t$, each giving all tape symbols and head marks there. This accommodates every computation of $t$ steps from the origin. Enforce canonical block syntax.

Recover $t$ from the length, rejecting a gap. Check initial blank tapes and origin heads, exactly one head per tape per row, the initial state and the terminal accepting state. At every earlier row check one legal transition of the displayed state on the tuple of scanned symbols and verify its simultaneous writes, moves and next state, including boundary behaviour. Check every unscanned cell is unchanged. Include a possible immediate halt when $t=0$. Print $`\rho`$ just for a legal accepting computation and $`\tau`$ otherwise.

Nested loops over rows, positions and tapes can shuttle the one head between named blocks on the read-only proof, checking exact equality on every revisit. Only a constant number of counters of $`O_M(L(m))`$ bits and a bounded number of blocks are needed. Even a full return to the start for each access costs polynomial time. Choose effective constants to cover all the loops and both outputs. Every name is zero. The procedure does not guess a new bit when revisiting an address. This point is why the history proof can be much larger than the work tapes.

Now $M$ has an accepting computation through time $n$ iff this candidate has a bad custom output through $`J_M(n)`$. The length map is strictly increasing and independent of any witness. This gives one uniform reduction including both polarities of the yes/no decision.

In the opposite direction use an unrestricted blank machine to guess $m$ and store one entire $m$-bit word. Simulate the exact checked producer with all its rereads. Store its output and guess consistent values for the at most $q$ names below $q$. Check that the inner CNF is true, rejecting any fallback. This is polynomial time with an effective majorant per description. Again use the increasing clock to test exactly the lengths through $n$. No space cut is now imposed. This proves the claim. In fact setting aside the two-output example, arbitrary malformed custom outputs can never make this reduction accept.

**Why this gives no translation lower bound.** In the two-output subclass all sound functions on full proofs are identical. They give $G(x)$ on $0x$ and $`\tau`$ elsewhere. Choose that single system and the identity translator unconditionally. The reduction above concerns the outputs of candidates that can be unsound. It cannot be used to infer $`H_\infty`$ from the mere existence of $`P(\mathrm R)`$.

## An ordinary characterization of actual translation

Call a nonempty language $Y$ eligible here if its **complement** is accepted by a nondeterministic machine with a two-way read-only input, polynomial time and $`O(L(n)^2)`$ work cells per tape on inputs of length $n$. The bounds are simultaneous, with constants per machine. For a language $Y$, a p-optimal proof system is one polynomial-time surjection onto $Y$ admitting a polynomial-time exact translator from every such surjection. No oracle is used in this characterization.

**Theorem.** The following are equivalent.

1. $`P(\mathrm R)`$.
2. Every eligible $Y$ has a p-optimal proof system.
3. One particular padded language $Z$ defined below has a p-optimal proof system.

Consequently the missing direction from $`H_2`$ is a question about proof systems for languages with a small-space counterexample computation on an **arbitrary supplied input**. It is stronger in scope than obtaining a verifier for one identical sound output. No strict ordinary separation is asserted.

### One compiler for arbitrary polynomial-time outputs

Use this consequence of rereads. If a fixed polynomial-time transducer $f$ on strings $p$ prints negated CNFs with name retreat bounded by $`cL(|p|)^2`$ and all subscripts polynomially bounded in $`|p|+1`$, an R candidate can realize every $f(p)$ on a polynomial-time computable proof $`1H_f(p)`$. On any other custom proof it gives $`\tau`$ or another genuine value of $f$. In particular, if every value of $f$ is a tautology the candidate is sound.

Include $p$ and a complete deterministic history, clocked by a known polynomial in $`|p|+1`$, in $`H_f(p)`$. Use a separate delimited field for $p$, so $`|H_f(p)|\ge|p|`$. Use the preceding row check with the specified input and the deterministic transition rule. For example, allow the full clock plus one positions on each work tape and record whether each step appended a bit and which bit. The initial input is checked by addressing its field. Enforce the clock, correct halt and all output annotations. A binary counter for a bound can be clipped at the available proof length plus one when checking lengths. This validation costs logarithmic work space in the history length and polynomial time even on malformed proofs. After success, reread the output annotations in order and print them. The enlarged length only increases the allowed retreat. Take the outer clock large enough for validation, printing and the largest subscript. On a failed check use the fixed fallback. The map $`p\mapsto H_f(p)`$ runs the given polynomial-time computation and writes its polynomial-size history. This is an actual proof map.

### From R to all eligible languages

Assume 1 and fix its target $V$. For each eligible $Y$ there is a polynomial-time map $`z\mapsto F_z`$ to negated CNFs with

```math
 F_z\in\mathrm{TAUT}\quad\Longleftrightarrow\quad z\in Y,
 \qquad \text{name retreat }O_Y(L(|z|)^2).
```

Here is the needed modification of the [two-row construction](../logic-proof-space/proof.md). Choose a fixed time polynomial and squared-log work cap for the complement machine. Code its state, joint move choice, work symbols and work heads as there. Use stationary copies **after accepting** to fill the fixed clock, since the work budget here is a function of the supplied input length. There is no actual-time test in this definition. A rejecting halt cannot reach acceptance.

The new issue is the read-only input of length $`n=|z|`$. Store its head position in binary, including the two endmarkers. Prohibit unused codes. For each possible current position and transition choice, use that code and the selector as antecedent. Forbid the combination if its read symbol differs from the actual input bit or marker or if the move is illegal. Otherwise imply the correct next code bit by bit. Negating a conjunction of specified bits gives one disjunction, so these implications are clauses. Arbitrary clause lengths are permitted in R. The lookup may cost polynomially many printed clauses but uses $`O(L(n))`$ slots per row. It takes no slot for each input position. Include the initial input head condition, work boundaries, accepting final condition and full unchanged-cell check. Thus the inner CNF has a satisfying assignment exactly for an accepting computation on $z$.

Allocate $`r=O_Y(L(n)^2)`$ slots per row and use only numbers in $`[ir,(i+2)r)`$ in block $i$ in increasing block order. This bounds **every** retreat by less than $2r$, even across large input lookup lists. All subscripts are polynomial in $n+1$. The construction includes length zero using the two markers. A contradictory pair of units represents an impossible constraint, and redundant tautological clauses can ensure nonempty syntax.

Choose $`z_0\in Y`$. The target for $Y$ accepts a framed pair $(z,y)$ and returns $z$ if $`V(y)=F_z`$, else $`z_0`$, also on malformed inputs. It is sound and onto by reflection and surjectivity of $V$. No inversion of $`z\mapsto F_z`$ is required.

Fix an arbitrary polynomial-time proof system $Q$ for $Y$. The function $`f(p)=F_{Q(p)}`$ has the required bounds for the history compiler, since $`|Q(p)|`$ is polynomial in $`|p|+1`$. Its outputs are tautologies. Let $T$ translate its sound compiled R competitor into $V$. The map

```math
 p\longmapsto \big(Q(p),T(1H_f(p))\big)
```

is polynomial-time and preserves the exact output $Q(p)$. This proves 2. The constructed target depends only on $Y$, its fixed reduction and $V$, never on $Q$.

### A single padded language suffices

Let $Z$ consist of strings $`1^N0C`$ where $`N\ge1`$, $C$ is a well-formed negated CNF of bit length at most $N$, each name lies below $N$, every retreat is strictly less than $`L(N)^2`$, and $C$ is a tautology. Its complement recognizes invalid syntax or bounds deterministically, and on a well-formed string guesses a streamed falsification by the name window. It needs polynomial time and squared-log work cells in the full input length. The language is nonempty, so 2 gives 3.

Fix a p-optimal $Z$ system $U$. A single system for TAUT uses the old fixed branches and on $1y$ returns the formula field of $U(y)$. It is total, sound and onto. Given a sound R competitor, on $x$ compute $`C=D_d(1x)`$ including any fallback. Choose, for example,

```math
 N=(m+2)^{2k}+q_d(m)+|C|+2,\qquad m=|x|.
```

Since $`2\log_2(m+2)\ge L(m)`$ for all $m$, we have $`L(N)\ge kL(m)`$ and $`L(N)^2\ge kL(m)^2`$. The padding dominates every actual name, including the fallback name zero, and is polynomial per competitor.

Make a proof system for $Z$ that returns this padded string on $1x$ and on $0x$ uses a fixed complete system for $Z$, with a fixed member on the empty proof. Such a baseline parses a proposed padded string, checks all bounds and uses a further truth-table pad just as for $G$. A polynomial-time translator $S$ into $U$ exists by 3. Translate a custom proof $1x$ to $`1S(1x)`$ and copy the other branches. Removing the padding recovers the very same string $C$. This proves 1.

Together with the pinned result and the inclusion of the length-only competitors this gives the ordinary implications

```math
 H_\infty\ \Longrightarrow\ P(\mathrm R)\ \Longrightarrow\ H_2.
```

The first follows from finite soundness and measured simulation. The second already uses just the length-only custom producers. The reverse of the second is the outstanding implication.

## How the oracle result tests the implication

The [relative construction](barrier.md) uses the same oracle for the inspector, target, producer and translator, including the computation of every finite summary. On custom outputs it permits oracle atoms of at most the window length, with all variable arguments charged in order. The preceding bounded-crossing inspection still works with that access. But the implication from $`H_2^A`$ to $`P(\mathrm R)^A`$ fails. A candidate can reread a proof of a clique in a specified row and output a claim about the absence of any mark in that row. For one fixed surviving target, every translator is forced to miss a true output on some proof of the same globally sound competitor.

An equivalent way to see the **consequence** for a language is to enlarge $Z$ to $`Z^A`$ by permitting oracle atoms with at most $`L(N)^2`$ arguments. Its complement still has the stated time and work bounds, charging the entire query tape. The preceding padding from a sound R system to a proof system for $Z$ still works, because the custom arity bound fits under the padded window and both machines can query the same oracle. Thus this $`Z^A`$ has no p-optimal oracle proof system. Only this direction of the padding argument is needed. The history compiler for unrestricted polynomial-time sources might face long oracle queries, and no simulation of such queries in a short work tape is assumed.

The [short-program lemma](splice.md) is essential to this test. The hidden facts are individually short enough to query. A single summary able to detect a row carrying both a clique and a payload could spoil the construction. The new comparison changes neither the permitted time of a translator nor its access to the short summaries. What changes from the ordinary question is the common oracle and the corresponding interpretation of oracle atoms. This is a barrier to proofs valid with that access, without a conclusion about ordinary nonexistence.

## Verification and decision

[Crossings.lean](Crossings.lean) proves that one run contains all tokens when successors are unique, the terminal stays fixed and each token except the initial one has a strictly earlier predecessor. It proves that checked local paths then concatenate to a path between the required global endpoints. These are abstract hypotheses on the logs. Lean does not check the parser, machine encoding or clocks. [Splice.lean](Splice.lean) and its precise scope are described in the graph lemma. Both files were checked with Lean 4.19.0 at trust zero. The printed dependencies of `one_run` and `stitched` are `propext`, `Classical.choice` and `Quot.sound`.

From the repository root run

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-rereads
python3 -B "$d/scan_checks.py"
python3 -B "$d/probe_checks.py"
node graph/github_math.cjs "$d/rereads.md" "$d/splice.md" "$d/barrier.md"
cd lean
"$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 "../$d/Crossings.lean"
"$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 "../$d/Splice.lean"
```

[Scan controls](scan_checks.py) check 127 two-sweep records with a token split across the turn, rejecting 4,614 individual changes to timestamps, parser states or buffers. They check 63 short two-tape histories and reject 8,184 single-bit changes. A 267,288-bit history of 257 joint moves passes and a mixed write at the last move fails. The separate [probe checks](probe_checks.py) exercise only finite transcripts and the two choices of the diagonal. Neither script implements an inspector.

**Decision.** Retain the bounded-crossing comparison. Treat the full finite-soundness equivalence, language characterization and relative obstruction as hand proofs requiring review. Prioritize an independent check of the single-time marginals in the splicing argument and the induction preserving all earlier summary addresses in the oracle. For the ordinary direction the first missing step is a polynomial-time translation into one system for $Z$ from the blank-machine inspection premise. Verifying all candidate proofs through a length would assume the unrestricted inspection assertion instead.

## Precedents and coverage

- [Hennie, Section II](https://www.eecs.tufts.edu/~aloupis/comp260/lectures/hennie-1965.pdf#page=5) records boundary crossing sequences. The [1978 comparison of visits, crosses and reversals](https://doi.org/10.1016/S0019-9958(78)90289-9) distinguishes the resource measures. Our cuts are on the read-only proof. The histories at them include the full bounded work configuration and the parser and assignment state. The per-cut test does not assume a fixed bound on the total number of turns.
- [Meßner and Torán, proceedings Lemma 7](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/messnertoran.pdf#page=5) use a logarithmic-space check of a whole computation history to move complexity between a proof system and its translator. [Chen, Flum and Müller, pp. 5–6](https://basics.sjtu.edu.cn/~chen/papers/EATCS.pdf#page=5) describe finite soundness, unary fuel and a first-error search. The [earlier proof ticket](../logic-proof-space/proof.md) accounts for the original name window and the increasing time map. The issue here is the extra power of rereading one immutable, arbitrarily long proof.
- Downward transfer of p-optimality to nonempty many-one preimages is due to [Köbler, Messner and Torán](https://doi.org/10.1016/S0890-5401(03)00058-0), as stated by [Egidy, Glaßer and Herold, MFCS 2023, Proposition 2 and Corollary 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol272-mfcs2023/LIPIcs.MFCS.2023.44/LIPIcs.MFCS.2023.44.pdf#page=5). The direct proof here also needs that the proposed proof of the image is available from an R producer with the stated subscript, work and output costs.
- [Ben-David and Gringauze, ECCC TR98-021, Section 4](https://eccc.weizmann.ac.il/report/1998/021/download/#page=7) treat the oracle connective and relativized output systems. [Baker, Gill and Solovay, Theorem 3](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=6) use an unqueried word in an oracle separation. The [local oracle construction](../logic-oracle-space/separation.md) protects its summaries by a query-length threshold. In the present obstruction the individual edges and payloads are short. The difficult part is preserving rejection by all polynomially many short summaries when a large clique is inserted.
- [Göös, Pitassi and Watson, Section 3.3](https://doi.org/10.1137/17M115339X) motivate the partition by heavy coordinates. The splicing argument only needs individual-coordinate bounds, followed by independent sampling **between** two segments conditioned on the same block. [Nondeterminism and the clique problem](https://doi.org/10.1016/j.ic.2024.105260) considers a sequential tape and a stop on further writes. [De Rezende et al., Theorems 1.1–1.3](https://arxiv.org/pdf/2605.10941#page=4) study dense random graphs, refutations and communication. Our graph promise, resource measure and polarity differ. The program has arbitrary signed edge access and must reject every graph with no clique of the stated size.

Searches covered the published program index, historical and semantic matches, the academic graph and external sources for crossing sequences, space-restricted proof systems, relativized optimality, clique queries and density restoration. Historical vectors were stale. S2AG CS dated 10 November 2026 has citing years from 2020, the arXiv supplement reached 25 December 2026 and Crossref-to-arXiv covered July 2026. I checked citation and reference lists under the journal or proceedings keys and available preprint keys including arXiv 1703.07666, 2304.14702, 2602.02294 and 2605.10941. The lifting preprint had links where its journal DOI had no local match. Several older records lacked outgoing references. Some scans or report pages were available only in indexed extracts. I used the MFCS restatement for the downward transfer. These comparisons do not establish priority.
