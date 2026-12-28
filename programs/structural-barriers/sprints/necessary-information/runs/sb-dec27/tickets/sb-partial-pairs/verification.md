# Reproducible tests

Run both commands at the repository root with Python assertions enabled.

```sh
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/control.py
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/formal.py
```

## Price bracket and the prediction

The [forecast](prediction.md) was checkpointed and submitted for publication before testing. Its SHA-256 is `3c7157a027cfa23160014ad2609c38c58cc9666b1eb567039a9f3e8c8db2902c`. The publication queue delivered it at `d414f2dc37c1521ed8b68ac0b0407031184f11ad`. The predicted interval $`[4.13605,4.13606]`$ **fails**. Equality of the two leading prices survives.

[The control](control.py) uses exact rational signs from the [pinned logarithm bounds](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/control.py) to check $`F(1,-1/4)\lt0.285`$, $`F(1,1/10)\lt0.09`$ and both price brackets. The signs enclose $`a_V/2`$ and $`a_I/2`$ in intervals of width $`10^{-13}`$ with lower endpoints $`4.0996537743368`$ and $`4.1724557697703`$. For the visible case both scores at $`w=0.149549612556387`$ lie below their target levels at the lower count and above at the upper. Varying $w$ moves the two scores in opposite directions, which certifies the simultaneous solution. In (14) the price increases with each endpoint. Two rational square comparisons then certify

```math
4.151132558991\lt C\lt4.151132558992.
```

## Coverage, including direct disclosure

For each matching and each prefix of $r$ vertices, mark $`n/4`$ edges. Give each edge its number of endpoints in the prefix as weight. The best possible marking for that matching uses the largest weights. The direct label takes the first edges in least-unmatched order. Compare $`(r-2u)/n`$ with $u$ the number of uncovered prefix vertices. Average over the matching and then maximize over the prefix length. The table also counts the distinct direct labels, checking the floor in (19) by integer arithmetic.

| Ladders | Matchings | Direct labels | Label cap | Best marking score | Direct score |
|---:|---:|---:|---:|---:|---:|
| $4$ | $3$ | $3$ | $4$ | $`1/4`$ | $`1/4`$ |
| $8$ | $105$ | $35$ | $64$ | $`1/4`$ | $`1/4`$ |
| $12$ | $10395$ | $693$ | $1024$ | $`25/99`$ | $`25/99`$ |

These are scores in the lower bound, not finite read optima. Pointwise optimality of the direct marking even for this score would be false. For example with eight ladders take pairs $`(1,6),(2,7),(3,4),(5,8)`$ and the prefix of four. The direct marking covers two of them. Marking the third pair and one of the first two covers three.

## Testing a label with no certain partner

The second enumeration tests the [refinement argument](refinement.md) with $`p=1/4`$, $`\theta=1/8`$ and list threshold $`1/3`$. It enumerates each matching in a label cell and all assignments of its pair flips. For a given target form the signed difference of the two outside laws conditional on the target flip, after adding independent noise. Use the positive entries as the TV test. Apply the product noise matrix to this test to obtain its mean for every synthetic flip vector. Switching one coordinate before this matrix gives $`(1-2\theta)b_{ij}`$. Check (4) against the actual variance on every synthetic string, then (5) and the capture bound against the true partner, all by exact integer or rational comparisons.

The table gives mean $`t_i`$, probability a uniform row lists its actual partner, and largest list on any tested synthetic string. At four ladders every nonempty set of matchings is included. At eight ladders all $35$ direct cells are included. In the randomized test let $k$ be the number of edges crossing between the two halves. Output one with probability $`(k+1)/6`$ and zero otherwise. Both cells have full support. A final control conditions on no edges between the two halves.

| Label cell | Mean variation | Capture probability | Maximum list |
|---|---:|---:|---:|
| Four, one matching | $`3/4`$ | $1$ | $1$ |
| Four, two matchings | $`75/128`$ | $1$ | $2$ |
| Four, all matchings | $`111/256`$ | $`3/4`$ | $3$ |
| Eight, direct | $`303/512`$ | $`7/8`$ | $3$ |
| Eight, randomized zero | $`11219769/49807360`$ | $`1971/3040`$ | $6$ |
| Eight, randomized one | $`1339275/6029312`$ | $`1107/1840`$ | $6$ |
| Eight, two closed groups | $`111/256`$ | $`3/4`$ | $3$ |

The last cell has useful joint constraints even though no partner is certain. Counting only pairs forced by a label would miss this dependence. These tests address one refinement step. The iteration, asymptotic range count and use in the ladder converse are hand arguments.

## Lean

[The runner](formal.py) checks the pinned Lean 4.19.0 toolchain and all package revisions in the sibling `math` checkout, including Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. It compiles the [historical weighted Bessel lemma](https://github.com/amcnamara/research-complexity/blob/b40fa39687c000cd8f0f21051eefb8c6954ebf01/lean/ExposedFibreSquares.lean#L9) from its Git blob before [PartialPairs.lean](PartialPairs.lean). These six new declarations pass with warnings as errors. Each `#print axioms` reports `propext`, `Classical.choice` and `Quot.sound` only.

* `switchGap` computes the change through a noisy coordinate.
* `boundedList` derives the size bound from the projection moment identities by applying the historical inequality to the selected subset.
* `capture` passes from the weighted switch gap to the probability of crossing the threshold.
* `clip` checks the two cases of the clipped first-count cost in (16).
* `coverage` proves the maximum in (18) with the slack from (17).
* `deep` checks the remaining exponent and the mean-count margin for large unmarked deficits.

The formalization assumes the relevant moment, normalization and incident-count hypotheses. It does not establish the probabilistic reduction, product simulation, likelihood and interval estimates, existence of the protocols or asymptotic comparison. These and the earlier ladder results are subject to independent review.
