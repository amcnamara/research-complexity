# Uniformity, Logic and Computational Self-Reference · logic2-dec27 · Density controls

**27 December 2026, 19:36:58 UTC · Supervisor supplement to [hour one](2026-12-27-185607-hour-01.md).** Retain the common list for every trial in one block. Keep the maximum passing table and the masked one-bit test as conditional upper bounds. Unrestricted [decision](../../../../../OBLIGATIONS.md) remains open.

I replayed these two finite controls against the ordinary [SYNTH handback](../results/l2-synth-density.json) at `d51712d6b0f0b5aa862aabcdac77f7f4bb53a0b7`. The source directory matched the reviewed main revision `cc67e48c28e2fe0b634f8ad767e1fe986930554c`. The [comparison record](../tickets/l2-synth-density/checks.md) gives the receiving decision. The counts below belong to the supervisor replay and leave the closed ticket unchanged.

## One list across a block

For $k$ consecutive trials, trial $i$ chooses entry $i$, starting at zero. Each trial has one designated correct entry. A schedule gives its index on each trial. If that index stays fixed throughout the block, cycling visits it exactly once. If the lists can change, each trial can instead have a different correct entry from the one selected. For example the schedule $(1,0)$ defeats the two trials $(0,1)$.

| List size | All schedules | Misses on every trial |
|---:|---:|---:|
| 1 | 1 | 0 |
| 2 | 4 | 1 |
| 3 | 27 | 8 |
| 4 | 256 | 81 |
| 5 | 3,125 | 1,024 |
| 6 | 46,656 | 15,625 |
| **Total** | **50,069** | **16,739** |

Each of the $k$ positions has $k$ possible correct indices and $k-1$ ways to avoid the selected index. Thus the counts per row are $k^k$ and $`(k-1)^k`$. The enumeration includes the constant schedules. These are combinatorial counts, with no assumed probability distribution on successful horizons. In the [density argument](../tickets/l2-synth-density/density.md#advice-padding-and-cycling), one shared upper length bound supplies the same ordered list within the block. The designated correct index can change between blocks.

## A whole table and a single bit

For each width $b$ from one through four, take a planted truth vector and two arbitrary alternatives, allowing equality. There are $`2^{3b}`$ ordered triples. All **4,680** passed, comprising 8, 64, 512 and 4,096 triples respectively. The replay rotates the truth through all three positions and counts each original triple once.

A table passes when every position it marks positive is actually positive. A proper subset can pass. The planted table passes and contains all the positives, so every maximum-cardinality passing table equals it. Ties can occur between identical vectors. The union of the passing tables also equals the truth.

For one coordinate, make a mask selecting the tables with a one at that coordinate. The reply is yes if some selected table passes. This recovers exactly that bit. The replay uses the planted truth to check the pass predicate. In the [uniform argument](../tickets/l2-synth-density/uniform.md), producing the reply requires a tally NE query whose value depends on the mask. Access to the answer has a cost.

**Scope.** These finite controls support only the stated upper-bound reasoning. They provide no independent verdict, no unrelativized uniform selector and no result about the [separate oracle construction](../tickets/l2-synth-density/oracle.md). The ordinary implication and the relative hierarchy have distinct review reservations. The common prefix loss is under its own review.

**Replay.** Run the [supervisor script](density_controls.py) from the repository root.

```sh
python3 -B programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/density_controls.py
```
