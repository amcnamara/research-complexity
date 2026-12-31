# What survives on one pair through all the tests?

**SYNTH · [Slack](../../../../../../OBLIGATIONS.md) · candidate structural lower bound.** On any hypothetical cheap sequence, almost every selector history still needs large rank changes on the *same heavily used positive inequalities* that force exponentially large payments across changes of negative optimizer. The switches can be required to stay among those histories and to use negative positions outside any given small set. Their disjointness holds separately within each positive list. There is no bound on reuse of the same negative position across the comparisons. The [unrestricted cubic question](../../../../SPRINT.md) remains open.

## 1. Cost and quantifiers

Let $`C_n`$ be the convex hull of binary words displayed by singles and distinct unordered pair products in dimension $`D=n(n+1)/2`$. For any nonempty real polytope $Q$ put $`R=Q+C_n`$. Both lifts are fixed before the prices, count their physical inequalities $`a,b`$ once each, and allow sharing, arbitrary real data, free equations, affine outputs and unbounded fibers. Attack one sequence with $`a+b=o(D^{3/2})`$. Work first at $`p=t=m=\lfloor n/3\rfloor`$, $`P=ptm`$.

* Take the original bodies, or first take [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9`. On $`Q+R,2R`$ the total is at most $`a+2b`$. Permit both lifts to be replaced completely. Write $`a',b'`$ for the resulting counts. The tests use the **new** lists throughout. Subcubic replacement cost suffices for the necessity statements. A conclusion in units of original cost needs the conversion charged, for example $`a'+b'\le C(a+2b)`$ with absolute $C$.
* Expose one selector and zero spares. Choose the full [prefix tree](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`, interposing [DUAL's calibrated substeps](../sf-partners/partners.md) at `685f7000f5c69513b38eae2ef209f0b33ed728cd`. At each node the next mask prescribes the current control at every label. For each mask impose the payload tests successively, then the mismatch test and generic refinement. Every label retains all matching suffixes and all payloads. Use the same prices on both bodies and the target. The child positive face is the sum of the other two. Each choice through a mask is fixed before the later masks.
* Use **one** terminal negative vertex $`q_*`$ per history. Keep one lifted column at each tested negative point and one over its sum with each root word across all prices. Include nonwinning points. Any later probe at these outputs uses the same table. The positive and negative multipliers of each cumulative price are fixed on the entire root. A change of price can change both the optimizer and the multipliers. No loss at a nonwinner is set to zero.

The optional coded selection in section 4 precedes the selector root. All later tests then take place on the one projected pair with its own three bank sizes.

## 2. The simultaneous conclusion

Fix $`0\lt\delta\lt1`$. Write

```math
 L=1+\lceil\log_2(b't+1)\rceil,\qquad
 \theta=\frac{\delta P}{1024 b'},\qquad
 \varepsilon=(b'/P)^{1/3}.
```

Choose a reference negative point $`q_0`$ and its lifted columns. At any translation $q$ use $`\mathcal F(q)`$, the physical positive slack differences over all ordered pairs of payloads at each label and control. Before choosing a history, fix up to $`2^{(1-\delta)pt}`$ arbitrary reference matrices $B$ of this shape. These can include $`\mathcal F(q_0)`$. Erase any $`\lfloor\delta tm/1024\rfloor`$ positive positions, or fewer, even after inspecting all the tables.

For each price substep $`(h,k)`$ and label $j$, every earlier-matching control $x$ opposite at $h$ has a losing payload $`y^-`$ and a zero companion $`y^+`$ differing at bit $k$. Normalize the cumulative loss there to one and zero. At $`q_*`$ every unit loss is a sum of actual nonnegative payments by rows first tight at that substep. Use $`P_i`$ from [orders (1)–(2)](orders.md) at `af75f881c5ebe3983782bccea817ebe97cb6e00b`, the sum over labels of the mean payment by positive row $i$ over the uniform opposite suffix. A positive payer occurs at only one substep of this history. Thus $`0\le P_i\le p`$ and $`\sum_i P_i=P`$. The charge $`C_i\le P_i`$ measures the individually clipped payload oscillation of the change from $`q_0`$ to $`q_*`$ on the same row, weighted by that substep's multiplier. It vanishes for a change independent of payload. At each price the multiplier-weighted mixed differences sum to zero across the entire positive list, by subtracting the two actual negative losses as in [orders (4)](orders.md#2-the-charge-and-the-bound).

**There is one family containing a $`1-o(1)`$ fraction of all histories** with retained physical positions $`A_\sigma`$ on each history $`\sigma`$ such that all the following hold.

1. Each retained position avoids the erasure, has $`P_i\ge\theta`$ and satisfies $`C_i\ge(1-\varepsilon)P_i`$. On every remaining history,

```math
 \begin{aligned}
 \sum_{i\in A_\sigma}P_i&\ge(1-\delta/128)P,\\[0pt]
 \mathrm{rank}\big((\mathcal F(q_*)-B)[A_\sigma,*]\big)
        &\gt \delta tm/(8L)\quad\text{for all the reference matrices}.       \qquad (1)
 \end{aligned}
```

2. For each positive row used anywhere in this family, keep **only** the remaining histories at which it is retained. In *every* order of that list its maximum disjoint switch total, defined below with threshold $`1/(2b')`$, exceeds $`\exp(\theta/64)`$.
3. For each such row and every set of at most $`\lfloor\theta/(128\ln2)\rfloor`$ negative positions, there is an order and a disjoint family on its list with switch total exceeding $`\tfrac12\exp(\theta/64)`$ that requires actual crossed negative payments **entirely outside** that set. The set, order and interval family may differ across positive rows. The retained histories and their row sets are common to all these tests.

In particular each remaining history has at least $`(1-\delta/128)tm`$ distinct such physical positions. The exponent diverges on a subcubic sequence. The powers of $p$ in this inference matter. A row bearing $p$ units still counts only once.

## 3. Proof that the switches stay within the family

The late selection argument in [activation, sections 2–3](activation.md#2-why-the-row-groups-may-be-chosen-late) at `92decfb437baf42b9e18b9581232f6589c0b9b31` is needed here. It builds on [the portfolio inequality](portfolio.md) at `aff4fa8556139a68f1046e1dc7d5dd6f8b253cc1` and [PARTITION's moving bases](../sf-residual/reference.md) at `647679395e3a06f53597b9b57ec2cfb7db8360ec`. Outside a $`2^{-\delta pt/2}`$ fraction of histories, **any** retained subgroups losing at most $`\delta P/64`$ of actual payment still satisfy the rank part of (1). Indeed their total opposite rank deficiency is at most twice that lost payment. One chooses the least deficient control suffix per label and time and uses the successive positive diagonal payments and earlier zeros on its later pairs. The proof with the basis disclosure in the prior permits the groups to be chosen after seeing all the history.

Also remove the $`o(1)`$ fraction where the original exclusions of [activation (1)](activation.md#1-statement) cost over $`\delta P/1024`$ in payment. That estimate follows from their mean cost $`97\varepsilon^2 P`$. Keep only the other positions in each remaining history, removing the erased rows and all uses below $`\theta`$. Those two extra exclusions each cost at most $`\delta P/1024`$ on **each** history. A retained use has $`P_i\ge\theta`$.

### A bound for deleting one positive row

Use [SHARE's full tree argument (25)–(30)](../sf-load/histories.md) at `0859b73470ad466b65864eccfc9f7b44357b1619` with the same substeps, winners, column choices, suffixes and coefficients. On any current sublist of the uses of row $i$ take an arbitrary order. Write $`M(u)`$ for the pairs $`(j,x)`$ matching through the paying control step of entry $u$. At entry $v$ let $`p_v(j,x)`$ be the payment on the corresponding opposite control and chosen losing payload, set to zero outside these probes or below $`1/(2b')`$. For $`1\le u\lt v`$ use

```math
     w_i(u,v)=\max_{(j,x)\in M(u)}p_v(j,x),\qquad
     S_i=\max_{\text{disjoint }(u,v]}\sum w_i(u,v).                     \qquad (2)
```

Disjoint intervals may share an endpoint. A list with fewer than two entries has value zero. Define $`P'_i`$ from the thresholded payments at uses on this sublist, zero elsewhere. The threshold loses at most $`p/(2b')`$ per use since there is only one paying substep at that row.

The following consequence of SHARE is important for the order of quantifiers. Averages are over the **original uniform draw** of a full history, including ones already deleted. For any $`z\ge0`$,

```math
            \mathbb E(P'_i-z)_+\le160(1+S_i)e^{-z/32}.                \qquad (3)
```

Indeed (29) dominates the excess by the integral of $`(R_i(v)-z)_+`$ over a level interval of length at most $`1+S_i`$. Integrating (30) gives $`160e^{-z/32}`$ per level. The proof there needs only the ordered entries of this sublist. Its nested sets are fixed before the final uniform average. Histories outside the list contribute zero on the left. Filtering the list using the entire table of histories therefore does not invoke a tail estimate under a biased law. The levels are based on the [order estimate](orders.md#3-a-uniform-test-of-one-ordering), which controls all times at once.

If some order has $`S_i\le e^{\theta/64}`$, delete that physical row from all of its remaining uses. On these uses $`P_i\ge\theta`$ and $`p/(2b')\le\theta/4`$ for large sizes. Thus $`P_i\le4(P'_i-\theta/2)_+`$. Equation (3) bounds the mean payment lost in this deletion by

```math
             640(1+S_i)e^{-\theta/64}\le1280.                         \qquad (4)
```

Delete any history once its cumulative payment lost to these row deletions exceeds $`\delta P/256`$. Continue to exhaustion. The sets are finite. Each physical row is deleted at most once and only its charges at still present histories count. Thus at most $`1280\cdot256 b'/(\delta P)=o(1)`$ of the original histories are removed in this part. In each surviving history the sum of all losses is at most $`7\delta P/1024`$. This proves (1) and assertion 2, with the switch totals on **the final lists themselves**.

### Excluding a prescribed group of negative positions

Fix any remaining positive row $i$ and any allowed set $U$ of negative positions. Group its list by the zero pattern on $U$ of the actual negative slack vector at the entry's terminal point. Order inside each class by nonincreasing positive multiplier for $i$, and concatenate the classes. There are at most $`e^{\theta/128}`$ classes. In a disjoint maximizing family at most one interval straddles each class boundary. Since every amount is at most one, after dropping all intervals crossing a boundary the total still exceeds $`e^{\theta/64}-e^{\theta/128}\ge e^{\theta/64}/2`$ eventually.

For a positive interval inside one class, take a maximizing word $c$ in (2) with the end's losing payload. It matches at the start, so the target loss at the starting price vanishes regardless of that payload. With start and end translations $`q_u,q_v`$, actual positive slack $`s_i`$, negative slacks $`v_\ell`$ and the fixed multipliers of those prices, [SHARE (27)](../sf-load/histories.md#2-the-disjoint-changes-and-their-two-endpoints) gives

```math
 \begin{aligned}
 0\lt w_i(u,v)
 &=\lambda_{vi}s_i(q_v;c)
 \le\lambda_{ui}s_i(q_v;c)
 \le d_u(q_v)
 =\sum_{\ell\notin U}\mu_{u\ell}v_\ell(q_v).                          \qquad (5)
 \end{aligned}
```

The last equality follows because each positive starting coefficient has zero slack at $`q_u`$. Inside $U$ it still has zero slack at $`q_v`$. Every contributing negative position outside the set has changed from zero to positive. This proves assertion 3. More generally the same proof excludes an arbitrary set with at most $`e^{\theta/128}`$ attained zero patterns on this list, irrespective of cardinality.

This argument never adds the rank from one price to the rank from another. The missing resource is control of **repeated payment by the same negative inequalities on different intervals and different positive lists**. The order in assertion 3 depends on $U$. It does not force a single interval's mass to have many distinct payers.

## 4. The padded pair in both directions

The [sibling test](../sf-partners/siblings.md) at `f09a96be57408651e2fdf153c6ea01f437e1aef2` can be imposed **within the same remaining histories**. This part uses the added structure of ordinary padding. Write

```math
           X=Q+R=C_n+2Q,\qquad Y=2R=C_n+X .
```

Fix arbitrary lifts of $`X,Y`$ with counts $`a',b'`$. For sections 2–3 on $Y$ the negative list is $X$. Apply those same estimates also on $X$ over $`2Q`$ with $`a'`$ replacing $`b'`$. If testing the physical negative switches for this latter application, include the original lift with output scaled by two. The entire three-list accounting is then $`a+a'+b'\le2a+2b`$ for the ordinary budget. After any other replacement charge its actual total. This use of the original negative list does not identify it with the replacement for $X$.

Use common prices on the target, $`Q,X,Y`$, choosing each refinement generically also for $Q$. Face sums commute with all these choices. A terminal vertex of $X$ can be written $`v_++2q_\star`$ with $`v_+`$ a terminal target word and $`q_\star`$ a terminal vertex of $Q$. Expose that vertex within the sum face. The two exposed components must be singletons. At a loss $`v_-`$ the corresponding columns of $X$ and $Y$ are therefore exactly the two DUAL marks

```math
                     v_-+2q_\star,\qquad v_-+v_++2q_\star .           \qquad (6)
```

Retain the same representatives at every occurrence and price. Use the actual $X$ multipliers in both roles. At the beginning of any mask, restricting the cumulative multiplier identities to that parent is valid because the earlier losses are constant there and the current winners lie in the parent.

Here is the joint selection. Start with the intersection of the two good history sets of section 3, and make the indicated exclusions on the respective positive lists. Apply the row and history deletions on either list as required, using its own thresholds. A removed history leaves both lists. Additionally at each prefix before $h$, for each side, substep $k$, label $j$ and source position $i$, look at the distinct next masks under which some remaining history uses the retained $i$ to pay positively at that marked label and substep. If the number is positive but below $`2^{p/2}`$, remove all histories witnessing these uses. Recheck all conditions until none applies.

Each such tuple is cleared at most once, since uses can only disappear. Relative to the original uniform draw, the extra probability lost is at most

```math
                   tmp(a'+b')\,2^{-p/2}=o(1).                          \qquad (7)
```

Indeed for a fixed prefix the removed uses for one tuple lie under fewer than $`2^{p/2}`$ of its $`2^p`$ next masks, and the original prefix probabilities sum to one at each step. The two applications of (4) still charge at most $`1280(a'+b')`$ in mean, since they include only surviving uses at deletion. Thus every conclusion of section 2 survives on both lists simultaneously, with the appropriate costs.

For each remaining marked use the DUAL argument now has at least $`2^{p/2}`$ distinct masks even using only surviving completions. For clarity, its additional columns are **actual** off-winner columns. For an ordered pair of such masks use an interior point of the first substep face of $X$ at the given $k$ and an interior point of the second terminal face of $X$, taking relative interiors. Their strict mixture is interior in the current $X$ parent by [DUAL's common face argument](../sf-partners/siblings.md#why-a-sibling-terminal-suffices). A target word common to the first substep and second terminal face gives the paired point on $Y$. On the source side take a preimage strict wherever possible in the parent. On the receiving side use the corresponding mixture of lifted points. These finite tests may be included for all ordered pairs and completions in advance. Choosing the mixing weight in the open interval avoids collisions with other prescribed probes, as at the cited pin. Keep all their columns fixed across prices.

At both prices the chosen target losses are zero. A transfer here means any nonnegative division matching the two marginal payments at that column pair. It can vary with both inputs and price. The source row pays at both prices. At the first price a recipient must vanish on the first terminal face yet be strict somewhere on the second, by testing the two terms in the receiving mixture. The reverse test gives the reverse separation. Therefore the terminal tight sets restricted to the actual recipients of $i$ distinguish all the masks, as in DUAL (3)–(4). Each retained payer needs at least $`p/2`$ distinct recipients over these sibling tests. Both directions use the same two physical lists.

A recipient in this conclusion need not itself be a retained payer at the losing marks. Also the intervals of (5) use particular translations while the sibling witnesses use mixtures. Identifying the two allocations, or summing the recipient counts as if the sets were disjoint, would break the composition.

## 5. How the adverse tests fit

**Changing the root.** The actual test in [calibrated sections 1–5](calibrated.md) at `74a5b3913114bea09d8010bd6587f53b22536986` charges at most $`a+2b+O(D\log D)`$ including ordinary padding and the two common additions. It refutes small *raw* crossed losses on the specified uncoded banks even after reselecting optimizers or replacing both lifts. The unit product for the marked matrices is a numerical identity. Extending it to arbitrary prices of a full lift would require new evidence. [SHARE](../sf-load/histories.md) also finds exponential switch demand for the relaxation using only such losses. The addition need not remain in a minimum over bodies.

The supervisor's [three one-hot code](../../reports/2026-12-31-103034-coded.md) at `30b7d940e4fe8671704bf25182d850ebc7869a84` removes the indicated directions but lacks full payloads. To retain every suffix use [GEOMETRY's digit selection](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/digits.md) at `0c5da0c71362eec19e213e61e3cb8b878e68005f`, as accepted in [hour four](../../reports/2026-12-31-103034-hour-04.md) at `5711ac2fc3e7fee6403c263d55c64d3ab7084135`. For $M$ prescribed lines with $`M\ge1`$ polynomial in $n$ spend $`l=\lceil\log_2(nM+1)\rceil`$ bits on one integer sum of the $`n-l`$ anchors with independent weights uniform on $`0,\ldots,M`$. Its squared discrepancy exposes the coded completion of **every** word. For a fixed direction with nonzero anchor projection, multiplying the equation by an anchor with a nonzero row in the displayed symmetric change matrix gives a nontrivial linear equation on the weights. Its probability is at most $`1/(M+1)`$. A union bound and a generic exposing price put all surviving changes of listed summands in the kernel of the projection. Segment directions and permutation atom differences of both adverse tests form such a list. Hence these additions project to points, with no conclusion of that kind for an arbitrary cheap body.

Choose the code after the two presentations, before the tree. The projected pair and all its columns are chosen anew. Projection and common face equations cost no additional inequalities. With $`N=\lfloor(n-l)/3\rfloor`$ replace $`p,t,m`$ by $N$ throughout. The difference $`\lfloor n/3\rfloor^3-N^3=O(n^2\log n)=O(b)`$ uses [the reviewed benchmark](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. This is still the **original size sequence**. No optimum at the smaller size is imported. The two-sided padded comparison can be performed after this selection since common exposure and projection preserve the sum identities. For a stronger test with linearly many spares [REPLACE](../sf-erasures/digits.md) at `c08a4cf3b6f54b7a77c40a897bdbccf108722638` charges rank of the projected change outside prescribed spaces. The changes in (1) at the actual reference have *zero* projected output difference, so that bound supplies no debit for them.

**Amounts on off-winner columns.** Section 4 of [activation](activation.md#4-observing-the-actual-off-winner-columns-on-both-lifts) shows how to take the [REPLACE generic reference points](../sf-erasures/payments.md) at `35df770979da42ef7da28e31433e280bace7e308` on these same terminals and still use vertices as destinations. For any fixed fit choices there, the additional off-winner conclusions and the retained family intersect on a $`1-o(1)`$ fraction of ordered reference and destination histories. Indeed the removed fraction proved above is uniform for each fixed reference. The off-winner exception bound is uniform over tested prices after fixing a fit for each. Average in the two orders. [REPLACE's endpoint variation](../sf-erasures/variation.md) at `b60b90c2fce6abd9d9d9af84553026efa1f1c6af` also applies at the separate boundary prices on this root. Its weighted variation can be arbitrarily large per row. Neither conclusion makes separate payment counts additive.

## 6. Receiver decisions and the stopping test

The receiving question was whether one of these substitutions forces $`ptm\le C(a+b)`$ on one pair. These are the recorded predictions and dispositions, with no inference of an independent verdict on the new arguments.

* **Supervisor and PARTITION.** The planned test was a single arbitrary rank defect at each translation with zero-preserving menus. [CHECK](../sf-check-04/review.md) at `7e63df615b89560225d4c06254c3960198178753` confirms [the inequality](../sf-residual/proof.md) at `f06d6b72acf956fde53a312a6ce743da235c142e` for the original unit-to-zero payload columns. A common terminal vertex and full parent coefficients are available. With $`r\le(1-\eta)tm`$ and $`\sum_i(d_i+\log_2 L_i)\le C(a+2b)`$ there, the original cost would be at least $`\eta ptm/(50C)`$. Using a different quotient per sibling need not change the parent identity. It supplies neither common menu zeros nor this rank cap. [The supervisor projection test](../../reports/2026-12-31-102015-focus.md) at `fe65dc266e37dc93a946cd27ab5c1c302ab43c6a` already allows different functions per label with the span cost. The present (1) tests full payload differences and near-total information in a *shared* reference. It does not contradict the larger rank threshold of the reviewed result.
* **RED and MATRIX.** The first adversary was a shared mask driving many rows. The [prescribed continuation test](../../reports/2026-12-31-094534-continuations.md) at `d453c4d1793ae0287f08516e3f8a0cf7b86f85cc` lacks unrestricted branching. [RED](../sf-mask-test/result.md) at `d1e7afc240221eb9d6e9792a8fb56ca1344c7cc1` and [MATRIX](../sf-annihilator/result.md) at `abb91b539cd01b6827b41c031edb535e89240746` rule out payment from signed comparisons and the indicated local marginal tests alone. The latter ordered records fail a tilted price on their same negative columns. None supplies a genuine cheap pair for every price. The full calibrated losses, simultaneous off-winner representatives and negative payments in (5) are essential here.
* **SHARE and DUAL.** The prediction was that the observation at both ends of a switch could distinguish a genuine charge from large padding. [SHARE's return](../sf-load/result.md) at `3feab98b623ae6bbb91f972e1b565d5c9725590e` applies the order tail and retains both ends. DUAL's earlier small-bank obstruction and subsequent sibling test allow arbitrary changes of partners. The composition in sections 2–4 places the rank, payments and transitions on a common remaining family. The first failed inference is a bound on total repeated use across the different positive lists. Even knowing that one negative position changes at many intervals gives only one physical position.

**Hour-six assessment.** I find none of the three requested outcomes.

1. The cubic mechanism still lacks a budget for repetition. A shared reference revealing essentially all $`pt`$ history bits can bypass the portfolio bound. Even the adaptive sibling separations do not limit how many positive rows reuse the same negative rows.
2. There is no stronger unrestricted rate here. A polynomial upper bound on the total assigned demand per negative position, for one choice of maximizing disjoint interval families in the decreasing multiplier orders, would already imply $`\Omega(n^3/\log n)`$ by SHARE (24) and Jensen at polynomial cost. That implication alone gives no such upper bound. The established $`\Omega(D\log D)`$ remains the benchmark.
3. The numerical and uncoded countertests do not eliminate every favorable redesign, choice of bodies or common coded face. [WALL's distinct order test](../sf-alternative/totals.md) at `ba0e6b36ca6f3e701db05666768dbdefcdccc9b3` blocks grouping by common totals, with no bound yet on how much information an actual changing list can carry. There is no decisive elimination paired with a replacement route to the theorem.

Absent separate qualifying evidence, I recommend the planned early wind-down. The condition for reopening this composition is an actual restriction on reuse across the surviving lists, for example a polynomial congestion bound with all lost interval mass charged. No new ticket is requested.

**Coverage.** The new selection and composition are hand proofs. [Switches.lean](Switches.lean) checks seven local inequalities at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. [Exact checks](switches.py) cover 368,640 chronological deletion orders, 37,915 class boundary cases and 5,979 threshold tests. [Calibrated](calibrated.md), [orders](orders.md), [portfolio](portfolio.md) and [activation](activation.md) record their own pins, replay instructions, formal limits and attribution. The direct dependencies of (3)–(7) are the cited SHARE and DUAL author arguments and those preceding local tests. No independent verdict on the new transfer or external priority claim. Structural lower bounds only.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-common
for f in calibrated orders portfolio activation switches
do
  python3 -B "$t/$f.py"
done
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" &&
  for f in Calibrated Orders Portfolio Activation Switches
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/$f.lean" || exit 1
  done)
node graph/github_math.cjs "$t"/*.md
```
