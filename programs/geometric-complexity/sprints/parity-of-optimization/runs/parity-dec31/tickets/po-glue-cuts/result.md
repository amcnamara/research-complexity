# How much work disappears on a bit face?

**At least $2d$ physical gates on a suitable side-one restriction. The proposed fraction for unrestricted minima is open.** The two complementary faces each preserve exactly the smaller parity contact. The proof pays separately for comparisons and additions and never sums costs over different centers. The raw proportional deletion inference fails at every center of explicit enlargements of supplied witnesses. The failure persists for two stricter minimum problems.

This is an author candidate for [faces](../../../../../../OBLIGATIONS.md) supporting signed reuse. It concerns one necessary condition from [the contact report](../../reports/contacts.md#three-measurements) at `978fd5441f3777fe0ca4cfb7cf0e59fbc59bf71f`. It supplies no evaluation procedure or class conclusion. The [sprint size target](../../../../SPRINT.md) remains open.

## Model and decisions

Use an unrestricted shared acyclic graph on the apex price $a$, all base prices $y$ for singles and distinct unordered pair products, and zero. Charge every physical binary addition and maximum once. Formal sums include independent choices at repeated uses. All formal heights in $U$ are even and all in $V$ odd. At every real $y$ including ties require $`U(h_d(y),y)=V(h_d(y),y)`$. There is no height bound, orientation, condition on further equalities or prescribed common response. Minimize total cost over all designs to get $J(d)$.

| Question | Result | Published evidence |
|---|---|---|
| What does fixing a bit charge? | For $`d\ge2`$ every center on side $e$ deletes at least $d-1+e$ additions. Generic centers on that same side delete at least $d$ maxima too. Thus $`J(d)\ge J(d-1)+2d`$. | [Prices, dominance and physical slots](restriction.md), `83586d89d18f9048817743f36d41341d4a98fd9b` |
| Can cleanup keep extra equalities? | One additional coincidence test can force at least $2L+1$ residual additions everywhere after increasing a supplied graph by at most $2L+D+30$ gates for $D=d(d+1)/2$. | [Local coincidence and determinant proof](coincidence.md), `86b6365faaa8073106c446e5bbce5fef488e772d` |
| Is it enough to preserve features on required prices alone? | Even keeping only specified bends in the common response gives the same obstruction. In both changed models every minimizer loses at most a $1/(2d)$ fraction for sufficiently large $L$ relative to the supplied cost and dimension. | [Boundary bends](bends.md), `21900473b66da53fedb3c90125e10ee0f7745b71` |
| Can flat regions pay for actual deletion? | At most $g+1$ words can have affine response locally inside their respective cones at one boundary price with $g$ maxima. If all retained words and $r$ opposite words do so at a common limiting center, pruning deletes at least $r$ maxima. More generally count missing terminal slots. | [Binary variation and surviving traces](survivors.md), `71efa0e4a1181335bc72a0236b44ab23f1f35959` |
| What if the boundary values may change? | A simultaneous choice of bypasses works precisely when disagreement fails to accumulate at the center in the fixed slice. At a generic center this is a full local test. | [Local criterion and iteration](local.md), `6c9964fc5cf4001b33ed79bf40cdf964febad48e` |

**Decision.** Retire compulsory fractional loss for arbitrary supplied graphs, and arguments requiring the old extra coincidences or even the old bends to persist. The examples for the changed minima cover every bit, side, center and minimizer there. The supplied ancestor pair itself bypasses the large added cost when those features may be dropped. No minimality for $J$ follows from them.

[The three controls](restriction.md#sharp-comparison-with-a-matching-projection) separate formal terms, variable directions and true costs. The projected matching cube has contact minimum $2d-1$, so every minimum, bit and center loses at most two gates there, even under full residual redesign. The correlation pair fields and exposure of every pair are missing. One comparison can have many labels. A common bank of invisible terms can split every remaining word cone. Even the stronger requirement of $`4^k/\mathrm{poly}(k)`$ distinct internal directions at almost every word of a cheap $k$-bit residual in [equation (12)](survivors.md#a-necessary-condition-on-survivors-with-many-bends) gives no gate cost from counts alone.

## First missing implication and adverse test

For some size minimum at each sufficiently large $d$, can one choose a bit, side, center and a joint change allowed by [equation (13)](local.md#which-simultaneous-bypasses-count-at-a-bit-restriction) losing a fraction $`c d^{-1+\eta}`$ for absolute $`c\gt0`$ and $`0\lt\eta\lt1`$? All sums, unused nodes and tied-choice changes must be counted in the same resulting graph. Equation (14) would give $`\log J(d)=\Omega(d^\eta)`$, hence the target via the contact reduction in its stated scope. An adequate cumulative gain would also suffice. The additive result alone gives $`J(d)\ge d(d+1)-1`$.

A falsifier for the stated cleanup needs, for each proposed pair of constants, arbitrarily large dimensions where **all** minima and **all** choices with that deletion lose equality arbitrarily near the center on its slice. For a falsifier against any cleanup, the stronger inequality $`J(d-1)\gt(1-cd^{-1+\eta})J(d)`$ at those dimensions would suffice. The test cannot assume that every individually dispensable slot can be dropped together. A precise reopening condition is a bound on the *joint* changes whose failure sets reach all centers in a minimum, or a way to pay for missing slots across many flat groups on one fixed restriction.

**Conditional comparison on failure size.** Using the published [trace budget, contact statement](../../reports/trace-budget.md#statements) at `f4a4d1ecb0e5e27bcab4b395b38f9b7d8935f652`, a failed compatible bypass with $A$ residual additions has a failing integral residual direction of sup norm at most $`6N^3 2^{2A}`$, $N=1+(d-1)d/2$. Indeed the remaining graph still has the two formal parities and the same allowed inputs. Its disagreement on that direction lifts by (13) to arbitrarily short rays in the original slice. This bounds direction size for an individual failure. Different directions may be needed for different changes. The cited statement is a comparison premise here, with no independent verdict.

## Verification

Five exact replay files and 33 scoped Lean declarations passed. The notes give the counts and premises for each. Lean 4.19.0 with trust zero and warnings as errors reported only subsets of `propext`, `Classical.choice` and `Quot.sound`. The geometric arguments, graph-to-trace reductions, choices of finite injections and asymptotic conclusions remain hand proofs. No exhaustive verification of circuits, global minima or independent review is claimed.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-glue-cuts
for f in cuts coincidence bends survivors local
do
  python3 -B "$d/$f.py" || exit 1
done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Cuts Coincidence Bends Survivors Local
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Attribution and priority

The [earlier scalar strict-count proof](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/strict.md) and [order argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-corrections/orders.md) at `664994a9c9c255c5ac7de1137296fed17a5113a0` reserve work by directional differentiation. The models there use a scalar answer or specified winners and do not charge additions as here. The [previous GLUE argument](../po-glue/slices.md) at `a3a5a482db943b07882616ae3289764caa3d4c33` supplies the slot and level methods. This use requires a new binary reduction from apex planes and a count of actual absent slots. The [determinant comparison](coincidence.md#one-price-forces-both-large-coordinates) is classical. Compare also the separate use of coherent traces in the trace budget above. Direction coverage alone does not impose opposite formal heights.

For the role of minimizers compare [Golovnev, Hirsch, Knop and Kulikov, Lemma 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.46/LIPIcs.MFCS.2016.46.pdf#page=6), which protects Boolean complexity against substitutions by changing the function through majority composition. [Golovnev and Kulikov, Section 1.4](https://golovnev.org/papers/weighted.pdf#page=4) ([proceedings](https://doi.org/10.1145/2840728.2840755)) balance gate losses against restrictions of quadratic varieties. Neither gives the bit-center assertion for this fixed contact. The determinant bound in [Jukna and Sergeev, Theorem 3.1](https://igorssergeev.github.io/papers/linear.pdf#page=29) credits [Morgenstern](https://doi.org/10.1145/321752.321761). The original ACM text was inaccessible in the web check. The two-row induction here is proved directly.

Comparison used the published program records and cumulative semantic search for strict comparisons, gate elimination, determinant charges and physical additions. The older semantic index warned of staleness. The academic graph reported arXiv 316 with updates through 29 December 2026, S2AG CS through 10 November and Crossref links from July. DOI citation checks covered the determinant paper, survey, gate elimination limits and weighted elimination. Those local S2AG reference lists were empty. The proceedings PDF and DOI identify MFCS 2016 despite a later year in the local index. Primary texts and local citation coverage are partial. Priority, supersession and independent correctness remain open.
