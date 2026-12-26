# Flexible projections · evidence and coverage

[Claim and construction](flexible.md) · [Uniform estimates](permanents.md) · [Rational realization](rational.md) · [Register](../../../../../../OBLIGATIONS.md)

**Decision for surplus.** The candidate matches the best reciprocal peak on one-hot support up to $`1+o(1)`$ through $`d^2\le(3-\epsilon)n\log n`$ for growing $d$. It preserves every tight marginal. Only the centered orders $`n+2`$ and $`n+3`$ change. The new lower estimate prices every replacement identity in both functionality conventions on the full Boolean cube. The upper restricted to maps proves optimality on that support. On the full cube the functional upper is within $`3/2+o(1)`$ of the lower. The plain upper gap remains. There is no binary simulation or search complexity conclusion.

## Prior work

* The starting revision was `2db5a6e7d634cdb31d2a046049e0c2b7890ad303`. The [tight extension](../ge-surplus/proof.md) at `fee87b8599904f2a4d16103e0f111a156913c96f` gives the normalized centered marginal. The [range argument](../ge-surplus-range/range.md) and [permanent estimates](../ge-surplus-range/rate.md) at `5777f0b2b3c39b223da161056dcde780b5f837d1` supply the two levels, binomial comparison and block method. The new result uses the elementary level formula and block inequalities. It does not need the sharper asymptotics of the old witness. Equations (1)–(12) here were delivered at `bd929c60282d76fba89ee2b8c86073b5acd9883a`.
* [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), published 2 July 2024, §4 question 1, asks how total coefficient size varies with the number of pigeons and functionality. [Tripodo, Hexagon 2611.01187v1](https://hexagonmath.org/pdf/2611.01187v1), 27 November 2026, Proposition 14 and Lemma 15, already gives the functional upper $U$ and matching-supported lower $`mI(d,n)`$. It is a preprint with a reported Lean companion which we have not audited. Discarding incompatible products in that upper is simple bookkeeping. The gain comes from the signed lower witness, the new range past the centered obstruction and sharp control on maps.
* [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/abs/math/0508096v1), March 2006, and [Roos, Theorem 1.2 (19)](https://arxiv.org/pdf/1906.06176v2#page=7), revision 10 May 2020, [published article](https://doi.org/10.1080/03081087.2024.2436061), supply the permanent estimates. Equation (9) applies the block estimate to complex columns. The needed special cases also have arguments in the linked parent records.
* Program index and shared semantic searches used pigeonhole, total coefficient, surplus, one-hot projections, Hermite polynomials and permanents. The offline scholar snapshot reports S2AG CS of 10 November 2026, Crossref links from July 2026 and arXiv metadata through 25 December. The arXiv identifier 2205.03577 resolved one S2AG citing record on unary Sherali–Adams. The proceedings DOI did not resolve in that shard. See also the [earlier citation trail](../ge-surplus/verification.md). We checked primary texts and searched online for later functional and surplus bounds. These searches are incomplete. Priority remains open.

## Reproduce the checks

Use the repository pin Lean 4.19.0 with local compiled Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the root,

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-flexible
python3 -B "$d/exact.py"
python3 -B "$d/diagonal.py"
python3 -B "$d/rational.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Transport.lean")
```

[Direct sums](exact.py) expand the correcting polynomials as integer tables in $`q=u/\sqrt n`$ and hole counts. Divide a monomial coefficient by its multinomial multiplicity to get each atom. The centered part uses `numerator` in [the parent check](../ge-surplus/check.py). The script checks mass one and every tight word coefficientwise and detects a change one order higher. Symmetry covers all choices of retained rows. For collisions fix the pair and hole by symmetry and enumerate multisets of outside row masks. Each box is summed directly, including the immediate zeros for empty masks. Refined empty rows and within-row pairs have empty support.

The Hessian column counts exact comparisons to a separate slot calculation of (5), using $`n+1`$ distinct rational arguments for each selected box. This checks polynomial equality including the auxiliary hole equal to the collision hole. It covers all boxes with nonempty masks at two holes, all nonempty common masks and a deterministic subsample at larger sizes. The last three columns give **numerical** peak divided by $`\beta`$. The fixed endpoint uses an exact pair of coefficients of one and $`\exp(-d^2/n)`$ before floating evaluation. The averaged column uses numerical integration of the moment coefficients in (2), comparing 256 and 512 Simpson subintervals.

| Holes | Surplus | Maps | Boxes | Hessian | Centered | Fixed | Averaged |
|---|---|---|---|---|---|---|---|
| 2 | 4 | 64 | 35 | 45 | 5.000 | 4.124 | 4.123 |
| 3 | 4 | 2187 | 792 | 36 | 4.214 | 5.394 | 5.392 |
| 3 | 5 | 6561 | 1716 | 48 | 6.087 | 5.006 | 5.008 |
| 4 | 4 | 65536 | 54264 | 1030 | 2.750 | 8.370 | 8.259 |

Both corrections worsen the peak in two small cases. No finite improvement at all sizes is claimed.

[Common-box checks](diagonal.py) evaluate the weighted Hessian by grouping identical factors and compare with 24 rational evaluations before numerical integration. For larger boards they use $d$ nearest $`\sqrt{n\log n}`$ and a common set containing the collision hole. Each row below shows the **absolute column mass** divided by $`\beta`$ for one specified box. At each size the first set size is nearest $`n/2+d/6`$ and the second nearest $`n/2+d/2`$.

| Holes | Surplus | Set size | Centered | Fixed | Averaged |
|---|---|---|---|---|---|
| 16384 | 399 | 8258 | 10.0104 | 0.0846 | 0.1149 |
| 16384 | 399 | 8392 | 0.0130 | 0.9380 | 0.5621 |
| 67108864 | 34777 | 33560228 | 40.3016 | 0.0114 | 0.0128 |
| 67108864 | 34777 | 33571820 | 0.0002 | 1.9329 | 1.4166 |

The second set can give a ratio above one at finite sizes. The truncation probability in (8) converges slowly. Comparing quadrature grids is a diagnostic and gives no certified rounding enclosure.

[Rational checks](rational.py) compare (13) with the expanded polynomials on all 253 count vectors in the small table. Total mass for the dyadic version is checked by multinomial summation. At $`n=48`$, $`d=14`$ the largest absolute scaled coefficient used 248 bits and a sample atom had a 714-bit reduced denominator. The small peak table concerns (2) before this variant.

[Lean](Transport.lean) checks `Flexible.hessian`, the full product rule with ordered omissions in (5) for $`k=r/n`$ before polarization, `Flexible.transport`, the integrated error bound from (6) for either endpoint order, `Flexible.endpoint`, the Gaussian integral (8), and `Flexible.intermediate`, the quadratic bound used after (12). Each reports only `propext`, `Classical.choice` and `Quot.sound`. The choice of measure, translation to columns, permanent stability, substitution estimates, asymptotic errors and rounding argument remain hand proofs. No independent review is claimed.

**Next decision.** Independently test the asymptotic comparison by trying heterogeneous columns with a rare auxiliary sign and by checking the cost of a first derivative after a slot exchange. In a wider range the current error bound pays $`\exp(\lambda^2/6+o(\log d))/d`$ times logarithmic factors. Extending past its threshold requires a sharper control of those errors or a different construction. A separate question is whether allowing boards outside one-hot support closes the residual factor in (1).
