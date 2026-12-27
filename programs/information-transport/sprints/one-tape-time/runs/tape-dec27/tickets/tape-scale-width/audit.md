# SCALE handback and replay notes

**Candidate for the [scale obligation](../../../../../../OBLIGATIONS.md).** The [movement argument](width.md) proves the requested lower tail for the specified law. It adds adaptive stateless queries of polynomial length with polynomial natural-order nondeterministic width for each reply. An interruption costs one label on a common witness. Calls wholly within visits and absolute call counts do not enter the charge. The common preparation and the global YES catalogue are each used on one reference execution. No correctness error is allowed. The exceptional mass concerns movement on YES seeds.

## Which conclusions survive

* [One polarity](polarity.md) fails for this law even for deterministic decision with one padded call. Disagreements have cheap witnesses. The opposite reply accepts the full support and a common fallback handles every other table.
* [Individual cuts](cuts.md) fail as a universal source of compatible labels. Even deterministic protocols with small communication at every prefix can hide a large zero cover when the middle is separated from the two ends. This leaves the weaker model's actual motion bound unresolved. A useful further test is whether the trajectories arising on the specified law impose restrictions on the **realized** middle and exterior pairs that permit substitution despite the universal obstruction.
* The gain $`(S/n)^{1/3}\le S^{1/6}`$ over $N$ follows from $`S\le n^2`$. It grows from order $`(\log n)^{1/3}`$ to $`n^{1/3}`$ but stays below even one power of $S$. The [conditional simulation](../../../../../../STATE.md) has an unknown fixed polynomial degree. The bound also covers the sound guess-and-verify benchmark. The deterministic step needed for the endpoint remains missing.

## Attribution and comparison

The [supervisor source](../../reports/2026-12-27-104544-chunks.md) at `1ae9ef5f800ba2efa2b2a06691c092dcbf8a1a58` supplies both the circuit family and the small-threshold charge. [REUSE](../tape-reuse-many/groups.md) at `6fca8b3ca759e71b0876dac3f0b02825c6762d67` supplies the grouping, product and marginal exception method. [SCALE's earlier query proof](../tape-scale-queries/queries.md) at `69e938735126c4e58ee2eac0151020e14805ebc2` prices projections of positives or their absence on scattered coordinates. Its last-quarter setup and catalogue bounds are unnecessary for this proof. An ordered witness can be cheap even if both reply sets are dense, as in the address example.

* [Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, Theorem 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=11) allow arbitrary oracles with $`N^{o(1)}`$ query lengths, bounded-error time and thresholds $`2^{\mu n}`$ for $`1/2\lt\mu\lt1`$. Their time exclusion uses $`1/2\lt\mu'\lt\mu`$. The present charge uses longer queries under a structural restriction, exact soundness, a different threshold window and actual unit movements.
* [Thistlethwaite v1, Theorems 1–2 and §§2–4](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L42-L173) gives simultaneous windows, a catalogue product and time bounds at fixed rational exponents. [Khanukov v1.0.2, Theorems 1–2](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L31-L107) gives a machine-independent source with per-machine exceptions and adaptive splicing. The headline finite bound starts at $`2^{21}n^3`$, above this entire range. Neither quoted machine includes the present oracle. The [local comparison](../tape-window/comparison.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e` uses the earlier Khanukov v1.0.1.
* [Göös, Kiefer and Yuan, ICALP 2022, Lemma 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol229-icalp2022/LIPIcs.ICALP.2022.126/LIPIcs.ICALP.2022.126.pdf#page=5) give the standard path-to-cover implication at a cut. Two interruptions use the same path twice. [Hromkovič, Petersen and Schnitger, TCS 2009](https://doi.org/10.1016/j.tcs.2009.03.020) already report limitations of communication bounds for minimal automata. The latter comparison is at abstract level. [Draisma, Kushilevitz and Weinreb, v1 §4.1](https://arxiv.org/pdf/0909.5684v1#page=11) use inequality against a Latin square for small nondeterministic communication on all three induced partitions. Its other color contains a full equality matrix on fixing one argument. That construction does not supply both colors here.
* The tree and the use of lifting for certificate gaps follow [Göös](https://ic-people.epfl.ch/~goos/thesis.pdf#page=61) and [Ben-David, Hatami and Tal](https://arxiv.org/pdf/1605.07084v2#page=11). The [density partition](https://www.cs.memphis.edu/~twwtson1/papers/bpp.pdf#page=6) also appears in the project [history](https://github.com/amcnamara/research-complexity/blob/2eb878d154ba8a1937b64f86f0937f63672879fe/branches/why-a-polynomial-test-can-require-several-cliques-at-once.md#L141). The additional test here uses indices on **both** sides of the arrays. One provisional selection finds the only possible common term at each interior cut. Identifying the outside copies recovers the hard lifted relation in the other partition.

I searched the program and history indexes, the local Lean index, and the academic index for ordered nondeterministic programs, automata and communication, rectangle covers, and one-tape MCSP. I checked indexed citations and references for the STACS paper's journal version, the ICALP paper, the certificate construction and partition arguments. Coverage is partial, including S2AG CS v2 of 2026-11-10, Crossref links of July 2026 and arXiv metadata through 2026-12-25. The comparisons above concern these versions. No priority claim or independent verdict follows.

## Reproducing the checks

From the repository root, use the pinned Lean 4.19.0 toolchain in `lean`. Only `Std` is imported. The commands assume the standard elan installation under the home directory.

```sh
P=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets
D="$P/tape-scale-width"
python3 -B "$D/checks.py"
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
(
  cd lean || exit 1
  for file in "$D/Witness.lean" "$D/Mixture.lean" "$P/tape-reuse-many/Groups.lean"
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j 2 "../$file" || exit 1
  done
)
```

For the parent calculation I used the file from the REUSE revision above. [Witness.lean](Witness.lean) reports only `propext` for `Width.Read.length`, `Width.one` and `Width.simultaneous`. It checks the legal reply invariant under arbitrary concatenation of certified visits from empty. [Mixture.lean](Mixture.lean) reports no axioms for `Mixture.provisional` or `Mixture.diagonal`. These check the provisional selection given a unique certificate finder and the rectangle factorization given a substitution rule. The pinned [Groups.lean](../tape-reuse-many/Groups.lean) reports `propext` and `Quot.sound` for `ManyOrders.product_charge` and `ManyOrders.motion`.

[checks.py](checks.py) ran the following finite tests with assertions enabled.

| Test | Observed |
|---|---|
| Circuit and group arithmetic at both endpoints and rounding boundaries | 15 parameter rows, including $`\ell=17^3,20^3,23^3`$. Never forms a table of length $N$. The finite check uses example record lengths and alphabet costs. |
| Repeated donor visits in a dense address query, silent and empty visits, extra calls, both replies, abandoned tail longer than one submitted word | 4,096 mixed traces |
| Projected bits with all indices copied on both sides | 16 supported words among 4,096 and the diagonal on all pairs |
| Seven-point plane, every effective row and every profile of touched cells | Minimum cost seven at zero, 1,792 unique successes among $`4^7`$ rows |
| Two outside index vectors and all middle cuts for a small unambiguous term family | 28,672 trials |
| Integer bounds in the lifting and padding example | Five depths through 512 |

The tests are finite controls. Existence of the annotations, the source circuit and coordinate count, the actual tile substitution and code price, the exception probability, the recursive tree estimates, lifting and the asymptotic steps are hand arguments. The tests do not certify the entire machine theorem.
