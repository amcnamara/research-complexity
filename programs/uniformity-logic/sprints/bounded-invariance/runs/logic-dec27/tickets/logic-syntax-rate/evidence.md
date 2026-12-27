# Evidence for the fixed-machine rate

**Status.** [The candidate](rate.md) answers the fixed-control question
using the [weighted graph lemma](weights.md). The proof gives a margin
for **all sufficiently large lengths** on the maximum over inputs. It
does not require a particular word to keep growing for ever. A fresh
independent review should test the passage from a bound for fixed
endpoints to arbitrary maximizing endpoints in the graph lemma, then
the two uses of suffix replacement in the shortest path argument.
Review of the prior result is independent.

## What changes

The previous [first-visit estimate](../logic-syntax/gap.md) saves a
polynomial factor from $`2^d`$ and therefore does not exclude an unbounded
sublinear additive correction to the logarithm. The present proof saves
an exponential factor for each fixed machine. The old
[delayed rows](../logic-syntax/comparison.md) choose new finite control
when the target coefficient changes. Both references are in
`programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/`
at `67d8475a9213b4ebd6daa32dff8320f42f3defee`. The lower bound here
uses neither estimate. Together with the delayed-row examples, if
verified, it makes one the unattained infimum of the limsup coefficients
over unbounded machines.

The proof uses strong connectivity inside a single chosen component.
Without that hypothesis, a disjoint union of a zero-weight full shift
and a positive loop would defeat the graph lemma. Even with strong
connectivity, choosing the starting state in advance can give a
misleading fluctuation test. In the four-state example below one class
may benefit from precisely the change that hurts the other. A single
switch for all classes could cancel the difference. Fixing the first
index and exposing separate choices per class handles this.

The all-input premise covers halted and rejected prefixes. Applying the
result to eligible witnesses alone would require a way to keep those
witnesses eligible under arbitrary fresh leader bits and shorter
histories. Neither replacement in the proof supplies that property.
No inference about polynomial time for bounded inspection follows.

## Replay and coverage

From the repository root, run

```sh
ticket=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-rate
python3 -B "$ticket/checks.py"
node graph/github_math.cjs "$ticket"/*.md
(cd lean && ~/.elan/bin/lake env lean "../$ticket/Splice.lean" && ~/.elan/bin/lake env lean "../$ticket/Rows.lean")
```

[Finite checks](checks.py) use no random sampling.

- Of the 256 ordered pairs of two-state Boolean relations, 144 have
  strongly connected union. Of these, 46 omit some word and 98 realize
  all words. For the latter graphs the test checks the row and permutation
  identities for all 186 minimum-image idempotents counted across graphs.
- A four-state graph has two classes, two representatives of each
  and multiple paths per label. A one interchanges the classes.
  A zero has opposite signed rewards in them, up to endpoint potentials.
  The test verifies 640 strict improvements with fixed endpoints using
  two selected frames and five choices of intervening word.
- A fixed deterministic machine shrinks a gap, regrows it and either
  stalls forever or takes a final growing step into a halt. On all words
  of length at most 12, replacing each newly reached position on every
  growth step with a right marker or either bit preserved the trace
  through that step in 203,526 comparisons. The original step landed on
  a marker in 1,790 cases before the three replacements.
- On length 12 the same machine gives 126,976 ordered pairs of different
  words with equal records at the chosen cuts. Each mixed replay retains
  the earlier prefix, later final interval and later continuation.
  In 57,344 cases both the consumed and emitted strings change between the
  two original words. These collisions occur on different runs, which
  makes it possible to test a replay forbidden on one shortest run.

The pinned Lean 4.19.0 toolchain reports the following via `#print axioms`.

| File | Theorems | Axioms |
| --- | --- | --- |
| [Splice.lean](Splice.lean) | `install`, `cross` | `propext` |
| [Splice.lean](Splice.lean) | `no_collision` | `propext`, `Quot.sound` |
| [Rows.lean](Rows.lean) | `move_minimal` | none |
| [Rows.lean](Rows.lean) | `orbit`, `disjoint`, `rows_same`, `join_row` | `propext`, `Quot.sound` |

In `Splice.lean` the vertex includes the current bits and the stored
word starts just to the right of the trailer. `no_collision` uses only
the earlier prefix, the later continuation, shortest length, two valid
block lists with matching records and a common nonempty remaining word.
In `Rows.lean` a word acts on a fixed image member by applying the word
and then the idempotent. The hypothesis `inverse` is supplied on paper
by taking powers of the induced permutations. The minimal nonempty member
is supplied by finiteness. The instruction model, extraction of the
component, existence of these hypotheses, numerical inequalities,
probability and asymptotics are outside the formal checks.

## Attribution and search limits

- Ibarra and Tran, [On synchronized multi-tape and multi-head automata](https://doi.org/10.1016/j.tcs.2012.04.006),
  [author text](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata),
  section 7.1, Theorems 14 and 16, distinguish undecidability of existence
  of a constant for a one-way two-head DFA from decidability at a given
  constant in a larger model. The rate question concerns the growth of
  the maximum once no constant suffices.
- Steinberg, [A Theory of Transformation Monoids](https://arxiv.org/pdf/1004.2982v1#page=15),
  Theorem 3.7 and Proposition 3.11(1), also
  [published Proposition 3.11](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1r164/pdf/#page=16),
  gives the classical minimum-rank permutation mechanism. Here the
  transformations act on subsets via Boolean relations. Strong
  connectivity on the original vertices is used separately for
  disjointness and transport. The empty subset is fixed, so transitivity
  of the action on the whole power set would be inappropriate.
- Merlet, [A central limit theorem for stochastic recursive sequences of topical operators](https://doi.org/10.1214/105051607000000168),
  [preprint version 3](https://arxiv.org/abs/math/0606668v3), section 2.1
  and Theorem 2.3, assumes a rank-one product with positive probability
  and allows a zero variance limit. Distinct classes may persist here
  and the needed statement concerns individual defined maxima near zero.
  The final subset count uses the classical
  [Lubell random-chain argument](https://doi.org/10.1016/S0021-9800%2866%2980035-2).
  All graph and counting steps used here have direct proofs.

Program, full-text and semantic searches covered synchronization, lag,
queue automata, maximal path weight and max-plus automata. Academic
queries used arXiv 316 with updates through 2026-12-25, S2AG CS v2
from 2026-11-10 and Crossref to arXiv from July 2026. Local citation
and reference searches used the TCS DOI, both preprint and publication
identifiers for Steinberg and Merlet, and the Lubell DOI. S2AG returned
only one citing paper for the TCS seed and no references, with no
resolved corpus ID for the central limit theorem or the chain argument.
Some local vector collections were stale. Public author texts, preprints
and published statements supplement these partial indices. I found no
direct coefficient theorem in the inspected sources. Priority remains
open.
