# A single circuit of at most $64N-1$ gates for every old transfer

This strengthens [the linear graph bound](transfer.md) in the same scope. In fact **every** negative word of every one of those formulas has $`s(y)\ge4`$. Thus the explicit [two-half circuit](split.md#one-explicit-circuit-on-the-original-ports) works without any auxiliary graph. The loss map just picks its eight ports and erases their ones. The AND of all these eight-port ORs also gives linear cost as a monotone CNF by bounded incidence, with a larger constant for direct enumeration.

Assume instead $`s(y)\le3`$ and take any table preimage. Recall the [active repair argument](transfer.md#a-local-consequence-of-the-repairs). Every active triple from before deficit repairs survived unchanged. Every active short triple has exactly two fixed mixed addresses. All short requests are jointly unate.

## Forcing every link enabler to be constant one

Use the [six clauses in display (5)](https://github.com/amcnamara/research-complexity/blob/d56ba56c2e9cb65f9845a699173c9dc08f791c95/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-minimal/minimal.md#one-directed-chain-per-sign) for one link. Write their private variables as $t,a,b,c,d$, distinct from the global switches. Use these falsifying tests, in order.

| Label | Tests |
|---|---|
| 1 | $t=0,a=0,b=1$ |
| 2 | $a=0,b=0,c=1$ |
| 3 | $b=0,c=0,d=1$ |
| 4 | $b=0,c=0,d=0$ |
| 5 | $t=0,a=1,d=1$ |
| 6 | $t=0,a=1,d=0$ |

Variable $c$ has degree three before repairs and occurs only in 2, 3, 4. Some one of those triples was repaired, hence inactive. If $t$ can be zero, keeping only profiles meeting this necessary condition, having no block of four or more zeros and no opposed short requests leaves exactly the following six profiles. The symbol $m$ stands for mixed, with either orientation.

| Tables in order $t,a,b,c,d$ | Two zeros on one half of $a$ | Opposite half with one zero in each quarter |
|---|---|---|
| `mm10m`, `mm11m`, `mm1mm` | 1 | 5 and 6, split on $d$ |
| `mmm1m` | 2 | 5 and 6, split on $d$ |
| `mmmm0`, `mmmm1` | 5 or 6, whichever is active | 1 and 2, split on $b$ |

Each gives score at least four. These counts are independent of which mixed address selects one. [Enforcer.lean](Enforcer.lean) checks the sufficient disjunction by kernel reduction on all $`3^5`$ profiles. Its first two alternatives are $t$ constantly one or 2, 3, 4 all active. The rest are a four-zero block, two opposed short blocks or one of the indicated quarter witnesses. [Replay](profiles.py) enumerates the residual six separately. Thus every link has $t$ constantly one.

## Constructing the impossible row

Use just the copied group triples and the padded implications **before** repair. Since all $t$ are constantly one, a row satisfying these would satisfy every chain implication. A failed group triple on representatives would propagate to an actual copied failure. But the group clauses on representatives contradict by the [switch and descent argument](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/transfer.md#construction-and-the-two-uses-of-a-filling). This argument allows arbitrary settings of the split variables. It remains to show that the selected pre-repair subfamily **can** be satisfied on the assumed profile.

1. Set each address requested by an active short triple opposite to that request. Retain these assignments except at the positions described next.
2. For the chain of tests of the global switch $B=1$, including its representative, set every mixed position to make its test false. The chain for $B=0$ shares only the representative. A short triple with at most one overridden mixed position still has another mixed position opposite to its request. If it contains two overridden positions, it must be an implication between successive tests of the $B=1$ chain, since group triples use distinct underlying variables. That implication holds because its antecedent is false. All active long Equality triples now hold too, since their copied test of $B=1$ is mixed and false.
3. No implication is long because of $t$. Every remaining active long triple contains either the Off pad or a boundary variable of a chain splitting Main, Test, Selection or Agreement. Equality was the only length-three group originally. Each such pad or boundary variable has two opposite occurrences and no copies. Since some repair had to increase its count, its other triple is inactive. Set this mixed variable opposite to the request in its sole active triple. These choices are disjoint from the global switch chain and leave every active short triple untouched.
4. Complete the row arbitrarily. Each inactive clause was already true on a constant literal.

This is the required contradiction. In particular the upper bound depends neither on a favorable setting of the helpers nor on finding any one special comparison after regularization. Combined with the [prior conditional lower bound through three](https://github.com/amcnamara/research-complexity/blob/b1da88410128c66813ff2f05b72ac65e2c6e6790/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-erasure/four.md), the worst-case hard budget **within this entire transfer** stops at three, subject to that lower-bound premise.
