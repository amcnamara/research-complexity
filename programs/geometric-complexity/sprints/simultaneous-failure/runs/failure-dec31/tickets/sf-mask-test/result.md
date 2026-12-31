# How far the parent equations reach

**RED handback for [faces](../../../../../../OBLIGATIONS.md).** The [hand proof](tree.md) at `0aa5075280812efd4fd3b15cb97a4f675c9c885f` refutes the physical charge from the full tree of fixed comparisons and local nonnegative marginal equations alone. With $`p=t=m=\lfloor n/3\rfloor`$ the two lists use $`o(ptm)`$ positions together. Every history, sibling, off-winner translation and suffix is present before any witnesses are chosen. Equations (1)–(3) use a common slice across all continuations. The [prefix rank bound](../../reports/2026-12-31-100034-prefix-rank.md) itself is unchallenged.

The negative columns are twice the sum of one word per selector, with independent controls and payloads. The positive columns add every one-selector word with zero spares to each such sum. The price guarantee is the cone (4)–(5) of [Section 4](tree.md#4-nonnegative-margins-and-the-exact-price-scope-proved-here), with common zeros as specified there for support. This includes every positively weighted mask mismatch, a relative neighborhood for each, and compatible successive restrictions. The proof gives no uniform radius. The failure below occurs even among **strict exposures of exactly the same children**.

## Strict prices outside the guarantee

Use $`s=ptm`$. At label $j$ put

```math
 H_{h,k,\alpha}=(x_h-\alpha_j)(y_k-\alpha_j),\qquad
 M_{h,\alpha}={\bf1}_{x_h\ne\alpha_j}.
```

These are the visible losses of [Section 6](tree.md#6-a-price-relation-that-the-example-must-miss). The supervisor identified the common winner there. For **every** $`0\lt\varepsilon\le1/(16(2p+1)s^2)`$, take the entire list

```math
                  H_{h,k,\alpha}+\varepsilon M_{h,\alpha}.
```

Every member is strictly positive at every mismatching word and zero at every matching one. This holds by addition on both column lists, with a zero available in each. Negative optimizers can no longer be common to all masks. Nevertheless, **every nonnegative record representing the positive support slacks of this price list on the diagnostic columns has at least $`2s`$ positions**. One can redesign the entire record separately for each $`\varepsilon`$.

Take the one negative column $`q_0`$ with all controls zero and all payloads one. It makes every $H$ zero and contributes at most $`2p`$ to $M$. On its translates by all root words the positive slacks lie between their old binary entries and those entries plus $`\delta=1/(16s^2)`$. Thus the old ones have value at least one. The old zeros have value at most $`\delta`$, and every entry is at most $`1+\delta`$.

Suppose $`b\lt2s`$ nonnegative products suffice. At each old one assign a product paying at least $`1/b`$. Two entries assigned the same product have crossed payments with product at least $`1/b^2`$. Neither cross can be an old zero, since

```math
             \delta(1+\delta)\lt 1/(4s^2)\lt 1/b^2 .
```

Hence the rectangular hull of the assigned entries of each term contains only old ones. The fixed parity rectangle count in [Section 6](tree.md#6-a-price-relation-that-the-example-must-miss) requires $`2s`$ rectangles. This contradiction holds for every choice of multipliers and preimages fixed as in a genuine lift. It also applies after [padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9`. Use $`q_0+q_0`$ plus a word with zero controls and all payload bits one, replacing $`2p+1`$ by $`4p+2`$ in the bound on $`\varepsilon`$.

The rectangle estimate is the fixed parity specialization of [PAYMENT §2](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md#2-exact-rectangle-count-after-projection) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. The threshold argument is adapted from [MERGED-FAN, after (3)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/edge.md) at `4f624b09212a9096fa5e796b7b4e0aad9e159965`. It rules out a changing sequence of small representations here. Closure of a single cone would only test a fixed representation.

## Decision for genuine lifts

The examples separate nested zeros and signed identities on a full tree from the **amount of nonnegative slack available as prices move**. A genuine lift must supply the latter throughout the closed normal cones, including these calibrated directions. It must cover every negative vertex, every target word and all preimages, with the correct projected bodies at every price. The record test only imposes the listed observations and their linear consequences. There is no upper result for an actual pair, even on the root.

The [supervisor's moving-winner test](../../reports/2026-12-31-101534-crossing.md) at `a6e611f9e54ef014a7421d09a2ccfb329e09bb63` explains a remaining possibility. The crossed negative losses may be large when different marks require different translations. The proof here has one uniformly near-optimal translation, a property absent from the general hypotheses. It supplies no charge on repeated use of negative inequalities in those crossings. Obtaining $`ptm\le C(a+b)`$ there on the same hypothetical subcubic sequence, or $`ptm\le C(a+2b)`$ after padding, would give the desired contradiction even in the latter case by $`a+b\ge ptm/(2C)`$. The [unrestricted benchmark](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` remains $`\Omega(D\log D)`$ for $`D=n(n+1)/2`$. The decision is **Open**.

[SHARE, equation (2)](../sf-load/boundary.md) at `1552015e1255257964382ed334058d3121de0278` separately reports an absolute tolerance for one translation on the boundary prices of genuine pairs. That report is outside the proof here. This strict-price test concerns the specific diagnostic columns and an explicit shrinking tolerance.

## Replay and provenance

[MaskSlice.lean](MaskSlice.lean) checks eleven local lemmas using Lean 4.19.0. In particular `slice` proves fixed subtraction from only the digit slice for arbitrary other entries, and `winning` proves the matching zero. The remaining checks cover digit shifts and coverage, residuals, signed coefficients, padded addition, a common boundary zero, the area estimate and both threshold inequalities. The printed axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The simultaneous choice of right inverses, interpretation of the full column domain, cost asymptotics and arguments with all rectangles remain hand proofs. There is no independent verdict for this ticket.

[Exact enumeration](check_table.py) uses two selectors, controls and payload bits each, allowing two controls in one group. It keeps the entire four-symbol grid for eight events, deliberately exceeding the asymptotic grid budget at this tiny size. Integer scaling of the Vandermonde right inverses avoids rounding. The test checks 256 negative columns, 8,192 positive columns, 67,584 event equations, 49,152 off-winner positive margins, 8,704 winning slices and 811,008 signed perturbations. The maximum rectangle area over all 65,535 nonempty sets of boundary rows is eight. The final test checks 1,024 strict entries across the original and padded data. These finite checks do not establish the asymptotic separation.

```sh
T=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-mask-test
python3 -B "$T/check_table.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/MaskSlice.lean")
node graph/github_math.cjs "$T/tree.md" "$T/result.md"
node --test graph/test_markdown_math.cjs
```

The digit mechanism has prior art. [Tamo, Wang and Bruck, v1, Construction 5 and Theorem 20](https://arxiv.org/pdf/1112.0371v1#page=13) use standard basis translations of a digit grid and corresponding slices in array codes. See also [Ye and Barg, v4, Theorem 5, equations (20)–(21)](https://arxiv.org/pdf/1605.08630v4#page=8) on retaining a digit slice during repair. Here a digit is indexed by a whole local mask event. The same right inverse avoids the union of one slice for every time of a translation. This is what makes the entire comparison zero on matching constituents while retaining a fixed reading on other translations. Neither storage theorem is assumed as an external premise.

I searched the shared lexical and semantic index for fixed comparisons, translated columns, digit slices and repair, and checked the original local arguments cited above. The local collection reported staleness. The offline academic graph included S2AG CS v2 dated 10 November 2026 with the restricted citation and abstract windows, arXiv metadata through 29 December, Crossref links from July and selected updates through 30 December. Title searches included zigzag codes and optimal access MDS codes. I checked references and citing matches under each preprint and its publication identifier for [Tamo et al.](https://doi.org/10.1109/TIT.2012.2227110) and [Ye and Barg](https://doi.org/10.1109/TIT.2017.2730863). The offline reference lists were empty. The locators above refer to the preprints. The journal editions were not compared line by line and citing coverage is partial. Priority remains open.
