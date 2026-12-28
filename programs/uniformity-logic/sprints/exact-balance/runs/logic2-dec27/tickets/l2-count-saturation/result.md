# The cost of fourth-layer saturation

COUNT · [realization](../../../../../../OBLIGATIONS.md) · candidate proofs · independent review pending

On a labelled simple undirected graph of maximum degree three, a mark $r$ wins when some vertex at distance four has all its neighbours at distance three from $r$. This is [the reverse incidence vote](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md#sentences) $`\phi_{8s}`$. All marks use the same graph. The input is $1^n$. The target $`P_n(z)=\sum_G z^{b(G)}`$ counts each labelled graph once by its number $b$ of winning marks, regardless of the number of witnesses.

**The unrestricted polynomial bit-time count remains open, including just its middle.** We can sum all corrections from the two obstructing torus families, even with simultaneous exits into an arbitrary exterior as specified below. A cap on other corrections per component can change the labelled middle after the entire signed summation. The results locate a missing operation in a particular calculation. They give no time lower bound for the problem.

**Existence for this single vote is easy.** It holds exactly at even $`n\ge6`$. Reject zero by convention, odd orders by parity and orders two and four by distance. The [balanced pieces](growth.md#a-family-meeting-the-exponent) of orders six and eight give every even size starting at twelve by summing threes and fours after halving. At ten the [direct count](routes.md#finite-checks) gives 639,938,880. This observation has no completeness premise. For counting use $`P_0=1`$.

## Which sums are priced

| Calculation | Deterministic polynomial bit-time guarantee on unary order |
|---|---|
| [Exposed selections (5)](exposed.md) | All terms where the edges incident with the closed three-neighbourhood of the selected roots have any fixed treewidth bound. The completion is arbitrary, using exact residual degrees. This row uses the external bounded-width theorem. |
| [Routes (8)–(9)](routes.md) | On **all graphs**, the joint distribution of leaf wins, common-first-step wins and a stronger count $`b_*`$. Every remaining win uses an eight-cycle with at least six cubic vertices. The true distribution follows on the indicated bounded-flag subclass, or where each cubic vertex has at most one cubic neighbour. |
| [Flat cores (13)–(16)](cuts.md) | Simultaneously include every eligible subdivided hexagonal torus, including the leaf variant. Each used midpoint exit starts with five degree-two vertices. There can be arbitrarily many such cores in a component. The [lattice and label count](flat.md) removes coincidences between descriptions. |
| [Cubic components (17)](hex.md) | Also score every cubic component of girth six with exactly one six-cycle through each two-edge path. Denote the resulting count by $`b^+`$. |
| [Fixed corrections](routes.md#an-exact-residual-sum) | For any fixed $K$ compute the true binomial moments through $K$ of $`b-b^+`$ jointly with $`b^+`$, including on connected graphs. This gives the signed calculation retaining at most $K$ corrections in each component, with no cap on their total. |

For the last row the exact connected polynomial required at size $s$ is

```math
 \sum_{j=0}^{s}(z-1)^j
 \sum_{G\ {\rm connected\ on}\ [s]} z^{b^+(G)}
               \binom{b(G)-b^+(G)}{j}.
```

Choosing the component of label one then gives the full polynomial by (9). A fixed $j$ takes a fixed set of unique colours and a factorial divisor. The first unpriced operation is summing the indicated moments through **growing** $j$ within a single connected component with a polynomial bit bound. Neither ordinary anchor removal nor the later assembly incurs that cost. A possible next test is to replace the growing set of names by a count of the connected unions of the remaining eight-cycles, with an exact label divisor and an arbitrary exterior. It must handle the multiple witnesses in [(19)](hex.md#a-periodic-family-missed-at-every-site). A bounded replacement preserving just vote totals gives no such divisor.

## What survives summation

1. [Growth (1)–(4)](growth.md) gives $`\log [z^{n/2}]P_n=(23/16)n\log n+O(n)`$ at even orders. The same leading term holds even for leaf wins alone. On the other hand bounding the exposed width by $`n^{1/16}`$ leaves an absolute middle sum of at most $`\exp(O(n))n^{683n/480}`$, strictly below the true exponent $690/480$. This excludes cancellation of that entire deletion for all large even orders. It even loses terms requiring no long witness comparison.
2. On [LOCAL's forced faces](https://github.com/amcnamara/research-complexity/blob/f75c2c3a8fa349076196086b83e5fc8fa6cc3f2e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/torus.md), selecting a designated root on every face gives a nonzero labelled middle [(14)](flat.md#an-exact-deletion-in-the-selection-sum) on the plain torus exposure at square even periods. The remaining selections cancel it on those hosts. [Attaching paths](cuts.md#a-balanced-connected-test) gives balanced connected examples still requiring all faces. The simultaneous repair cuts out a subset of cores, ignores temporary leaves as witnesses and pays for their prescribed labels.
3. For $`n=4p`$ with $`p>64`$ prime, the true middle is $`3p\bmod p^2`$. Twice the capped middle equals the same residue for **any** cap below $2p$ on the corrections to $`b_*`$, even with the flat repair. This is [(11)](prime.md), over the entire labelled class. The cubic repair (17) restores that residue.
4. After **both** repairs every fixed cap still fails on the full distribution. For $`N=6h`$ with $`h\ge17`$, fixing $`K=N-1`$ gives a discrepancy in the middle at $N$ and at every $`N+4p`$ for sufficiently large primes $p$, by [(18)–(20)](hex.md#a-periodic-family-missed-at-every-site). All omitted terms at $N$ have the same sign there. This also works at $`K=29,35,39`$ using smaller examples. At cap zero the discrepancy at ten propagates in the same way. We have no such conclusion for every other cap after (17).

At order ten the complete middle, the stronger route middle and the exposed-width-two middle are respectively 639,938,880, 637,217,280 and 492,065,280. At six an incorrect weight of one per witnessing endpoint gives 720 in place of 360. The selection recurrence has no witness factors.

## Premises, comparisons and scope

The [covering count](https://github.com/amcnamara/research-complexity/blob/f3300d96e6d1aad23bef5bf7b887fe5313cc9546/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-cover/plain.md) uses a fourth-layer point adjacent to the whole third layer. Reversing the inclusion allows even a leaf to certify success amidst 24 outgoing edges. Its bounded cut is unavailable. The [rank-four count review](https://github.com/amcnamara/research-complexity/blob/965b5ab808a950a2e41e46c9bb0dd0bb9569f0d1/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-contacts/review.md) supports the earlier labelled contraction and five-step calculation used in [the route argument](routes.md#counting-the-presentations). The new route reductions, cuts and global discrepancies still require review.

[Kuželka, v3, Theorem 4](https://arxiv.org/pdf/2007.05619v3#page=17) ([journal](https://doi.org/10.1613/jair.1.12320)) allows the original vote checked at any **fixed** list of named marks, as in [the prior comparison](https://github.com/amcnamara/research-complexity/blob/1a840ae281f16669a93fc90a1e8ea507fc4decb6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-count/scope.md). The new mixed moments also weight a distribution across all other marks on the same graph. [Zou et al., v1, Theorem 2.2](https://arxiv.org/pdf/2612.00871v1#page=6) is used as a preprint premise only for pricing bounded-width exposures. The direct residues and growth bounds do not need it. [Collet et al., Proposition 2](https://arxiv.org/pdf/1807.05772v1#page=9) gives the selection shift for marked occurrences. Here the unit being selected is a successful root. The individual notes compare the cycle compression, orbit method, lattice enumeration and hexagonal tilings to their primary sources at the relevant steps.

Priority is open. Searches included the shared program and history indexes, semantic matches, the academic graph and primary papers on marked subgraphs, two-variable counting, sparse graphs with short cycles, bounded width, cubic bicirculants, modular graph sums and hexagonal maps. The local coverage includes the November 10, 2026 S2AG CS snapshot with citation sources from 2020 onward, arXiv batch 316 with metadata through December 25, and July Crossref links. Preprint and journal searches and citation tracing are incomplete. Some identifiers lacked reference rows, CS coverage omits much of enumerative combinatorics, and local vector and history coverage vary. No novelty or external review claim follows.

## Replay and verification boundary

Run at the checkout root with the repository's pinned Lean toolchain.

```sh
set -e
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-saturation
for f in scores growth exposed routes prime flat hex
do
  python3 -B "$d/$f.py"
done
for f in Charges Slopes
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin) < "$d/$f.lean"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The Python checks use [the pinned enumeration](https://github.com/amcnamara/research-complexity/blob/6dd47c3bc254381194bdb59dbec3e65746489e21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-six/coefficients.py) and earlier sources guarded by digests. They compare all labelled coefficients through ten by class weights, all 69,192 exposure rows including overlaps, projected route tests, reconstructions, translations at seven primes, torus automorphisms, dummy exclusions and the periodic families. These are finite tests. The general polynomial algorithms are hand constructions, including the use of the earlier signed calculation. [Charges.lean](Charges.lean) checks the arithmetic and layer inequalities under the graph premises with `propext` and `Quot.sound`. [Slopes.lean](Slopes.lean) checks the normalized integer graph table with `propext`. Neither formalizes the full graph proofs.
