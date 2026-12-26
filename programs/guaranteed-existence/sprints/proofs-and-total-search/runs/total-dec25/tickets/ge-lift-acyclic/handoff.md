# LIFT handback · logarithmic SoML and PPA with linear PPAD

**Candidate for independent review.** The answer is yes in exact, nonuniform two-party communication. Fix any admissible sparse matching decoder from [the field parent](../ge-lift-fields/fields.md) at `5bc9b9779e659aaba87e049424b8e22fbc74686d`. One can keep both input strings and every old validity predicate, and add a family of pyramid failures as legal answers. For every sufficiently large odd prime $p$ the resulting single relation $`R_p`$ on $`L=36\cdot64rp`$ bits, $`r=16\lceil\log_2 p\rceil`$, satisfies

```math
\begin{aligned}
 \mathrm{SoML}^{cc}(R_p)&=\Theta(\log L),\qquad \mathrm{PPA}^{cc}(R_p)=\Theta(\log L),\\[0pt]
 L/221184&\lt\mathrm{PPAD}^{cc}(R_p)\le L+\log_2(1+3F),\\[0pt]
 \chi_K(R_p)&\le 10M\,2^{36r}\qquad(\mathrm{char}(K)\ne p),\\[0pt]
 \chi_K(R_p)&\gt 2^{L/73728}\qquad(\mathrm{char}(K)=p).
\end{aligned}
```

Here $M$ counts matching edges and $F$ counts all clauses, both $`\Theta(p^2)`$. The product is unrestricted. Alice holds one bit per binary Index address and Bob two bits per table. Each logical bit reads $12r$ selected entries, possibly shared. The output is any failed clause name. Both cheap protocols realize **all** valid labels on each input. The lower bounds allow arbitrary selections of valid outputs.

The same polynomial works for each fixed field eventually, including the reals. The starting size can depend on the field. Choosing the field after the size exposes an obstruction at every prime. This rules out a general implication from the simultaneous cheap protocols and eventual polynomial partitions over each fixed field to sublinear PPAD communication.

## What changed

| Evidence | Change and first possible failure |
|---|---|
| [Joint inputs](extension.md) · [revision](https://github.com/amcnamara/research-complexity/commit/707c36c7feb7ce1238152464cd915ec2be094c1f) | The old logical matching graph and XORs remain fixed. Add $`p(p+1)/2`$ logical variables using new public masks on the existing seeds. Separate expansion checks can pass even if opposite units read the same bit, making deterministic communication logarithmic. The extension proves joint expansion for every admissible old list. |
| [Fields and endpoints](fields.md) · [revision](https://github.com/amcnamara/research-complexity/commit/bed286c60620b9ce822ee017141c74b36f87f6de) | First take the product of two tests on the full logical cube, then transport it once. Shared inputs destroy global independence. The joint estimate at $D=L/36864$ controls all translated label predicates and arbitrary rank-one supports. |
| [All sinks](lines.md) and [Lean](Cascade.lean) · [revision](https://github.com/amcnamara/research-complexity/commit/3e99932836a5849a566f162a3743177ec8f4eace) | Use the matching map for one step per row, contracting by $p$. Two possible incoming ports per descent vertex suffice. Even after providing each label a dedicated possible sink the graph has $`O(p^5)`$ vertices, $`O(p^3)`$ levels and at most $30kr$ local bits with $k=12$. The undirected graph has $`O(p^2)`$ vertices and at most $12kr$ local bits. |
| [Independent variant](independent.md) · [revision](https://github.com/amcnamara/research-complexity/commit/d1120e677ea837376476ebb7be27d60805b67780) | Two independent physical banks also work with the same bounds in the doubled length. One table per pyramid variable instead permits $O(p)$ ordinary communication on $`\Theta(p^2)`$ bits. Padding to equal lengths is explicit. |

[The acyclic parent](../ge-synth-intersection/matching.md) at `a066cf8c2a19aa714f8cdf051f342ac679915a68` combined the logical factors with growing tables of size $64p$ and established a PPAD lower bound of $p/3$ on $`\Theta(p^3)`$ bits. [The other three-block family](../ge-synth-intersection/scale.md) at `70665e01efc6b4883750f64eb64cab94b116ba8e` reached $`\Omega(L/\log L)`$ with a growing equality alphabet and a fixed field obstruction. The field parent reached linear PPAD on binary inputs for PPA and PPADS. Here the acyclic bound coexists with the linear bound and the varying exceptional characteristic. Adding the pyramid changes the relation. This result leaves the acyclic cost on the original sparse matching outputs alone open. The dense prefix obstruction at [the earlier revision](https://github.com/amcnamara/research-complexity/commit/071b364d79e818324e0eba30d8717e785ec8eb23) concerns its own matching inputs and outputs.

## Why a common integer normalization matters

Write $`T_0=10M\,2^{36r}`$. For **every** term budget $`T_0\le T\le 2^{L/73728}`$, the integers $b$ for which at most $T$ labelled integer rank-one matrices sum to the constant matrix $`b\mathbf 1`$ are exactly $`p\mathbb Z`$. Rank here is over the rationals, entries integral, with a common valid label on each support.

Indeed the matching identity before division gives $`p\mathbf 1`$ at cost $`T_0`$ and coefficients of magnitude at most two. Integer rescaling gives every multiple, including zero by the empty sum. Conversely reduce a purported representation modulo $p$. All two-by-two minors still vanish, zero terms can be discarded and supports can only shrink. If $p$ does not divide $b$, dividing by its residue contradicts the field bound. Even arbitrary coefficient sizes cannot evade this test. Repeating signed unit terms for $`p\mathbf 1`$ costs at most $`2T_0`$, but the PPAD identity needs the scalar one.

A PPAD protocol gives an integer sum at scalar one by the local degree charge including the exceptional root cases. Therefore $`\log_2\chi_{\mathbb F_p}\le3\mathrm{PPAD}^{cc}`$. Conversely on this family only, communicating the input and the exceptional-field bound give $`\mathrm{PPAD}^{cc}=O(\log_2\chi_{\mathbb F_p})`$. The second inequality uses this relation's length comparison. No general conversion of field partitions into protocols is assumed.

## Reproduction and coverage

Run from the checkout root. The [finite tests at this revision](https://github.com/amcnamara/research-complexity/commit/8a98f31230346321b30a9a9a3150f16b34562703) use the field parent's `recycle.py` and `wiring.py` at the pin above. The first import is parameterized in memory.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-acyclic
python3 -B "$d/finite.py"
python3 -B "$d/instance.py"
python3 -B "$d/../ge-lift-fields/wiring.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Cascade.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Finite tests](finite.py) at five exhaust 32,768 pyramid assignments, counting 241,664 two-way merges over assignments and targets. The reversible search finds 249 reachable states under the strict budget. The test uses 477 logical bits on 276 seeds via twelve points per line over 23 columns. The XOR of $b$ distinct lines has weight at least $`b(13-b)`$ through eight by private points. This permits unique decoding through four lines and at most one line for preimages through seven of weight below 22. These are separate small parameters. There is a binary input witness for each of 1,101 matching and 16 pyramid labels. The 27,258 translated evaluations cover each label at zero, an odd mask, one internal shift and every opposite-block singleton shift. They include mixed tests and omit other shifts. A duplicated apex mask checks the shortcut control.
* [Full graph example](instance.py) at three checks the expansion inequalities through three for the sampled list and visits all 3,720,800 vertices on one physical input. Both directions, levels, root, 33,562 sinks including 99 isolates and equality to the 73 legal answers pass. The matching wiring replay covers 1,412 cases at three and five. These examples test implementations. Neither small prime is used to justify the asymptotic theorem.
* Lean 4.19.0 at trust zero checked all six [graph lemmas](Cascade.lean). `decrease` reports `propext` and `Quot.sound`. The other five also use `Classical.choice`. The field parent's [three transport lemmas](../ge-lift-fields/FieldDesign.lean) replayed with the same three axioms using Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and [its environment instructions](../ge-lift-fields/handoff.md). The local graph premises, mask existence, logical tests, rank proof, integer comparison, costs and uniformity boundary are hand arguments. Independent verification remains outstanding.

## Prior work and decision

* [Li, Pires and Robere, ITCS 2024, Theorem 39](https://doi.org/10.4230/LIPIcs.ITCS.2024.74) give the decision-tree separation of SOPL intersected with PPA from PPAD. [Göös et al., v2, Lemmas 2–3](https://arxiv.org/pdf/2202.07761v2#page=7) give the path contraction principle. We use the actual two-party definition of SoML in [GKRS, ITCS 2019, Definitions 13–17 and Remark 9](https://doi.org/10.4230/LIPIcs.ITCS.2019.38). The published query result alone supplies no bit bound here.
* [Braulov, Filmus and Smal, v1, §2.5 and Lemmas 5.3–5.4](https://arxiv.org/pdf/2612.37676v1#page=7) give the prefix and matching ingredients. [De Rezende et al., v1, Lemma 4.2 and Appendix A](https://arxiv.org/pdf/2001.02144v1) supply the pebbling and rank benchmarks. [Hubáček, Khaniki and Thapen, ITCS 2024, Theorem 18](https://doi.org/10.4230/LIPIcs.ITCS.2024.63) give field disjunction. Shared XOR variables have precedents in [Razborov](https://doi.org/10.1145/2858790) and [Berkholz and Nordström, Definition 2.2](https://arxiv.org/pdf/1612.07162v1#page=6). The extension to arbitrary fixed parent lists and all-sink accounting here are deductions. Priority of the combination remains open.
* Program and historical search, semantic retrieval, academic search and current sources were checked for communication, PPAD, PPA, SoML, SOPL, intersections, algebraic lifting and pebbling. Historical vectors were partly stale. S2AG CS of 10 November 2026 gave 42 citations for GKRS and ten each for the two ITCS 2024 papers. The [contraction journal record](https://doi.org/10.1137/22M1498346) had zero against 27 for its preprint. Both identifiers for [the lifting paper](https://doi.org/10.1109/FOCS46700.2020.00011) gave 27. References and citing records overlap, with July Crossref links and arXiv metadata through 25 December. The December prefix preprint lacked S2AG linkage. [Randomized black-box separations](https://arxiv.org/abs/2606.04697v1) and [provable reductions](https://arxiv.org/abs/2606.27931) concern different reduction models. These searches cannot rule out later or unindexed work.

**Next decision.** Review the mixed-mask bound, the translation of arbitrary labelled supports and the inverse routing with all root exceptions. A distinct follow-up would seek a polynomial-time uniform way to choose the public masks with this short-set expansion. The present construction allows finite search. It proves a communication transfer under the lift obligation. Ordinary computational hardness, circuit separation, P versus NP and simulation of binary by unary integer Nullstellensatz remain outside this conclusion.
