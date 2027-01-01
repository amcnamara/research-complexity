# What was checked

TUPLE · [obstruction](tuple.md) · [matching family](threshold.md) · author verification, 1 January 2027.

## Lean

[Tuple.lean](Tuple.lean) imports the [valid-set count](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-partition/Capacity.lean) from `b92deb64da72a62a6992701a229eddcb60643f7e`. Replay from the checkout root with the pinned toolchain and the sibling mathlib checkout.

```sh
set -e
src=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-partition
dest=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-tuple
tmp=$(mktemp -d)
trap 'unlink "$tmp/Capacity.olean" && unlink "$tmp/Capacity.lean" && rmdir "$tmp"' EXIT
git show b92deb64da72a62a6992701a229eddcb60643f7e:"$src/Capacity.lean" > "$tmp/Capacity.lean"
cd lean
export LEAN_PATH="$tmp:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
lean="$HOME/.elan/bin/lean"
"$lean" --version
"$lean" -j2 --trust=0 -DwarningAsError=true --root="$tmp" -o "$tmp/Capacity.olean" "$tmp/Capacity.lean"
"$lean" -j2 --trust=0 -DwarningAsError=true "../$dest/Tuple.lean"
```

Lean 4.19.0 passed with `--trust=0` and warnings as errors. Each of `SubsetCapacity.capacity`, `SubsetCapacity.cover_bound`, `PriceTuple.obstruction`, `PriceTuple.relative`, `PriceTuple.reading` and `PriceTuple.binary_exposes` printed only `[propext, Classical.choice, Quot.sound]`.

- `obstruction` proves $`3^m\le(a+\dim V)^t2^m`$. Assume nonzero real row functionals on the finite-dimensional space $V$, a word vector family, nested zero sets for each pair of rows sharing a winner, and a cover of positive deficits by $a$ rectangles. The proof establishes the dimension coloring, covers all nonzero contacts, combines with the deficit cover and takes the product of rectangle choices. No uniqueness of a winner or common test vanishing at all single hits is used.
- `Tests` takes an index for each ternary word $u$, encoding one disjoint pair $`(A_u,B_u)`$. Given legal maps, use $`i_s(A_u)`$ and $`j_s(B_u)`$. The formal hypothesis asks for positivity on that diagonal and a failed test on every cross with $`|A_u\cap B_v|=1`$. It even permits arbitrary labels on these indices subject to the two conditions. This relaxation strengthens the lower bound. The actual upper construction uses fully separate maps.
- `relative` proves the common-multiplier sum identity, two inequalities and equality on ties under the dominance, scaling and two payment hypotheses. Its $`\delta`$ is the dilation and $U$ the dominating deficit. Nonnegativity of the factors and their existence are supplied in the written proof.
- `reading` proves the exact negative pairing for the proposed perturbation from the center and dual-basis identities. `binary_exposes` proves strict separation of every other point of the real box by the indicated sign objective. Neither assumes that the projected lift is integral.

The comparison construction, polyhedral duality, domination, simultaneous feasibility of the laws, realization in the sum, block partition and estimates of size and length are written arguments. The earlier review of the quadratic factorization does not check those steps. These are author results pending separate review.

## Finite controls

From the root run `python3 -B programs/geometric-complexity/sprints/tensor-prices/controls.py` and `python3 -B programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-tuple/threshold.py`. The sprint examples passed, including 504 mixtures and 87,360 entries. The [new fixture](threshold.py) gave 184 positive and 72 zero endpoint entries, 6,561 disjoint inputs and respectively 6,561, 6,561 and 4,374 single hits caught only by the indicated block. Its identity left factor is for testing the embedding only. See [the scope of this control](threshold.md#comparison).

## Sources and priority

The lower bound uses the established [Kaibel–Weltge count, v6, Theorem 1 proof](https://arxiv.org/pdf/1307.3543v6#page=3). The polynomial comparison construction uses [Lenstra, Lenstra and Lovász, Proposition 1.39](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf#page=11) only for a bounded rational mesh. [Section 5 of the proof](tuple.md#5-supplying-the-comparison-geometry) identifies the earlier retained comparisons and offsets. [The matching family](threshold.md#comparison) records the overlapping efforts in this sprint.

For the upper bound, [Sergeev, v1, Theorem 2](https://arxiv.org/pdf/2607.27014v1#page=4) gives the polynomial-loss base $3/2$ for covering a partial matrix. The fixed quadratic completion used here needs the [reviewed exact factorization](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-partition/review.md). The equation with nonnegative variables in (2) of [the second note](threshold.md#a-table-inside-a-cube) uses the upper-bound direction of [Braun, Fiorini, Pokutta and Steurer, Theorem 1](https://arxiv.org/pdf/1204.0957#page=7) for nested polyhedra. We derive it directly. The extra constraints keep specific columns extreme, after which a single family of positive laws and one old optimizing face realize their entries on the actual sum. Neither general support covers nor existence of an intermediate polyhedron by itself provides that assertion.

I searched the research graph by optimizer, common optimizer, disjointness and rectangle covering, including the semantic index. The latter reported stale data. I followed the original proofs linked above and in the two notes. The offline citation and reference checks used S2AG CS v2 dated 2026-11-10 (CS citations from 2020), arXiv release 316 through 2026-12-29, Crossref to arXiv 2026-07 and selected updates. Both `arxiv:1307.3543` and `doi:10.1007/s00454-014-9655-9` reached the same records, as did `arxiv:1204.0957` and `doi:10.1287/moor.2014.0694`. The selected OpenAlex snapshots of 30 December report 68 and 66 citing works respectively. S2AG had no references for either. I sampled links and checked the primary statements, without an exhaustive citation review. The preprint `arxiv:2607.27014` and its arXiv DOI had nine S2AG references and no indexed citing works. I did not establish a journal edition. The 1982 paper's `doi:10.1007/BF01457454` did not resolve in S2AG. These gaps and overlapping concurrent arguments leave priority open.

## Unchanged bodies

For [the chain bound](chains.md) at `c4224ae3583e44f29283d4becf4db24c3fbea759` run `python3 -B programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-tuple/chains.py`. For [Chains.lean](Chains.lean) use the preceding Lean environment with `Chains.lean` in place of `Tuple.lean`. The printed dependencies of `PriceChains.flag_bound` and `PriceChains.menu` were again exactly `[propext, Classical.choice, Quot.sound]`.

- `Branch` records arbitrary branching numbers and different child counts at each remaining height $s$. Given $`2^s`$ or more interval elements encoded injectively by $b$ padded atom indices there, `grow` proves the first inequality of (5). `squeeze` uses monotone tightness and distinguishable profiles to prove the second. `flag_bound` combines them without real logarithms. `menu` proves the row normalization identity for all nonzero nonnegative rows, assuming a strictly positive diagonal and zero off diagonal. The face intervals, generation of the encodings, inverse images in an extension, physical menu and asymptotic deductions are hand proofs.
- The [fixture](chains.py) uses a subfamily of six pair masks with one common filler. The body is the hull of zero, the point with just $`y_t=1`$, and six points with $`y_t=1`$ and one pair slot equal to $-2$, plus a segment along an unpriced bit. These eight points are affinely independent before adding the segment. Their readings are zero, minus one and $`2\lambda_i-1`$. The segment duplicates each reading and provides permanent ties. The winner region at zero on this simplex has $`\lambda_i\le1/2`$, with both types of facets and a vertex losing everywhere. Its vertices are the uniform laws on two coordinates, since two fractional coordinates could otherwise vary and one strictly intermediate coordinate cannot complete the sum. A vertex belongs to six facets in dimension five. Exhaustion gave 214 faces including endpoints, 2,880 complete flags, 2,880 distinct profiles on the direct facet description and shattering size five. A menu with three coordinate columns and one comparison column gave diagonal $`(1/2,1/2,1/2,1)`$. It passed all 80 nonzero ternary rows and 4,096 pairs in a three-block test. This checks a finite subfamily and the direct description only.
