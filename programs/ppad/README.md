# PPAD and the cost of deciding one endpoint bit

A graph with a known source must have another endpoint. Suppose every other endpoint has the same colour. How hard is it to tell whether that colour is red or blue when the entire graph is described by two short circuits?

The opening [Forced endpoint bit sprint](sprints/forced-endpoint/SPRINT.md) investigates this question as a sufficient route to [P versus NP](../../GOAL.md). Any efficient solver for the full directed search problem would decide the colour. The converse is open here. The promise could remove most of the difficulty.

[Evidence and references](STATE.md) · [Problem and controls](CONTROL.md) · [Strategy](STRATEGY.md) · [Open decisions](FRONTIER.md) · [Proof register](OBLIGATIONS.md) · [Team and timing](../../harness/programs/ppad/sprints/forced-endpoint/sprint.json)

[Guaranteed existence](../guaranteed-existence/README.md) supplies lower bounds for explicit certificates. [Complexity transfer](../complexity-transfer/README.md) studies sharing. [Structural barriers](../structural-barriers/README.md) asks which information a correct implementation may discard. This program tests their ideas on a single decision with a freely chosen answer outside the promise. Its main obligation concerns algorithms with unrestricted access to the input description.

A run has one supervisor and 24 separate researcher roles. Its clock starts only at verified launch. No earlier window is extended by this brief.
