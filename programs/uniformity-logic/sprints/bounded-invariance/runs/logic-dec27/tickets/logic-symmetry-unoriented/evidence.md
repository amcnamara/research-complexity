# Dependencies, prior work and verification

## Dependencies

The [result](result.md) uses the [directed successor construction](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/result.md) at `6aa4f69c10aae28283de9f2ed77721915c438a35`, specifically the pointwise successor proof and `direct.py`. It uses the [earlier machine and clock](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/result.md) at `f7b97b91586ae220bc5232f376214b3cb1caca4e`. The replays import `grid.py`, `machine.py`, `geometry.py` and `replay.py` there, as well as `check_grid.py` from the successor directory. These are sibling ticket paths. Both directories matched their pins. The alternate text and stream route is unnecessary.

This ticket adds the [undirected interpretation](blocks.md), its two scales, the fixed-graph orbit count, and the exchange valid against both graph readings. The directed clock, local transition checks, and exclusion of detached directed cycles are dependencies. The special three-position premise follows from the earlier [start disjointness clause](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/grid.py). The isolation premise fails for sources permitting two consecutive common forward edges.

## Prior work and priority

* [Benedikt and Segoufin, Proposition 3.1](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/BS-jsl09.pdf#page=5) use a string successor and the successor induced by a linear order to encode computation grids. [Manuel, MFCS 2010, Theorem 4(b)](https://devmanuel.github.io/papers/mfcs2010.pdf#page=11) states global undecidability for three variables and two successors on texts with letters. The issue here is to realize the exact time image on unlabelled undirected paths while rejecting every other input graph.
* [Kopczyński and Tan, LMCS 2018, Theorem 1.1](https://arxiv.org/pdf/1706.08691#page=2) give an affine spectrum transformation for binary signatures preserving the variable count from three up, with a single symmetric relation and bipartite graph models. This is a precedent for preserving variables under changes of signature. The conclusion permits general bipartite graphs. We need spanning paths, a genuine auxiliary adjacency, and two answers on the same graph.
* The [control](control.md) derives the undirected cases from known finite satisfiability and invariance theorems. The directed precursor already uses [Zeume and Harwath, Theorem 13](https://informatik.rub.de/wp-content/uploads/Zeume/ZeumeH2016-fo2invariant.pdf#page=10), [Figueira, Theorem 1](https://arxiv.org/pdf/1204.2495v3#page=3) and [Charatonik et al., Theorem 1](https://easychair.org/publications/paper/f6fB/download#page=2). Figueira's [footnote 1](https://arxiv.org/pdf/1204.2495v3#page=1) flags a problem with an earlier decidability proof using Manuel's Lemma 4. We rely on Figueira and the forest theorem for finite satisfiability. The [adjacent exchange method](https://arxiv.org/pdf/2610.20937v1#page=9) also appears in Observation 4.2 of the preprint by Bednarczyk, Kojelis and Szymański. The multiple-successor results discussed in the [2026 literature](https://arxiv.org/pdf/2610.19943#page=2) are unnecessary for the two-forest argument.
* [Chen and Flum, Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) supply the connection from the full bounded semantics to p-optimal proof systems. Our contribution to that comparison is the restriction of the inspected descriptions and graphs. It allows an unrestricted inspector and charges deterministic work per fixed sentence.

**Discovery limits.** Compared the scoped and shared records and indexed Lean library, with stale historical vectors. Queries included two undirected paths, undirected successor, successor-invariance, spectra with binary relations, three variables, finite texts and two forests. Checked the linked primary statements and searched for related work online. The offline index used S2AG CS v2 of November 10, 2026 with citing years from 2020, arXiv snapshot 316 with updates through December 25, and Crossref-to-arXiv matches from July 2026. The [journal DOI](https://doi.org/10.23638/lmcs-14(2:4)2018) and preprint for Kopczyński and Tan matched the same record, with empty local references and citations. Manuel and the forest paper had four S2AG citing records each. Figueira's preprint had three S2AG and two Crossref hits, potentially overlapping. Older reference lists are incomplete. The [Zeume and Harwath conference](https://doi.org/10.1145/2933575.2933594) and [extended](https://arxiv.org/abs/1604.05843) versions number their successor results differently. Priority for the combined restriction, clock and count remains open.

## Replay from the repository root

```sh
u=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
t=$u/logic-symmetry-unoriented
python3 -B "$t/check_blocks.py"
python3 -B "$t/check_machine.py" --parse
python3 -B "$t/check_counts.py"
python3 -B "$t/check_control.py"
node graph/github_math.cjs "$t"/*.md
(
  cd lean || exit 1
  for name in Roles Join
  do
    "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$t/$name.lean" || exit 1
  done
)
```

Use normal Python with assertions enabled. The tests evaluate supplied witnesses and explicit finite variations. They provide no general finite satisfiability procedure. The compiler [lift.py](lift.py) returns the sentence object and scale $`kK_M`$. Calling `text()` expands the term tree. Use `--parse` to check the full syntax of the smaller machine fixtures, including bound names and the reversible change of atom spelling to $S$. The integer character counts also use a recursion on the shared terms. The cost of generating descriptions can be large. As with the source code, the implementation requires adequate memory and recursion depth.

* [Block checks](check_blocks.py) parsed 64,351 characters for the triple guard and 36,030 for the quadruple guard. For the canonical graph reading and all 873 source permutations through size six, the triple guard rejected precisely the 95 with two consecutive common forward steps. The other guard accepted all 873. Each accepted case stayed true under list reversal and failed after the specified exchange. For the four-block auxiliary sequence $`(1,3,0,2)`$ in zero-based indexing, flipping blocks independently gave 256 mask pairs per scale. Exactly the four pairs with both masks constant passed. The singleton checks compare every auxiliary list against the two predicted adjacency relations. A small directed test compares the projected truth of individual clauses.
* [Machine checks](check_machine.py) exercised honest zero-step and one-step histories, reflections, rank exchanges, local and alternating reversals, reversal of a projected path, and corrupted fields. The zero-step and one-step sizes were $99$ and $594$ for triples, then $132$ and $792$ for quadruples. The four complete sentence parses gave lengths 17,231,982 and 19,785,023 for triples, 8,705,405 and 9,985,483 for quadruples. With a path and an extra cycle in $E$ the local guards passed. With a legal auxiliary list, putting the cycle last failed the directed endpoint rule alone and putting it first failed the shift rule alone. With a matching cycle also inserted into the auxiliary relation, all clauses passed. This last experiment deliberately violates the input promise.
* [Fixed-graph check](check_counts.py) transported the two supplied two-step histories on two tapes to the **same** 2,295-vertex graph path. Together the two graph readings gave four distinct true adjacencies and eight lists. Each of the four exchanges failed. Splicing rows from the two histories failed only the state link. This test exhibits the predicted examples. Exhaustiveness rests on the proof.
* [Control checks](check_control.py) compared the symmetrized replacement on 2,640 ordered pairs over adjacent exchanges at sizes two through ten. The only unchanged exchange was at size two. The three-point graph with one isolated vertex separates the two domains of inspection.
* Replayed the directed `check_grid.py` and `boundary.py` at the pinned source. This includes the 102 row link permutations, 120 column permutations, a malformed auxiliary relation and a state splice. The earlier `Form.lean`, `Clock.lean`, `Wrap.lean`, `Shift.lean` and `Swap.lean` also passed again with warnings treated as errors.

## Formal scope

Lean 4.19.0 with `Std` checked the following lemmas.

| File | Claim | Reported axioms |
| --- | --- | --- |
| [Roles.lean](Roles.lean) | `Triple.from_starts` derives the isolation condition from start disjointness | None |
| [Roles.lean](Roles.lean) | `Triple.picked` derives exact selection of position one from the canonical edge definitions, irreflexivity and isolation | `propext`, `Quot.sound` |
| [Join.lean](Join.lean) | `Join.quotient` derives crossing of each nontrivial cut from a covering traversal with correctly typed boundaries | `propext`, `Classical.choice`, `Quot.sound` |
| [Join.lean](Join.lean) | `Join.decode` derives immediate succession by first-position ranks or their reverse from disjoint ranks, internal adjacency, last-to-first links and cut crossing | `propext`, `Classical.choice`, `Quot.sound` |

For the last two results use the block of each traversal rank, and let $`f(x,i)`$ be the rank of the vertex at word index $i$ of block $x$, with last index $`m=k-1`$. These satisfy the hypotheses by the partition, internal edges and reconstruction, as argued in [the proof](blocks.md). The formalization starts at those hypotheses. The bridge from the generated terms, the four-position decoder, the general count, and the full machine and clock composition remain hand proofs. These checks give no end-to-end certification or independent review.

**Next decision.** Review the transfer at fixed $E$ against a false positive that admits a second segmentation after the exchange, and against a legal $S$ projecting to more than one component. Either example would reopen the transfer. Separately review the directed path and clock dependencies before crediting the full equivalence. A distinct question is whether the three-position cost works for arbitrary path-supported sources with long runs of agreements. The failed middle candidate blocks only this particular decoder.
