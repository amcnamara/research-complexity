# Computational complexity

When can one small description, circuit or proof do the work of many?

Suppose you want to know how many neurons in a particular group fired during an experiment. If you know the group in advance, you can keep a single count. How much information must you save if you learn which group matters only after the experiment ends?

The same question arises when several parts of a circuit need a shared answer, or a proof has to certify a guarantee for every possible input. We study which mathematical properties make reuse efficient and which force large increases in time, memory or size.

**[Explore the research dashboard](https://amcnamara.github.io/research-complexity/#tree)** for current investigations and how they connect. [Research highlights](https://amcnamara.github.io/research-complexity/#highlights) pair selected findings with draft preprints and proof records. [Proof paths](https://amcnamara.github.io/research-complexity/#proof-paths) show what each argument still needs. The [research archive](https://amcnamara.github.io/research-complexity/#archive) includes results, counterexamples and unsuccessful approaches.

## Research programs

| Program | Central question |
|---|---|
| [Representation complexity](programs/representation-complexity/README.md) | When can one compact representation answer many questions, generate samples or support learning? |
| [Nonmonotone computation](programs/nonmonotone-computation/README.md) | How much circuit size can a shared negation save? |
| [Guaranteed existence](programs/guaranteed-existence/README.md) | How expensive is it to certify a guarantee or find a witness through queries? |
| [Negation-Limited Circuit Lower Bounds](programs/negation-lower-bounds/README.md) | How many NOT gates can a circuit use before a known size lower bound stops applying? |
| [Efficient Monotone Simulation](programs/monotone-simulation/README.md) | Assuming small circuits exist, how few NOT gates would suffice for the same problem? |
| [Hardness Magnification and Meta-Complexity](programs/hardness-magnification/README.md) | When would a modest circuit lower bound for one problem imply a major separation? |
| [Communication Complexity and Proof-to-Circuit Lifting](programs/complexity-transfer/README.md) | Can a proof lower bound survive the reuse of intermediate results in a circuit? |
| [Algebraic and Tensor Complexity](programs/algebraic-complexity/README.md) | When does the cost of a polynomial or tensor force a Boolean decision to be expensive? |
| [Uniformity, Logic and Computational Self-Reference](programs/uniformity-logic/README.md) | Can one checker efficiently certify that a program gives the same answer under every ordering? |
| [Information Transport and Machine Lower Bounds](programs/information-transport/README.md) | When does updating a compressed description require more time than its size suggests? |
| [Structural Barriers and Computational Necessity](programs/structural-barriers/README.md) | Which costs survive every correct redesign of a computation? |

The [program map](programs/README.md) shows how the teams can test each other’s results and what a circuit lower bound would have to establish to settle P versus NP. The repository contains mathematical arguments, executable experiments and formal proofs in Lean.

## How the research harness works

A **program** defines a long-term question and tracks what remains to be proved. A **sprint** is a reusable brief that divides the question into parallel investigations. A **run** is one authorized execution of the sprint, with its own team of AI agents, ticket board and deadlines.

### How teams work in parallel

One [scheduler](research/dispatch.py) prompts each [supervisor](harness/skills/supervisor/SKILL.md) according to the schedule for that run. The supervisor decides which questions to pursue. [Researchers](harness/skills/researcher/SKILL.md) claim tickets and record progress on their [local board](research/board.py). At the cutoff, new assignments stop and researchers can finish work already in progress.

```mermaid
flowchart TD
    accTitle: Two independent runs share evidence and literature
    accDescr: One scheduler prompts two supervisors. Each team has its own board. Both publish to main and request papers through a shared queue. The dashboard shows published work and teams can search both project evidence and external literature.
    Clock([One scheduler]) --> A & B
    subgraph A["Run A · local board"]
        direction TB
        SA[Supervisor] -->|Tickets| RA[Researchers and reviewer]
    end
    subgraph B["Run B · local board"]
        direction TB
        SB[Supervisor] -->|Tickets| RB[Researchers and reviewer]
    end
    A & B --> Pub[Shared publisher]
    A & B -.-> Queue[Literature queue]
    Pub --> Git[(Verified commits on main)]
    Git --> Dash([Public dashboard])
    Git --> Index[Project index]
    Queue --> Papers[Academic index]
    Index & Papers --> Search([Search across teams])
```

The [publisher](research/publish.py) handles one delivery at a time so teams can work directly on `main`. It verifies the remote commit before closing a ticket. The dashboard shows published snapshots. Live assignments and checkpoints stay on the local board.

Teams can [search](graph/knowledge/README.md) earlier proofs, failed attempts and external papers. A [shared queue](research/corpus.py) combines duplicate requests for literature. If one team finds a useful result from another run, it can cite the original ticket and test whether the assumptions hold in the new setting.

### How a claim changes the research direction

Suppose a researcher claims that one compact summary of neuron activity can give the count for **any** group. Before seeing the proof, an independent reviewer records a way to test that claim. What happens if the experimenter chooses the group only after recording ends?

```mermaid
sequenceDiagram
    accTitle: Testing a proposed summary of neuron activity
    accDescr: A researcher publishes a proposed summary. The reviewer records a test before seeing the proof. If the construction needs advance notice, the supervisor preserves the restricted result and keeps the original question open.
    participant S as Supervisor
    participant A as Researcher
    participant R as Reviewer
    participant H as Harness
    S->>A: One summary for any group?
    A->>H: Publish the construction and tests
    A-->>S: Return claim and revision
    S->>R: Share only the claim and assumptions
    R->>H: Plan a test with a delayed choice
    S->>R: Reveal the proof and exact revision
    R->>H: Pin the revision and test it
    R->>H: Publish a separate verdict
    R-->>S: Report the verdict and its limits
    alt The group can be chosen afterward
        S->>H: Record the guarantee and its cost
    else The group must be known in advance
        S->>H: Record the restriction and leave delayed choice open
    end
```

Each program’s [proof register](https://amcnamara.github.io/research-complexity/#proof-paths) separates each claim from the evidence for it and the next test it needs. In a [decision report](harness/REPORT.md), the supervisor weighs the evidence and explains which questions to pursue, narrow or set aside. If a reviewed file changes, the dashboard and index flag the verdict for reassessment.

The [program and sprint directory](harness/programs/README.md) pairs each roadmap and brief with its settings. The [harness guide](harness/README.md#how-the-harness-works) covers independent review, publication and recovery.

## Which files to use

| Question | Where to look |
|---|---|
| What is the project trying to prove? | [GOAL.md](GOAL.md) fixes the original success condition. [PROGRAM.md](PROGRAM.md) describes the information research objective. |
| What is the current research question? | Open a [program](programs/README.md) and read its own `STATE.md`, `STRATEGY.md`, `FRONTIER.md` and `OBLIGATIONS.md`. |
| Who can start or change a run? | [AGENTS.md](AGENTS.md) and the [harness guide](harness/README.md) explain authorization, the sprint brief, the private board and the two roles. |
| Where are the results? | Each sprint’s `runs/` directory holds published tickets, results and reports. The [catalogue](catalogue/CONTENTS.md) and [archive](archive/README.md) cover the earlier work. |

The original [state](archive/ledgers/STATE.md), [strategy](archive/ledgers/STRATEGY.md), [frontier](archive/ledgers/FRONTIER.md) and [proof register](archive/ledgers/OBLIGATIONS.md) are archived together. They support [search by source line](graph/knowledge/README.md#research-history), [equation previews](graph/math/README.md) and citations in older proofs. Use them to trace a result back to its source. The [program records](programs/README.md) carry subsequent work.

## License and attribution

Alexander McNamara licenses the original material in this repository under the Creative Commons Attribution 4.0 International license (CC BY 4.0). This includes research notes, proofs, Lean files, and experimental code. Third-party material retains its own terms. [Full license](LICENSE)

When citing a lemma or reusing code, please credit Alexander McNamara and any other creators identified in the source. Give the title of the note or file, identify the lemma or function you used, and link to the exact revision. You can cite the repository this way before a preprint exists. When sharing licensed material, identify any changes and include the [CC BY 4.0 license link](https://creativecommons.org/licenses/by/4.0/).

If a result from this repository makes a substantive contribution to a new proof or paper, please contact me to discuss collaboration and co-authorship. This is a voluntary request, separate from the license terms.
