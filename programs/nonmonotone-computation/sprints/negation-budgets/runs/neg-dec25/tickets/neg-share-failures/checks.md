# SHARE decision on failed-draw multiplicity

**Candidate verdict.** Logarithmic cones fail even with completely unrestricted output on bad draws. The [optimal worst-input success](result.md) is $`\Theta(1/\log\log n)`$ under that cap. The upper bound permits arbitrary total circuit size. The lower construction uses only conjunctions of primary literals, with polynomially many gates across the entire nonuniform table of draws.

The same finite law of DAGs is used independently of the input. On **each** orientation of the $`\binom n2`$ independent comparisons, success requires exactly one flag in total and a valid winner or directed cycle. Every binary AND, binary OR and unary NOT costs one in total size. For each flag count the distinct ORs and NOTs other than primary input complements in its cone. Wires and fan-out are free. At success $`2/3`$ or more, with probability at least $`1/6`$ the drawn DAG has at least $`n^{7/3}`$ oriented triangle flags each above $`10^{-5} n^{1/9}`$ in this count, for $`n\ge10^{72}`$. No multiplication of overlapping cones into global size is justified.

This addresses [reuse](../../../../../../OBLIGATIONS.md) for a relation with multiple flags. It does not settle the one-output decision question or give a lower bound on general Boolean circuits.

## Why the answer changed

At `879bd20832e4e1196e8ad1ce9f03954332f98b51` I knew my earlier signed comparisons and the stated bounded-mean control. Before testing I tentatively expected unbounded errors to help through rare draws with many flags. They do allow cheap coverage. But for selection, a single flag chosen in a successful block usually remains on when other blocks are activated. This can be tested by reusing **the same circuit draw** on a chain of inputs in the proof. Intervening failures cannot erase the conflict between two persistent choices. No simultaneous guarantee for a whole chain is assumed.

| Argument | Cost or decision |
| --- | --- |
| [Per-cone tests](cones.md) and [persistence](persistence.md) at `a8fe08c762e49903e5ecf3dd74adde1dfb599f11` | Flatten through ANDs only to at most $`2r+1`$ tests for cone charge $r$. Restrict the pool, bound all simultaneously true requirements, select the flag, **then** expose the unused labels. |
| [Harmonic bound](result.md) and [matching construction](weights.md) at `ea13dd2bd20f03977daef40fc72c7f6e2cc0a7c9` | Protected successes in the newest block are disjoint. Independently, permutations with a stopping label give reciprocal loss weights, with total in $`[1/216,1+2H_n/3]`$. One shared rate of thinning suffices. |
| [Numerical thresholds and table](sizes.md) at `4ccbdc5d8b7e4617da870ed48d08dc48c8fc5390` | One finite instantiation of (9). A uniform table with $`O(n^2\log\log n)`$ draws and $`O(n^6\log\log n)`$ total gates preserves the success order. The fair index chooses the circuit externally. |
| [Winnerless inputs and coverage](coverage.md) | For any subpolynomial threshold and $`0\lt \xi\lt 3`$, pointwise success $s$ forces at least $`n^{3-\xi}`$ triples with an orientation above threshold with probability at least $`s-o(1)`$. This works if success allows any fixed positive maximum number of valid flags. It also follows from coverage with bounded mean. |
| [One-draw aggregation](multiplicity.md) at `ace1f835623637bf45b50566e3e684619225b0fe` | Unrestricted failures break the inference from success to bounded expected valid count. A universal signed expansion in products of asserted flags needs exponential cost in the square root of the mask length, **before** substitution. This is a narrower obstruction than the circuit argument. |

**Controls.** AND each flag with its validity cube. This adds $`O(n^3)`$ ordinary gates, no charged gates and cannot destroy any success. The proof even works when any number of invalid flags may accompany the unique valid one. Requiring only coverage allows every bare test at zero cone charge. With logarithmic cones and constant coverage, (15) forces order $`\log n/\log\log n`$ valid flags together with constant probability on some winnerless input. The construction attaining the optimal success order also has unbounded mean on explicit stacked inputs.

## Relationship to existing results

* [Potechin and Zhang, ICALP 2024, Definition 30](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) give the underlying ordering violations. [The earlier exact review](https://github.com/amcnamara/research-complexity/blob/0b4b530e89a03264404a378fbfb585751fde1b1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-tournament/review.md) concerns exact selection and lists. The [sharper exact mass input](https://github.com/amcnamara/research-complexity/blob/3ea46ef2d1480e6d754ac92f6c79df35fd3e2c9f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-thirteen/review.md) is only an exact baseline. The present proof reuses the elementary matching estimate on comparisons disjoint from a label.
* [The bounded-mean argument (1)](https://github.com/amcnamara/research-complexity/blob/3cd4c16d9b63a1425d8a61a0d912ee46cead8c95/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-090558-random.md#decision) gives the earlier control and identifies the missing hypothesis. The [separate additive-error result](https://github.com/amcnamara/research-complexity/blob/150524b8f2e26ccc14fed58822e53d323ee8a09f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/result.md) and its [published confirmation](https://github.com/amcnamara/research-complexity/blob/6cc19c7b636334ebc47c44d2caac9c798dd56303/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-approx/review.md) are outside this proof. The use of actual random blocks and the order of revealing inactive labels replace signed measures entirely.
* [Newport, Lemma 3.1 and Theorem 3.2](https://arxiv.org/pdf/1405.7300#page=5) use a hitting game with a fixed proposed set. Compare [the project isolation comparison](https://github.com/amcnamara/research-complexity/blob/879bd20832e4e1196e8ad1ce9f03954332f98b51/branches/the-harmonic-cost-of-thinning-a-small-witness-set.md) for a different pruning problem and [Ben Daniel, Hexagon version 1, December 18, Lemma 4.1](https://hexagonmath.org/pdf/2612.03796v1#page=9) for the exact fixed-set harmonic law. The latter was located after the chain calculation. This is the Hexagon identifier. Treat the preprint as an external comparison only. Here even the set of asserted blocks can depend on the active input.
* For (12) compare the Boolean monomial bounds of [Buhrman and de Wolf, Theorem 8](https://arxiv.org/pdf/cs/9910010#page=15) and [Huang and Viola, Claim 1.8](https://www.khoury.northeastern.edu/home/viola/papers/Huang-Viola-degree-weight.pdf#page=3). The latter claim was visible in the indexed primary text, with direct reopening unavailable. Restriction and interpolation in (12) use only a singleton gap and a bound on other masks. No numerical lower bound from these papers is assumed.

I searched the shared and historical indexes, academic graph and public sources for randomized unambiguous selection, tournament witnesses, witness isolation, harmonic sampling, radio contention, reciprocal indegree and approximate monomial support and weight. The S2AG CS snapshot dated November 10, 2026 covers citing years from 2020 and abstracts from 2018. Crossref to arXiv runs through July 2026 and arXiv metadata through December 25. Some vectors were stale. The graph returned 30 S2AG citing records for `cs/9910010` and its conference DOI, 13 for `1405.7300`. These are incomplete searches. Priority is open.

## Verification boundary

* [Sampling.lean](Sampling.lean) proves `Sample.half_moment`, the first inequality of (5) after multiplying by the number of subsets. [Protect.lean](Protect.lean) proves `Protect.probability` for arbitrary sets of promoted labels with the indicated individual inclusion probabilities. All submoves are covered at once by the union of true requirements and at most one extra name per test.
* [Arrival.lean](Arrival.lean) proves `Arrival.harmonic`, the permutation count for valid and consistent protected choices. [Loss.lean](Loss.lean) proves `Reciprocal.Tournament.winnerless` from the tournament axioms. Grouping by the count of strictly smaller loss totals yields $`1/96`$ for the rotated sum divided by three, sufficient for (10). These two files were first delivered at `18b447c93a262cc6d534191dd4fb1b67a7b9afb2`.
* All four declarations report only `propext`, `Classical.choice` and `Quot.sound`. Gate flattening, the pool argument, the conditional probability model connecting the lemmas, final estimates, circuit implementation and (12)–(15) are hand arguments.
* [Checks](checks.py) test all 4,096 firing systems on three blocks. Exactly 61 attain the protected harmonic bound. Without protection 24 systems are always unique. The checks also cover 10,415 exclusion inequalities, 165,691 subinsertions avoiding designated names, pair swaps and the derivative coefficients through degree 32. [Construction replay](weights.py) checks all masks of losing opponents for the probe, then every one of 33,864 tournaments on three through six vertices. It computes the exact singleton probabilities at **all** rates. Minimum observed mixture success was $`15/512`$. Both scripts were delivered with (12).

**Next decision.** Independent review should start with the all-draw quantifiers in (8)–(9) and the conjunction construction giving the matching success probability. In the proof the main issue to reconstruct is (4), particularly the union over true subfamilies before selection and the conditional exposure in (7). A separate useful question is the optimal polynomial exponent for constant success, since the present result gives a necessary power and does not determine the best one.

## Replay

Run in Bash from the checkout root, with the sibling `../math` checkout using Lean 4.19.0 and clean mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-failures
(
export PATH="$HOME/.elan/bin:$PATH"
td="$PWD/$d"
cd ../math || exit 1
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b && test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)" || exit 1
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Sampling Protect Arrival Loss; do
  lean -t0 -DwarningAsError=true -j 3 --root="$td" "$td/$file.lean"
done
)
python3 -B "$d/checks.py"
python3 -B "$d/weights.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```
