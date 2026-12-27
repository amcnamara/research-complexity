# At the central order the count falls below the movement target

**Return for the barrier obligation.** The proposed worst-case separation in total work moves remains open. There is a quantitative answer for the ambiguity test. For $`m=2^a`$, $`w=a^2`$ and $`k=\lfloor a/2\rfloor`$, let $`M_a`$ denote the maximum number of distinct named tables in a single full profile of the [pinned signed decision](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile). For all large $a$,
```math
2^{a-k-1}\log_2 k
\ \le\ \log_2 M_a
\ \le\ O\big(m a^{26/27}(\log a)^2\big)=o(ma).
```
The [upper bound](half.md) holds even with just the joint base counts. The [lower example](radius.md) meets the extra observations too. The two bounds are far apart.

I wrote the [preceding count](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md). At every fixed positive fraction below half it gives order $`ma`$ bits within a profile containing a linear reader. The [general ceiling](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#bounding-every-profile) was of that same order. Here there is a strict drop. The vanishing of the earlier entropy margin at one half is accompanied by a bound on **every** profile.

The new argument conditions on earlier columns in turn. It uses each earlier column both as a known factor in linear measurements and to enlarge the measurement space after a reveal. Two estimates near the middle level of the cube control the resulting dimension losses. The step charging only coordinates with small remaining projection diagonal is important. The unweighted squared-diagonal bound in (7) and Cauchy-Schwarz alone give $`O(ma\sqrt{\log a})`$ for the sum of clipped traces. That estimate would be insufficient.

## Resource consequences

* **Arbitrary layouts.** The [proof of (1)](half.md) counts possible named decisions before any representation is chosen. At radius proportional to $`ma`$ even a fixed binary work alphabet has more potential initial strings than this count. Dropping all costs of encoding a permutation would still leave the old cardinality comparison short. The bound gives neither a layout nor a way to answer a named query by scanning the short index.
* **A different cost.** In the [explicit subfamily](radius.md) linear gates and linear movement suffice even for the member requiring radius of order $`\sqrt m\log a`$ under every layout. Another member has radius polynomial in $a$. The zero-column positive probes reveal the signs, so this smaller bound needs no position masks. The statement concerns that subfamily. More tables could share its profile.
* **A supplied implementation.** The [prior obstruction](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/cost.md) for reporting individual decisions in a narrow interval continues to apply. It gives no lower bound against redesign. The two proof obligations are separate.

**Next decision.** Retire the comparison with all work strings of length proportional to $`ma`$ at this order. A sharper test for separate authorization would ask whether for a profile with a linear reader and only $`O(a)`$ varying columns, the other members with linear gates admit $`o(ma)`$ movement. This restriction removes the need to select among quadratically many varying columns and retains the cost of locating an entry. A mere code of the length in (1) does not answer this. No conclusion about unrestricted complexity classes follows.

## Literature and priority

* Golovnev, Guo, Hatami, Nagargoje and Yan, [May 16, 2024, Corollary 1.4, p. 6](https://arxiv.org/pdf/2405.10277v1#page=6), [APPROX/RANDOM 2024, Corollary 4, p. 41:5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol317-approx-random2024/LIPIcs.APPROX-RANDOM.2024.41/LIPIcs.APPROX-RANDOM.2024.41.pdf#page=5), lower bound the dimension of polynomial evaluation on a set of given size over a finite field. As [applied earlier](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/comparison.md#primary-comparisons), rank transfer from squares reaches degree $`\lfloor k/2\rfloor`$, about $`a/4`$ here. The resulting order $`ma`$ ceiling leaves the present question unresolved. The conditional loss calculation uses degree $`k-1`$ after each prefix and does not require a common degree-$`k-1`$ evaluation rank for the union of possible rows.
* Ghorbani, Kamali, Khosrovshahi and Krotov, [January 11, 2020, Lemma 4, p. 6](https://arxiv.org/pdf/1810.02296v2#page=6), [Electronic Journal of Combinatorics 27 (2020)](https://doi.org/10.37236/8367), recall the minimum volume $`2^k`$ for a nonempty trade with equal inclusion counts through $k$. Two populations of rows with their common rows cancelled give such a trade, as the digits identify the addresses. Changing just one omitted index in (14) changes two parity summands on one tag. The two selected digits of $v$ disagree on half the assignments, and both choices of $t$ occur. Exactly $`2^k`$ addresses change. This distance test is sharp there but does not itself count how many alternatives coexist.
* Potapov, [October 7, 2019, Theorem 1, p. 2](https://arxiv.org/pdf/1910.02621#page=2), [related proceedings record](https://doi.org/10.1109/REDUNDANCY48165.2019.9003342), gives a lower construction of many balanced Boolean functions with high-order uniformity on restrictions. The theorem on the second page states order $`n/2-1`$ in $n$ variables, using a construction on paired binary digits. I use that theorem as the comparison because the abstract describes a different order. The logarithmic scale $`2^{n/2}\log n`$ for a single column is familiar from this work. Here the omitted digit and shared masks give a direct realization with $`a^2`$ named distinct data columns, including **mixed** tests and cheap implementations. There is no priority claim for the single-column scale.

I searched the program and historical indexes, formal libraries, the offline academic graph and web for rank growth, polynomial evaluation, moment constraints, tables with fixed marginals, trades, the central degree of Boolean functions and high-order uniform projections. Some historical vectors were stale. The local S2AG CS v2 data are dated November 10, 2026 with CS-to-CS links from citing years 2020 onward and abstracts from 2018. ArXiv release 316 includes updates through December 25. The Crossref-to-arXiv data are from July 2026.

For the three comparisons above the local citation queries returned respectively 5, 3 and 3 incoming S2AG results and 41, 0 and 0 outgoing references. I checked preprint and publication identifiers. The first proceedings DOI did not resolve locally and was checked against the proceedings directly. No matching Crossref edges were returned. These are partial checks. I did not establish identity across editions. The proof uses elementary matrix, Walsh and entropy arguments with no external research theorem as a premise. Priority and independent verification are open.

## Verification and replay

**Formal coverage.** I used Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and warnings as errors. All seven printed axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.

* [Half.lean](Half.lean) proves `realized_loss`, the projection inequality before averaging in (2), from the projection, nesting and orthogonality identities. `split_trace` and `weighted_loss` prove (10) by a positive quadratic form with the difference of the two masks. This uses the matrix bounds on $`QAQ`$, the support identity $`QGQ=G`$ and the two complementary projections. `mask_sum` telescopes the scalar masked loss in (9) for any nonincreasing nonnegative sequence.
* [Moments.lean](Moments.lean) proves `diagonal_sum` from sign orthogonality and `moments` from a nonnegative Gram matrix, sign squares and closure under a digit flip. For Walsh signs, multiplying the sign of an address by one digit character flips that address digit. `central_mass` extracts the low part from the moment inequalities. With $`F,Z,B,D`$ of (4), division by the number of masks gives
```math
(a-6B)D\le 2B^2\mathbb E[F\,\mathbf1_{|S|\le k-2}]
       +2\mathbb E[Z^2 F\,\mathbf1_{|Z|\gt B}].
```
This also gives (4) by the same tail bound. The form in the hand proof separates the two tails before combining.

The identification and conditioning of the spaces, entrywise positivity, eigenvalue and diagonal trimming, probability and entropy estimates, band bounds, asymptotic summation, table constructions, reader costs and radius count are hand arguments. The formal results are component lemmas.

**Exact finite controls.** [controls.py](controls.py) checks all simultaneous-one counts through order three on base and doubled rows. Inclusion-exclusion recovers the remaining patterns. For six digits and 36 data columns, it checks all 81 choices in a variant with three overlapping restrictions of the same parity to tag pairs. The remaining columns depend only on the high digits. The 13,288 counts per version agree. Combining one column from a different choice while fixing the first preserves the corresponding single-column tests against up to two digits but changes a joint count from 8 to 4. For seven digits and 49 data columns, 17 members of (14) agree on all 30,914 counts per version. At 14 even and odd dimensions from 8 through 1,025 the script checks the exact layer recurrence, symmetry, squared norm and cancellation at opposite addresses. The finite constants tested there are only controls.

[supports.py](supports.py) enumerates 25,918,272 probes across four physical permutations at seven digits. It uses the original signed decision to verify the oracle on every possible valid pair and both pivots. The other probes cannot have both row copies. In 28 erasure experiments, including total erasure and suppression of the zero column, it recovered the first data column with 28,786 missing bits in total and 1,852 completely absent signed pairs. These experiments model subsets of acceptances. They do not measure a real reader or certify sampled hardness.

**Numerical controls.** [projections.py](projections.py) examines the six orders of the varying columns in the 81-table example and a 54-table restriction. It visits 558 conditional prefixes and 1,356 transitions. The residual projections, moment identities, covariance and trace inequalities passed with absolute tolerance $`2\cdot10^{-8}`$, using an eigenvalue cutoff of $`10^{-7}`$ for the nullspace. To exercise both sides at these small sizes, the diagonal thresholds for $M$ and trimming are $`0.55`$ and either $`0.15`$ or $`0.18`$ respectively. The largest Frobenius norm of $`MQ-QM`$ was about 2.1985. A prefix retained and removed at least one unit of trace each. I used explicit finite contractions after the platform's matrix multiplication backend issued floating-point warnings. The resulting run passes with warnings treated as errors. The asymptotic bounds use the thresholds in the proof.

Run from the repository root. I used Python 3.14.0 for the exact checks and the local Python 3.12.13 environment with NumPy 2.2.6 for the numerical one.

```sh
R=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27
D=$R/tickets/sb-half-profile
git diff --exit-code 38a2dc25d62a7f89a242b1139c44d5477467b454 -- "$R/tickets/sb-correction/check.py"
python3 -B "$D/controls.py"
python3 -B "$D/supports.py"
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  .research-cache/venv/bin/python -B -W error "$D/projections.py"
F="$PWD/$D"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F/Half.lean" &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F/Moments.lean")
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```
