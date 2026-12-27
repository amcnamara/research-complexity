# Two proof heads, finite inspection and exact translation

**Decision for the [proof obligation](../../../../../../OBLIGATIONS.md).** Retain the following candidate equivalences. The ordinary existence questions remain open. The separation below concerns proof lengths inside restricted targets.

Let $`L(m)=\lceil\log_2(m+2)\rceil`$. Two named one-way heads see one marked $m$-bit proof with a separate binary length track. Charge the gap through the final move. Keep the squared-logarithmic work and name bounds and the common complete branch. Write $S$ for finite soundness on every description and $P$ for exact polynomial-time translation from all sound members into one unrestricted TAUT system. Let $R$ allow arbitrary proof rereads. All conventions and reductions are in [the compiler proof](compiler.md).

| Gap | Finite soundness | Common-target translation |
|---|---|---|
| $`L(m)^2`$ | Equivalent to $`H_2`$, as for fixed sweeps | Equivalent to $`H_2`$, as for fixed sweeps |
| $`\lfloor m^{1/d}\rfloor`$ for each fixed integer $`d\ge2`$ | Equivalent to $`H_\infty`$, as for $R$ | Equivalent to $P(R)$, or p-optimality for the [padded formula language](compiler.md#consequences) |

Here $`H_2`$ and $`H_\infty`$ each require one deterministic inspector, polynomial per fixed description, for blank nondeterministic acceptance through a unary bound. The first charges $`cL(t)^2`$ visited cells per tape at actual acceptance time $t$. The second imposes no space test. The remaining ordinary comparison is $`H_\infty\Rightarrow P(R)\Rightarrow H_2`$. Neither converse about $P(R)$ follows here.

### What changes at the boundary

- **Small gap.** The interval between the heads fits in one forward reader's work space. The same interval limits how much information can pass from the first half of a printed string to the second. The [output cut argument](outputs.md) gives one sound two-sweep producer with no polynomial-length simulation in any sound small-gap target, even allowing the complete branch. Thus equality of the common-target criteria does not give such a simulation.
- **Power gap.** A translator can compute one deterministic history on the **supplied** proof. A verified final tape lets the trailer release the original filtered output after the last check. All wrong or truncated histories give exactly the fallback. Length and time are polynomial per fixed description and power. The gap holds intrinsically even on rejection. Guessing a candidate proof and a refuting assignment is a different operation used only for the finite error test.
- **Cost.** For fixed crossings, degree $d$ in the custom proof length suffices for simulation at the power gap. It is necessary already for two sweeps. From power parameter $d$ to $`e\gt d`$, padding to $`\lceil m^{e/d}\rceil`$ is sharp to leading order. In the small-gap target the worst-case lengths from $R$ and from parameter $d$ have respective rates $`2^{\Theta(\sqrt m)}`$ and $`2^{\Theta(m^{1/(2d)})}`$. The lower bounds apply along explicit infinite length sequences, to almost all labels of the respective diagonal examples. The upper maps charge all padding.
- **Target choice.** Whenever a common unrestricted target exists, [one may choose a target in any one fixed power class](targets.md). A single function realizable at **all** powers cannot polynomially simulate even the displayed two-sweep source. The distinction already holds for a collection consisting solely of that source.

## Earlier results and scope of the transfer

The starting [fixed-crossing and arbitrary-reread results](../logic-proof-rereads/rereads.md) are pinned at `0586ba6aa2219ad8ef1d533ebe930dd4ecc35860`. The [squared work and name argument](../logic-proof-space/proof.md) at `7be3c90d3bfa98fcb51e232a3c2546e0284ea21c` supplies the exact-time reflection, increasing unary clock and measured translator. The [complete branch](../logic-proof/sparse.md) at `79a3d2e5a899923a6b2e4859ec1953f2d94ee06e` charges a full truth table in the number of distinct atoms. The [mass separation](../logic-proof/mass.md) at `a8762de23283556440c06c8e494b37c1d7a7a2e0` already rules out short translations into one signed-unit proof system. Here an output cut rules out short proofs in **every** target with the small gap and these branch conventions. Neither statement rules out an unrestricted p-optimal system.

The following reviews concern finite-state **recognition**. None certifies an output-preserving compiler.

| Reviewed material | Use here |
|---|---|
| [SYNTAX review](../logic-check-heads/review.md) at `891693dccf1ae0b6718f33834b45dce0b98a9944`, launch `799d9e9d8cf77f11fb5fb9f94508e085781276d3` | Checked square-root reduction, one joint history, inclusive unary cutoff. Its constant-factor checked cap alone would not justify the exact intrinsic cap. |
| [Power review](../logic-check-power/review.md) at `fec44c18384d5432d7d492df163ca052612d3b12`, CLOCK `1adb9660b57cfce23be8cfee0a02012f03d060d9` | Alternative finite lower bound using the reviewed all-word verifier and increasing length map. |
| [Squared-gap review](../logic-check-square/review.md) at `08c0f3efc94db0961a5bb56e0cf6101767e47172`, CLOCK `3352be8b3eb7c38c18ca76192e0b9983cd5e2000` | Alternative finite lower bound for the actual-time space test only. Print $`\rho=\neg((X_0))`$ on acceptance and the fallback otherwise. |

On these recognizers a repeated state and two positions on a fixed input cannot precede a first later acceptance. A counter through the finite configuration bound suffices to time out without changing the accepted words. Carrying the binary length and work tapes in this ticket lets the new compiler verify a simpler layout. Its verification of the final output and its proof map are separate hand deductions.

## External comparison and priority

[Chen and Flum, *A Parameterized Halting Problem*, Sections 2 and 4 and Theorem 34](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31) give the unrestricted equivalence with p-optimal propositional proofs. Their yes answer for bounded halting is **absence** of acceptance through the bound. Complement this answer for our convention. For finitely many machine descriptions of each given size one can take the maximum of the individual exponents without computing it. [Their Theorem 7 on logics](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) and the [Chen, Flum and Müller finite guard, pp. 5–7](https://basics.sjtu.edu.cn/~chen/papers/EATCS.pdf#page=5) give the surrounding motivation.

For clarity, the unrestricted comparison also follows by the following two direct transfers for the present tape model.

1. From $`H_\infty`$, check finite soundness of arbitrary syntactically polynomially clocked transducers. A blank machine guesses the length and word once, buffers and parses the output and guesses consistent assignment values for its distinct names. Malformed outputs and timeouts count as errors for these unrestricted candidates. The increasing clock synchronizes the unary bound. A common guarded simulation with measured unary fuel translates every genuine proof system. Choose a clock covering the given polynomial-time system. Malformed frames yield a fixed tautology.
2. From an unrestricted p-optimal system, use the [exact-time stationary reflection argument](../logic-proof-space/proof.md#reflection-with-only-the-length-as-input) with positions zero through $t$ in every row, since a unit head cannot go farther in $t$ steps. The resulting formulas and producer are polynomial in $t+1$ per description. No retreat test is needed for unrestricted competitors. The same race between least acceptance and translation on canonical proofs gives $`H_\infty`$.

This accounts for the full implication retained by **finite** inspection at fixed powers. It does not convert the translation-only assertion into unrestricted p-optimality.

[Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051#page=5) compare adjacent configurations with two one-way heads. [Glaister and Shallit, Theorem 1](https://cs.uwaterloo.ca/~shallit/Papers/nfa.pdf#page=2) distinguish diagonal pairs by states of a nondeterministic automaton. The additional record here includes both current positions and the live interval of a shared proof. Its size in bits controls proof expansion for a family whose mixed outputs still satisfy the parser. [Krebs et al., *Small Depth Proof Systems*, introduction](https://arxiv.org/pdf/1307.4897#page=1) use systems defined by their ranges and restricted output circuits. The resource here is information passed across a sequential output cut, with a fixed unrestricted truth-table branch also available.

I searched the scoped programs index and the cumulative history for two-head gap, proof translation, output cuts, equality, copying and splicing. The semantic history search reported stale local data. I followed the published proof, clock and review records above at their pinned bytes. The academic graph used S2AG CS 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv release 316 with metadata through 2026-12-25 and Crossref-to-arXiv links dated 2026-07. Searches included multi-head automata, the parameterized halting problem, lower bounds for nondeterministic finite automata and restricted proof systems. I checked both references and citing works for the identified records, including the DOI and arXiv pairs for `0906.3051` and `1307.4897`. For the automata survey there were seven S2AG citing records and no indexed S2AG references. The distinguishing-pairs record had fourteen citing records and no indexed references. Earlier and unlinked work can be missed. The primary statements above were checked online. **Priority remains open.**

## Checks and review recommendation

Run `python3 -B controls.py` and `python3 -B strings.py` here. From the repository's `lean` directory, run the pinned Lean executable with `-t0 -DwarningAsError=true -j1` on each Lean file. Both import `Std` only.

| Check | What it establishes |
|---|---|
| [Rows.lean](Rows.lean) | Release from a deterministic chain after verification, length monotonicity, prefix room, final offsets and movement inequalities. |
| [Cut.lean](Cut.lean) | Replay and splice for monotone heads, selected-index disagreement, label uniqueness under trace soundness, and integer comparison for power transfer. |
| [controls.py](controls.py) | 62 small histories, 341,712 proper prefix lengths including all smaller admissible layouts, 8,610 mutations, 4,224 guard valuations, 15,018 agreed intervals, 31,420 power transfers and 49,158 padding tests. Also 276 two-sweep examples including late faults and 30,720 moving-window tests. |
| [strings.py](strings.py) | 127 filtered examples with 16 different binary formula strings. Includes malformed or late outputs, work faults, a last-step halt, a non-tautology, an out-of-range subscript and excessive retreat. All 381 final-row faults, recognized shorter lengths or trailing bits give the fallback. |

Lean 4.19.0 reports at most `propext` and `Quot.sound` across these declarations. The [row proof](compiler.md#verification-boundary) and [cut proof](outputs.md#formal-scope) give per-declaration dependencies. The finite checks use simplified row transitions. The binary formula control models the final copy phase given the filtered answer. No test is a full machine compiler. The machine encodings, clock and work estimates, application of the abstract traces, counting, and proof-system transfers are hand arguments.

**First review test.** Change a final count after a complete formula has already streamed and compare it with a corrupted final row in the delayed compiler. The shorter construction uses the pinned host discard. The delayed one prints the fallback itself. Then try joining two diagonal proofs when the heads agree at one endpoint but disagree at the other. A valid cut record must retain both endpoints. A further ordinary result about existence would need to settle an implication involving $P(R)$ or produce an inspector, beyond these proof-map bounds.
