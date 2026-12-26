# Random inspection can reverse every actual reset

**NATIVE · candidate counterexample.** The proposed universal lower bound fails at fixed polynomial agreement price. With the [assigned split witness](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/split.md) given, a deterministic increasing integer score is readable with at least $`3/4`$ success on **every fixed graph** of every designated set. It uses at most 1,250 names per draw. For every actual terminal no $X$ and following initial yes $Y$ in the assigned coupling, and every two vertex permutations,
```math
s(\sigma X)-s(\tau Y)=-1 .
```
Thus the signed mean loss is also $`-1`$ whenever there is at least one reset. This is below $`(1-\eta)q`$ for every fixed $`0\lt\eta\lt1`$. The agreement price can be exactly the same upper bound as for the designated old levels. This conclusion holds for all sufficiently large orders at any fixed integer $`p\gt4`$.

## Why the deterministic argument fails

On the designated set $`\mathcal C_{v_i}`$ the old orbit vector is constant at $`v_i`$. The new score has just two possible labels there. The auxiliary matching graphs occur on a low density layer, at most $`9/25`$. The endpoint graphs and the code graphs have density at least $`11/25`$. Assign them **the same second label** for this index. Counting edges in 625 independent pairs distinguishes the two labels at threshold $`2/5`$, using at most $`\lfloor V/16384000\rfloor`$ names eventually. The score is defined on the whole cube before drawing any samples.

The [actual batch comparisons](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#many-forward-pairs-between-control-changes) lie strictly inside the gap between the two endpoint weight intervals. This uses the weights of **all** rows. No observation promise applies there. We can reorder the endpoint labels, put the actual comparisons in between, and separate the two signs on each reset. In the parent proof the low graph preserving one deterministic transcript can depend on that tree. For a randomized reader, this does not exhibit a single graph on which a large probability of trees fails.

## Which resources are paid?

Write $`N=\binom V2`$, $`R=\log_2 N`$, $`K=\lfloor N/R\rfloor`$ and $`H=\lfloor K/3\rfloor`$. All prices count binary positive gates separately per matching projection and level, with free constants, fan-out and wires. No cut cost was imposed on the selected score in the question.

| Construction | Available levels | Positive cuts | Agreement and actual loss |
|---|---|---|---|
| [Place each code at its endpoint weight, then split a tie](counterexample.md) | $`O(N)`$ | Polynomial | One fixed polynomial price, loss $`-1`$ |
| [Use the answer within three other regions](price.md) | $`2H+6\le K`$ | Unpriced | At most the old designated price, loss $`-1`$ |
| [Insert a supplied common rank](capacity.md) of $L$ values | $`2H+3L`$ | Polynomial if supplied | Maximum of the two test prices, preserving every actual difference of the supplied rank |

The second construction works at **every** cap $`N^A`$ covering $`P_{\rm sep}`$, the maximum minimum price on the two parts of each designated promise separately. This includes all sufficiently large fixed degrees. No extra agreement gate is charged. [The arbitrary-cap comparison](local.md) shows that at any cap, if separate local scores can be read in $`b_{\rm part}`$ names, then $`3b_{\rm part}+5000`$ names suffice for loss $`-1`$ at the same price. This stays within the original limit whenever that expression fits. We do not assert feasibility at every smaller prescribed degree such as $`A=1`$.

## How much randomness matters?

* [Two-label scores](support.md) require and admit $`\Theta((V/t)^2)`$ deterministic trees in the support for $`1250\le t\le\lfloor V/16384000\rfloor`$ names per draw. This gives a constant number of fair bits at the stated linear budget. The lower bound fixes a single low graph agreeing with a high graph on a whole subfamily's observations. It permits adaptive queries. For arbitrary outputs, a subfamily of mass above $`2/3`$ whose **combined name use** fits the deterministic budget makes the corresponding index good for the [supervisor's deterministic obstruction](https://github.com/amcnamara/research-complexity/blob/45b48ca4fd46985f72f7d6492dd0e67b90b316d3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-182217-alignment.md#how-many-old-values-can-still-admit-a-decision-tree).
* [Arbitrary increasing scores](incidence.md) of polynomial span satisfy a stronger restricted bound for $`1250\le t=o(V/R)`$. Suppose each name is queried with probability at most $`Bt/V`$ on every labelled actual endpoint, with $B$ fixed. To reach mean loss at most $`(1-\eta)q`$, at least $`\lfloor H/4\rfloor`$ indices must use $`\Omega_B((V/t)^2)`$ trees. That order is achievable by the counterexample at fixed sufficiently large price with a fixed $B$. The proof tolerates observations touching all the names, provided their union has sufficiently small maximum degree after dropping a small amount of probability. This extra condition is absent from the ticket.

## Consequence for the proof obligation

The [native obligation](../../../../../../OBLIGATIONS.md) remains open as a budget question. This result separates deterministic from bounded-error observation of a specific old rank. It changes neither the native graph model nor the forward hard-law requirement. In particular it makes no lower-bound claim for the separate K3 target.

At $`O(N/R)`$ levels **and** polynomial positive cuts, (8) shows that observation on these designated promises can be imposed while retaining any supplied rank's actual behavior up to a translation of its scores. This allows a fixed change of the level coefficient. A low-loss common rank for general logarithmic source gaps has not been obtained. The [remaining implication](capacity.md#the-unrestricted-implication-still-needed) requires constants uniform before choosing the length coefficient.

A useful next test would be to control the information available **on the actual endpoints**. For a rank of polynomial span, suppose a single reader with $`t=o(V/R)`$ names and identical supplied data on paired endpoints recovers their scores with pointwise probability at least $`2/3`$. Apply the repeated vote in (11) directly to those scores. Its error tends to zero faster than any inverse polynomial and the coupled output laws agree, giving orbit mean difference $`o(1)`$. The actual old scores reveal the mask direction there. A justification of the identical-data premise, or a bound on how much that input can affect the output, would therefore be essential. The observation promises here cannot supply it.

[Proof dependencies, original sources, finite checks and precise Lean coverage](verification.md) give the replay. Independent verification and priority are open.
