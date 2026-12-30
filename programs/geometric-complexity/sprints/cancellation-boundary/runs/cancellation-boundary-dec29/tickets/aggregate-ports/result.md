# One fixed sum retains the simultaneous row switches

**Candidate for the third-interaction obligation.** With all two-port data, the single sum of third products suffices. For every placement of disjoint external pairs, every assignment of fallback labels and every independent switch word, there is an exposed affine copy of the correlation polytope. This forces nearly all ambient dimensions to occur in aligned negative faces of one fixed pair with polynomial positive lift. Small common additions also pass this necessary test.

**Independent review entry.** Use only [the neutral statement](statement.md) before freezing. The statement and the [self-contained proof](span.md) were published together at `916648f8b8f3453f86e3ccb472c5aa48aba4cde7`. They are unchanged here. The further results below require separate checks.

## Exact implication

Take $m$ divisible by four, $s=9m/2$ matching rows, $m$ free bits, all pair and labeled exit indicators and three disjoint designated ports per label. A port product multiplies a bit by its own exit flag. Display the first two products separately for each label and a **single** sum $U$ of third products on any fixed $k$ labels. One can take $k=m$. The full displayed dimension is $D=3m+\binom s2+sm+1$.

For an arbitrary identity $P+Q=R$ with this displayed hull $P$, let $b$ count inequalities in a real polyhedral lift of $R$. There is no restriction on $Q$ beyond being a polytope. Write $`L_X(u)`$ for the span of differences of all maximizing points of $X$ at price $u$. Use

```math
 W=\sum_{\substack{u\in\mathbb Z^D,\ \lVert u\rVert_\infty\le10\\[0pt]u_U=4}}
     (L_P(u)\cap L_Q(u)).
```

For $n\ge3$, $q=\binom{n+1}2$, $h=s-2(q-1)$ the conclusion is

```math
 k\ge2(n+1)(n-1)+2q,\quad b\lt (3/2)^n
 \quad\Longrightarrow\quad
 \dim Q\ge\dim W\ge\binom h2+h(m-1)-(q-1).
```

The intersection uses one shared price before summation. For any $q$ disjoint row pairs, subtract the units of their two fallback exits from each pair unit. The resulting $q$ vectors are dependent modulo $W$. The same claim holds with one individually retained product per bit and one sum of the last two. Exposure costs $O(m)$ nonzeros and $O(m\log(2m))$ indexed bits per placement. The primary price is doubled and the gap on excluded generators is at least one. A multiplier of one can let an illegal binding tie. The winning switched configuration is unique per binary input, including the all-zero input. With only two-port data, even projection of a face onto these correlation polytopes fails for polynomial $m$ and large $n$.

The displayed and designated inverses cover every position at the stated threshold. In the full triangular pullback an unrelated active fallback can introduce a cubic with third difference $-1$. Excluding fallback labels as well as owners of external ports repairs the physical inverse at $k\ge2(n+1)(n-1)+4q$. The [exact table and failure](paired.md#the-full-host-and-an-actual-obstruction) distinguish binary uniqueness from affine recovery. This use of the original host relies on [the earlier geometric candidate](../local-classes/geometry.md) at `3e41f01adc2976ee238afe5efc01905a7b016b00`. The displayed result needs only the combinatorial hull.

## Further tests and limits

| Evidence | Finding |
|---|---|
| [Forced matching readers](availability.md) | With bits and just one sum of all three products on $T$, no individual products are needed. Spend $q$ more active labels and raise the integral bound to $14$. Without the bits a single sum of XORs suffices for distinct external groups. Two legal own exits on one inactive label can invalidate that price. |
| [Sparse faces](sparse.md) | For fixed $p$ and $`b\le m^p`$, sufficiently large $m$ and $`k\ge C_p\log(2m)\log\log(4m)`$ suffice for $`D-\dim W=O_p(m\log(2m)\log\log(4m))`$. One external pair per vertex is enough. The sharper logarithmic label budget depends on the separate preprint assumption S1. |
| [One scalar after deleting the bits](threshold.md) | If $`f_i`$ counts own exits, $`\sum_{i\in T}x_i(df_i-a)`$ for $`d\gt 0`$ retains grouped switches at $`0\lt a\lt 3d`$. The sparse rate survives in the sheared coordinates. At either endpoint or beyond, two affine bounds over matching suffice for a small support rectangle cover. At $a=d$ the number of raw ties can vary across displayed winners. |
| [Matching comparison](controls.md) | With the aggregate, polynomial matching projections or polynomial rectangle cost on the positive side require negative maximum depth $\Omega(n/\log(2n))$ for polynomial physical comparisons and exact real support. The two-port cube correction has depth one. |
| [Adverse addition](ball.md) | For fixed pivot and integral prices of magnitude $C$, a lift of $O(D(p+\log(2C)))$ inequalities realizes the whole price kernel in every maximizing face. With $`p=\lceil\log_2^2(2D)\rceil`$ all its images of rank at least two survive polynomially many fixed-depth polynomial-size support removals. A pyramid version covers all target directions indecomposably. Assignment has near-full alignment with both lifts small. |

The adverse example applies to the supplied terms. It does not give an initial inexpensive positive side for this target. The dimension result survives arbitrary common additions whenever the positive size premise survives, but does not exclude small pairs. For COVER and BRIDGE the next distinct test is to use **two successive exposures** chosen after seeing the negative lift. The single-price example controls arbitrary readouts of the first face. It does not ensure large residual directions on its proper subfaces. A cost argument would also need to use compatibility with the positive lift.

## Attribution and comparison

* [The supervisor's proposal](../../reports/2026-12-30-015116-rows.md) at `852994d9c6557baa4041336cc4929bfba6617723` supplies the root, external gates, independent switches, rank argument and exceptional-row count for individual products. [FACE](../face-transfer/paths.md) supplies the paired copy paths. [The signed cycle comparison](../face-reuse/cycle.md) independently keeps clique readers visible. [LOCAL's cubic test](../local-classes/deletion.md) supplied the common product price.
* The contribution here is the simultaneous placement under compression, the local deficit proof for bounded prices, the inverse and its fallback obstruction, forced readers, sparse switches, the row-only price threshold and the simultaneous grid counterexample. [FACE's grouped addition](../face-reuse/grouped.md) at `ffd16129c3cf5eb6a1840bc97774d9eb58ac9bd1` covers surviving reader axes. [RED](../aligned-addition/planes.md) supplies the removal question and [CANCEL](../deep-summand/depth.md) the partition and folding arguments. The new equal-support construction uses a single interpolated ball per price face.
* [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) supply the correlation price. [Göös, Jain and Watson, Theorem 3 and §4](https://arxiv.org/pdf/1604.07062#page=8) supply the sparse input. [Pelleriti and Pokutta, v1, Theorem B.3(i)](https://arxiv.org/pdf/2612.35578v1#page=38) is used only for S1. The matching, polygon, approximation and pyramid sources are cited at their individual uses. No novelty or priority verdict is implied.

The comparison used program and history search, semantic and academic records for correlation projections, matching, aggregates and extension complexity, and primary proof checks. The partial snapshots included arXiv release 316 through 29 December 2026, the 10 November 2026 S2AG CS subset with CS citing years from 2020 and abstracts from 2018, and Crossref links through July 2026. Checks included arXiv 1307.3543, 1604.07062 and 2612.35578 and the available DOI records `10.1007/s00454-014-9655-9`, `10.1137/16M109884X` and `10.1109/FOCS.2016.67`. Older outgoing and recent preprint links were incomplete. The local full-text search for the cone approximation title ran out of temporary query space. The [primary theorem](https://www2.isye.gatech.edu/~nemirovs/ApprLor_fin.pdf#page=3) was checked directly and the particular rational lift proved here.

## Verification status

All global arguments are author proofs pending independent review. [The earlier CHECK](../check-depth/review.md) addresses the real-input projected depth restriction, a separate input to the matching consequence. All seven Python scripts below and the signed-control replay passed. They include $5088$ initial charts, $4512$ packed charts, $2544$ forced-reader charts, $7328$ sparse records, $2560$ scalar-price records, four readouts and local matching tests. They test finite examples and tie conventions.

The six Lean files check $17$ declarations, including the column exchange, conditional dimension step, penalty bounds and midpoint estimate. Two use no axioms. The rest report only `propext`, `Classical.choice` and `Quot.sound`. They leave the global construction, quantitative applications and general adverse example to the written proofs. Run at the repository root.

```sh
set -e
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports
for proof in Paired Span Availability Sparse Threshold Ball; do
  (cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
    "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/$proof.lean")
done
for test in paired span availability sparse threshold ball controls; do
  python3 -B "$d/$test.py"
done
python3 -B "$d/../signed-control/control.py"
```
