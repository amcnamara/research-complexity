# Moving the same closing information across list selection

Closing both rows saves a positive fraction of the leading cost. Which feature of the closure matters? Two additional controls isolate it. They use the [same model](prediction.md) including the maximum path charge unless expressly changed. Write $`K_{\rm o}`$ for the [open threshold](https://github.com/amcnamara/research-complexity/blob/a9d740bec439c4fb971e64123040d2c3f85c67df/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-ladder-menu/scale.md#setting-the-exponents), and $K$ for the [circular threshold](scale.md#the-coefficient). The prices below are per site with $n$ tending to infinity first.

| Closing edges between columns $B$ and one | Price to bounded additive error | Leading coefficient |
|---|---:|---:|
| None | $`K_{\rm o}/2`$ | $`4.318476\ldots`$ |
| Both on the second list only | $`K_{\rm o}/2`$ | $`4.318476\ldots`$ |
| Just the top on the first list only | $`K/2`$ | $`4.099653\ldots`$ |
| Both on either list | $`K/2`$ | $`4.099653\ldots`$ |

The [open result](https://github.com/amcnamara/research-complexity/blob/a9d740bec439c4fb971e64123040d2c3f85c67df/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-ladder-menu/return.md) is the earlier author control at `a9d740bec439c4fb971e64123040d2c3f85c67df`. The two intermediate rows are deductions after the [forecast](prediction.md). The timing change is entirely at the observer. No closing bit is sent outside the report.

## A single closing measurement type in the first list

Use the [procedure](construction.md) on paths partitioning just the first $`B-1`$ crossings, with strong boundary rungs including the first and last columns. Read the closing top parity with a strong vote in the first list. It gives exactly the desired XOR of the top displacements. Buy a whole ladder when the fits disagree with it, otherwise use the same two thresholds. On correct strong votes, a wrong top displacement on a ladder without a mismatch still requires a second distinct wrong displacement. This is the only row condition used in (16)–(17). All path bounds hold with total length $`B-1`$. The extra strong vote costs $`O(L/B)`$ per site and error at most $`\eta^4`$ per ladder. The full circular converse applies since the controls restrict the allowed reads. The saving therefore already follows from testing **one** closing parity, repeated for reliability before selection.

## Exact closing parities after selection

For the converse even give both exact closing parities to the observer for free immediately **after** the second list has been selected. The first list cannot use either edge. Exact values can simulate any noisy second closing replies using independent coins. Only the other $`B-1`$ horizontal crossings enter our count.

Reveal all rungs and the upper left bits to the hypothetical estimators. Now the top signs on these $`B-1`$ crossings are independent fair signs. They determine the closing sign by XOR, and the other closing sign follows by adjusting the two end rungs. At the first record these signs have independent posteriors since no closing sign has influenced it. The second counts are fixed. Disregarding the exact XOR for a moment, the second observations at the crossings still have independent predictive laws. Reveal all truths apart from two separated groups $A,D$ as in the [voting experiment](parity.md). The exact XOR tells the parity of their union.

At fixed second replies on the two groups, with respective posterior odd probabilities $`p,q`$ before using that XOR, the average Bayes risk after learning it is **exactly**

```math
\min((1-p)(1-q),pq)+\min((1-p)q,p(1-q))
=\min(p,1-p,q,1-q). \qquad (20)
```

Here the two cell masses add with no further factor. The two values of the XOR are both possible outcomes of this final revelation. In (9) we had to restrict the product experiment to records consistent with a parity already imposed at selection. The extra factor $r$ there can be exponentially small in $L$.

For clarity the [counting proof](converse.md) carries over as follows.

* Use $`K_{\rm o}`$, $`h_{\rm o}=1.5L-\log_3\ln L`$, $`p_h=R/\ln L`$. We have $`Bp_h3^{-h_{\rm o}}\asymp\eta`$. Take the first magnitude nearest to $`kh_{\rm o}/K_{\rm o}`$. The first two inequalities of (6) hold with gains $`0.055`$ and $`0.22`$ since their limiting exponents are $`0.5/8.63695\ldots`$ and $`2/8.63695\ldots`$. This uses the mass argument of (6) with the open scale.
* Sum (12) over $`n(B-1)`$ crossings. Apply the same three cases and bounds on $J$. In the third case use the density and interval tests on $`B-1`$ positions with the same fractions. Omit the reserved $w$ position and its test. The probability of finding two groups around a voting interval of length of order $`fB`$ remains $`\gtrsim f^2`$.
* The small-deficit proof of (13) is unchanged. In the large range the exponent for the number of successful second batches is at least $`L/2+(0.055-0.001-0.0945)\Delta`$ before polynomial losses, still positive of order $L$ for $`\Delta\le8.65L`$. The exponent gain on the sum of lesser probabilities is again at least $`0.01\Delta`$. Use (20) averaged over second replies in place of (9). It gives risk at least a constant times $`fBp_h3^{-h_{\rm o}}3^{0.01\Delta}\asymp f\eta 3^{0.01\Delta}`$ on those first records.
* Equation (8) still holds since the reader gets the same report. Thus the same exponential bound on $f$ and the same summation give $`T\ge n(B-1)(K_{\rm o}-O(1))`$. Since $`K_{\rm o}/B=o(1)`$, this proves the claimed price. Ignoring the closing bits gives the [matching procedure](https://github.com/amcnamara/research-complexity/blob/a9d740bec439c4fb971e64123040d2c3f85c67df/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-ladder-menu/construction.md).

This also prices a single exact bit delivered at either time. On open ladders give the observer the top closing parity on each ladder. If it arrives with the first replies, the first control works without its extra strong vote. The circular lower bound still applies by the same proof with this revelation included in $Z$. Explicitly one can take the last crossing as known and work with a product on the first $`B-1`$ signs conditioned on the observed total XOR, either value. In (9) this only interchanges the two weights if the value is odd. All first absolute scores are still independent noise magnitudes. If it arrives immediately after selection, (20) applies. The first lists in this comparison are fixed before seeing the extra bits.

## When the question is known first

For a separate experiment let the observer know the site before making the first list. In the full circular model put $`s=\lfloor B/2\rfloor+2`$ and $`L_s=\log_3 s`$. The worst total cost over sites and paths, **divided by** $s$, is

```math
2L_s+(2+o(1))\sqrt{(3/2)L_s\ln L_s} . \qquad (21)
```

To apply the [early two-list proof](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/early.md), take a shortest path from the upper left and include the anchor itself. These are at most $s$ quantities. The cited upper bound asks for additional copies on a subset, with a cap and empty-list abort. The number of possible second lists even across all indices is at most $`m2^s`$, within the menu eventually at fixed slack. A report bit suffices.

For a lower bound ask for a bottom site at maximum cyclic distance from column one. Give every site at the same **graph distance from the anchor** the same bit, with the anchor and successive differences independent and fair. The possible distances run from zero to $`s-1`$. Each edge is a noisy copy of one such difference or of a known zero since adjacent distances differ by at most one, also for odd $B$. The answer is exactly the parity of $s$ independent signs. Set other ladders to zero. This realizes the cited lower test, which already allows the entire transcript to the reader. Thus the early cost is asymptotic to $`B\log_3 B`$ total, compared with $`2B\log_3 B`$ on the [open path](https://github.com/amcnamara/research-complexity/blob/a9d740bec439c4fb971e64123040d2c3f85c67df/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-ladder-menu/comparisons.md#asking-early).
