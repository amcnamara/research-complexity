# Sources, controls and review limits

## Which parts transfer

* [SYNTH on matching inputs](https://github.com/amcnamara/research-complexity/blob/911a1e1ff0c9640f8239acb429b5418b8a3f4843/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-matching/result.md), `911a1e1ff0c9640f8239acb429b5418b8a3f4843`. The new formula applies this guard, with a restricted permutation table, after constructing and checking a linear successor. The directed interpretation needs the offsets to address one common second block, as well as the suffix condition. Both checks remain in force.
* [SYMMETRY on two undirected paths](https://github.com/amcnamara/research-complexity/blob/1c6bdc8ce3f6e7885cf339db27b5120d11b6f641/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-unoriented/blocks.md), `1c6bdc8ce3f6e7885cf339db27b5120d11b6f641`. We retain the idea of recovering directed arrows by terms and using the genuine spanning promise. The old graph path supplied consecutive positions and had two readings. Here matched pairs alone do not order blocks. The distance test, directional permutation restriction, unique cut and cycle count are specific to the new proof.
* [SYNTH on text spectra](https://github.com/amcnamara/research-complexity/blob/9aca64aad798f00c6979001f80c2654646ea3a82/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-text/streams.md), `9aca64aad798f00c6979001f80c2654646ea3a82`, and the [history scan review](https://github.com/amcnamara/research-complexity/blob/891693dccf1ae0b6718f33834b45dce0b98a9944/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-heads/review.md), `891693dccf1ae0b6718f33834b45dce0b98a9944`. We use their bilateral schedule and the complete history checks before any filtering. The review of the scan does not independently verify the serialized automaton, the cycle translation or its use in bounded inspection.
* [Synchronized timer](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/result.md#from-the-full-inspector-to-the-restricted-one-and-back), `f7b97b91586ae220bc5232f376214b3cb1caca4e`. This is the unary-prefix and nested scanner version. [cycle.py](cycle.py) uses the three-name term machinery of [direct.py](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/direct.py) at `6aa4f69c10aae28283de9f2ed77721915c438a35` and its earlier `grid.py` dependency. The second atom slot is instantiated by undirected adjacency alone. The first replay uses the pinned matching `controls.py`. The second also imports the pinned `streams.py` and its `trace.py` dependency.

## Why an arbitrary cut is inadequate

[Grange, LMCS 2021, Theorem 2.6 and Lemma 2.7](https://arxiv.org/pdf/2009.11758#page=6) treats **already invariant** queries and a directed circular successor. In particular an existential choice of a cut can transfer a query promised independent of linear succession. Here independence itself is being tested. There is no such promise and no direction.

On the matching with pairs $`\{0,1\}`$ and $`\{2,3\}`$ take the linear test that the first two positions are unmatched to each other. It changes truth over lists. Every circle contains some edge outside the matching, so some reading of every circle passes. The three unoriented cycles have respectively four, four and eight passing readings out of eight. Thus existentially cutting in either direction would erase the disagreement even at size four. The new encoding defines its own unique arrow. No point parameter is maintained during the source evaluation.

[Bojańczyk, David, Muscholl, Schwentick and Segoufin, Proposition 28](https://www.labri.fr/perso/anca/Publications/bdmss11.pdf#page=21) give undecidability with three variables, data equality and immediate succession. The proof already pairs occurrences, uses letters to distinguish projections and tests local alignment. Treating equality plus a matching as data classes of size two is a close precedent. That result uses a labelled linear setting and supplies no exact fixed-matching time map on undirected cycles. [Manuel, Theorem 4(b)](https://devmanuel.github.io/papers/mfcs2010.pdf#page=11) also gives global undecidability in the two-successor text setting. These precedents do not supply the clock. [Inspection](inspection.md) identifies the additional results used for the parameter bounds and two-variable comparison.

**Search scope.** Compared published program results, the shared local index with stale historical vectors and indexed Lean libraries. Search terms included perfect matching, Hamiltonian cycle, undirected successor, circular invariance, data words and adjacency. The library hits included directed cycles and grid routings. We checked the relevant primary statements online. The academic index used S2AG CS v2 from November 10, 2026 with citing years from 2020, arXiv snapshot 316 with updates through December 25, and Crossref-to-arXiv links from July 2026. Citation searches found 61 S2AG hits for the [data-word journal version](https://doi.org/10.1145/1970398.1970403) and 15 for the [earlier LICS version](https://doi.org/10.1109/LICS.2006.51), with incomplete older references. For Grange the preprint and [journal](https://doi.org/10.46298/lmcs-17(3:20)2021) and [conference](https://doi.org/10.1145/3373718.3394767) identifiers point to related records. Counts can overlap. Priority for the simultaneous restrictions, exact calibration and orbit count remains open.

## Replay

From the repository root use the following, with Python assertions enabled.

```sh
u=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
t=$u/logic-symmetry-cycle
python3 -B "$t/check_cycle.py" --parse
python3 -B "$t/check_events.py"
python3 -B "$u/logic-synth-text/streams.py"
node graph/github_math.cjs "$t"/*.md
(
  cd lean || exit 1
  for file in "$t/Marker.lean" "$t/Cut.lean" \
      "$u/logic-synth-matching/Compile.lean" "$u/logic-synth-matching/Joins.lean"
  do
    "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$file" || exit 1
  done
)
```

**[Cycle fixtures](check_cycle.py).** One letter uses $`r=2`$, $`K=8`$. All 42,917,204 characters of the expanded one-letter guard passed the pinned printing check. For larger cases the tests evaluate the shared term graphs. Expansion size is a fixed cost per description. The code is for finite controls with sufficient recursion depth and memory.

* Of 1,068 perfect matchings on circular ranks of sizes four, six, eight and ten, exactly the expected 16 dihedral images at size eight passed. Conversely, fixing the eight-vertex matching gave 384 true cycles among 2,520, represented by 6,144 true lists. All rotations and reversals of one true list passed. A permutation fixing both ends leaves two candidate marker sides on the one-point code.
* For 232 text layouts, every true list stayed true on exchanging the endpoints of a marker and became false on exchanging its second and third ranks. Missing, asymmetric, looped and multiple partners were rejected.
* Concatenate two complete singleton layouts on one legitimate circle. There are two arrows from second tails to first markers. **Only** the one-cut rule fails. For a different test, put a singleton layout on one cycle and two further points on separate all-first and all-second cycles. Keep the matches of their corresponding blocks. Every clause of the layout guard passes, including the unique cut. This deliberately malformed auxiliary relation demonstrates the role of the single-cycle promise.

**[Event fixtures](check_events.py).** One fixed automaton handles a blank machine with stationary head, no writes and transitions $`a\to b`$, $`b\to a`$ or $`b\to h`$, with $h$ the accepting halt. Constant tape data are omitted. A row has a repeated state and a delimiter. The front reads a new left cell followed by one cell per old rear symbol through the delimiter and then a new delimiter. The transition into a new row checks the control change. Only the halt row authorizes the final drain. With projections equal the machine accepts exactly at positive even times. The 21 annotated event letters give $`K=14`$.

| Time | Vertices | Supplied traversal |
| --- | --- | --- |
| $0$ | $56$ | Invalid state link into drain |
| $1$ | $168$ | Invalid state link into drain |
| $2$ | $336$ | True, exchange false |
| $3$ | $560$ | Invalid state link into drain |
| $4$ | $840$ | True, exchange false |

On the time-two example a corrupted final rear symbol broke only symbol pairing. Adding the stricter third-power gap broke only that new test. The table checks particular traversals. Exact absence at odd times follows by the proof. The four-point existential-cut comparison above was also replayed.

The pinned scan exercises time zero and time two with 256 **unannotated** side and symbol choices, giving four and 24 text events and 64 and 384 cycle vertices. The regular checks for these two examples are performed separately. The general construction uses the full transition annotation. The earlier stream controls passed again on 14 accepted histories, 42 drain edits, 18 splices and 46,472 finite pairing cases.

## Formal scope and next decision

Lean 4.19.0 checked the following with warnings as errors. The new results report only `propext`, `Classical.choice` and `Quot.sound`.

* [Marker.lean](Marker.lean) proves the outward rank computation, distances inside one interval, the first-versus-last test for both kinds of reversal, and sorting by distance, under the stated length and permutation premises.
* [Cut.lean](Cut.lean) proves propagation of direction from the cut along a covering cycle list and exact linear succession after deletion. The traversal is numbered just after the selected arrow, with the direction chosen to put that arrow last.
* The directed `Compile.lean` and `Joins.lean` were rerun. They cover the earlier substitution, guard semantics and interval consequences under their premises.

The connection between the terms and the rank hypotheses, the global count, the history and time arguments, and code correctness remain hand arguments with finite checks. The machine-to-automaton step is specified mathematically. No end-to-end formal verification or independent review of the new result is claimed.

**Review decision.** Test the two reverse cases at the first marker, the antipodal distance at one point and whether a legal cycle with several groups can survive the orientation, cut and suffix guards. A second valid linearization of one passing pair would invalidate the count. A legal disagreement off the calibrated sizes would reopen the spectrum claim. The separate inspection consequences also depend on the earlier history and clock arguments.
