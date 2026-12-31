# How much can it cost to repair only the scalar?

**Open for [signed](../../../../../../OBLIGATIONS.md).** For the prescribed signed mixture, even the optimal final correction can cost asymptotically more than the proposed deletion, with **all** raw prices and mixed readings available. This occurs on a supplied graph whose construction excess is negligible compared with the deletion being tested. A second family allows adaptive restoration of individual comparisons, with a larger excess. Both admit internal escapes. Neither establishes the required loss at true minima.

This challenges [mixture (3)](../ir-minority/mixture.md#2-only-the-scalar-has-to-match) at `a5fb9c43d32f58900532adca8eb04054bf233ca1` and follows [the adjacent transition result](../ir-transition/result.md) at `8e97583d586fc6d12735d8498fe710bb65d07e54`. The earlier scalar lower bound (25) held in a specified linear span. Here **new maxima can compute arbitrary functions allowed by the circuit model**, including bends inside any strict word order.

## Two distinct guarantees

Use one homogeneous graph for the maximum $`h_m`$ of the single and unordered pair scores on binary words, at all real prices. Count each physical binary maximum once, allowing arbitrary signed real affine maps, skips, depth and sharing. The positive scaling limit removes biases and any bounded uniform error. With $`k=\lceil2\log_2(m+1)\rceil`$, $n=m-k$ and $`p=\lfloor n/2\rfloor`$, use the weighted register on the first $p$ labels and the same full coordinate projection for every probe. The proof uses one fixed graph for every child price.

Write $K$ for the construction excess over $`G(m)`$, $Q$ for the number of selected single-hit linearizations left after restorations, and $r$ for the cheapest joint auxiliary correcting the final scalar from those computed readings. This auxiliary can ignore the proposed scalar, use all earlier signals, share arbitrary ancestors, and return just the one required output. Even a partial internal change that alters the supplied functions can change this price.

* [Small excess, fixed prescription](slice.md#small-excess-for-the-specified-mixture). Fix any one affinely spanning list of $p+1$ weights before constructing the graph. Choose generic probes sufficiently near their squares and any sublist of at least two. With $`d=\lfloor m/\log_2^{3/4}m\rfloor`$, the graph has $`K=o(m^2/\log m)`$, while $`r\ge G(d)=\Omega(m^2/\sqrt{\log m})`$. Unless one probe already has the target strict count, a sublist with $`Q=\Theta(m^2/\log m)`$ exists. **Every** such joint choice has $`Q-K\sim Q`$ but $`r/Q\to\infty`$. This leaves larger budgets and changing the marker comparisons open.
* [Adaptive restoration](adaptive.md). For the spanning list of zero and unit weights on one supplied graph, any $s$ selected unit probes give $`2s(n-s)`$ designated single hits before omissions. Allow each probe separately to omit any strict choices that leave its whole scalar correct. Then allow any whole hinges to be restored in the mixture. Every resulting $`Q\gt2(n-1)+R`$, with $`R=O(m\log m)`$ specified in (45), forces $`r\ge G(n-p-1)=\Omega(m^2\log m)`$, while $`Q=O(m^2)`$. This remains true when the choices depend on the entire graph. Here $`K=o(G(m))`$ but $`K-Q\ge6D_{n-p-1}`$, with $`D_j=j(j+1)/2`$. The nominal deletion was already too small to pay for this construction.

The common mechanism is [the affine slice in (38)](slice.md#local-lower-bound). A selector price is one and all prices within a group of $d$ retained labels vary freely near zero. The mixed graph can visit different sign regions from any individual derivative. On this box its actual signals are affine while the target is $`1+h_d(v)`$. Differentiate the proposed correction at zero in every group direction. Its $r$ new comparisons alone must supply the full smaller support. This is a scalar lower bound even with arbitrary linear changes of basis. It charges no gate per discrepancy, direction or requested wire.

**Worst legal escape.** In the small construction, restoring the input markers costs at most $p+1$ comparisons and an internal linear correction can remove their effect for free. The old mixture may still have other errors. In the adaptive construction one can [cancel the edge readings and the monitor](adaptive.md#why-every-large-adaptive-deletion-still-needs-the-scalar) before the old graph. This returns the entire child with **zero additional maxima**. Complete redesign can also discard the preliminary operations and differentiate the original minimum at one probe. The final-only obstruction is exact in its scope. It gives no lower bound for (3) with freely chosen changes of earlier readings.

## Comparison with the record test

For the stated construction, before any separately justified pruning, the charged child size is $`G(m)+K-Q+r`$. At a strict low record the sufficient saving in [test (2)](../../../../SPRINT.md#the-test-at-a-hard-length) would require

```math
       Q-K-r\ge G(m)\left(1-\frac{f(m-k)}{f(m)}\right).             \qquad (47)
```

If other gates are dropped, include those actual deletions as well. Do not credit two different descendants. At near-cubic records tending to zero the right side is at most $`3kG(m)/m=o(m^2/\log m)`$. Thus the small construction tests a budget that would suffice after its actual excess with cheap enough repairs. At cubic records the corresponding sufficient budget is $`3kG(m)/m=o(m^2\log m)`$. The available coverage guarantee alone is too small for cubic.

For every fixed $`A\ge4`$ without bound, a net $`AkG(m)/m`$ at all large putative records for $`m^A`$ suffices. For example a polynomial list touching a fixed fraction of the physical graph supplies a bin of order at least $`G(m)/\log m`$. Retaining a constant share of that bin as **net** savings after all corrections would eventually beat each such test for $`k=O(\log m)`$. A fixed fraction at all large minima without the polynomial promise gives $`2^{\Omega(n/\log n)}`$ by iteration. The missing step is to force a cheap **internal** correction or other legal redesign at an actual minimum with adequate coverage.

The [reviewed rate](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) $`\Omega(D_n\log D_n)`$ stands. There is no matching upper bound here. **The unrestricted two-lift minimum $V$ remains open separately.** The affine-slice test uses access to computed gates. It supplies no inequality deletions for unbounded fibers in arbitrary formulations of $`Q_0`$ and $`C_m+Q_0`$. The [reviewed direction](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) is $`V(m)\le4(G(m)+1)`$.

## Related results and reopening condition

The concurrently published [erasure proof](../ir-minority/erase.md) at `8fbc417817c3687cdf0b34b9a576d0df07b4449c` also defeats final-only recovery. I found that proof during the final comparison after publishing both constructions here. It handles arbitrary real affine weights, with a stronger $`G(n)-O(m^2)`$ lower bound in its erasure case and $`O(m^2)`$ added cost. The present proofs address the smaller additive scale in (40) and the individual omissions and restorations in (46). They use the specified sublist weights. The [interval controls](../ir-minority/interaction.md) at the original mixture pin already realize many higher-order failures with one shared repair. The [strict-source](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md) and [pruning](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/pruned.md) examples and [scalar interface test](../ir-observable/fibers.md) at `e6e4d0f812c89c48d7f0e5fa42a6c3878b8e4a48` motivate granting all raw signals and testing complete redesign.

Reopen on a method that moves the correction **before** the affine collapse, pays all changed comparison sites and still bounds the price of the remaining errors under (47). For example, quantify how many singly strict substitutions remain after restoring the shared inputs responsible for the collapse at a minimum. An upper bound that only routes the final signed sum on the original mixed readings fails on these supplied graphs. A choice of a different spanning list after seeing the graph is outside the first quantifier.

[Golovnev, Hirsch, Knop and Kulikov, TR16-119, Definitions 1–2 and Theorems 1–2](https://eccc.weizmann.ac.il/report/2016/119/download/#page=7) use disjoint Boolean blocks. For boundedly many arbitrary substitutions, the untouched inputs of each affected block can force either Boolean value independently of the substituted inputs. The stronger stability isolates a specified protected input up to complementation, controlling the weighted input cost too. See the [conference](https://doi.org/10.4230/LIPIcs.MFCS.2016.46) and [journal](https://doi.org/10.1016/j.jcss.2018.04.005) versions. Here labels are optimizing bits. Real price inputs admit no such blockwise reconstruction from these hypotheses. Dependence on all remaining bits was already allowed in the Boolean substitutions. The relevant common step is to charge the reconstruction, with no uniform constant supplied for logarithmically many labels.

[Lewis and Glover, v1, Rule 2](https://arxiv.org/pdf/1705.09844v1#page=5) ([journal](https://doi.org/10.1002/net.21751)) use a bound on the greatest possible field to fix a bit. Equation (43) uses a conditional margin to pay simultaneous coefficient changes. [Bolte and coauthors, v2, Theorem 3](https://arxiv.org/pdf/2206.01730v2#page=8) compare evaluation of many directional derivatives to matrix multiplication. Here a single derivative graph for all directions only charges binary maxima.

**Priority open.** Searches covered the programs index, a stale older local index, lexical and semantic academic retrieval, primary texts, references and citing papers. Queries included signed scalar repair, simultaneous hinges, stability, quadratic bit fixing and affine regions of directional derivatives. Coverage reported arXiv 316 with selected updates through December 29, 2026, S2AG CS through November 10 and Crossref links through July. Both bit-fixing identifiers resolved with sparse references, the Boolean conference identifier resolved while the journal DOI did not, and the derivative comparison used the preprint. The overlap above precludes an exclusive attribution of the general obstruction.

## Checks

[Scalar.lean](Scalar.lean) and [Prices.lean](Prices.lean) check twelve local statements about clipping, forced signs, margins, the monitor and its omission. All axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. [slice_check.py](slice_check.py) checks 7,320 identities, 64 sublists with restorations and 1,152 monitor cases. [adaptive_check.py](adaptive_check.py) checks 7,680 conditional two-slot calculations, five centers, 1,228 adaptive tests, four monitor omissions and 32 internal corrections. These are exact small checks. The full graph induction, genericity, derivative argument and rates are hand proofs awaiting independent review.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-scalar-repair
python3 -B "$d/slice_check.py"
python3 -B "$d/adaptive_check.py"
node graph/github_math.cjs "$d"/*.md
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Scalar Prices
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```
