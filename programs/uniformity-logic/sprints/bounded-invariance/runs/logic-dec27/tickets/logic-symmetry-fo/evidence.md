# Scope, comparison and replay

This is a working proof for the [three-variable result](result.md). It tests a syntactic restriction on the evaluated sentence. The hardware or language used by an inspector is unrestricted. Neither the earlier gate-orbit obstruction nor a proposed two-head theorem is a premise.

## Closest comparisons

**Grid on a string.** [Benedikt and Segoufin, Proposition 3.1 and Figure 1](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/BS-jsl09.pdf#page=5) prove undecidability of order-invariance over strings. Their proof already uses the string successor and the successor of the extra order to lay out a machine grid, with unary labels on the string. The present task concerns arbitrary digraphs. The formula must force the path, recover all labels, support variable reuse and preserve an inclusive time bound. [Manuel, Theorem 4(a,b)](https://devmanuel.github.io/papers/mfcs2010.pdf#page=11) gives related finite satisfiability results on words with two successors, using three names with the successors or two with their orders also available. The signature and the background class are essential. The two-variable control here has one arbitrary digraph and one auxiliary order. Its order successor is unavailable as a basic relation.

**Variable count and cardinality.** [Kopczyński and Tan, Theorem 3.2](https://arxiv.org/pdf/1403.2225#page=6) already use bounded-variable tape diagrams and local shifts, with three variables in the binary case of their construction. Their [binary vocabulary reduction, Theorem 1.1](https://arxiv.org/pdf/1706.08691#page=2) preserves the number of variables from three onwards, with an affine change of spectrum and a single bipartite graph relation. A cardinality-preserving encoding up to rescaling is thus a real precedent. It does not itself force an ordered spanning path or give the disagreement pair on it.

**Uniform bounded questions.** [Chen and Flum, Pr998, Propositions 13–14 and Lemmas 16–18](https://ddd.uab.cat/pub/prepub/2011/hdl_2072_169261/Pr998.pdf#page=12) connect the unrestricted bounded model, noninvariance and acceptance problems in the uniform classes they study. Guessing one structure with two orders and evaluating the sentence is already in Lemma 17. Our timer spells out the exact dependence on the chosen size. The reverse construction goes directly from the source machine to a three-name sentence. In particular it avoids using a fresh unary marker on an arbitrary small model. A singleton has only one order. Here even time zero gets a whole block and two distinct orders. For the deterministic proof-translation consequence we use [Chen and Flum, Theorem 7 in the author text](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). The theorem numbers refer to these versions.

**Two names.** Use [Zeume and Harwath](https://arxiv.org/abs/1604.05843) and [Bednarczyk and Grange, Theorem 3.7](https://arxiv.org/pdf/2304.08410#page=8) for global decidability. The [separate chord argument](two.md) bounds *all* models under a path-support hypothesis. The distinction between decidability on the whole class and a promise on the input matters for that proof.

**Local derivation.** The [SYNTAX row argument](https://github.com/amcnamara/research-complexity/blob/8fbddf57e266da9570d301865d710ef3ff69ec3d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/rows.md) uses a common tag for a whole transition of a multitape machine. We retain that safeguard. Here horizontal equality and vertical composition replace the moving-head comparisons. The [SYNTH comparison](https://github.com/amcnamara/research-complexity/blob/d91c3f54d1cefa8b5bd9fd57161531cd0f215f97/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth/comparison.md) flags the singleton issue and separates exact from inclusive queries. No reviewer verdict on either source transfers here.

**Search limits.** Compared the program records, local semantic and academic searches, and public primary texts for order-invariant logic, finite satisfiability with successors, variable hierarchies, graph spectra and bounded inspection. The offline sources were the November 10, 2026 S2AG CS v2 subset (citing years from 2020), arXiv snapshot 316 with updates through December 25, 2026 and July 2026 Crossref-to-arXiv matches. The local graph returns nine citing items for the [colored-string paper](https://doi.org/10.2178/jsl/1231082307) and four for [Manuel](https://doi.org/10.1007/978-3-642-15155-2_45). The [two-variable preprint](https://arxiv.org/abs/2304.08410) and [journal DOI](https://doi.org/10.46298/lmcs-21(1:30)2025) coincide there. The first spectra preprint and [its journal version](https://doi.org/10.1145/2733376) resolve separately. Reference and citation coverage for both spectra papers is sparse even after matching the [second journal identifier](https://doi.org/10.23638/lmcs-14(2:4)2018). Local historical indexing is incomplete. No priority claim follows for the combination of resources, the new encoding or the direct control.

## Replay from the repository root

```sh
ticket=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo
python3 -B "$ticket/geometry.py"
python3 -B "$ticket/replay.py"
python3 -B "$ticket/chord.py"
node graph/github_math.cjs "$ticket"/*.md
(
  cd lean || exit 1
  PATH="$HOME/.elan/bin:$PATH"
  for name in Form Wrap Two Clock
  do
    lean -t0 -DwarningAsError=true "../$ticket/$name.lean" || exit 1
  done
)
```

Use Python with assertions enabled, and the Lean 4.19.0 toolchain pinned under `lean/`. No extra Python packages are required. The scripts take supplied finite examples and test independently generated rows, edges and formula expansions. They do not search for accepting computations. Exact test coverage appears with the [grid](grid.md), [machine](machine.md) and [two-variable](two.md) arguments.

All nine listed Lean theorems passed with trust level zero and warnings as errors. The following are the reported axioms.

| File | Theorems | Axioms |
| --- | --- | --- |
| [Form.lean](Form.lean) | `correct`, `closed` | `propext`, `Quot.sound` |
| [Wrap.lean](Wrap.lean) | `next_row`, `cutoff` | `propext`, `Quot.sound` |
| [Wrap.lean](Wrap.lean) | `width` | `propext`, `Classical.choice`, `Quot.sound` |
| [Two.lean](Two.lean) | `preserve` | `propext` |
| [Two.lean](Two.lean) | `cover_pair` | `propext`, `Classical.choice`, `Quot.sound` |
| [Clock.lean](Clock.lean) | `long_enough`, `threshold` | `propext`, `Quot.sound` |

The rectangle reconstruction, interpretation of the machine, choice of the chord, implementation of the synchronized verifier and reduction between inspectors are hand proofs. Lean checks the indicated subclaims under their stated hypotheses. It does not certify the Python implementation. There has been no independent review of the combined claim.
