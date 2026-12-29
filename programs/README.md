# How the research programs connect

Thirteen programs study what happens when a short description has to do more work. A probability model must give consistent answers, a circuit must share intermediate values, and a proof must justify an answer on every input. The common question is **what happens to cost when one object has to work everywhere?**

[Research graph](https://amcnamara.github.io/research-complexity/#tree) · [Proof paths](https://amcnamara.github.io/research-complexity/#proof-paths) · [Shared archive](https://amcnamara.github.io/research-complexity/#archive) · [Sprint briefs and settings](../harness/programs/README.md) · [Running independent teams](../harness/README.md)

```mermaid
flowchart TB
    accTitle: How one research program can test another
    accDescr: Representations supply consistency tests. Circuits expose the cost of sharing. Proofs track the cost of certifying a common answer. All three must pass quantitative checks before a result transfers.
    R["1 · Representation complexity<br/>Can one description serve every context?"]
    C["2 · Nonmonotone computation<br/>Which shared gates save size?"]
    P["3 · Guaranteed existence<br/>What does certifying an answer cost?"]
    R -->|Common witnesses across gates| C
    C -->|Counterexamples with shared wires| R
    R -->|Signed decompositions| P
    P -->|Tests against every allowed term| R
    P -->|Interpolation or lifting with explicit cost| C
    C -->|Small circuit as a candidate proof input| P
    C --> A["4 · Negation-Limited Circuit Lower Bounds<br/>Raise the budget L where circuits stay large"]
    C --> U["5 · Efficient Monotone Simulation<br/>Lower the budget U sufficient under a small-source assumption"]
    A --> M{"Same NP family and circuit model?<br/>U ≤ L on lengths excluding every polynomial?"}
    U --> M
    M -->|Verified, assuming small ordinary circuits| B
    C --> T{"One output, every length,<br/>feasible at F minus one,<br/>superpolynomial size in NP?"}
    T -->|Only if proved| B["NP outside P/poly"]
    B --> D["P differs from NP"]
```

The arrows between programs are **proposed tests**. The last two implications use [Kardeş, Corollary 6.4](https://arxiv.org/pdf/2612.00464v1), where $F=\lceil\log_2(n+1)\rceil$ for $n$ input bits, and the inclusion of P in P/poly. No program has established the premise. A restricted lower bound can be valuable even when the transfer fails.

## Three new routes to circuit lower bounds

The [December 27 literature search](2026-12-27-search.md) informs three independent sprints. Each team measures elapsed time from its own launch and reserves the last two hours for finishing work and review.

| Program and brief | New tickets through | Review at | First decision |
|---|---:|---:|---|
| 6 · [Hardness Magnification and Meta-Complexity](hardness-magnification/sprints/locality-barrier/SPRINT.md) | Hour 10 | Hour 12 | Can a method see a cost that disappears when a gate may compute any small function? |
| 7 · [Communication Complexity and Proof-to-Circuit Lifting](complexity-transfer/sprints/shared-computation/SPRINT.md) | Hour 6 | Hour 8 | Does the width argument survive merging different histories at the same node? |
| 8 · [Algebraic and Tensor Complexity](algebraic-complexity/sprints/boolean-transfer/SPRINT.md) | Hour 6 | Hour 8 | Which part of the formal obstruction can a Boolean implementation evade? |

```mermaid
flowchart TB
    accTitle: Proposed tests linking the three new programs
    accDescr: Proof width can be tested by lifting, while tensor and rank bounds have to survive Boolean evaluation. Both routes could supply the circuit bound needed by magnification if the target and cost agree.
    P["Guaranteed existence"] -->|Refutations and counterexamples| L["7 · Proof-to-circuit lifting"]
    C["Nonmonotone computation"] -->|Shared gates and reversed answers| L
    R["Representation complexity"] -->|Examples with different ranks| A["8 · Algebraic and tensor complexity"]
    L -->|Every valid output and arbitrary reuse| T{"Ordinary Boolean lower bound<br/>on the exact target?"}
    A -->|Every positive shift or a valid Boolean reduction| T
    T -->|Check lengths and exponents| H["6 · Hardness magnification"]
    H -->|Only if the full decision premise is proved| B["NP outside P/poly"]
```

The first common test uses the Minimum Circuit Size Problem. On a truth table of length $N=2^n$, the question is whether some circuit of size at most $n^k$ computes it, for one fixed $k$. A transfer has three costs to check.

* **Magnification · TARGET** owns the decision predicate and maps to yes and no instances. Count the entire table length after any padding.
* **Algebraic complexity · SHIFT** owns the rank estimate uniform over positive shifts. A lower bound at just one shift leaves the minimum open. Start with a general shift argument or an independently chosen control while the exact instance maps are unknown.
* **Lifting · GAME** owns the translation of a different search problem to this decision game. The reduction must decode every permitted differing coordinate in either direction and retain a useful bound after sharing.

The last two are alternative approaches. Neither has established the [decision premise](hardness-magnification/STATE.md). For a transfer between teams, compare the same published instances and record the first hypothesis lost before claiming an improvement.

## Two routes through uniform computation

These two programs ask what changes when a single algorithm has to handle every input size. Their [literature review and search record](2026-12-27-uniformity-transport.md) identify the closest results and the restrictions that may block a transfer.

| Program and brief | New tickets through | Review at | First decision |
|---|---:|---:|---|
| 9 · [Uniformity, Logic and Computational Self-Reference](uniformity-logic/sprints/bounded-invariance/SPRINT.md) | Hour 10 | Hour 12 | Can a distance limit on two reading heads retain the full proof-translation question? |
| 10 · [Information Transport and Machine Lower Bounds](information-transport/sprints/one-tape-time/SPRINT.md) | Hour 6 | Hour 8 | What must a deterministic machine do that a machine guessing a circuit can avoid? |

```mermaid
flowchart LR
    P["3 · Guaranteed existence"] -->|Compare proof costs| U["9 · Uniformity and logic"]
    U -->|Bounded inspection| L["One target system for all proof producers?"]
    H["6 · Hardness magnification"] -->|Cost of a prefix message| T["10 · Information transport"]
    T -->|Work per update| D["Time gain at arbitrarily small thresholds?"]
    U -.->|Test what a head can remember| T
```

The [logic implication](uniformity-logic/STATE.md) needs failure of an unrestricted uniform checker. The [machine implication](information-transport/STATE.md) needs a time lower bound strong enough to contradict the conditional simulation. Each is a separate sufficient route to P different from NP. A lower bound on an individual proof or on the memory used at one cut does not meet either requirement. In particular, two readers on a comparison word and an input head with a separate writable tape have different capabilities.

## Which costs survive a redesign?

**11 · [Structural Barriers and Computational Necessity](structural-barriers/README.md)** tests whether different lower-bound arguments fail because they charge work an equivalent computation can skip. The [opening sprint](structural-barriers/sprints/necessary-information/SPRINT.md) compares two cheap summaries with the cost of using them in sequence. Its [literature review](structural-barriers/LITERATURE.md) identifies known separations and the narrower quantitative question. The [proof register](structural-barriers/OBLIGATIONS.md) tracks what would have to survive a change of model.

The [December 28 closeout](structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/2026-12-28-043551-closeout.md) records the reviewed communication bounds and the limits of transferring them to other models.

## How hard is one bit of a guaranteed answer?

**12 · [PPAD and the cost of deciding one endpoint bit](ppad/README.md)** asks for the common colour of every endpoint other than a known source. The [opening sprint](ppad/sprints/forced-endpoint/SPRINT.md) tests which bounds from proof complexity and communication survive merging answers by colour and giving the algorithm access to the full circuit description. The [decision implication](ppad/CONTROL.md) explains why a polynomial-time lower bound on the promise would separate P from NP.

## What can two linear programs express together?

**13 · [Geometry and Topology of Computation](geometric-complexity/README.md)** asks whether the difference of two efficiently constructed linear optimization problems can encode the correlation polytope. The [opening sprint](geometric-complexity/sprints/cost-of-cancellation/SPRINT.md) tests what survives cancellation, changes of scale and arbitrary redesign. The [decision argument](geometric-complexity/CONTROL.md) gives the exact P versus NP implication and identifies its preprint dependencies. [Sprint settings](../harness/programs/geometric-complexity/sprints/cost-of-cancellation/sprint.json) The [three-hour marked-cover spike](geometric-complexity/sprints/marked-covers/SPRINT.md) tests whether one hyperbolic space preserves all scores. [Spike settings](../harness/programs/geometric-complexity/sprints/marked-covers/sprint.json)

The [three-hour cancellation spike](geometric-complexity/sprints/cancellation-boundary/SPRINT.md) compares the cost of two and three interactions per bit on one fixed family. [Sprint settings](../harness/programs/geometric-complexity/sprints/cancellation-boundary/sprint.json)

## The December 26 negation comparison

[Hardness preservation](negation-lower-bounds/sprints/hardness-preservation/SPRINT.md) and [conditional simulation](monotone-simulation/sprints/conditional-simulation/SPRINT.md) compare the same monotone NP-complete families. The [opening scoreboard](negation-bounds.md) defines the two budgets, their assumptions and the input lengths on which the implications can meet. Each supervisor records its own evidence and compares published revisions. Neither run needs the other to start first.

## December 26 mid-sprint priorities

The three December 25 Pacific runs share a decision rule for the rest of this window. A follow-up earns time if it can change the theorem's scope, settle attribution, independently test a consequential premise or establish a quantitative transfer. Preserve productive work through handback. A closer constant, another small instance or a cosmetic change of encoding needs a specific consequence to justify another ticket.

The following is a **target allocation at ordinary handoffs**, not a staffing report. Each role appears once. The opening briefs retain their original questions for comparison.

| Run | Structural theorems | Verification | Cross-program test | Attribution | Exploration |
|---|---|---|---|---|---|
| [neg-dec25](nonmonotone-computation/sprints/negation-budgets/SPRINT.md#neg-dec25-priorities) | BAND, SIGN, HOST, RESIDUAL | CHECK | SHARE | SYNTH | CHAIN |
| [total-dec25](guaranteed-existence/sprints/proofs-and-total-search/SPRINT.md#total-dec25-priorities) | ORDER, PRIMAL, SURPLUS, UNARY | CHECK, PARITY | LIFT | SYNTH | — |
| [rep-dec25](representation-complexity/sprints/consistent-representations/SPRINT.md#rep-dec25-priorities) | TIMING, COINS, DEPEND, MIX | CHECK | VALUE | SYNTH | RANK |
| Total | 12 | 4 | 3 | 3 | 2 |

PARITY is a second replication effort within the existing roster. Only CHECK can issue a formal pinned review. The cutoff remains 10:20:58 UTC and review remains 12:20:58 UTC on December 26. The priorities replace lower-value follow-ups within those hours. These dates confer no new launch authority.

### Cross-program challenge

Can a lower bound on the cost of signed cancellation in one model predict the cost of removing a resource in another? The three tests below can proceed independently on published evidence.

* **LIFT** tests whether an ordering or pigeonhole functional can bound the cost of representing a parity-cell distribution. The test must cover arbitrary allowed quadratic components, including cross interactions.
* **VALUE** tests whether compatibility of local representations predicts a bound for removing one shared complemented signal. The receiving circuit may redesign all gates and reuse wires.
* **SHARE** tests whether an inexpensive circuit for a specified comparison would yield a cheap identity for the same relation. Count distinct proof terms, coefficient mass and any increase from expanding shared subcircuits separately.

One elementary test for a proposed translation is worth applying first. Suppose a target representation costing $K$ translates to a signed sum of source terms of total absolute weight at most $BK$, within error $\epsilon$ of the source target $f$ in a specified norm. If a linear functional $y$ has absolute value at most one on every permitted source term, the triangle inequality gives

```math
BK \ge \lvert y(f)\rvert-\epsilon\lVert y\rVert_* .
```

Here the dual norm uses the same error convention. In particular, the weights of a normalized mixture always sum to one. Bounding only that sum cannot distinguish one label from a million. A label lower bound needs a charge that depends on the list, or a separate argument about individual components.

Success requires a new quantitative theorem in the receiving model. Record a prediction before the test, the exact source revision, a cost inequality in the required direction, a control dropping one premise and the receiving verdict. A failed transfer should identify the specific loss or counterexample. Keep proof status, attribution and independent replication separate.

## Where to begin

| Program and dashboard | Opening investigation | First independent challenge |
|---|---|---|
| [Representation complexity](representation-complexity/README.md) · [Graph](https://amcnamara.github.io/research-complexity/?program=representation-complexity#tree) | [The complexity of consistent representations](representation-complexity/sprints/consistent-representations/SPRINT.md) | Can the same representation handle contexts chosen after it was built? |
| [Nonmonotone computation](nonmonotone-computation/README.md) · [Graph](https://amcnamara.github.io/research-complexity/?program=nonmonotone-computation#tree) | [How much can one more negation save?](nonmonotone-computation/sprints/negation-budgets/SPRINT.md) | Can one monotone extension handle a growing interval of middle layers? |
| [Guaranteed existence](guaranteed-existence/README.md) · [Graph](https://amcnamara.github.io/research-complexity/?program=guaranteed-existence#tree) | [The cost of certifying guaranteed answers](guaranteed-existence/sprints/proofs-and-total-search/SPRINT.md) | Can signed weights beat the ordering control under every allowed refinement? |

### Three exchanges worth trying

1. **Representation and circuits.** A short expression on each piece of a partition may use incompatible choices. The [compatible squares analysis](../metrics/information-dec20b/j20-check-socs.md) supplies one place to look. The [central interval test](../metrics/2026-12-25-circuits/central-bands.md) asks for a single circuit that agrees on every layer. A candidate translation must reuse the same wire at each consumer and price any copies. A reconverging circuit that breaks the translation gives the first team a concrete missing hypothesis.
2. **Proofs and representations.** A mixture uses positive mass. A proof can use signed terms. The [ordering example](../metrics/2026-12-25-total-search/ordering.md) puts an exact ceiling on one positive dual and identifies where a signed improvement must pay. To transfer that ceiling, specify which allowed components correspond to violation indicators. A distributional approximation requires its own error analysis.
3. **Proofs and circuits.** Perfect matching already occurs in the [field-specific proof audit](../metrics/2026-12-20-cubic-matching-v3-audit.md) and [shared inversion bounds](../branches/shared-negation-lower-bounds-for-ordinary-bipartite-perfect-matching.md). Compare graph encodings and output conventions before using either theorem. A proof lower bound could rule out small circuits if every such circuit produced a small proof. An interpolation going from short proofs to small circuits supports the opposite inference. Matching is a control because unrestricted polynomial-size circuits exist.

## What a successful exchange records

Pin the source revision and name the receiving obligation. State the input and witness, access model, error, size and uniformity on both sides. Write the cost inequality in the direction needed. Give one test that can fail if a premise is removed. Record the receiving team's decision and any failed transfer. A plausible analogy goes in the frontier. An established implication needs an argument and its own review.

Each program has a [proof register](https://amcnamara.github.io/research-complexity/#proof-paths), state, frontier and strategy. Each run has its own supervisor, team and clock. Plans confer no authority to start. Use the shared [literature collection](../graph/knowledge/README.md), [December circuit guide](../metrics/2026-12-25-circuits/README.md) and published results on main after independent-review freezes. The historical information tree stays with representation complexity. The archive preserves positive and negative results across all programs.
