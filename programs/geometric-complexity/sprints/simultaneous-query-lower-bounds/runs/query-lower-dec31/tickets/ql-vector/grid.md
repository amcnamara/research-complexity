# An output quotient helps few tiles on the whole grid

**VECTOR · author obstruction for [slack](../../../../../../OBLIGATIONS.md).** The cost of the best common list for one dictionary can change very little under **every** proper output quotient. This holds even if the kernel is chosen after seeing the dictionary, the query and all possible decoders. The [sprint](../../../../SPRINT.md) asks about the optimum over dictionaries. That remains open.

## Statement

Fix an integer $`r\ge 5`$. For every sufficiently large $u$ there is one dictionary $D$ of at most $`u^3`$ scalar real linear measurements of an arbitrary $`u\times u`$ real matrix $W$. For $`a\in\{0,\ldots,u^4-1\}^u`$ let $`t_D(a,K)`$ be the minimum number of distinct readings on one list that linearly recovers $`W^\top a`$ modulo the output subspace $K$ for **all** $W$. Both the list and the decoder may change with $`D,a,K`$. They have no other data access. There are no bounds on coefficients, cancellation or address computations.

For every $a$ and every $K$ of dimension $`k\lt u`$,

```math
 \begin{aligned}
 t_D(a,0)&\le O_r(u^2/\log u),\\[0pt]
 0\le t_D(a,0)-t_D(a,K)&\le O_r(k u^{2/r}/\log u).
 \end{aligned} \qquad (1)
```

The second bound is $`o(k\sqrt u)`$ uniformly for $`1\le k\lt u`$. It also bounds the decrease in the worst cost for a fixed $K$, by taking a maximizing full request, and in the mean for any common request law. One loses $`uk`$ dimensions of linear answer functions on the whole grid, as the grid contains the unit requests. Thus neither $`\Omega(uk/\log u)`$ nor $`\Omega(k\sqrt u)`$ savings per discarded space is always available. The bound concerns the **difference of two optima for the same store**. It gives no lower bound on $`T(u)`$.

## Why different queries cannot use different tiles to escape

Consider finitely many tiles indexed by $i$. Their real data variables $`Y_i`$ vary independently. Tile $i$ has local linear readings involving only $`Y_i`$, with distinct labels across tiles. At each of finitely many requests $a$ the full answer is

```math
                \sum_i P_i A_{i,a}Y_i ,
```

where $`A_{i,a}`$ has values in $`\mathbb R^{w_i}`$ and $`P_i:\mathbb R^{w_i}\to\mathbb R^u`$ is injective. Partition tiles into strips with $`\sum_{i\text{ in strip}} w_i=u`$. In each strip we require the concatenation of its $`P_i`$ to be invertible.

The minimum cost is the sum of the local minima, both before and after quotienting. For necessity vary just one tile with the other variables zero. For sufficiency sum the local answers. Reuse of a reading across all output coordinates is allowed in both directions.

For a local sublist $S$, write $`D_{i,S}`$ for its map and form the subspace

```math
              B_{i,a,S}=A_{i,a}(\ker D_{i,S}).
```

The sublist suffices modulo $K$ exactly when $`P_i B_{i,a,S}\subseteq K`$. Indeed the projected answer must vanish on the kernel. Conversely it then factors through the measured image and the linear map extends to the reading space. For each nonzero $`B_{i,a,S}`$ choose one nonzero witness in it before fixing the embeddings.

Choose the $`P_i`$ so that **any** choice of at most $u$ witnesses from distinct tiles has linearly independent images. For each such choice separately, some minor is a nonzero polynomial in the entries of the embeddings, since the chosen vectors can be sent to distinct coordinate vectors. Each strip determinant is also a nonzero polynomial. The finite product is nonzero somewhere over the reals. This choice depends only on the local measurement schemes and possible requests. All coefficients are fixed in advance.

Fix $K$ now. If a tile ever becomes cheaper, a cheaper sublist has nonzero $`B_{i,a,S}`$ with its witness mapped into $K$. Picking one such witness per improved tile gives at most $k$ tiles, since $`k+1\le u`$ independent vectors cannot lie in $K$. **This same set of at most $k$ tiles covers all improvements over all requests**, even with different optimal sublists. If local full costs are at most $H$, savings are at most $`kH`$ at every request. The proof also covers arbitrary invertible mixing of all output coordinates by transporting $K$ back.

## Tiling and the alphabet

Take $`b=\lceil u^{1/r}\rceil`$, $`n=\lceil u/b\rceil`$ and any exact size-$b$ grid scheme with $`L_b\le b^3`$ readings and worst cost $`C_b`$. Split rows into $n$ strips of heights at most $b$. In a strip with row matrix $`W_s`$, define $`Y_i`$ by partitioning the rows of $`P_s^{-1} W_s^\top`$ into $n$ pieces of widths $`w_i\le b`$, where $`P_s`$ is the strip concatenation. This is an invertible change of data coordinates, made separately in each strip. The $`Y_i`$ are independent, and $`A_{i,a}Y_i=Y_i a_s`$ for the corresponding slice $`a_s`$. Their embedded sum is exactly $`W^\top a`$. The local maps used to select the embeddings are therefore independent of the eventual choice of $`P_s`$.

Use the smaller dictionary on $`Y_i^\top`$ with zero padding on both edges. Each stored scalar is linear in the original $W$. Decompose the query slice into $r$ base-$`b^4`$ digits coordinatewise, possible since $`u^4\le b^{4r}`$. Use the same local store on each digit and sum with the corresponding powers of $`b^4`$. The union of the lists costs at most $`H=r C_b`$. This is an upper bound on the local optimum. The witness argument tests **all** local sublists against the actual slice, including choices unrelated to that digit policy.

```math
 L\le n^2 L_b\le 4u^2 b\le u^3,\qquad
 t_D(a,0)\le n^2 r C_b,\qquad
 t_D(a,0)-t_D(a,K)\le kr C_b. \qquad (2)
```

The last storage inequality holds eventually. For (1) take the [checked signed-address dictionary](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) at size $b$, giving $`C_b=O(b^2/\log b)`$ for all sufficiently large $b$. This is the only non-elementary input to (1). The **original** checked design already has independent rectangular tiles with fixed local stores, so the same change per strip gives the bound $`kN_*`$ there, with $`N_*`$ the number of paths per tile in [the original proof, “Iterate, then tabulate”](https://github.com/amcnamara/research-complexity/blob/52d3832efddadcbab801a26b948cb0cea38712a3/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-address/proof.md). The extra tiling in (2) allows arbitrarily small fixed exponents using just the checked rate.

For $`u=b^r`$, (2) preserves any hypothetical $`C_b=o(b^2/\log b)`$ on an unbounded sequence, since the ratio to the matching scale grows by at most $`r^2`$. Thus restricting the desired savings inequality to hypothetical faster families at that scale would still require ruling them out. The analogous argument at $`b^{3/2}`$ loses a power of $b$.

## Controls and limits

* In the [sign block example](../../../../TRANSFER.md) every block has its own full vector of independent data and the ordinary coordinate frame. Killing $k$ coordinate directions saves $k$ reads per block on the displayed list. With a separate generic basis in each block the proof above bounds the **number of blocks** that improve by $k$. In fact only $k$ labels per word in total can be omitted in the resulting optimal policy, since one can take all block basis vectors in general position and each scalar data coordinate varies independently. Repeating one basis across blocks would invalidate the witness condition.
* Output changes and invertible changes of **data variables** preserve the appropriate cost comparisons. The new embeddings in (2) are chosen for the specified local stores. They can also be chosen after arbitrary changes of reading basis **within** each tile, with the costs of those changed stores. Arbitrary mixing of **stored labels across tiles** can destroy the independent access premise. Even on the sign example, one can mix the readings for each block and pattern back into aligned coordinate frames, then redecode. Any argument that permits such redesign needs a new justification for a saving.
* The finite avoidance idea extends [TRANSFER, equation (2)](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-transfer/transfer.md), where one generic scalar test retains the full common cost. [TENSOR's reuse example](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/reuse.md) makes every output direction cost more than half its common upper budget on a supplied dictionary. Here the new comparison is an **additive** bound from actual optimal readings simultaneous over every proper kernel, with one exceptional set of tiles per kernel. Priority remains open. The [observation bound](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-observations.md) requires a common linear correction on matrices, absent from this argument.

## Verification

[Savings.lean](Savings.lean) proves the existence of a common kernel witness for each insufficient list and deduces one exceptional set and the cost bound from witness independence, a witness for each improvement and the local cap. The factorization converse, finite avoidance, independent variable decomposition, address theorem and asymptotics remain hand inputs. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for both printed declarations.

[tiles.py](tiles.py) checks a four-output example with eight tiles. Each two-dimensional tile stores both coordinates and their sum. The three residual lines come from the three one-reading choices. The sum permits saving a read on killing the difference line, even when both original coordinate directions survive. Integer elimination verifies all 5,670 transversals of four tiles. Every proper kernel has the same hits as the span of the witnesses it contains. Testing all independent witness subsets of sizes zero through three gives maximum total savings of zero through three respectively. Without separate strip bases a line helps four tiles. There are also 36 digit and storage checks around perfect powers. These are finite controls.

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector
python3 -B "$D/tiles.py"
node graph/github_math.cjs "$D/grid.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Savings.lean")
```
