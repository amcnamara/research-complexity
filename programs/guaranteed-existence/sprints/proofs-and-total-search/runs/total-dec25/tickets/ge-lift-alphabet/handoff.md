# LIFT handback · fixed-alphabet prefix matching

**Candidate for independent review.** Yes, a fixed Index alphabet suffices on a sparse family. For one total relation on $L$ bits, exact worst-case PPA and PPADS communication both cost $`\Theta(\log L)`$, while PPAD communication costs $`\Theta(L)`$. The output is any failed prefix matching clause. Both cheap protocols realize the entire answer set on each input. This is a result for [the communication definitions of Göös et al.](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) and the **lift** obligation. The proof uses nonuniform graphs. It leaves the ordinary class problems, ordering mass and integer simulation questions open.

**What changed from [the dense parent](../ge-lift/handoff.md).** The prefix clauses stay the same at each vertex. The underlying graph changes. A one-sided Hall deficiency supplies PPADS, odd order supplies PPA, and clique ports let unused holes participate in a parity constraint. A product of two local witnesses rules out narrow identities even when prefix bits are allowed in the proof. The new lower bound uses one fixed field throughout. The dense example's eventual ease over each fixed field is lost.

| Evidence | Decision |
|---|---|
| [Alphabet, (A)–(C)](alphabet.md) · [commit](https://github.com/amcnamara/research-complexity/commit/1f0b278a26201d06dccc437a9877a31d5917acb6) | The dense rank estimate alone stalls for fixed alphabet even at the true degree. An alternative binary lift reads a parity of 66 physical bits for each logical bit. |
| [Sparse degree, (D)–(E)](sparse.md) · [commit](https://github.com/amcnamara/research-complexity/commit/b9c28955f0ccf98774c1e5fccd3772daf8434cd0) | One connected odd graph of maximum degree six has $N$ edge and prefix bits in total and refinement degree at least $`2^{-63}N`$ over every field of characteristic different from two. |
| [Protocols, (F)](protocols.md) · [commit](https://github.com/amcnamara/research-complexity/commit/da02cc62d0e31e09837b06809e3e4cb27769979c) | Full Index with $`2^{66}`$ addresses takes $`(2^{66}+66)N`$ bits. Binary Index with the parity encoding takes $198N$ bits. The tight gap holds separately on each product domain. |
| [Controls, (G)–(H)](comparison.md) · [commit](https://github.com/amcnamara/research-complexity/commit/ec0c3d0281ac056675388095c735d420774bab9f) | The dense scalar estimate changes around $6p$ addresses at prime $p$. On the sparse lifts the count of labelled rank-one terms is linear in characteristic two and exponential otherwise. |

**Next decision.** Request a fresh statement-only check of (F) on the full Index family first. After freeze the main issue is whether a failed target label fixes a source violation on the exposed coordinates, including every refinement and every incidence order. Check both endpoint graphs against simultaneous faults and the PPAD weight at the root. No new claim about plain binary Index on the unchanged sparse clauses follows from grouping bits. A distinct successor test would ask for a superpolylogarithmic PPAD lower bound or a cheap protocol on the **dense** fixed-alphabet family, retaining its eventual small partitions in each fixed field. A further sharpening of the dense degree alone cannot achieve the lower bound via (B).

## Attribution and literature limits

* [Hubáček, Khaniki and Thapen, ITCS 2024, Theorems 18 and 32, proof item 5](https://doi.org/10.4230/LIPIcs.ITCS.2024.63) already use product designs and the ternary field for an intersection separation in the query model. See also [Li, Pires and Robere, ITCS 2024, Theorem 39 and Lemma 45](https://doi.org/10.4230/LIPIcs.ITCS.2024.74) on the intersection with SOPL. A conjunction on disjoint input sets already gives the elementary product idea. Here the designs are transported into the prefix clauses of a **single** matching graph. No disjoint-choice answer is added.
* [Mikša and Nordström, JACM 2024, Theorem 5.8](https://doi.org/10.1145/3675668) supplies the functional pigeonhole degree bound. [The local matching draft, §3.1](https://github.com/amcnamara/research-complexity/blob/5777f0b2b3c39b223da161056dcde780b5f837d1/preprints/CubicMatching.pdf) supplies the boundary calculation. It pairs vacancies across two copies to obtain even order. [Austrin and Risse, TheoretiCS 2022, Appendix A, Figure 4 and Theorem A.1](https://doi.org/10.46298/theoretics.22.2) recall the Buss et al. clique construction for parity and linear degree on odd graphs. Odd matching hardness alone supplies no specified one-sided obstruction for the PPADS protocol. Here each vacancy joins an even clique and the other links depend locally on the pigeon selections.
* [Pitassi and Robere, STOC 2018](https://doi.org/10.1145/3188745.3188914) and [de Rezende et al., arXiv:2001.02144v1, Theorems 3.1 and A.8](https://arxiv.org/pdf/2001.02144v1) precede this rank argument. In particular high constant gadget rank at linear degree is already a lifting regime. For a rank-ratio witness one can multiply by any rank-one term supported in a labelled rectangle by diagonal row and column scalings, after restricting to that rectangle. Enlarging it by freeing all coordinates outside the clause preserves validity. Thus a strong rank ratio is already relevant to algebraic partitions. Here (C) uses the parent's exact dimension bound and an explicit Walsh test for the binary version. [GKRS Remark 9 and Appendix A](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) provide the PPAD comparison and cost model.
* Searches covered the program and historical graph, academic full text and semantic results on lifting, functional pigeonholes, parity matching and TFNP intersections. The snapshot used S2AG CS of 10 November 2026, arXiv metadata through 25 December and July Crossref links. Historical vectors were stale in one search. Citation and reference checks used the ITCS identifiers and both arXiv and DOI records for the pigeonhole, simple-gadget and random-matching papers. OpenAlex returned 25, 14 and 27 incoming citations on 26 December for the JACM paper, the feasible-disjunction paper and the simple-gadget paper respectively. The refresh jobs reported incomplete coverage because outgoing references did not refresh. The primary texts were checked separately. Priority of the precise graph and bounds is open.

## Reproduction and limits

The proof and code through [the last comparison revision](https://github.com/amcnamara/research-complexity/commit/ec0c3d0281ac056675388095c735d420774bab9f) were replayed from a clean Git archive. Run from the repository root with the pinned Lean 4.19.0 and sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-alphabet
python3 -B "$d/checks.py"
python3 -B "$d/protocols.py"
.research-cache/venv/bin/ruff format --check "$d"/*.py
.research-cache/venv/bin/ruff check "$d"/*.py
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
(
  export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
  file="$PWD/$d/Pullback.lean"
  cd lean
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
)
```

* [Pullback.lean](Pullback.lean) checks `vacancyParity` given the three local sums, `cells` and `noIdentity` given normalized weights and the zero-mass condition on each exposed cell. All three axiom reports list `propext`, `Classical.choice` and `Quot.sound`. Graph existence, the two individual designs, the support and degree budgets, rank estimates and endpoint constructions are hand arguments.
* [Exact controls](checks.py) cover 29,692 collision paths, 4,164 small injection sums, 5,460 local characteristic-two identities, 392 parity violation cells on a five-vertex graph with a parallel edge, and 6,912 ternary column differences. The local substitution covers 9,786 words with maximum support twelve. All 594 locally legal cases pass. Omitting the routing masks breaks 362 of them.
* [Protocol checks](protocols.py) cover 5,880 local site words across the two models. They include three legal extra-source cases. Mutual proposals and equality of the reportable answer sets pass on all 4,096 logical words for two pigeons and 268 sampled words for three pigeons. These small instances test the wiring only. The computations and Lean lemmas are same-author checks. Independent verification remains open.
