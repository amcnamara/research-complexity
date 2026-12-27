# Evidence and limits of the composition test

[Unit-rate control](compose.md) · [Short output](short.md) · [Model comparison](transfer.md) · [Scale register](../../../../../../OBLIGATIONS.md)

## Decision for SCALE

The receiving prediction, recorded before disclosure at 07:52:54 UTC, was that linear individual times and a short stream of prescribed length do not justify adding those times on one work tape. The adverse tests included copying with one extra flag, repeated cell reuse, different work-head schedules, both steady and irregular emission, and holding everything until the marker.

| Test | What the candidate establishes |
|---|---|
| Two stages each reading one bit per step | A fixed transducer that toggles at most one bit, followed by a fixed consumer, can require quadratic work-head travel for the composite decision. |
| Reuse and reset | The producer checks three copies on the very same cells. The consumer starts each new row with the same empty stack. No reset primitive is supplied. |
| Copy plus one flag | Appending a conjunction test's first answer suffices. Its consumer verifies the second test and the last bit. |
| Output only after input ends | A bounded number of recorded sweeps implements the same map. Delaying work in the fused machine is also permitted. |
| Very short stream | For $`\log N=o(M)`$, $`M\log N=o(N)`$ and the length computation in [the short-channel proof](short.md), there is a linear producer and linear consumer requiring $`\Omega(NM/\log^2 N)`$ moves on almost all the specified YES inputs. |
| Compatible heads | The sum of actual switch distances, plus stage times, is sufficient. Bounded separation at switches or a finite-state consumer preserves additive time. |

The first failed inference from the two-tape theorem is the missing restriction to a one-way channel. The [annotated-run argument](transfer.md#a-valid-indirect-use-of-corollary-15) changes the input and uses nondeterminism to guess its extra symbols. The graph argument supplies a direct control without changing the task in a simulation. These deductions agree with the prediction.

SCALE's [parent result](https://github.com/amcnamara/research-complexity/blob/f8d6801feb03ac658231f08659784d708477d615/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-stream/scale.md) charges a producer with a small positive image on a particular source. Here the producer is cheap and the hard examples have exponentially many positive images in stream length. No threshold, oracle or class consequence is claimed. A particular transfer can escape if it can pay the switch distances, exploit another joint representation or compute the final predicate directly. The bounds do not exclude these possibilities on a different language.

## Sources and attribution

* [Dvir and Wigderson, Theory of Computing 6 (2010)](https://theoryofcomputing.org/articles/v006a012/), PDF SHA-256 `012022b368e52461058f3919d7156422df2e33b50cb6f160674284bd63371865`. Checked [Corollary 1.5 and footnote 4](https://theoryofcomputing.org/articles/v006a012/v006a012.pdf#page=5), vertex expansion on p. 296, Definition 5.2 and [Corollary 5.4](https://theoryofcomputing.org/articles/v006a012/v006a012.pdf#page=13). The direct proof takes the latter's graph existence at each size as an external theorem. It needs no efficient graph generator on the tape.
* [Galil, Kannan and Szemerédi, CUCS-301-87](https://mice.cs.columbia.edu/getTechreport.php?format=pdf&techreportID=1086#page=5), scan SHA-256 `3189ccacd8434bb2b4fe355f42bd285424b9a41d856a13d487ec187dec5a5f5f`. Used Problem 2, Theorem 2, Corollaries 2–5 and the definition of the language in [Section 2](https://mice.cs.columbia.edu/getTechreport.php?format=pdf&techreportID=1086#page=11). The theorem appears on printed p. 4, PDF p. 6. Checked the theorem and the encoded instructions against page images. Corollary 8 also credits Li with a superlinear two-pushdown comparison. A shared control manipulating several stacks need not factor into two independent tests. The [STOC 1986](https://doi.org/10.1145/12130.12135) and [JCSS 1989](https://doi.org/10.1016/0022-0000%2889%2990036-6) records are related editions. Their full texts were not verified line by line against this report.
* [Bourgain and Yehudayoff, arXiv:1108.2555v1, p. 2](https://arxiv.org/pdf/1108.2555v1#page=2) describe partitioning an interval to get bounded-degree monotone bipartite graphs with both sides of prescribed equal size. [Dujmović, Sidiropoulos and Wood, Chicago Journal of Theoretical Computer Science, 2016, Theorem 1.3](https://cjtcs.cs.uchicago.edu/articles/2016/1/cj16-01.pdf#page=3) already establish an infinite family of bipartite expanders on three noncrossing matching pages. Their [preprint v3](https://arxiv.org/pdf/1501.05020v3#page=3) labels this Theorem 3. The simple layer routing used here only needs to carry the original cut through three pages. We do not assert priority for that graph transformation or for obtaining a three-page family.
* The [visit record](https://github.com/amcnamara/research-complexity/blob/fd2ab7fcd61db3a51ea4a453aee5a5fde271455a/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-order/order.md) and its use of labels and split bits are from REUSE. The [independent review](../tape-check-order/review.md) applies to the earlier permutation theorem. The stage decomposition, routing through the three command pages and the single extra snapshot for spread-out filler require their own verification.
* Searched the shared index for one-way tape simulation, including local and program results. Local vectors were stale. Offline academic coverage was S2AG CS v2 of 2026-11-10, arXiv changes through 2026-12-25, and Crossref links through July 2026. Checked citations and references for both Dvir–Wigderson title records, the GKS conference and journal identifiers, the monotone-expansion preprint and STOC and journal identifiers, and both versions of the layout paper. The graph has sparse older references and a citing-year cutoff of 2020. It failed to resolve the GKS journal identifier and several editions were split. Primary sources, title searches and web checks for later work and corrections supplemented those results. Priority for the combination here is open.

## Reproduction

Run from the checkout root. The two Lean files use the pinned Lean 4.19.0 toolchain and `Std`. Build the local import in an empty scratch directory.

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth-compose
scratch="$(mktemp -d -t verify-compose)"
(
  cd lean &&
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="../$d" \
    -o "$scratch/Routes.olean" "../$d/Routes.lean" &&
  LEAN_PATH="$scratch" "$HOME/.elan/bin/lean" --trust=0 \
    -DwarningAsError=true --root="../$d" "../$d/Crowded.lean"
)
rm "$scratch/Routes.olean"
rmdir "$scratch"
python3 -B "$d/replay.py"
python3 -B "$d/short_check.py"
node graph/github_math.cjs "$d/compose.md" "$d/short.md" "$d/transfer.md" "$d/checks.md"
node --test graph/test_markdown_math.cjs
```

### Formal coverage

[Routes.lean](Routes.lean) proves `TapeCompose.order`, via `budget`, `pathBound` and `atEdge`. Given walks between original endpoints in the layered graph, maximum load $d$, degree at most three and valid endpoints, it bounds the number of separated original edges by $`d(J+3R)`$. The nine-bit labels are arbitrary, and load counts edge occurrences with multiplicity. All four axiom checks report only `propext` and `Quot.sound`.

[Crowded.lean](Crowded.lean) uses a block indexed from its wrapper tag to its last filler bit. In the short proof set $`n=10k-1`$ for the final index in this module. The first command bit has offset one. The declarations `manyBlocks` and `fillerCount` prove the lower count given a strict majority and an upper bound on internal changes. Their axiom checks report `propext`, `Classical.choice` and `Quot.sound`. The declarations `keptLabel` and `fixedOnRecord` verify the common label and equality of selected filler values assuming the accepted splice and correct later copies. Both use only `propext` and `Quot.sound`.

The layout of the pages, congestion calculation, input distribution, use of independent coordinates, conversion of a tape path to a record, correctness of mixed paths, machines, time and tail estimates and the indirect simulation are hand arguments. The graph theorem is external. The previous CHECK verdict covers none of these new deductions.

### Finite controls

[replay.py](replay.py) implements one-bit transitions seeing only finite control, a bit and one work symbol. It compares the immediate and marker-only emissions, checks the involution, and compares composition with a separate whole-row parser. Tests include all 512 token values, 1,875 port histories, 82 truncations, 700 further binary strings and explicit flag and padding tests. An early harness assertion incorrectly assigned the outgoing head step on a separator to the old sweep. The corrected check assigns the emission to the old cell and permits the step to turn. The subsequent replay passed.

For the complete graph on four vertices on four matching pages, the three-page construction passed nesting, load and 65,536 binary cut checks. For 21 assignments of its 18 lifted edge bits at length 512, the test rejected all 3,024 individual endpoint changes, including changing one endpoint in all three rows at once. Changing both endpoints consistently gives another accepted word.

[short_check.py](short_check.py) is an independent format and parameter check. On a padded instance with a 512-bit output, 864 single-copy filler changes failed while all 288 consistent triple changes retained the same output. Checks include seven header lengths, caps and malformed endings. Of 65,536 label strings, 40,960 had a strict majority of representatives and satisfied the whole-block count. All 180 large integer parameter checks passed. The small graph and integer examples check the finite steps, without testing the asymptotic expansion theorem.

## Receipt

The receiving ticket `tape-scale-stream` closed at `f8d6801feb03ac658231f08659784d708477d615` before this comparison was published. The subsequent `tape-scale-queries` question concerns multiple erased queries with replies, outside this no-feedback control. The receiving prediction is documented above. Supervisor relay and the receiving owner's response to this result remain unconfirmed.
