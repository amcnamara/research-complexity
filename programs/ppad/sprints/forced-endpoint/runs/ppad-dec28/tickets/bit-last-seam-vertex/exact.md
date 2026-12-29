# Exact adaptive price of a family with every seam pivot

Use the [fixed single-positive square](cone.md). For $`H=4a=2W`$, $`F=3a`$ and $`A=W+1`$ put
```math
T=\lfloor(a-20)/5\rfloor,\qquad K=W-7,\qquad C=3T-14.
```
A batch consists of probes whose addresses are fixed before seeing any replies in that batch. The next batch may depend on all earlier replies. Measurements are just vertex colours, with no supplied face or circuit.

Consider two public promises on the labels.

* In the **restricted family**, use the [six-layer construction](pace.md) with the following restrictions. For both first stops and all returns require the left path through $W$ to end in $`I_0=[a+4,F-4]`$. At the first stop on the left use just its prefix through $`W-1`$. For returns retain just the options with $`r\ge22`$, keeping all allowed paths for each.
* In the **union** permit either that restricted family or any [collar stop](collar.md), using the specified taper. Keep all the original collar heights. No indication is supplied of which construction was used.

**Theorem.** The exact worst-case deterministic costs on these promises are as follows.

| Promise | One batch | Fully adaptive | Batches sufficient for the adaptive price |
|---|---|---|---|
| Restricted | $`K+8T+5`$ | $`K+C`$ | Two |
| Union | $`H-1`$ | $`K+C`$ | Three |

Thus even a family with **all** the single-site opposite-side pairs required for the nonadaptive lower bound can admit a linear adaptive saving. Both promises give a lower bound of
```math
W+3\lfloor(a-20)/5\rfloor-21
```
on the unrestricted cost. This improves the [previous unrestricted count](pace.md) by five queries and retains its leading fraction $`13/20`$. Neither promise covers all valid grids.

## Lower bound with fully adaptive queries

In the [list of options](pace.md#three-options-in-each-block), the lower, first upper and second upper sequences now start at $`t=8,5,4`$ respectively. Their total size is $C$. The smallest $r$ is 23. If the selected candidate has $k$ predecessors in decreasing order of $r$, all $`C-k`$ candidates from it onwards have at most $r$ opportunities. Hence
```math
C-k\le(\lfloor r/3\rfloor-7)+(\lfloor r/5\rfloor-4)+(\lfloor(r-3)/5\rfloor-3),\qquad C+22\le r+1+k.
```
See `capacity` in [Exact.lean](Exact.lean).

Use the [six-layer proof](pace.md#charging-probes) with $`g=C`$. No geometric or spacing condition on the retained options is weakened. The middle intervals still have size greater than $C$, since $`|I_d|=2a-7-\lfloor d/2\rfloor+\lfloor d/6\rfloor`$ and $`d\le6T+11`$. The split count still costs at most 22. At commitment $`b+c\lt C`$, so at least one candidate survives. If there is no commitment, fewer than $K$ probes were made at possible left sites and we can use a surviving path with terminal in $`I_0`$ because at most seven terminal heights were dropped. The same calculation for the two stops gives identical replies through $`K+C-1`$ probes on opposite sides. This proves the lower bound already on the restricted family.

## Two batches for the restricted family

For each candidate probe the **return site at the start of its join**, at column $`A+D`$ and its specified height $`j_D`$. In the absence of a return all $C$ replies match the background. On a return, at least the candidate actually used gives a different colour. Its site is in a different band from the middle path, the jump is one or two and the join starts exactly at the pair word. This test does not have to identify the particular return.

* If all replies match, inspect $`I_0`$ on the seam. A change from $B$ occurs just on the first stop to the right, at the crossing.
* Otherwise inspect the following heights on the seam.
```math
J_*=[1,3T+1]\cup[F+6,F+5T+9].
```
A change from $B$ here occurs just on the return stop to the left, at the terminal return site. The possible sites are exactly $`J_*`$. The lower candidate at $`t=T`$ starts at one, with $`3T`$ optional increases. The upper candidate at $`D=6T+3`$ starts at $`F+6-T`$ with $T$ compulsory and $`5T+3`$ optional increases. Every intermediate count is feasible. All other candidates stay within the displayed ranges.

As $`|J_*|=8T+5\le K`$, the cost is at most $`K+C`$. A single batch can inspect both sets of seam sites. All are necessary in one batch by the two stops differing only at that site. For the first stops every terminal in $`I_0`$ occurs on a left path. For the return stops a path with $`i_d=F-4-\lfloor d/2\rfloor`$ is available throughout, so the two extreme candidates just described suffice.

## Recognizing the union

Use two of the $C$ tests first, namely the upper options with $`D=6t`$ for $`t=9,12`$. Their sites are
```math
(x,y)=(A+6t,F+6-t).
```

At each site the restricted family gives only the background $`B_{6t}(y)`$ or one above it, in lift residues before adding two. The site is strictly above the middle band. On a deeper upper return its possible switch amplitude is one, by even parity. A shallower upper join still in progress has its own return row strictly below this site, so leaves it unchanged. A lower return cannot affect it either. At its own join start it is switched by one.

For the collar, the ordinary lift $`B(y)`$ differs from $`B_{6t}(y)`$ by $`11+2t`$, congruent to two. Indeed $`B(y)=a+5-t`$ and $`B_{6t}(y)=a-6-3t`$. Neither collar site is clipped. Both heights are in the old middle band and only one can be the crossing. At least one reply thus has the third residue. This distinguishes the two promises on these sites even if the actual crossing was chosen at the other probe.

On the restricted branch complete the other $`C-2`$ tests as batch two and inspect the relevant seam sites as batch three. On the collar branch batch two uses
```math
(F+1,a),\qquad (F+2,F+1).
```
At the first, the background lift after clipping is $`-a+1`$. A lower return gives $`-a+2`$ or $`-a+3`$ and every other case keeps the original colour. At the second the clipped background is $`a-2`$. An upper return gives $`a-3`$ or $`a-4`$ and every other case keeps the original colour. Batch three can therefore read the old middle interval on a first stop or the appropriate return band otherwise. Its cost is at most $W$, with $`W+4\le K+C`$. In one batch the unrestricted seam test suffices, and every interior seam vertex is necessary by the original collar pairs. This proves all prices in the table.

## Scope and checks

The price of labelling either completion is still $`O(HP)`$ bounded fan-in gates and $`O(HP\log(HP+1))`$ printed bits with $`P=\lceil\log_2(H+1)\rceil`$. The short measurements rely on the stated public families. An arbitrary labelling can change the tested colours without changing the side.

[Replay](exact.py) checks the retained opportunities and all seam ranges. It compares the four distinguishing probes on 1,657,154 collar words including both sizes. It also checks 24 transcripts at $`H=1152,2304`$, eighteen with a return and 4,970 off-seam probes, against both completions, scanning 318,504,960 triangle positions. The restricted prices for these two sizes are 714 versus 998, and 1,464 versus 2,038, respectively, adaptive versus one batch. [Exact.lean](Exact.lean) checks the threshold on the options, capacity, ranges, prices, separation of the test sites and lift arithmetic. The global proofs above and in the linked arguments are by hand.
