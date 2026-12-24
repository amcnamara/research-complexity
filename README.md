# Representation complexity

How does the way we represent information change what we can do with it?

Suppose you want to know how many neurons in a particular group fired during an experiment. If you know the group in advance, you can keep a single count. How much information must you save if you learn which group matters only after the experiment ends?

We study the cost of converting information from one representation to another. Our goal is to identify which mathematical properties make conversion efficient and which force exponential increases in time, memory or data.

**[Explore the research dashboard](https://amcnamara.github.io/research-p-vs-np/#tree)** for current investigations and how they connect. [Proof paths](https://amcnamara.github.io/research-p-vs-np/#proof-paths) show what each argument still needs. The [research archive](https://amcnamara.github.io/research-p-vs-np/#archive) includes results, counterexamples and unsuccessful approaches.

## Research questions

- When can one compact representation answer many questions as efficiently as a separate representation for each?
- What makes a probability distribution easy to describe, sample from or learn from observations? When do those costs diverge?
- When a computation converts information through several stages, which guarantees survive and how do the costs add up?

The project grew out of work on P versus NP. We test proposed answers across settings including probabilistic circuits, sequential models and statistical inference. The repository contains mathematical arguments, executable experiments and formal proofs in Lean.

## License and attribution

Alexander McNamara licenses the original material in this repository under the Creative Commons Attribution 4.0 International license (CC BY 4.0). This includes research notes, proofs, Lean files, and experimental code. Third-party material retains its own terms. [Full license](LICENSE)

When citing a lemma or reusing code, please credit Alexander McNamara and any other creators identified in the source. Give the title of the note or file, identify the lemma or function you used, and link to the exact revision. You can cite the repository this way before a preprint exists. When sharing licensed material, identify any changes and include the [CC BY 4.0 license link](https://creativecommons.org/licenses/by/4.0/).

If a result from this repository makes a substantive contribution to a new proof or paper, please contact me to discuss collaboration and co-authorship. This is a voluntary request, separate from the license terms.
