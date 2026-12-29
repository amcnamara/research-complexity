# PPAD proof obligations

Inputs show proposed dependencies within a route. The direct time route and the circuit route are alternatives. Record rejected transfers, independent checks and priority separately.

| ID | Question | Standing | Inputs | Scope | Remaining test | Evidence |
|---|---|---|---|---|---|---|
| model | Do the promised colour and the two signed counts agree? | Baseline awaiting review | — | Valid source and exact endpoints | Check all component types and the off-promise boundary | [Control](CONTROL.md) |
| implication | Would a lower bound for this decision imply P differs from NP? | Baseline awaiting review | model | One fixed locality and every promised input | Verify the witness language and runtime quantifiers | [Decision](CONTROL.md) |
| promise | How much difficulty survives requiring agreement? | Open | model | Every valid output of a proposed reduction | Test stray components and price all helpers | [Decisions](FRONTIER.md) |
| local | Which changes of locality preserve the question? | Open | model | Explicit truth tables and wiring | Prove preservation of both colours at fixed locality | [Comparison](STATE.md) |
| mass | Can one rule out cheap signed representations after merging all same-colour answers? | Open | model | Specified basis and every completion | Bound all allowed terms or exhibit a shortcut | [Cancellation](STRATEGY.md) |
| structure | Which restrictions make the proposed lower bound fail? | Open | model | Named graph or computation restriction | Record a tight boundary or counterexample | [Cases](CONTROL.md) |
| lift | Does a bound survive the change from queries to explicit inputs? | Open | model | Named input map and cost | Price inspection of the description | [Transfer](STRATEGY.md) |
| sharing | Can a circuit reuse one intermediate value without paying for each path? | Open | model | Physical gates and arbitrary redesign | Bound reconvergence or find an evasion | [Strategy](STRATEGY.md) |
| circuit | Does every unrestricted separator need superpolynomial size? | Open | implication | Nonuniform Boolean circuits on all completions | Prove a direct lower bound or complete a costed conversion | [Criteria](STRATEGY.md) |
| uniform | Can all deterministic polynomial-time separators be excluded? | Open | implication | Uniform computation on the full description | Derive an unavoidable cost at unbounded polynomial exponents | [Criteria](STRATEGY.md) |
| alternative | Can another PPAD observable avoid the loss from collapsing labels? | Open | — | Separate fixed decision or selector | Supply its own reduction and all-output test | [Fallback](FRONTIER.md) |
