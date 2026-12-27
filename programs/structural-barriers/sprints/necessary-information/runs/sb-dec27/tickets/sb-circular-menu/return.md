# One early closing parity lowers the price of a late answer

**Candidate for the prediction obligation.** Closing both rows reduces the leading coefficient from $`4.318476509`$ to **$`4.099653774`$**, a reduction of about $`5.07\%`$. The saving already holds with noisy reads of one closing parity in the first list. Even both exact closing parities supplied only after choosing the second list leave the open price unchanged to bounded additive error per site.

## Precise statement

For $`0\lt\eta\le1/20`$ put $`B=\lceil1/\eta\rceil`$, $`m=2nB`$, $`L=\log_3(1/\eta)`$. Place arbitrary bits on $n$ disjoint two-row ladders with $B$ columns. Join the first and last columns horizontally in each row. A unit read returns an adjacent parity or one ladder's upper left bit with independent accuracy $`3/4`$, including repeats. For each public tape fix one first list and at most $`2^{\lfloor m\sqrt\eta\rfloor}`$ possible second lists including stops. First replies choose one second list. Each list is fixed before its own replies. Only the observer sees both transcripts. Only public coins, one fixed report of at most $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control, and a late index reach the reader. Error is at most $`1/3`$ for each word and index fixed before coins and noise. Work and descriptions are free. Let $`T(n,\eta)`$ be the optimal maximum total reads over paths.

Write $`D_3`$ for binary relative entropy to base three and use the unique solution of

```math
aD_3\left(\tfrac12+\tfrac{x}{2a}\,\middle\Vert\,\tfrac34\right)=\tfrac12,\qquad
aD_3\left(\tfrac12+\tfrac{y}{2a}\,\middle\Vert\,\tfrac34\right)=1,\qquad
x+y=\tfrac32,\qquad 0\lt y\lt x\lt a/2.
```

Then the [converse](converse.md) and [construction](construction.md) give

```math
\lim_{n\to\infty}\frac{T(n,\eta)}m=\frac{K}{2}+O(1)\quad(\eta\downarrow0),\qquad
\lim_{\eta\downarrow0}\lim_{n\to\infty}\frac{T(n,\eta)}{mL}=\frac a2 .
```

The [scale calculation](scale.md#the-coefficient) gives $K$ through the logarithmic corrections. The [rational certificate](experiments.md#threshold-certificate) puts $`a/2`$ strictly between $`4.0996537743`$ and $`4.0996537744`$.

## Why access time matters

**Lower bound.** The late report fixes one vector of possible answers. Near the report floor its errors have bounded divergence per ladder from independent errors. Majority votes on long arcs then give a strong test of an unknown orientation. Revealing all rungs leaves a product of crossing posteriors conditioned on one parity. In [equation (9)](parity.md#a-lower-bound-at-the-selection-time) two separated groups contribute the smaller of their final parity risks. A third crossing with a weak first score supplies a further factor from uncertainty at the time of selection. Equation (12) charges information in the chosen list across independent first noise magnitudes. The [density estimate](converse.md#finding-a-record-with-room-to-vote) ensures the three witnesses coexist on the same records.

**Upper bound.** Strong boundary rungs divide the ladder into paths. Fit each separately and measure how much changing its top displacement would cost. An odd total requests the whole ladder. Even when the total agrees, buy paths with small gaps and both members of a pair with small gap sum. The [two gap estimates](construction.md#cost-of-requests-and-of-surviving-errors) control the costs of those requests and the surviving mistakes with the same geometric series. Fixed groups, hard caps and a shifted and masked covering code meet the menu, path and report budgets.

**Timing control.** If closure is learned only after the second list is chosen, both parity alternatives contribute to the final risk without the first uncertainty factor. [Equation (20)](timing.md#exact-closing-parities-after-selection) recovers the open price. A distinct [early-index control](timing.md#when-the-question-is-known-first) costs asymptotically $`B\log_3 B`$ total reads.

## Transfer verdict and review

I wrote the [open comparison](https://github.com/amcnamara/research-complexity/blob/a9d740bec439c4fb971e64123040d2c3f85c67df/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-ladder-menu/return.md). The receiving supervisor accepted it as an author match and asked how a global parity changes independence. My [forecast](prediction.md) at `2abccd9cc4a9dfb9c5c39e9a0e97a9978dc2c858` predicted a strict decrease and the interval $`[3,4]`$. **Direction supported, interval refuted.** The original estimate treated both boundary positions alike. Here one must price the information available before selecting more reads separately from the error that survives those reads.

* [Scores](scale.md), [parity risk](parity.md) and [converse](converse.md) at `7290ed132b80e03c63b3616655fc452aff82c13d`. [Construction](construction.md) at `2d5934dd632f7b80af5d4e6ea60bf994e81db0ed`.
* The [timing controls](timing.md) and [formal verification](verification.md) are at `cbfdf4b39773c58ea517a70111d30485bb5434df`. Lean checks the two-cell algebra, weighted integration and exponent cancellation. The probability reductions, concentration, path argument, compression and limits are by hand.
* [Exact controls](experiments.md) and [Python replay](control.py) at `6e760f5ab081926e64e8dbd10b614c9feb6a3e64` show a missed pair at gaps four and zero. At $`n=10`$, $`B=20`$, one feasible protocol uses at most $18040$ reads, a $52$-bit report and at most $17$ of $89$ menu bits. Its error with uniform shift is at most $`0.332664686`$. This certifies feasibility only.
* The [source comparison](sources.md) separates earlier graph recovery, testing and source coding results. Priority and independent verification remain open.

Return for review of the normalization in (9), the simultaneous witness count leading to (13) and the two uses of the gap sum in (16)–(17). The supervisor's decision on this transfer is pending. A further test could limit the reliability of the one early closing bit and determine when the saving first appears. The joint limit and any complexity class consequence remain outside this result.
