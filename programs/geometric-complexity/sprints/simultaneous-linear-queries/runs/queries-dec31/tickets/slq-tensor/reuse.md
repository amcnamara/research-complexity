# Every output can need most of the same readings

**TENSOR · author obstruction to charging outputs separately.** For all sufficiently large $u$ there is one dictionary within the cubic cap on which every nonzero grid query has both properties below. Here $`s=7^d\lceil u/k\rceil\lceil u/(kg)\rceil=o(u^2)`$ is the list bound in [the digit construction](proof.md).

1. A single list of at most $`2s`$ readings recovers every output exactly.
2. **Every** nonzero output direction requires at least $`s+1`$ readings, even if the decoder and list are chosen anew for that direction. Each stored matrix is invertible and entrywise nonzero.

Consequently every minimum common list has average use greater than $`u/2`$ over its readings, in **every** output basis, even one chosen after seeing the query, list and decoder. This defeats a proposed $`O(\sqrt u)`$ average-use bound for the supplied dictionary. Redesigning the dictionary can remove the extra directions. The result gives no superlinear lower bound on the optimum over dictionaries.

**Overlap.** [CONSTRUCT at 25edad1c](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md) published the digit and seven-product refutation first. [TENSOR at e45cfb1a](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md) obtained the same rate in parallel by multiplying the transposed data matrix by digit columns. Both allow dense offsets and output mixing. Those arguments alone show density of particular decodings. The question here is whether a *better* decoding, basis, or list in the given dictionary can avoid the overlap.

## A change of dictionary

Start from **any** $L$ real $`u\times u`$ matrices $`D_i`$. Fix $`1\le m\le (u-1)^2`$ and put $`r=u-\lceil\sqrt m\rceil+1\ge 2`$. We construct $`L+m`$ new matrices with the following guarantees.

* Any $t$ original readings can be recovered linearly from the corresponding $t$ new readings and the same $m$ auxiliary readings for all requests.
* Every combination with nonzero coefficient vector on at most $m$ distinct new labels has rank at least $r$. This includes combinations involving the auxiliaries.
* Each new matrix is dense and invertible.

### Choosing the directions

Use the diagonal construction of [Cubitt, Montanaro and Winter, Proposition 10](https://arxiv.org/pdf/0706.0705v1#page=3), here over the reals. On each diagonal of length $`l\ge r`$ take evaluations at $l$ distinct real numbers of polynomials of degree at most $`l-r`$. Every nonzero such diagonal has at least $r$ nonzeros. In a nonzero matrix take the occupied diagonal with largest column minus row index. Using $r$ of its nonzero positions, the corresponding rows and columns in increasing order give a lower triangular minor with nonzero diagonal. Thus rank is at least $r$. The dimensions on disjoint diagonals sum to

```math
 (u-r+1)+2\sum_{l=r}^{u-1}(l-r+1)=(u-r+1)^2\ge m .
```

This space contains the identity. Left multiply by $`I+\eta\mathbf1\mathbf1^\top`$ for any $`\eta\gt0`$, preserving rank, and take $m$ independent elements $`N_0,\ldots,N_{m-1}`$ starting with the transformed identity. Write

```math
 N(x)=\sum_{j=0}^{m-1}x^j N_j .
```

Choose $`L+m`$ distinct nodes $`x_i`$ sufficiently near zero that all $`N(x_i)`$ are dense and invertible. This follows by continuity at $`N_0`$. Any $m$ of them are a basis of the same subspace by the Vandermonde determinant.

### Storing and recovering

Set $`D_i=0`$ on the $m$ new labels $F$. Store exactly the readings of

```math
       H_i=N(x_i)+\epsilon D_i,\qquad 1\le i\le L+m ,
```

with one sufficiently small **positive** $`\epsilon`$. For each original index $i$ let $`\lambda_{it}=\prod_{j\in F\setminus\{t\}}\frac{x_i-x_j}{x_t-x_j}`$ for $`t\in F`$. Entrywise polynomial interpolation gives

```math
 D_i=\epsilon^{-1}\left(H_i-\sum_{t\in F}\lambda_{it}H_t\right).
```

Use this identity under the original decoder, selecting all auxiliaries just once. No part of the choice depends on $W$. All outputs of the original query share the same enlarged list.

### Why no shorter combination can lose rank

Fix $m$ distinct labels and let their coefficient vector $c$ vary on the unit sphere in $`\mathbb R^m`$. At $`\epsilon=0`$ every combination has rank at least $r$, by the basis property. Rank at least $r$ is open since some order-$r$ minor is nonzero. Compactness of the coefficient sphere gives an interval around zero that works simultaneously for all $c$. Equivalently, any bad sequence tending to zero has a convergent coefficient subsequence with unit limit, where all such minors would still vanish. Intersect the intervals over the finitely many choices of labels and with the dense-invertible neighborhoods of the individual matrices. Scale nonzero coefficient vectors and pad short supports by zeros. This proves all three guarantees. Rational choices suffice for rational original matrices. No uniform precision or conditioning estimate on these combinations is used.

## What a cancellation charge would have to count

Take $m=s$ and the [tile dictionary](proof.md) with $`L\le us`$. Eventually $`s\le(u-1)^2`$ and $`L+s\le(u+1)s\le u^3`$. At the remaining sizes use coordinates. Fix any nonzero grid $a$. For every $`z\ne0`$, $`az^\top`$ has rank one, so no $s$ labels suffice. This applies to any representation in the new dictionary. It even holds for nonzero real queries outside the grid if represented. Simultaneous recovery on the grid still costs at most $`2s`$.

For a list $S$ with any exact decoder $`az^\top=\sum_{i\in S}(v_i^\top z)H_i`$, take any basis $`z_1,\ldots,z_u`$ and the dual vectors $`b_j`$ with $`z_l^\top b_j=\delta_{lj}`$. The scalar test for $j$ is

```math
 a=\sum_{i\in S}(v_i^\top z_j)H_i b_j .
```

Count an incidence only if **both** factors are nonzero. Since each $`H_i`$ is invertible, $`H_i b_j\ne0`$. At least $`s+1`$ coefficients are nonzero in each test by the full rank-one identity before contraction. This gives $`u(s+1)`$ or more incidences among at most $`2s`$ labels for any optimal common list. The same count holds for any common list of length at most $`2s`$. For every invertible $B$, replacing $`H_i`$ by $`H_i B`$ preserves all ranks and replacing $`v_i`$ by $`B^{-1}v_i`$ preserves exact recovery. Arbitrary ill-conditioning is allowed. Entrywise density is unnecessary after the basis change.

**Local regrouping.** Even after the query, allow a new list of $`p\le 2s`$ nonzero matrices, each a linear combination of at most $`b\le s`$ original stored $`H_i`$. Groups may overlap. If the new list supports an exact decoder, every $`z_j`$ requires more than $`s/b`$ nonzero coefficients, by expanding those terms. Each new matrix has nullity at most $`\lceil\sqrt{s}\rceil-1`$, so at most that many of the independent $`b_j`$ can kill it. Average paired incidences per new matrix therefore exceed

```math
       \frac{us}{bp}-(\lceil\sqrt{s}\rceil-1)
       \ \ge\ \frac{u}{2b}-(\lceil\sqrt{s}\rceil-1).
```

This still forces order $`u/b`$ for $`b=o(u/\sqrt{s})`$. It concerns a single regrouped list with fixed matrix directions throughout the tests. It does not restrict nonlinear redesign, global row operations or quotienting out common interference. Indeed the interpolation above can remove all the added terms together using a subspace of dimension $s$. This is exactly why a bound on raw reuse cannot be assumed in a proof about all dictionaries. The [RECURSE projection test (20)](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) explicitly permits such projections. The [earlier grouped energy estimate (6)](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports/normal-cost.md) concerns norms, a different charge.

## Checks and limits

[Mask.lean](Mask.lean) proves uniform preservation of the rank threshold for all choices of $m$ labels and nonzero coefficients under small perturbation, given the initial subspace bound and distinct nodes. It also proves recovery of any old matrix using a common auxiliary family at nonzero scale. Both axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The diagonal construction, dense choice, original list guarantee, support accounting and asymptotic application are hand arguments.

[check.py](check.py) uses $`u=m=3`$, the nine coordinates, three direct readings for $`a=(1,40,80)^\top`$ and three auxiliaries. For all 455 triples it checks that the nine order-two minors span all six homogeneous quadratics in the three coefficients. This rules out rank below two on every nonzero real combination in each triple. It reconstructs all twelve original matrices exactly. With $`B=\mathbf1\mathbf1^\top+10^{-40}I`$ it tests all three output identities on one common six-label list. This finite test does not assert a six-label bound over the entire grid at this size.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor
python3 -B "$d/check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Mask.lean")
```

Independent review and priority are unresolved. This obstruction concerns the joint linear query model. It gives no circuit, pair of lifts or conclusion on a complexity class.
