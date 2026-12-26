# When raw complements suffice for a shared random switch

**SIGN · middle · candidate for independent review.** A whole group of switches can share its positive guard votes. What counts is the mass still switching at the same word after the two frozen branches have ruled out irrelevant changes. This gives a sufficient conversion at signed advantage $`c\log_2(n)/n`$ for polynomial mean-size external laws. It leaves the unrestricted middle-layer implication open.

## Decision and limits

* **Use live disagreements for the supplied law.** [Equations (1)–(4)](votes.md) at `8b27e4ccef61f5d4008dbe3b7ed6996b0e846241` give the exact pointwise error, the cut-specific literal charge and a sampling version for unbounded conditional support. In the example a group of $k$ different large guards needs one helper vote. The optimal mean number of complemented positions for preserving the whole profile is $`k/(2k+3)`$. Reproducing each draw costs linear mean, or logarithmic even at the weak per-draw margin.
* **Inspect the actual branch gates.** For a weight guard [equations (6)–(10)](fibres.md) at `66c07b7d78f646a4ed85de2b781f0c20451f8bba` count distinct unmarked proof labels using one table per gate. Polynomially many retained boundary masks covering low minterms suffice, including the dual option for the other branch. The product of boards needs one complement despite exponentially many additive proof prices.
* **Avoid mandating a canonical repair.** [Equations (11)–(13)](hard.md) at `66c07b7d78f646a4ed85de2b781f0c20451f8bba` exhibit a self-dual majority switch. Either tight one-sided correction, even with the marked set chosen freely, needs a linear literal bill or superpolynomial size on the indicated lengths. The whole law admits exact positive profile preservation. This uses the cited published monotone clique theorem.
* **Separate observation models.** [Equations (14)–(19)](access.md) require order $`\log n`$ mean complements for a common simulator with polynomial mean positive branch queries even if it need only preserve the order of advantage. The source-dependent information cost at bounded mean literals has a sharp leading term. These targets have cheap unrestricted positive implementations. [Equation (20) and the reverse example](compare.md) rule out even constant-accuracy profile preservation in general for any fixed error below one quarter, regardless of wiring. In the other direction an all-essential example passes exact pooling even when every supplied guard comparison of SYNTH fails.

**Next decision.** Retain the sufficient conditions as tests of particular witnesses. The first missing implication is a construction of suitable votes or another low-literal law using internal structure for arbitrary increasing targets with the stated one-NOT witnesses. A distinct test would allow approximate aggregate replacement with error charged only in the direction harmful to the target on each word. Can a decomposition into several overlapping residual guards always meet that signed condition, with each helper's weight spent once? The comparison examples rule out demanding small absolute changes everywhere. Review the six-position projection and the conditional decoder in (18) independently before using their obstructions.

## Comparison and priority

The [literal criterion](../../reports/2026-12-26-092058-literals.md) at `7fec979b68a6567eeaf8709ab3add8646a9ea0b2` is the destination of the conversion. The [supplied guard score](../neg-synth-advantage/middle.md) at `36e454eadc45980861efc7439745d05f1ac1a491` gives the single-switch two-cut identity. The list test allows fewer helpers than switches, charges only live disagreements, and prices complementary positions separately across cuts. Neither equivalence is reproved here.

[Koroth and Sarma, v1, Propositions 8–9](https://arxiv.org/pdf/1404.7443v1#page=6) give minimal orientation from falling edges. [Jukna, v3, pp. 19–20](https://arxiv.org/pdf/2207.08701v3#page=19) treats upward closure and multilinear circuits. [SHARE's proof prices](../neg-share-eliminate/weights.md) at `cff622e60b41ac41628b751006e6e8e565b87f5c` prepay sets and count remaining occurrences. Here the table tracks actual unions at repeated labels, including those caused by reconvergence. [BAND's witness test](../neg-band-guard/witness.md) at `dbec3a45a16b7f6eee1ff9d431ff248f1054b595` already uses a monotone lower bound for a specified intermediate calculation. Our projection survives arbitrary circuit redesign of either extremal correction and arbitrary choice of a small complement set. The external input is [Cavalar, Kumar and Rossman, v2, Theorem 3.23](https://arxiv.org/pdf/2012.03883v2#page=20).

[BAND's conditional decoder](../neg-band-readonce/information.md) at `8e350070483e5710f0df200b93b665b742ed1ecb` charges positive oracle marks in entropy. Here the visible hits of negative rails are charged instead to bit error. Keeping their order below the vanishing margin while making positive query marks much rarer is essential. The coding upper bound adapts [Ambainis et al., Theorem 5.2](https://people.eecs.berkeley.edu/~vazirani/pubs/qc.pdf#page=10). The [earlier SIGN port barrier](../neg-sign-unfold/barrier.md) at `c5cb1926284a80cdafcb418ef578f2e32448c413` concerns a different interface with an independent lifted guard.

Local lexical and semantic program searches, historical searches, academic title and citation samples, and primary texts were checked for sparse orientation, direct negative inputs, upward closure, proof multiplicity and randomized selection. The local S2AG CS snapshot has restricted citation coverage and the arXiv metadata window ends December 25. No local citation ID resolved for the recent Kardeş preprint. Neither priority nor independent verification is settled.

## Reproduction and coverage

From the repository root use the pinned Lean 4.19.0 toolchain.

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-literals
python3 -B "$d/replay.py"
python3 -B "$d/access.py"
(cd lean && lean --trust=0 -DwarningAsError=true "../$d/Votes.lean")
(cd lean && lean --trust=0 -DwarningAsError=true "../$d/Packing.lean")
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

* [Votes.lean](Votes.lean) checks the summed cofactor identity and exact upper-cut excess. [Packing.lean](Packing.lean) checks a marked fall and existential decoding for a clean layout given verifier agreement and monotonicity. Both passed. The printed axiom sets use only `propext`, `Quot.sound` and, for `excess`, `Classical.choice`.
* [Replay](replay.py) checks 15,502 count choices, 33,312 selector words, 109,120 seeded DAG, mask and input cases, 1,024 board words, 36 marked falls and 80 projected words on the 73-code test. [Access controls](access.py) check 5,008 query and mask choices, 1,679,616 ordered sites with 9,216 drops, 36,864 noisy answers, 34,791 bracketed comparisons and 60 falling directions.
* These controls do not certify asymptotics. The gate bounds, table induction, legal layout and verifier implementation, external lower-bound application, randomness, entropy and quantifier arguments are hand proofs. No hardness premise is needed for the pooling, board, interface or profile tests.
