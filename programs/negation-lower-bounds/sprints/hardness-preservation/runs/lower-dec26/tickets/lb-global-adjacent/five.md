# An exact pin threshold for three component types

Here is a smaller obstruction than [the six stars](stars.md), with a different cause. Even **fractional** combinations of full component placements can miss the required multiplicities by order $`\log n`$. Single-vertex extensions, many gains, and prices proportional to the edge input length can nevertheless coexist. The forward game has an explicit threshold here. Above it there is an unconditional circuit bound. Below it the price question for the entire three-type class reduces to a short list of families with the same component types on both sides.

## The signed counts

For fixed $`r\ge1`$ let $`F_i=P_i\square K_r`$ be the path of order $i$ times the clique of order $r$. Take any two disjoint unions of $`F_2,F_3,F_5`$ on the same number $n$ of vertices. Write $`a_i,b_i`$ for their multiplicities in source and target, in [the model](height.md). Put

```math
R=a_2-b_2,\quad S=a_3-b_3,\quad T=b_5-a_5,\quad 2R+3S=5T .
```

There is an integer $`u=R+S-2T`$ with

```math
R=T+3u,\qquad S=T-2u,\qquad d=r(T+u),\qquad g=2d,\qquad E=0 . \qquad (23)
```

Indeed each component contributes $`2r`$ vertices of degree $r$, with all others of degree $`r+1`$. In this note assume $`d\ge0`$ and noncontainment.

A full placement into a target component must use whole source components, by connectedness. Orders force equal types except that a target $`F_5`$ can receive one $`F_2`$ and one $`F_3`$, called a split. A containment exists exactly when $`R=S=T\ge0`$, equivalently $`u=0`$ under nonnegative surplus. In that case make the splits using consecutive fibres. Even nonnegative **real** counts of full placements meeting all multiplicities would require $`R=S=T`$, since the split is the only change. This includes assigning a distribution of full placements to each target separately with just the expected source counts prescribed.

Number the fibres of $`F_5`$ from one to five. In any split, $`F_3`$ occupies three consecutive fibres starting at one or three. Its ends map to odd positions and its centre maps to two or four. For $`r=1`$ this follows from the path. For $`r\ge3`$ a clique of size $r$ must lie in one fibre, since edges across fibres are in no triangle. The fibre path must then be consecutive. For $`r=2`$ the four-cycles in this ladder are exactly the squares on consecutive fibres. The two squares of $`F_3`$ share an edge, so they occupy adjacent squares, with their common edge in the middle fibre of the image. In a placement of equal type the edge counts force an isomorphism. Distances from the end fibres of $`F_5`$, identified by degree, preserve the central fibre and the set of odd fibres.

## Threshold theorem

Use the [forward extension game](gates.md) with restriction closure and the empty state, ignoring price and gain conditions for now. Call a state **locally valid** if at each touched target component separately the pins there agree with a full placement using whole source components. The source components used there cannot have pins going elsewhere. We require no common completion of all the target components.

Set

```math
\sigma=T-4|u|,\qquad K=\max(0,\sigma+1) . \qquad (24)
```

The largest number of pins for which a family of locally valid states has the forward extension property is **exactly** $K$. With no local validity condition this largest number is between $K$ and $`K+5r`$. The positive price therefore satisfies

```math
P(A,B)\le(n+1)^{3K+15r+O(1)} . \qquad (25)
```

In particular bounded **upper** values of $`\sigma`$ give unconditional polynomial price even if the surplus grows and the high and low classes are both large.

### A forced sequence of placements

Suppose there are already $t$ pins, one from each of $t$ distinct source copies of $`F_3`$ to $t$ distinct target copies of $`F_5`$, and no others. At an offer every single extension must have local validity. Each of these $t$ source components can only offer positions in its own reserved target. No other $`F_3`$ and no source $`F_5`$ can be offered inside any reserved target. These facts concern individual pairs of an offered bijection, so they hold for the whole offer.

Consider the $`b_5-t`$ untouched target components of order $`5r`$. Their middle positions can only receive the central fibre of some source $`F_5`$ or an end vertex of a free source $`F_3`$. All $`a_5`$ source copies must use the untouched long targets. All the $`b_3`$ short targets of order $`3r`$ consume two end fibres each from the pool of free source copies of $`F_3`$, measured in vertices, even if supplied from different copies. Thus there are exactly $`2r(S-t)`$ free source end vertices of this type offered to untouched long targets. These must cover all central positions left over, and fit among the leftover odd positions, giving

```math
r(T-t)\le 2r(S-t)\le 3r(T-t)
\quad\Longleftrightarrow\quad t\le T-4|u| . \qquad (26)
```

When (26) holds, $`T-t\ge4|u|\gt0`$. Hence some untouched middle position is offered a free end of an $`F_3`$. Pin that pair. This forces the same situation with one more reservation. Starting from zero, (26) rules out an offer past $K$ pins, including at the empty state when $`\sigma\lt0`$.

### The matching offer

For $`\sigma\ge0`$ retain the states through $K$ pins witnessed by **disjoint** full placements on touched targets only. Equal assignments can use any isomorphism. Allow either order of a split, independent reversals of source components and permutations of their fibre indices constant along each source path. Restricting states can only release placements. At a state below $K$, fix a witness with $`t\le\sigma`$ splits. Offer its unused positions, then provisionally assign every unused target of short type an equal source, and every unused long source an equal target. The remaining counts are

```math
R'=R-t,\qquad S'=S-t,\qquad T'=T-t .
```

They are positive by (23) and (26). There remain $`R'`$ copies of $`F_2`$, $`S'`$ copies of $`F_3`$, and $`T'`$ long targets. Make a **vertex** offer on these, using (26).

1. Put the $`rS'`$ centres of the threes in distinct positions of fibres two and four. There are $`2rT'`$ such positions, enough by (26).
2. Put their $`2rS'`$ ends in distinct odd positions, filling the entire middle fibre of every remaining target first.
3. Exactly $`2rR'`$ places remain, all in fibres one, two, four and five. Assign the vertices of the twos arbitrarily to them.

Any one pair of this offer agrees with a full split. Use the component specified by that pair and any remaining component of the other length. Orient and permute indices to realize the match. Keep the old reservations and discard the unused provisional choices. This establishes the full extension property. It requires no fractional decomposition of the offer into disjoint assignments, which would conflict with (23). If $`\sigma\lt0`$ only the empty state is needed.

### Removing the local requirement

In an ordinary forward family through $k$ pins every state of size at most $`k-5r`$ is locally valid. For one touched target component expose all remaining positions using inverse offers. This needs at most $`5r-1`$ further pins. Their preimages together with the old preimages there are a union of whole source components. Otherwise a source edge leaves that set. A previously pinned outside endpoint already violates forward preservation, and an unpinned one can be exposed with one more pin to give the same violation. Every source component in the preimage is therefore entirely there, giving the required placement. Restricting to these smaller states proves the additive bound.

To prove (25), take $`K+5r+1`$ pins. In the finite [deletion construction](normalize.md#the-collection-with-high-price) use just forward violations, restriction closure and Hall's deficient-set rule for extension bijections. The empty state cannot survive. Each physical position test is an OR of ANDs of already constructed comparisons on the unchanged input. Its threshold and those gates have polynomial overhead per state with a physical assignment. The number of these assignments is bounded by summing $`n^{3i}`$ up to the pin limit. This proves (25) with unlimited sharing and no ordinary premise. If the pin limit exceeds $n$, enumerating the copies already suffices for that bound.

## A list sufficient for the whole three-type class

Fix any $`c\gt0`$. Choose an integer $`h\ge\max(1,9r/c)`$. At every positive integer $z$ set $`M=2^{hz}`$. Use **only** the following $`2z`$ pairs, with integer $`1\le|u|\le z`$.

| Type | Source | Target |
|---|---|---|
| $`F_2`$ | $`M+8z+3u`$ | $M$ |
| $`F_3`$ | $`M+8z-2u`$ | $M$ |
| $`F_5`$ | $M$ | $`M+8z`$ |

Their common order and parameters are

```math
v=r(10M+40z),\quad d'=r(8z+u)\le c\log_2\binom v2,\quad
\sigma'=8z-4|u|\ge4z . \qquad (27)
```

All large $z$ satisfy the indicated bound. There are linearly many vertices in each degree class on each side. Both ordinary recognizers are polynomial by bounded degree.

**Polynomial price for (27) with one exponent is equivalent to polynomial price for this three-type class at every fixed logarithmic surplus constant.** The forward implication is the substantive one. Start with any pair of order $n$ at $`d\le C\log_2 N`$. By (25) only $`\sigma\ge0`$ matters. Put $`D=d/r=T+u`$. Then $`3T\le4D`$ and $`3|u|\le D`$. Choose

```math
z=D+\lceil 2\log_2 n\rceil+1 .
```

This is $`O_{C,r}(\log n)`$ and $`M\gt n^2`$. Add common components to make $`b_2,b_3,a_5`$ all equal to $M$, then add $`8z-T\ge6z`$ copies of the change from one two and one three to one five. This gives (27) **with the same nonzero discrepancy** $u$, proving noncontainment even after arbitrary mixing of old and new components.

The added lower graph fits into the added upper graph. Fix any such placement and substitute constant added lower edges, with cross edges zero, on the remaining $`v-n`$ positions of a separator for (27). Each original positive extends correctly, and each original negative extends to a subset of a new negative. The new circuit therefore separates the originals without extra gates, with $v$ polynomial in $n$. This proves the implication. The same argument works with prescribed matches on old vertices and pins agreeing with the chosen added placement. Only the lower inequality on price from [the earlier comparison (13)](normalize.md#the-two-circuit-inequalities) is needed. Here most new and old components cannot be distinguished by order.

## Simultaneous test with no fractional packing

Every pair in (27) satisfies [the simultaneous obstruction (7)](footprint.md) for common positive constants. Use the matching offer through $`k=z`$ pins. A reservation uses vertices in a single target. Its only possible gains are edges of the join in a split. Hence all gains form a matching. With $l$ gains and $p$ promotions on the pins, $`d'-l`$ and $`2d'-p`$ have order $`\log v`$.

All but at most $k$ copies of each type on each side are untouched by reservations. Each unused long target can receive one specified two and one specified three from the unused sources. The residual counts suffice by (26), even after one more split. This gives linearly many possible target join edges, linearly many possible promotion targets, and quadratically many pairs of source endpoints by varying the two sources. Use one or two free pins as appropriate. The same binomial calculation as [for the stars](stars.md#simultaneous-gains-and-prices) gives the two strict gain tests and the promotion test.

For the price, freeze all touched placements, fewer than $`5r(k+1)`$ vertices. Use the [exchange proof (8)](footprint.md#why-many-input-wires-are-needed) with degree bound $`r+1`$ and $`\delta=1/(500r)`$. At each still free label of large inspected degree put an entire unused common $`F_5`$ identically on both sides. As before skip any label already covered. There are more than enough copies since $`M\sim v/(10r)`$. Fewer than half the labels are frozen and all frozen components are complete. The exchanges on the remaining vertices give the required price cutoff proportional to $`\binom v2`$ at **every** retained state. Taking $`u=z`$ makes $`R-S=5z`$, so even the full fractional counts miss by logarithmic order.

### At arbitrary polynomial prices

If a superpolynomial sequence exists in this three-type class at some fixed logarithmic constant, the construction of (27) gives a sequence where, for **each** fixed pin bound $`k\ge2`$ and polynomial exponent $`p\ge1`$, all the simultaneous conditions hold eventually at $`s=H=J=\lceil v^p\rceil`$, with linearly many target edges and promotion positions and quadratically many source pairs. This is conditional. It does not follow from the linear price cutoff just proved.

Indeed choose the old sequence with prices above $`n^w`$ for $`w\to\infty`$. Apply [the old-state deletion and product argument](normalize.md#the-collection-with-high-price) at $`\lceil v^p\rceil`$ on the original graphs. Its polynomial bound cannot delete the empty state. Combine the resulting old family with all restrictions of **complete** assignments on the added components using equal components and $`8z-T`$ splits. The restriction above keeps the price of each combined state above the cutoff. Bijections combine and restrictions stay legal. Only a bounded number of splits can be reserved. Every unused added long target can take a split by exchanging roles, and any unused two and three can occupy it. There are linearly many added copies of each type because $`M\gt n^2`$. Thus the required positions are available in one family, including arbitrary lists of disjoint choices up to the remaining pin budget. The residual surplus and promotion differences are logarithmic, giving the required strict inequalities. The converse at arbitrary polynomial prices already follows at the empty state.

Consequently the full-price issue persists on the list (27) exactly if it persists in this three-type class. A positive procedure that always inferred a fractional packing from just the bounded pin, extension and position data with a linear price cutoff would fail on (27). At arbitrary polynomial cutoffs the analogous implication would already give a polynomial separator throughout the class.

## The remaining circuit question is one statistic on ordinary paths

All fixed $r$ give the **same polynomial regime** in this three-type class, allowing every fixed constant in the logarithmic surplus bound. In fact that regime is equivalent to the following task.

> On disjoint unions of ordinary paths of orders two, three and five on $n$ vertices, promise a common interval of at most $`C\log_2 N`$ in edge-count width. Produce the exact maximum matching size by positive binary gates, with both signs of its bits. Require one polynomial size bound for every such interval at each fixed $C$. The interval is known to the circuit.

The comparison here is structural and nonuniform. It does not invoke a general perfect matching computation.

* From ordinary paths to clique products as **inputs**, replacing vertices by cliques and edges by matchings uses wires and constants. Nonzero $u$ stays nonzero, and surplus gets multiplied by fixed $r$. Thus separators on products suffice for paths.
* Conversely, given products for $`r\ge3`$, mark the edges in triangles. Exactly the intra-fibre edges pass, and their total count is fixed at $`n(r-1)/2`$. Obtain both signs from this count and keep the input edges outside the marked set by positive gates. This gives $r$ copies of each underlying path.
* For $`r=2`$ mark instead all **diagonals** of four-cycles. For each unordered vertex pair OR over two distinct common neighbours the AND of the four required edges. The only four-cycles are the squares already identified. Their diagonals give the matching of opposite indices across each successive pair of fibres. This gives two disjoint copies of each path, also on the ambiguous square $`F_2`$. No orientation needs to be chosen on that square.

In both reverse constructions the multiplicity differences and $u$ for ordinary paths are the original ones multiplied by $r$. The edge difference in (23) stays unchanged, the order stays $n$, and noncontainment persists. The identity suffices for $`r=1`$.

For ordinary paths let $`H_X`$ count odd components, independently of the high-vertex notation in (1). The maximum matching size $`\nu(X)`$ and maximum number $`\lambda(X)`$ of vertex-disjoint three-vertex paths satisfy

```math
\nu(X)=(n-H_X)/2,\qquad \lambda(X)=H_X,\qquad
\nu(A)-\nu(B)=u,\qquad \lambda(A)-\lambda(B)=-2u . \qquad (28)
```

These follow component by component. In particular distinct values of $`\nu`$ imply **no containment in either direction**. Conversely equal values give $`u=0`$ and containment from the lighter orbit to the heavier one. Thus every orbit invariant obtainable in both signs by positive gates on this promise must be constant at each fixed value of $`\nu`$. The maximum matching size distinguishes all the remaining classes.

If both signs of the size are available, test equality to its value on the lower orbit. For the converse enumerate the polynomially many multiplicity triples meeting the promise. For a prescribed matching value OR over triples of that value the AND of their positive comparisons against every triple of a different value. A comparison with the heavier triple as the accepting one uses an edge-count threshold. In the other order apply the pair bound at this same interval width. Each actual triple passes its own row and a triple of different value defeats every row. The resulting exact value flags supply both bit signs by taking unions. Equivalently, it suffices to have all positive lower-threshold tests for **both** statistics in (28). Each statistic then supplies upper thresholds for the other.

The [general perfect matching lower bound of Cavalar et al., Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1) deals with arbitrary bipartite input graphs. Restricting components to these three lengths and imposing the short edge-count interval is a separate requirement. Perfect matching itself on this path promise just asks whether $`H_X=0`$, in which case every component is a two. The unproved price claim concerns the entire statistic around large mixed multiplicities.

## Checks

[Five.lean](Five.lean) verifies the count parametrization, equivalence (26), space for the matching offer, strict residual counts for forcing a new pin and the bounds used to enlarge the surplus. All five declarations pass at trust zero with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [five.py](five.py) tests 131,195 partitions of the long component for $`1\le r\le4`$, 18,987 residual counts against all subsets of the three vertex roles in Hall's inequalities, 2,301 enlargements and 24 product-to-path routings. It finds exactly 11,414 residual cases permitting the assignment. The game, circuit, graph and asymptotic proofs are by hand. The status of polynomial price on (27) remains open.
