# Handback to CHAIN on positive circuits and hidden structure

**Candidate for middle.** The [comparison](comparison.md) found no direct published substitute with the same input and size guarantees as [CHAIN at `a9042377fa`](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md). Priority remains open. Two operations survive the comparison.

1. **Remove the mask advice at the bottom.** The [deterministic list](masks.md) works for every partition of an unknown subset of $N$ labels into at most $k$ classes. Batch comparable sizes and fix a frequent residual subset at each step. The resulting Cartesian product has density at least $`2^{-5k}`$. [Linial, Luby, Saks and Zuckerman](https://www.cs.utexas.edu/~diz/pubs/llsz.pdf#page=5) supply the hitting set and [Bhaskara, Desai and Srinivasan](https://theoryofcomputing.org/articles/v009a013/v009a013.pdf#page=4) state the explicitness used for work space. For $`N=n^2`$ and $`k=\min(N,3D)`$ this gives size and deterministic writing time $`2^{O(D)}(n+1)^{O(1)}`$ using CHAIN's support argument. For logspace-computable logarithmic caps the family is logspace uniform. This changes the advice requirement. It gives no improvement in the specific numerical gate bound.
2. **Recover a hidden block at the high start.** With $`r=\lfloor(n+1)/4\rfloor`$ set $p=r+1$, $q=n-2r+1$ and $`a=\lfloor n^2/8\rfloor`$. For $`n\ge 8`$ and $`0\le D\lt r`$, [block recovery](block.md) gives the same parameter form for the total predicate
```math
[d(G)\gt a+D]\lor
\bigl([K_{p,q}\subseteq G]\land P(G)\bigr).
```
Here $P$ is PM or EVEN, one output per construction. Each takes only the labelled edge bits and constants with binary positive gates and unrestricted sharing. Under the block promise, at levels $a$ through $a+D$ inclusive this computes $P$ with arbitrary attachments. Each matching extension uses the same boundary edges as the exterior witness. The two sides of the block must have equally many unused vertices. EVEN only needs the sum of the boundary bits modulo two. The cap lets positive thresholds recover both signs of block membership without a supplied partition.

## Decision

The [hidden path](comparison.md#test-with-a-hidden-path) rules out covering unknown inputs by a short list of fixed narrow decompositions, even if each need only contain a spanning witness. CHAIN's [own shifted result](https://github.com/amcnamara/research-complexity/blob/74036c8437a524ba69a0c909c61bf316a9653d47/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-shift/result.md) separately rules out fixing its EVEN sites by a better list of parity schedules alone. The new high-start operation changes the local relation. Use it when a block absorbs the baseline. For unrestricted shifts the first missing step is a comparable positive recovery with sufficient internal nullity and exact local extension, or an independent bound on the remaining choices. The [before and after comparison](comparison.md#receiver-decision-and-remaining-premise) distinguishes CHAIN's decision from direct uptake. This evidence does not settle the middle weight interval for general monotone functions.

## Replay and scope

From the checkout root run

```sh
dir=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-isolation
python3 -B "$dir/controls.py"
(cd lean && "$HOME/.elan/bin/lean" -DwarningAsError=true "../$dir/IsolationBatch.lean")
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

* [Lean 4.19](IsolationBatch.lean) proves `rectangle`, `density` and `hit`. Given a nonempty seed alphabet, half coverage at each stage and at most $`b_j`$ successor states at stage $j$, it constructs a box with relative volume at least $`1/\prod_j(2b_j)`$ and transfers a fixed rectangle hitting guarantee to a valid trace. Interpret the alphabet as a list without duplicates. The axiom reports give `propext` and `Quot.sound` for `density`, plus `Classical.choice` for the other two. The seed estimate, geometric budgets, cited generator, graph and circuit reductions are outside this formalization.
* [Finite checks](controls.py) verify the integer halving charges up to group size 512. On a reduced alphabet of 1,024 seeds with eight buckets, all 4,140 partitions of subsets of seven labels gave 11,743 stages, with at least 512 good seeds per stage. Separately, the actual thinning constants on one 64-label class gave 518,176 successful effective seeds out of 524,288. These tests check local counts and the chosen transitions.
* On all 65,536 graphs of side four with block dimensions two through four at their largest permitted $D$, 508,726 triples of graph and dimensions met the cap. Of these 21,937 had a block. All 47,820 passing anchor branches gave exact signs and the predicted residual nullity, including 1,608 with parallel edges. The formula for the high start agreed through side 10,000. These checks concern the graph transformation. They do not enumerate circuit executions or constitute independent review.

The evidence is a hand derivation, a formal implication with explicit hypotheses and finite controls. The source audit and its limitations are in [the literature record](comparison.md#literature-coverage).
