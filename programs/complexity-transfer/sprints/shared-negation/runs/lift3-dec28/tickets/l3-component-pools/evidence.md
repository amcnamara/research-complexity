# Scope, source comparisons and checks

## What was tested

The forecast at [the starting comparison](../../../../SPRINT.md#remaining-work-in-lift3-dec28) was that reusing a maximizing root would let one large component hide a smaller failure. The [hour-five calculation](../../reports/2026-12-29-043129-hour-five.md#three-component-scores-with-one-selector) through `b2398573ba29171e0a580eff8f80d8a120918265` already removes repetitions for three roots. My first tests were genuine repetitions, many higher feasible scores, then all zero-mixed permission masks. I used the [actual matching graph](../l3-mixed-excess/roots.md) at `642400602e5a2a795358e39a32d0083dcc0ced0f`. The component is a component of retained **equations** with their actual multiplicities. Replacing these by a basis, or counting regions in the permission projection, changes the question.

The baseline competitors, deliberate failures of the occupancy witnesses, the unknown signs on unmatched starts and the test with a disabled shared parity all concern physical, nonuniform zero-error circuits. Graph choices and sampled banks are fixed before the circuit sees its word. The lower witness may choose a history after the circuit. The choice of contact graphs after considering a particular cut does not introduce an oracle or per-word randomness at a gate.

## Prior work and differences

* [Alon, Yuster and Zwick, Color-Coding](https://csaws.cs.technion.ac.il/~hadas/Seminar/Papers/Color_coding.pdf#page=4), Section 3 before Lemma 3.1, gives the familiar distinct-color probability for a fixed path. [Björklund, Husfeldt and Koivisto](https://www.cs.helsinki.fi/u/mkhkoivi/publications/sicomp-2009.pdf#page=3), Section 1.3, review the $`3^k`$ subset dynamic program. In [our sampled bank](sampling.md) roots hit unequal unknown masses. Its value is a positive minimum over partitions with an inconsistency premium, using none of the signed inclusion-exclusion speedups.
* [Cavalar, Göös, Riazanov, Sofronova and Sokolov](https://arxiv.org/pdf/2507.16105v2), Definition 1 and Sections 2–3, give the matching and odd-cut distributions, blocking and approximation method. Their discussion on page 9 includes other coloring distributions and modular constraints. I used the [preprint](https://arxiv.org/abs/2507.16105v2) for the proof details, with the [conference DOI](https://doi.org/10.1145/3798129.3800824) for discovery. The [stronger biased estimate](spread.md) includes a prescribed leader and allows an additional parity condition. It is a direct application of those methods with a second moment estimate and product sampling. The [Rao matching report](https://eccc.weizmann.ac.il/report/2026/129/) lists a sharper exponent for ordinary perfect matching. Its revision 5 PDF returned an availability error during comparison. I did not rely on its proof or infer that its exact hypotheses cover the conditioned masks. The [other spread result](https://arxiv.org/abs/2608.07611v2) includes limited independence. The trials here are fully independent. No external sharp sunflower estimate is required for (8) or (9).
* The [earlier small Hall test](https://github.com/amcnamara/research-complexity/blob/9ba1ab1ec9a78d889eece7838831b713addc4422/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md) separates permutations from one missing rectangle of prescribed size. The remaining edges can still form a single connected component. Here the disconnected coloring and its mass distribution are essential to preserving a sparse component. The [other matching transfer](https://github.com/amcnamara/research-complexity/blob/9ba1ab1ec9a78d889eece7838831b713addc4422/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/comparison.md) concerns signed lower bounds via its own host and arity hypotheses. There is no such change of host in the repeated test.
* [The earlier NOT record](../l3-dependent-switches/transfer.md#two-records-without-replaying-the-merger) supplies individual positive cuts at physical cost. [The connected path test](../l3-rare-paths/lower.md) through `28bdab4901feecae817480c60c4cc9a28142e412` used a comparable comparison with a constant report on the original ranks. Here the history is selected by a positive **rank cut**, and a single tested level can earn many rank units. It does not give that many changes on any monotone vector with an arbitrary decoder. [The supported signs test](../l3-supported-signs/residual.md) and [the quotient orientation comparison](../l3-quotient-edges/result.md) through `3bf93e55a` also separate optional reports from deciding the promised answer. The job charged here is different, namely third incidences on a single eligible failure. The projection and parity-sheet control in [the bypass](bypass.md) uses related elimination ideas to [the two local counts](../l3-mixed-excess/cut.md#two-local-counts-with-one-selector), with two separately priced searches.

The original deductions offered here concern the fixed physical embedding and its counts, variable-width approximability of this precise total, nested use of the two asymmetric comparisons for shared signs, and the restricted redesigns. No priority claim. The starting revision for source comparison was `9ba1ab1ec9a78d889eece7838831b713addc4422`. I used the lexical and semantic program search and the shared offline academic index, including title searches on matching, color coding, disjunct codes and subset partition. The latter index reports S2AG CS v2 of 2026-11-10, citations with citing year from 2020, abstracts from 2018, Crossref to arXiv of 2026-07 and arXiv changes through 2026-12-25. I sampled both directions of citation search for the two matching identifiers and the published identifiers `10.1137/070683933` and `10.1145/210332.210337`. Older references were missing in these last two offline records. I did not verify equality of all editions, chase all citations, or exhaust the literature on monotone approximation. The current web searches included bipartite matching, approximation, disjoint bicliques and spread. None of this establishes priority.

## Replay

From this ticket directory run the following finite checks with Python 3.

```sh
python3 -B pools.py
python3 -B marks.py
python3 -B taps.py
python3 -B imbalance.py
python3 -B reuse.py
python3 -B binary.py
```

| File | Checked |
|---|---|
| [pools.py](pools.py) | 1,536 component tables, 98,304 triples and 49,152 aggregate pairs, including missing and repeated roots |
| [marks.py](marks.py) | 7,056 incidence tests, 13,068 certified starts, 8,220 incomplete starts, no spurious absence or nonreachability |
| [taps.py](taps.py) | 90 choices of tapped path, endpoint sign and common translations, including double taps and adjacent single taps |
| [imbalance.py](imbalance.py) | Exact right path counts, 23,652 matching tests, 87,376 colorings, 43,688 odd and 14,208 low-minority cases, including isolated vertices |
| [reuse.py](reuse.py) | 695,480 paired assignments, 10,920 odd colorings, 5,397 with specified leader and partner, 45 moment checks and 2,080 stages of the numerical induction |
| [binary.py](binary.py) | All 273 nonempty lists at degrees one through three, including 165 exceptional lists, and 3,144 consistent terminal configurations plus 336 conflicting signed graphs |

The finite tests target the displayed scalable mechanisms. They do not enumerate an asymptotic physical host, test an input-dependent circuit for feasibility, or provide an independent review.

The Lean invocation from the repository root used Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, the checkout toolchain, trust zero and fatal warnings.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-component-pools
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for file in Pool Imbalance Reuse
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean")
done
```

[Pool.lean](Pool.lean) checks the forced occupancy gain, threshold and partial reachability steps. [Imbalance.lean](Imbalance.lean) checks the scaled component inequality, its sum and the bias bound. [Reuse.lean](Reuse.lean) checks pairing parity, both sources of the nested demand, eligibility, saturation, the numerical carry and floor estimates, and the quantifier order for inner histories and a common outer completion. The `#print axioms` commands on these 20 declarations report subsets of `propext`, `Classical.choice` and `Quot.sound`. In particular the two iteration statements use only `propext` and `Quot.sound`. The circuit implementations, routing, conditioning, coverage of the specified closures, asymptotics and transfer to signed circuits remain hand arguments.
