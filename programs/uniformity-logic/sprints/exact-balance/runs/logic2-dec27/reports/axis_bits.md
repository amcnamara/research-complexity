# Recovering the joint row order from first-column comparisons

Supervisor · 28 December 2026 · [Realization](../../../../../OBLIGATIONS.md) · candidate, pending independent review

The [review of the row preorder](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md#controls-comparison-and-limits) raises an adverse case. If a vertical edge skips an observed class, subtracting the two prefix masses at that class can fail. One can recover the missing test even when **no comparisons at all are supplied between two roots outside the first column**.

## A smaller observation

Use the [exact test and physical scans](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test) at $`s=2j+4+(j+2)^d`$, $`n=2cs^2`$, $`j\ge1`$. Keep all named induced balls, their simultaneous extension test, the sole isolate, prescribed winners and the one integral inventory in conditional expectation. Only the comparison information changes. Write $X$ for first column, $Y$ for first row, and $h,v$ for the horizontal and vertical moves on checked cell roots.

1. Give a strict linear order only on the queried $X$ roots. Any queried corner $XY$ is least. A queried edge $`x\to vx`$ there must increase strictly if its target lacks $Y$. Allow gaps and arbitrary wrap sources.
2. For each queried $X$ root $x$ and every queried checked root $a$, give **one bit** $I(x,a)$. On $X$ it is $`{\bf1}_{x\le a}`$. For each observed horizontal step require $`I(x,ha)=I(x,a)`$, including across the cut. There is no monotonicity requirement on a column of these bits off $X$ and no vertical comparison test there.
3. Restrict the answers jointly, including the bits. Keep the inventory equations under all the same affordable conditionings, now on these observations.

**Claim.** At level $`k=\min(n,C(j+1))`$ for an effective constant $C$, feasibility for some inventory is equivalent to existence of a balanced graph at this size. In the forward direction one can reconstruct the stronger joint laws at a level $t$ from $`3t+O(\log(n+1))`$ names whenever this budget fits. This reconstruction preserves the input inventory equations. Existence of a graph attaining that inventory remains open.

## First exclude a skip on the column

Use the [two transports](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#the-two-transports). Their premises precede comparison of the rows. In particular every affordable conditioning gives one corner in expected mass, the moves have tested inverses, $X$ is invariant under $v$, and $h$ commutes with $v$. This uses the one-isolate counts, prescribed winners and checks at the first eligible tails. Brackets sum over possible names with the indicated predicate in the conditional law. A joint term uses the union of its queries. Include the diagonal and names already exposed.

For any retained root $a$ and first-column step define

```math
 D(x,a)=Y(vx)+I(x,a)-I(vx,a).
 \qquad (1)
```

For the moment let $a$ also be on $X$. On a nonwrap edge this is the bit for $`x\le a\lt vx`$. On a wrap it is the bit for $`x\le a`$, since the target is least. In particular $`D(a,a)=1`$ on every extension reading its successor. For **every** retained $a$, even off $X$, transport on the column gives

```math
 [X(x)D(x,a)]_{x}=[X(x)Y(x)]_{x}=1 .
 \qquad (2)
```

The two sums involving $I$ cancel by expanding the pair of step endpoints and reversing the move. For $a$ on $X$ the diagonal already spends the unit. Condition on a proposed second drop, retaining both its step and $a$. Nonnegativity for every candidate on the column makes this impossible. Thus no observed column root can intervene in a nonwrap step or lie above a wrap source. This argument works after extra comparisons have refined the conditional probabilities. It never assumes that a prefix mass is an integer.

## Pass to arbitrary roots

Use the [horizontal propagation lemma](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/strip.md#a-horizontal-propagation-rule) with fixed parameters. Any bounded observation of a violation at $a$ that is invariant under $`a\mapsto ha`$ and impossible on $X$ is impossible everywhere. Here is why the added comparison bits allow this use. Retain the column parameters and their steps. A positive violating set avoiding $X$ would be horizontally invariant. Commuting diamonds preserve invariance on vertical translates. The horizontal sign difference then excludes sign zero there, so one of the two vertical directions has a cut-free strip of length $`L=2\lceil\log_2(6s^2+1)\rceil`$. Fix this direction and the multiplier word. Horizontal invariance persists since each strip avoids $X$. The two coprime multiplier products give successive cyclic intervals of lengths one through six modulo a number greater than $`6s^2`$. Transport gives constant conditional coverage of the residues. Retaining one particular interval makes its start have coverage at least one, impossible since total coverage is at most $`6s^2`$. All these cancellations apply after the extra bit observations, since the full observations restrict together.

Apply this rule to each failure below. A column parameter or its indicated successor is fixed in the test and the moving argument is $a$.

| Required assertion | Reason on the column and reason for propagation |
|---|---|
| $`D(x,a)\in\{0,1\}`$ | The edge calculation above applies on $X$. Each bit in (1) is constant on horizontal steps. |
| Two distinct column names cannot both have drop one at $a$ | On $X$ only the diagonal drops. The two drop tests are horizontally invariant. |
| If $`D(x,a)=1`$, then $`Y(a)=Y(x)`$ and $`I(z,a)=I(z,x)`$ for every retained column root $z$ | On $X$ the dropping name is $a$ itself. The first-row flag and the bits are horizontally invariant. |
| If $`D(x,a)=1`$, then $`D(vx,va)=1`$ | The diagonal maps to the diagonal. Test also $`v^2x`$. Commutation gives $`vha=hva`$, so both sides are invariant. |

For example the last test needs only the two moving roots $`a,va`$ and a fixed column triple before the local checks. A negative value in (1) away from $X$ would invalidate a direct probability interpretation. The first propagation is essential here.

## Lift the laws before forgetting witnesses

For each queried checked root $a$ include a representative $x$ by summing over column names with the factor $D(x,a)$. Read $x,vx$ explicitly. For several roots sum over the entire tuple of representatives, allowing coincidences, multiplying their indicators on the **joint** observation. Give the roots the induced order of these representatives, tying equal representatives. Retain the balls and forget the auxiliary readings.

This is a probability law. With the other requests and all their readings retained, summing over any one representative gives exactly one by (2) and the propagated bit property. In particular the zero-cost choice of a previously seen name has its usual term. For deletion of a queried root, first marginalize the output comparisons involving that root. Sum out its representative with all other auxiliary readings still fixed. Restriction of the original law then removes the extra fields and the deleted query, except for names still needed by the other requests. If the deleted query was not a checked root there is no extra factor. This proves consistency without choosing one representative jointly for the entire universe.

The inventory equation also survives. Fix an output observation of at most $`t-1`$ names. To test the type at one further name, first sum out any representative for that additional query, leaving its unannotated type. The old inventory equation holds under each retained auxiliary transcript for the original names. Average with the same nonnegative weights. This includes the terms at already queried names.

Horizontal neighbours now tie by equality of the bits and uniqueness. A vertical step has the successor representative by the final propagation test. At a nonwrap the successor is strictly later with no intervening observed representative, and at a wrap the source is maximal. Tied sources therefore have tied targets and distinct ordered nonwrapping sources have strictly ordered targets. Inverse tests follow by injectivity on the column and the same adjacent-class description. The first-row test follows from the corner and the third propagation. Hence this is the full reviewed joint preorder. Conversely a genuine square supplies the order on $X$ and the bits comparing its rows, with its own inventory.

The lift retains at most $3t$ names. For testing a proposed violation, adjoin only the bounded parameters in its row of the table and their neighbours. The strip lemma uses at most $`100(b+L+1)`$ spare names for a moving test of $b$ requests. Here the actual movement reads at most two roots. Local checks on a diamond, predecessor or tail can be supplied one at a time. For instance $`3t+10^4(c+R+W+5)(L+1)`$ suffices, with $R,W$ the parent's fixed ball radius and walk bound. Taking $t$ at the reviewed level costs $`O(j+1)`$ since $`L=O_d(\log(j+2)+\log(c+1))`$. If the budget reaches $n$, a full atom already realizes the prescribed winners on one graph. This proves the claim using the [reviewed implication](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md).

## Scope and checks

The new test discards comparisons entirely on tuples missing $X$. It still orders every observed first-column root. It differs from the equality-only test on all roots. The explicit raw comparison data can have quadratic bit length in the tuple size, so this argument alone gives no faster decision algorithm. The arithmetic stuck frames remain easy to recognize even though an unannotated observation model accepts their sizes. No lower bound on arbitrary size algorithms follows. The single centered quadratic without inventory has separate premises and is outside this claim.

[AxisBits.lean](AxisBits.lean) checks the finite edge indicator, conditional mass cancellation, skipped-anchor contradiction and exchange of finite sums in deletion under the stated algebraic hypotheses. These four declarations passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The lift, geometry, propagation hypotheses and budget are hand arguments. [axis_bits.py](axis_bits.py) checked 47,450 moves, including 12,650 skipped anchors and 2,300 early wraps, 46,233 permutations and 510 bit strings. For weighted mixtures of small ordered arrays it checked 263 deletions on 34,012 observations with 399 projections admitting several ordered outcomes. Those controls use genuine finite arrays. They cannot verify the passage from arbitrary consistent laws.

```sh
python3 -B programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/axis_bits.py
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j2 --trust=0 -DwarningAsError=true programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/AxisBits.lean
```
