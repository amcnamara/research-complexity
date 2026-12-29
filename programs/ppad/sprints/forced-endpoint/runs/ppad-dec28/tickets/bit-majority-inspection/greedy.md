# From a finite list of boards to a verified sign

Fix the public dimensions and the [signed box conventions](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/result.md#question-and-conventions). Suppose a known list of at most $`2^B`$ possibilities covers the actual board or its observable edge data. The list can contain repetitions. Here $B$ is a nonnegative integer. Computation between observations is unbounded. We need no efficient method for listing the possibilities. The observation schedule depends only on the surviving list and previous replies.

## A test with four ports

Assume that a candidate specifies unit currents with values $`-1,0,1`$ on the sides of the boxes. The two views of a shared edge have opposite signs. Fixed boundary data supply net inward current one. Each box has at most four incident edges, and the box's actual charge on the candidate equals the sum of its inward currents. For every shared side a specified vertex label reveals its current in a fixed orientation in one query. At the two ends of an edge use the same query and opposite signs. These hypotheses are checked for the [published layout](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/layout.md) below.

**Claim.** At most $`2B+4`$ vertex queries suffice to identify a charged box on any board satisfying the four-port hypotheses whose actual edge data are covered by the list. For a test that remains sound on **every** promised board, spend an additional $`4S`$ observations to check the indicated box directly. If the list fails, allow rejection on both proposed sides. Thus the test needs no word on the covered family, and never accepts a wrong bit on a promised board outside it.

Use one plurality prediction per shared edge, breaking ties in its fixed orientation. Even if no candidate realizes all these choices, they give opposite inward signs on the two sides of every internal edge. Summing across boxes gives one. Choose a box with nonzero predicted sum. There is no need for the predictions to have sign agreement, to meet a radius bound or even to arise from a labeller.

A round starts with $C$ candidates, counting multiplicity. Freeze the predictions at this box. Among its untested incident edges choose one on which the **largest number of still consistent candidates** disagree with the frozen value. Query it, discard inconsistent candidates, and repeat this selection on the remaining edges if the answer matches. At the first mismatch restart from the surviving list with new plurality predictions. Treat fixed edges as known. If all answers match, the selected box is the proposed witness.

Suppose the round fails on its $k$-th query, with $F$ survivors. Two inequalities hold.

1. $`2F\le C`$. At the start of the round the class giving the actual reply was no larger than the class voting for the frozen prediction. These two classes are disjoint. Every survivor belongs to the first.
2. $`kF\le C`$. At each of the first $`k-1`$ steps the eventually failed test is still pending, with at least $F$ disagreements. The greedy choice therefore removes at least $F$ on each of those successful checks. These removals and the final survivors are disjoint.

For $`1\le k\le4`$ we have $`2^k\le\max(2,k)^2`$, hence

```math
 2^k F^2 \le C^2.
```

Multiply over failed rounds. If they spent $p$ probes and at least one candidate remains, then $`2^p\le 2^{2B}`$. A final round needs at most four probes. If the candidate set becomes empty reject immediately. This last possibility also costs at most four after the preceding successful restarts. The test therefore stops within its stated budget even on data outside the list.

**Why update the order.** In ten candidates let three tests disagree with the frozen predictions on the same four candidates, and a fourth on three different candidates. A static decreasing order could leave three survivors after a mismatch on the fourth probe. The desired inequality would read $`16\cdot9\le100`$, which is false. After one success on a repeated set its other copies exclude nothing. The updated order next tries the disjoint set. This is a local test of the argument for a round.

## Authenticating the result

Always compute the proposed box's actual counterclockwise perimeter sum with weight $`+1`$ on $`01`$, $`-1`$ on $`10`$ and zero otherwise. Shared unit edges inside cancel, so this sum equals the total face sign in the box. Reject on zero. If nonzero, accept only the proposed bit equal to the right-half indicator XOR the negative-sign indicator of this charge.

Indeed the exterior gives one. For right total $d$, left total is $`1-d`$. In either half sign agreement implies a nonzero box charge has the sign of that total. A positive right charge or a negative left charge gives bit one, and conversely a negative right charge or positive left charge gives zero. Integrality handles the two closest thresholds. In particular a charged left box precludes $`d=1`$. A supplied face in a neutral box is immaterial. The check never needs to decide whether the board was in the list. It places no requirements on answers outside the original promise.

## Application to the stretched layout

Remove the public two-box bottom inlet rectangle from [the earlier layout](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/layout.md#what-stays-public-and-what-varies). It contributes zero charge. Its top port is a single incoming unit for the remaining boxes. All other exterior currents are zero. The spared pair has a blank perimeter, so its box has zero current.

For each remaining shared side the only possible binary pair is at offsets $`17,18`$ in increasing coordinate order. No port gives $2$ at both offsets. A used side has $`01`$ counterclockwise at the receiver, $`10`$ at the sender. Hence the label at offset $`17`$ suffices in the specified orientation. On a south or east side $0$ means positive inward and $1$ means negative. On a north or west side these meanings reverse. This applies to [crossings and terminals](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/layout.md#graph-and-placement) as well as ordinary transits. The current sum at every box gives exactly the required charge. A general printed input need not use this convention, which explains the final direct audit.

## Without the four-port format

On any fixed exterior with a list of at most $`2^B`$ whole vertex tables, predict the plurality **label** independently at each vertex. The hypothetical board still has a box with nonzero charge. Its $`b=4S`$ perimeter vertices now serve as the tests, with the same greedy order and frozen predictions. The two counting inequalities hold unchanged. Thus

```math
 \alpha_b=\max_{1\le k\le b}\frac{k}{\log_2(\max(2,k))}
```

gives a cap of $`\lfloor\alpha_b B\rfloor+b`$ probes. The last successful round already verifies the perimeter. Since $`x/\log x`$ increases for $`x\ge3`$ and $`b\ge4`$, $`\alpha_b=b/\log_2 b`$. For $`S=36`$ the coefficient is less than $`21`$. Compare the [earlier plurality argument](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/result.md#why-arbitrary-label-trees-do-not-settle-the-printed-question) and [Littlestone, 1988, pp. 289–290](https://ai.stanford.edu/~pabbeel/depth_qual/littlestone1988.pdf#page=6). Here a failed prediction has a variable probe cost, and the order of checks controls the decrease of the surviving set.

## Checks

[Greedy.lean](Greedy.lean) proves the two set inequalities, the four-test squared inequality and the accumulated bound. In its residual lemma the last step counts the hypothetical deletion on a match, which includes the actual survivors on the mismatch. The four axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The conservation argument and the identification of the measured port remain hand proofs.

[ports.py](ports.py) checks 150,855 families of four tests, comprising all nonempty binary subsets and all triples of distinct ternary patterns. The rank-four fraction reaches one quarter. It also checks the stale-order failure. It reconstructs eight small arrays using [the pinned routing tests](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/routes.py), computing observed ports from actual vertex labels. Across those arrays it uses 62 port observations, 16 restarts and 1,152 final perimeter observations. A lone offset marking on a blank perimeter illustrates why the one-label prediction cannot authenticate a general box.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-majority-inspection
python3 -B "$ticket/ports.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Greedy.lean"
)
```
