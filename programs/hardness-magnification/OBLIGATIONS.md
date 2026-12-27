# Hardness Magnification and Meta-Complexity proof register

| ID | Question | Standing | Inputs | Scope | Remaining test | Evidence |
|---|---|---|---|---|---|---|
| endpoint | What suffices for a class separation? | Published implication | — | Exact decision with one fixed threshold schedule | Check the Lean conventions against each proposed bound | [Source](STATE.md) |
| local | Can local parity observations encode all accepted lists sparsely? | Candidate | — | One deterministic map with a fixed output length | Test the affine-cell and entropy steps independently | [Source](BASELINE.md) |
| density | Which errors or multiple queries evade the counting test? | Open | local | Explicit law and both error types | Bound the mass lost to exceptional fibers | [Source](FRONTIER.md) |
| merge | What does exact circuit merging cost? | Published comparison | endpoint | One truth table and a shared directed acyclic graph | Identify the operation retained by oracle access | [Source](LITERATURE.md) |
| locality | Is the proposed proof insensitive to oracle gates? | Open | merge | Same fan-in, count and path restrictions | Show closure or the exact failing inequality | [Source](STRATEGY.md) |
| cost | Can sharing be charged under full redesign? | Open | locality | Unrestricted Boolean computation | Charge each physical gate only once | [Source](STRATEGY.md) |
| rank | Does a shifted rank bound reach the correct size scale? | Open | endpoint | Exact yes and no tables, all admissible shifts | Rule out arbitrarily small shifts on the same family | [Source](FRONTIER.md) |
