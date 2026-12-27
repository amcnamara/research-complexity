# Adverse checks, exposure and verification coverage

## Prior exposure and test

Returning reviewer. Before the freeze I knew the earlier K3, subset, weighted, graph and bounded-rank hypergraph comparisons. Those exposed private rows, affine embedding, transfer, prefix estimates, cores, protected points, sampling and answer coloring. Earlier search hits may also have been visible. The specific revision and evidence for this assignment followed the freeze. The handback preserves the exact test and exposure record.

I tried to destroy the common comparison with severe weight hierarchies, a shared heavy core, disjoint pairs, tiny higher terms, deletion of later labels and a quota with no slack. I also varied the witness with the background and used readers with disjoint omissions and a control covering nearly all winners. The split proof in [Maximum.lean](Maximum.lean) is independent of the pinned greedy argument. The broader strategy was familiar.

## Reproduction and formal boundary

From the repository root run

```sh
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-monomials/replay.py
```

[replay.py](replay.py) uses `git show` and verifies SHA-256 for all seven files at `cbd4ec67a8a76535e53845d64e0587b5f46802d1`. It imports earlier [Colors](https://github.com/amcnamara/research-complexity/blob/66e5a839b37631e1df797e034d21fffae1f71cb0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/Colors.lean), [Terminal](https://github.com/amcnamara/research-complexity/blob/ceff3e9797550b5f92041b549f4bcc5592a10ce5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-induced/Terminal.lean) and [Collision](https://github.com/amcnamara/research-complexity/blob/7215176e9892a7a7da029d127b2b3e2783b85d79/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-hypergraphs/Collision.lean) at their recorded revisions. It compiles into a temporary directory with Lean 4.19.0, `--trust=0 -t0 -DwarningAsError=true` and the sibling mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The 40 `#print axioms` reports used only subsets of `propext`, `Classical.choice` and `Quot.sound`.

* The 20 new reports cover the existence proof for the split over real coefficients, monotonicity and both term allocations with strict degree decrease in [Allocation.lean](Allocation.lean), and protection, tie selection, the three comparison branches and the depth bound in [Quota.lean](Quota.lean).
* The other 20 cover finite parts of the pinned [Cap](https://github.com/amcnamara/research-complexity/blob/cbd4ec67a8a76535e53845d64e0587b5f46802d1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/Cap.lean), [Levels](https://github.com/amcnamara/research-complexity/blob/cbd4ec67a8a76535e53845d64e0587b5f46802d1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/Levels.lean) and [Common](https://github.com/amcnamara/research-complexity/blob/cbd4ec67a8a76535e53845d64e0587b5f46802d1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-quadratic/Common.lean) and the three earlier imports. In particular `ScoreTree.compare` assumes trace and deletion conditions, appropriate private holes, zero controls, winning and losing words, and adequate color coverage. The collision counts and terminal estimate are supporting lemmas.
* The assembly of arbitrary trees and chains into these hypotheses, incidence and probability bounds, asymptotic limits and use of the earlier seed results are mathematical checks by hand. No end-to-end formal certification is claimed.

## Exact finite controls

[stress.py](stress.py) uses integers and rational arithmetic. These are small tests of the argument, outside the eventual parameter guarantee.

**Local failures.** With a weight-one triple served before three weight-four singletons, the greedy totals at multipliers $`0,1/5,1`$ are $`0,13/5,1`$. The endpoint cover remains valid at scale two despite an earlier crossing. A residual pair of weight 11 and its two singleton weights 4 and 2 give total 17. Assigning to both endpoints incorrectly gives 28.

For $`H=2^{256}`$ take $`H x_0 x_1+H^{-1}x_2`$ at initial scale three, with the first endpoint owning the pair. The root labels are $`\{0,2\}`$, the whole tree has $`Z=\{0,1,2\}`$, and the bounded portions vanish. Delete position 1 from $`E=\{0,1\}`$ over an empty background. The score falls from $H$ to zero. A collision check confined to the root misses this failure.

**Quota sweep.** I tested all pairs of six-bit witness and background words on six families (linear, hub, matching, nested through degree four, ties and dense), with zero coefficients and positive weights from $`H^{-2}`$ to $`H^2`$. The miniature tests use $`\rho=1/2`$, initial scales $`D=2,3,4`$ and a fixed grid from 1 to 4. Quotas include positive attained scores and levels and shifts by $`H^{-3}`$. For each genuine deletion the test uses the smallest allowed new word. It explicitly filters the required upper and lower events, so these counts test implications only.

| Applicable rule | Successful checks |
| --- | ---: |
| Hit an earlier root label | 794 |
| Activate a chain | 2,848 |
| Of these, equality at the selected level | 496 |
| Other local cases | 49,720 |
| Reserved rule, separately counted | 16,360 |

There were 594 drops when the earlier hit was omitted and 101,624 when ignoring the second witness hit in $Z$. These count relaxed cases in the loop, with possible overlap across quotas and rules.

**Adaptive witness.** At $`m=11,k=6,c=3`$ enumerate 539 distinct qualifying supports. Start with $`Y=\{0,1,4,9\}`$ from $`(i-3)^2`$. For each background missing some of $Y$, choose a support $`W\subseteq R\cup Y`$ meeting the complement of $R$ to maximize $`|W\setminus R|(|W|-1)`$. This is exactly the number of affine maps placing the pair $`\{0,1\}`$ inside $`W'`$ with $`1\notin R'`$. One preimage must be outside $R$, and the other can be any different witness point. For every map the empty set stayed empty and the transformation permuted the cube.

For a uniform independent singleton list, the damaging pair and listed point 1 occur 12,288 times for fixed $Y$ versus 18,558 for adaptive $W$, on the common denominator 2,478,080 (backgrounds containing $Y$ contribute zero). Instead listing the image of one preselected $`y\in W\setminus R`$ has the same uniform marginal on each nontrivial background but raises the numerator to 96,690. This explains why the list hit in (25) must be independent of the map experiment.

**One common loser.** At $`m=17,k=6,c=2`$ the 136 distinct nonconstant affine images supply the winning terms. Use their positive disjunction omitting the term on positions 0 through 5 as $g$. Verify $`g\le h`$ on the entire cube. With $`j=0,1,2`$ omit the raw pair $`A_j=\{2j,2j+1\}`$ from the 15 individual bits and append a single mixed threshold with score

```math
C(x_6+[A_j\subseteq X])+x_0x_1+C^{-1}x_5,\qquad C=2^{1024}.
```

Accept when the seed on the visible subset accepts, or when the threshold passes and all visible positions among 0 through 4 are set. Each reader uses 16 bits. All 140 winners escaping the control receive three true answers. Among 69,582 losers the counts are

| Quota | Reader 0 | Reader 1 | Reader 2 | All three |
| --- | ---: | ---: | ---: | ---: |
| $`C+1`$ | 333 | 1,873 | 517 | 111 |
| $`C+1+C^{-1}`$ | 111 | 658 | 154 | 0 |

A small positive change leaves all individual comparisons possible but destroys the common pair in this example. This tests the common-witness requirement and the importance of length quantifiers. It supplies no infinite sequence at the prescribed seed parameters.

## Prior work and priority

The [Kardeş seed, v1 section 3](https://arxiv.org/pdf/2612.00464v1#page=6) and [Cavalar, Kumar and Rossman, v2 Definition 2.2](https://arxiv.org/pdf/2012.03883v2#page=6) concern the polynomial image construction and its test distribution. The comparison uses a fixed union of images plus background and charges only the positive control. The [published incidence paper](https://doi.org/10.1112/blms.12077) supplies a geometric input, applied in the [estimates](estimates.md) using [v4 Theorem 4](https://arxiv.org/pdf/1609.06284v4#page=3).

[Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) constructs monotone circuits for weighted linear thresholds. Treating monomials as inputs can implement a slot, but leaves arbitrary increasing readouts uncharged here. [Göös, Hirvonen and Suomela, section 1.2](https://jukkasuomela.fi/doc/mep-lb.pdf#page=3) describe saturation in maximal graph fractional matchings. Here the load bound depends on the retained mass itself, and arbitrary capped terms can share many vertices. [Gavinsky et al., Theorem 1.1](https://arxiv.org/pdf/1205.1478v1#page=2) bounds tails for sums of indicators with bounded read multiplicity. The weighted change bound in this review permits arbitrarily many tiny terms at a coordinate.

The scoped and public searches included threshold circuits, read multiplicity, fractional matching and incidence estimates. The local academic coverage included S2AG CS through November 10, 2026 with limits on abstracts before 2018 and citing records before 2020, July 2026 Crossref links and December 25 arXiv updates. The Kardeş record was checked against December 26 OpenAlex data. Local citation coverage was sparse, including only two mined Crossref links for the incidence search and missing CS matches. A local search miss cannot establish novelty. Priority remains open.
