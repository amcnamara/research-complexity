# Additive cost above a true minimum

**PAYMENT · [Slack obligation](../../../../../../OBLIGATIONS.md) · Author candidate · 30 December 2026.**

**Decision.** Whether stable payments cost subcubic extra for growing blocks remains open. There are now quantitative comparisons for arbitrary minimum lifts. The most useful upper test is whether the ordinary lift can certify a small family of value patterns simultaneously. The most useful lower test concerns the size of its projected radial cone. A sharp control rules out one way of inferring the upper test. A separate obstruction rules out a cheap repair through the displayed coordinates alone.

Use the [fixed guarded body](../mf-payment/cells.md#1-experiment-and-conclusions) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1` with $`p=m`$, $`d=m^2`$, $`r=m/k`$, $`k\mid m`$. Write $`q=\mathrm{xc}(K_k)`$. In $`c_\gamma`$ the designer may replace the whole lift. Equations and affine output are free. Take one preimage per atom before testing. At every test require a single affine choice of nonnegative multipliers throughout a common open box of positive radius with exact equality on **every** feasible lift point. Every label has norm budget $`\gamma d`$ for fixed $`\gamma\ge1`$. There is no price-dependent selection of preimages.

## 1. Bounds at the same minimum

Write $`t`$ for the extension complexity of the radial cone of the active face $`M_k`$ at the equal mixture over labels of the zero word pair. Set $`\Delta=q-t`$. For growing $k$ the bounds proved here give

```math
 \max\{0,c(\gamma)pd-\Delta\}
 \le c_\gamma(K_k)-q
 \le 2pd+O(d),\qquad
 \Delta\ge pr^2 .                                                       \qquad (1)
```

Here $`c(\gamma)=\mathrm e(8\sqrt3\gamma)^{-6}/2`$ is one admissible choice. The upper bound uses the [paired payment identity](../mf-red/radius.md#2-a-shared-affine-payment-on-every-feasible-point) at `a43f110fe3779b652994747a04c86a705a589c6f`. The [previous replacement result](../mf-payment/result.md) at `493207a877e8832fec031aecaccc0f85d7c8e2e9` gave an explicit addition of $`4pd+O(d)`$ and a vanishing relative gap. The [independently checked cubic addition](../mf-check-paid/review.md) at `c1c500cff62fb21043d4b4d0eaff086ee07ca31c` concerns a retained presentation in its specified range.

**Upper test.** Take any ordinary lift costing $`q+s`$, restrict to the active face and choose a section over all its vertices. A diagonal mask selects the $11$ or $00$ cell at each label independently, sums over labels and uses the same mixed position. An opposite mask uses $10$ or $01$. Suppose a common sublist of slacks generates by nonnegative combinations all diagonal masks using at most $`(2+\epsilon)pd`$ slots, or both parities together using at most $`(4+\epsilon)pd`$ slots. Then

```math
 c_1(K_k)-q \le s + O\big((\epsilon^{1/4}+m^{-1/2})pd+d\big).             \qquad (2)
```

[The proof](masks.md) at `d260543454b116f929afda70eeb3f32659321733` controls fragmented rows by temporarily fixing a small random set of labels. It restores those labels on atoms and corrects both the center and slopes on fractional vertices at quadratic cost. The [two-parity version and adverse control](cycles.md) at `057c6a326f90139cc025bcdd27fe6a1e07042d96` show why the distinction matters. At $`k=2`$ the active minimum is exactly $`4pd`$ with stability. Yet on **every** lift within $`o(pd)`$ of either ordinary minimum the diagonal masks require at least $`(2+1/2048)pd-o(pd)`$ slots, even on atoms. In isolation they need exactly $`2pd`$. Thus the one-parity premise does not follow from the isolated rank and efficient payments alone. The two-parity test survives this example.

**Lower test.** At common word mixtures, the mean number of slacks that disappear on taking directions is at least $`c(\gamma)pd`$ in every stable lift. Every ordinary active minimum loses at least $`pr^2`$ on average, sharp at table width. Equality forces label-private indicators on $k$ bits per side with at least one entire original block. See [Cones](cones.md) at `821d6d25cf082cae16f37b7feefabec583a4c968` and [Loss](loss.md) at `6dfe8d806198c64af708202a4ea40caff8653e99`. For a lower bound of order $pd$ on the excess one sufficient estimate would be $`\Delta=o(pd)`$. Rebuilding $`M_k`$ by intersecting the translated cone with any independently lifted polyhedron on the same output requires at least $`(\mathrm{xc}(M_k)-pm-2d)/2`$ inequalities in that polyhedron by [Repair](repair.md) at `67e0bb0b2cd66fec7de54159feb0f2cd06107542`. This is supercubic by [Blocks](../mf-payment/blocks.md) at `b208774fd70b0256e169c37a3b123368d24e4d56`. A cheap reconstruction would have to use internal information or a different construction.

## 2. Exact simultaneous cost and next decision

[Exchange](exchange.md) at `e2c927a31959d4b717d06ee3bd118a69e2f1e19b` gives an exact finite expression. For a list of payment rows on all vertices let its savings be the drop in ordinary nonnegative rank after subtracting its best nonnegative contribution to the facet slack matrix. Minimize list length minus savings over lists passing the center and signed recovery tests. This equals the additive excess. In any subcubic-excess solution **every sublist** of responsive rows must earn all but $`o(pd)`$ of its count in ordinary savings. The [bounded five-inequality example](centers.md) shows why a signed formula vanishing termwise on the selected winners can miss a positive center even after affine restriction. [Caps](caps.md) at `44161ca3316874fa38517fa717ad3a02eb9cbac7` repairs it under replacement, and more generally prices a list of bit-mismatch sets plus the rank of any residual on non-atoms.

**Recommended next decision.** For growing blocks test the **joint two-parity** condition on a near-minimum factorization, allowing the full vertex set. It would suffice to replace an old mask sublist of size $n$ by $`4pd`$ cell rows while restoring its contributions to all remaining facet rows in $`n-4pd+o(pd)`$ inequalities. This is a residual rank upper bound, and the old rows can then be discarded. The one-parity control above answers the isolated-rank concern in the [hour-one review](../../reports/2026-12-30-220651-hour-01.md) at `d0974f26bfe6ea2c13f9b512a12b566504390daa`. No estimate in this ticket bounds that joint residual at growing $k$. A failure of (2)'s sufficient premises alone would leave arbitrary signed payments open. These results change no unrestricted cancellation or signed computation bound.

## 3. Prior work and verification

The ordinary factorization and rectangle steps use [Fiorini, Kaibel, Pashkovich and Theis, v2 of 9 July 2012, Theorem 2.6 and Section 2.4](https://arxiv.org/pdf/1111.0444v2#page=7), [journal record](https://doi.org/10.1016/j.disc.2012.09.015). For radial cones see [Walter and Weltge, v1 of 25 May 2018, introduction and Theorem 1](https://arxiv.org/pdf/1805.10325v1#page=2), [journal record](https://doi.org/10.1016/j.orl.2019.05.004). They study odd cuts and contrast matching. The cycle comparison uses [Gupte et al., v3, (8)](https://arxiv.org/pdf/1702.04813v3#page=4), [journal record](https://doi.org/10.1016/j.disopt.2020.100569). The four-bit evaluation used here is proved directly. The earlier [rigidity example](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/rigidity.md) at `b90843c0dd2f05b282d3208d0ab0c778b57ee408` measures excess against a known optimum on different bodies.

I searched program and cumulative semantic history, the academic index and primary texts under minimum extension, nonnegative factorization, radial cones, bipartite Boolean quadrics, intersections and mask support. The snapshot covers arXiv 316 with changes through 29 December 2026, S2AG CS v2 dated 10 November 2026, July 2026 Crossref and selected updates. Citation and reference checks used both preprint and journal identifiers. S2AG returned 20, one and 15 incoming matches for the three preprints above and no outgoing matches. The radial journal DOI did not resolve to an S2AG corpus identifier. Crossref and edition coverage are incomplete. Priority remains open.

**Author verification only.** The seven Python controls and 36 printed Lean statements are itemized beside the proofs. The general geometry, probability, extremal arguments and asymptotic conclusions remain hand proofs. Only `propext`, `Classical.choice` and `Quot.sound` occurred among reported axioms. No independent verdict on these new statements.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-excess
for f in cones repair exchange caps masks loss cycles; do python3 -B "$d/$f.py" || exit 1; done
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && for f in ../"$d"/*.lean; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f" || exit 1; done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
