# Actual changes of partner along a single history

**DUAL · obstruction to adaptive matching · author proof.** The [midpoint argument](midpoints.md) tests a single pair at the root. Here the obstruction follows the original payment at every step of a full history. A negative row can change its partners arbitrarily with both inputs and the price. The set of recipients **actually used** must still distinguish exponentially many siblings through their terminal tight sets. No bound is assumed on congestion, and the proof also works from the positive side to the negative side.

At balanced parameters, on one history, every row paying on a marked loser at any of $tm$ substeps has at least $p/2$ distinct recipients across the sibling tests there. Each has a sibling at Hamming distance greater than $p/16$ against which every recipient must change at one common column pair. The statement allows arbitrary choices of both lifts after ordinary padding. Its physical limitation is that one recipient can serve many source rows.

## All choices on one tree

Take the [sprint pair](../../../../SPRINT.md) of cost $a+b$ and apply [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md), of cost at most $a+2b$. Fix arbitrary real presentations of the resulting two bodies, of actual sizes $A,B$ with $`A+B\le n^4`$. This covers a hypothetical subcubic sequence, the indicated padding and any equally cheap replacements. The original target is the hull $`C_n`$ of the binary singles and unordered pair products. Work with $`p=t=m=\lfloor n/3\rfloor`$ for large $n$.

Use [the whole tree](partners.md#one-tree-including-every-change-of-optimizer), with all earlier exposures identical for the original and padded bodies. At an original parent for control $h$ the target is $C$, the original negative face is $`Q_0`$, and the padded negative and positive parents are

```math
                   P=C+2Q_0,\qquad H=2C+2Q_0=C+P .
```

By generic choice at the root and at the end of each original control step, the three parents have the same direction space. A word has selector $j$, previous controls prescribed by that selector, current control $`c=x_h`$, later controls free and payload $y$ free. For every mask $`\sigma`$ successively minimize

```math
                G_{\sigma,k}=(c-\sigma_j)(y_k-\sigma_j),
                  \qquad k=1,\ldots,m ,
```

then minimize the mismatch and refine generically as in the first note. Write $`C_{\sigma,k},P_{\sigma,k},H_{\sigma,k}`$ for the three faces through substep $k$ in this parent. On any completion the terminal faces have the same sum descriptions with the corresponding terminal target and original negative faces.

At each substep take actual cumulative prices on the **whole** original parent and any fixed optimal multipliers for each lift. We can use successively sufficiently small positive weights on the displayed gaps as in the first note. The negative and positive formulas apply at every translated column of the original parent, including off-winner tests. The price need only have the stated winners on the three parents. We will also use the following common winner. The target word $`c_0`$ with any fixed selector, $c=0$, payload all ones and any fixed later controls belongs to **every** $`C_{\sigma,k}`$.

### Payers at the marked losses

On a completed history take any $`q_*`$ in the terminal face of the original negative body, and any word image $`v_-`$ at label $j$ with $`c=1-\sigma_j`$, $`y_l=\sigma_j`$ for $`l\lt k`$ and $`y_k=c`$. Take a terminal target word $`v_+`$. The negative and positive marks may be taken at

```math
                v_-+2q_*,\qquad v_-+v_++2q_* ,                       \qquad (1)
```

respectively. Both are in the immediate preceding faces, and both lose at this substep. The positive mark is also the loser translated by a terminal padded negative optimizer. All choices of lifts over the marks are permitted. At each mark some term of the corresponding nonnegative slack formula pays a strictly positive amount. Such a row is tight throughout the lifted child but was strict on the preceding face. On each physical side these groups of new paying rows are disjoint over the $tm$ substeps of a single history.

In place of the cumulative reading one can also use any separating positive facet of the original parent as in [the facet test](profiles.md#reverse-transfers-on-the-original-parent), containing $`H_{\sigma,k}`$ and excluding a positive mark. Its gap on the target has form (2) in [the boundary calculation](partners.md#the-model-and-the-boundary-prices). The intercepts are determined by the surviving mismatches, leaving a linear combination of $`G_{\sigma,1},\ldots,G_{\sigma,k}`$ with the last coefficient positive. Hence it excludes the marks at all labels on both sides. It exposes faces containing the cumulative faces on both sides, which suffices below.

## Why a sibling terminal suffices

Fix different masks $`\sigma,\tau`$ at the current step and **any** completion through $`\tau`$. Denote its terminal faces by $`C_\tau^*,P_\tau^*,H_\tau^*`$. The padded negative faces $`P_{\sigma,k}`$ and $`P_\tau^*`$ are contained together in no proper face of $P$. In fact, any common supporting price on $P$ is supporting on $C$ at both $`C_{\sigma,k}`$ and $`C_\tau^*`$ by the sum descriptions. Its target gap vanishes on every match for $`\sigma`$ and on every mismatch with $`y_1=\cdots=y_k=\sigma_j`$. By the same boundary calculation the gap on the target is

```math
                      (c-\sigma_j)\sum_{l=1}^k b_l(y_l-\sigma_j).
                                                                         \qquad (2)
```

At a selector where $`\tau_j\ne\sigma_j`$, the terminal target still has the entire payload cube and $`c=\tau_j`$. This kills every $`b_l`$. The price is constant on $C$ and therefore on $P$ by direction containment. This proves the assertion, even for terminal faces reached after different later choices of optimizers.

Take $`q_1`$ relatively interior in $`P_{\sigma,k}`$ and $`q_2`$ relatively interior in $`P_\tau^*`$. Their midpoint $q$ is relatively interior in $P$ by the preceding assertion. Choose a word $`c_{\sigma\tau}`$ in $`C_{\sigma,k}\cap C_\tau^*`$. Use the prescribed terminal controls at any label and set the first $k$ payload bits to $`\sigma_j`$. This wins on the first face whether or not the masks agree there. Then $`q+c_{\sigma\tau}`$ is relatively interior in $H$ since the two parents have the same direction space.

Choose either side as source. On that side take a lift of the indicated interior point strict on every row that is strict somewhere on its parent. Such a lift exists by mixing a positive fraction of a parent point with all these slacks strict into a preimage of a small extension of the segment. For the destination use the mean of any lifts over $`q_1,q_2`$ if negative, or over $`q_1+c_{\sigma\tau},q_2+c_{\sigma\tau}`$ if positive. These are two actual parent columns related by $`c_{\sigma\tau}`$. Both prices have equal losses across the two physical lists at this pair of columns. Every other price identity remains exact.

The test may instead start with any fixed lifts at the negative vertices and their translates by the respective common words as in [the midpoint argument](midpoints.md#a-midpoint-with-two-representations). An all-vertex source mixture then suffices for source rows live on those columns. To cover all mark payers, including rows that happen to vanish on the prescribed vertex preimages, use the strict interior source columns just described. For a finite tree all the extra columns can be fixed before choosing the multipliers. Vary the two outer weights in $(0,1)$ if necessary to avoid coincidences between these extra outputs, as in the midpoint argument.

## An antichain of terminal tight sets

For every such test allow any fractional allocation of each positive source contribution to the physical destination rows. Require each paying source to send some positive amount and use only recipients with a positive destination contribution at that price. In particular this applies to exact transfers with the two prescribed marginals. The choices may differ arbitrarily between the two prices and between different inputs. A recipient need not itself be newly lost.

Fix the original parent, $k$, label $j$, direction of transfer and physical source position $i$. Let $S$ be the masks for which $i$ pays at the corresponding mark (1) on some completion. One may use the chosen list of marked probes, or include all possible marked preimages with the chosen multipliers. For nonempty $S$ select one witnessing completion per member of $S$. Let $`D_\sigma`$ be the physical destination indices tight throughout the lifted **terminal** face of the witness for $`\sigma`$.

Let $`L_i`$ collect the recipients actually used by $i$ on these sibling tests, including all ordered pairs of distinct masks from $S$. For $`\sigma\ne\tau`$ in $S$ use the test with $`q_1`$ in the current $`\sigma`$ face and $`q_2`$ in the selected terminal $`\tau`$ face. Our source pays at both prices. At the $`\sigma`$ price a receiving destination row must be tight throughout the lifted $`\sigma`$ child, by its positive multiplier. Its slack at the first point of the destination mixture is zero. Since it receives a positive payment at the mixture, it is strict at the second point. This point belongs to the terminal $`\tau`$ preimage on the indicated side, since the common target word was chosen in the terminal face. Thus

```math
                   L_i\cap(D_\sigma\setminus D_\tau)\ne\varnothing .
                                                                         \qquad (3)
```

At the $`\tau`$ price every paying destination row is tight throughout its own child. Its contribution at the mixture can only come from the first term, so no recipient of $i$ at the first price can still receive from $i$ at the second. In particular no bank confined to the $`\tau`$ terminal zeros can pay $i$ at the $`\sigma`$ price on this test, however it reallocates within that bank.

Equation (3) holds in both orders. Hence $`\{L_i\cap D_\sigma:\sigma\in S\}`$ is an antichain, with distinct members. In particular

```math
                            |L_i|\ge\log_2|S| .                          \qquad (4)
```

The terminal zeros and the recipient list are evaluated on the **same** physical lift. Even if every allocation is chosen separately after every other observation, the union of the choices used must satisfy (4). There is no assumption that a row retains a fraction at two prices.

## One history with large changes at every payment

Fix the full price and multiplier data before following a path. At an original parent, for each $k,j$ and each physical source index on either side, exclude all masks in its set $S$ if $`|S|\lt 2^{p/2}`$. This uses at most

```math
                         mp(A+B)2^{p/2}
```

masks out of $`2^p`$, even though membership allowed arbitrary completions. There is a remaining mask for every large $n$ at every parent. Select such a mask at each step. On this history every row paying at a mark in either direction, at every $k,j$, has $`|S|\ge 2^{p/2}`$. The Hamming ball of radius $p/16$ contains fewer than $`2^{p/2}`$ masks by [the binomial estimate](partners.md#a-bank-limits-the-masks), so one of its siblings with the same payment role differs at more than $p/16$ labels. In fact the bound on the excluded fraction permits this conclusion simultaneously with the exclusions in the earlier certificate and reverse transfer tests, by adding their failure probabilities.

Fix one direction of transfer. At each substep choose just one payer at the first label. These $tm$ physical sources are distinct by first loss, and (4) requires $p/2$ recipients for each. If $L(i)$ denotes the full set of recipients actually used by source $i$ across the tests, we have

```math
                          \sum_i |L(i)|\ge ptm/2.                       \qquad (5)
```

The left side counts distinct ordered pairs of source and destination indices. Each chosen source is on one path. The recipients include alternatives in its sibling tests. Formula (3) explains why simply placing all of them among the negative losses of the chosen path would fail. One physical destination may serve many different sources and multiple substeps. Thus (5) does not bound the sum of physical inequalities by that order.

**Scope of the obstruction.** Each destination supplying a positive amount at the current price is genuinely tight by that step. It might first have become tight earlier in the same mask. If payments are required from the new positions alone, (3) is a necessary condition on those positions at the $`\sigma`$ price against every other terminal. Whenever the whole new set is tight on the $`\tau`$ terminal, that proposed payment is impossible on the displayed test. There is no general proof that the new positions can fund every departure. There is also no proof that arbitrary changes of recipient across prices pay a bounded amount per destination. These are the remaining gaps to a physical charge. The [unrestricted lower bound](../../../../SPRINT.md) is unchanged.

## Checks and provenance

[Siblings.lean](Siblings.lean) checks the isolated slope test in (2), the existence of a receiving index outside the other terminal zeros, the injection into subsets in (4) and the use of distinct source indices in (5). Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The rest is a hand proof, including the physical realization of both mixtures and the tree quantifiers. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-partners
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Siblings.lean")
node graph/github_math.cjs "$d/siblings.md"
```

The geometric inputs are [the certificate test](partners.md) at `685f7000f5c69513b38eae2ef209f0b33ed728cd` and [the two-price test](midpoints.md) at `5a8294a4310366f74885b3b86eb1f2d6d132784d`. The latter can use one single target word $`c_0`$ at the root. Here a pair-dependent word also belongs to the chosen sibling terminal, so the resulting separation is against the terminal tight sets. The source checks in the earlier notes cover the marginal identities and comparisons of stochastic maps. The new step uses only the elementary injection into subsets. Priority remains open.
