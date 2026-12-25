# Representation complexity

How does the way we represent information change what we can do with it?

Suppose you want to know how many neurons in a particular group fired during an experiment. If you know the group in advance, you can keep a single count. How much information must you save if you learn which group matters only after the experiment ends?

We study the cost of converting information from one representation to another. Our goal is to identify which mathematical properties make conversion efficient and which force exponential increases in time, memory or data.

**[Explore the research dashboard](https://amcnamara.github.io/research-complexity/#tree)** for current investigations and how they connect. [Proof paths](https://amcnamara.github.io/research-complexity/#proof-paths) show what each argument still needs. The [research archive](https://amcnamara.github.io/research-complexity/#archive) includes results, counterexamples and unsuccessful approaches.

## Research questions

- When can one compact representation answer many questions as efficiently as a separate representation for each?
- What makes a probability distribution easy to describe, sample from or learn from observations? When do those costs diverge?
- When a computation converts information through several stages, which guarantees survive and how do the costs add up?

The project grew out of work on P versus NP. We test proposed answers across settings including probabilistic circuits, sequential models and statistical inference. The repository contains mathematical arguments, executable experiments and formal proofs in Lean.

## How the research harness works

A research program defines a long-term question. For each authorized run, a supervisor assigns smaller questions to AI research agents and selects claims for independent review. The reviewer records how they would try to disprove a claim before reading the proposed proof.

```mermaid
flowchart TD
    accTitle: From research questions to shared evidence
    accDescr: A supervisor assigns investigations and independent checks. Both publish to the same Git history, which feeds the dashboard and search index.
    S[Supervisor] -->|Questions| R[Researchers]
    S -->|Claims to check| C[Independent reviewer]
    R -->|Arguments and tests| M[Evidence on main]
    C -->|Verdict on a revision| M
    M --> D[Research dashboard]
    M --> I[Shared search index]
```

Teams can run in parallel with separate schedules and task boards. They share a searchable record of proofs, counterexamples and failed attempts, so one team can build on another’s work. The [harness guide](research/README.md#how-the-harness-works) follows a claim from assignment through review and publication.

## License and attribution

Alexander McNamara licenses the original material in this repository under the Creative Commons Attribution 4.0 International license (CC BY 4.0). This includes research notes, proofs, Lean files, and experimental code. Third-party material retains its own terms. [Full license](LICENSE)

When citing a lemma or reusing code, please credit Alexander McNamara and any other creators identified in the source. Give the title of the note or file, identify the lemma or function you used, and link to the exact revision. You can cite the repository this way before a preprint exists. When sharing licensed material, identify any changes and include the [CC BY 4.0 license link](https://creativecommons.org/licenses/by/4.0/).

If a result from this repository makes a substantive contribution to a new proof or paper, please contact me to discuss collaboration and co-authorship. This is a voluntary request, separate from the license terms.
