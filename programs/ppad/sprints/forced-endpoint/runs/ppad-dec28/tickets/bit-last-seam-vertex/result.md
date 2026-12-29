# How many vertex colours determine the side of one positive face?

**Partial result.** The unrestricted $`H-2`$ question remains open. With $`Q(H)`$ the worst-case deterministic price and $`a=H/4`$, $`W=H/2`$, the bounds proved here are
```math
W+3\lfloor(a-20)/5\rfloor-21\ \le\ Q(H)\ \le\ H-1 .
```
The lower bound is $`13H/20-O(1)`$. It allows arbitrary adaptation and arbitrary positions. A strategy saving the last probe in **two** batches would need at least $`H/4-15`$ reads in its first batch. [Verification and comparisons](checks.md) detail which parts are checked.

## Observation model and cancellation

Use the [parent question](https://github.com/amcnamara/research-complexity/blob/2292eda5971d24541d7d878beaebf01e55f675f3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-any-vertices/result.md) with one positive and no supplied face. On the integer square $`[0,H]^2`$, $`H=9L`$, $`8\mid L`$, $`L\ge128`$, each diagonal goes from upper left to lower right. The left edge has colour one through height three and zero thereafter. The remaining exterior is two. Of the triangles, exactly one uses all three colours, in positive cyclic order $`0,1,2`$ counterclockwise. Its interior is strictly to one side of $`x=W`$. The reader knows these conventions, pays for each vertex colour including preprocessing and must determine the side exactly. It sees no circuit.

Replace a directed colour change by its representative in $`\{-1,0,1\}`$ modulo three. Each triangle contributes three times its sign. Interior edges cancel. The exterior gives total sign one and the right half gives the **negative** upward seam sum divided by three. This proves the upper bound since the seam endpoints are known. It also shows that a cap of one positive forces the stated promise. The right signed count is already Boolean. In the parent model the remaining exact labelled-indicator degree is one when opposite completions survive on a leaf and zero when the bit is determined.

## What survives arbitrary adaptation

[Exact prices](exact.md) prove the lower bound by pairs agreeing on every query and differing only at one unread seam site. Each grid has just one positive, on opposite sides. For $`P=\lceil\log_2(H+1)\rceil`$ each uses $`O(HP)`$ bounded fan-in gates and $`O(HP\log(HP+1))`$ printed bits. This may be exponential in $P$.

The [one-way path](cone.md) leaves a choice of first stopping points. A [delayed return](bridge.md) preserves alternative stops after the first crossing becomes known. The [two directions](overlap.md) and [ordering by remaining choices](ranked.md) let earlier probes exclude some returns. [Counting each side separately](split.md) controls probes that also destroy many first crossings. [Moving both extrema](pace.md) fits more turns before exterior clearance runs out. Restricting to the options in [the final count](exact.md) gives the displayed bound.

That same restricted family together with all [collar](collar.md) examples has the **exact** adaptive price in the lower bound. Three batches suffice, although every seam vertex is necessary in one batch. The public alternatives can be distinguished at designated sites. This prevents upgrading the argument merely by exhibiting a separate pair for every pivot.

## Limits on an improvement

* The price is exactly $`H-1`$ in the [collar region](collar.md), including all positions with $`x\le3H/4-2`$, or when any [specified five-column gap](gap.md) there to the right of the seam is unavailable as specified in that result.
* Fix $`W+1\le Z`$ and $`Z+24(q+1)\le3a-2`$. Even with all other positions unrestricted, at most $q$ reads strictly between these columns force the same price by the [strip construction](tilt.md). Each choice of strip has its own adversarial execution.
* In these restrictions one can exempt off-seam reads in a final simultaneous batch. Play the adversary through previous replies and just the seam reads of that batch. Its two completions differ only on the seam, so every omitted reply is common. The addresses were fixed before those replies.
* For two batches the [first-batch count](batch.md) keeps many pivots on one transcript. A [rotated inner square](frame.md) gives the stated quarter-side requirement. With a known crossing, the [middle rectangle](middle.md) and [known return group](fans.md) give conditional prices. They cannot be added. A [public integer lift](anchor.md) can itself permit a saving on particular families.

## Beyond the path constructions

[Closed walks](winding.md) characterize feasibility on arbitrary transcripts and specify when a single answer removes a possible face. [Adding the face corners](corners.md) reduces the checks to canonical geodesics. For $q$ observations every feasible transcript with its unique positive has a witness using $`O((q+1)P)`$ gates. The extension also preserves prescribed lists with cancellations at the larger cost stated there.

[The pinned column](pins.md) shows that even an ambiguous transcript of $`H/2`$ probes, all but one off the seam, may require exactly $`2H-22`$ label changes between opposite completions. This remains possible after padding to $`H-2`$. A reader could distinguish that pair of sides by one specified extra query before padding. Existence of these transcripts does not force an arbitrary reader to incur them.

The missing implication is a common ambiguous execution through $`H-2`$ reads for **every** reader, or a reader correct on **all** valid completions. The gain for ordinary symmetric linear signed weights with free mixed outputs is **none**. Their order remains $`\sqrt n`$ in the earlier model. The argument concerns a prescribed bit under individual label access. It supplies no all-output reduction for the open alternative obligation and no complexity-class conclusion.
