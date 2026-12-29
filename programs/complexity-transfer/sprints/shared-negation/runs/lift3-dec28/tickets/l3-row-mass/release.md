# Extending the reviewed pair inside the residual

**PREFIX · circuit · candidate.** Use the [fixed comparison and gate conventions](components.md), including all split links and requests, first-core singleton charge and both full closures. Fix the [one all-owner permission placement](residual.md) and the [probe and pin positions](scores.md) at `d5f5e1e6489c754d9357d889f2a9b0cc9460627e` and `80833a836e3333d0efad059bbed1a3e5bbb18721`. In particular there is **one** unit supplied through a long stem. It stays at the same anchor for every layout. Use the original zero orientation of this template.

We give stronger regional bounds on the original raw inputs. One circuit returns the reviewed $`F_-,F_+`$ and new $`J_-,J_+`$ with

```math
 J_-\ge F_-,\qquad J_+\le F_+,\qquad J_-|_V=0,\qquad J_+|_U=1.
```

The new pair agrees on the generated promised sides below which include **all** the indicated packings, and decide their upward positive and downward negative closures as well. Each exact image point is in the old residual $Z$. This simultaneous extension needs $`O(P^{7/2})`$ gates and $`\ell-L+O(1)`$ NOTs on all sufficiently large orders. The shared rank is the ordinary raw weight divided into intervals of width $`\Theta(\ell)`$. The three lower premises give the matching lower comparison at $`P^8`$ already for one product. This is a restricted upper result. There remains a decision on the new disagreement set.

## A monotone test for a link

Read the one optional nonzero tuple-coefficient port of each guest tuple vertex as a permission. For a socket $u$ an assignment is a binary coefficient per incident-label tuple, supported on its permissions. Independently at **every** socket require coefficient total one over the binary field. Across a logical edge require that the two marginal vectors coincide, with one cell per symbol. These are the usual affine equations of the [full-alphabet installation](../l3-product/product.md#the-map-and-constants). The one supplied unit implies these totals in any full coherent solution by connectivity. For a local test impose all the totals explicitly.

A socket of a skeleton link has just two cycle coordinates in addition to the link. Call its end free if its allowed coefficient **changes** can realize every even marginal on the link, with zero change on both cycle coordinates and zero change in total. This uses the linear space of all supported coefficient vectors, independent of the current solution. It is monotone in permissions and costs constant size by a positive truth table since $q$ is fixed.

In particular if for **one** cycle-label pair every link symbol is permitted, the end is free. Given an even vector, put its entries on just those tuples. They sum to zero at each cycle coordinate and realize exactly the requested change on the link. This test uses no supplied opposite literals.

Release a skeleton edge if either end is free. Let $`\mathcal H`$ consist of the remaining edges on all owners. Define $D$ to mean that every component of $`\mathcal H`$ fits in a catalogue set. Use the owner catalogue of [the net calculation](components.md#which-data-stay-large) for any fixed size constant $C$ large enough for the hard trials. Include all singletons. This predicate is **positive**. In formal variables indicating remaining edges, failure is a monotone transitive closure followed by testing whether some vertex reaches outside every containing set. Dualize that Boolean circuit, interchanging AND and OR and the constants, feeding it the actual release bits. Thus $D$ costs $`O(P^3)`$ binary gates and zero NOTs.

Let $J$ mean that every catalogue set passes the local affine test with all its socket totals, all its cycle equalities and all link equalities internal to the set. At an external link leave the marginal unconstrained. Each test is monotone. Full feasibility implies $J$. Conversely,

```math
 D\land J\quad\Longrightarrow\quad\text{full permission feasibility}.     \qquad (10)
```

Indeed for each component take a solution on one containing set and restrict it to the component. This satisfies all its internal edges. At every crossing edge both marginal vectors have odd sum. Their difference is even, so change one free end to match the opposite marginal. These changes do not disturb cycle equalities or totals, and distinct links use distinct sockets. No consistency between solutions on overlapping catalogue sets was assumed. This is the role of the extra test $D$.

## Two physical bounds

Fix the guest unit, matching, tree and optional probe branches as above. Define a positive test $B$ requiring all raw ports used as constant ones in the guest installation, including all zero coefficient options, and the stars of one **fixed** compatible exterior assignment. Its core uses one on the source, stem and distribution branches, zero around the repaired probe cycles, and zero in the giant and padding. Include the repair port at every probe. Guest tuple permissions are never required by $B$. This exterior assignment extends **every** feasible permission solution, since the matching and all unused incidences of the guest are fixed. Thus $`B\land D\land J`$ implies a physical coherent row even in the presence of arbitrary additional ports.

Use also an upper mask $X$ on the guest, stem, attached tree and probes. Give all the optional guest permissions and all repairs their high values. Keep exactly the allowed template stars in these places, and ignore every other vertex by giving it the full list. In particular $X$ includes all pin and padding choices. Let $E$ be the OR of raw ports **outside** $X$, and let $H$ require each repair port. Any coherent row below $X$ uses each repair, by equality around the probe cycle with incoming signal one. It forces the unit on the guest and yields coefficients satisfying $J$. Hence on the full positive closure $`E\lor(H\land J)`$ holds.

Set

```math
 J_-=F_-\lor(B\land D\land J),\qquad
 J_+=F_+\land(E\lor(H\land J)).                              \qquad (11)
```

The one-sided guarantees now hold everywhere required. Every local equation test has a signed circuit of size $`O((1+\ell)^3)`$ by elimination on $`O(\ell)`$ cells and equations, since the arities are fixed family constants. Use the [reviewed cleared-set and outside-count calculation](../l3-projected-budget/budget.md#physical-circuit-cost) with support constant enlarged for the catalogue. All predicates of $J$ and the original pair together still number at most $`O(P^{3/2})`$. For $`w=\lfloor c\ell\rfloor`$ with sufficiently small fixed $`c\gt0`$, use exactly one selector of $`\lfloor |x|/w\rfloor`$ on **raw** ports. The only actual NOTs are its $`\lceil\log_2(1+\lfloor P/w\rfloor)\rceil`$ levels. Reprice every local cut and outside table as there, for $`O(P^2)`$ gates per predicate. Tests $B,D,E,H$ and the final gates fit in the same $`O(P^{7/2})`$ total, eventually below the literal cap. The original pair's Boolean outputs are preserved when shrinking the interval constant.

## All packings and the row law

Take any disjoint expanding owner sets of sizes at most $`C\ell`$, anywhere on the skeleton, in any order. Use a total permission task on each induced socket graph. For every link leaving a piece, choose a nonempty subset of its symbols at that end. Copy the bit for each retained tuple to **every** extension by a symbol in this subset, and disable other extensions. Require the full alphabet at at least one end of each link joining different pieces. On untested owners leave all permissions high, so any end there supplies the full alphabet. No edge of the physical host changes. The [odd marginal substitution](../l3-product/pins.md) permits pinned extensions. Here repetition over the whole alphabet supplies flexibility at the opposite end.

In every positive completion each trial has a feasible coefficient vector. At a cut socket extend it using any one symbol of the allowed subset and set all other coefficients there to zero. Use an arbitrary coherent row off the pieces. Every released cut edge can now be reconciled by the even change above, since the full-alphabet end has at least one enabled cycle pair. Conversely a full solution restricts to feasible coefficients in each trial by summing over the deleted coordinates. Failure in a trial therefore gives an affine contradiction and membership in $V$ at the fixed charge. A failed probe gives its own affine contradiction. Pins and padding do not affect either argument. The [broken stem witnesses](residual.md#a-fixed-physical-substitution) show every completion is in $Z$.

* On success, $B$ holds. All cuts are released and every untested owner is isolated in $`\mathcal H`$. Each component fits, so $D$ holds, and $J$ follows by feasibility. Thus $`J_-=1`$.
* On failure, $E=0$. Either $H=0$, or a catalogue set containing the failed piece fails the permission test, by summing away the external coordinates of any supposed local solution. Hence $`J_+=0`$. This second assertion also works when both ends are pinned to the **same** symbol, even if neither end is free. The success proof using $D$ need not extend to two such pins.

Both outputs are increasing functions, regardless of internal gate signs. Therefore (11) decides both generated closures on the stated products. It can include all subsets of the available probes and pins, using constants for the others. In fact it suffices for success to have the fixed exterior witness, $D$ and full permission feasibility. Nothing in the circuit identifies the chosen packing.

With $`M=\lfloor c_0P/\ell\rfloor`$ hard trials at size $`\lceil C_0\ell\rceil`$ as in [the residual law](residual.md#one-row-law-against-any-separator), the actual physical product has independent total hard factors. Fix probes repaired and pins high to apply the backward guard and obtain $`2^k\ge M+1`$ for any decision on its promises at $`P^8`$. At a boundary use a symbol in the nonempty intersection of the two allowed sets. Keep the same law on the internal labels and uniform untouched edges, with exactly the same density bound $`2^{d_*}`$. A clipped logical column supported within a trial acts on every repeated tuple by the same table entry, taking zero tables on the deleted links. Thus all trial-vector conditioning prices and the exponential comparison survive. No additional conditioning is charged for the repetitions. When both ends repeat the full alphabet, one can also keep the crossing symbols uniform.

## Consequence for arbitrary producers under a saving hypothesis

Replace the fixed-count branch of [the routing proof](routing.md#physical-routing) by

```math
 b_1=E,\qquad b_2=(\neg b_1)\land B\land D .
```

Here $B$ implies $H$. On that branch $J$ is a correct decision by (10) and the upper mask. Elsewhere retain any source full separator of size $s$ and $k$ NOTs. Share the suffix as in (7), taking $`k_0=\ell-L+O(1)`$ for $J$. The price is $`s+O(P^{7/2}+k)`$ gates and $`\max(k,k_0)+2`$ NOTs. The same literal-cap and subsequence qualifications apply. On **every** positive of **every** product described above the local branch is taken, with no fixed count, number of pieces or layout required. Thus (8) bounds all prefix scores by $`O(2^j+P/\ell)`$ even if $`2^k=o(P)`$ for the hypothesized source. In this routing variant one can select $J$ by permission weight alone. Then the pin-only positive edits have exactly equal NOT words. The variant in (11) instead uses raw weight in order to compute the reviewed pair simultaneously.

This is an obstruction even if the positive path and score are chosen together after reading the separator, on that entire family. It does not constrain all wire products. The first failed step toward a full upper bound is (10) without control of the unreleased components. The reserve can contain a single linear component with almost no freedom to change a marginal in isolation. The first failed step toward a full lower improvement is forcing an eligible product outside the routing guarantee with a concentrated sequence.
