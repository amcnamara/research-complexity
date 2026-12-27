# Formal checks and replay

The [Lean proof](GridRounds.lean) covers two steps that distinguish the round budgets.

## The last opportunity to change a decision

In [the batch argument](batch.md#what-a-short-second-list-cannot-repair) condition on the first history, including all independent tapes and the extra truths. With posterior weights $a,b$, a list of $j$ independent relevant replies has unnormalized Bayes error `loss j a b`. Its normalizer is $`4^j(a+b)`$. At zero reads take the smaller weight. After one reply the weights are either $`(3a,b)`$ or $`(a,3b)`$ after omitting the denominator four. This gives the exact recursion in the file.

* `keep` bounds the loss by $`4^j b`$, attained by always choosing the first hypothesis whenever that decision is optimal on every path.
* `keepIff` proves equality **exactly** when $`3^j b\le a`$. The continuation consisting solely of responses in favor of the second hypothesis decides necessity.
* `margin` specializes to $`a=3^v`$, $b=1$. The Bayes risk remains unchanged if and only if $`j\le v`$. The bound applies to arbitrary finite counts.

## Locality of stored repairs

Apply [the construction](construction.md#how-far-a-repair-can-travel) on the event of correct strong votes. Use unit faces as vertices. Let `step` join the two faces of an initially mistaken interior edge with absolute margin at least $H/6$. Use the algorithm's seed faces, including the faces of marked edges. Let `bad t` be the set of odd faces after the initial marked replacements and $t$ subsequent repair operations, keeping it constant after the algorithm stops. An odd face at time zero is a seed. A newly odd face can only have been reached by correcting such a mistaken edge of the previously selected odd face.

* `propagate` uses these two hypotheses to give a path from a seed to each odd face with no repeated vertex. Its list stores the visited faces in reverse order. It removes loops even if the process revisits an earlier face.
* `pathPrefix` extracts a simple initial segment of any specified length up to the given path length.
* `missing` concludes that a reached face lacking coverage forces a simple path of exactly $k$ steps when all paths of length less than $k$ are covered. Use $k=18$ and take `ready` to mean every incident interior edge had a strong copy requested. A simple path uses distinct edges, giving the independent initial score events used in (10).

The identification of these finite functions with posterior risks and grid histories is by hand. The posterior and entropy reductions, binomial tails, moderate deviations, likelihood comparisons, cycle geometry, cap analysis, compression and limits are also hand arguments. The [earlier square formalization](https://github.com/amcnamara/research-complexity/blob/162aab31a37ce8dcaa117da2d7314da742eca4ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-square-reads/verification.md) covers related crossing counts. No full formalization or independent review of this result is claimed.

## Replay

From the project root use the sibling `math` checkout with built dependencies.

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds
python3 -B "$ticket/control.py"
python3 -B "$ticket/formal.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

The [driver](formal.py) follows the [square pin check](https://github.com/amcnamara/research-complexity/blob/162aab31a37ce8dcaa117da2d7314da742eca4ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-square-reads/formal.py). It checks both toolchain files, Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` and every package revision in the sibling manifest. Lean 4.19.0 passes with warnings as errors. `#print axioms` lists `propext` and `Quot.sound` for `pathPrefix` and these plus `Classical.choice` for the other five theorems. The [exact tests](experiments.md) are separate from Lean.
