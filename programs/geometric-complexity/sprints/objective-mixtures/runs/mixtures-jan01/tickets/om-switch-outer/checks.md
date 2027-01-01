# Verification and scope of the prefix lift

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · [claim](prefixes.md) · [gate criterion](gates.md) · [affine obstruction](fibers.md) · [direction cost](menu.md).

## Coverage

[The exact script](prefixes.py) uses the common-zero mask model with $r=3,4$. Use distinct masks $A,B$ sharing $r-1$ labels, with pair vectors $u,v$. The test directions are proportional to $u$, $`u+\delta v`$ and $`u+\delta v+\delta^2\mathbf1`$ for $`\delta=1/(2C)`$. The last summand uses the uniform mask mixture after normalization. With unit multipliers the digits are $u$, $v-u$ and $`\mathbf1-v`$, stopped at the displayed length. The common pair makes the first scale $`1+\delta+\delta^2`$ in the last case. The next scale is $`\delta+\delta^2`$, attained on a new pair, and the last is $`\delta^2`$.

The script checks the transposition relation, all mixed-radix representatives, loss equality to the representatives and the integer signs at 55,296 word-prefix pairs. There are 3,849 negative single increments and 4,656 words with first positive evaluation in round three. The orbit counts are 28, 72, 72 at the smaller size and 45, 128, 128 at the larger. An incidence check replacing the last term by a negative multiple of an unused pair preserves the first two weak signs and guards, yet that pair has negative evaluation. It illustrates why a declared stop needs strictness or a termination check. This direction is used only to test the logical implication. The final test verifies 912 gaps in the full-support tilt. These are fixtures for the geometric implications. They do not assert which residuals the external graph selects.

[Prefixes.lean](Prefixes.lean) proves the sign criterion by propagating a hypothetically negative residual until a zero or nonzero digit contradicts it. It also checks agreement for equal coordinates, forced disagreement at sufficient separation and persistence under the integer weights. All five trust-zero axiom reports used only `propext`, `Classical.choice` and `Quot.sound`. The other nine reports and controls are described in [the gate note](gates.md#checks) and [the direction note](menu.md#verification). The geometry of lifts, bit and orbit accounting, V4 premise, all-size estimates, closure and support conclusions are outside the formal coverage. No independent check of these new conclusions is claimed.

## Related work

* The [comparison lift](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-box-rank/refinement.md#a-polytope-retaining-every-comparison) at `bf5229212ec1f5fc239a07d4402b133619feb174` and [regional review](../om-check-local/review.md) supply the starting geometry. The [V4 preprint](https://hexagonmath.org/pdf/2612.00451v1#page=15) uses fixed linear decoding of two's complement and unsigned fields. We use only its supplied zero-function residuals with the retained comparisons. The first-round diameter argument in the direction note needs the premise on omitted cones too. The positive transfer in the prefix note requires a successful copy at open-region witnesses and the stated endpoint identities and range on touching faces.
* [Hrubeš, Theorem 2.5 and Proposition 3.13](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=13) relates Boolean separation, shifted Hamming distance and strict rank. [Hrubeš and Talebanfard](https://arxiv.org/pdf/2105.11996#page=3) treat the worst case on Boolean subsets. The [supervisor test (4)](../../reports/2027-01-01-facet-shrink.md#how-much-depends-on-the-supports-alone) permits an arbitrary lift factorization. The gate version here uses partial faces and the fixed positive gate totals. The new upper step forces bits of the live prefix by convex parts of intermediate signals, then charges a single common lift over all allowed partitions.
* [KERNEL on incidence rank](../om-kernel-radial/incidence.md) at `ef3556d95b3e2946c05150cf68fcd2b7a5dc415e` also varies label groups across a union. [The contact result](../om-kernel-radial/contacts.md) at `8fcfcaa0df573e22a28b9f08aafcd6a1dcc832aa` treats specific tight centers including neighborhoods, for a different centered negative body with a free outer payment. The prefix construction here keeps the original uncentered outer body. Its continuity argument at a zero loss guarantees the price itself, without the neighborhood conclusion at that point.
* The sign-only obstruction uses [Braun et al., v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10). [The transport comparison (8)](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-transport/decision.md#3-what-a-fresh-presentation-must-pay) already groups preimage slacks. The [supervisor domination example](../../reports/2027-01-01-dominance.md) at `2bf77fe4a904e640cc8289f88f6b1573d39b5951` charges differences of matched points. The sign-cover family need only move negatively at the named facets. The affine choice test still leaves arbitrary separate hidden witnesses available.

I checked published program and historical semantic matches for strict rank, facet shifts, comparison lifts, common affine choices, incidence and label types. The historical shard reported staleness. Academic sources were S2AG CS v2 dated 10 November 2026, arXiv 316 through 29 December, Crossref links through July and selected updates. I sampled references and citations under arXiv 1204.0957, 2411.03006, 1903.05214, 2105.11996 and DOIs 10.1287/moor.2014.0694, 10.1137/25M180130X, 10.1109/CDC40024.2019.9029363, 10.1007/s00454-022-00419-3 and 10.1007/s00037-020-00196-6. Some reference lists were empty. Coverage of Hexagon v1 and later versions is incomplete. I did not compare journal editions line by line. Priority remains unresolved.

## Replay

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
for file in menu fibers prefixes; do python3 -B "$d/$file.py"; done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Menu Faces Prefixes; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean"
  done
)
node graph/github_math.cjs "$d"/*.md
```
