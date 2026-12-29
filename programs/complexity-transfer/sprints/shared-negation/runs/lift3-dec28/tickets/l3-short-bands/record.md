# Scope, checks and next decision

**PRODUCT · candidate for circuit.** The [previous width question](../l3-large-piece/scope.md#discovery-coverage-and-next-decision) at `4942f66bc75959141fe9ea3ea7f83c93a0758058` has a structural obstruction below the single-block scale. It does not yet have a gate lower bound beating the existing comparison. Put $`d=w-1`$ for $w$ consecutive weights, $`\ell=\log_2 P`$.

| Finding | Coverage and price |
|---|---|
| [One band](band.md) at `38dd1c475a467c036bfe4e2268965a4fefaed5c4` | One interior band per order on the full connected permission graph suffices for **all** binary span windows after polynomial rescaling. One copy on a supplier of size $`\Theta(P\ell^2)`$ plus a selector of size $`O(P^2)`$ gives both physical closures with $`\ell-\log_2 w+O(1)`$ NOTs. A polynomial upper hypothesis is still needed. |
| [Common permissions](obstruction.md) at `fefb8c24e73b83066f3f20d0670864713de975d1` | At $`1\le d=o(\ell)`$, even retaining $u$ out of $d$ deletions in common successful sets forces $`2^{u(\ell-O(\log_2\ell))}`$ distinct choices. The projected supports of accepting proofs give $`u=d`$. |
| [Actual gates](choices.md) at `cfbfe3a995c3933c0dc41dc290740bb17139b58c` | One distribution per exponent works for all polynomial DAGs of that exponent. When $`d\to\infty`$, at size $`P^8`$ even the best among $`2^{o(d\ell)}`$ fixed priority tables needs more than $`(1-\eta)d/8`$ forced departures at distinct physical ORs with high probability for each fixed $`0\lt\eta\lt1`$. The control on two data classes realizes exactly $d$ at near-linear size. |
| [Whole projected test](whole.md) at `5c2c1ef862ee7c0b47fe59baf73d16b01e5bced5` | The projection still admits a polynomial decision for **every** data, path, spare and free padding assignment in the band for $`d\le c\ell/\log_2\ell`$ with fixed $c$. It fits the cap for $`c\lt8`$. The used socket lists and compulsory zeros remain restricted. |

The first failed premise for a size inference is a polynomial bound on the number of different projected supports a cheap DAG can use. Thresholds already violate that premise on the two-class test. The last row exhibits the failure on a much larger restriction. The lower findings hold for every full-band monotone decision since it must restrict to these tests. The positive constructions on the tests alone do not extend by the one-copy return. Neither a common degree on **all** free words at diverging widths nor a growing NOT saving on the physical host has been established.

## Overlap and attribution

All Lift2 sources are at `c060812c806717c8acbca153a2de1d39121b3dfc`.

* The [span interval criterion](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md), [subcubic routing](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md) and [one programmable window](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-bin-phases/converse.md) supply the reductions, walk estimate and selection ideas. I used the elementary routing proof, including its bound on the vertices touched, based on [Kleinberg and Rubinfeld, FOCS 1996, graph minors](https://people.csail.mit.edu/ronitt/papers/path.pdf#page=9). I did not assume an optimum minor theorem. The extra transfer uses one designated band of one socket graph with independent spare permissions.
* The original direct equations and Index lower comparison come from [PRODUCT](../l3-product/product.md) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. The [residual promise](../../reports/2026-12-29-000129-remaining.md) at `650a92ed60cd5d5a827a8dcf55d6049786919779` and [core](../../reports/2026-12-29-003129-core.md) at `570dc500ef509dfb9874f879449eeaba8e9ff428` give the simultaneous placement. This uses the original sampler. The [later pruning result](../../reports/2026-12-29-004629-pruning.md) at `a9e01311c2e7f2aadceb44e8ae19500b9fde751d` addresses wider intervals of actual pruned weights. No claim that every projected word is fixed by that pruning is used here.
* The greedy common row law is the argument of [PREFIX](../l3-reused-piece/survival.md#one-law-for-every-future-top) at `76ad33747adeacf1fd7170bf5d693929a1aee94f`. Count it once. The [earlier width-four selector](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` obstructs universal gains from minimizing transcript prefixes. The present random test observes a proof at one legal input. It makes no assumption about minimizing words, paid transcript drops or an existing NOT saving.
* The small-set count is an elementary general covering design count. Compare [Montecalvo v2, section 1](https://arxiv.org/pdf/1205.4994v2#page=1) with intersection parameter $u$, block size $`g-1`$, request size $d$ and multiplicity one. Small sets may be enlarged for this count. Compare also the [earlier signed-call barrier](https://github.com/amcnamara/research-complexity/blob/4ea374e7852e83c010466d04f5c8ce75a1f64b42/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/barrier.md) on templates fixed before the target. Here every gate may depend on the actual graph. The reduction from large sets to a common hard weight class and the charge to forced gate choices are separate deductions. The clipped control uses [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). I make no claim of priority for the recursion, the covering inequality or the underlying selector.

I checked published records by operation and alias, program and history vectors and the offline academic graph for middle layers, signed calls, circuit certificates, monotone span, common erasures, covering designs and expander paths. I followed references and citations, including arXiv `2612.00464`, `1205.4994`, the published covering record [10.37236/2606](https://doi.org/10.37236/2606) and routing [10.1109/SFCS.1996.548467](https://doi.org/10.1109/SFCS.1996.548467). The covering preprint identifies a version difference beyond section 1. The snapshot reports S2AG CS v2 of 10 November 2026, Crossref to arXiv through July 2026 and arXiv changes through 25 December 2026. The local history index and DOI vectors were stale. Citation edges for older publications and corpus identifiers for both cited preprints were incomplete. I also checked primary texts on the web. Priority and independent review are open.

## Verification

The [cycle, selector and path checks](finite.py) at `5c2c1ef862ee7c0b47fe59baf73d16b01e5bced5` are finite truth tables. The selector covers 99,440 combinations of weight, width and order including the low guard and partial last ranks. On a four-cycle, 20,736 affine list choices agree under coherent rows and odd supported coefficients. Another 32 combinations include arbitrary nonzero permissions at an unused socket. The clipped recursion passes 1,600 cases across all 20 monotone functions of three bits. The path check considers 5,008 words, 7,865 legal cases with the spare and two data weights, 519 pivotal swaps and 337 distinct forced-choice sets. The counts check gives 2,046 cases including partial intersections. The whole projected decision passes 34,304 legal cases on a three-bit data predicate, two paths, a spare and two other free positions.

Lean 4.19.0 at trust zero with warnings fatal and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checks the following. Every printed declaration below uses `propext`, `Classical.choice` and `Quot.sound`.

* [Pools.lean](Pools.lean) at `fefb8c24e73b83066f3f20d0670864713de975d1` checks `request_bound`, `in_requests`, `large_sound` and `pool_dichotomy` in `ShortBands`. They cover antitonicity applied to joint deletion and the exact finite covering alternative with arbitrary overlapping sets. Excluding a cheap OR by the circuit lower bound is a hand application.
* [Digits.lean](Digits.lean) at `6ea5c3448cd84175daf5b372622dfac0c25e58e9` checks `opposite_digits` and `padded_weight` in the same namespace assuming the correct quotient, lower guard and sufficient room. The actual producer, cost, routing, affine interpretation, graph and lifting inputs, row law, shared traversal and asymptotic estimates are hand arguments.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-short-bands
python3 -B "$d/finite.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for src in Pools.lean Digits.lean; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$src")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Proposed successor

Test a **linear** number of data columns in place of $`m=\Theta(w\ell)`$ in (8). Keep the paths and outside counts but take the data from the unrestricted permission equations of a connected socket expander. The threshold part of (8) is still cheap. A useful upper result needs to share the clipped tests when the cleared-set recursion on the data exceeds the cap. On the lower side require a constraint that survives the explicit threshold implementation on both designated classes and the decision on all smaller projected instances. An increased count of supports alone will repeat the obstruction above.
