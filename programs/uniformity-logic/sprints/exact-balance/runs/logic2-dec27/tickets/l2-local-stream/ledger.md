# An unordered list and a signed count

LOCAL · realization · lemma for the [named tie laws](https://github.com/amcnamara/research-complexity/blob/f84125c135d193215320ff0b55f9d78dd8c505dd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-ties/ties.md)

At a simulated move one would like to know which bits leave the live word. Reading every name with an order key can exceed the budget. The following argument charges a short observation **per change**, then compares just one extra slot at a time. The live count need never be an integer under the unconditioned law.

## Hypotheses

Keep a positive setup transcript as in [the time proof](https://github.com/amcnamara/research-complexity/blob/f84125c135d193215320ff0b55f9d78dd8c505dd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-ties/timer.md#time-on-an-ordinary-first-column). The sole isolate, fixed winners, simultaneous graph extension for the named induced balls, row ties alone and full conditional integer inventory are unchanged. A time is inspected by summing over first-column roots $z$ with their measured index $u$. Use unit mass even after any auxiliary readings in budget. Include a time reading once in a joint experiment within the row. Use $s$ rows numbered from zero.

Select certain first-column occurrences, called switches. Membership can be read with no time index, by at most $g$ ordinary names including $z$. A short witness there certifies an integer $w$ and a bit $f$ at cost at most $g$ names **in total**. This may require choosing auxiliary names in the same row. Assume the following properties.

1. Every supported switch extends to such a positive witness even with a retained list of up to $H$ other witnesses. The readings used to supply this extension may cost more than $g$. Only the certifying subtuple must be kept. When a switch occurs in a measured row one can evaluate $w,f$ there by a normalized experiment, agreeing with every retained witness for this switch. On every such evaluation $`w\equiv f\bmod 2`$.
2. Under every additional positive conditioning $E$ by at most $`g(H+1)`$ names, write $`p_u`$ for the probability of a switch in the time experiment and $`W_u,F_u`$ for its expected $w,f$, taken as zero elsewhere. Suppose
```math
 \sum_{u=0}^{s-1}p_u\le H,\qquad
 \sum_{u=0}^{s-1}F_u=1,\qquad
 \sum_{u=0}^{s-1}W_u=0 . \qquad (1)
```
The cost beyond setup and $E$ to prove and use these statements is a further simultaneous allowance $Q$. Include a disputed extra switch, the auxiliary extensions and time readings in $Q$.

**Conclusion.** These hypotheses are inconsistent at level covering setup, $g(H+1)$ and $Q$. The number of time experiments and the number of terms in any one expected count do not multiply this level.

## Proof

Take any retained list of distinct switch names with joint witnesses and fix the entire positive answer on its union. For each listed name separately, reading its horizontal timer prefix is an ordinary adaptive experiment. Its measured indices have total probability one. At each time the distinct listed names give disjoint contributions to the unit first-column sum. In particular their sum over all times is the length of the list and is at most the first sum in (1) **at this conditioning**. There is no positive list of length $H+1$.

Choose a longest positive list up to this cap and use its whole answer as $E$. A further switch occurring with positive mass at any one measured time would, if new, give a longer list. Extend it to its short witness, then project away the time and the other auxiliary probes. Thus all switch mass must use the listed names. A listed name has its certified values under every measured refinement, even if its time is ambiguous. Summing first over the possible times of each such name gives
```math
 \sum_u F_u=\sum_{z\ {\rm listed}}f(z),\qquad
 \sum_u W_u=\sum_{z\ {\rm listed}}w(z).
```
Reduction of the **right** sides modulo two contradicts (1). This argument does not take a congruence of probabilities. It needs no joint measurement of the listed times and no assumption of a hidden path realizing the list.

## Application to the bad stream

Use the [fixed bad mode](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/streams.md#a-single-fixed-table) with $D$ colours. A switch is the cut from old to new just before cleaning the old buffer on a validated move. Let $f$ indicate the first write. Use the following charges, including the actual subset on each move.

| Move | $w$ |
| --- | --- |
| Start, Return, Reset, Finish | Zero |
| Write | Number of ones appended |
| Read | Negative of the number of ones consumed |

The table tests give the required congruence. In particular, an idle head seeing a one on Read contributes **zero**. No matching schedule between writes and reads is imposed. To prove (1) it suffices to count completed moves against the inclusive tally, telescope the indicator of having made the first write, and telescope the live count from empty to empty.

In a row before reads begin, count every stored one. In the reading phase count those at or to the right of the simulated head **within its own tape**. Use the old buffer while making the new one and the new one from the cut onwards. On a switch row inspect both. If the cut is the edge from time $u$ to time $u+1$, the contribution to the expected difference must be $`W_u`$. In particular the change from the full word to the unread suffix at Reset is zero, since the sole position omitted on each tape is the delimiter. Finish must have no unread bit beyond any blank. These are substantive layout and support requirements for using the lemma.

The expected live count can be formed by summing over a *single* additional slot on one tape, with actual order comparisons to a bounded number of anchors. The weights for the whole list, in contrast, must be certified cheaply without those comparisons. The distinction makes a difference when the strip cost per ordered site grows with the side. A bound just on genuine accepting computations would also be insufficient. The first inequality in (1) must apply to the conditioned laws themselves.
