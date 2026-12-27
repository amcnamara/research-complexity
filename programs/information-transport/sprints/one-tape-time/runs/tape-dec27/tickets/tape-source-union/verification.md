# Local verification

[UnionTransfer.lean](UnionTransfer.lean) proves `AffineUnion.union_transfer`. For a field of characteristic two of size $`2^n`$, an arbitrary set $U$ of size $`2^d`$, a nontrivial additive sign, $`t>0`$, $`B>0`$ and a catalogue of at most $`2^H`$ row tables with $`H\lt m=n\sum_{i=0}^t\binom di`$, assume a finite law on schedules with nonnegative real weights summing to one. A schedule gives $B$ lists of signed parity equations on the entire row table. Lists can overlap, be redundant or be inconsistent. Success means **some** list holds in full. Require weighted success at least $`\alpha`$ on every power row $`a(1+L_v^{2^t-1})`$ for every frame in $U$ and every field scalar $a$. For each natural $k$ the theorem gives an actual table outside the given catalogue with success at least

```math
\alpha-\frac{2+9^k\cdot 4(2^t-1)/2^d}{1+k^2/B}-\frac{2^H}{2^m}.
```

* [Overlap.lean](Overlap.lean) uses the recurrence and a quadratic invariant for the bound inside the interval. It lower bounds the growth outside. The discrepancy is a linear map on real functions. Multiplication by the argument of the recurrence costs at most four under the induction hypothesis for all further intersections. This gives $`9^k`$ and proves the [overlap inequality](union.md#overlap-estimate) without an assumption on intersection ranks.
* [Lists.lean](Lists.lean) takes the difference of the two finite expectations for that map. Appending equation lists multiplies their indicators. The earlier flat bound controls the resulting list of any length.
* [UnionTransfer.lean](UnionTransfer.lean) applies the preceding theorem to the power rows of [the previous ticket](../tape-source-span/verification.md). It uses the same pullback of equations, frame density, coefficient independence, catalogue injection and final averaging. The branch existential quantifier stays inside the schedule average. The table witness is chosen outside the full supplied catalogue.

* [Prefix.lean](Prefix.lean) proves `AffineUnion.moment_bound` for the [conditional rank criterion](ranks.md#how-ranks-enter). Its hypothesis bounds the sum of measures after a single additional hit by a fixed multiple of the prefix measure, for all prefixes shorter than the moment order. A zero measure prefix is allowed. The conclusion bounds the moment by that multiple raised to the moment order. The identification of nonempty flat probabilities with inverse powers of two is a hand argument.
* [Score.lean](Score.lean) proves `AffineUnion.score_transfer` for two unnormalized positive linear functionals on one cell. The score in Lean is $`z=g/L`$ and its positive threshold is $`1/L`$. The hypotheses include the pointwise trigger condition and discrepancy at most $`A^i\delta`$ for the moments through order $k$ including order zero. The conclusion gives [inequality (2)](ranks.md#a-moment-under-just-the-uniform-law), with the uniform moment term written as an unnormalized integral. The expansion into affine indicators that supplies those moment hypotheses, the rank substitutions, partition, limits and examples remain hand arguments.

The identification with binary input addresses, field signs and all binary affine tests is the [same as before](../tape-source-span/verification.md#interpretation-and-replay). The numeric substitutions, circuit count and asymptotics are hand arguments. The [two-law obstruction](moments.md), [selector construction](counts.md) and [bounded independence comparison](coordinates.md) are separate hand arguments.

## Replay

Use Lean 4.19.0 and built mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with a fresh scratch directory and the built libraries on `LEAN_PATH`. Copy the seven Lean modules from [the span ticket](../tape-source-span/) at `c644e0ab1f7266d22e5181a8f7d9df495210424e` and the five modules above. From scratch run

```sh
set -e
for f in Grid Flats Mixtures Digits Rows Frames SpanTransfer Overlap Lists UnionTransfer Prefix Score
do
    lean -j2 -t0 -DwarningAsError=true -o "$f.olean" "$f.lean"
done
```

All twelve modules compiled on a clean replay. The copies were byte-checked. All 29 axiom reports, including twelve in the new modules, listed only `propext`, `Classical.choice` and `Quot.sound`. This is a local check. Independent review is pending.

From this ticket directory run `python3 -B weights.py` without disabling assertions. [The script](weights.py) uses exact rational arithmetic to check the square weights, all matching intersections through order $n$, the three binomial moment formulas, the rank inconsistency and the finite error constants at three sample lengths. Decimal output is for display only.

| $n$ | Positive part union probability | Ratio of rank probabilities in the moment model |
|---|---|---|
| 64 | 0.129458 | 1.659036 |
| 128 | 0.132554 | 1.662859 |
| 256 | 0.134727 | 1.664765 |

This calculation detects coefficient mistakes and does not establish the general inequalities by itself.
