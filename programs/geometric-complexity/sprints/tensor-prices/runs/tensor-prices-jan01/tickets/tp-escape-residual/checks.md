# Verification, scope and remaining cost

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · structural results for the direct known-winner table. Initial main `c4224ae3583e44f29283d4becf4db24c3fbea759`. One copy, exact real equality, arbitrary free equations and affine images, unbounded fibers permitted. A construction may be nonuniform. All copies, inequalities and nonnegative terms used by a single witness are charged. The positive scale is chosen before any entry to be read. No sampling error or limit in the price of a term is allowed.

## Which choice is being held fixed?

| Design choice | Conclusion | First open cost |
|---|---|---|
| Keep just the original comparison body on the deficit side | [One fixed replacement](local.md) makes signed cost comparable within a factor of two to exact width on this body. Any local group of $s$ corrections needs at most $s+1$ terms with one common scale. [The finite grid](grid.md) makes this body sufficient up to polynomial overhead under arbitrary redesign. | The partial shifted Hamming price at **one copy**, with every encoding in the genuine cone required and only word-negative strings forbidden. |
| Keep the original body and original color formula | [The output test](colors.md) also has to exclude nongenuine strings and force the unique color vector at accepted inputs. | The minimum nonnegative rank of its joint table over strictly positive shifts. A cost separation from the partial test has not been shown. |
| Prescribe other optimal contact weights, even extremely close to the originals | [The two-sided cut estimate](cut.md) measures the change for a family on one enlarged body. [Recovery from one sign](rigidity.md) on a different family needs no enlargement. Even new columns and a new body cannot guarantee a cheap repair while preserving the rows. | The obstruction uses arbitrary labels on flags. It leaves open the cost after changing the rows. |
| Keep the unaugmented comparison body as the outer body | [The reverse grid](outer.md) prices its actual marked facet shrink, hence a fixed support-list gate at polynomial budgets. | Decide this gate or the equivalent partial grid price. The [augmented body](../../reports/2027-01-01-patches.md) at `8bd9ff454d74f5863d36d87f713f1431b28a03a7` uses different physical maxima and a different proof. |

The exact full table on the original body already has a crude upper bound of lift size plus word count. The much larger worst repair price $`2^{\Theta(d\log d)}`$ for the prescribed family therefore obstructs **keeping** those weights. It does not increase the lower bound on $`B(n)`$. The [earlier all-sign cost](../tp-escape/checks.md#where-the-polynomial-escape-spends-too-much) at `a73528f97e0cdb57b5c9bc0c425fd4501ba05166` already rules out counting order for this particular physical construction. Neither polynomial $`B(n)`$ nor counting order under arbitrary redesign is established here. There is no upper inference for $`V(C_n)`$.

## Independent review and verification coverage

[CHECK on contacts](../tp-check-contacts/review.md) at `53953758afc181a0f8088cba385858107269c6dc` confirms the [original construction](../tp-escape/flags.md) at `0472b75f210815668f2ea2896af33010f7d6fefd`. [CHECK on the grid](../tp-check-grid/review.md) at `0229dcfad04f55ed1f5223e97474fc43c76e6d8e` confirmed the five assigned comparisons at `aacbdcb5295355dcec68e91ff18700c13400a3c3` and sharpened two costs to $`\sigma\le p`$ and $`p\le B_{\rm grid}+4N`$, with $p$ the grid separator price. That verdict covers its exact statement. In particular it does not certify the replacement identity, either counterexample, the prescribed-output converse or the reversed cone.

[Residual.lean](Residual.lean) at `3c49864a47e8470389eb84507927a45cad623d16` checks eleven local statements. They include the simplex interpolation, the extremal gap and idempotent refit identities, bit products, activation at a forced terminal stage, strict leading sign, the zero-word comparison, the patch identity, scaled denominator bits, the divided prefix sum given linear readings, and recovery of all pair entries at minimum height given preservation of mass. [Outer.lean](Outer.lean) at `2b9283933d5027f51271e052d6ac8caeea9c6548` checks four more steps. These are exclusion by the matching equation, positivity at an open winner given the normal cone and exclusion statements, extension of a margin from generators and the one-product restoration after separate row scalings. All fifteen `#print axioms` reports on Lean 4.19.0 at trust zero list only `propext`, `Classical.choice` and `Quot.sound`.

The geometric constructions, conic duality, choices of finite generators, counting and asymptotic assembly are hand proofs. The formal work checks the indicated implications only. In particular it does not prove simultaneous existence of the successful comparison copies or the polynomial size of the auxiliary linear systems.

## Exact arithmetic

[Residual tests](residual.py) at `3c49864a47e8470389eb84507927a45cad623d16` gave the following counts.

* 14,760 simplex identities across both signs, 10,016 bit constraints and 284 repeated signed encodings.
* 18,432 sign comparisons, including 3,772 zeros and 464 negative readings, 18 tied norms and 56 rescalings. The fixture uses $`r=3`$, $`k=9`$, $`d=36`$, all distinct mode formulas on the label words, a word-only coefficient bound $`2d(k+2)^2`$, and prescribed endpoint updates of denominator one. It includes a negative coordinate first appearing in the final block.
* 126 prefix reconstructions with 258 negative increments, 372 inactive stages, 160 norm ties and 258 positive margins first used at a late stage. The input is on a six-mask simplex face. These examples include unequal denominators and very different active scales.
* 576 patch comparisons with 32 contacts, 12 directed cut pairs and 91 nonzero exterior discrepancies. Each uses all six coordinates. The face fixes one mandatory label and chooses two of four others. The sorting support on this simplex replaces the original graph summand in this small test.
* All 720 flags of the same simplex, with 3,780 changed corners, 4,320 tied choices at the centroids, 2,520 distinct wall probes and 17,280 excluded outputs under either sign or a height decrease.

[Reverse tests](outer.py) at `2b9283933d5027f51271e052d6ac8caeea9c6548` use the two-mask face with masks $`012,013`$ in label notation. Pair readings on labels $`02`$ and $`03`$ give the two individual probabilities. On that span the genuine and word cones are both the nonnegative quadrant. A small planar fan has five genuine and eleven marked normals with three ties between open winners. The 44 shifted entries pass after different scalings. The code test uses 48 descriptions, 2,016 scaled Hamming readings and 42 genuine exclusions. Releasing even one omitted bit to half scale would give 30 false admissions. This checks the suffix requirement at the level of the actual linear equations.

These finite tests do not generate the full comparison body or estimate optimized nonnegative ranks. Small integer recurrences test consequences of endpoint updates, independent of whether a particular rounding implementation would choose those approximations. The adverse cases stress exact boundaries. Restricted segment, layer and deletion constructions remain compatible with the results, since only prescribed weights are shown expensive. See the [boundary transversal comparison](../tp-escape/checks.md#what-the-previous-promises-miss) for laws beyond those restricted controls.

## Replay

From the repository root run

```sh
S=programs/geometric-complexity/sprints
T="$S/tensor-prices/runs/tensor-prices-jan01"
A="$S/objective-mixtures/runs/mixtures-jan01/reports"
R="$T/tickets/tp-escape-residual"
python3 -B "$R/residual.py"
python3 -B "$R/outer.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$R/Residual.lean" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$R/Outer.lean")
node graph/github_math.cjs "$R/"*.md
```

The supplied controls and related fixtures were also replayed.

```sh
python3 -B "$S/tensor-prices/controls.py"
python3 -B "$A/mixture_layers.py"
python3 -B "$A/mixture_peel.py"
python3 -B "$A/mixture_facets.py"
python3 -B "$T/tickets/tp-escape/flags.py"
python3 -B "$T/tickets/tp-check-grid/stress.py"
python3 -B "$T/reports/patches.py"
```

## Attribution and gaps

The [DUAL contact criterion](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/contact.md) at `f1b87864983e3a38c79374621cf80d03c950fbcd`, its [terminal activation](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/terminal.md) at `702be900fc84a5eea8983aada04ef3fec5f1b41f` and [TUPLE's sign fan](../tp-tuple/tuple.md) at `27815582f29028e04a66c9dc9cb876ceb2a97056` underlie this approach. [PRICE](../tp-price-shrink/supports.md) at `2ff1bdec9ff5e0174e8fdce593b8e7b7ea14078b` also attains the local signed rank plus one. [SHIFT](../tp-shift/blocks.md) at `acc3b3a261df53036730376d4d1a72ae3dd82b04` bounds the regularized cost at a small fixed shift. Its upper bounds on full Boolean tables apply to the partial grid by completing its free labels and restricting the rows and columns of each power. They leave the one-copy shift open.

[Gál, conference text, Lemma 3.3 and Theorem 3.4](https://web.vu.lt/mif/s.jukna/boolean/Gal-span-programs.pdf#page=4) concerns real span decompositions on specified supports. Here the supporting positions must simultaneously factor the numerical deficit, and they may be refitted. [Hrubeš, Theorem 2.5 and Proposition 3.1(ii)](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=8) supplies the Hamming comparison and hard arbitrary cuts. [Hrubeš and Talebanfard, v1, Theorems 1 and 10](https://arxiv.org/pdf/2105.11996v1#page=7) gives the cube separation estimate and the polynomial sign bound with zeros. The [common-row argument](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-common-rows.md) at `56e01f2d479891f298d765e8bae5ebde564714af` already gives the two parameter-count regimes. [Fiorini, Rothvoß and Tiwary, v2, Theorem 3](https://arxiv.org/pdf/1107.0371v2#page=5) uses algebraic independence in the generic case. The flag labels here can be rational. The different ingredient is the forced recovery of a prescribed output under arbitrary physical redesign, using one sign of the correction.

I searched the program, local historical and paper indexes, including semantic search, for shifted Hamming separation, supported signed rank, common lifts, residual corrections and related terms. The historical index warned of staleness. The academic snapshot reports arXiv 316 through 29 December 2026, S2AG CS dated 10 November 2026 with citing years from 2020, and Crossref to arXiv links through July 2026. I checked reference and citation records under the two arXiv identifiers above and the linked journal identifiers [10.1007/s00454-022-00419-3](https://doi.org/10.1007/s00454-022-00419-3) and [10.1007/s00454-012-9421-9](https://doi.org/10.1007/s00454-012-9421-9), and the journal records for [Hrubeš](https://doi.org/10.1007/s00037-020-00196-6) and [Gál](https://doi.org/10.1007/s000370100001). The graph has incomplete reference lists, including empty fields for older works. The linked public texts were used for the stated comparisons. The conference, preprint and journal editions have not been fully reconciled. Priority remains open.
