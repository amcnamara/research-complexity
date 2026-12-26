# Evidence for the Boolean coverage test

**Candidate, no independent verdict.** The claim concerns structural nonuniform circuit size. [Result and missing implication](result.md) · [Boolean criterion](cover.md) · [Sharp order for the partition](slack.md).

## Closest comparisons

* [TABLE at 09cc567bc, (19)–(22)](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/fiber.md) specifies the fixed outside and greedy use of arbitrary remaining subfamilies. [The correction to (20)–(21)](reserve.md#correction-to-the-earlier-reserve-estimate) replaces the oversized reserve sample by $g$ marks and a positive weight guard. It supersedes that step for the full exponent range. I use [the same positive decoder](https://github.com/amcnamara/research-complexity/blob/09cc567bc1357a7ca59983b40f09c85052048c43/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/decoder.md) for optional count access, with its stated overhead. The arguments on raw matching bits work independently of that decoder.
* [The supervisor at dba267d51, (1)–(3)](https://github.com/amcnamara/research-complexity/blob/dba267d51c68418f8320fc62b7e5bc662e732fc4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/high_group.md) supplied the high-group projection. [The present product comparison](product.md#comparison-to-the-supervisor-product) uses a guard on the clipped weight, shortens the marked sample and restricts losses to erased groups. [The later alignment at 509cf9b04](https://github.com/amcnamara/research-complexity/blob/509cf9b04df36de287eb736d5304d68072f01f50/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-162218-alignment.md) sharpens success versus list length under a distinct-group filler experiment. See [the selection order](cover.md#which-choices-precede-additions). No review of either candidate is claimed.
* [ROOT at 8606f12bf, block counts](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md) and [its two passes over sparse groups](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/near.md) give the basic positive operations. [Equations (14)–(16)](blocks.md) hash all **increments** of total at most $g$ and charge the resulting family of erased block sets, allowing exponentially many blocks in $`\sqrt{\log r}`$. [TABLE at 9d3a41d80](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/count.md#a-fixed-circuit-for-approximate-sizes) supplies the polynomial ordinary cost for the relevance flags in (19)–(20). This uses the eventual size premise at larger native orders.
* [Earlier TABLE at d3730bf6a](https://github.com/amcnamara/research-complexity/blob/d3730bf6a415df00c3e6689e42ae7d09d620f6c4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-diffuse/result.md) prices requested negatives against a law common to graphs. [The earlier residual-block argument, Theorem 1](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/sensitive-blocks-after-adaptive-oracle-certificates.md) counts disjoint disagreements at a completion. Here the weights vary with the low word and the set already challenged. They certify all **output failure** extensions after averaging over the guarded copies. The weights themselves are never needed as gates.

## External statements and the difference in scope

* [Jukna and Lingas, STACS 2019, Definition 1.2 and Lemma 3.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=7), and [JCSS 2022](https://doi.org/10.1016/j.jcss.2022.05.003), use terms of the formal DNF representing the prime implicants. I use the conference locators. A bound on every nonzero term appears as a sufficient restriction on page 4. The [ECCC report](https://eccc.weizmann.ac.il/report/2018/154/) was not available for full version comparison. Here one may start with upper rejection and an inverse-polynomial event on prescribed low weights. Testing the Boolean function (40) allows every proof on a lift to be expensive.
* [Kardeş, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464#page=10) give the fixed-width comparison. For the endpoint test see [`exists_sparseBand` in SparseWindow at 377e003c2](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L629-L636). The distance and width there obey $`(\min(a+d,n-a)+1)^d\le n`$ in that source's notation. [The shared colour recursion](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L763-L810) is credited to [Artsemyeu, Hexagon 2612.06086v1, Theorem 1.6(ii) and Section 5](https://hexagonmath.org/pdf/2612.06086#page=4) following [ROOT's source comparison](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/result.md). I inspected the public formal source. Neither the Hexagon page nor the PDF was retrievable in this pass and I did not rebuild the external formal project. [The argument here](blocks.md#why-logarithmically-many-errors-suffice-locally) includes the parameter handling and exact cutoffs. Its mixed-centre extension first separates the errors across blocks.
* [Ben-David, Hatami and Tal, ITCS 2017, Section 2.4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol067-itcs2017/LIPIcs.ITCS.2017.28/LIPIcs.ITCS.2017.28.pdf#page=5) give the fractional certificate and packing formulations. [Bounded search trees, Section 1.3, Theorem 1.14 and Lemma 1.17](https://www.lics.rwth-aachen.de/global/show_document.asp?id=aaaaaaaaabcnqma#page=15) illustrate the classical integer branching count. In (41) the weights are fractional and allowed to depend on the prefix. The tree is an estimate of path mass supporting an erasure under a common random partition.
* [Hendrey, Illingworth, Kamčev and Tan, Theorem 1.3](https://arxiv.org/pdf/2406.13402#page=3) and [Corollary 4.3](https://arxiv.org/pdf/2406.13402#page=12) are the closest strong-colouring comparison I found. They imply finiteness for fixed parameters here. [Equations (51)–(54)](slack.md#relation-to-strong-colouring) use stronger fractional hypotheses to match the order of allowable challenge size for $`\log B=O(g)`$ as $g$ grows. The bound (52) also controls the probability of failure for each word. The greedy distance estimate in (54) is classical.

## Search limits

I used the shared program and historical index and checked cited arguments at their revisions. Some local search results were flagged stale or lexical. I also searched the academic graph and public sources for proof ambiguity, negation width, sparse bands, fractional certificates, block sensitivity, bounded branching, sunflowers and strong hypergraph colouring. The academic graph reported S2AG CS v2 dated 2026-11-10, CS citing years from 2020 and abstracts from 2018, arXiv metadata through 2026-12-25, Crossref to arXiv through 2026-07 and selected updates.

I checked both citation directions on the STACS and JCSS DOIs, arXiv `1605.07084` and its ITCS DOI, and arXiv `2612.00464` and `2406.13402` including DOI forms. The ITCS DOI did not resolve there, while the preprint had citing records. The two latter preprints lacked S2AG neighbourhoods and the two width publications had separate, incomplete records. I found no separate journal identifier for the strong-colouring paper in this search. The external comparisons concern the cited versions. Priority is open.

## Replay

Use Lean 4.19.0 and set `math_project` to the absolute root of a previously compiled project using the pinned Mathlib below. The shared dependency [had lost compiled imports earlier](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/evidence.md#replay). In this ticket the pin and compiled imports were present for the final replay. No temporary loss of verification occurred here. I used direct Lean with no Lake invocation, restoration or dependency update.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial
root="$math_project/.lake/packages"
lib="$root/mathlib"
want=c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in Force Hits Relevant Load Tree Cover Slack
do
  for i in $(sed -n 's/^import Mathlib\.//p' "$d/$f.lean" | tr . /)
  do
    test -f "$lib/.lake/build/lib/lean/Mathlib/$i.olean"
  done
done
(
  export LEAN_PATH=$(printf '%s:' "$root"/*/.lake/build/lib/lean)
  cd lean
  "$HOME/.elan/bin/lean" --version
  for f in Force Hits Relevant Load Tree Cover Slack
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
test "$(git -C "$lib" rev-parse HEAD)" = "$want"
for f in reserve hits blocks product pairs challenge cover slack
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal coverage

All seven Lean files passed the direct replay. Seventeen of the eighteen `#print axioms` results used exactly `propext`, `Classical.choice` and `Quot.sound`. The theorem `signs` used just `propext` and `Quot.sound`.

| File | Verified statements | Main remaining inputs |
|---|---|---|
| [Force.lean](Force.lean) | `trim` and `force` check removal and exact completion in (4). | Circuit proof semantics, physical placement and the slack estimates. |
| [Hits.lean](Hits.lean) | `markLoss`, `listBound` and `remaining` count hits and available pool positions. | Matching law, hidden-edge independence, conditional means and prefix circuits. |
| [Relevant.lean](Relevant.lean) | `unionIdentity`, `preserve` and `signs` check the union of conflicts, witness retention and stable sign flags. | Choice of hash, positive implementation, random partitions and ordinary projection. |
| [Load.lean](Load.lean) | `block`, `enough` and `localSum` check the block estimate and extraction of retained words. | Random positions, product law, clipping and amplification. |
| [Tree.lean](Tree.lean) | `total` and `inside` bound all path weight and the weight inside a bad set. `retained` bounds a fresh product. | Fresh indices along every path, partition probability and gate conversion. |
| [Cover.lean](Cover.lean) | `cover` and `cost` check the finite weighted loss and total cost inequalities of (46)–(47). | Choice of response, normalization and the bridge from selected proofs to the entire Boolean output. |
| [Slack.lean](Slack.lean) | `separated` and `collapse` check uniqueness of a deficient row set and the colour count with a monochromatic tail. | Existence and size of separated words, the pigeonhole step and implementation by the entry. |

All asymptotic, probability, family and gate-size arguments remain hand proofs except for the individual inequalities indicated above.

## Finite controls

* [reserve.py](reserve.py) tested 58 small-exponent failures of the old reserve bound and 58 larger-exponent controls, 174 mark fibres, 8,076 projected counts, 47,530 trimming budgets, 19,587 uneven upper vectors and 11,200 weight-guard exclusions.
* [hits.py](hits.py) checked 88,792 matching fibres, 7,279 mark cases, 7,158 group histories and 32,640 prefix tests. The controls include 49 cases testing partial restoration separately.
* [blocks.py](blocks.py) checked 56,320 sparse cutoff cases, 274,497 profiles including 91,221 nonunique cases and 16,384 relevance cases.
* [product.py](product.py) checked 4,536 products, 360 cases rescued by stable signs, 36,603 partitions, 114,524 worst erasures, 756 unguarded overflows and 459 guarded completions.
* [pairs.py](pairs.py) checked 224,816 partitions, 6,028 balanced cases, 99 exponential moment bounds, 54,120 tail bounds and 12 opposite partners.
* [challenge.py](challenge.py) checked 2,106 tree cases including 996 bad ones, 13,870 batch cases, 340 avoidable sets, 23 hits and 15,706 collisions.
* [cover.py](cover.py) found a strict Boolean advantage over the best proof chosen before marking in 62 of 64 erasure patterns. It checked 1,408 extensions including 12 below half mass, 324 mode challenges, 279 address guesses, 2,040 threshold decisions and 8,334 cover inequalities. These are finite abstract proofs and marks.
* [slack.py](slack.py) checked 360 probability bounds, 12,010 short challenges including 2,494 exceptions and 264,323 tail assignments including 2,011 with more than $g$ colours. Larger cases use fixed-seed samples. There is no extrapolation from these samples to the asymptotic conclusion.
