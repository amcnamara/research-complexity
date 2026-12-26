# Which ranks can use directional weight covers?

**RANK · reuse · candidate.** A polynomial list of raw edge conjunctions fails at sublinear rank if the rank thresholds can be certified by a bounded number of nonnegative weighted comparisons from one polynomial pool. This holds even on [one prescribed yes weight and one heavier no weight per rank](slices.md). It allows redesign of every threshold within that model. With arbitrary polynomial positive rank circuits the full-cube existence question, even for singleton guards, is equivalent to the open growing scalar saving. The assumed ordinary size bound alone has not been shown to give either one.

## Scope and decision

Use exact nonuniform circuits on the $`n=\binom v2`$ labelled edges of native HALF-CLIQUE with $`h=\lceil v/2\rceil`$. Count binary AND, binary OR and all unary NOT gates, including input negations, once each. Wires, constants, fan-out and nonuniform design choices are free. Positive circuits use no NOT. The common rank $`0\le R\lt K`$ is nondecreasing with every threshold computed by one jointly priced positive circuit. At the actual rank each true conjunction can enable a name $`0\le j\le n`$. A yes needs some name at most its weight. A no forbids every name strictly below its weight. Repetitions and behavior at other ranks are free. This test requires neither a priority choice nor a witness for a feasible completion.

| Test | Result | Boundary |
|---|---|---|
| [Optional edges at one fixed clique](scores.md#a-necessary-condition-on-any-rank) | After at most $`2(K-1)`$ optional edges, deleting any unguarded core edge and adding two fresh optionals strictly decreases rank. A satisfied rank term and guard must cover every core edge. | When there are at least $`2K`$ optional edges the resulting term-pair count is at least $`\binom vh`$. A shared circuit can have many implicit terms. |
| [Weighted threshold certificates](scores.md#weighted-comparisons) | With a polynomial pool and at most $`b-1`$ true comparisons certifying the current threshold on the tested yes inputs, $`Kb=\Omega(n)`$ for $`b=o(v/\log n)`$. | Even unbounded raw guard length is allowed. No ordinary upper bound enters. |
| [Local functions inside each score](features.md) | With fixed feature arity $r$ and each edge in at most $D$ features per comparison, $`KbD=\Omega_r(n)`$ if $`bD=o(v/\log n)`$. | An occurrence bound within a comparison still permits unrestricted reuse across comparisons. |
| [Paired weights](slices.md) | The last obstruction needs only the two weights in (9) at each rank. At fixed $`r,b,D`$ with $`b\ge2`$, weight cuts and one general positive guard per rank pass that same restricted test under eventual ordinary size $`s\le n^A`$ with $A$ fixed. | This separates guard types for these rank representations on the promise. General positive guards on those pairs do not supply a global cover. |
| [Ordered lists](ordered.md) | With bounded endpoints per term, a single native embedding preserves every prefix of every list using $`O(K)`$ useful entries overall. One selector can also report the supplied first enabled choices with $`\lceil\log_2 K\rceil+O(1)`$ NOTs. | This is on the embedded copy. The guard names need not be feasible weights. |
| [Arbitrary positive rank circuits](diagonal.md) | On the whole family, polynomial raw covers with $`K=o(n)`$, even at width one, exist exactly when there are polynomial circuits with $q$ NOTs and $`2^q=o(n)`$. | No unrestricted upper or lower bound follows. The source-free direction changes order by a factor of three. |

The main obstruction uses a yes containing just one possible clique and a pool of optional edges. If an added set can pay for deleting a core edge in each selected comparison, a strictly heavier no retains the guard and the threshold certificate. The rank on the enlarged yes must then rise. The main counting issue is using fresh edges in many different comparison orders. The [prefix potential](features.md#paying-for-the-used-occurrences) controls their consumption simultaneously. In the [paired test](slices.md#advance-by-a-fixed-number-of-edges) the number of additions per step is fixed even when the rank skips a level.

## Prices and the remaining implication

Let $S$ pay for all rank thresholds, $M$ count the entries and $T$ count all listed raw edge occurrences. Under the **hypothetical** eventual ordinary size $`s\le n^A`$, the [same-length receiver](diagonal.md#model-and-same-length-price) costs at most

```math
S+2(n+1)s+T+2M+O(n^3+K)
```

binary gates and $`\lceil\log_2 K\rceil`$ NOTs. It uses the ordinary circuit only at a tie. At the family level the [diagonal receiver](diagonal.md#a-diagonal-that-eliminates-the-tie) instead takes a cover at order $`v=3u`$, with $`K\le\binom u2`$, and produces the answer at order $u$ for

```math
KS+T+2M+O(n^2+K)
```

binary gates and the same NOT count. No ordinary source is then needed. Select the last rank index meeting its own threshold along an optional chain. The next padding has that identical rank, so persistence rules out a tie on a no. Conversely [refine the NOT transcript by the answer](diagonal.md#why-arbitrary-ranks-are-the-core-difficulty) and put singleton guards labelled zero at odd ranks. These bounds take one polynomial exponent over all sufficiently large native lengths. No inference is made from an unspecified subsequence.

**Decision for reuse.** Retire bounded comparison certificates with raw lists as a route to a growing saving. The unrestricted version already contains a scalar solution in its rank cuts in the converse construction. Reopen a construction only with a reason that the ordinary source supplies such cuts and guards jointly at one fixed degree. The conditional budget for native HC and the K3 budget are unchanged. This is a decisive obstruction for the specified comparison classes, with an exact equivalence at the unrestricted boundary.

**Distinct successor.** Test whether the obstruction survives one comparison summing arbitrary nonnegative weights of triangles, with unbounded reuse of edges inside it. Adding a single edge can complete many triangles, and the lost occurrences at a core edge now exceed the range of (8). A proposed improvement must account for those simultaneous gains and losses. On the other side, the degree-count example in [the boundary tests](scores.md#boundary-tests) shows what many comparisons can do on the hidden-clique family alone. A redesigned rank must still serve all native inputs.

## Evidence and prior work

* The [parent pricing argument, equation (4)](https://github.com/amcnamara/research-complexity/blob/cb736ab5cc9200e17e66eda2d403d9d80becb609/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-live/pricing.md#a-weight-is-enough) already permits directional sets under ordinary size, including arbitrary positive guards. [Fathi v1, Lemma 7 and (6), pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) supplies the transcript cuts. The PDF was checked against the [repository digest](https://github.com/amcnamara/research-complexity/blob/7720f931e2d0a25c852758ffe5ad146e62a7e6b9/metrics/2026-12-25-circuits/documents.tsv). [Tarski, Theorem 1, p. 286](https://msp.org/pjm/1955/5-2/pjm-v5-n2-p.pdf#page=128) gives the greatest fixed point. Here the consecutive equal values on a chain of native copies remove the ordinary-size premise for that direction, and the converse needs only singletons.
* [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives fixed-width positive bands and fixed savings. The degree there depends on width. [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) supplies polynomial positive circuits for weighted threshold functions. Splitting unbounded fan-in into binary gates costs a polynomial. Our obstruction concerns how few of these tests can witness a rank threshold, even granting the tests for free.
* [GLOBAL at the assigned revision](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/result.md) limits readout from relabelled transcript scores and weight. [Here](scores.md#boundary-tests) the guards see raw inputs and the weighted tests are on the edges themselves or local functions of them. [The paired-window calculation](slices.md#implication-for-tests-on-moving-windows) uses only the published alternating-list telescope. It verifies no localization claim.
* [LIMIT, equation (5)](https://github.com/amcnamara/research-complexity/blob/f2f7757e934c7be460b6883a14b0e3aac6ca46a2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-guards/restriction.md#a-one-sided-vertex-restriction) bounds support for a single DNF. [Lovett, Wu and Zhang, Lemma 2.12](https://arxiv.org/pdf/1909.10658v2#page=10) bounds useful indices for independent bit restrictions. [Rossman, Theorem 3](https://doi.org/10.4230/LIPIcs.ITCS.2021.70) controls size shrinkage under independent restrictions. The ordered argument here handles one-sided correlated vertex fixings and all prefixes at once.
* **Priority open.** Searched the shared index by operation and semantic proximity and the academic graph for negations, inversion complexity, decision lists and weighted monotone thresholds. The graph reports S2AG CS v2 dated 2026-11-10, partial CS citations from 2020 onward, July 2026 Crossref links and arXiv metadata through 2026-12-25. Checked incoming and outgoing records where available under the preprint and publication identifiers, including both decision-list works and the conference and journal threshold papers. Some records have no references in the snapshot. The published Rossman DOI, Tarski and Fathi lacked local matches, and Kardeş had only a preprint match. The linked primary texts supply the comparisons. Missing links, later versions and unrelated uses of the word score limit priority conclusions.

## Replay and coverage

The separate checkpoints are [diagonal](https://github.com/amcnamara/research-complexity/commit/1473e916fc734dd69f5936e64c87bceb15641e0e), [weighted](https://github.com/amcnamara/research-complexity/commit/64f104be51b75614c467df959bf81ea240034bb7), [ordered](https://github.com/amcnamara/research-complexity/commit/e62d6034be378c47c5abd8384bff7a0d02992391), [features](https://github.com/amcnamara/research-complexity/commit/95a8de621f8bd152806976f257cd26cd2b6e15e0) and [paired weights](https://github.com/amcnamara/research-complexity/commit/b598232b6d226cc8ed61195ed92d4e7cf39baa25). From the repository root run

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers
for f in "$d"/*.py; do python3 -B "$f"; done
(cd lean && for f in ../"$d"/*.lean; do ~/.elan/bin/lean -t0 -DwarningAsError=true "$f"; done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* Lean 4.19.0 with Std checked [diagonal selection and the tie](Diagonal.lean), [stable states and capacity](Swap.lean), [ordered traces](Ordered.lean), [gain accounting](Gains.lean) and [skipped ranks and clipping](Slices.lean). All 17 declarations printed only subsets of `propext`, `Classical.choice` and `Quot.sound`.
* Python 3.14 checked [227,239 rank paths](diagonal.py), including 101,727 with non-prefix qualifying indices, 2,419,282 suffix comparisons, 420,620 guard persistence cases and 16,128 label cases. [Swaps](scores.py), [first choices](ordered.py) and [feature losses](features.py) have their counts in the corresponding notes. A separate [128-vertex sampling control](scores.md#checks-and-a-failed-finite-control) exhausted the proposal limit outside the guaranteed range. The default 160-vertex case passed.
* These checks leave the graph embeddings, asymptotic probability and potential estimates, full circuit construction and costs as hand arguments. The result awaits independent review. A direct adverse test is to let all certificates change after each step and force the rank to skip prescribed slices. Check that the fixed-size fill respects every prefix before applying the next certificate.
