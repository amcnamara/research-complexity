# Stored functions of neighboring literals

The [single-cut result](edges.md) also covers a local computed summary at **every** stored cell. Fix one designated cut per comparison input, including the case of marker arrival, and retain the common literal pins, with no further constraint on the comparison slice. Use the same placements and orientations of the rows. At a cell assigned logical position $x$ allow **any function** into the work alphabet of the mask bits in the same row from $x-r$ through $x+r$ cyclically, where

```math
w=Q/4096,\qquad r=\lfloor w/2^{16}\rfloor .
```

The function can keep the literal and a tag, or lose the literal entirely. It may differ at every position and in every copy. As in [condition 3](trace.md#what-counts-as-an-eligible-cut), the target's description must hold on **all** comparison inputs at their one designated configuration. That includes the state, relative placements, functions applied to the comparison word and initially used exterior. A target-dependent function valid only on the target is insufficient.

With these changes the absolute upper count of $`2^{M-Z/32}`$ for failures of [the heavy-edge bound (6)](edges.md) still holds. So does the separate count for insufficient total movement with arbitrary finite copying.

## Preserve the data seen by each block

For (6), first group by the names, profile and pins. From the group choose the two extreme runs as in [the common representation argument](edges.md#two-extreme-runs-determine-a-common-representation). Use their functions on the respective half-lines. At every position scanned in the group this description predicts the actual initial symbol on **every** comparison input, since those extreme targets supply it on the same designated cuts. For the total-movement version use the common scanned interval and one member's interpretation there. There is no cost for describing the function tables. Keep all the shift, history and retained-block choices of the respective proof.

Before mixing, fix in addition the first and last $r$ bits of **each logical block** of the chosen cyclic grid, by taking the most frequent joint assignment. The loss in log size is at most

```math
2r\,kQ/w\le 68Z/2^{16}\lt Z/512 .
```

It is paid once even with many copies. Thus a putative large group still has log size at least
$`M-(1/16+1/32+2/512)Z\gt M-Z/5`$
after fixing the retained blocks and these boundary bits.

In a product mixture, the window for a cell of a block lies inside that block and the fixed ends of the two adjacent blocks. This holds through the cyclic wrap and for reversed strips. On a substituted block it therefore agrees with the entire window of the donor, and on retained blocks with the reference. The common functions give the same initial symbols as in those runs wherever the replay inspects them. Blocks cut at the origin of the two half-lines are retained in the two-extreme construction. The exterior was already fixed on the reference path. The [visit induction](trace.md#why-a-large-group-would-reject-a-product) now applies without change. The deficit bound again supplies a [positive mixture](pieces.md), a contradiction.

This extension uses a single cut per word. The [sample argument for varying cut indices](anchors.md) only guarantees coverage of individual bit values. It need not cover all windows. A separately chosen arbitrary function of the entire input in just one cell can encode the [unrestricted verdict bit](limits.md#one-unconstrained-bit-can-defeat-the-assertion).

[seams.py](seams.py) checked all difference masks at all shifts on three small cyclic grids. Fixing both ends gave 272 agreements and no failure. Fixing only one end gave 560 failures of the window condition. It also checked the two-extreme cover on 6,561 families of four scanned intervals and the two numerical margins. [Span.lean](Span.lean) concerns constants and one-bit functions. The window extension here is a hand proof.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool
python3 -B "$d/seams.py"
```
