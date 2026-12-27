# Uniformity, Logic and Computational Self-Reference proof register

| ID | Question | Standing | Inputs | Scope | Remaining test | Evidence |
|---|---|---|---|---|---|---|
| endpoint | Which checker would decide the class implication? | Published equivalence | — | One algorithm, polynomial per fixed sentence | Match both semantics and clock convention | [Source](STATE.md) |
| path | Can bounded predicate witnesses be encoded on one path? | Candidate | — | Clocked predicates, directed paths, unary bound | Check both directions, size and density | [Source](BASELINE.md) |
| syntax | Can two finite-state reading heads suffice? | Candidate | path | Explicit per-word head-distance cap | Check the uniform square-root reduction and logarithmic algorithm | [Source](TWO-HEADS.md) |
| clock | Which clock and padding conventions preserve uniformity? | Open | endpoint | Unary halting and uniform inspection | Check description-dependent constants without a computable exponent | [Source](STATE.md) |
| proof | Does a soundness obstruction survive translation? | Open | endpoint | Computable proof translation | Control bit cost, proof expansion and soundness | [Source](STRATEGY.md) |
| symmetry | Which invariant tests constrain arbitrary inspectors? | Open | syntax | Fixed query language versus general algorithms | Require an explicit simulation or a separating case | [Source](LITERATURE.md) |
| oracle | Which proposed implications relativize? | Open | proof | One specified access model for all roles | Locate a failing reduction in a published oracle | [Source](LITERATURE.md) |
| balance | Is one fixed binary balance spectrum NE-complete? | Candidate | — | Maximum degree three, one prescribed size, linear output length | Check the universal reduction independently | [Source](sprints/exact-balance/SPRINT.md) |
| realization | Which rooted counts can be realized on one graph? | Open | — | One prescribed size, same graph for every singleton | Prove sufficiency with overlap and size constraints | [Source](sprints/exact-balance/CONTROL.md) |
| decision | Can a deterministic algorithm decide the complete spectrum in unary polynomial time? | Open | balance | Arbitrary deterministic computation on the size alone | Test a decision algorithm or a necessary cost that survives changing representations | [Source](sprints/exact-balance/SPRINT.md) |
