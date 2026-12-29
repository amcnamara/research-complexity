# The optimal input union for a selector at the leading call rate

**Candidate for [lift with a sharing test](../../../../../../OBLIGATIONS.md).** The minimum asymptotic ratio of physical input positions to $`\ell d`$ is **two** when each execution is limited to $`\ell d-1`$ printed reads. Counting the union over every history still allows the optimal leading rate $`q=d+o(d)`$ of witnessed questions. Removing the execution cap lowers the ratio to **one**.

Use [the locality-two compact prints](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/compact.md) and [the signed-clock control](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/colour.md), with the common colour supplied. Set $`L=n^2`$ for the ideal trial budget including outputs, $`a=n`$ or $`a=n-1`$ respectively for one role's private dimension, and $`d=a-\lfloor\log_2 L\rfloor`$. There are $\ell$ bits per variable address suffix. A correct deterministic procedure must hit one of three full endpoint names on every agreeing print and for every legal total reply rule. Each label is a Boolean function on one vertex. A witness may change between calls and identical functions must agree. Count all print access, including setup and the dependencies of labels. Allow arbitrary computation and interleaving for lower bounds.

| Result | Available positions $R$ | Reads on a path, at most | Calls, at most |
| --- | --- | --- | --- |
| [Earlier three banks](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/adaptive.md) | $`3\ell(d-1)`$ | $`\ell(d-1)`$ | $`d+12`$ |
| [Earlier two banks](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/adaptive.md#a-single-physical-implementation) | $`2\ell(d-1)`$ | $`\ell(d-1)`$ | $`2d+7`$ |
| [Transfer along a tree](banks.md) | $`2\ell(d-1)`$ | $`\ell(d-1)`$ | $`d+O(\sqrt d)`$ |
| [Regrouping longer prefixes](refinement.md) | $`2\ell(d+1-g)`$ | $`\ell(d+1-g)`$ | $`d+O(\sqrt{dg})`$ |
| [No execution cap](banks.md#controls) | $`\ell d`$ | $`\ell d`$ | Zero |

The regrouping row permits $`2\le g\le d`$, including any growing $`g=o(d)`$ at the stated leading rate. The optimum is a leading ratio, so the two banks need not contain the last $`o(d)`$ digits.

## Proof and failed prediction

Before consulting the new comparisons I predicted that three banks would be necessary. I wrote the preceding six selector comparisons, including the three-bank proof, and proposed the question about two banks. I expected an exceptional transcript to force the unused role to be read. The obstacle was a possible pivot to a different role after seeing the labels.

* [The role caps](banks.md#lower-bound-for-arbitrary-subsets) already give $`R\ge\ell(3d-2-q)`$ for arbitrary subsets under the path cap. A partial suffix can always be completed later. Even assigning a complete suffix to a role when it is never completed in one execution only weakens the lower bound.
* [The new upper bound](banks.md#sixteen-possible-prefix-pairs) works because the unread role can be identified by different conditional statements on the same block of digits. Track potential prefix pairs in the other two roles. Passing a conditional statement to an adjacent pair costs one label. Failure removes a cell forever. This lets the procedure try a fresh block again at sublinear total cost. One isolated pair can escape every statement, but is easily handled by reading a single bank. The initial prediction fails because this branch no longer requires a third bank.
* [The distribution of positions](rigidity.md) is forced at the optimum. In some order the roles have normalized complete-suffix capacities tending to $`(0,1,1)`$. Even a design with arbitrary fragmentation and an arbitrary joint control circuit has only $`o(\ell d)`$ other positions to spend. A finite bound on the middle deficit comes from one random witness law compared to three separate reference laws.
* [Regrouping](refinement.md#bounding-the-number-of-operations) lets the prefix space grow without an exponential table of possible pairs. Its three-by-three grid uses at most $`240g`$ changes of groups. The proof prices this controller and all membership computations for the groups.

## What the shared implementation implies

[The physical layout](banks.md#one-shared-layout) charges both input wires of a selector, shares one controller across answer histories and prices the label circuits, parity computation, full names and ideal trial pins. The execution cost assumes a selected read port. Evaluating both banks eagerly loses that guarantee. The two changes of budget also explain why the [previous fixed-availability lower bound](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/channel.md) is compatible with this construction. That bound restricts the total available positions to the smaller per-path budget. Here a single execution still pays that smaller budget, while its physical union can be larger.

Providing a verified name directly would already allow a hit. A common bit leaves the choice of name unresolved. On disagreement, any one of the two bits may be returned for a new Boolean question. Such an answer certifies neither a persistent vertex nor a complete name. This loss of a unique witness is separate from freedom to choose a separator's output on a mixed graph. The promised colour itself is supplied in this comparison. Without that supply, asking for the first bit once suffices for colour. With print reads alone and no trials, [the colour controls](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/colour.md#consequences-for-names-and-colour) cost $\ell$ or $`n\ell`$ reads respectively. The unit-cost membership and witnessed calls here are explicit primitives. No argument requires a general separator with unrestricted sharing and free mixed answers to implement this selector, or to honor these read budgets.

## Prior work and scope of attribution

* [Chung, Graham and Leighton, 2001, pp. 2–3](https://fanchung.ucsd.edu/ron/papers/01_06_guessing_long.pdf#page=2) already use partitions to delete possible edges, and distinguish an intersecting family from identification of an individual member. [Alon, Guruswami, Kaufman and Sudan, journal manuscript, Theorem 12, p. 13](https://people.seas.harvard.edu/~madhusudan/papers/2002/noga-journ.pdf#page=13) give a logarithmic number of fixed questions for a small hitting list. Their stronger intersection bounds do not set the constant for this trial model.
* The closest procedural comparison is [Micciancio and Segerlind, 16 April 2004, Section 4, Propositions 6–8](https://www.ias.edu/sites/default/files/math/csdm/03-04/dmicciancio_using_hypergraph_homomorphisms.pdf#page=5). They split classes of strings and use a [query on an edge](https://www.ias.edu/sites/default/files/math/csdm/03-04/dmicciancio_using_hypergraph_homomorphisms.pdf#page=6) to delete it or its disjoint edges. This precedes the deletion rule used here. In the present argument one outcome instead preserves a conditional block on every neighboring prefix pair. The accounting needs the leading coefficient, a second resource of physical print positions, and an allowance for one isolated pair.
* [Polyanskiy and Verdú, Allerton 2010, Theorem 7, p. 5](https://people.lids.mit.edu/yp/homepage/data/arirenyi.pdf#page=5) give a feedback converse for memoryless channels. The moment argument follows that general approach. Here a successful list can hit any one of three roles, caps may differ, and replays and adaptive direct reads require separate accounting. [The preceding likelihood estimate](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/channel.md) addressed a smaller total cap and used weights up to one half. The current argument allows arbitrary weights and derives a finite constraint on the second largest deficit.

Priority remains open. I searched the cumulative and program records, semantic index, academic graph and primary sources for guessing secrets, hypergraph splitting, adaptive prefix tests, fixed banks, feedback and direct bit access. The cumulative index reported staleness. The academic snapshot covers arXiv through 25 December 2026, partial Crossref links from July 2026 and S2AG computer science from 10 November 2026 with citing years from 2020 and abstracts from 2018. The Chung journal DOI, Alon journal DOI and Alon conference record returned two, zero and one citing entries respectively and no local outgoing references. The Allerton DOI returned 59 citing entries with no outgoing coverage. I checked the primary theorem and sampled citation results in the [preceding comparison](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/evidence.md#comparison-with-the-literature). Title searches did not identify separate arXiv editions or a corresponding indexed record for the Micciancio and Segerlind manuscript. Other terminology, older citations and unexamined editions remain gaps. The new results are deductions on the stated synthetic families.

## Verification and remaining question

From the repository root run

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-union-budget
for name in Cells Refine
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$name.lean")
done
for name in cells groups prices
do
  python3 -B -Werror "$d/$name.py"
done
node graph/github_math.cjs "$d"/*.md
```

* [Cells.lean](Cells.lean) proves edge existence, uniqueness of the possible exception, preservation under deletion, the conditional root implication, a transfer step and coverage of all nonisolated cells upon closure. [Dialogue.lean at the parent revision](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/Dialogue.lean) proves the single-block reply disjunction used by `root`. [Refine.lean](Refine.lean) verifies the numerical projection and halving inequalities used in counting refinements. Lean 4.19.0 reports no axioms for `retain`, `propext` alone for `root` and the parent `pairReply`, and `propext` and `Quot.sound` for `nested`, `shrink` and `persist`. The other printed results in both new files also use `Classical.choice`.
* [cells.py](cells.py) checks all 65,535 nonempty masks, 900,114 traversal arcs, 87,376 block cases and 5,120 sampled histories. [groups.py](groups.py) explores 1,294 and 16,611 reachable states for two and three prefix digits, allowing any cell deletion. [prices.py](prices.py) checks the rational bounds, channel mixtures on small denominators and 88,560 deficit triples.
* The global invariants, resource conversion, asymptotic bounds, likelihood comparison and shared circuit estimates are hand proofs. These are author checks. Independent review is open.

**Next decision.** For $`R=2\ell(d+1-g)`$, can the excess over $d$ be reduced from $`O(\sqrt{dg})`$ to $`O(g)`$ with one shared control circuit? The smallest case asks whether two banks can match the three-bank additive constant up to $`O(1)`$. A converse would need to price lost conditional information across a failed transfer.
