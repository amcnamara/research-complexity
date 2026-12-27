# How many calls do two independent path orders need?

**PATH candidate.** No fixed constant suffices. Logarithmically many calls per order suffice. In fact a polynomial-time computable cap $`q(u)\ge2`$ suffices **if and only if** it tends to infinity. This is a worst-case statement over all source tables separately at each size.

For $`u\ge2`$ let $`N=2^{u^2}`$ and $k$ be least with $`k!\ge N`$. A uniform labelled digraph with loops allowed and its independent uniform relabelling give different source bits with probability $\Delta$. On a directed path with $`k+3`$ vertices, draw two independent uniform orders. Run the same deterministic program on each and let $D$ be the probability of different outputs. There is no prescribed prefix or swap. Both constructions below give

```math
D=0\iff\Delta=0,\qquad
\sup_{\Delta\gt0}\left|\frac{D}{\Delta}-1\right|\longrightarrow0
```

for every growing cap as above. Each is a single uniform compiler with increasing unary size map, exact inclusive transfer in both directions, zero output off paths and at unused sizes, polynomial bit cost and only nonadaptive calls at size $u$. It inspects no source code. Both use the rank of that traversal alone. Neither needs the upper size bound in its description.

## Why the budget changes

If a fraction $p$ of path orders accept then $`D=2p(1-p)`$. The target $`1-2\Delta`$ is the size-weighted mean of **squared orbit biases** of the source signs. Thus the square of a single common signed acceptance mean must approximate this quantity. [The earlier fixed exchange](../logic-path-fidelity/result.md) at `867341d17871d6552ca64d5765f11ceae3d906cc` used two calls to get a good comparison bit. Using that bit directly on independent orders would nearly double a rare disagreement.

Write $`b=\min(q(u),\log_2 u)`$. The following bounds concern worst-case relative error on the positive instances. All programs are required to preserve zero.

| Guarantee | Bound | Main step |
|---|---|---|
| [Necessary](lower.md) for polynomially bounded $q$ | $`\Omega(1/(q\log(2q)))`$ | Freeze heavily queried orbits. Independent switches between balanced and constant behavior force a bounded-coefficient Bernstein polynomial whose square approximates the identity. |
| [Achieved with comparison slots](compiler.md) | $`O(1/\sqrt b)`$ | A short stationary walk gives proportional variance. Limit accepting thresholds per hit for relative error strictly below one at every size. |
| [Achieved with orbit sampling](scales.md) | $`O(\log^2(2b)/b)`$ | Use pilot majorities to locate orbit biases, multiply two later means, and switch to a coarse estimate near invariance. |

For growing caps up to logarithmic the exponent in the cap is one. The precise logarithmic factors are open. [Exact equality on every table](lower.md#exact-equality-and-sparse-tables) would fail with any number of calls because of a rational square obstruction. The claimed zero equivalence holds at every size.

The implementation with the better rate also works at $`k+1`$ vertices. With logarithmically many calls, at most $`k-1`$ vertices fail on a subsequence by [coverage](scales.md#fitting-actual-ranks), using the factorial lemma at `07a08d8508a93024be3a53e7e99bbe3aa02a86b1`. Length $k$ remains open. The proof of the requested call threshold at $`k+3`$ does not depend on that lemma.

## Attribution and limits

[Mendo, v5, Theorem 1](https://arxiv.org/pdf/1612.08923v5#page=5) presupposes independent Bernoulli inputs. [The comparison](compiler.md#the-independent-input-premise) identifies the missing input coin, stopping budget and auxiliary randomness. The construction here uses correlations under a bounded rank budget. The [Bernstein and binomial comparisons](lower.md#comparison-and-checks) concern probability polynomials and distribution estimation. The [collection-testing comparison](scales.md#evidence-and-limitations) concerns access to samples from selected distributions. None of these comparisons claims priority.

Both upper bounds use prior PATH expansion work at `c19951696a22f903c88b2ed672190cfbea6974ee` and the fixed-exchange revision above. The sharper estimate needs only the starting gap for two actions. Its underlying theorem input is [Kassabov, Theorem 3](https://arxiv.org/pdf/math/0505624#page=3), with [the earlier indexed implementation](../logic-path-density/generators.md). The shorter proof also uses [the finite torus walk, Construction 8.1 and Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69) and the previously amplified comparison list.

Local lexical, semantic, title and citation searches used Bernoulli factories, Bernstein polynomials, orbit comparisons, coin bias and collections of distributions. The S2AG CS subset dated 2026-11-10 limits both endpoints to CS and citing years to 2020 onward. The Crossref to arXiv data were dated 2026-07 and arXiv metadata ran through 2026-12-25. The legacy vectors were stale. The Mendo identifiers did not furnish a local citation trail. Direct reading of the paper and external literature queries supplemented the index. Priority remains open. This result concerns an oracle compiler for one encoding of bounded order invariance. It implies no running-time lower bound for general inspectors.

## Reproduction and next decision

From this directory run the following commands.

```sh
python3 -B switches.py
python3 -B checks.py
python3 -B finite.py
python3 -B scale_checks.py
```

[traversal.py](traversal.py) is the simpler executable version. Its full size-two test covers all 5,040 orders and 65,536 tables. At size four, [exact counting for four tables](compiler.md#finite-effect-of-the-per-hit-limit) covers all 479,001,600 orders. Limiting the acceptance per hit cut the single-flip absolute relative error from 93.70% to 3.15% and increased the first-loop error from 5.12% to 21.45%.

[scales.py](scales.py) is the sharper alternative with very large absolute constants. The available small instances use its adjacent-swap fallback. Its main branch has component and synthetic tests, including exact moment checks on a two-state chain. These finite experiments do not measure asymptotic exponents.

With pinned Lean 4.19.0, run the [overlap](lower.md#comparison-and-checks) and [moment](scales.md#evidence-and-limitations) commands. They check ordered-pair counting, collision charges and the second-moment arithmetic after selection. The norm bounds, probability estimates, approximation argument and full compilers require independent review. The next decision is to test the lower bound against an arbitrary sign choice depending on popular orbits and audit the conditional prefix and endpoint estimates in the stronger construction. A separate length question is whether an index space of only $`k!`$ orders can retain the rare-event guarantee when $`k!/N`$ stays bounded.
