# How the research programs connect

Three programs study what happens when a short description has to do more work. A probability model must give consistent answers, a circuit must share intermediate values, and a proof must justify an answer on every input. The common question is **what happens to cost when one object has to work everywhere?**

[Research graph](https://amcnamara.github.io/research-complexity/#tree) · [Proof paths](https://amcnamara.github.io/research-complexity/#proof-paths) · [Shared archive](https://amcnamara.github.io/research-complexity/#archive) · [Running independent teams](../research/README.md)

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
    C --> T{"One output, every length,<br/>feasible at F minus one,<br/>superpolynomial size in NP?"}
    T -->|Only if proved| B["NP outside P/poly"]
    B --> D["P differs from NP"]
```

The arrows between programs are **proposed tests**. The last two implications use [Kardeş, Corollary 6.4](https://arxiv.org/pdf/2612.00464v1), where $F=\lceil\log_2(n+1)\rceil$ for $n$ input bits, and the inclusion of P in P/poly. No program has established the premise. A restricted lower bound can be valuable even when the transfer fails.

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
