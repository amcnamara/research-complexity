# Which path test forces a wrong continuation?

Here is a separate comparison to pinpoint the use of soundness. Keep the same words, parameters and local table as in [the lower bound](lower.md). In this comparison the machine must supply accepting positive histories through a decision on the marker. Test for incorrect continuations **only among assemblies of the supplied positive histories**. Acceptances on other runs are allowed. There is no requirement to find the preparation efficiently.

For each $m$ give every catalogue a description of at most $`o(mM)`$ bits, under one fixed table. With **pooling**, all positive histories used by any catalogue assigned the same description can serve as donors together. The set of tested prefixes for this description is the union of those catalogues. Require no assembly with one of these prefixes and an incorrect continuation. For the lower bounds it suffices to prohibit such assemblies using just two donors and one of them as the reference. Without pooling, test one catalogue at a time with its own donors, regardless of other uses of the same description.

| Demand for all catalogues | Worst-case order of time on positives |
|---|---|
| Reject all incorrect continuations at each promised prefix, on actual runs | $`\Theta(m^2)`$ |
| Pooled paths, matching occurrences with no time labels | $`\Theta(m^2)`$ |
| Pooled paths, absolute times on steps **and** reference cuts | $`\Theta(m^2/\log m)`$ |
| Separate catalogue tests, absolute times | At most $`O(m\log m)`$ using $`O(\log m)`$ preparation |

The first row uses the local machine's own behavior, so combining donors from different catalogues with a common preparation is justified. The other rows define weaker evidence tests. In the first two rows the upper bound follows by actual decision with the rotations in [the storage comparison](storage.md). The table takes $m$ in binary. If needed it expands it to unary by $m$ binary decrements with a moving boundary, costing $`O(m^2)`$ steps. The input can wait.

## Legal occurrences

Use one legal replay from the common start, taking each step from a supplied occurrence, including the reads, actions and ports before and after. A port includes state, head positions, cursor and exposed input symbol. The clock-free rules of [the occurrence experiment](../tape-window-clock/records.md) at `6fca8b3ca759e71b0876dac3f0b02825c6762d67` require the following two links.

* Apart from consecutive steps from the same history, the public port between steps must occur on the reference.
* Apart from consecutive visits to a cell from the same history, the transferred work symbol must occur in that cell on the reference at a cut whose cursor is between the post-visit and next pre-visit cursors, inclusive.

For the timed row impose equal absolute step indices, equality of reference port times and the corresponding physical time interval for cell transfers as in [the timed experiment](../tape-window-joint/closure.md) at `6664ab29de339cc2a8061b7331df8d4054eb9156`. In both experiments one supplied reference for the whole run is allowed. The upper constructions can allow a fresh reference per indicated batch, with a common one for the tests within it.

The substitution of [one label](lower.md) obeys both clock-free links with the base donor as reference. Visit boundaries are recorded event ports. If consecutive uses of a particular cell are not consecutive visits on one history, they straddle a part boundary in that tile. At that mark the snapshot agrees with the base path. The replay's value there is the transferred value, since there is no intervening replay visit to that cell. The cursor at that mark is in the required interval by monotonicity. This argument also covers an intervening part that skipped the cell even though another history visited it. Therefore the pooled clock-free row has exactly the projection implication (3) of the lower proof. Counting preparations gives its quadratic lower bound. No bound on the length of the new replay is imposed.

## If every cut must occur on time

Take the same record with $`H=\lfloor p/2\rfloor`$, but also record the absolute event times and the duration. For paths of at most $T$ steps this multiplies the count by at most $`(T+1)^{r+1}`$. The replacement then aligns all visit boundaries in time. It gives a legal timed assembly, including the unchanged prefix if the projection test holds. At a cell boundary the mark is now also at its original time. If there are several durations, use only equal-duration donors within one record class.

Write $`L=1+\lceil\log_2 m\rceil`$. Set $`w=\lfloor\alpha p\rfloor`$, $`c=\lfloor\beta p/L\rfloor`$ and $`T=wc`$. The logarithm of (2) apart from snapshots is $`o(p)`$ since $`r=O(p/L)`$ and the binomial costs $`O(r\log(1+n/r))`$. Thus

```math
\limsup_{m\to\infty}
\frac{\log_2 U + (r+1)\log_2(T+1)+r}{p}
\le s_0\alpha\log_2 g+2\beta .
```

Choose small positive constants to make this less than $`1/80`$. The rest of the counting argument, including the union over catalogues with the same description, applies at $`T=\Theta(m^2/\log m)`$.

This order is attainable **for the timed test alone**, without any catalogue data. Use [the blank delayed sweeps](../tape-window-local/blank.md#a-blank-deterministic-implementation) at `5b7b19e46e9be16c1ae653e65e457b0e142a6154`. Work on unused tracks and ignore the common header. The machine copies all $`2m`$ bits and makes one measured sweep of the copy per chunk of $`\max(1,\lfloor(\log_2(2m))/2\rfloor)`$ bits. It delays the sweep by the chunk value in fixed-length local counter rounds and compensates by the complementary delay afterwards. Full rounds have common starting times and cost $`O(m)`$ steps including returns and counters. Regard this measured list on the marker as one batch.

If a replay differs from the supplied reference, one chunk differs. Inside its measured sweep, a match to the reference at the same time, work position and measurement phase would give the same delay. Hence no control change is possible there. The one donor reads the replay's whole copy, which gives an entire supplied history by determinism. This argument closes every subset of all words and persists on iteration. It also works with the cell rule imposed. Yet this machine accepts every word, including every incorrect continuation. Insisting on synchronized steps and cuts alone loses precisely the factor shown in the table for the pooled test. This accounts for why the physical lower bound uses variable visit durations.

## What if donors cannot be pooled?

Apply [the local prepared construction](../tape-window-local/proof.md) at the same revision to the $M$ positive words $`xP_m(x)`$ of one catalogue, of length $`2m`$. A common modulus distinguishes live prefixes of equal lengths, and a batch of tagged scans protects each update. The preparation length is $`O(1+\log m+\log M)`$. The full cost is $`O(m(1+\log m+\log M))`$. All timed assemblies within that supply return whole supplied histories, even under iteration. This table too accepts outsiders. Providing $m$ separately and starting the short preparation after its delimiter costs just a common initial scan and a fixed origin flag.

**Consequence.** Correctness at a promised prefix can be used with a donor whose prefix belongs to a completely different catalogue. That right follows from the shared actual start and rejection requirement. Separate assertions of closure on each positive sample give no such right. Even after pooling, a record test that insists on absolute times does not capture all the substitutions legal for a local transition table.
