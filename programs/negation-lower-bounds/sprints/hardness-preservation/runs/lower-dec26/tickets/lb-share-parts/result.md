# How many graph counts can carry the K3 pins?

**Decision for [transfer](https://github.com/amcnamara/research-complexity/blob/743ffdc3573bceec9cc76133aa753cbc8a08cd14/programs/negation-lower-bounds/OBLIGATIONS.md), candidate.** Exact matching is impossible for a range of fixed partitions, including two sufficiently unequal linear classes. For two nearly equal classes there is a sharp test at the leading logarithmic scale. **Exact deterministic matching for balanced halves or for some other fixed number of classes remains open.** One deterministic increasing rule can already match all the named counts to any prescribed fixed inverse-polynomial relative precision, with the number of classes fixed after choosing the precision.

Use [Kardeş v1, equation (6), p. 7](https://arxiv.org/pdf/2612.00464v1#page=7) with the [fixed seed, lengths and labels](https://github.com/amcnamara/research-complexity/blob/743ffdc3573bceec9cc76133aa753cbc8a08cd14/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). K3 takes majority of two tree votes and HALF-CLIQUE on $`Q=\binom w2`$ edges with $`w=\lfloor\sqrt{n/8}\rfloor`$. The candidate control can read the whole tree word and counts on $d$ disjoint graph classes fixed at each length. It must be increasing on the whole cube, with the original ignored suffix. The observations count accepting words at **each remaining weight**, fixing **either value of each named bit**. These same data give rejections by subtraction and pivotal counts by differencing.

## The exact test and the one-quarter threshold

The [previous exclusion of one graph count](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/result.md) found a strict entropy cost at a sparse bias. Several counts can hide that cost in opposite deviations. The pins still constrain how much they can hide.

Count missing edges $S$ and rejections. Write $`N_i`$ for the class sizes and $`j=\lfloor\log_2(Q/m)\rfloor`$ for the original depth parameter at seed size $m$. Let $b$ be the minimum number of zeros defeating a seed, $`t=jb`$, $`L=t\ln w`$, and $`s_0`$ the first missing count where the mean independence number of the missing graph is at most $`\lceil w/2\rceil`$. Use zero probability $`q=(s_0-u\sqrt{s_0L})/Q`$ for $`0\lt u\le1`$. On HALF-CLIQUE rejection $E$ define
```math
g=-\ln\Pr(E),\qquad
\rho_w=\frac{\mathbb E[S\mid E]-Qq}{\sqrt{2Qq g}} .
```

1. [The direction argument](directions.md) forces the normalized class deviations given control rejection onto the nonnegative unit sphere. For $`a_i=\sqrt{\lim N_i/Q}`$ on the positive limiting fractions and $`\rho=\lim\rho_w`$, their limiting mean must be $`\rho a`$. Outside a vanishing set of biases their dot product with $a$ must itself be $`\rho`$. This uses the same ordered table across biases. It permits arbitrary redesign on the tree.
2. [The finite test (8)](geometry.md) characterizes feasibility of those moments for every fixed $d$. For two or three positive fractions it reduces to $`\rho^2\ge\max_i a_i^2`$. Two classes force exactly two opposite deviations with equal probabilities. Since $`\rho_w\le1-c_*`$, this excludes sufficiently unequal pairs of classes at unlimited cost. For all fixed $d$, $`\rho\sum_i a_i\ge1`$ excludes a neighborhood of a single dominant class even with all limiting fractions positive.
3. [The slope comparison (27)–(28)](curve.md) is exact for the leading rate of graph votes on balanced counts. Along any uniformly convergent subsequence of $`\sqrt{2g/L}`$, the limit must have all secant slopes at least $`1/\sqrt d`$. Conversely that condition gives one deterministic increasing graph vote on balanced classes matching the entire limiting rate curve and the leading class shifts at interior differentiability points. For two halves it realizes the two opposite deviations there.

In particular an upper bound $`g(u)\le(1/4-\epsilon)u^2L`$ for even one fixed $`u\gt0`$, fixed $`\epsilon\gt0`$ and a subsequence of lengths would exclude all two-class matches on that sequence by [equation (9)](geometry.md#a-consequence-across-a-whole-interval-of-biases). For a quadratic limiting rate this is the sharp comparison at leading order. Equality or an upper bound above one quarter gives no exact construction. The available [graph estimate (14)](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/deviations.md) only supplies an upper coefficient strictly below one half. The slope comparison here uses no proposed external improvement.

## How close deterministic counts get

| Construction on the whole cube | Guarantee |
|---|---|
| Two sufficiently unequal classes of fixed proportions $`1/D,1-1/D`$ | [The optimal worst relative error](stability.md) over both colors of the pins and the tree pivotal counts together is $`\Theta_D(\sqrt{L/w})`$. Raw pins alone have lower bound $`\Omega_D(t/w)`$ and upper bound $`O_D(\sqrt{L/w})`$. |
| For each fixed $`A\gt0`$, sufficiently many fixed equal classes plus a bounded remainder | [One deterministic control](precision.md) has relative error at most $`n^{-A}`$ in both colors at every named pin and every weight, and in all tree pivotal counts. Even individual graph pivotal probabilities match relatively at the sparse biases. The very first graph crossing is missing. |
| One distribution over ordered controls on a fixed partition | [All pins exactly in expectation](mixture.md), passing [the averaged label entropy bound](cost.md) at every bias. The independent draw is an extra resource. [The first graph layers](entry.md) exclude implementing these particular conditional probabilities literally. |

The deterministic construction compares the [growth of the graph rejection fractions](growth.md) with the drift of an upper quantile of the [sum of the largest and smallest class counts](extremes.md). A marked extreme, including any tied one, has many distinct neighbors farther out in the tail. Their masses bound the probability that adding one edge changes the score. The quantile thresholds therefore move in the required order. [Breaking ties by the maximum and then the entire sorted vector](refinement.md) gives arbitrary fixed polynomial precision. [Forcing short paths in the branches](relative.md#4-transferring-the-error-to-every-full-count) controls the tails where rounding would lose an entire graph color.

**Circuit cost.** Each deterministic graph construction uses $`O_d(Q^2)`$ positive gates. The mixture has a direct $`O(Q^3)`$ graph bound per draw. Reusing the original branches gives full upper bounds by adding $`O(2^j m2^m)`$ for seed tables and tree gates. Retaining those branches allows a restriction to a hard seed. These controls give no polynomial positive upper bound for the whole output. Count each physical binary AND and OR and unary NOT once, including input negations. Constants, wires and fan-out are free. The positive constructions need no NOT gates. No argument here charges formula expansion, settles [signed cost transfer](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/projection.md), or changes the K3 negation budget.

**Next decision.** Check (20), (24) and the use of conditional total variance in (1) independently. A sharper graph estimate could decide exclusion for two classes via (27). For a larger fixed number, an exact construction would need to repair the lost graph crossings by moving contributions between tree and graph ranks of the same total, preserving all tree incidences and both orders. An approximation to any one fixed polynomial precision cannot by itself exclude this. The [ordered trades](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/ambiguity.md) explain why one cannot simply assume rank-by-rank graph equality.

## Attribution and verification

* [Ellis, Keller and Lifshitz v2, Theorem 1.6](https://arxiv.org/pdf/1702.01675v2#page=4) gives the weak biased inequality used in (4). See the [journal version](https://doi.org/10.1016/j.jcta.2018.12.001). Compare [Bobkov and Götze, Theorem 3.2 and Lemma 3.3](https://www-users.cse.umn.edu/~bobko001/papers/1999_PTRF_BG.pdf#page=15) and the [journal record](https://doi.org/10.1007/s004400050225) on product inequalities. The one-sided estimate for the needed boundary is derived in (11).
* [Coolen and Coolen-Maturi, section 3](https://maths.dur.ac.uk/stats/people/fc/Coolen-DepCos12-preprint-online.pdf#page=10) and the [published chapter](https://doi.org/10.1007/978-3-642-30662-4_8) treat averages given several type counts. Here a deterministic control must be constant on each count class for each fixed tree word. [D’Andrea and De Sanctis v1, Theorem 2](https://arxiv.org/pdf/1208.4702v1#page=9) and the [journal version](https://doi.org/10.1239/jap/1437658612) address realization of the ordinary system signature. The simultaneous named incidences and the prescribed class action are additional requirements.

I compared the shared semantic and academic indexes and searched current sources under edge isoperimetry, conditional counts, survival signatures, quantiles, order statistics and realization. The local coverage reports S2AG CS of 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref to arXiv of 2026-07 and arXiv metadata through 2026-12-25. Checking preprint and journal identifiers where located gave one S2AG citation for the biased inequality and 78 for the multi-type chapter, with no indexed references for either. The product paper, the ordinary signature characterization and the Kardeş preprint lacked resolved S2AG coverage. Crossref supplied one citing record for the signature preprint. I found no separate arXiv identifiers for the product paper or multi-type chapter. The locators above refer to the linked accessible texts. These coverage gaps leave priority open.

**Partial verification.** Thirteen local Lean statements passed with reported axioms contained in `propext`, `Classical.choice` and `Quot.sound`. [Plane.lean](Plane.lean) covers the two-coordinate algebra and a necessary edge bound. [Quantiles.lean](Quantiles.lean) covers ordered upper quantiles and the taper in the mixture. [Clipping.lean](Clipping.lean) checks the tangent square and clipping argument. [Transfers.lean](Transfers.lean) checks the marked injection for (20). The asymptotic estimates, probability interpretations, higher-dimensional transfers and K3 applications are hand arguments awaiting independent review.

[quantiles.py](quantiles.py) checks the common mixture on 36 synthetic profiles with 44,820 entries and three small HALF-CLIQUE examples. [transfers.py](transfers.py) checks the marked and multiple transfers for three through five classes, including ties, and the order and incidences for 12 synthetic examples. It also retains a failing synthetic order test. For $`w=5,6,7`$ none of the tested $`3\le D\le\min(7,\lfloor Q/2\rfloor)`$ gave nonincreasing refined thresholds with the test floor. These small examples lack the sufficient growth versus drift hypothesis. They furnish no evidence for an exact K3 realization.

Run from the research checkout with the existing pinned sibling build.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts"
python3 -B "$ev/quantiles.py"
python3 -B "$ev/transfers.py"
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  for f in Plane Quantiles Clipping Transfers
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/$f.lean"
  done
)
node --test graph/test_markdown_math.cjs
```
