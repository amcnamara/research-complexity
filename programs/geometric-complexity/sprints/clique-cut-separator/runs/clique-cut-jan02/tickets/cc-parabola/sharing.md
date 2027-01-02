# A single inequality can supply the rank on every star

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · candidate. This tests whether the [physical rank requirement](crossing.md) at `8e0e8a490df74adb630cbaf6ea7848e506cade30` charges new inequalities as the intervals, partitions or graph change.

**It need not.** From *any* full separator with $s$ inequalities one can obtain a full separator with $`s+O(N^2)`$ inequalities and choose its preimages so that the following holds simultaneously on every [star layer](star.md) of `83ab5c0837bc9c251a558303b8fbcf9869a4bd9e`.

* Among the physical slacks there is one designated slack. Every other slack has completion rank at most two across **every** split of the sites. The designated slack is the number of distinct selected graph edges minus one. Its rank is at most $m+2$ on every split and at least $`\Omega(m)`$ on **every balanced split** of the hard layer, even on fully specified submatrices. Here $m=2r-2$.
* The inequality is the **same** for every graph, weight, relabeling and split. The property holds in the cube and in the plane, in any one chosen order of the reflected bits. The polytope may change. All required encodings stay, every forbidden encoding stays out and the gap stays free.
* The corresponding statement holds for the left factors of an arbitrary $s$-product shifted Hamming or squared-distance witness after increasing the width by $`O(N^2)`$ and, if necessary, **reducing** the common positive shift. There is no fixed-shift upper claim.

The rank on required selections is measured with arbitrary completions as in [the lower bound](crossing.md#statement). The construction works even when each field pair is encoded by any function of its own value and a private choice of cancellation. Assign the private choices for a varying spoke to its site. Those on fixed fields may go on either side. This product of local choices covers every encoding. A table obtained by prescribing joint functions of both sides for those choices need not have small rank. No assumption on such choices enters correctness on the grid.

## A branch that admits only genuine data

The earlier [cut control](star.md#a-single-cheap-lift-defeats-the-whole-example-family) excluded the independent examples. Here the opposite guarantee matters. We build a small branch containing every genuine star corner but admitting **only** corners in $K$. It can then be added to an arbitrary separator. In particular its fractional points may never force acceptance of another forbidden corner.

At a binary input subtract the fields to get $Y$. Require nonnegativity. Use $`B_0=r(1+2r^2)`$. In the notation of [the star formula](star.md#all-variation-has-one-bit-per-leaf), precisely the old pairs and the pairs joining the center to the old labels have value greater than $`B_0`$. Indeed the old pairs are at least $`4r^3(r-2)-1\gt B_0`$ and the center to old entries are strictly larger still. Every other bound follows from (3) there. To see the strict comparison, let $`A-\lambda`$ be the common old entry. Then

```math
 r\big(Y_{ca}-(A-\lambda)\big)
   \ \ge\ H-p_0t(r-2)\ \gt\ 0 .
```

The omitted terms are nonnegative. A clique containing the center contributes at least as much on average to $ca$ as to an old pair. The $`[c]`$ contribution to the displayed difference after multiplying by $r$ is exactly $H$. The singleton penalty is from $`[i]`$, and $`H\ge4r^4`$ dominates it. Consequently the center is the unique label incident to $r$ maximum entries.

Perform the following checks by gates and linear constraints. Rejecting means the branch has no feasible lift at that corner. Inputs need not be promised for the checks to be well defined.

1. Mask entries at most $`B_0`$ to zero. Require a positive maximum of the masked array and a unique label $c$ incident to exactly $r$ such maxima. Take its neighbors above $`B_0`$ as $R$ and its positive neighbors at most $`B_0`$ as $V$. Require $`|R|=r`$, $`|V|=m`$, and a zero row at the remaining label.
2. On $V$ recover $`x_i`$ from $`Y_{ci}\bmod r=r-2`$, putting it zero elsewhere. Let $`T=\sum_i x_i`$ by an **equation**, with no intermediate binary sums of these indicators. Recover nonnegative integer multiplicities $`d_{ij}=Y_{ij}/r`$ for pairs inside $V$ and use zero elsewhere. Require divisibility and $`M=\sum_{i\lt j}d_{ij}\le2r^2`$. Set $`d_i=\sum_{j\ne i}d_{ij}`$.
3. Impose the following equalities according to the recovered roles, with $`p_0=2(r-2)/(r-1)`$. Use two real variables $`1\le H\le5r^4`$ and $`0\le\lambda\le1`$.

```math
 \begin{aligned}
 Y_{ci}&=r(1+d_i)-2x_i, &
 Y_{ai}&=r-2+(r-3)d_i,\\[0pt]
 rY_{ca}&=(r-1)H+(rm-2T)(r-2)+rM(r-3),\\[0pt]
 \binom r2(Y_{ab}+\lambda)
     &=(H+p_0T)\binom{r-1}2+(rm-2T)\binom{r-2}2+rM\binom{r-3}2 .
 \end{aligned}
```

Here $`a,b`$ are distinct old labels and $i$ is a leaf. The graph is read once on the original labeled pairs. Each guard need only test the roles of the two endpoints, with both orientations allowed. For a guarded residual $F=0$ and its Boolean guard $g$, use $`|F|\le C(1-g)`$. One valid $C$ is one plus the sum over terms of the absolute coefficient times the maximum absolute input to that term. Use field bounds, gate boxes, $`0\le T\le m`$, the displayed bounds on $`T,M,H,\lambda`$ and $`0\le d_i\le 2r^2`$. Impose those bounds explicitly. No product of unrestricted real variables occurs.

4. For each physical pair use gates for $`a_{ij}=x_ix_j\mathbf1_{\{d_{ij}\gt0\}}`$. Use just one final inequality

```math
                         \sum_{i\lt j} a_{ij}\ge 1 .                       \qquad (1)
```

Indeed the equations force the array to be exactly [the signed combination (2)](star.md#a-common-replacement) with these recovered parameters. The construction there used special $`H,\lambda`$ for integrality. Its repair works for the entire intervals here. An edge selected by (1) pays the trade and the array lies in $K$. Conversely the exact star choices always satisfy the guards and recover (1) precisely on selections containing an edge. The tags and the graph are determined by $Y$, and the two old-entry equalities determine $`H,\lambda`$ uniquely. The choice on a required star word therefore works across all its uses.

### Which rows vary

On a fixed layer everything after masking for the maximum is constant, including all role flags. Subtract the fields **locally** before any other processing. A private cancellation may vary arbitrarily in its own block. Every local subtraction, comparison or remainder wire still depends on at most one block. When reading values inside $V$, mask the other entries to zero before combining any information. The multiplicities and their aggregates are constant. To compute $`x_i`$ on the original labels, mask each incident residue bit by the other endpoint's center flag and the leaf flag at $i$ before taking their OR. Only the true center can contribute.

Thus the only two-site gate calculations are on individual pairs in step 4. Every such gate slack is a function of two Boolean site bits with real matrix rank at most two on any split. The usual gate boxes, complement equations and three inequalities per AND suffice at corners. The scalar bounds and guarded equalities also meet this rank limit. In a completion one may take $T=t$ and the true $`H,\lambda`$ everywhere off the layer. Even an inactive guarded residual involves only a constant, the value of its own decoded pair and at most one selected bit, so it is additive across the split. Old branches will contribute zero slacks on this layer. This leaves only (1). Its slack is a quadratic with rank at most $m+2$ by grouping mixed terms by one endpoint. Assigning these values off the layer only completes matrices. It makes no feasibility assertion there.

For the converse on the hard layer, its most probable size $t$ is at least four for sufficiently large $m$. There are $`\Omega(m^4)`$ independent four-sets by greedy choice at bounded degree, and their fixed positive weight eventually beats the total weight of all smaller sets. Also $`t\le\alpha m`$ as in [the common population](crossing.md#a-common-population-of-forbidden-vertices). Take the induced crossing matching there and select both endpoints of one edge. On the remaining $`l=\Omega(m)`$ matching edges select a singleton on the left and any $t-3$ endpoints on the right. Leave all other bits zero. We have $`1\le t-3\lt l`$. Every entry is required because of the pinned edge. The slack (1) is the singleton by subset incidence matrix. It has rank $l$. A dependence gives coefficients summing to zero on every subset of the prescribed size. Exchanging one element makes all coefficients equal, so all are zero.

## Reflections do not need additional high ranks

Use the [endpoint linkage](star.md#a-single-cheap-lift-defeats-the-whole-example-family) with bits $`b_i`$, signs $`\sigma_i=2b_i-1`$ and $`w_i=2^{N-i}`$. For either orientation $`\tau=\pm1`$, a reflection or linkage slack at an endpoint is

```math
 \begin{aligned}
 (1+\tau\sigma_i)(w_i+f_{i+1}-b)
   &=(1+\tau\sigma_i)(1-b)\\[0pt]
   &\quad+\sum_{j\gt i}
      (1+\tau\sigma_i) w_j
             \left(1+\prod_{k=i+1}^j\sigma_k\right),
 \end{aligned}                                                          \qquad (2)
```

where $b=0$ for a reflection bound and $b=1$ for a linkage bound. This uses $`w_i=1+\sum_{j\gt i}w_j`$. At **all** points replace the original inequality by an equation setting its affine slack equal to a sum of fresh nonnegative variables, one per term. This preserves feasibility since any nonnegative amount admits a split. At the required endpoints take the actual terms of (2). Each has rank at most two across arbitrary splits, since any interval product of signs factors across the two sides. This argument even allows repeated occurrences of the same site in different bits of its field pair. No interval parity is imposed on fractional points.

The branch costs $`O(N^2)`$ inequalities including the split bounds. With field length $`b_0=dJ`$, schoolbook field subtraction, masking, constant division and comparison of the $d$ entries take $`O(d(b_0+\log k)^2)`$ gates using a running maximum of the masked values and then comparing all entries to it. The counts of incident maximum flags and other role tests take at most this order as well. Sum aggregations not needed as bits are affine equations. There are $O(d)$ role checks and $`O(N^2)`$ sign-split variables. Coefficients have $O(N)$ bits including powers of two and the guarded constants. The branch can be generated in polynomial bit cost using the [field computation](star.py). These uniform bounds are for the added branch alone.

## One redesign of a full witness

**Lift.** Take the convex hull of the original separator and this new branch. Both images lie in the cube or both lie in the whole polygon, as appropriate. A forbidden vertex of that common ambient polytope cannot enter by convex combination. The old separator retains every required corner.

Use the [Balas union construction, Theorem 1 in Conforti, Di Summa and Faenza](https://arxiv.org/pdf/1711.00891#page=1). For completeness homogenize both systems with respective nonnegative weights summing to one, including their equations and affine projection offsets. Add the two outputs. Positive weights give scaled feasible points. At weight zero the system describes recession directions whose projected part is zero since the image is bounded. This proves equality with the convex hull even with unbounded fibers. There are two extra inequalities. At every required star corner take weight one on the new branch and zero for every old variable. Every physical old slack vanishes. At all other required corners one may use the old lift. This is one joint choice.

**Products.** In either geometry take the new branch alone. For each forbidden vertex take its affine Hamming reading or the affine tangent reading $`v-2f(y)u+f(y)^2`$ in plane coordinates $`(u,v)`$. On the common ambient polytope this vanishes exactly at that vertex. Its minimum on the nonempty new branch is positive. Take the minimum $`\delta`$ of these positive minima and the original shift. Finite linear programming duality at each attained minimum expresses the reading minus its minimum as a nonnegative combination of the branch slacks, with free equations vanishing. Add one constant row coordinate for the difference between that minimum and $`\delta`$. Use these products on required star rows only, extending their left factors by zero on all other rows. On those other rows use the original products and one extra product for the decrease in shift, zeroing their left factors on the stars. This pays the whole table at shift $`\delta`$ with one set of column functions and the claimed slack ranks on the stars. It does not require computing real minima uniformly.

In particular the active rank from [the crossing theorem](crossing.md#statement) cannot be added over the graph restrictions to rule out polynomial cost. The **full** upper hypothesis in this redesign is precisely an existing separator or product witness at whatever size it already has. No bound on that size beyond the polynomial overhead follows. The general problem is to force different paid rows after such simultaneous changes or find one cheap lift for all remaining forbidden vertices.

## Checks and provenance

[Sharing.lean](Sharing.lean) verifies the nonnegative split after substituting the endpoint and geometric series, the strict center comparison from the scalar bounds and the membership kernel argument given the subset exchanges. All three axiom reports list only `propext`, `Classical.choice` and `Quot.sound`, with the [same toolchain](star.md#verification). [sharing.py](sharing.py) checks the recovered roles, graph, scale and edge count on 592 relabeled inputs with field cancellations, including an empty graph, a complete graph and 18 parallel edges. It also verifies 18,432 reflection and linkage slacks. Branch soundness, rank, simultaneous redesign and complexity bounds use hand arguments.

The union is the classical disjunctive formulation. I checked the above theorem in arXiv:1711.00891v1 and the indexed citations and references under both that identifier and [the article DOI](https://doi.org/10.1007/s10107-018-01358-9), using the snapshots and gaps in [the search record](crossing.md#evidence-and-attribution). The [prior grid review](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md#a-common-shift-without-another-factor) already uses duality for positive shifts. The simultaneous control of the individual ranks on this fixed family is the deduction here. Priority remains open.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola
python3 -B "$d/sharing.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Sharing.lean")
```
