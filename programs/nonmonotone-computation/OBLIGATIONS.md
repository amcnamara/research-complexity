# Nonmonotone computation · proof obligations

Inputs record proposed dependencies. A closed ticket never changes a standing automatically. [Evidence](STATE.md) · [Open decisions](FRONTIER.md)

| ID | Question | Standing | Inputs | Scope | Remaining test | Evidence |
|---|---|---|---|---|---|---|
| budget | Is the requested budget feasible at every length? | Published criterion | — | Single output, all gates counted | Check maximal decreases at exceptional lengths | [Model](STATE.md) |
| middle | Can a single monotone extension cover growing central intervals? | Translation awaiting review | — | Fixed polynomial exponent and ignored bits allowed | Construct growing width or disprove the proposed simulator | [Translation](../../metrics/2026-12-25-circuits/central-bands.md) |
| host | Which sparse seed bound survives conversion to bit length? | External premise | — | Selected hosts and randomized Boolean gates | Audit explicitness, fan-in and pointwise success | [Sources](../../metrics/2026-12-25-circuits/README.md) |
| extract | Can a restriction avoid disjoint copies? | Open | host | DAG with shared wires | Preserve a hard residual after the first shared NOT | [Tests](STRATEGY.md) |
| reuse | Can sharing across outputs or signs be removed efficiently? | Open | — | One output without a promise | Prove the size inequality or exhibit blowup | [Controls](FRONTIER.md) |
| saving | Can every monotone P/poly family save an unbounded number of gates? | Open | middle | One fixed exponent for each family | Prove a growing-width premise or another sufficient condition | [Known bounds](STATE.md) |
| threshold | Does a feasible NP family require superpolynomial size at F minus one? | External benchmark | budget | Nonuniform Boolean circuits | A lower bound meeting every quantifier in Corollary 6.4 | [Implication](../../metrics/2026-12-25-circuits/README.md) |
