# Retaining decisions without retaining their times

A time reading [costs a row prefix](time.md). The danger is spending that cost on each of $j$ choices. We avoid this using the order of **names** and the bound on the number of decisions along a **genuine** computation. We do not assume any such bound on an inconsistent collection of observations.

## Decision sources

After the fixed guess call a first-column root marked in this proof if its tag is at a select-or-skip decision of [the physical scan](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans). Both alternatives count, including a skip. This is a predicate on the existing indexed tag. More precisely, count exactly the post-guess sources whose state and scanned tuple admit more than one indexed instruction in the table. This omits any redundant deterministic sites. The tag specifies the joint instruction and thus all its read symbols. Ignore the possibility of a boundary disabling an alternative when marking a table choice. The actual move must still be legal. The setup choices are fixed through End and the stop is forced. Outside select or skip, the validation, updates, timers and holds in this implementation are deterministic.

Three facts suffice.

1. At a forced state and scanned tuple, either there is a single action on all supported readings, with no mark, or all such representatives are marked. In the latter case one observed indexed tag determines the action. Two observations at the same computed index agree on that tag by [the unit and comparison properties](time.md#compare-computed-indices).
2. Each **actual** branch, including failed selections, can encounter at most $j$ marks. On a valid frame the binary expansion of $j$ is $1y$, where $`y=f(e)f(x)1^u`$ and $`f(w)=1^{|w|}0w`$. There are at most $`|e|`$ records per selection pass and at most $`H=2^u`$ passes. Even counting the last attempt and indexing duplicate rows separately,
```math
 |e|H\le 2^{2|e|+2|x|+2}H=2^{|y|}\le j .
```
A failed parse is deterministic. This is [the original decision charge](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#upper-bound-by-conditioning-on-the-end-of-the-guess). The same bound holds on a genuine prefix including a current decision with an enabled instruction.
3. At any time before a cut at which the next action is determined on all supported readings, [the one-step proof](rows.md) propagates the true configuration invariant. We never choose a different branch for two tapes.

## An exhaustive list up to a cut

Fix a positive base $B$ as in [the cost calculation](rows.md#conditional-limits), containing a list of $q$ distinct marked $X$ names in strictly increasing observed order. Call them $`z_0,\ldots,z_{q-1}`$. We allow a distinguished further marked name with its indexed reading at time $r$ as the cut, or take $`r=s`$ with no further name. All listed names are before the cut. Assume for now **exhaustion**. In any supported extension with $B$, every marked representative strictly before the cut is one of these $q$ names.

We show that a true computation follows all $r$ rows before the cut, encountering exactly $q$ decisions in their listed order. For $`r=s`$ include the accepting stop as the last row, with no extra transition. Write $`F(i,t)`$ if there is positive support with $B$ to read time $t$ for $`z_i`$. This is a support relation on separate experiments.

* Every name has some reading before $r$. If $`F(i,t)`$ and $`l\lt i`$, add the reading for $`z_l`$ to get some $`F(l,u)`$ with $`u\lt t`$, by comparison. The reading may depend on the experiment.
* At a time $`t\lt r`$ at which the configuration is forced and a decision is compulsory, a reading of some $`z_i`$ at $t$ exists. Indeed, take a representative of time $t$ by unit mass, then apply exhaustion. Even conditional on any one $`F(l,u)`$ witness we can include such a representative at $t$. If it is $`z_l`$ we have $`u=t`$ by agreement on its path.

Induct on the number $t$ of completed rows. In addition to the [configuration invariant](rows.md#transfer-of-the-tape-assertion), keep a number $`n_t\le q`$ of decisions already used with
```math
 F(i,u)\quad\Longrightarrow\quad
 \big(i\lt n_t\ \Longleftrightarrow\ u\lt t\big). \qquad (3)
```
This holds at zero. At a deterministic unmarked tick there is no hit at $t$ and the same number works at $`t+1`$. At a compulsory decision, any hit $`F(i,t)`$ has $`i\ge n_t`$. If it had $`i\gt n_t`$, the earlier list entry $`n_t`$ could be read strictly before $t$, contradicting (3). So **every** reading at $t$ uses exactly entry $`n_t`$. This forces one indexed action. Moreover every possible reading of this particular entry is at $t$, by including a representative at $t$ alongside it as in the second bullet. Thus (3) advances with $`n_{t+1}=n_t+1`$. Apply the single-step computation assertion with the same $B$ in each case. If a necessary tag or move did not exist this would contradict positive row mass.

At $r$ any unused name would have a possible time below $r$, contradicting (3). Hence $`n_r=q`$. This argument makes no independence assumption about the orders or the times. In particular, (3) does not follow from the possibility of reading a prescribed time for a name once and then dropping that reading.

## Why an exhaustive list fits

Keep the initial vertical path from the time argument fixed. Suppose $`j+1`$ distinct marked $X$ names have a joint positive reading with that path. They are strictly ordered by the first-column unit property. **Read the time only of the last one.** Choose the least possible such time $r$ over all these experiments with the fixed initial path, varying the names, their answers and that one time reading. Retain one witness including the path measuring $r$.

The first $j$ names exhaust the marked representatives strictly before this cut. For if a different one occurred there, use these $j$ and that one as a new list of $`j+1`$. Read the time of the last of this new list, with the old cut still present. It is strictly less than $r$. Restrict to the fixed initial path, the new list and the new last reading. This is a positive certificate contradicting minimality. The old cut was only needed to compare the two endpoint readings. The earlier names need no numerical times.

Apply the preceding induction with $`q=j`$. All $j$ listed decisions occur on a genuine prefix before $r$. The genuine state and reads at $r$ are forced as well, by the update from the preceding row or by initialization. The retained mark at $r$ gives an enabled decision on that same prefix. This contradicts fact 2. Thus no such tuple of $`j+1`$ exists. In particular the reasoning did not use the true-machine bound to bound an unsupported collection of local decisions before proving exhaustion.

Now retain a longest jointly supported list of distinct marked first-column names with the fixed initial path. The empty list is allowed and it is enough to maximize over sizes up to $j$. This list exhausts the entire run by maximality and the preceding exclusion. Apply the induction with $`r=s`$ to obtain an actual accepting history.

The persistent base uses at most $`j+2`$ initial path names, $`j+1`$ marked names and $`J+1`$ names for the optional last reading, within $`4(J+1)`$ for $`J=j+2`$. Temporary additions for testing maximality, comparing a pair of readings, and the numerical induction all fit [the remaining allowance](rows.md#cost-check). All selections among positive supports are existence arguments over finite sets. They assert no time cost for finding such a list.

## Formal boundary

[Decisions.lean](Decisions.lean) proves (3), exact use of the list at the cut, and the least-endpoint exclusion with an abstract local interface. In `Prefix`, `hit` is $F$, `good` is the true simulation invariant with the indicated number of decisions already taken, and `step` separates a quiet tick from a compulsory one. The latter uses the pair-extension property and requires advancement once all possible hits at this tick identify the next entry. The proof supplies that uniqueness. In `excludeExcess` the hypothesis `extend` is the passage from a least endpoint to the exhaustive-list interface with an impossible final invariant, established above. The interpretation by named balls, the indexed tape induction and the genuine decision bound are hand arguments.
