# What fixed penalties can preserve

**SPIN · transfer · candidate.** A finite penalty can enforce an exact response on a bounded box and still fail on a single field outside it. With the same vectors used for pricing and observation, **every state must already read inside the target hull** for all real scores. The strongest structural consequence here is a separate cost that survives signed addition. To approximate the correlation support with uniformly bounded error on all real prices using a fixed finite signed sum on free spin cubes with affine single and pair prices, one connected component of the price-dependent interactions must see the full price space.

## Decision by model

| Observation and order of choices | Finding | Evidence |
|---|---|---|
| Finite states with fixed costs, then a signed price, then the convex hull of all winning readings | Exactly the right faces at all prices iff the minimum-cost states and all states have the same target hull. On a closed box the strict threshold for an outside state is the radius times its distance from the target in the sum norm, after cost normalization and assuming the minimum-cost hull is correct. | [Criterion and matching control](threshold.md#what-the-field-observes) |
| Historical sparse projection with primary penalty $`m^2+2`$ fixed | First add two to the second selector's coefficient. Increasing the first selector alone by one now gives a false tie. Any larger increase gives a strict value error. A different direction on three entries gives unbounded error. | [Sparse test](threshold.md#the-sparse-threshold-and-its-asymmetric-perturbation) |
| Only affine single-spin fields vary on free cubes. A fixed decoder sees all winning configurations and no numerical data | Even returning one feasible point with bounded score loss on all prices requires at least $`\binom{2^n}{2}`$ distinct field lines. On the sparse face these lines must come from fields vanishing on the primary price. | [Decoding bound](decoder.md) |
| Free spin cubes, finite internal energies and affine single-spin fields, then an affine combination of responses | At box radius $R$, weighted cost ranges plus twice the uniform error are at least $`R\lfloor n/2\rfloor^2/6`$. No fixed finite ranges suffice on all prices. | [Six directions](rank.md#six-bounded-prices) |
| Deterministic adaptive affine readings, then any such field model fixed by that transcript | Every transcript has reading rank at least $`D-n`$ for bounded absolute error on all real prices. Here $`D=n(n+1)/2`$. This also charges the joint rank of the affine price rows on higher-order interactions when these are the only extra readings. | [Restriction to the common kernel](rank.md#allow-adaptive-access-to-prices) |
| Free cubes with affine single and pair prices, plus any fixed finite costs. Only affine combinations between responses | One component needs rank $D$ and at least $`\lceil(D-1)/2\rceil`$ variable edges. This also holds on the price directions of a projected correlation face in the sparse display. | [Projection test](projection.md#transfer-to-a-face-and-to-interacting-spins) |

These are structural necessary conditions. The rank estimates allow arbitrary real coefficients and no resource bound on evaluating a component. They establish neither a gate count above the sprint benchmark nor a cost for unrestricted pairs of lifts. In particular the historical sparse test uses a constrained state space. It supplies the false tie but cannot be substituted for an unconstrained spin cube in the rank proofs.

## Suggested claim for review

For integers $`n\ge2`$ and $`L\ge1`$ let $`D=n(n+1)/2`$ and let $h$ be the support of the convex hull of vectors of $n$ binary singles and their unordered pair products. For every $`R\gt0`$, consider an affine function on $`\mathbb R^D`$ plus a sum of $L$ functions each of the form $`g_i(A_i w)`$, with arbitrary real linear maps $`A_i`$ of rank less than $D$ and arbitrary real-valued functions on the needed images. Must their combined uniform absolute error against $h$ on the real cube $`\lVert w\rVert_\infty\le R`$ be at least $`R/(800 L^3 4^L)`$?

The [proof](projection.md) has no dependence on the prior sparse construction or on an external simulation theorem. The integer variant requires short integer kernel vectors. The transfer to the sparse display additionally uses the [exposed copy](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/count.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. No claimed lift count or topology is needed.

**First missing implication.** A single full-rank response is allowed. So is a nonlinear combination in a more general model. A maximum of two single-field answers suffices on the matching triangle where additive separation fails. To reopen this approach, bound the cost of a full-rank component or show that many restrictions force *distinct* expensive components after arbitrary sharing. A test would be to keep one full-rank component and allow any number of proper projections on either sign. The finite differences kill the latter, but a single shared component may pass every test. The present estimate cannot price its implementation.

## Attribution and search coverage

The [threshold comparison](threshold.md#prior-comparison-and-verification) gives the precise simulation quantifiers. Two additional comparisons matter for energy scale. [Fang and Warburton, v1, 8 May 2019, Theorems 2.7 and 3.1](https://arxiv.org/pdf/1905.03291v1#page=10) analyze a cut of a prescribed minor-embedding tree, using distributed fields and external coupling magnitudes. The tightness test varies neighboring spins under an additional condition. [Dinh and Cong, v1, 11 March 2025, Theorem 5.1](https://arxiv.org/pdf/2503.08303v1#page=11) give a sufficient chain-strength condition using their conductance. Neither comparison is being used to infer all tied faces at equality or to charge a signed mixture of redesigned systems.

For the projection argument, [the method comparison](projection.md#verification-and-attribution) credits differences and the earlier exact arity result. [Aliev, v1, 7 December 2026](https://arxiv.org/abs/2612.10456) warns that arbitrary ridge profiles cannot automatically be replaced by smooth ones in the same directions. The test here evaluates the profiles only at paired points. [Brunck et al., v2, 19 November 2026, Theorem 1](https://arxiv.org/pdf/2610.28587v2#page=3) report exact two-hidden-layer representation of continuous piecewise linear functions over subfields of the reals containing the rationals. That allows a unit combining earlier nonlinear answers and gives no proper-rank hypothesis on their joint input. These are comparisons, with no reliance on those preprints.

Searched published program evidence, historical lexical and semantic records, the paper index and the academic graph for spin emulation, Ising penalties, minor embedding, zonotopes, arity and sums of ridge functions. The [earlier marked-cover](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md) and [cancellation](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) closeouts, both at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`, concern different observation and review scopes. The new test uses no classification or independent review of those results. The original prefix price and sharp primary multiplier belong to the earlier work.

The offline metadata included arXiv release 316 through 29 December 2026, the 10 November 2026 S2AG computer science subset with abstracts from 2018 and citing papers from 2020, and July 2026 Crossref links. Traced preprint and publication identifiers when available. Selected incoming and outgoing S2AG counts were one and twenty for `2407.13428` / `10.1063/5.0252369`, three and fifteen for `2406.02421` / `10.1109/TIT.2026.3705562`, and six and five for `2002.00587` / `10.1016/j.jat.2020.105448`. Coverage was sparse for older physics and for `2612.10456`. Versioned primary texts were inspected separately. The local page index includes `1204.1084v2`, `1406.5955v3`, `0804.4884v1`, `1905.03291v1` and `2407.13428v3`. The arity text `2406.02421v2` and chain comparison `2503.08303v1` were also indexed. At 05:42 UTC on 30 December the additional page requests for `2402.15315`, `2610.28587`, `2002.00587`, `2612.10456` and `2402.13591` were pending in the shared queue. This only affects local page search. Priority is open. No independent audit of the journal editions is claimed.

## Reproduction

Run from the checkout root. The tests use the standard library and the pinned Lean 4.19.0 toolchain.

```sh
set -e
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/fixed-fields
python3 -B "$t/fields.py"
python3 -B "$t/sweep.py"
for name in Fields Sweep; do
  (cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
    "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$t/$name.lean")
done
node graph/github_math.cjs "$t"/*.md
```

Both Python checks passed. [Fields.lean](Fields.lean) and [Sweep.lean](Sweep.lean) check eight supporting statements, each reporting `propext`, `Classical.choice` and `Quot.sound`. Test counts, assumptions and unformalized steps are given alongside the proofs. The end-to-end claims remain author arguments.
