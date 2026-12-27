# What is proved and how to replay it

This is the ESCAPE author's comparison for the circuit obligation. The new upper bounds, method limits and adaptive implication await independent verification. The three premise lower bound has a separate [CHECK verdict](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md). None of the computations here verifies those three inputs.

* [Groups](groups.md) changes the partition in the supervisor's direct separator. At $`P^8`$ the saving is six for all request matchings with the specified core constant, eleven with the stated label order. These are all-orders guarantees. The one-bit larger savings on the stated subsequence use rounding.
* [Returns](returns.md) gives the explicit recursion a width ceiling of ten at the same cap. It counts required answers on legal tests, regardless of the internal gates used to compute them.
* [Routing](routing.md) makes each source variable contribute one rank unit under all allowed partitions at once. [Adaptive choices](adaptive.md) handles both signs of certificates without opening the NOTs on hypothetical inputs. A direct construction using short certificates and saving a growing number of NOTs would already give one polynomial degree for binary span windows of unbounded width. This remains a conditional implication. A new monotone decision on such windows, or a labelled producer with neither kind of certificate and a cheap simultaneous implementation, would evade the explicit return count.

## Tests

From the repository root run these commands. The Lean check uses the existing Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b` with the repository's Lean 4.19.0 and Python 3.14.0 for the finite tests.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct
python3 -B "$d/groups.py"
python3 -B "$d/projection.py"
python3 -B "$d/chain.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Returns Adaptive
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The [first replay](groups.py) and [first Lean file](Returns.lean) are described in [returns.md](returns.md#verification). The [second replay](projection.py) uses a cycle on 17 vertices with all distance-two chords. On an eight-edge path two unary permissions feed a single odd equation through equality arms. The sole public charge is outside the path. All four source assignments give the expected coherent choices. The negative case has one collection of covering tables on the union of all padding tuples. Enumeration of all 833 groups of one to three vertices, including disconnected ones, and all their local permission and padding choices gives 112,619 nonempty lists with the predicted rank. This tests additivity group by group and the two different uses of the order closures.

The [chain replay](chain.py) uses eight edges, three initially zero, and all 28 cuts of size six as abstract possible crossing sets. On all 3,360 paired transitions the first move is uniform among one edges in either direction. Every chosen cut catches at least three of the five possibilities. The example combines a positive maximum test, a negative minimum test and a two-rank conjunction chosen by the earlier answers. Over all 42,000 complete chains the script checks 233,300 intervals of disagreement at a first differing bit. It finds 6,850 decreases of the later-bit suffix while the whole word is nondecreasing. It also finds 67,500 pairs of changes crossing a unit increment between observations on the chosen cut. The intermediate test in the equality argument handles exactly this issue.

[Adaptive.lean](Adaptive.lean) verifies the rational mass contraction for a hit with the assumed fraction of choices, the potential inequality for a persisting certificate, the sum of the tail under the step estimate, and the final weighted averaging inequality. Use potential $`\sum_i 2^{g-X_i(t)}`$ after entry and $`\delta=\rho/4`$ for the contraction. Its initial value is at most $`p2^g`$, and its expectation or the bad-time probability can be set to zero beyond the horizon. In the final averaging lemma the sets index entire chains, observation times and prefixes. The four declarations list only `propext`, `Classical.choice` and `Quot.sound`. The routing, rank identity, probability law and its reversal, application at a stopping time, and circuit implementation remain hand arguments.

## Source comparison

The [supervisor's rank construction](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) adapts [Kardeş, v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) of 30 November 2026, a public preprint. That lemma clips a monotone Boolean function to consecutive weights at a width-dependent size exponent. Here the clipped inputs are affine boundary lists of the given host, which can change the total extension. [SUPPORT](https://github.com/amcnamara/research-complexity/blob/2e2df0cecf97652cac445709cd29de5f07ed3c5c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md) gives the moving-offset argument for global weight. The concurrent [supervisor histogram report](https://github.com/amcnamara/research-complexity/blob/5269bf6978608dfbb7eab23e3fbbaf69ca6fa073/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-171842-profiles.md) uses a single bounded partition and identical copies of every local position type. It also gives the reverse affine padding calculation used here. The extension in this ticket permits probes of different and growing partitions supplied by a certificate on just one sign at each prefix. A uniform offset shared by all partitions is unnecessary. Neither reduction treats an arbitrary observation of the labelled input as a rank test.

For the graph comparison I consulted [Kleinberg and Rubinfeld](https://doi.org/10.1109/SFCS.1996.548467), [Chuzhoy and Nimavat v2](https://arxiv.org/pdf/1901.09349v2#page=3), and the linear map estimate recorded in [Jukna, Theorem 13.18](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=383). The direct proof specifies which end of each walk may intersect another and charges one long arm per **input**, independent of its matrix multiplicity. The stronger optional minor estimate is used as stated, without auditing its proof. The general [SYNTH conversion](https://github.com/amcnamara/research-complexity/blob/3f8769b694c08574d0b76b57fd8e7f15610b4868/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/conversion.md) gives a separate simulation with a possible increase of cap exponent. It is unnecessary to round down that price or to transfer certificates to hypothetical assignments.

The program index search covered span windows, monotone simulation and rank observations. Academic title and citation checks included arXiv:2612.00464, arXiv:1901.09349 and DOI 10.1109/SFCS.1996.548467. The local snapshots reported S2AG CS on 10 November 2026 with citing years from 2020, arXiv metadata through 25 December and Crossref mappings through July. The new preprint lacked a resolved S2AG ID. The partial 26 December OpenAlex update and external searches do not settle coverage or priority. I make no independent novelty claim.
