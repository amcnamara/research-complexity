# ORDER handback · real mass from the placed peak

**Candidate decision.** Larger blocks work. Write $`L=\log_2 n`$. For every real expansion of the constant one on labeled tournaments by the original source and directed triangle indicators times arbitrary literals, the candidate lower bound on $`\log_2\sum_W |c_W|`$ is

```math
\frac14 L^2-O(L\log L).
```

The same argument works on the source-free domain with triangle columns alone. This answers the peak question within this construction. Determining the best possible leading constant for this method or for general real coefficient mass remains open.

## Review boundary

* At `7dc259d7786f0365906407946d239a1175225214` the [gap arrays](gaps.md), [averaging lemma](averaging.md) and [peak estimate](peak.md) together give $`L^2/4-O(L^{3/2}\log L)`$. Review these three files together. They retain their original bytes.
* The [exact exposure refinement](exact.md) at `23815365fee47d73d610e1388f72c4366eb44aac` replaces only the row selection, accounting for queried comparisons and numerical parameters. It gives the smaller error stated above. It needs its own check even if the first revision is confirmed.
* [CHECK on the earlier result](../ge-check-five/review.md) at `d36fb85976e7a5dcac091332350019a07ee031f7` covers the original rank construction at `121e1d8c9e3aa4d51ec03bffa0349758e22ef145`. It gives no verdict on the new gap polynomial, the character query procedure or its averaging argument.

## Witness and costs

For the sharper variant take $`k=\lfloor L/2-2\log_2 L\rfloor`$, $`d=k+\lceil\log_2(2k+1)\rceil`$ and $`m=2^d`$. In particular $m=\Theta(\sqrt n/L)$ and $`m^2=o(n)`$. For sufficiently large $n$, one signed rational mass-one functional is supported on source-free tournaments with an $m$-label leading block beating a transitive complement. Put $b=2(k+1)$. Its absolute mass on **every** violation refinement is at most

```math
\max\left\{
2^{-n/16},\space
8(m+1)^2 6^k(k!)^2 b^{4k+1}(8bm/n)^k
\right\}.
```

Rescale once by the reciprocal for the unit column budget. The input has $\binom n2$ bits. There are $n$ source axioms and $2\binom n3$ triangle axioms before refinement. There are no extensions and no limit on the number of fixed edges. Evaluating a formal identity and minimizing the twin-literal expansions of its multipliers preserves the lower bound. Integer coefficients are included. With $S$ distinct expanded terms and largest magnitude $B$ the estimate applies also to $SB$. Coalescing equal terms can only decrease mass. The witness can be enumerated with pre-rescaling denominator dividing $`n!2^{\binom m2}`$ as in [the cost calculation](peak.md#cost). We claim no efficient enumeration and no general binary length or circuit lower bound.

The key distinction is between a row event in the raw signed measure and a surviving cycle test. The [sink calculation](../../reports/2026-12-26-050558-row-covers.md) at `acb5817c2d2818bc8bedafd2ea5b4e2fceb60efb` measures an arbitrary subcube before deletion. A full incoming star would demand the entry of every one of its attackers if its center were in the placed block. For the actual peak, a required arrow into a selected label forces the other label into the block. Unforced labels only face outgoing requirements from the selected labels. Their allowed gaps give nonnegative successive differences. That is where the price of the remaining signed weights drops.

## Adverse tests and coverage

1. [Gap replay](gaps.py) checks compatibility including overlaps with zero coefficients, the initial rank cutoff and every gap moment through depth four. There are 3,096 equations for the sixteen-rank run. The proof of the bound on the whole simplex is mathematical.
2. [Query replay](queries.py) checks all $`2^{15}`$ graphs on six labels in three configurations. In 40 of 98,304 cases the chosen cover actually grows. In 530 accepted cases some edges stay unread. It replays from the positive replies alone and also fills all unread edges. Separate coin counts compare 226 and 2,034 accepted records with the products of individual failure probabilities, using two small pools. The groups include 15,869 ordinary draws with repetitions. The tests concern the record factorization before division by the probability of distinct draws. The small pools deliberately allow many collisions.
3. [Polarization replay](polarize.py) works at eight labels with two and three marked labels and two signed special profiles. It compares the direct permutation sum against the difference expansion on all 120 and 24 ordered injections of the chosen pools. For a decreasing profile $(1,0)$ the sink mass is $-34/8$ although the last entry of that profile is zero. Using only the last entry to bound every ordinary factor would fail without the forced-label step.
4. [Alternating paths](fresh.py) checks the exact variant against minimum covers of all six-label graphs and tests the failed queries when ordinary copies coincide.
5. [Lean](Peak.lean) at `69d0eb14e8887e5b7ec499555ab4d8eee93ae27a` checks two implications. `OrderingPeak.extendCover` bounds the added rows given disjoint lists of positive neighbors, their cardinalities, an initial cover of positives and incidence of unread edges with saturated vertices. `OrderingPeak.dropRestriction` bounds the restricted sum of signed products by the sum of absolute coefficients times products of unconstrained sums given nonnegative ordinary factors. Both print only `propext`, `Classical.choice` and `Quot.sound`.

These are finite and partial formal checks. The gap construction, shared-edge consistency, full query semantics and probability factorization, polarization, outer placement and asymptotics are hand proofs. The exact variant uses a different cover argument from `extendCover`. None of the finite checks alone tests the asymptotic parameters end to end.

Run from the repository root with Python 3, Lean 4.19.0 and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-peak
for f in gaps queries polarize fresh; do python3 -B "$d/$f.py" || exit 1; done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Peak.lean")
```

## Comparison, novelty and next decision

[Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and 30, Appendix C Theorem 32 and §4 question 2 specify the model and the published $`2^n-n`$ comparison. Their [preprint §4.2](https://arxiv.org/pdf/2205.03577v1#page=15) reports finite optima. The [reviewed ordering recursion](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` gives the closer upper exponent $`L^2/2+O(L)`$ in this run. The [supervisor restriction bound](../../reports/2026-12-26-052058-hour-one.md) at `2f928da38e59c1289fb452411836b2be567077dc` targets support $S$ with logarithm at least $`L^2/4-O(L)`$ under the sharp row threshold. That estimate prices integer mass too, but real coefficients can have magnitude below one. The new inequality directly controls arbitrary real mass with the same leading constant and a larger lower-order loss. Neither proof of the support lower bound is used.

The [earlier literature check](../ge-order-growth/verification.md#published-comparison-and-priority) covers the DOI, preprint, references and citing papers. I repeated program semantic search, academic search and public searches on total coefficient size, ordering, unary Nullstellensatz and lower bounds. The [citation ledger](../../../../../../../../metrics/2026-12-25-circuits/citations.tsv) and graph remain partial. The local graph reports S2AG CS v2 from November 10, 2026, Crossref to arXiv from July 2026 and arXiv metadata through December 25, 2026. The preprint resolved but the conference DOI had no S2AG match. [Fleming et al., CCC 2026, Definition 8 and Theorem 12](https://doi.org/10.4230/LIPIcs.CCC.2026.37) concern degree in a second-level Sherali–Adams model. The matching exchange in the optional variant is standard [crown reduction](https://www.cs.montana.edu/bhz/temp/tcs17.pdf#page=3). The question for reuse here is whether the queries can be exposed with only a linear number of positive endpoints and independent factors for the remaining labels. Priority is unresolved.

First check the three-file peak result, especially the count of positive records with arbitrary added literals. For a distinct next test, a single scale with $k$ rows and $`m\ge 2^k`$ cannot extract more than $`k(L-\log_2 m)\le L^2/4`$ **from the placement factor alone**. Beating that estimate needs another saving inside the surviving columns or a different construction. This is a limitation of that calculation and does not bound the true peak from below.
