# Which endpoint information survives the colour promise?

[Promise register](../../../../../../OBLIGATIONS.md) · [Source conventions and shared traces](traces.md) · [Locality two](two.md) · [Path restrictions](paths.md)

**Candidate, no independent review.** For a labelled synthetic circuit End-of-Line graph the map preserves every answer and its bit at locality two using $O(r)$ vertex bits and $O(r\log(r+1))$ printed bits, where $r$ counts input wires and gates including the label. The same comparison admits the following distinctions.

| Source | Condition on the answers | What reaches the two sides |
|---|---|---|
| Specified bit of Unique-End-of-Line | One other endpoint | Its requested bit, exactly one answer |
| Circuit label on exact End-of-Line | All other endpoints agree | Every answer, with its orientation and label |
| Label at Other End of This Line with unary allowance $k$ | Only detached paths longer than $k$ must agree with the terminal from zero at both ends | Terminal and all endpoints of the longer detached paths. The size parameter becomes $(k+1)r$ |
| Label specified only at the reachable terminal | None on other paths | Insufficient for the direct map. A detached opposite-colour edge on a four-vertex graph defeats it |

The maps are uniform and deterministic. They can reject malformed lists and invalid exact-source data during preprocessing and return a fixed valid instance on those strings. No endpoint agreement or distance promise is tested. A target separator must be polynomial-time on all strings and exact on both sides. Its answer anywhere else is free. The reduction needs just one invocation. All of a target's wiring, including any auxiliary names, remains visible.

With fixed-width tables the composition also takes one answer to **any prescribed positive odd multiplicity** at $K=2$, with added vertex cost linear in the bit length of the multiplier up to the constant in the encoding. The common colour need not identify any location. Neither these comparisons nor an exact search theorem supplies a time lower bound for the promised decision.

## Attribution and boundaries

The initial prediction was that partial traces could preserve labels bijectively and that two disconnected edges would defeat a reachability-only test. The linear bound at locality two came after comparison with Lee. The qualitative label comparison follows by a short adaptation of earlier work. The quantitative point here is linear vertex width at locality two.

* [Rubinstein, arXiv v2, 29 August 2016, Theorem 5.2 and proof](https://arxiv.org/pdf/1606.04550v2#page=22) gives a linear reduction to LocalEndOfALine with two copies of computation data. The local model allows a membership test and imposes a bound on changed bits. We use shared computation data with parallel depth layers. We need individual validity, degree and source tests and do not need a bound on the number of changed bits.
* [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, Definitions 3.7 and 3.9, Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) give the exact source convention and a fixed-locality search theorem via a local problem. Their permissive result (Theorem 3.6) permits different outputs. Search completeness by itself states no two-sided agreement guarantee.
* [Lee, Zenodo v1.0.0, 16 December 2026, Definition 2.2, Lemmas 3.1–3.4 and Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives a quadratic-width guarantee at locality two, bijective on solutions. Pages 11–12 use separate slots for prefixes, with a projection onto the input digits of the main slot. For the qualitative label implication, first put $x$ at $(\ell(x),x)$ with $\ell(0)=0$, route the old proposals between these words and give every unused word two self proposals. This costs linear circuit size. In Lee's explicit projection take the input digit representing the label and permute it first, preserving zero. Thus the qualitative agreement map needs no priority claim. Our derivation in `two.md` uses Lee's guard and gate re-evaluation. The bounded number of slots comes from compiling the first graph's local rules, without a global conjunction. Width is linear in the original gate count plus input width. We did not audit the external Lean project or rely on its correctness. Where page 12 uses “unique source”, only the designated source is needed. With several paths there are other sources.
* [Ghosh, Goldberg and Hollender, v1, 8 December 2026, Definition 2.7](https://arxiv.org/pdf/2612.13114v1#page=8) and [Goldberg, Papadimitriou and Savani, May 2013, Section 2](https://doi.org/10.1145/2465769.2465774) identify the two named search conventions. The requested-coordinate and bounded-detachment decisions are the restrictions used here. No hardness statement about unrestricted search is imported.
* The [one-to-three construction](https://github.com/amcnamara/research-complexity/blob/fae3c58e681f1128abb23a2b9079866ba571708a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-multiplicity/proof.md) motivated the odd multiplier. The [fixed-colour selector comparison](https://github.com/amcnamara/research-complexity/blob/2c3eedcd89ee6bc1d1bbae1a66b8715fe150a39f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-selection/colour.md) explains the limit of using a full-answer decoder. Taking $L$ constant here likewise preserves the full answers while fixing the decision in advance.

These are method and definition comparisons. The December arXiv and Zenodo records are external preprints for this assessment. The linked proofs derive the needed local properties. No external conjecture is a premise.

**Coverage.** Local semantic and lexical searches included `Exact-EOL`, `endpoint agreement`, `forced bit` and `other end of this line` across programs, history and public records. The legacy index was flagged stale. The offline academic graph covered S2AG CS through 10 November 2026, arXiv 316 supplemented through 25 December 2026 and Crossref to July 2026. The low-depth total search query and indexed Zenodo text identified Lee. We checked both directions of available citation records on arXiv 1606.04550, 1006.5352, 2612.13413 and 2612.13114, their identified publication or arXiv DOIs and both Zenodo identifiers 25293697 and 25293698. The 2016 conference identifier did not resolve locally. The index grouped the preprint with the later SIGecom record. Older incoming results were sampled. Recent records lacked S2AG links. A broader auxiliary search for Unique End of Potential Line hit a temporary storage limit and was repeated on titles. Primary pages and current web searches supplemented these partial sources. Citation coverage, later editions and priority remain open.

## Replay and scope of verification

Run from the repository root with Lean 4.19.0 pinned in `lean/lean-toolchain`.

```sh
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement
python3 -B "$D/census.py"
python3 -B "$D/paths.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/Pairs.lean" && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/Splice.lean")
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

* [Pairs.lean](Pairs.lean) proves the two-way guard condition (`propext`), exact evaluation on adjacent prefixes with specified inputs (`propext`, `Quot.sound`) and transfer of a common bit given lifting, coverage and label equality (no axioms).
* [Splice.lean](Splice.lean) proves the new mutual-edge relation, source preservation and endpoint deletion for any two proposed partner maps. All three report `propext`, `Classical.choice` and `Quot.sound`. The short-path interpretation, diagram, circuit realization, locality and size bounds are hand arguments.
* [census.py](census.py) tests all 256 pairs of three-bit registers and failure bits. By the guard result a mutual pair must use zero guards and meet every test on both words. After ruling out multiple active blocks and inactive data, the script evaluates every assignment of the remaining active block data in parallel. It compares the resulting **entire edge set**, including the blank loop before conjugation, against the canonical diagram. It tests four small instances of the second-stage interface directly. It does not enumerate an exponential raw cube for the composed reduction.

| Interface | Vertex bits with guards | Core assignments | Verified mutual edges |
|---|---:|---:|---:|
| Blue | 635 | 201,730 | 20 |
| Red | 919 | 3,428,354 | 24 |
| Mixed | 531 | 13,570 | 20 |
| With cycle | 635 | 201,730 | 29 |

One negative control changes only the forward writer of the shifted $Z$ gate in $T_0$, copying the activity of $T_{-1}$ instead. On the red interface, just after $T_{-1}(0)$, this produces the word $T_0(0)$ with that gate flipped. It has a mutual predecessor and no mutual successor. Its inactive $B$ colour is zero. This exposes a false blue sink when re-evaluation of one wire is lost.

[paths.py](paths.py) checks all 3,072 source-valid two-bit proposal pairs, 32,448 partner assignments restricted to the relevant ports and 12,288 length tests. Additional examples exercise both terminal colours, detached paths of lengths one and two, a cycle and 24 cases of odd multiplicity including unused indices. These are finite checks of the input transformations. They do not establish uniformity or asymptotic claims.

**First gap and next decision.** The arguments give exact comparisons of promises. They do not constrain the internal representation of a separator, and no unrestricted lower bound follows. A useful next test is independent verification of the linear-width two-input construction. A distinct scientific question is whether agreement can be guaranteed on longer detached paths by a locally checkable pairing without a supplied partner map or unary distance budget. The four-vertex failure rules out passing the reachable bit through unchanged.
