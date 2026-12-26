# The same old false law tests both layouts

**Claim.** The [obstruction (21)–(23)](copies.md#a-single-later-false-layer-rules-out-the-mean) has a distributional form. It applies also to the **original signed matching placement**, on the very same invariant family of simultaneous misses. Here we charge only a hit on a specified false distribution at one later weight. On the TABLE side a guess can force many groups low. To keep the false law independent of the guess, move a blocked flag to another erased slot in its array. Raising arbitrary unmarked negatives would invalidate the comparison.

Use [the two layouts](mark.md#orders-and-populations) and [the small graph and arrays](copies.md#a-small-variable-graph-and-many-copies-per-flag). Take $`\log=\log_2`$, $`u=\lfloor(\log v)^4\rfloor`$, $`m=\binom u2`$, $`h=\binom{\lceil u/2\rceil}2`$. Keep $`q_0,y,l_0,L_0`$ from (14)–(16) with this $u$. Thus $`L_0=\Theta(s/(\log v)^{18})`$. For TABLE let $`\alpha=2^{-G}`$, or more generally
```math
 \alpha s/(\log v)^{19}\longrightarrow\infty,\qquad
 \alpha(\log v)^4\longrightarrow0 .
 \qquad (39)
```
Write $`D_S=\lfloor r/12\rfloor`$, $`D_T=\lfloor\alpha r/100\rfloor`$. Both exceed $`m-h`$ eventually. All claims are uniform for any fixed polynomial bound on the price.

## Common graphs and the comparison

Use the positive size lower bound $`2^\Lambda`$ of [(20)](copies.md#a-single-later-false-layer-rules-out-the-mean), with $`\Lambda=\omega(\log v)`$. There is a false law $\zeta$ for HC at order $u$ such that for every positive test $B$ of size at most $`2^{\Lambda/8}`$,
```math
 \mathbb E_{\nu} B \le \mathbb E_\zeta B+2^{-\Lambda/8},
 \qquad \nu\text{ uniform on minimum true words}.
 \qquad (40)
```
This is [the minimax argument (5)](https://github.com/amcnamara/research-complexity/blob/886ba6aec69bb40fc4ec246c3587a7f00eb1b560/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-conditioned/spill.md#a-pair-fixed-before-the-list). Indeed a separating mixture of tests with a larger drop on every true-minimum and false pair would allow $`O((m+1)2^{\Lambda/4})`$ samples with strict count separation simultaneously. A single positive count threshold would give HC by positivity at cost below $`2^\Lambda`$. Symmetrizing the two laws over vertex permutations preserves the inequality for every test and makes the true law uniform by transitivity.

Draw a uniform base $`X\in W`$, independent uniform live slots in the arrays and a uniform old permutation, exactly as in [(17)](copies.md#getting-the-right-population). The map $`z\mapsto x(z)`$ is fixed before its input. At $`z\sim\nu`$ the image law is $\mu$. Take **one** dyadic bin $U$ of (17). Thus for any nonnegative test the mean on $\mu$ is at least its mean on uniform $U$ divided by $`4(r+1)`$.

For the false law use the very same distribution of maps, independently of $`z\sim\zeta`$. As in [the exterior comparison](copies.md#preserving-enough-blank-zeros), reserve $`\lfloor v/10\rfloor`$ missing links per exterior vertex to the padding. Choose them before setting $z$, with a uniform order on the union $R$ after relabelling. Write $`M=|R|\sim v^2/20`$. Starting at $`x(z)`$, add the first $`h+\Delta-|z|`$ of these links for each
```math
 m-h\le\Delta\le D_S,\qquad
 |x_\Delta(z)|=a+\Delta,\qquad
 {\rm HC}_v(x_\Delta(z))=0 .
 \qquad (41)
```
There are enough since $`h+D_S\lt M`$ eventually. All exterior degrees stay below $`k-1`$. The core is unchanged, and the graphs are nested. Neither the true family nor this old false chain depends on the entry, menu, displacement or erasure rate. Use the following two **different** physical laws.

* **SYNTH.** Write $`P_S`$ for mean [masked success (18)](https://github.com/amcnamara/research-complexity/blob/886ba6aec69bb40fc4ec246c3587a7f00eb1b560/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-conditioned/masks.md#what-is-tested) on $U$ and $`A^S_\Delta`$ for genuine acceptance on the [shifted reference](https://github.com/amcnamara/research-complexity/blob/886ba6aec69bb40fc4ec246c3587a7f00eb1b560/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-conditioned/spill.md#one-fixed-wiring-compared-with-several-final-histograms) at $`x_\Delta(z)`$, physical weight $`w_S+\Delta`$. Use the specified matching in both laws and zero for abort. No TABLE challenge is drawn.
* **TABLE.** Write $`P_T`$ for the mean [empty-challenge success (13)](copies.md) on $U$. Lift (41) to genuine inputs on the fixed outside, using one independent uniform order per data group and taking its first $`d+(x_\Delta(z))_i`$ highs in group $i$. Keep $`r-a`$ dummies high, all other dummies and the reserve low. The weight is $`w+\Delta`$. Write $`A^T_\Delta`$ for genuine acceptance. Let $`J_T`$ be the probability that one proof in the signed entry works on **all** these genuine inputs for $`m-h\le\Delta\le D_T`$. Only the entry gates are tested on the false law. No guesses or challenges occur in it.

For some $`\xi=O(r^{-2})`$, $`e_0=\exp(-\Omega(r^8))`$ and $`e_1=v^{-\omega(1)}`$, we get
```math
 \begin{aligned}
 (1-\xi)\left(\frac{P_S}{4(r+1)}-e_0\right)
 &\le (1+\xi)A^S_\Delta+e_0+2^{-\Lambda/8}
 &&(m-h\le\Delta\le D_S),\\[0pt]
 \frac{P_T}{4(r+1)}
 &\le (1+o(1))J_T+e_1\\[0pt]
 &\le (1+o(1))A^T_\Delta+e_1
 &&(m-h\le\Delta\le D_T).
 \end{aligned}
 \qquad (42)
```
No rejection premise enters (42). It forces later false hits for each inverse-polynomial winner. Rejecting just one of those later layers would preclude such a winner, even after arbitrary polynomial redesign retaining that rejection. Each entry of a polynomial list may use its own later layer. This statement does not assert that the same proof works on true and false inputs.

## Random matching placement

Use [the actual wiring and likelihood ratio (7)](https://github.com/amcnamara/research-complexity/blob/886ba6aec69bb40fc4ec246c3587a7f00eb1b560/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-conditioned/spill.md#one-fixed-wiring-compared-with-several-final-histograms). This fixes one blank live negative per old label before the word and the prescribed reserve blanks. Conditional on a good true placement the erased genuine negatives have the required mask law. The actual mean is at least $`(1-\xi)(P_S/(4(r+1))-e_0)`$ by the bin comparison and (7). Composition with the fixed map from $z$ is positive at the entry price plus at most one gate. Apply (40) and average the draws.

On every false-side acceptance one proof persists from $`x(z)`$ through the whole chain in that wiring. All old bits occur positively. The genuine shifted rails dominate, and (7) at each shifted word bounds the actual acceptance there by $`(1+\xi)A^S_\Delta+e_0`$. This proves the first line. It uses [the earlier argument (31)](https://github.com/amcnamara/research-complexity/blob/886ba6aec69bb40fc4ec246c3587a7f00eb1b560/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-conditioned/result.md#the-same-proof-on-the-false-side) with a new embedded distribution and the bin loss. The proof shared in the actual wiring gives a marginal bound for each shifted reference.

## Fixed layout and arbitrary guesses

Fix the TABLE guess $`c,J`$. We prove the comparison before averaging the menu. Write
```math
 b_*=\lceil(\log v)^2\rceil,\qquad D_*=2b_*^2 .
```
If $`|J|\gt D_*`$, then $J$ contains a matching of size $`b_*`$ or a star with that many edges. Otherwise endpoints of a maximal matching cover all of $J$ and each covers fewer than $`b_*`$ edges. A matching gives the compatibility bound $`(v+1)(3/4)^{b_*}`$ by [the uniform clique](copies.md#preserving-enough-blank-zeros). For the star, the old true graph before relabelling has minimum degree at least $`v/4`$ except with probability $`\exp(-\Omega(v))`$. Indeed every core vertex has at least $`p-1`$ neighbors, and the unchanged exterior has [the conditioned fill law](mark.md#orbit-masses-and-rigidity) of density tending to $`1/3`$. The lower tail and union bound survive the polynomial conditioning loss. The fixed star then misses all edges with probability at most $`(3/4)^{b_*}`$ by sampling its leaves without replacement. In both cases the guard fails except on negligible mass on $\mu$.

Suppose henceforth $`|J|\le D_*`$. Drop draws whose **constant** ones in $`x(z)`$ meet $J$, or with $`c\in R`$. Such draws cannot win at a true word of weight $a$. The exclusion uses neither the flag values nor an accepting proof.

### Blank enough positions without biasing the true test

Choose a uniform order of each flag array. Use its first slot for the variable as before. This time blank live negatives in the TABLE groups of **every** slot in the first $`H_j`$ positions, where $`H_j`$ counts $`L_0`$ independent Bernoulli trials of mean $\alpha$. Honor the exclusions for the guess and marks in [the copy (2)](mark.md#the-response-required). Use independent product erasures elsewhere, including $R$.

* At a zero flag this is a product draw conditional on the old positives. At a high flag condition on the first slot. Its negative already vanishes. In the remaining uniform order the number of further blanks is $`(H_j-1)_+`$. Remove the last Bernoulli trial from the count to obtain a binomial count with parameters $`L_0-1,\alpha`$, at least $`(H_j-1)_+`$. Using this larger prefix and drawing an independent hit on the high gives the exact product erasure marginal for comparison.
* Given a fixed true $z$, one can condition first on the base and permutation, then on the first slots **only** for flags set to one. The positive graph is now fixed. Thus the comparison has the required product law given the graph, including when the same graph has multiple descriptions. Draw the physical positions and high marks independently with exactly the original copy law. Positive rails and the two guards are unchanged. The frozen test with the indicated prefixes has acceptance at least that of the comparison.

Require a hit outside $J$ in each array and at least $`h+D_T`$ hits in $`R\setminus J`$. The cost of dropping all other draws is at most
```math
 m\exp(-\alpha(L_0-D_*))+\exp(-\Omega(\alpha r))
 =v^{-\omega(1)} .
 \qquad (43)
```
Indeed each array has at least $`L_0-D_*`$ usable positions, $`M\sim r/10`$, and $`h=o(\alpha r)`$. Apply (39) and the binomial lower tail. The event precedes the value of $z$. Every remaining draw suppresses the negative of the first slot in each array except in groups already fixed by the guess. Each draw gives one **positive** flag circuit with the old guards still included, at polynomial price $`v^B+O(r^2+1)`$. Apply (40), then average. We have reduced the tested mean on $\mu$, up to negligible loss, to the probability of an accepting frozen circuit at $`z\sim\zeta`$.

### Move a flag off a forced zero

In each array use the **first slot outside** $J$ as the new live slot. It is in the hit prefix. It equals the original live slot whenever that one was usable. For the exterior use a uniform order of $`R\setminus J`$ and a binomial prefix to realize its product erasures. Take the first $`h+\Delta-|z|`$ in that order for the new high positions. They are among the hits by (43).

Consider any acceptance of the frozen circuit at a false $z$. Both guards hold, so $c$ is high. Let $C$ be the set of constant ones, $A$ the set of original live slots of the one flags, $F$ their replacement slots, and $`R_\Delta`$ the added exterior prefix. If $E$ is the full set of old labels hit by the just specified prefixes and other erasures, we have
```math
 (C\cup A)\setminus J\ \subseteq\ C\cup F\cup R_\Delta,\qquad
 (C\cup F\cup R_\Delta)\setminus((C\cup A)\setminus J)
 \ \subseteq\ E\setminus J .
 \qquad (44)
```
Indeed $C$ misses $J$, and an old live slot of a one flag outside $J$ is retained. All replacements and exterior additions avoid $J$ and are hit. The group at $c$ stays high and no guessed low has to change. Each new high switches a live slot with blank negative. Thus the genuine lift of this new old word dominates the frozen signed input simultaneously at **every** indicated displacement. Choose the same $d$ initial highs in each ordinary group, with its live position next. Use the fixed highs of the copy on $`c,J`$. One accepting proof works throughout. Moving a flag preserves the answer by the transversal argument in [(16)](copies.md#a-small-variable-graph-and-many-copies-per-flag), so the entire chain is false and has the weights (41).

### Remove the dependence on the guess

Compare the law of this construction to that defining $`J_T`$. Fix the base and old permutation. Within each array the first position outside $J$ is uniform on the remaining slots conditional on at least one hit outside the guess, by symmetry among those slots. Across arrays the choices are independent. The exterior prefix order is uniform on $`R\setminus J`$ even given a sufficient count. The two operations are independent of each other and of the physical lift orders. In the unmodified law of (41) the probability that all live positions avoid $J$ and the first $`h+D_T`$ exterior positions avoid $J$ is at least
```math
 1-\frac{D_*}{L_0}-\frac{(h+D_T)D_*}{M}=1-o(1).
 \qquad (45)
```
The sum of the numbers blocked in all arrays is at most $`D_*`$. The second loss uses (39). Conditioning on this avoidance gives exactly the new slot and needed exterior prefix distributions. The other variables may be forgotten for bounding the probability of the common-proof event.

For the physical lifts, use one independent uniform order per group **before** testing acceptance. In ordinary groups its first $d$ positions and next live position have the prescribed copy law. At $c$ use the first $`d+1`$ as highs and draw the marks independently among remaining zeros. At $J$ use the first $d$ as highs. Thus on every acceptance the genuine lifts just constructed coincide with the rule defining $`J_T`$ using these orders. This is an event inclusion. The distribution of the orders after conditioning on acceptance need not be uniform.

For an upper bound use the common-proof event alone and forget all restrictions on the retained seeds. Under each fixed base and permutation, (45) costs at most the reciprocal of its lower bound for that event. Integrate over maps and $z$, add the errors in (40), (43) and the large-guess case, then average the guesses. This proves the TABLE lines of (42) at the same polynomial price.

## Limits and checks

The common law concerns the **old graphs**. Matching placements use their original reference distribution. The TABLE law uses a fixed outside and genuine uniform group lifts with fixed dummies. No transfer between signed representations follows simply from the comparisons. In particular $`m-h=\Theta((\log v)^8)`$ here, far above both required gaps. The comparison leaves redesign with just the prescribed soundness open.

[Chain.lean](Chain.lean) checks the clipped count, the first usable position, both inclusions in (44) and the two avoidance charges. With [the pinned setup](mark.md#verification) at trust zero only `propext`, `Classical.choice` and `Quot.sound` occur. Run `python3 -B chain.py` for [the finite checks](chain.py) on 50,362 biased trials, 495,778 moves, 13,698 refills and 3,730 physical lifts. The minimax, concentration, density and circuit arguments are by hand.
