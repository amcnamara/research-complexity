# A broadcast choice can change everything and save nothing

[The two-run test](replay.md) · [The information test](information.md)

## Stress test for the change in the plans

The following valid scheme uses feedback from a completed group, waits for a global function of the third-bit replies and changes many plans and corresponding local answer vectors under sparse refreshes. It still costs $46/27$. The sign of the change in [equation (4)](replay.md#what-a-saving-would-change) matters.

Use the [two-list construction](https://github.com/amcnamara/research-complexity/blob/ea7ba118a95a69a54b148fec1d39ac8b47ea1e11/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-groups/construction.md#two-fixed-lists-and-their-costs) and let

```math
p=1/3-\eta/4,\qquad D=\lceil\log_3(192/\eta)\rceil,\qquad m=n-1.
```

First plan $a$ in group one and complete $a,b,c$ there, in that order, to absolute gap $D$. Reserve three bits of the report for these physical estimates. Cap this step at $`\lceil384D/\eta\rceil`$ reads. Each stream has expected duration below $2D$, so by Markov the timeout probability is at most $`\eta/64`$. Use a fixed legal report on timeout and default all unmade plans to $a$.

Otherwise read each remaining $c$ once. Take the parity of those $m$ replies and the completed first group's estimate of $a$. This flag selects either the $a$-first or the $b$-first two-list code on the remaining groups. Plan the selected bit everywhere in that block. Give the codes independent public translations and cyclic shifts. Ignore the parity replies in their measurements. Neither branch needs to send its omissions. Send the flag **and** the early estimates **and** the selected branch's two indices in a single padded report.

In either branch measure the selected member and $c$ to gap $D$ before reading any other pair member in the block. Fit their estimates to the first list's rounded target type, given by the inverse of independent answer errors of probability $p$ restricted to those physical positions. Omit the other member exactly where its flip ties in error count. Use the second list for the nonties with rounded conditional target error frequencies. Each omitted column meets two answers, giving tie count $`s=2mp(1-p)+O(1)`$ in either branch. Both widths together in **each** branch cost at most $`3m(1-H_2(p))+O(\log m)`$. The larger sum plus four bits fits the specified floor for large $n$ at fixed slack since $`1-H_2(p)\le 1-H_2(1/3)+\eta/2`$.

Cap each branch at $`2D(3m-s)`$ reads and use fixed legal indices on timeout. Add the prefix cap, $m$ parity reads and the larger branch cap for the maximum. This has normalized limit $46/27$. On any pair that hits, the first hit is the plan. If neither hits, retain the plan. This meets the relaxed deadline even on every exceptional path. The added parity reads and the first-group cap cost $`o(nL)`$ in the prescribed limits.

After the flag is chosen all branch measurements have fresh noise and independent public randomization. The [two-list error calculation](../sb-pilot/exact.md#a-matching-schedule-including-every-timeout) therefore applies conditionally on the selection for each fixed word. For sufficiently large $m$ the per-question error is at most $`p+\eta/64+3\eta/32+\eta/64\lt1/3`$, allowing measurement error, branch timeout, shift rounding, frequency rounding and prefix timeout. A question about group one uses its three estimates and has error at most $`3/(1+3^D)+\eta/64`$.

## What changes when the third inputs change?

Use [the same tapes in the two runs](replay.md#the-two-executions), including both banks of public randomization. Use perturbation probability $`t\to0`$ positive at each fixed slack. Ignore timeouts for this calculation at a cost $`o(1)`$ in bounded moments. The estimate of the first $a$ stays fixed. The flag changes with probability

```math
\frac{1-(1-t)^m}{2}\longrightarrow\frac12
```

as $n$ grows, since one refreshed third reply in the block suffices to randomize the difference. All subsequent plans change together on that event.

When the flags differ the two executions use independent banks. Condition on the words, the two flags and all correctness signs. One can pre-generate the three potential estimates in every group before branch selection. They differ from the corresponding truths by fixed error bits under this conditioning. The estimate word after applying the bank's independent uniform translation and shift is uniform independently of the shift. Under this law the local comparison errors from the two lists have the prescribed frequencies in expectation, up to rounding, including fair omitted positions. Equivalently, one can use all the potential estimates as the comparison word, since its omitted positions are fair independent of the choices on the other positions. The same reasoning applies in both banks separately, and they are conditionally independent. Returning to the true local word costs at most the probability of an erroneous local estimate in either run, unconditionally at most $`6/(1+3^D)`$. The dyadic shift error also vanishes. Thus on differing flags the two signs $`R,R'`$ have limiting independent masses $`(2/9,5/9,2/9)`$ on $`(-1,0,1)`$. It follows that

```math
P(F\ne F',R\ne R')\longrightarrow
\tfrac12\left(1-2(2/9)^2-(5/9)^2\right)=8/27,
\qquad
\mathbb E[(F-F')(R-R')]\longrightarrow0 .
```

The local word itself changes with probability at most $`t/2`$. The first limit therefore shows genuine widespread change even where the local replies did not change. Yet one bit describes the entire plan vector including the first group's fixed plan. Equation (6) rules out every fixed saving for this kind of coordination, whether the bit is sent or stays hidden.

## A second resampling scale

There is a useful tradeoff if one also refreshes the two pair inputs. Replace **all three** bits on independently chosen groups of density $t$, retaining the original randomness. For a sampled index inside this set, give the analyst all replacement triples in advance. One possible prediction table evaluates the plan on the replaced word after putting back just this group's own original triple. This has the law of the second plan conditional on the index being unrefreshed. Another table ignores the current triple and uses the fully replaced plan. It has the law conditional on the index being refreshed. More precisely these equalities hold jointly with the original score, since all other inclusions are independent. Use a coin of probability $t$ for the second table. With no advice, the **prediction** bound in the proof of [equation (6)](information.md#proof-by-one-group-inversion) gives

```math
|\mathbb E F' R|\le 5\sqrt{2\gamma/t}.
```

Thus the simultaneous positive change conclusion (4) holds at $`t=150(\ln 2)\eta/\epsilon^2`$ for all sufficiently small slack in this alternative test. This estimate needs no pilot parameter. The third-bit-only test has the advantage of fixing **all** pair streams in the comparison.
