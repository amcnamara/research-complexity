# Common departures under simultaneous changes of many prefix sets

**Supervisor candidate for [update](../../../../../OBLIGATIONS.md) · 27 December 2026.** The [retained-site refinement](../tickets/tape2-prefix-rectangle/sites.md) compares a planted YES with every alternative on **one** batch of prefix positions. Its [parent rectangle](../tickets/tape2-prefix-rectangle/rectangle.md) permits arbitrary simultaneous choices across batches for clipped motion. Conditional on those proofs, a constant fraction of the batches suffice to get **both** conclusions together. The point is that a tile may appear in many early histories but has just one final owner.

## Statement

Use the precise [parameters and conventions](../tickets/tape2-prefix-rectangle/rectangle.md#quantifiers-and-stronger-form) of `eeed212cfc088cb522b38cfd427e1ff536533cb7`. In particular, $`B=S\lfloor\log_2 S\rfloor`$, $`K=2^{\lfloor(\log_2 S)/16\rfloor}`$, $`R=32K^4`$, $`D=N/R`$ and $`S=\lfloor N^\mu\rfloor`$ for fixed rational $`0\lt\mu\lt1/8`$. Fix the exact deterministic decider, linear cap $`A_0 N`$, source parameter $`\epsilon`$ and constant $`a\gt0`$ of the rectangle. Use the original field seed. Outside mass $`2^{-\Omega(B)}`$, take any experiment, payload and selection with prefix moves within the cap. Fix integral targets $`r_T\ge0`$ for the $`K`$ displayed matches with $`\sum_T r_T\le cDB`$ for sufficiently small fixed $`c`$.

There are $`m=\Omega(D/B)`$ disjoint batches of prefix positions. On each, keep the original or choose one of at least $`\lceil2^{aB}\rceil`$ alternatives independently. Each batch covers $`O(RB)`$ input positions in $`O(R)`$ ranges. Every nontrivial mixture excludes **every** YES ending. Earlier moves, steps, extremes, cut head and control are unchanged. For each displayed matching suffix $`T`$ the following hold.

* A single ordered list of $`r_T`$ later unit departures from sites nonblank at the cut, at most $`B`$ per site, occurs on the original and **all** mixtures. Their cut symbols agree there. The list may depend on $`T`$. The clipped old-edge conclusion also survives.
* For the equal targets $`r_T=\lfloor cDB/K\rfloor`$, every run retains $`\Omega(D)`$ nonblank sites throughout its first $`r_T`$ later moves, including stationary steps before that endpoint. Departures in the list may occur later.

There are $`2^{\Omega(D)}`$ different negatives even for one suffix. This large family can use $`O(N)`$ input positions in total. Restricting to any $`s`$ selected batches gives at least $`2^{aBs}`$ distinct negatives within $`O(sRB)`$ changes for $`1\le s\le m`$. In particular one still gets the original nearby alternative at $`s=1`$. The law of these modifications can depend on the decider, row and targets. The result does not prescribe an incorrect selector.

## Selecting batches

Use the construction with three observations in [sites.md](../tickets/tape2-prefix-rectangle/sites.md). Shrink $`c`$ if needed to stay within the [original occupancy interval](../tickets/tape2-prefix-compress/timing.md#simultaneous-retention). Let its lower bound be $`\kappa D`$. Take $`M=\Theta(D/B)`$ disjoint batches from the construction. For batch $`j`$ let $`V_j`$ contain the whole tiles whose final prefix portions it owns. These sets are disjoint. Earlier portions in other tiles end at matched snapshots. Only a final owner may change a tile's contents at the cut or supply later fragments there. Tiles with no representative remain on the reference. By (8) of sites.md the tiles meeting the selected slice number at most $`C_* D/B`$, and their widths are $`O(B)`$. Thus $`\sum_j |V_j|\le C D`$ for a fixed $`C`$. Counting every earlier visit as a separate affected tile would lose this estimate.

For each column take the reference list through the first $`2r_T`$ clipped departures from cut-nonblank sites, using only the first $`B`$ from each. The parent early-verdict contradiction guarantees attainment. A zero target uses the empty list. Put $`w_{Tj}`$ equal to the number of these departures originating in $`V_j`$. Disjoint final ownership gives $`\sum_j w_{Tj}\le 2r_T`$, regardless of the total length of the future.

First retain the $`\lfloor\alpha M\rfloor`$ shortest sets by $`|V_j|`$, where $`0\lt\alpha\le1`$ and $`\alpha C\le\kappa/2`$. By averaging their total length is at most $`\kappa D/2`$. Write $`m_0`$ for their number. The following argument halves every row sum while keeping nearly half the batches.

1. Encode any subset by its size and its $`K`$ sums of weights, in fixed fields. It costs at most
```math
d=\lceil\log_2(M+1)\rceil+
\sum_T\lceil\log_2(2r_T+1)\rceil
=O(n(K+1))=o(D/B).
```
   Indeed $`n K B/D=O(n S^{21/16}\log S/N)=o(1)`$. No subset names or histories are encoded. This count is used only to prove existence.
2. While more than $`d`$ batches remain, two different subsets of the remainder have the same encoding. Cancel their intersection. Both differences are nonempty and equally large, with identical sums **on every column**. Place one on the left and the other on the right, then remove both from consideration.
3. The accumulated left and right collections still agree in size and every sum. Discard the at most $`d`$ unpaired batches. The left collection $`J`$ has size at least $`(m_0-d)/2`$ and satisfies $`\sum_{j\in J} w_{Tj}\le r_T`$ for every $`T`$.

This choice uses the reference paths only. Keep the right collection and the remainder unchanged. On each column delete departures in $`\bigcup_{j\in J}V_j`$ from the reference list. At least $`r_T`$ entries survive. For every simultaneous choice on $`J`$, the parent exchange supplies the same off-union cut contents and the same subsequent off-union steps in order through the final join. In particular a crossing into a replaced tile counts at its departure site. Unequal durations inside a replaced tile do not affect the list. For occupancy, during a substituted visit use the reference at entry for the other tiles. The ordinary join has precisely $`r_T`$ actual moves on each side. Removing the entire union loses at most $`\kappa D/2`$ occupied sites at any instant up to this join. The parent disjoint forbidden projections still distinguish the choices and exclude every positive completion. No extra exceptional seeds were used.

**Limits.** Splitting the description allowance equally over any prescribed $`s'`$ columns and giving the rest zero yields $`\Omega(DB/s')`$ on each selected rejection. In particular one chosen column gets $`\Omega(DB)`$. Choosing different targets may change the entire family. The construction does not give this larger bound on all $`K`$ columns at once. The [actual crossing obstruction](../tickets/tape2-prefix-rectangle/ports.md) still applies.

## Checks

[SharedBatches.lean](SharedBatches.lean) proves the simultaneous size and weight bounds given a disjoint equal-sum split for every sufficiently large remainder, and the final subtraction. It uses `propext` and `Quot.sound`. The encoding argument, final ownership, external replay, constants and asymptotics are hand proofs. [shared_batches.py](shared_batches.py) tested 140 finite arrays, including zero columns and single large weights. All retained a nonempty set. Among ordered pairs of two-coordinate vectors with entries from zero through four, 60 equal-total matches fail a coordinate test. These tests do not verify the parent machine construction. From the repository root run

```sh
p=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports
python3 -B "$p/shared_batches.py"
file="$`PWD/`$p/SharedBatches.lean"
(cd lean && "$`HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "`$file")
```
