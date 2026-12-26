# One graph threshold per tree word realizes all K3 pins

**Candidate answer to [transfer](https://github.com/amcnamara/research-complexity/blob/fcb3ba7ccbf2d71a80574444733766cc9d0935e3/programs/negation-lower-bounds/OBLIGATIONS.md). Yes, when order between tree words is dropped.** At every sufficiently large length in the question there is one deterministic table realizing **all** the named pin counts exactly. It has an ordinary nonuniform circuit of size $`O(n^8)`$. The same construction violates tree monotonicity at every tree coordinate. Whether some other choice realizes all the data with tree order remains open.

Use [Kardeş v1, equation (6), p. 7](https://arxiv.org/pdf/2612.00464v1#page=7) with [the program's fixed seed, labels and padding](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). K3 takes the majority of two disjoint tree votes and the existence of a $`\lceil w/2\rceil`$ clique, where $`w=\lfloor\sqrt{n/8}\rfloor`$. There are $`Q=\binom w2`$ edges and $`r=2m(2^j-1)`$ tree bits. Assume $`r\ge1.99Q`$. This holds infinitely often by [the length calculation](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/integers.md) taking a fractional part limit $.999$.

The witness has the form
```math
G(X,Z,P)=[\,|Z|\ge\tau(X)\,],\qquad
\tau:\{0,1\}^r\longrightarrow\{0,\ldots,Q+1\}.
```
The tree word $X$ fixes one cutoff for **all** graphs $Z$. The suffix $P$ stays ignored. For every named position, after fixing it to either value, $G$ and K3 accept the same number of words at every remaining weight. This includes full-length counts after padding and counts on the active cube alone. Equality on individual input words is not asserted.

## Proof and cost

The [previous construction](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/result.md) had exact integer data without either order, and exact bands with two gaps when each row had a cutoff. Here a fresh assignment closes both gaps. The main device is to **move errors across weights before rounding the last columns**.

1. [Build the threshold supplies and fix graph pivotal counts](table.md#3-match-all-the-edge-differences-first). Trim the rounded disagreement colors by a polynomial number of words per color. Spend the unused pivotal counts on switches at the first graph step in either orientation. Some of these words will be needed again.
2. [Transport the residual totals and tree incidences](transport.md). Changing a constant row adds a shifted binomial polynomial without changing a graph pivotal count. Interpolation at selected integer weights expresses each extreme error as such shifts plus an interior remainder. Positive refinement of divided differences and a second inverse-coefficient estimate bound the required word counts. One tree coordinate is fixed by the sum identity. The graph moment is recovered from the count errors because all graph pivotal counts agree.
3. [Check the low-weight supplies](low.md) using a nonuniform node density and [the high-weight supplies](high.md) using equally spaced nodes. At the high end, greedily exposing an independent set in the missing graph gives the strict error saving needed when $r$ is slightly below $`2Q`$. The [rational margin checks](margins.py) form part of these estimates.
4. [Finish each weight independently](table.md#6-exact-integer-repair-of-one-total-weight). Two interior columns carry the main change. Rounding their counts up makes the graph moment error one-sided. Thresholds moving from one to two remove that excess. The remaining integral count and named incidences are corrected at column zero. Disjoint sets of actual tree words supply every operation.
5. [Charge the circuit](cost.md). Prefix rounding, paired cylinders and binary comparisons implement all quotas. Every physical binary AND, binary OR and unary NOT including input negations is charged once, with free wires, constants and fan-out. No algorithmic bound on finding the nonuniform choices is assumed.

## Why tree order remains a separate decision

There is a direct adverse test on this very table. On the empty graph at tree weights below $`e-1`$, where $`e=\binom{\lceil w/2\rceil}2`$, the answer is the AND of the **replacement** votes. Disagreement colors cannot win there and trimmed words at these ranks are constant losers. No unit allocation or constant correction reaches this layer. Dually, on the full graph with fewer than $`w/2-1`$ tree zeros the answer is the OR of the replacement votes. Neither endpoint is affected by the final interior repairs at these small total weights in the respective orientations.

Pick any tree coordinate. The [replacement seed](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/price.md#a-small-ordinary-replacement-for-every-seed) has a negative pivot there. At every ancestor in that branch force the other two inputs opposite by paths. For the empty graph force the other branch to one and leave unused tree bits zero. For the full graph force the other branch to zero and leave unused tree bits one. Each exposure uses only $`O(mj^2)`$ fixed bits, so it lies in the stated extreme range. Changing the chosen bit from zero to one makes the table change from one to zero in each test. The equality of the named counts controls the signed difference between positive and negative pivots at each weight. It allows such negative pivots.

Consequently **this** selector cannot be computed by a positive circuit. To exclude or construct a different increasing control, the next test is simultaneous upward closure of $`\{X:\tau(X)\le s\}`$ for every $s$. A proposed repair must address comparable words even on the extreme tree layers, in addition to [the earlier interval constraints](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/intervals.md). Positive cost after such a repair and [the signed-price comparison](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/projection.md) remain separate. The K3 negation budget is unchanged.

## Attribution and verification

The pin identities use [the earlier inverse problem](https://github.com/amcnamara/research-complexity/blob/f3a72ccfd14f4155e91f8f0bd56ec586755d8932/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/recovery.md). The [extremal graph count](https://github.com/amcnamara/research-complexity/blob/1ecfc70aa47636039f0c2403cbb6a1db28584135/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry/ends.md) supplies the first dual graph layer. The construction above uses the parent's specific cyclic ballot and rounding primitives. Its use of interpolation, two different error estimates and the one-sided reservations is a candidate deduction here.

For the classical refinement see [de Boor, Proposition 23](https://arxiv.org/pdf/math/0502036#page=7), [Surveys in Approximation Theory 1 (2005), 46–69](https://pages.cs.wisc.edu/~deboor/sat/papers/2/). For the random greedy process compare [Kolesnik, Theorem 1](https://arxiv.org/pdf/2011.04613#page=1) and [journal record](https://doi.org/10.1002/rsa.21064). We derive the needed finite-layer bound directly. These works supply background for separate steps. Priority of the simultaneous result is open.

I searched the shared semantic index and academic graph for threshold realizations, pivotal probabilities, divided differences and interpolation, and checked the primary statements. Local coverage reports S2AG CS of 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref to arXiv of 2026-07 and arXiv metadata through 2026-12-25. The de Boor preprint returned 35 S2AG citing items and no indexed references. I could not verify the indexed DOI as the publication in Surveys in Approximation Theory, so I used the journal page. Both identifiers for Kolesnik returned 12 S2AG references and no S2AG citing items, plus one Crossref item in each direction. The Kardeş preprint lacks S2AG coverage. A broad local search for reliability signatures hit the temporary storage limit. The narrower searches, pinned evidence and source checks succeeded.

**Verification is partial.** [Transport.lean](Transport.lean) and [Finish.lean](Finish.lean) cover eight local statements under the printed premises. Reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. [transport.py](transport.py) tests 7,800 small grids. [stress.py](stress.py) exercises both orientations and the final corrections on 36 coherent synthetic arrays comprising 756 weight repairs. These tests do not construct the actual large K3 instances. The asymptotic analysis, word supplies, connection to the interpolation identities and circuit implementation are hand proofs. Independent review is outstanding.

Run from the research checkout using the pinned sibling build.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-gaps"
for f in transport margins stress
do
  python3 -B "$ev/$f.py"
done
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  for f in Transport Finish
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/$f.lean"
  done
)
node --test graph/test_markdown_math.cjs
```
