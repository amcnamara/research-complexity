# Checks on the continuation and pilot tests

From the repository root run

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pilot
python3 -B "$ticket/replay.py"
python3 -B "$ticket/formal.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

## Finite trees

The [exact replay](replay.py) minimizes the probability of avoiding both hits over a finite horizon with arbitrary continuation policies. Even the more likely branch at each node may be chosen adversarially. The recurrence starts at one at a safe leaf and zero on reaching either threshold. At an internal safe node minimize over halting, the two pair requests and an unrelated request. For each request with child values $x,y$ either $`(3x+y)/4`$ or $`(x+3y)/4`$ is allowed. The actual tree is covered by this stronger adversary. All $4828$ interior states at thresholds $2$ through $9$ and remaining budgets zero through $16$ meet the bound $`4^{-T}`$. The controls with $`d=1`$ and with a hit already made give zero. This distinguishes positive support at the exact deadline from high probability of meeting a planned order.

## Sign and channel computations

The replay checks the simulation probabilities of every binary reply string through $`k=9`$. It also checks both residual marking distributions at the maximal marking probabilities, using $`h=k+3`$ for the three-sign test. All $64$ pairs of preliminary sign triples and physical reconstructions pass the two attenuation factors in [the feedback bound](feedback.md), the conditional column coefficients and [the inverse identity (11)](delay.md). All $512$ contrasts satisfy the $80/9$ bound. These are exact fraction calculations.

For [the raw-storage comparison](controls.md) the true triple can be fixed to zero by translation. At target error $1/3$, the replay checks normalization, cancellation on averaging the label, availability of the skip atoms, and the probabilities of a skip and a wrong first label on a relevant group. The last two are unconditional per group.

| Replies per bit | Majority error | Skip | Wrong |
|---|---|---|---|
| $1$ | $1/4$ | $29/54$ | $7/54$ |
| $3$ | $5/32$ | $247/432$ | $41/432$ |
| $9$ | $6413/131072$ | $1082047/1769472$ | $97601/1769472$ |

Length $31$ is also tested. Only the two numerical evaluations following the exact checks use floating point. They give approximately $1.6452983213$ for the simultaneous lower bound and $0.00237922294$ nats per expected mark for the feedback requirement at $128/81$.

## Formal coverage

[Pilot.lean](Pilot.lean) was checked using [the driver](formal.py) with Lean 4.19.0, the built sibling `../math` checkout, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and warnings treated as errors.

* `Pilot.safe` proves that the selected reply keeps both absolute gaps inside the threshold. `Pilot.nonneg` and `Pilot.avoidQuarter` prove the avoided-hit probability is nonnegative and at least $`(1/4)^T`$ inside the threshold for any continuation tree of depth at most $T$. The tree permits two unrelated subtrees at every query. `Pilot.excludeB` rules out zero avoidance probability when $`a+b\le k\lt d`$ for the two current absolute gaps $a,b$ and $`d\ge2`$.
* `Pilot.price` proves the normalized coefficient comparison from a wrong-label mass lower bound and a read charge, with additive errors.
* `Pilot.inverseChannel` proves (11) in difference coordinates $`(u\oplus w,v,w)`$. The mass function is scaled by $27$ and the inverse test by $9$. The proof evaluates all eight translates. `Pilot.centered` checks the uniform mean.

The first five `#print axioms` outputs list only `propext`, `Classical.choice` and `Quot.sound`. The two integer identities use no axioms. Interpretation of the probabilistic tree, integration over histories and tapes, the posterior and entropy bounds, schedules, resource estimates and asymptotic limits are hand arguments. These are author checks. Independent review and priority remain open.
