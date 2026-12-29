# Evidence for the two-message cut

## Exposure and comparison

This is the author's follow-up to the map split, [private wiring](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/decision.md), [interaction bound](https://github.com/amcnamara/research-complexity/blob/feeaa95a05955faec618b5bef4e2cda3d7f782c1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap/decision.md), [sharing comparison](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/decision.md) and [position tests](https://github.com/amcnamara/research-complexity/blob/4499abe35113483844e37647a9618fc7164e4b99/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-efficient-cut/decision.md). No independent review is claimed. Before comparison the recorded prediction was that a large first-message class would retain many possible queries at a late block chosen by the other holder. The adverse possibility was that the inverse condition on a genuine prefix would use all private data just to preserve the query history. Subsequent predictions recorded the projection test, carrying the order in a bank of shifts, tests among equal histories, nested codes and the cut for arbitrary reuse.

A fixed order permitted sparse sampling and refuted the proposed linear lower bound on the old example alone. Conversely, allowing an arbitrary sequence of independent private commands raises a real consistency issue. Along a mutual prefix one word and the predecessor map already determine all earlier states. The two successful constructions use different ways around this. One carries a small ordering choice repeatedly. The other reuses a supplied prefix to test many coordinate pairs without interfering with any earlier step.

### Literature and coverage

* [Grigni and Sipser, ``4–6, Lemmas 5.3, 6.1 and 6.2](https://www.cs.emory.edu/~mic/papers/2b.pdf#page=6) supply the older density restriction for locating a change. [Loff and Mukhopadhyay, STACS 2019, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.50/LIPIcs.STACS.2019.50.pdf#page=4) state the Switch relation with equality and its attribution. The [previous adaptation](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/prefix.md) concerned parity with ordinary order and unrestricted interaction. In the present game the **second** speaker chooses a subset order, and an entire class of first inputs must be served by the same reply function. The new counting argument uses the sum over projections and a common input distinguishing two leaves by colour.
* [Nisan and Wigderson, `2.2, Theorems 2.3 and 2.4](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/NOAM/ROUNDS/SICOMP/FINAL/final.pdf#page=4) compare starting directions even for a Boolean pointer output. Their feeding order and communication scale differ. Our two restrictions concern one forced bit of explicit two-name maps, and either fixed starting direction gives linear cost in the **printed** length.
* [Augmented Index, definition and prefix side information](https://www.cs.dartmouth.edu/~ac/Pubs/random11augidx.pdf#page=2) motivates comparison with a known prefix. A single requested data bit after a prefix would be easy with an adaptive reply carrying its address. Here the replier selects a family of equality tests whose choices number exponentially many in the reply lower bound. [Sauer's 1972 bound](https://www.sciencedirect.com/science/article/pii/0097316572900192) and [Haussler's packing bound, Theorem 1](https://www.cs.columbia.edu/~djhsu/coms4995-s20/haussler-packing.pdf#page=2) are classical. We give the required elementary forms, including constants. The shattering bound in Lean uses Mathlib.
* The [flow step](gates.md#many-gates-depend-on-both-private-inputs) is ordinary vertex splitting and [integral augmentation](https://courses.csail.mit.edu/6.854/20/Notes/n07-flow_computation.html). Its input here is a cut inequality for local summaries at prescribed times. A shared producer used many times has a single charge. The proof permits compression against the opposite input on the promise.

**Priority remains open.** Checked the local semantic and lexical indexes, program evidence and web sources under asymmetric communication, ordered equality, Switch, private names, two rounds, augmented indexing, shattering, packing and circuit cuts. The local history shard reported staleness and the program shard sometimes had stale vectors. The relevant earlier proofs above were read at pinned paths. The academic graph reported S2AG CS v2 dated 2026-11-10 with citing years from 2020, abstracts from 2018, arXiv snapshot 316 with metadata through 2026-12-25 and Crossref links through July 2026. Reference and citation checks included both conference and journal identifiers for Grigni–Sipser and Nisan–Wigderson, the STACS identifier and [ECCC version](https://eccc.weizmann.ac.il/report/2018/175/) for the lifting comparison, Augmented Index preprint and publication records, the Sauer and Haussler journal records, and the asymmetric data structures record. Several reference lists were empty. The Nisan–Wigderson journal and the FOCS Augmented Index identifiers did not resolve in that snapshot. The ECCC file could not be compared line by line and the STACS version was used. These gaps preclude a conclusion from missing hits.

## Replay

Use the pinned Lean 4.19.0 and sibling Mathlib checkout as for [the previous finite game](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/formal.md). No project build files need to change. Run from the repository root.

```sh
set -e
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut"
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH |
    tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  for name in Order Tests Weighted; do
    lean -j 2 -t 0 -DwarningAsError=true --root="$work" "$work/$name.lean"
  done
)
python3 -B "$work/printed.py"
python3 -B "$work/messages.py"
node graph/github_math.cjs "$work"/*.md
node --test graph/test_markdown_math.cjs
```

### Formal coverage

* [Order.lean](Order.lean) proves `OrderCut.two_message` for arbitrary finite alphabets and deterministic message functions. A mask selects the coordinates actually compared, with the padded failures suppressed. The replier can use projected candidates in the sender alphabet. Each of these queries is realized in [the printed construction](prints.md) by appending reserved symbols. The Lean witness invariant includes avoidance of any two words on the selected positions and an adjacent-boundary distinguisher for any two different candidate replies. This suffices for the finite inequality even without representing a maximal ternary tree explicitly.
* [Tests.lean](Tests.lean) proves the two-bit guard equations, injectivity of adaptive replies on all anchor choices under the joint shattering and fixed-summary hypotheses, and the conversion of that injection to a cardinality bound. Distinct test positions may share anchors.
* [Weighted.lean](Weighted.lean) proves the weighted shattering estimate, the integer budget for $`3s\le n`$, and the cancellation in (4) in [the pair argument](pairs.md#a-finite-bound-and-a-constant-in-printed-length). The parameter `G` in `first_class` denotes the full anchor allowance $`8^p`$. The conditional letter set is represented by its family of supports. The lemma takes the prefix tree and reply inequalities as hypotheses.

All axiom reports used at most `propext`, `Classical.choice` and `Quot.sound`. The guard uses none. The selection of a conditional fibre and its anchor assignment, graph realization, asymptotic translations, nested code, physical gate pricing and general flow argument are hand proofs.

### Finite checks

[printed.py](printed.py) reuses [the earlier record serializer, public clock and literal slots](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/check.py) and implements both new constructions. It exhausts small clocks and uses the control dependencies to factor the remaining mutual equations into two-bit tests. It also checks actual compositions on all predicted edges. It does not enumerate the entire vertex cube.

| Product | Parameters | Pairs | Outcome |
| --- | --- | ---: | --- |
| Ordered | $`(p,n)=(2,2)`$ | 576 | 468 unique |
| Ordered | $`(p,n)=(3,2)`$ | 13,824 | 8,640 unique |
| Pair tests | $`(p,n,s)=(2,3,2)`$ | 656 | All unique, 332 red |
| Pair tests | $`(p,n,s)=(3,2,1)`$ | 304 | All unique, 248 red |

The order cases cover all subset descriptions, including repeated orders, all sender letters except the reserved one and all opposing letters. The tests compare the full endpoint set including disconnected components. Pair lists in the check are combinations of distinct unordered pairs with equal histories.

[messages.py](messages.py) checked all 65,535 nonempty first classes on two four-symbol coordinates and 817,428 pairwise leaf witnesses. It tested 96,768 adaptive reply and budget combinations, including every comparison pattern, for three two-bit letters. At raw dimensions one, two and four it used an explicit nested code and checked its distance. It tested 29,120 decoded replies with 2,116 compressed systems flagged inconsistent before suffix evaluation. These are implementation and boundary controls, distinct from the asymptotic existence proof.
