# Structural Barriers and Computational Necessity

**When does every implementation have to pay a cost seen in one implementation?** An expensive proof, a large intermediate table or a long series of requests can each suggest a lower bound. An equivalent computation may answer differently, postpone work or share a single value. This program asks which costs survive that freedom.

[State](STATE.md) · [Strategy](STRATEGY.md) · [Frontier](FRONTIER.md) · [Proof obligations](OBLIGATIONS.md) · [Literature](LITERATURE.md) · [Search record](SEARCH.md) · [Opening sprint](sprints/necessary-information/SPRINT.md)

**Program 11, prepared and unlaunched.** The opening sprint has one supervisor and eight roles. Its ten-hour admission period and twelve-hour review begin only with a separately authorized run. The [shared workflow](../../research/README.md) governs that run. No existing team, ticket or clock is inherited.

## The first test

A supplier describes which questions can arise. An observer receives the data. A reader must answer the actual question using only the observer's report. Two individually cheap communication tests can select incompatible ways of encoding the same input.

The [opening argument](BASELINE.md) gives a candidate square-root law for the worst cost of making these tests work in sequence, under a precise restriction on legal inputs. A [matched pair](BARRIER.md) keeps even the two full answer tables equivalent under independent relabelling. With a short final report, the observer needs an entire word from the supplier or a single index from the reader. The [bit-level test](TRANSFER.md) shows exactly where a change of read order defeats the obstruction. Replay with `python3 -B programs/structural-barriers/control.py`.

## What success buys

1. A **necessity theorem** identifies a cost enforced by the task across every implementation in a named model and quantifies each loss in moving to another model.
2. A **barrier theorem** identifies a whole class of proposed arguments that cannot distinguish a cheap implementation from an expensive one. Exhibit both and name the extra observation needed.
3. A **classification** gives incompatible predictions for two explanations on a new family, then uses the actual costs to reject one. A list of analogies is insufficient.

The [project goal](../../GOAL.md) remains unchanged. The immediate objective follows the [information program](../../PROGRAM.md). The strongest possible class consequence requires an independently justified transfer to an unrestricted model at the required scale. This program has established no such transfer. The route here is structural lower bounds, information costs and counterexamples. The original solver routes remain inactive.
