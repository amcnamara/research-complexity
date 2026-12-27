# Evidence, sources and reproduction

## Scope of the new argument

I used the pinned [interval proof](https://github.com/amcnamara/research-complexity/blob/a4825d5274eb9911d8eb0c3d4e0fad4bdbfd9bcb/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-interval/result.md) for the tree witnesses, the rare graph jumps, the slack near the selected graph counts and the positive comparator. Its sufficient two-class quantile step has an unknown slope premise. I used [the earlier many-class test](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/extremes.md) for the small drift idea, including its single-coordinate option, [the fixed-pattern calculation](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/precision.md#1-a-separate-quantile-for-each-remainder) for the bounded remainder, and [the product proof](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/growth.md) for the actual graph estimate. The earlier approximation rounds the graph quantile to its support and retains both original branches. The present proof averages real quantiles first, repairs the common error on entire graph layers, and moves fractional **tree counts** on one fixed active total at a time. This changes both the error guarantee and the cost of the complete circuit.

## External comparisons

* [Kardeş v1, equation (6), p. 7](https://arxiv.org/pdf/2612.00464v1#page=7) supplies the majority construction. We keep the [host's lengths, labels and rounding](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). The comparison remains at the original full length.
* [D’Andrea and De Sanctis v1, Proposition 1 and Theorem 2](https://arxiv.org/pdf/1208.4702v1#page=8) and [the journal edition](https://doi.org/10.1239/jap/1437658612) characterize ordinary system signatures using shadows. Here the upper-shadow inequalities across tree ranks are used simultaneously for a family indexed by graph counts. The graph incidence columns in (5) are additional constraints.
* [Coolen and Coolen-Maturi, section 3, pp. 10–11](https://maths.dur.ac.uk/stats/people/fc/Coolen-DepCos12-preprint-online.pdf#page=10) and [the published chapter](https://doi.org/10.1007/978-3-642-30662-4_8) use averages conditional on component type counts. Here a uniform conditional average is just an intermediate quantity. The final output must be constant across each graph split at a fixed tree word.
* Compare [Bobkov and Götze, Theorem 3.2 and Lemma 3.3](https://www-users.cse.umn.edu/~bobko001/papers/1999_PTRF_BG.pdf#page=15) and [the journal article](https://doi.org/10.1007/s004400050225) for functional inequalities on product spaces. We need a one-sided outer boundary, including arbitrarily small coordinate atom probabilities. [Equation (12)](bound.md) includes the direct argument and constants used here.

I searched the shared program index and cumulative history, the academic graph and current primary sources under monotone layer marginals, survival signatures, product inequalities, integer incidences and hypergeometric quantiles. The local snapshot reported S2AG CS v2 dated 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref to arXiv from July 2026, arXiv metadata through 2026-12-25 and selected dated updates. Reference and citing checks under the preprint and publication identifiers where located returned 78 citing records and no outgoing S2AG references for the multi-type chapter. Local S2AG identifiers did not resolve for the other three works. Crossref returned one citing record for the ordinary-signature preprint and a local OpenAlex update five citing records for Kardeş. I did not resolve a separate journal edition for the Kardeş preprint or arXiv editions for the chapter or product inequality paper. The comparison concerns the specified editions. Priority remains open.

## Formal and finite tests

Ten printed Lean declarations passed with trust zero and warnings treated as errors. The reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`.

* [Moments.lean](Moments.lean) checks conditional averaging, sum of the large incidences, pattern averaging, the sample-size ratio, the two-layer correction (8), one weighted transfer and the integral terminal column argument. In the scalar transfer identity use an arbitrary observation divided by its cell weight. Subtracting the two affine decrements works also when they are equal.
* [Pass.lean](Pass.lean) checks the finite induction for **all** nonterminal cells, preservation of all specified observations and the bound by the incoming absolute column sum. Take $S$ to be the allowed region, $T$ its cells of graph count at least two, rank the graph total and $`K(i,j)`$ the net payment at cell $j$ per unit removed at $i$. The proof chooses a minimum rank for the last transfer and inducts on its complement. For (6) the column sum bound and the local neutrality follow by the combinatorial calculations in [section 2](integer.md#2-integer-rounding-on-a-down-set-of-counts).

[exact.py](exact.py) checks 30 synthetic ordered profiles on triangular graph capacities for $`6\le w\le11`$ and $`3\le D\le7`$. Nine instances have a singleton remainder and twelve have none. It verifies the prescribed means at every remainder weight, both labeled incidence coefficients directly, and order on 24,913 real graph cells, including 2,660 with a nonempty saturated remainder. It includes a failing flat-mass quantile test.

The example deliberately omits a tree rank in the real table. It checks 135 signed two-layer repairs, 9,332 nonzero transfers with repeated coordinates, 11,483 with different coordinates and 47,086 rounded entries. It verifies graph order, the tree shadow condition by a stronger union bound on these examples, and 8,893 padded observations using both values of each representative label. All arithmetic is exact. The tree margins, prescribed masses and suffix lengths in these finite checks are synthetic. They test the combination of operations rather than the asymptotic K3 estimates.

The graph estimates, application of the prior tree and rare-jump arguments, combinatorial instantiation of the abstract rounding theorem, gate accounting and full result are hand proofs awaiting independent review.

## Reproduction

Run from the research checkout with the existing pinned sibling build.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-many"
python3 -B "$ev/exact.py"
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  for f in Moments Pass
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/$f.lean"
  done
)
node --test graph/test_markdown_math.cjs
```
