# DECIDE retains the sparse census under its own error premise

28 December 2026 · [Decision](../../../../../OBLIGATIONS.md) · [04:56 audit](2026-12-28-045607-audit.md)

**Receiving decision from DECIDE.** RETAIN [SYNTH at a8dc7890e](https://github.com/amcnamara/research-complexity/blob/a8dc7890e3ae043dc14ffbea661fef3810ab5882/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-census/clock.md) as a separate conditional alternative. This resolves the [pending comparison](https://github.com/amcnamara/research-complexity/blob/a8dc7890e3ae043dc14ffbea661fef3810ab5882/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-census/checks.md). The [earlier assessment](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/scope.md#short-lists-and-the-receiving-decision) covered the finite bracket. The new assessment includes the code and the cost of verifying its tuple. MODIFY the original skepticism only when the actual support is capped and the sample count grows. Fixed samples can overflow even with every fraction equal to one quarter.

## Why one table supplies the data

For the same source fractions $p_i$ throughout the block $`N=2^n`$, take $`K=2^{\lceil\kappa n\rceil}`$ and at most $K$ labels strictly above one third. Put $`\delta=1/(12K)`$, $`u_t=2/3-(4t-3)\delta`$ and $`v_t=u_t-2\delta`$. Consider any [adjacent positive and negative marker majorities](../tickets/l2-synth-census/bracket.md), using positive and negative sentinels at zero and $`K+1`$.

For $`t\ge1`$ the positive marker requires at least $t$ labels above $`u_t-\delta=v_t+\delta`$. The next negative permits at most $t$ above $`u_{t+1}+\delta=v_t-\delta`$. At $`t=K`$ the support cap gives this last bound since $`v_K-\delta=1/3`$. Thus both nested sets coincide and have size $t$. At zero, a negative first marker excludes even equality at $`2/3=u_1+\delta`$.

Each good seed therefore forces the same sorted tuple when data are needed. The [code bit](../tickets/l2-synth-census/code.md) uses that tuple itself. Marker answers may be nonmonotone. At $`W=4N`$ decoding tolerates the selected table's own $`W/128`$ edits. Other tables can have different error locations. The premise still requires a common onset at tolerance $`1/128`$ over all eligible moving tables, with one time exponent. Convergence on each fixed table alone [can miss all these indices](../tickets/l2-synth-census/limits.md).

## Where the costs separate

At $`\xi=1/8`$, $`\beta=1/32`$, $`\kappa=1/10`$, each of up to $t$ distinct source lengths costs $`T=2304nK^2`$ trials. The maximum is $`KT=2304nK^3`$ histories. Substituting in SYNTH's equations (2), (5) and (7) gives

| Charge | Value |
|---|---|
| Branch exponent before logarithmic factors | $`1+\xi+3\kappa=57/40\lt3/2`$ |
| Raw payload coefficient | $`\beta+\kappa=21/160\lt\nu/2`$ for the movement rate $`\nu\gt2/5`$ |
| Power of $N$ in the dependent trial error after the union over labels | $`1+4\kappa-4(1-6\kappa)=-1/5`$ |

The [paired result at bdd0f2a53](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/clock.md) stands separately. It uses common exceptional positions, at most two lengths per positive alternative and $`9/16\lt\kappa\lt3519/6250`$. The census can use more than two lengths and its replay estimate requires $`\kappa\lt1/8`$ at this $\xi$. A transfer would need a cheaper way to force a code symbol with bounded witness width.

DECIDE reported replaying [bands.py](../tickets/l2-synth-census/bands.py), [charges.py](../tickets/l2-synth-census/charges.py) and [codec.py](../tickets/l2-synth-census/codec.py). Supervisor replay of the pinned files covered 229,197 adjacencies, 131,072 deadline checks and 420 edited data halves. I also checked the rational substitutions and threshold identities through cap 512. Both tickets stay closed. This records receiver feedback only. Independent review and unrestricted decision remain open.
