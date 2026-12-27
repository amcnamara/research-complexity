# Verifying the return argument

From the repository root run

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise
sh "$d/verify.sh"
python3 -B "$d/replay.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The shell check uses Lean 4.19.0 and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Set `MATH_PACKAGES` to the package directory if necessary. The script reads the two pinned sources through Git and builds in an isolated temporary directory. Compilation uses `--trust=0` and treats warnings as errors.

## Lean boundary

The new results were checked with `#print axioms` returning only `propext`, `Classical.choice` and `Quot.sound`.

* [Peeling.lean](Peeling.lean) proves `peel` and `retain`. The potential sums thresholds of groups still occupied. Removing one deficient group loses at most the potential decrease even with arbitrary overlap. At the end, let $s$ be the initial good edge set and $J$ the retained edges. If lost rows have original mass $l$, the mass lost from $s$ is at least $`l-b`$ and at most $`l/2+\sum_i c_i`$, where $`c_i`$ are column thresholds. This gives (1) of [the lemma](returns.md#a-finite-deletion-lemma).
* [Excursions.lean](Excursions.lean) proves `excursion` by induction on arbitrary depth for two real projections. It uses `Surviving.witness` from [Returns.lean](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/Returns.lean) with its [pinned import](https://github.com/amcnamara/research-complexity/blob/27305dbe9de308ef517c17b7137cecea7ae875ff/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-two/Midpoint.lean). That two-tail union bound is the only earlier walk lemma used. No midpoint factorization is needed for the new walk.
* [CommonRows.lean](CommonRows.lean) proves `CommonRows.common`, joining the two arguments. Take $`p(u,v)`$ to be the original joint mass on good edges and zero elsewhere. Take $`\mu,\nu`$ to be the original positive marginals. If the good mass is at least $`1-b`$ and its row masses are at most $`\mu`$, there is one set $D$ with loss at most $`2(b+4|\mathcal A|\theta)`$. For every event $A$, every start in $`D\cap A`$ and **any** two projection sequences satisfying the unnormalized tail bounds $`\mu(u)/8`$ and $`\theta\nu(v)`$, it supplies an endpoint in $`D\cap A`$ with errors at most $`2k\tau`$ at depth $k$. Thus (3) implies (4) of [the lemma](returns.md#returning-through-the-same-set-at-every-step) on taking $`\theta=\theta_F`$. Zero-weight edges may be included in the finsets. Each selected step has positive weight.
* The script also checks the earlier [greedy lists and test estimate](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/Direction.lean) from the power argument. The two threshold choices concern separate applications of those bounds.

The construction of a transcript realizing the tails, its stage and bit bounds, the application to forecast scores, the sign test, graph protocol, minimax, cover sampling and the [feedback comparison](controls.md) remain mathematical arguments. The Lean statement takes the tails as hypotheses. The proof of the full theorem awaits independent review.

## Finite tests and a quantifier check

[replay.py](replay.py) uses integer arithmetic or exact fractions. It returned these counts.

| Test | Cases | Scope |
|---|---|---|
| Pruning | 41,088 | Every edge of a three-by-two array absent or good or bad of weight one or two, positive marginal supports, three threshold scales |
| Deletion recursion | 87,870 | States reached over all available deletion orders, including 28,080 newly deficient group incidences |
| Feedback | 3,296 | Within-interval masks and permitted labels at two rows and two columns, then all words and request sizes at four |
| Neighbor sets | 245,253 | Four indices, five possible threshold patterns per pair and three list bounds, with 65,070 anchors and 43,372 extra observer deletions |
| Overlap | 1,063 | Four indices, normalized true sign, arbitrary false comparisons at a covered question and either default |

In the last test extra comparisons away from the question may only discard more false indices on the success event. The counts test local implications. They do not simulate the full existence proof. Further assertions check the mass, selection, distance and advantage constants.

**Why the endpoint can depend on the directions.** Take one column and $`m=10^{38}n^2`$ equally likely rows with $f$ the respective Euclidean basis vectors. All forecasts from step one equal the uniform mean. For every unit direction the variance of its first projection is at most $`1/m`$. Thus the tail at $`\tau=10^{-14}`$ is at most $`1/(m\tau^2)=\theta_F`$. All later tails vanish. A set of exactly $`4\theta_F m`$ rows reaches the return threshold. Yet at any proposed endpoint its own basis direction gives error $`1-1/m\gt 2K\tau`$. A single endpoint working for every observer direction would be a false strengthening of the lemma. This example concerns the vector lemma alone. The chain asks for one endpoint per pair of directions and never sends its name.
