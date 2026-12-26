# Lower-bound proof register

| ID | Question | Standing | Inputs | Scope | Remaining test | Evidence |
|---|---|---|---|---|---|---|
| family | Which K3 statement applies at each length? | External baseline | — | Fixed seed and padding | Audit equation (6) and independent bits | [Comparison](../negation-bounds.md) |
| copies | What ceiling follows from disjointness alone? | Counting argument | — | Single surviving block | Test every factor in the input count | [Ceiling](STRATEGY.md) |
| residual | Can overlapping restrictions preserve hardness repeatedly? | Open | family, copies | First and subsequent signals | Prove a recurrence or exhibit incompatible assignments | [Tests](FRONTIER.md) |
| global | Can small size force consistency beyond local replies? | Open | family | Shared circuit | Allow arbitrary redesign | [Controls](STATE.md) |
| native | What bound holds on native HC? | External comparison | — | Edge bits on triangular lengths | Audit projections and mixed cliques | [Sources](../../metrics/2026-12-25-circuits/README.md) |
| transfer | Can a lower bound survive translation from proof identities? | Open | global | Same output and full circuit cost | Charge expansion and coefficient mass | [Strategy](STRATEGY.md) |
| compare | Does a verified lower bound reach a conditional upper budget? | Open | family | Matched lengths and family | Audit both polynomial quantifiers | [Scoreboard](../negation-bounds.md) |
