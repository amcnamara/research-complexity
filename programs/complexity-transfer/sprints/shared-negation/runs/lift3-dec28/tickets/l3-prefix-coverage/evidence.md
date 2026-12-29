# Scope, comparison and replay

The [result](result.md) is structural work on one positive decision and the coverage conditions of a particular architecture. The initial concern was loss of a small decisive component amid competitors and collisions. The resulting adverse tests distinguish true component deletion, a missing source for a particular update, and terminal merging of incompatible witnesses. Neither repetition of one bad trial nor a claim about an individual failed projection would disprove the deterministic upper. The statements about conditioning the banks give separate quantifiers. No discovery of the constants of a circuit at run time, sampling during evaluation or access to a genuine witness is used.

## Source comparison

The starting revision was `2f8db9eec687469a41ba9919b12018f456ce57a1`. The main construction under test is [WINDOW's supplier](https://github.com/amcnamara/research-complexity/blob/bef9da7ab8d39e91a80e31a690f671b8fd67a8e5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/supplier.md) at the stated pin, using [the one-target reduction](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md). The earlier [component controls](https://github.com/amcnamara/research-complexity/blob/a72bd885742e10158e39bded149d72661afc0115/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-component-pools/result.md) concern recovering physical reports on the original graph. Here the competing components appear in an actual matrix contraction. The [Lift2 boundary construction](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/boundary.md) required grouping with controlled interaction. The enabled-prefix estimates here require no such grouping.

**Overlap.** The [WINDOW result](https://github.com/amcnamara/research-complexity/blob/004ef366bd9a06a25aa1ad730b2cf5b6e12b3809/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/result.md) already reaches the same asymptotic NOT endpoint with a sufficiently small constant in the width. The [MERGE result](https://github.com/amcnamara/research-complexity/blob/cb93c1fc03eb26e267d7410b0ead264c0819664a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-nullity-guards/decision.md) also gives the full-width leading exponents using two grids, a marked dual, simultaneous lists of right sides and temporary labels. The construction in [width](width.md) uses its earlier published affine addition at `e2488cde874f5f95b55186d63201a9a51e646cd2` and the published residue arguments of WINDOW and PRIOR. It uses one slack-dependent anchored guarantee, a rank guard, common initial label bits and intersection over old maps. I saw the completed MERGE result after deriving the price here. The endpoint and leading exponents are shared conclusions. The specific adverse banks, joint-list arity failure, projection-loss test across deterministic orders and their scope are the main distinctions of this work. No independent verdict or external priority claim.

**External comparisons.**

* [Wegener, On the complexity of slice functions](https://www.sciencedirect.com/science/article/pii/0304397585902099), Section 2, especially [Definition 2.1](https://www.mobt3ath.com/uplode/book/book-95108.pdf#page=2), treats a single nontrivial weight. Here a high negative still has to reject while all the usual low-weight substitute zero flags can be set. [Kardeş, Theorem 1.3](https://arxiv.org/pdf/2612.00464v1#page=3) allows any fixed constant saving for general monotone families in polynomial circuit size. The growing saving here uses the special span decision and a single degree. It does not supply the same saving for all monotone families.
* [Carter and Wegman, Proposition 9, page 151](https://www.cs.princeton.edu/courses/archive/fall09/cos521/Handouts/universalclasses.pdf#page=9) gives the binary linear family for pairwise collision bounds. The common head in this trial is exposed first and the independent tails act on each remaining kernel. [Fulman and Goldstein, equation (1)](https://arxiv.org/pdf/1211.0504v4#page=1) records the rank distribution of one uniform rectangle. The projection-loss calculation here needs successive leading squares and a target that all lists miss. Its second part allows entirely deterministic arrays and uses random **positions** with a common total. The proofs in this ticket use direct counting.
* The arbitrary-tuple count after [the common-list failure](lists.md#why-every-route-loses) is an instance of the [Bose–Burton blocking theorem](https://www.sciencedirect.com/science/article/pii/S0021980066800078) over the binary field, on the normals in the dual. The short quotient proof is included. The obstruction specific to this supplier is that one of the two penultimate names is missing **at every list**, even with all proper smaller tuples covered. [Pitassi and Robere, Theorem 2.2](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf#page=4) describes span program size through an algebraic tiling parameter. Here the matrix is given nonuniformly and the paid device is a binary monotone Boolean circuit deciding membership on a restricted set of masks. A span program size estimate by itself does not pay for that circuit.

The search included lexical and semantic program records, the older local history index, and academic title searches on monotone span programs and universal classes of hash functions. The local history index reported staleness. I checked the cited program arguments by path and revision. The academic snapshot reported S2AG CS v2 of 2026-11-10, citing years from 2020, abstracts from 2018, Crossref to arXiv of 2026-07, arXiv changes through 2026-12-25 and partial later updates. I sampled references and citations for arXiv `2612.00464` and its DataCite identifier, `1211.0504` and `10.1214/13-AOP889`, and publication identifiers for the two slice papers, Carter–Wegman, Bose–Burton and the STOC 2018 paper. These were partial. Several older records gave no indexed references, and the Bose–Burton lookup found no S2AG identifier. The later OpenAlex hit `10.5281/zenodo.25224352` was a discovery lead with no useful offline adjacency. I did not establish an edition match or use its claims. Web checks covered slices, limited negations, span programs, finite geometry and rectangle rank. External comparisons concern the stated versions and locators. No exhaustive priority inference follows.

## Replay

Run from the repository root.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prefix-coverage
for file in extreme lists width loss transfer
do
  python3 -B "$d/$file.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for file in Coverage Defect
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

| Source | Checked scope |
|---|---|
| [extreme.py](extreme.py) | First saturated order and 41 more choices of size and width, 12,058 live count states with 52 exceptional pairs across toy sizes, 21,844 dual pairs, 26,162 pairs of vote patterns |
| [lists.py](lists.py) | 2,035 destinations, 698,026 ordered transitions, 504 possible coefficient sums in small examples with repeated names, 36,552 small common sets, 2,089 projection counts and 5,099 numerical scales |
| [width.py](width.py) | 14,336 routing cases with 28,672 colliding sources and 18,944 routes producing extra flags, 33,821,642 possibly passing guesses, 2,123,026 blocked guesses, 29,521 exact fits, 25,834 surplus cases, 10,795 alternative pairs, 65,553 small labelings and 8,925 vote bounds |
| [loss.py](loss.py) | 4,702 predictions of tails, 20,440 plane populations, 8,357 projection bounds, 125 exact subspace counts and 186 endpoints of logarithmic ranges |
| [transfer.py](transfer.py) | 2,778 selector words, 1,523,930 guesses including 28,689 indeterminate and 288,001 blocked out of range, 124 padded sizes and 5,120 dual guard cases |

The tests used Python 3.14.0. The first-order matrix and large fixed banks are mathematically specified by counting and choice. The scripts test local finite structures and numerical conditions, without enumerating those large objects. These controls do not develop a solver.

[Coverage.lean](Coverage.lean) checks 13 lemmas including prescribed preimages with repetition, the split-label implication, the quantifier order of the map votes, missing names, mixed blocks, the exceptional anchor, the single surplus estimate and guard arithmetic. [Defect.lean](Defect.lean) checks eight further counting, persistence, dimension, exponent and voting lemmas. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero and fatal warnings reports only subsets of `propext`, `Classical.choice` and `Quot.sound` via `#print axioms`. The matrix constructions, probability arguments, circuit induction and physical price, fixed-host implication and asymptotics remain hand arguments.
