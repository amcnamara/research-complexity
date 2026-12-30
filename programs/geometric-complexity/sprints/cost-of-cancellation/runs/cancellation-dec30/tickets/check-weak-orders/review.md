# Review of the finite weak order bound

**Confirmed for the assigned statement.** The [independent proof](proof.md) derives equation (1) there with $`c_0=2^{-64}`$ and $`C_0=2^{101}`$ for all the stated parameters. This checks the finite whole-assignment case of [equation (19)](../common-certificates/weak.md) in `common-certificates` at `f0542890059f7167a35f5e8ed9f0a2192ce4b6e3`. The review pin covers the full ticket and its result record. The [supervisor report](../../reports/2026-12-30-085327-hour-04.md) identifies this revision under SLACK. The proof register's [slack obligation](../../../../../../OBLIGATIONS.md) remains open.

The quantifiers matter. One nonnegative factorization of length $r$ serves every tested price and every visible translated word simultaneously. The finite deterministic label specifies a single translation and a single vector of offsets for each pair. The good three quarters are simultaneous over factor coordinates but may differ completely across pairs. The experiment charges label entropy conditional on the tuple, each row's weak order information conditional on the weights, and the actual clipped mean residual. Only the grid experiment and the given price are under review. This verdict excludes the continuous extension, guarded fractional constructions, optimization over other dictionaries, balanced asymptotics, and all claims of priority.

## Independence and adverse tests

The statement-only test and exposure were frozen before opening this ticket's sources. This is a reused reviewer. Prior work included paired slack, translated columns, the dense sign and mean arguments, fractional mixtures, stripping, entropy and program summaries. The sign and mean overlap is material. The immutable record contains the full disclosure. The replication below uses alternative derivations after pinning.

* **Incompatible exceptional sets.** A common good query across all missing right bits need not exist. The physical demonstration in [the tests](checks.py) omits a different singleton of the four-element query space at each of four columns. The counting argument first averages the short good strings over exterior bits within a single pair. Linearity then combines the separate expected counts.
* **Extra information at a tie.** A label can change all numerical thresholds without changing an order. Whole upper sets form a chain even at ties. For each fixed order, the proof bounds the exponential payoff simultaneously over the chain by a sum of increments with mean at most two. Thus the level can depend on the complete observation. A label revealing the tuple as far as prices permit still pays for any information present in each order. The full prior retains separate star and empty-subset symbols.
* **Large factors and rare losses.** Reciprocal rescaling leaves each product of original row mean and clipped column entry unchanged when the offset scales with the column. Eligibility uses a conditional mean, while normalization uses the maximum after dropping large totals. The single threshold depends on the global entropy budget. Correlation between cell surprise and the residual never requires a product estimate.
* **One outlying coordinate.** The conditional copy construction needs only the lower level separation, even on a correlated cell. Sorting deficits selects a rank separately per column, and the original order on those positions gives a triangular system. No uniform cell size, full cube inside a cell or positive diagonal on every coordinate is assumed.

## Dependencies and checks of the pinned argument

1. The whole-assignment sentence following [equation (8)](../common-certificates/entropy.md) at the parent revision supplies the relevant loss convention. I expanded the ticket's word price directly. This gives the common shift on good queries, zero unshifted nonstar loss at the realized subset, and $`r\ge pq`$ from independent singleton differences at all stars. A negative star shift stays inside the known vector in the decoder. Its positive part suffices for the two upper estimates.
2. For [the fixed-order estimate (21)](../common-certificates/weak.md), at hit count $j$ the first set of mass above $`8(x+j)`$ is fixed by the order and has at most $j$ hits on the event in question. With $`\alpha=4(1-e^{-1})`$, the tail sum is $`e^{-\alpha x}/(1-e^{1-\alpha})\le2e^{-2x}`$. Integration gives the stated moment at most three. The alternative in the independent proof uses the payoff with hit coefficient $`\ln2`$ and a telescoping sum.
3. The conditional rank and tilt inputs to [equations (11)–(12)](../common-certificates/entropy.md) trace to [the conditional median and triangular calculation (34)–(35)](../continuous-walls/levels.md) at `d12d8fa890cf6158ce1ed3726554104d74a76432` and [the tilt (23)](../dense-mixtures/contrast.md) at `663628d156324a360a8616f0441af114a80999f9`. Centering on a median tie is possible because neither strict side has mass above one half. Adding unit-interval noise increases the mean distance by at most $`1/4`$. The entropy comparison to a two-sided exponential gives the parent's diagonal at retained ranks. The replication instead uses the sign of the difference from a conditional copy and an integer exponential distribution. It loses a factor two in the diagonal and uses a smaller heavy-row cutoff.
4. [The earlier clipped comparison (25)–(27)](../dense-mixtures/mean.md) at the same dense revision chooses translations before the signs and counts possible orders. Here conditional cells restore a fixed vector for each query, and the cost of the weight-dependent label remains explicit. For the original two sample lists when $`k_0\ge1`$, the respective error coefficients in units of $`\gamma/\sqrt k`$ are at most $`3\sqrt{512}/65536\lt1/512`$ and $`\sqrt{1024}/2^{18}=1/8192`$. For zero samples $`k\lt256K`$ gives the same bounds. At $`k=1`$ the original fraction $`3/4-2^{-1/2}`$ is positive. The replication combines the two small contributions by their total weighted norm and records mistake positions alone.
5. In [equation (22) and the remaining charge](../common-certificates/weak.md), the discard condition bounds the sum of discarded cubes by $`2^{18}K\theta\cdot2^{33}rK^2`$. The exponent in the threshold is therefore adequate. The star lower bound uses disjoint projected blocks within a row. A nonstar hit uses a maximizing column and its actual clipped value, even on an exceptional query. The summed hit bound uses the **original** means. The proof keeps the two different conditional information costs separate throughout.

These comparisons identify antecedents. All needed estimates are rederived for the finite statement using finite probability, entropy identities, elementary exponential and logarithmic inequalities, Jensen, Hölder and Euclidean linear algebra. There is no additional premise about realizing a lift, selecting an optimizer or constructing a circuit.

## Related methods and search limits

* [Xu and Raginsky, v2, Lemma 1 and Appendix A](https://arxiv.org/pdf/1705.07809v2#page=3) compare joint and product expectations under a subgaussian condition. [Steinke and Zakynthinou, v3, Lemma 2.11](https://arxiv.org/pdf/2001.09122v3#page=13) give the exponential variational inequality. These explain the information step once a prior moment bound is available. Here one must control **all levels** for a fixed order before conditioning. See also the [NIPS version](https://papers.nips.cc/paper/2017/hash/ad71c82b22f4f65b9398f76d8be4c615-Abstract.html) and [COLT version](https://proceedings.mlr.press/v125/steinke20a.html).
* [Barman, v3, Theorem 2](https://arxiv.org/pdf/1406.2296v3#page=8) gives approximation by a uniform convex combination in finite-dimensional normed spaces with $`\ell_p`$ norm for $`2\le p\lt\infty`$. Here the Euclidean sample variance computation suffices. The budget for the omitted directions, the decoder and the charge for a physical row are separate requirements. I compared the identifiers of the [conference](https://doi.org/10.1145/2746539.2746566) and [journal](https://doi.org/10.1137/15M1050574) versions.
* [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) relate nonnegative rank to the extension complexity of a polyhedral pair up to an additive one. See the [conference](https://doi.org/10.1109/FOCS.2012.10) and [journal](https://doi.org/10.1287/moor.2014.0694) identifiers. The present argument starts with an exact shared factorization. The general correspondence alone gives no bounds on the information or residual of a chosen reading.

On 2026-12-30 I compared program and historical records, public semantic search, the local academic graph and primary texts. Search topics included adaptive weak orders, conditional mutual information, nonnegative factorizations, shared slack columns and approximate Carathéodory bounds. I checked both reference and citation directions for the four preprints and both publication DOIs in each of the last two comparisons. The [offline coverage](../../../../../../../../graph/knowledge/README.md) includes S2AG CS v2 of 2026-11-10 with both endpoints filtered to CS, citing years from 2020 and abstracts from 2018, arXiv 316 with selected updates through 2026-12-29 and July 2026 Crossref and DataCite links. Several older reference lists are missing. The FOCS identifier did not resolve to a local S2AG key. Additional live citation refreshes were pending at the comparison. The theorem locators above refer to the indicated preprint versions. Publication versions were not fully reconciled. **Priority remains open.**

## Verification and replay

* [Adaptive.lean](Adaptive.lean) proves the product estimate for fixed levels and the adaptive coding inequality with deterministic record, monotone chains and level moments. The assignment of the chain and the conditional information identity are in the written proof.
* [Probes.lean](Probes.lean) proves centering, boundedness, the two-copy distance identity, the finite entropy comparison given a normalizer bound, and the tilt estimate given a moment bound. The prefix construction, normalizer, martingale moment and rank selection are written arguments.
* [Recovery.lean](Recovery.lean) proves uniqueness, the squared-error budget and the count on arbitrary domains given the common approximation set and triangular gaps. The construction and size of that set, sampling variance and numerical bounds are written arguments.
* [Charge.lean](Charge.lean) proves monotonicity across query maxima, the nonstar sum and the star sum for supplied per-column quotas and row budgets. The cell averages, cutoffs, disjoint norm budget and final algebra are in the proof.

All 20 theorem reports from Lean 4.19.0 list only `propext`, `Classical.choice` and `Quot.sound`. The full inequality has a mathematical proof with partial formal coverage.

[The adverse checks](checks.py) exhausted 3, 75 and 4683 weak orders with one, two and three selectors and one-bit subsets. Exact rational tests use $`(16/15)^m`$ above $`e^{m/16}`$ at a level of $m$ pairs. The three-selector adaptive moment weighted by record probability was $`69726241/364500000`$. Tests on 522 cells check centering and covariance exactly and logs and exponentials to absolute tolerances at most $`10^{-11}`$. The visible example uses a segment on the selector coordinate, all price rows on an eight-entry binary grid, both label choices and reciprocal scales $`2^{\pm200}`$. It checked 32768 column entries, including 512 negative star shifts counted over grid and label choices. Three distinct price rows exceeded the cutoff at the assigned label. These tests check intermediate identities. Small grids can make the final right side negative.

Run the following from the repository root with the pinned Lean environment.

```sh
set -eu
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-weak-orders
python3 -B "$d/checks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --version
  for f in Adaptive Probes Recovery Charge
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
```

I also replayed just `orders()` from [columns.py](../common-certificates/columns.py) and `deficits()` from [checks.py](../common-certificates/checks.py) at the pinned revision. The maximum rational upper bound on the sampled orders was $`31430530419232718449/26273633422851562500`$. The rank check ran on 296 cells.

```sh
rev=f0542890059f7167a35f5e8ed9f0a2192ce4b6e3
parent=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/common-certificates
for pair in columns.py:orders checks.py:deficits
do
  git show "$rev:$parent/${pair%:*}" |
    python3 -B -c 'import sys; d={"__name__":"pin"}; exec(sys.stdin.read(),d); print(d[sys.argv[1]]())' "${pair#*:}"
done
```

## Decision boundary

The bound constrains the price of a reading if one can exhibit it. It supplies no procedure for finding low entropy, low order information and small residual together in an arbitrary factorization. The next distinct test for the slack obligation is whether restricting to overlapping sets of selectors at a common matrix allows a small collection of translations to satisfy all three budgets on the same visible columns. This review makes no such extraction claim.
