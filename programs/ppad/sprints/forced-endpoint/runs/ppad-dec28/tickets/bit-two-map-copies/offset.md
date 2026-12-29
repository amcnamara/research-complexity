# Retaining the smaller crossing offset

This optional variant of [the construction](construction.md) gives the count rule in [the wider one-copy layout](../bit-no-detours/construction.md#1-put-all-corrections-on-one-edge) at `7c369a26f6c1c6dd1ddfa7000a63e0a20b7c1e8a`. It uses the same bounds on vertex width, print length, per-map copies and worst stretch. Write $`h=2^{m-1}`$ and set

```math
      l=\min(2,m-1),\qquad D=h-h/2^l .
```

We obtain $`(D+\delta,D)`$ for all valid descriptions. The only difference to the labelled paths is the colour of some pulse vertices.

## Read two names as parameters instead

Remove both name positions of the predecessor colour record from the two physical gather arrays, meaning that the corresponding raw reply entries and all their change tests are omitted. Put the bits of those two old names in the ordinary global table parameters, with one positive copy in the successor overall. At a logical label, implement **just those** argument readings on a known operand by balanced multiplexers. Selecting the row of a vector of length $`2^w`$ by an index of $w$ bits takes $`O(2^w)=O(m)`$ gates in $`O(\log(m+1))`$ depth. This is in the stored large circuit, never a single move of the final maps. The number of calls in a single template is constant.

All declarations and comparisons in [Section 4](construction.md#4-giving-a-change-of-operands-a-local-proof) use only the remaining raw positions. When a check needs an omitted old response it uses the declared **operand** and the two parameter names in that same computation. Recover previous operands by the unchanged pointwise rules. This works also for the check on the fine side of a refinement. No instruction needs an omitted raw read inside a guarded change. All other names are still printed exactly once per map.

## Decide which pulses fire

Inside the label circuit select $l$ distinct suffix positions, taking the suffix names in that predecessor record first in their given order, skipping repeats, then the first $l$ suffix positions as fillers and stopping when full. Mark the selected coordinates in a mask $K$ of length $m$. The constant number of one-hot decodings and binary comparisons fits linear size and logarithmic depth. A blue label $x$ is eligible when it is one on at least one marked coordinate. Exactly $D$ labels are eligible. On an ineligible word the predecessor colour record sees the same inputs as at zero, so its output is zero by source validity. In particular every hit is eligible.

Keep the partition and all visit rules. At an open miss replace the red pulse vertex by one of colour equal to eligibility. At a vetoed block the old common trace can include the eligibility row for all $B$ words. To form it use the already computed fixed high word $H$ and take the OR of $`H\land K`$ across the coordinates. Apply the block permutation to $K$ to identify which of the $k$ free bits are selected. For each index OR the fixed contribution with its selected free digits. This costs another $`O(m+kB)`$ gates and $`O(\log(m+1))`$ depth, including the permutation.

Use the [rotating row implementation](../bit-no-detours/construction.md#3-a-diagram-with-bounded-input-tests-and-moves) at the same pin. Retain the full trace, load the row in its initial order at either entrance, read the first bit for a pulse and rotate left on return to blue. In reverse rotate right and use the old last bit for the preceding pulse. After $B$ pulses the row is back in its initial order. Each row bit at each fixed cursor position has its own conditional equality test against the appropriate full-trace bit. Test the pulse colour against the first bit and keep the blue positions blue. There are $`O(B^2)=O(m)`$ tests of bounded support. The two entry and exit rules use only the two end bits of the unary cursor. Thus there is no free choice of a row on a partial passage.

There are now $`D-d`$ red pulses. Each makes one crossing of each sign, giving the displayed counts. In particular at width one $`D=0`$ and no correction fires. This variant keeps the matchings, all incidence statements and the same stretch. Its signed matrix has absolute sum and rational rank $`2D+\delta`$ by the same matching argument.

## Replay

[offset.py](offset.py) checks 54,473 individual eligibility positions with both choices of name unrestricted, including repeats and the colour position. It replays the smaller count rule on 3,109 graph examples through width eight, including 348 mixed cases, using [the diagram check](lanes.py). The proof of the parameter substitution and the size bounds is by hand.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-map-copies/offset.py
```
