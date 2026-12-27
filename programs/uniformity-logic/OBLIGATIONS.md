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
