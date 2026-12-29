# Inputs, overlap and checks

## Scope of earlier work

Use the [comparison pin](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md) and [revised targets](https://github.com/amcnamara/research-complexity/blob/483da1b1141c73d59476211223d7516fd7637ba3/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#remaining-work-in-lift3-dec28). The proof obligation is reuse. [The decision record](decision.md) gives the claim and first gaps.

* [Regional projection review](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) and [WINDOW review](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) are used at their stated scopes. The latter covers the original four files at [the proof revision](https://github.com/amcnamara/research-complexity/blob/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md). It includes the width-seven and width-eight size bounds and their cap applications, with the additional saving on the specified subsequence. No prior verdict covers the new gate cuts or the combination of ranks here.
* [The common score report](https://github.com/amcnamara/research-complexity/blob/c0fad9df6063989ac94b757b4d8c18414b8bd0ec/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-030129-alignment.md#exact-price-for-a-decoder-on-two-scores) supplies the ordered interval criterion, the geometric estimate and a converse at different costs. Count that result once. [Order](order.md) adds the exact number of active slots with the terminal positive, and treats arbitrary sign-consistent count domains. [The earlier decoder bound](https://github.com/amcnamara/research-complexity/blob/8d4425deedf43343a0c29b6b954e6a9be75ac714/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/order.md) already uses promise-chain decrease for arbitrary monotone observations.
* [The two-law receiver](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md) and [mixed costs](https://github.com/amcnamara/research-complexity/blob/2b0c31bcc67911d01dc44a33ca699753f8fdcf50/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-023129-mixed.md) give the sampling, fusion and variable-price precedents. [The charge test](toll.md) prices the positive-side veto, then rounds both counts to a linear bank. [Convex charges](profiles.md), [the directed-link dual](dual.md) and [unequal position costs](unequal.md) describe where this version succeeds and fails.
* [Earlier signed conditional supports](https://github.com/amcnamara/research-complexity/blob/6cbfe08c3dcf101e28241dd102d534c6184c0579/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dependent-clipping/control.md) give the rotating masks, paid signs and output comparison. [The global positive obstruction](https://github.com/amcnamara/research-complexity/blob/316488dc01033a6cb3dc5b011f2754de21bc34ff/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/computed.md) still applies. [The tile construction](tiles.md) and [conditional vetoes](escape.md) use signed answers only on their own cells. The tests may bypass the rotations when only the final answer matters.
* [The original direct hard tasks](https://github.com/amcnamara/research-complexity/blob/86682b0a0c758623998ecc4f32f4378a58c4789a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants), [branched placement and one-sided filters](https://github.com/amcnamara/research-complexity/blob/316488dc01033a6cb3dc5b011f2754de21bc34ff/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/law.md) and [the two-axis veto calculation](https://github.com/amcnamara/research-complexity/blob/cccc4a98ef8371a9bebed30c497c1ae04fdd42ce/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-independent-bins/crossings.md#statement) are candidate inputs or parallels. [Pooling](https://github.com/amcnamara/research-complexity/blob/cccc4a98ef8371a9bebed30c497c1ae04fdd42ce/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-independent-bins/pooling.md) bounds the event of at least one hit and few vetoes under a limit on minimal cells of each veto. [The width bound](spread.md) instead measures actual hit settings per slot with no minimal-cell assumption, under pointwise relative activation. Its proof needs full individual soundness, which the rounded bank has.
* [Earlier height comparison](https://github.com/amcnamara/research-complexity/blob/934dd225d1e0fa548b0d57d28b1e67cc22f5c192/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-grid-order/height.md) already charges $`O(\ell)`$ missing ranks per positive-chain value for a single rank. [The later change test](https://github.com/amcnamara/research-complexity/blob/0079027df0c55f4d355b505175fe9be5f99a1d14/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-many-levels/switches.md) improves the loss under a shallow-description hypothesis. [The new weight calculation](bypasses.md) allows signed gates interleaved across the decision. [The rank extension](ranks.md) compensates several rank changes at the same time. It gives no near-total count of ranks and no lower bound beyond the inherited order for a general circuit marked just at its answer.
* [The concurrent cut test](https://github.com/amcnamara/research-complexity/blob/34a9657de892d76570b6af5fd5b4a13482c7d69d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-score-cuts/decision.md) uses communication or degree restrictions on producers. The new gate-cut inequality does not impose either restriction. It needs a common order outside the charged signals. These restrictions are different.

## External comparison

Fischer's [Lectures on Network Complexity, April 1996 revision, Theorems 4.1 and 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) give Markov's decrease theorem and the full inversion allowance with size control. Blais, Canonne, Oliveira, Servedio and Tan, [Theorem 1.1, restatement on PDF page 5](https://arxiv.org/pdf/1410.8420#page=5) and [conference record](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.APPROX-RANDOM.2015.512), give the parity decomposition of functions of bounded alternation. Amireddy, Jayasurya and Sarma, [v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17), obtain a monotone decision tree of height $k+1$ from $k$ NOTs. [Zerbib's notes, Section 7, Theorem 7.1](https://faculty.sites.iastate.edu/zerbib/files/inline-files/Topological_Methods_in_Combinatorics%20%2816%29.pdf#page=9) specialize at one interval to the classical piercing bound. For integer open-left intervals use the closed integer endpoints after moving the left endpoint one step. [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) treats positive simulation on a weight band, with size depending on width. The local fixed-degree clipping calculation is inherited from [the regional price](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost).

No new priority is claimed for decrease, parity encoding, single-slice substitution, interval piercing, elementary sampling, minimax or greedy box covering. The comparison asks what they imply under **simultaneous** gate cost, hit location and veto constraints on the given host. Earlier precedents do not themselves check the empirical sign comparisons after a fresh failure or the claimed matched widths. All new statements are candidates.

I searched the program and cumulative semantic indexes for chain decrease, disjoint veto intervals, product controllers, rank compensation, signed side signals, monotone clipping and raw bypasses. I followed the cited evidence rather than inferring novelty from search rank. Academic searches used inversion complexity, monotone decision trees, negation bounds, stabbing intervals and multiplicative weights. The offline snapshot was S2AG CS v2 dated 10 November 2026, with citing years from 2020, arXiv metadata through 25 December, July 2026 Crossref linkage and selected updates. I queried both citation directions. The Markov identifier `10.1145/320941.320945` returned eleven citations. The record `1410.8420` returned twelve citations, its proceedings DOI `10.4230/LIPIcs.APPROX-RANDOM.2015.512` no exact local match. Neither gave a local reference list. The records `2301.00136` and `10.1007/978-3-030-58150-3_23` returned one citing and 23 referenced works. For `2612.00464` and `10.48550/arXiv.2612.00464` the OpenAlex update of 26 December gave five citing records, without a local reference list. I checked the linked statements online, using the Yale exposition for Markov and the notes for piercing. The conference text was not compared line by line with the arXiv proof. Early editions, nonindexed statements and independent recent work remain gaps. Priority is open.

## Reproduction and limits

Run these commands from the repository root with Lean 4.19.0 and the sibling Mathlib checkout.

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction
for file in order toll grid price bypass ranks unequal
do
  python3 -B "$d/$file.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean || exit 1
  "$HOME/.elan/bin/lean" --version
  for file in Order Toll Grid Price Bypass Ranks Unequal
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

All 33 declarations passed with trust zero and warnings as errors. The files report `#print axioms`. In the following list “standard three” means `propext`, `Classical.choice` and `Quot.sound`.

* [Order.lean](Order.lean) checks rank growth and interval links. The first declaration uses `propext`, the two telescoping and length claims use `propext` and `Quot.sound`, and the conflict join uses the standard three.
* [Toll.lean](Toll.lean) checks the quadratic tangent, witness, margin, rounding and threshold readout. All five use the standard three.
* [Grid.lean](Grid.lean) checks double counting, two growth steps, integer multiplicity and the unique tile. The first three use the standard three, the fourth `propext` and `Quot.sound`, the last just `Quot.sound`.
* [Price.lean](Price.lean) checks directed payment, fresh hits, dual telescoping and two order comparisons. The first four use the standard three, the last two `propext` and `Quot.sound`.
* [Bypass.lean](Bypass.lean) checks compensation, forced ties, digit order, grid variation, packing and ancestor costs. The tie and digit claims use `propext` and `Quot.sound`. The other four use the standard three.
* [Ranks.lean](Ranks.lean) checks legal integer shifts, simultaneous correction in one coordinate, consecutive rises and the pruning inequality after clearing denominators. The correction uses `propext` and `Quot.sound`. The rest use the standard three.
* [Unequal.lean](Unequal.lean) checks uniqueness of a win, the shadow price and the dual sum. The first uses `propext` and `Quot.sound`, the others the standard three.

The finite checks gave the following counts.

| Check | Evidence |
|---|---|
| [order.py](order.py) | 59,808 labelled domains, 12,993 interval-compatible, 239,232 bank comparisons |
| [toll.py](toll.py) | 7,740 tangents, 395,997 rounded count pairs, 1,600 thinnings |
| [grid.py](grid.py) | 3,788 guard comparisons, 26 shared tests, 129,978 weighted cells, 4,788 endpoints, 73,728 slot comparisons |
| [price.py](price.py) | Four sets of 6,561 pairs of bit lists with 781 link-compatible in each, 32,076 labelled suffix profiles, 114,696 conflicts, 12,444 cells |
| [bypass.py](bypass.py) | 3,861 corner checks, 276,500 adjusted prefixes, 225,075 comparable links on 1,400 cuts, 57,068 group selections |
| [ranks.py](ranks.py) | 4,096 local profiles, 24,576 additions, 12 increment vectors, 16,384 compensated links |
| [unequal.py](unequal.py) | 192 feasible price lists, 132 infeasible, 17,010 trial checks |

The arithmetic examples test named mechanisms at finite scales. The random small DAGs in `bypass.py` use a fixed seed. Its later-gate example shows why a group word can hide a decrease at an earlier mark. The three-vertex patterns in `ranks.py` include overlapping groups and a repeated partition, and check only local increments. Neither these computations nor the Lean declarations verify the asymptotic graph placement, external lower premises, all probability or minimax arguments, all DAG transformations, total gate bounds or unrestricted coverage. No new independent review was performed.
