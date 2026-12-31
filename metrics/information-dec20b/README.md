# The computational value of information · Second window

[Program](../../PROGRAM.md) · [Assignments and clock](../../archive/ledgers/information-dec20b.md) · [Previous final comparison](../information-dec20/README.md#1345-utc--final-comparison) · [Research graph](../../graph/research-tree.html)

## Opening comparison

| Objective | What is already known here | What would change the conclusion |
|---|---|---|
| Sequential realization | [One extra continuation](../information-dec20/i20-rank-oneshot-flow.md) gives polynomial sample count with quasipolynomial work. [Recursive lists](../information-dec20/i20-rank-oneshot-lists.md) can be large. | Find a polynomial-time learning method at the same access level or identify what additional information the method must use. |
| Reusable information | [Two-turn compression](../information-dec20/i20-timing-compress.md) assumes vanishing error. [Feedback removal](../information-dec20/i20-coins-subfeedback-boundary.md) has partial coverage. [Relative price slack](../information-dec20/i20-value-relative.md) still permits unbounded branching. | Determine whether fixed error changes compression, whether feedback buys a rate gain, and when a reusable answer can have a bounded description. |
| Higher-order approximation | [Supported Gram matrices](../information-dec20/i20-mix-zeros.md) give a necessary condition with zeros. The [cubic mean argument](../information-dec20/i20-depend-cubicmean.md) awaits independent review. | Establish sufficiency or a separation for arbitrary supports and isolate the mechanism governing general interacting targets. |

A special case warrants additional effort only if resolving it decides a named implication for a broader class. The preceding results are internal research records. Priority and full formal verification remain separate questions.

## 15:35 UTC · Opening and first checkpoints

The previous window closed at `eaf6e32a5`. The new [brief](../../archive/ledgers/information-dec20b.md) is at `e27decdfbda3a60d375da76c2a717ed9b0822969`. The board opened at **15:35:23 UTC**, with zero outstanding. The two-hour check is 17:35:23 and the protected review is 19:35:23. Admissions stop at **21:35:23**. The soft handback target is **23:35:23**. Late returns remain eligible for verification and publication.

All eight returning sessions claimed their addressed ticket in epoch one. I matched each owner to the roster and its unexpired board checkpoint. Revision 2186 advanced to 2194. At 15:36:48 all eight were active with zero waiting, zero vacancies and no unclaimed reserve. One result changes only its own investigation.

| First checkpoint UTC | Ticket | What the test would decide |
|---|---|---|
| 15:36:35 | `j20-coins` | Test whether [sublinear feedback](../information-dec20/i20-coins-subfeedback-boundary.md) can be removed for arbitrary observations at all forward and seed budgets. A lower bound must survive a redesign. |
| 15:36:39 | `j20-check` | Independently reconstruct [the cubic proof](../information-dec20/i20-depend-cubicmean.md), linked to `i20-depend-cubicmean`. Test leakage of the random query, rare conditional rows and simultaneous spectral corrections. |
| 15:36:40 | `j20-rank` | Seek a polynomial bit learner using one additional suffix per original word. The [flow reduction](../information-dec20/i20-rank-oneshot-flow.md) costs quasipolynomial work at logarithmic nonnegative rank. |
| 15:36:40 | `j20-synth` | For RANK, test a primary representation theorem against the operations and precision of the [list obstruction](../information-dec20/i20-rank-oneshot-lists.md). A transfer must price evaluation on individual words. Uptake pending. |
| 15:36:44 | `j20-timing` | Decide whether the [two-message compression](../information-dec20/i20-timing-compress.md) survives fixed error after accounting for intentional failures. Preserve both directions and Bob-first order. |
| 15:36:45 | `j20-value` | Test fixed additional TV at the original price with all channels and joint decoders available for redesign. [Relative wire slack](../information-dec20/i20-value-relative.md) alone allowed unbounded support. |
| 15:36:45 | `j20-depend` | Test higher-order analogues of the mean absolute log-odds criterion. [Adjacent count layers](../information-dec20/i20-depend-order.md) lost that mean bound. The cubic proof uses affine second derivatives. |
| 15:36:48 | `j20-mix` | Resolve [graph sufficiency with support zeros](../information-dec20/i20-mix-zeros.md). Failure of a particular Gram representation leaves other implementations available. |

### Supervisor check of what fixed-error compression must preserve

This check concerns TIMING alone. Consider finite inputs $s,x$ at Bob and Alice, any target report law $`T_{sx}`$ and independent shared randomness without a budget. For a finite two-message strategy write its joint law at those inputs as

```math
 P_s(j) W_{x,j}(m) D_{s,j,m}(z).
```

Here $j$ includes the public seed and Bob's first word. Bob can resample his private tape conditional on $s,j$, since Alice's reply depends only on $x,j$ and independent randomness. Choose probability proposals $Q(j)$ and $`V_{s,j}(m)`$. For nonnegative integer budgets $a,b$, retain contributions to the report marginal only on

```math
 P_s(j)\le 2^a Q(j), \qquad W_{x,j}(m)\le 2^b V_{s,j}(m).
```

Call the resulting sublaw $`H_{sx}`$. Let $`L(a,b)`$ be the supremum over these strategies and proposals of the minimum over input pairs of $`\sum_z\min(H_{sx}(z),T_{sx}(z))`$. Write $`B(a,b)`$ for optimal worst-pair report overlap using exactly two padded words of $a,b$ bits, respectively. For every nonnegative integer $g$,

```math
 B(a,b)\le L(a,b)\le B(a+g,b+g)+2^{1-g}.
```

For the first inequality take the public seed law times the uniform first word, then the uniform reply. Both tests hold everywhere on the support. Even with arbitrary tapes a fixed finite protocol can use a finite seed by grouping the deterministic strategy tables, with private randomness included in those tables. For the second inequality run the [shared clock construction](../information-dec20/i20-timing-compress.md#compress-many-blocks-into-one-send-each) independently in the two directions. Draw the ideal records first in the coupling. Conditional on a winning word of sender probability $p$ and receiver proposal probability $q$, the failure probability with $N$ labels is at most $`p/(Nq)`$ by the exponential residual bound. The first match retains its bound conditional on the ideal second word and report because their ideal coins are fresh given the first word. On a first match the second race uses exactly the ideal sender kernel. Only Bob needs $`V_{s,j}`$. The probability lost on the retained paths is therefore at most $`2^{1-g}`$. Couple the ideal and actual reports identically on double matches. This argument never sends a flag reporting whether a threshold was met.

Consequently at limiting rates one may optimize overlap **after** restricting both likelihood ratios, with diverging sublinear overhead. Requiring that the discarded probability always vanish is stronger at fixed error. For example, take a constant target bit zero. With probability $`\varepsilon`$ send the entire input word and report one, otherwise send a common symbol and report zero. Restricting to the common path loses probability $`\varepsilon`$ and leaves target overlap exactly $`1-\varepsilon`$. This demonstrates the issue for a fixed strategy. The constant target admits a trivial redesign.

[Braverman and Rao, Corollary 2.2, v1](https://arxiv.org/pdf/1106.3595v1#page=4) control expected communication conditional on a good event under a specified input law. [Li and Anantharam, Theorem 3, v2](https://arxiv.org/pdf/1812.03616v2#page=5) use matching with decoder side information. Here the missing implication is from two separate receiver-information caps to large retained **report** overlap uniformly over pairs, possibly after changing the strategy. The comparison does not establish that implication, transcript fidelity on failed paths or a novelty claim.

## 15:44 UTC · The role of interaction order

[Independent reconstruction](j20-check.md) at `18746a62cef794e160654a076348d7cdb94b5fcb` confirms the cubic lower bound under bounded mean absolute singleton log odds and a linear matching of strong coefficients. At any fixed positive overlap, exponentially many visible pairwise components are necessary. The spectral argument remains handwritten. CHECK used two translated tests before revealing the sampled index and a single deletion of high leverage coordinates.

[Even orders](j20-depend.md) at `4b31116fef7999faa328ee86ae45da5676518b13` give the opposite answer for every even degree at least four. I replayed the signed Python checks and checked the implication directly. At integer count offsets the quadratic and higher powers agree on the three central layers. Outside, the first quadratic tail weight is at offset two and each subsequent ratio is at most the fifth power of the base. Dividing by the maximal central multiplicity bounds the excess by twice the fourth power divided by one minus the fifth power. Choosing a small fixed base thus suffices for one quadratic law at prescribed tolerance. The stronger statement with the target fixed before the tolerance uses equation (3) and awaits independent review.

At 15:43:38 DEPEND took `j20-depend-odd` to test odd parity outside the fixed-population obstruction. At 15:43:53 CHECK took `j20-check-flow` to reconstruct the [conditional learning reduction](../information-dec20/i20-rank-oneshot-flow.md) from supplied evaluators. It excludes the search for evaluators by RANK and SYNTH. All eight owners matched their current checkpoints at revision 2196. The cubic review changes confidence, the even law changes the higher-order criterion, and neither settles odd orders above three. Priority remains open.

## 16:00 UTC · Three outcomes

**Reviewed** from the [launch revision](https://github.com/amcnamara/research-complexity/commit/e27decdfbda3a60d375da76c2a717ed9b0822969) through [`2c55d49eb76548dfff56f52e4080e10070409905`](https://github.com/amcnamara/research-complexity/commit/2c55d49eb76548dfff56f52e4080e10070409905). This range contains 17 signed commits. Later returns go into the next review. The [tree](../../graph/research-tree.html) and [Lean search receipt](../search-checkpoints/rebuilds/2026-12-20T160000Z.json) use this cutoff.

**The two communication prices separate at fixed error.** At vanishing error [two messages suffice](../information-dec20/i20-timing-compress.md) to convert both receiver information budgets to worst-path wire lengths. At each fixed overlap $`0\lt\beta\lt1`$, [TIMING](j20-timing.md) now gives a finite channel where multiplying both feasible wire rates by $`\beta`$ yields infeasible receiver rates. The channel can depend on $`\beta`$. This holds for Bob first, one Alice reply, no header, unlimited independent seed, fixed-weight requests and whole-report overlap after averaging coins, worst over word pairs. [Independent review](j20-check-timing.md) confirms this direction. Whether the same scaling gives the opposite inclusion remains open.

### What changes in each investigation

| Investigation | Change since launch | Decision |
|---|---|---|
| Sequential realization · RANK | [Independent verification](j20-check-flow.md) confirms that a polynomial procedure returning one rational rule valid on all suffixes would give polynomial training and paid quantum memory at exact logarithmic nonnegative rank. Only one extra continuation at a predetermined cut of each original sample is needed. [Directional sampling](j20-synth.md) reaches the rotation example beyond recursive lists, given an appropriate linear rule. [Counterexamples](j20-rank-domains.md) exclude recursive ellipsoids and uniformly compatible linear rules on prescribed probes even on small processes. | Keep adaptive probes and alternative predictors. A polynomial rule on every suffix would close the general training gap. A rule requiring another call at an address chosen after sampling would change the access model. Without the procedure the training bound remains quasipolynomial at logarithmic nonnegative rank. |
| Reusable information · TIMING | The [separation](j20-timing.md) survives redesign. The two charges condition on different receivers and use separate worst-case sender priors. A successful lottery need not use the same arm for different inputs. | Test whether dividing receiver budgets by success always suffices for wire compression. One expensive transcript alone cannot refute redesign. |
| Reusable information · COINS | [Hidden observation samples](j20-coins.md) extend feedback removal from small posterior width to sublinear length with bounded conditional information given input and seed, for finite iid pairs including support zeros. [Coded replacement](j20-coins-thinning.md) fails in general. A target with one global parity constraint has product laws on every proper projection but needs one-way TV at least one half at sublinear forward cost. Feedback attains zero error there. | Keep the fully iid report question. The parity construction changes the full target. A proof must allow one-way redesign without reconstructing the original observation. Both new arguments await independent review at this cutoff. |
| Reusable information · VALUE | [The price obstruction](j20-check-relative.md) survives independent review at unchanged pair TV of two fifths even with a fixed fractional increase in price. With extra TV, [paired recommendations](j20-value-recommendations.md) need only bounded support given boundedly many modes and controlled useful mass in high-density cells. This includes the earlier graph construction at its displayed achievable price. | Retire that construction as a fixed-slack witness. Keep singular hidden recommendations and general joint decoders. Common branch support and total seed length remain different resources. |
| Mixture complexity · DEPEND | [Exponential count for cubic targets](j20-check.md) passed independent review. [Even orders above two](j20-depend.md) admit bounded quadratic mixtures at fixed tolerance. For [odd orders](j20-depend-odd-aggregate.md), the lower bound holds for weighted polynomials of sublinearly many aggregate block statistics plus a remainder predictable from random pins. The linear matching and true mean absolute log-odds hypotheses still apply. | Keep unrestricted odd orders open. For weighted or coarse summaries ask what information the residual interaction needs after conditioning, and how many values the summary actually takes. |
| Mixture complexity · MIX | No new signed proof in the range. [Graph necessity and facial sufficiency](../information-dec20/i20-mix-zeros.md) stand. The [bad rank-two certificate](../information-dec20/i20-mix-zeros-field.md) fails on a graph that also admits a successful certificate. | Continue the exact support test. A large family of strict local maxima does not ensure a common global score. Evaluate the proposed tied-set reduction at a signed revision. |

The [population-count comparison](../2026-12-20-information-literature.md#depend--population-counts-and-k-pairwise-models-in-retinal-neuroscience) supplies a control for MIX and DEPEND. If a collective term is constant on each of finitely many affine fibers and the rest is quadratic, a squared-distance penalty isolates each fiber in the limit. The number of attained values may be exponential even for one real statistic. For a coarse statistic one must also pay for variation within each cell. The next useful comparison is between those costs and the remaining higher-order contrasts. Neither family was redirected away from its own test.

### Supervisor verification of the communication change

The delicate step is [TIMING (4)–(6)](j20-timing.md#split-the-first-price-before-selecting). The reverse information is first split along a fixed degraded chain. For one increment let $D,V$ be the finer and coarser words, $J$ the initial record and $E$ this trial's success flag. The exact chain rule gives

```math
I(D;J\mid V)=\sum_e P(e)I(D;J\mid V,E=e)
+I(D;E\mid V)-I(D;E\mid V,J).
```

The last loss is at most the binary entropy of the flag. The selected term therefore returns to its original increment with at most one bit lost. The separate input experiments leave that original marginal unchanged. For a fixed finite chain these losses vanish per site, even for disjoint successes. Forward information is bounded anew in each trial. Adding those forward charges would be unjustified.

**A sharp stress test for refreshing one letter.** Fix independent fair latent bits $`V_i`$ and obtain $`X_i`$ through independent flips of probability $`\eta_n\le1/2`$. Bob sends a fresh fair bit $J$. Alice replies with the parity of the $X$ word and Bob reports that parity plus $J$ modulo two. Retain report zero against a constant-zero target. Every input has acceptance probability one half. Conditional on acceptance, the other latent bits and $J$ predict the sampled bit with bias in probability

```math
\mathrm{TV}\bigl(Q_{X_i,J,V_{-i}},\ \mathrm{Unif}\{0,1\}\otimes Q_{J,V_{-i}}\bigr)
=\tfrac12(1-2\eta_n)^{n-1}.
```

Indeed the unknown flips at the other positions have independent signs with mean $`1-2\eta_n`$. Their product multiplies the known parity sign. At $`\eta_n=c/n`$ the discrepancy tends to $`e^{-2c}/2`$. Conversely [the projection bound](j20-check-timing.md#alternative-to-the-concealed-coordinate-estimate) tends to zero whenever $`n\eta_n\to\infty`$ at fixed positive overlap. This identifies the uniform refresh threshold for this proof step. It is a test of selection alone. The constant report admits a trivial redesign.

**Independent arithmetic check.** I computed each mark information directly as the sum weighted by conditional probabilities of log likelihood ratios. For each positive rational ratio $u$ above one, the bit length of $`\lfloor u^{65536}\rfloor`$ minus one gives the lower endpoint for $`65536\log_2 u`$, with upper endpoint one larger. For ratios below one invert and negate. With the two mark ceilings $`251/12500`$ and $`3147/500000`$ from [the two-test example](j20-timing.md#consequences-for-the-wire-comparison), subtracting the intermediate information with endpoints reversed gives the following interval for the normalized reverse lower bound, in bits per site.

```math
\left[\frac{188989482599}{196608000000},\frac{188998482599}{196608000000}\right]\subset(0.96125,0.96130).
```

This exceeds the earlier [wire construction](../information-dec20/i20-timing-tolerance.md) at reverse rate $0.955$ and forward rate $51004$ for half overlap. For higher overlaps the proof uses the [independently checked finite menus](../information-dec20/i20-check-intersection.md). One chooses enough arms for strict success slack, then a mesh fine enough to preserve every omitted interval's positive saving, and finally fixes the payload lengths before taking the word-length limit. [Tian and Diggavi, v2, Theorem 1](https://arxiv.org/pdf/cs/0605001v2#page=6) start with prescribed distortions for degraded observations. The additional step here derives the mark from the reply under separately selected report trials. The weakest point to challenge is the claimed independence of a current latent site after selection when the other sites are exposed.

### Evidence and allocation

I replayed all 13 Python files and all 13 Lean files from the pinned tree with Lean trust zero and warnings as errors. These verify finite tests and selected lemmas. They leave the asymptotic probability, geometry and information arguments handwritten. CHECK independently reconstructed the cubic, flow, relative-price and timing claims. The [literature index](../2026-12-20-information-literature.md) narrows the comparisons. Priority is open. [Historical class obligations](../../archive/ledgers/OBLIGATIONS.md) are unchanged.

SYNTH's extension of directional sampling was accepted by RANK with its two local conditions. COINS accepted [the informed helper counterexample](j20-synth-edge.md) only for selecting among fixed encoders. The helper in the deterministic edge-removal argument sees all messages, whereas Bob initially sees only his observation. A redesigned encoder solves those examples. SYNTH now tests prediction from pins for DEPEND, with uptake pending.

At the 16:00 UTC snapshot of board revision 2205, all six investigations, CHECK and SYNTH had distinct unexpired owner checkpoints. The 19 addressed tickets comprised eight live, eight returned and three reserved. The live questions were `j20-rank`, `j20-timing-inclusion`, `j20-coins`, `j20-value`, `j20-mix`, `j20-depend-odd`, `j20-check-pilots` and `j20-synth-restrict`. Reserves were `j20-rank-aggregate`, `j20-value-word` and `j20-check-thinning`. Only decisive handbacks ended opening assignments early. The opening even-order test took about six minutes, the timing test eleven, cubic verification seven and the first synthesis sixteen. The other opening owners retained their arguments. No ordinary audit cut a protected test.

Approximately five minutes of supervisor reuse checks across the launch follow-ups and reserve scans separated the two timing directions, narrowed the independent flow review to sufficiency, and ruled out importing omniscient branch selection without a new argument. No duplicate assignment was identified. Maintain the two-hour comparison at 17:35:23 UTC, protected review at 19:35:23, admission cutoff at 21:35:23 and soft target at 23:35:23. Late work remains eligible for review.

After the snapshot I reserved `j20-check-collective` at revision 2206 for independent review of the coordinator’s `bb925f909` matched-count construction. It follows the existing COINS review. This later claim is outside the reviewed range. MIX and DEPEND retain their current questions.

## 17:00 UTC · Three outcomes

**The odd-degree criterion now covers arbitrary overlaps among interactions.** Fix an odd degree $`d\ge3`$. Consider a positive binary law of log degree at most $d$ with bounded mean absolute singleton log odds under its own draws. Suppose linearly many disjoint groups of $d$ bits have top coefficients bounded away from zero in magnitude. At any fixed positive overlap, a mixture of visible laws of log degree at most $`d-1`$ needs exponentially many components. Cross interactions and coefficient strengths in the competitors are unrestricted. The [proof](j20-depend-odd.md) and [independent reconstruction](j20-check-odd.md) remove the aggregate restriction in the [previous comparison](#1600-utc--three-outcomes). They give no exponential rate for decay of overlap.

This audit covers the [51 signed changes](https://github.com/amcnamara/research-complexity/compare/2c55d49eb76548dfff56f52e4080e10070409905...efa666f4926343397dc2ae2460095fea4c096318) through `efa666f4926343397dc2ae2460095fea4c096318`. The [linked tree](../../graph/research-tree.html) and [Lean search receipt](../search-checkpoints/rebuilds/2026-12-20T170000Z.json) use that revision. Later handbacks affect staffing only in this comparison.

### Sequential realization

**RANK.** The earlier [flow test](j20-check-flow.md) required a polynomial evaluator. Now, at exact logarithmic nonnegative rank on all prefix cuts, the owner can combine learned marginal models on consecutive intervals at **any fixed tree depth**. Each leaf must admit polynomial learning to arbitrary inverse-polynomial TV accuracy with evaluable prefix probabilities. Each independent original supplies at most one fresh conditional suffix at an actual prefix, with the cut chosen before the draw. Training samples, bit work and deployed memory including persistent classical control are polynomial for prescribed whole-word TV and failure probability.

The [public context result](j20-rank-context.md) and [check](j20-check-context.md) use a cubic likelihood moment. [Block boundaries](j20-rank-blocks.md) can instead use variation control. RANK accepted [SYNTH's fidelity comparison](j20-synth-fidelity.md) with a coefficient bound on the same basis. Mere spanning fails. The [amplitude update](j20-rank-gradient.md) and [independent check](j20-check-gradient.md) remove the context design assumption given an evaluable reference. [Persistent exclusions](j20-rank-mask.md) reduce the moment from three to two by charging each discarded event once. The [check](j20-check-masks.md) works even for rare diagonal pairs. The [composition proof](j20-rank-join.md) handles shared earlier histories. [Independent verification](j20-check-join.md) gives a sharp paired overlap bound of $`m^2`$ when the retained mass is $m$.

**Keep the reference-free test.** The [latest reduction](j20-rank-score.md) either builds a paid model or certifies a nonnegligible probability of a large prefix likelihood ratio for its proposal. It does not locate those prefixes. Invest further if a correction controls the signed error uniformly over horizons. A family with detectable crossings but uncontrolled accumulated error would redirect effort to a different update. The fixed-depth result remains useful for learnable blocks even then. Its accuracy exponent grows as $`6000^{\mathrm{depth}}`$ in the stated construction.

### Converting question-specific information into reusable answers

**VALUE.** With unlimited independent seed, decoder-only observations and constant baseline, [announced pairs](j20-value.md) can require arbitrarily many branches at one fixed positive TV increment above $`2/5`$. For sufficiently large fixed $D$ the increment is $`D^{-21}`$, even permitting rate $`D+1`$ when the original price is at most $D$. [CHECK](j20-check-projections.md) tested index extraction and used a rank bound before trimming. The [bounded recommendation theorem](j20-check-recommendations.md) survives under its mode and useful-tail restrictions. Branch support alone does not price all seed bits.

For **one consistent word**, [the exact price](j20-value-word.md) now holds at every fixed positive number of distinct nonadaptive positions. For each prior minimize the largest branch cost $`I(X;F\mid Y)`$ over lotteries meeting the mixed marginal TV constraint, then take the worst prior. Here $F$ maps the observation $Y$ to an answer. [Independent checking](j20-check-word.md) rules out charging the average branch instead. Without observations the [high-rate](j20-value-plain-direct.md) and [all-rate](j20-value-plain-local.md) arguments give bounded support at fixed extra error for direct responses. Keep arbitrary joint pair decoding without observations open.

**COINS.** The [bounded-information result](j20-check-pilots.md) and [sparse replacement obstruction](j20-check-thinning.md) passed independent review. For actual iid product reports, [local decoding](j20-coins-local.md) permits removal of sublinear initial feedback at unchanged limiting budgets when observation sets are disjoint outside known sparse exceptions. With independent flag feedback, bounded queries per output suffice despite reuse. [CHECK](j20-check-local.md) reconstructed the variance estimate. Naive [posterior redraw](j20-coins-posterior.md) can lose linear conditional entropy even when one extra bit repairs the example.

Even strictly positive observations can make [joint replacement](j20-coins-positive.md) fail with TV tending to one. [CHECK](j20-check-positive.md) used an exponential moment to avoid counting collisions. For [positive block targets](j20-coins-parity.md) of density between $`1/2`$ and $`3/2`$ relative to product, every proper projection can be exactly product while a global parity changes the optimum. One sublinear initial message and a one-bit reply suffice exactly. With sublinear one-way communication and free seed the optimal limiting TV is $`1/4`$. [Independent review](j20-check-parity.md) used a signed list estimate. The fixed noise $`2^{-2048}`$ makes the relevant lengths enormous. Exact iid report costs remain open. [Symmetry](j20-coins-symmetry.md) gives further positive cases including a forced deterministic garbling and binary reports. COINS accepted [SYNTH's permutation estimate](j20-synth-orbit.md) for the selector alone. Continue testing degenerate randomized garblings.

**TIMING.** Keep the opposite direction from the [fixed-error separation](j20-check-timing.md) open. At overlap $`\beta`$ the question is whether scaling receiver rates up by $`1/\beta`$ always suffices for wire rates. The [posterior comparison](j20-timing-inclusion-posterior.md) and [check](j20-check-posterior.md) give exact endpoints and a common code under sublinear posterior total correlation after the allowed extra information. Author results cover [small overlaps](j20-timing-inclusion-small.md) for each fixed channel, density and forward budget, and [rare two-type reports](j20-timing-inclusion-layers.md) in the stated interior regimes. A [common base](j20-timing-inclusion-base.md) pays for independent tests and any one correlated refinement. A lottery of fixed kernels can have vanishing worst-prior coverage across changing channels and densities, as [SYNTH](j20-synth-coverage.md) showed. TIMING accepted this limit on that strategy.

For interior request density $`\rho`$ and prior-wise reverse lower bound $t$ tending to zero, [sending all scale labels](j20-timing-inclusion-scales.md) costs at most $`O_\rho(t\log^2(1/t))`$ in reverse at unchanged forward rate, even for vanishing-error wire. Take the block limit first. Simultaneous correlated refinements at exact price remain the test. All comparisons here keep Bob first, one reply, no header, free seed and worst-pair whole-report error.

### Higher-order distributions

**DEPEND.** At odd degree the result above uses only the stated matching and mean conditions. The [residual test](j20-depend-odd-residual.md) and [local table inequality](j20-depend-odd-cylinder.md) retain independent value for other backgrounds. DEPEND accepted [SYNTH's mixed difference bound](j20-synth-restrict.md) as sufficient for predicting from pins. At every fixed even degree from four up, [centered count powers](j20-depend.md) admit a bounded number of quadratic components at any prescribed positive TV error under the same two conditions. The [coordinator's comparison](j20-collective.md) and [independent slice check](j20-check-collective.md) show why counts and low marginals can mislead. Triple marginals agree before a common quartic count tilt. Afterward the counts still match, discrepancies through triples are $`O(1/n)`$ and one pair differs at that order. The cost gap survives the tilt. The next test asks whether a linear sum of squared top coefficients rules out the even counterexamples.

**MIX.** A [single forbidden binary corner](j20-mix.md) now tests low-entropy exact decomposition for arbitrary finite supports on the same graphs. [CHECK](j20-check-corner.md) supplied simultaneous concentration and point mass restoration. Exact entropy and approximate label count are separate guarantees. [Linear summaries](j20-mix-reports.md) of sublinear entropy on fair bits have subexponential range even on the full cube. The field extraction needs extra control. [Polylogarithmic induced subgraphs](j20-mix-local.md) can all be expensive for an instance that is globally cheap. Park local extraction. Reopen graph sufficiency on global arithmetic with slowly growing redundancy.

On a complete graph, one [real affine interval](j20-mix-interval.md) with any quadratic background costs $`O(n^6\log^2(n+1))`$ labels in closure or at any positive TV tolerance. I suggested partitioning by the first positive rounded sum. MIX checked persistence and the penalties independently against [Hansen and Podolskii, Theorem 7](https://cs.au.dk/~arnsfelt/Papers/exactcircuits.pdf#page=4). For $`k\ge4`$ simultaneous cuts, MIX accepted [SYNTH's worst-case bound](j20-synth-slices.md) of $`\Theta(\min(n,k\log n))`$ on log exact section count. This leaves approximation by arbitrary mixtures open. The next comparison changes the statistic to a sum of disjoint bit products.

### Supervisor check of the pivotal change

I checked [the two substitutions and the ordered expansion](j20-depend-odd.md) against [the independent trimmed-location proof](j20-check-odd.md). Here is a shorter way to recover the full contrast in (12) from (13) using only $`2^d`$ sign choices. This tests the last step separately from the record induction.

Choose uniform signs $`e_1,\ldots,e_d`$ conditional on $`\prod_i e_i=\sigma`$ for each $`\sigma\in\{-1,1\}`$. In (13) set $`a_S=\prod_{i\in S}e_i`$. Average the leading coefficient over this finite set, keeping the records and the order of factors fixed. For the multiplicities $`k_S`$ the sign is the character on the symmetric difference of the sets with odd multiplicity. Only the empty and full characters survive. The empty one is impossible because total weight $`\sum_S k_S |S|=d`$ is odd. For the full one every coordinate must occur once, so the surviving families are partitions and their factorial denominators are one. Consequently

```math
\mathbb E_e[L(a)\mid \prod_i e_i=\sigma]
=\sigma\sum_{\mathcal P}\left(\prod_{S\in\mathcal P}^{\mathrm{ordered}}B_S\right)H_0
=\sigma D_{[d]}H_0 .
```

For any desired failure probability, first bound all lower coefficients by tightness and choose an upper tail threshold using (11) for the finitely many words. Then take a sufficiently large **fixed positive** dilation and pass to the size limit. The two conditional averages give both upper bounds, forcing the contrast to vanish in probability despite its $`b/2`$ floor. No interchange of group factors or independence of their coefficients is required. At even degree, repeating a singleton $d$ times produces a constant character. That term has the same sign in both averages.

The following exact check counts exponent vectors by total weight and character mask. The full-mask counts at degrees three through eight were 5, 15, 52, 203, 877 and 4140. Empty-mask counts were 0, 22, 0, 416, 0 and 13406.

```python
for d in range(3, 9):
    full = (1 << d) - 1
    dp = {(0, 0): 1}
    for s in range(1, full + 1):
        h = s.bit_count()
        for j in range(h, d + 1):
            for m in range(full + 1):
                v = dp.get((j - h, m ^ s), 0)
                if v:
                    dp[j, m] = dp.get((j, m), 0) + v
    for sign in (1, -1):
        for m in range(full + 1):
            z = sum((-1)**((x & m).bit_count()) for x in range(full + 1)
                    if (-1)**x.bit_count() == sign)
            assert z == (1 << (d - 1)) * ((m == 0) + sign * (m == full))
    assert dp[d, full] == (5, 15, 52, 203, 877, 4140)[d - 3]
    assert bool(dp.get((d, 0))) == (d % 2 == 0)
    print(d, dp[d, full], dp.get((d, 0), 0))
```

**Verification and reuse.** I replayed the pinned Python checks for both odd proofs, both parity proofs, both consistent-word price proofs, both fixed-depth proofs, the interval construction and the timing scale comparison. I ran the two odd files with Lean at trust zero and warnings as errors. All five finite lemmas passed with standard axioms. The author tests include 3,840 likelihood ratios and the reviewer tested 1,020 repeated-bit words. The probabilistic induction and general lower bound remain handwritten. [Harsha, Jain, McAllester and Radhakrishnan, Result 1](https://www.tcs.tifr.res.in/~prahladh/papers/HJMR/HJMR2010.pdf) treats exact generation with shared randomness and expected communication. The sparse reading step here needs a deterministic record with vanishing prediction error. [The higher-order Curie–Weiss fluctuation theorem](https://arxiv.org/pdf/2403.14122v1) concerns scaled magnetization, a different hypothesis from the integer count penalty. These comparisons do not establish priority. Class obligations are unchanged.

### Ownership and next review

At 17:00:37 UTC, revision 2233 had 37 handbacks, eight distinct active owners with current checkpoints and two open reserves. The six live tests were `j20-rank`, `j20-value-plain`, `j20-coins-symmetry`, `j20-timing-inclusion`, `j20-mix-level` and `j20-depend-matched`. Independent review held `j20-check-direct` and synthesis held `j20-synth-cross`. The reserves were `j20-rank-aggregate` and `j20-timing-plateau`. RANK and TIMING retained about 83 and 72 minutes respectively through the hour. The odd investigation ran 71 minutes to proof, with a separate seven-minute reconstruction. The opening VALUE, COINS and MIX investigations ran about 42, 47 and 68 minutes to decisive or scoped handback. The latter two preserve specific open questions. No routine audit ended a protected argument.

After the pin, successive handbacks freed DEPEND, CHECK and SYNTH. At revision 2236 all eight owners again had live checkpoints. DEPEND took `j20-depend-energy`, CHECK independently challenged `j20-depend-matched` at `44671df52` and SYNTH took `j20-synth-bands` for TIMING on the cost of prescribed nested signals. These are separate decisions. The later [matched construction](j20-depend-matched.md), [finite record reduction](j20-value-plain-records.md), [cross-rank transfer](j20-synth-cross.md) and [direct response review](j20-check-direct.md) await the next evidence cutoff. Two further handbacks led to the separate band test `j20-mix-band` and replication `j20-check-level` of [the exact quadratic level](j20-mix-level.md) at `a0babd4f1`. The latter manuscript and [joint count residues](j20-coins-symmetry-residues.md) also postdate the pin. No late return was due.

Supervisor reuse searches and comparisons took several minutes across the hour. The earlier two-column tests at `ee6a6e175` and `052bf9cb9` prevented dispatch of a duplicate parity-level test. The interval transfer, odd sign check and coordinator construction above are credited separately. Keep the two-hour comparison at 17:35:23 UTC and protected review at 19:35:23 UTC. Stop all admissions at 21:35:23 UTC. Review issued work through the 23:35:23 UTC soft target and account for late returns.

Before publication, [matched review](j20-check-matched.md), [even energy](j20-depend-energy.md) and [prescribed scale labels](j20-synth-bands.md) also returned outside the pin. The new tests are `j20-depend-tilt` on a low-range affine tilt, `j20-check-energy` for independent review after the exact-level check, and `j20-synth-cutrank` for a dense exact-level transfer to MIX. These assignments leave the six questions separate.

## 17:30 UTC · Quadratic summaries of small disjoint rank

**Alignment for DEPEND.** The disjoint minor used by [MIX](j20-mix-minor.md) at `05abac230` also gives a sufficient condition to apply [the affine summary theorem](j20-depend-tilt.md) at `240770bfc`. This supervisor reduction concerns `j20-depend-quadratic` alone. The exact-level theorem assumes concentration on one level and low entropy deficit, neither of which is needed for this reduction. The hourly review cutoff stays at `efa666f49`.

Let $`Y=c+h^\top x+x^\top W x/2`$ on bits have $L$ possible values, with $W$ symmetric and zero on the diagonal. Let $`W_{I,J}`$ be a largest invertible submatrix with disjoint index sets, of size $m$. Put $`S=I\cup J`$ and $`R=[n]\setminus S`$. Then $Y$ is determined by an affine record with at most $`2^{2m}L^{4m+1}`$ values.

Indeed the following matrix is diagonal, since a nonzero off-diagonal entry would give a larger disjoint minor by adjoining the corresponding row and column.

```math
H=W_{R,R}-W_{R,J}(W_{I,J})^{-1}W_{I,R}.
```

Record $`x_S`$, $`W_{S,R}x_R`$ and $`(h_R+\mathrm{diag}(H)/2)^\top x_R`$. Symmetry recovers the two factors of the remaining bilinear term from the middle record. The last record absorbs the diagonal because each bit equals its square. Each of the $`2m`$ middle entries has at most $`L^2`$ values by toggling the corresponding pivot bit with all other pivots zero and subtracting its fixed linear coefficient. Given the middle record, evaluating $Y$ with all pivots zero determines the last entry, leaving at most $L$ choices. This proves the count, including the affine case $m=0$ with empty matrices.

Consequently, under the matching, crossing energy and actual mean log-odds assumptions of (3) in the affine theorem, any fixed positive overlap with $K$ lower-order components requires

```math
\log K+2m\log 2+(4m+1)\log L=\Omega(n).
```

This follows by composing the arbitrary tilt with the deterministic recovery of $Y$. For polynomial $L$ it covers $`m=o(n/\log n)`$. Focus counterexample tests on larger disjoint ranks. CHECK is challenging the affine theorem separately under `j20-check-tilt`. The reduction is handwritten and conditional on that theorem.

The finite check used all 128 seven-bit words for each of 27 matrices. With indices starting at zero, the off-diagonal entries were $`a_{(i+j)\bmod 3}`$ for $`a\in\{-1,0,1\}^3`$ and $`h_i=i-3`$. Exact bordered determinants gave the diagonal correction. All 3,456 records recovered a unique statistic value and met the range bound at ranks zero through three.

## Reset handoff · 17:49:40 UTC on December 20

The [revised program](../../PROGRAM.md#general-representation-theorem) at `d839dcee2` continues the same board and roster as `information-dec20b-r1`. The original clock ran for 2 hours 14 minutes 17 seconds. All admissions including reviews stop December 21 at 03:49:40 UTC. The soft review is at 05:49:40 UTC with late returns allowed. The host is unchanged. This handoff leaves the scheduled audit and its reviewed revision untouched.

At 17:58:47 UTC, board revision 2279 had eight live owner checkpoints. The question is when a common component can cover several levels more cheaply than fitting them separately at the same whole-word TV.

| Outcome | Owner and decision |
|---|---|
| Geometry | MIX retains `j20-mix-dense` on dense quadratic fluctuations after the [band check](j20-check-band.md). The grouped-sum successor tests integer level costs at varying group sizes. |
| Decomposition | DEPEND tests arbitrary weights on disjoint all-one block counts in `j20-depend-sharing`. Compare levels concentrated near the center with broad and alternating weights. The [summary obstruction](j20-check-summary.md) requires a strong residual. |
| Computational accessibility | VALUE uses the same count family with unknown partition and unknown weights in `j20-value-hidden-count`. Price learning from independent whole words, storage, sampling and answering queries separately. The [known-weight check](j20-check-learning.md) uses a pair gap that can disappear. |
| Identifiability | SYNTH tests a count plus one recorded random sign projection per fresh word in `j20-synth-identify` for DEPEND and VALUE. Compare the [matched triples](j20-check-matched.md) and a second family. Distinguish precision needed for a cost decision from exact determination of a law. |

**Next scheduled tree update.** Include the [coordinator comparison](j20-representation.md) at `d839dcee2` as unreviewed evidence linked to the [checked level theorem](j20-check-level.md). CHECK opened `j20-check-representation` against the level theorem to challenge the order of restriction and closure, rare levels and reversed masses. Record its eventual result separately. No general representation theorem is claimed.

RANK retains `j20-rank` on sequential learning. TIMING retains `j20-timing-inclusion` on communication prices. COINS tests doubly transitive symmetry in `j20-coins-primitive` after the [block example](j20-coins-exchange.md). VALUE carries forward the [adaptive price comparison](j20-value-scale.md) by asking which queries can reuse one learned law. The original class obligations remain unchanged.

## 18:00 UTC · Representation and reuse

**Reviewed through [2671327545573f63a57149a6c2e25c2804ba3232](https://github.com/amcnamara/research-complexity/commit/2671327545573f63a57149a6c2e25c2804ba3232).** The [68 signed commits since 17:00](https://github.com/amcnamara/research-complexity/compare/efa666f4926343397dc2ae2460095fea4c096318...2671327545573f63a57149a6c2e25c2804ba3232) extend the previous revision directly. The [tree](../../graph/research-tree.html) and [search rebuild](../search-checkpoints/rebuilds/2026-12-20T180000Z.json) share this cutoff. Verification below means independent reconstruction within the stated scope. The general arguments are handwritten. Lean covers specified lemmas, and finite checks exercise examples. No priority claim or change to class obligations.

**The main distinction is now demonstrable on the same laws.** A count on unknown blocks can give a succinct model that is efficiently learned and sampled, even though any mixture of visible pairwise Gibbs laws with fixed positive overlap needs exponentially many labels. A separate matched example rules out estimating that cost from count and triple tables alone.

### Sequential realization

At 17:00 we could join learnable blocks at fixed depth. The [balanced learner](j20-rank-balanced.md) now reaches logarithmic depth. Each iid trajectory permits one fresh suffix at a cut chosen before the draw. Assume a constant upper joint-to-product ratio at each full cut and a constant positive lower bound on the support at the specified balanced splits. [CHECK](j20-check-balanced.md) verified polynomial samples and bit work for reverse learning in ordinary rank, length, alphabet size, inverse whole-word TV error and log inverse failure probability. Forward quantum instruments pay for all persistent memory and replace rank in that cost by two to the nonnegative rank. Logarithmic nonnegative rank therefore suffices in this regime.

The [weighted extension](j20-rank-weighted.md) removes the lower ratio in the author proof. Challenge whether a fixed alignment survives the adaptive weight updates. The [SYNTH example](j20-synth-splits.md) rules out explaining all these exact models by older observable partitions. Its tiny marker can be removed at vanishing TV. A different route remains if likelihood control fails. The [checked equivalence](j20-check-classify.md) asks for Bayes-excess prediction from a sibling suffix alone with an unknown Boolean label on each training original. [Residual validation](j20-check-regression.md) and [short witnesses](j20-synth-witness.md) leave efficient search open. **Keep RANK** on removing the upper bound. A norm estimate requiring inaccessible conditional queries would defeat that implementation.

### Reusable information

| Decision | Change and limits |
|---|---|
| TIMING | For a fixed finite positive-capacity channel and interior request density, [independent review](j20-check-endpoint.md) confirms five reverse prices have the same order near capacity. The power of the forward saving is two, three halves or one according to which tight rows allow output reweighting. Block limits come first. The constants may depend on the channel. [SYNTH](j20-synth-stability.md) tests nearby supports. A [cover mark](j20-timing-inclusion-mark.md) gives proposed exact inclusion near ternary exclusion at all budgets. [Paired replies](j20-check-pairs.md) rule out one posterior extraction. [Ordered labels](j20-timing-inclusion-ordered.md) require prescribed signals. Keep the unrestricted comparison open. |
| COINS | [Joint counts given the margins](j20-check-smoothing.md) remain hidden on average under sublinear communication with positive iid tables. Yet [transitive logarithmic blocks](j20-coins-exchange.md) admit vanishing TV with one sublinear feedback word and one answer bit against limiting TV one quarter for every sublinear one-way redesign with shared seed. The target has product projections on proper subsets. Its full joint law is dependent. Sparse triggers evade the [dense support test](j20-synth-blockorbit.md). [Wide block residues](j20-coins-wide-residues.md) and [phase cancellation](j20-coins-wide-phases.md) leave general observation-dependent fluctuations open. |
| VALUE | The [checked fixed-query support bound](j20-check-direct.md) assumes a consistent word and constant observations. Park arbitrary announced-pair support compression until there is a simultaneous overlap argument after redesign. The [joint redraw obstruction](j20-value-plain-boundary.md) fails that transfer. On one prepared word a single erasure flag can select a second site and increase rate by [more than 3L/6025 minus two bits per site](j20-value-scale.md) at TV 7/25, of order log alphabet with block limit first. [Composition](j20-value-compose.md) and [binary order reversal](j20-value-order.md) concern two words. The adaptive results await review. |

These tests respectively price an initial signal, simulate a full report, and reuse a stored word. A converse for one interface requires an explicit translation before use on another.

### Four collective-variable outcomes

Use one hidden label, unrestricted strengths and graphs, visible pairwise components including limits, and whole-word TV. When a result permits higher-order competitors this is stated below. Count labels separately from the cost of sampling them.

1. **Geometry · MIX.** The [central level](j20-check-level.md) and [growing narrow bands](j20-check-band.md) already force exponential cost on the disjoint pair count. For exact levels, [real disjoint cut rank](j20-mix-minor.md) extends the proposed obstruction under small relative entropy deficit. At fluctuation scale, the [dense profile theorem](j20-mix-dense.md) gives a different prediction for normalized pure quadratic forms of growing stable rank on fair signs. For bounded nonnegative profiles continuous almost everywhere for Gaussian measure with positive integral, the proposed limiting error is distance of the tilted normal to standard Gaussian location mixtures. Strictly above it constant labels suffice. Strictly below it label entropy must be at least order stable rank. At linear stable rank point masses match that exponential order. Sublinear stable rank leaves a gap. The [higher product test](j20-mix-shifts.md) gives an intermediate regime, exponential in the square root of the block count at TV one tenth. Keep testing exact level enforcement uniformly over backgrounds with grouped sums. The uniform base alone cannot certify the worst case.
2. **Decomposition · DEPEND.** Last hour's even-order exception now has a [checked energy boundary](j20-check-energy.md). More generally [the checked summary result](j20-check-summary.md) permits arbitrary tilts of a vector of lower-degree summaries. At fixed degree at least three require linear total squared top coefficients, a linear matching of uniformly strong terms and bounded mean absolute actual singleton log odds. Then log label count plus true summary entropy is at least linear at fixed positive overlap, even against visible laws one degree lower. This applies to a single global residual. [Changing the fitted score with the observed word](j20-depend-shared.md) can defeat exact singleton tests even with a common signed highest term at degree seven and degrees at least nine. Keep the shared-component test across many levels. Retire the inference from those local fits alone.
3. **Computational accessibility · VALUE.** In the [coordinator example](j20-collective-learning.md) and [independent check](j20-check-learning.md), only a partition of dn bits into n blocks of fixed size d at least two is hidden. Take n divisible by two to the d. The prescribed weight either imposes the central all-one count or penalizes squared distance from it by a dyadic factor. The partition uses order n log n bits. For sufficiently large sizes, $`O_d(n^2\log(n/\delta))`$ independent words suffice for recovery with failure probability at most $`\delta`$. Exact integer sampling given the model takes expected polynomial time. At every fixed TV below one, log label cost is linear by the lower bound and point masses. Recovery uses an eventual pair gap. Arbitrary unknown weights, marginal inference and partial data require separate tests.
4. **Identifiability · SYNTH with VALUE and DEPEND.** [Exact matched fourth-order laws](j20-check-matched.md) replace last hour's approximate agreement. The count jointly with each specified triple agrees exactly, yet one law uses bounded pairwise count and the other requires exponentially many even with cubic components at fixed TV strictly between zero and one. The observer sees separate tables. All bits from a common draw would be a stronger protocol. Test a fresh recorded sign mask and its dot product together with Hamming count against both the quartic residual class and arbitrary count weights. Distinguish access to the true all-one block count.

### General representation theorem and pivotal check

At the cutoff both coordinator proposals were **unreviewed**. [Separate level fits](j20-representation.md) at `d839dcee2` lower-bound full cost by the smallest feasible cap per level with free fitted masses. Multiplying that cap by the sum of level enforcement costs gives an upper construction at the combined tolerance. When this sum is polynomial at zero error it decides polynomial feasibility. Reversing two level masses preserves entropy and the residual cap but changes full cost exponentially. So a count of levels and an entropy budget alone cannot serve as the converse.

[One clipped response](j20-representation-test.md) at `55bee6c0e` instead uses one component across all levels. **Supervisor verification.** I reconstructed the finite minimax step and [derived a binomial sampling bound](j20-supervisor-clipping.md) at `4e3d17607`. For a cap of B times the target and k labels, the clipped hull optimum times the expected capped ratio of a binomial count to its mean is achievable. The binomial has k trials with success probability 1/B. Conversely each weighted component preserves at least the smaller of one and B times its weight of its allocated overlap. The total loss is at most $`k/(4B)`$. Uniform weights lose nothing at B equal to k. For a target with masses one quarter and three quarters and the two point masses as components, two arbitrary weights attain overlap one while the clipped hull at B equal to two reaches only seven eighths. [Bentkus, Lemma 4.3](https://arxiv.org/pdf/math/0410159#page=18) covers the endpoint comparison. The overlap allocation and finite family test are separate steps.

I ran [525 scalar cases and 3,375 mixtures](j20-supervisor-clipping.py), including zeros. I also replayed the pinned learning, adaptive scale and higher-product Python controls. At block size six the scaled learning gap changes sign between 1,344 and 1,408 blocks. The adaptive check covered 20,301 budget and 4,851 wrong-output controls. These finite checks cannot establish the asymptotic theorems.

**Keep the target open.** Seek a response bound from a short description, minimizing over a specified budget of summaries. Test it on arbitrary weights on all-one counts of disjoint blocks, with alternating weights as the adverse case. A uniform construction and converse on these laws at the same fixed tolerance would justify a broader class. Requiring enumeration of the visible cube would leave the computational step unresolved. If two laws agree on all allowed observations but have different costs even with tolerance slack, report the attainable range instead of a point estimate.

### Ownership and later returns

At 18:02:16 UTC board revision 2281 had eight distinct unexpired leases with matching checkpoints. RANK, TIMING, MIX, DEPEND, VALUE and COINS held the sequential, inclusion, grouped, sharing, hidden-count and primitive symmetry tests. CHECK held the level comparison, with the clipped test reserved. SYNTH held identifiability. RANK and TIMING had about 145 and 134 minutes of continuous protection across the reset. No routine review cut an active investigation.

**After the pin**, [level verification](j20-check-representation.md) at `a6b1cfbcf` and [clipped verification](j20-check-clipped.md) at `c404bb046` returned separately. CHECK independently obtained the same weight charge and added an exact-threshold obstruction for general compact classes. Its scope does not establish that discontinuity for pairwise laws. [Hidden count learning](j20-value-hidden-count.md), [inference](j20-value-hidden-count-inference.md) and [sign scans](j20-synth-identify.md) also returned. DEPEND accepted the measurement distinction and VALUE used the difference between Hamming and oracle counts. These returns guide staffing and await the next pinned comparison.

At 18:08:56 UTC revision 2285 had 89 returns, eight live owner checkpoints and two ready reserves. RANK and TIMING retain their original owners. MIX holds `j20-mix-grouped`, DEPEND `j20-depend-sharing`. After decisive handbacks COINS took `j20-coins-explicit` on uniform construction, VALUE `j20-value-count-bit` on one noisy observation, CHECK `j20-check-weighted` linked to RANK, and SYNTH `j20-synth-nets` for RANK. The two reserves are `j20-timing-plateau` and `j20-rank-aggregate`. These four addressed successors were issued by this snapshot. The existing host and all eight owners continue.

Two further geometry and decomposition handbacks arrived after this snapshot. The [grouped level proof](j20-mix-grouped.md) and the [type linear program](j20-depend-sharing.md) at `33bdc1065` are author results for the next cutoff. I issued `j20-mix-resolution` for coarsened measurements, `j20-depend-biased` for the missing biased two-bit regime, and `j20-check-sharing` for an independent challenge to full lattice smoothing and the passage from type to word TV. The latter verifies `j20-depend-sharing`.

For SYNTH I proposed intersecting a symmetric body with successively doubled cubes. Approximate half the next point by an old one-eighth net, then the scaled residual by the same net. Twice the sum of the first point and one eighth of the second covers to one thirty-second. Scale retained candidates back and pack at one sixteenth. RANK accepted this test for its new norm. [Lovász and Vempala, Theorem 1.1](https://faculty.cc.gatech.edu/~vempala/papers/start.pdf#page=2) concerns continuous mixing. Explicit finite probes need separate bit and access bounds. This is a transfer to test, with no new learner guarantee. Supervisor reuse searches took several minutes across the interval, estimated without per-owner timers. No duplicate ticket was identified. The independent weight charge was deliberate verification.

At 18:13:15 UTC revision 2291 again had all eight owners checkpointed and three open reserves. CHECK had taken the sharing challenge after [weighted verification](j20-check-weighted.md). RANK accepted the [exact net](j20-synth-nets.md). The remaining three admissions of this audit were `j20-coins-single` after [uniform construction](j20-coins-explicit.md), `j20-synth-noisy` on identification from a noisy count alone, and the reserved `j20-check-decoder` linked to RANK after sharing. The other two reserves remain unchanged. These ten admissions followed separate decisions, without moving an owner on the strength of another investigation’s theorem.

The reset window `information-dec20b-r1` retains the 19:49:40 UTC premise review, 21:49:40 guarantee review, 23:49:40 identification review and December 21 01:49:40 theorem challenge. All admissions including CHECK stop at **03:49:40 UTC December 21**. Review issued work through **05:49:40 UTC**, accounting for late returns.

## 19:00 UTC · What survives a change of observations

**Reviewed through [03654920b313600c5d12bb4d55d2f3bb2b013f50](https://github.com/amcnamara/research-complexity/commit/03654920b313600c5d12bb4d55d2f3bb2b013f50).** The [62 signed commits](https://github.com/amcnamara/research-complexity/compare/2671327545573f63a57149a6c2e25c2804ba3232...03654920b313600c5d12bb4d55d2f3bb2b013f50) since 18:00 extend the reviewed history directly. The [tree](../../graph/research-tree.html) and [Lean search receipt](../search-checkpoints/rebuilds/2026-12-20T190000Z.json) share that endpoint. The change in [program](../../PROGRAM.md) asks which quantities predict the cost of conversion in a new setting. Independent checks below cover the stated implications. The main proofs remain handwritten. Priority and the historical class obligations are unchanged.

### A prediction that survived

For a known partition into pairs, choose a count from an arbitrary unknown histogram and draw a uniform word having that many all-one pairs. Read the indicators through separate binary symmetric devices with known error probabilities $`q_i\lt1/2`$. Hide a fresh uniform cyclic shift on every draw. The [coordinator prediction](j20-sensors.md#a-prediction-for-a-further-test) at `aafc6d78d` was that the product
```math
A=\prod_{i=1}^n(1-2q_i)
```
would still predict polynomial sample feasibility. The [SYNTH result](j20-synth-shifts.md) at `2e73b9c2e` and [independent check](j20-check-shifts.md) at `27017a13f` confirm it. They establish a stronger observation guarantee. Keeping **only the noisy total** suffices. For each task, polynomial samples are possible exactly when the product is at least inverse polynomial eventually.

* Learn the histogram at TV $`1/8`$ with success at least $`2/3`$.
* Generate one fresh visible word at unconditional TV $`1/8`$.
* For any prescribed positive subexponential budget of pairwise labels, distinguish optimal whole-word TV at most $`1/8`$ from at least $`3/8`$ with success at least $`2/3`$.

Independent devices multiply parity attenuation. Aligned readings can be shifted and summed for free. From a fitted histogram, lifting uniformly on each shell preserves TV, and applying the device channel contracts it. These operations give a fresh experiment. They do not reconstruct the original indicators. For a sequence of independent reuses of an approximate law the sum of the individual conditional TV errors is a bound. Learning and generation have polynomial bit implementations for polynomial-length rational inputs under the product promise, with expected time for exact rational draws. Optimizing representation cost still has unrestricted time.

**Pivotal check.** I traced the converse independently. On the fair indicator cube compare the uniform law with its restriction to even parity. Their clean histogram TV is one half. The noisy likelihood against fair is one plus $A$ times parity even after shifting, since parity ignores order. On $M$ independent words the chi-square divergence is $`(1+A^2)^M-1`$. Thus even a simulator at TV $`1/8`$ needs $`\Omega(A^{-2})`$ samples by contraction. The representation test also needs the [checked pair obstruction](j20-check-biased.md) for alternating counts. For the upper bound, CHECK used absolute coefficient control and missing sites in random powers. The near-blind example has poles between grid points, so simply inverting on an untrimmed unit disk fails. I replayed the pinned SYNTH and CHECK Python files and both Lean files at trust zero. They cover 82 cyclic experiments, 336 projected powers, 512 shifted likelihoods, four pole examples and nine scalar declarations with standard axioms.

**Boundaries.** The [aligned comparison](j20-check-sensors.md) permits classical or quantum devices independent given a public setting. Its mean product determines polynomial feasibility. Even equal distance vectors allow a weak flip to require more samples than an erasure. The [repetition comparison](j20-synth-repeats.md) uses new noise on the same indicators, changing the polynomial threshold from order $`\log n`$ aligned repeats to order $`n/\log n`$ anonymous totals at fixed crossover. DEPEND adopted this only for the all-one histogram class. The supervisor suggested the packet comparison and phase inversion. The [single noisy count](j20-synth-noisy.md) and [signed scan](j20-synth-identify.md) show why specifying the count and the measurement matters. A signed scan with Hamming count brackets costs with shifted tolerances for bounded quartic coefficients, yet alternating hidden counts can evade many scans. VALUE and DEPEND retained the distinction between the true block count and Hamming weight.

### Sequential realization

At 18:00 logarithmic recursion needed likelihood bounds on two sides. [Weighted verification](j20-check-weighted.md) removes the lower bound while retaining polynomial dependence on ordinary rank for reverse learning. [Exact decoding](j20-check-decoder.md) removes both bounds, now at polynomial cost in $`2^r`$, length, alphabet size, inverse accuracy and log inverse failure probability. Ordinary full-cut rank $r$ gives the reverse learner. Nonnegative full-cut rank gives paid rational forward quantum generation. One independent additional suffix at a predetermined cut on each original suffices. RANK used [SYNTH’s finite net](j20-synth-nets.md). No chosen histories or supplied factors are needed.

**Why approximation is different.** [Linked records](j20-rank-linked.md) exhibit hidden rank-three fits with vanishing sum of cut errors. Bounded expectations on small linear batches still require exponentially many queries in the construction parameter, while raw data on that family support polynomial training. The [erasure reduction](j20-rank-erasure.md) uses [exact rational conditioning](j20-synth-condition.md) supplied by SYNTH to extract a model for missing terminal labels. Passive access suffices for that implication when input continuations are publicly available. [Recognition to generation](j20-rank-tests.md) gives a further conditional result for fixed ordinary rank. With sum of cut errors $U$ and a global evaluator within TV $`\gamma`$, it gives one paid classical model within $`2\gamma+46U+\xi`$ for arbitrary positive slack $`\xi`$. At this cutoff the reduction awaited review. An efficient test separating an arbitrary candidate from the unknown law remains missing. Keep RANK on how the access needed changes with more continuations. A lower bound confined to expectations cannot close the raw-sample question.

### Reusable information

* **TIMING.** At 18:00 the orders near capacity did not decide conversion. For the same worst-pair whole requested report with Bob first, public randomness and fixed density, [binary verification](j20-check-binary.md) finds a robust strict gap even on positive binary channels. At small fixed overlap the receiver reverse cost after normalization can exceed the reverse wire rate at matched forward budget. The direction matters. This permits [receiver-to-wire inclusion](j20-timing-inclusion-uniform.md) at sufficiently small overlap simultaneously over forward budgets under a unique positive capacity prior, including binary inputs or outputs. [Default output](j20-timing-inclusion-column.md) and [blank input](j20-timing-inclusion-blank.md) give equality regimes. The [prior comparison](j20-timing-inclusion-gap.md) and [uniform additive limit](j20-timing-inclusion-profiles.md) rule out inferring a uniform ratio from additive convergence. Keep the general inclusion question.
* **COINS.** The [one-input construction](j20-coins-single.md) gives efficient exact simulation by sublinear feedback and one reply bit versus limiting one-way TV one quarter, despite triple transitivity. The extra output tag matters to the construction. With the same ternary observation and reference, vanishing joint input-report TV, exact proper projections and free seed, [conditional symmetry](j20-coins-untagged.md) makes sublinear conversation equivalent to two forward bits. COINS used [SYNTH’s one-party choice](j20-synth-directions.md) with roles reversed. Arbitrarily growing advice can invalidate that selection argument. [Dense tests](j20-coins-untagged-tensor.md) require diffuse slices and short menus. [First-degree necessity](j20-coins-untagged-derivative.md) removes the description hypothesis there. Higher levels with unrestricted input dependence are the live test.
* **VALUE.** For hidden blocks of fixed size and arbitrary all-one histogram, the [pair criterion](j20-value-signals.md) tests individual expectation queries and short replies. [Grouping](j20-value-batches.md) preserves it through half as many records as blocks, but equal scores can give different costs at larger linear sizes. VALUE used the linked-record comparison after the 18:30 handoff. At fixed TV $`1/16`$, success $`3/4`$ and a constant reading channel, [total communication](j20-value-total-interleaved.md) costs $`\Theta(n^2\log n)`$ bits through a small multiple of $`n\log n`$ words per observer even with revisits. At a large multiple [parallel single-bit reports](j20-value-offline.md) suffice at $`\Theta(n\log n)`$ total. Local fitting can take exponential time. At $n$ words the hard [individual cap](j20-value-total.md) has linear order. Forwarding one word already answered my initial subquadratic probe. The corrected question was whether sublinear communication suffices. Test weaker biases separately. These are costs of learning one joint law, with no implied converse for report-only coding.

### General representation theorem and four outcomes

Use visible pairwise Gibbs components in closure, arbitrary edges and strengths, one hidden label, and whole-word TV. Both 18:00 proposals now have independent checks. [Separate fits](j20-check-representation.md) need freedom to move level masses. Confining every component to a level can turn a single label into exponentially many. [Clipping](j20-check-clipped.md) prices sharing up to tolerance slack. My [finite sampling comparison](j20-supervisor-clipping.md) and CHECK independently obtained the weight charge. [One common list](j20-check-transfer.md) transfers the factorization to one-way private communication with $`\lceil\log_2 k\rceil`$ bits or a single prescribed-prefix memory cut with $k$ states. Mean row TV uses the specified prefix prior. Worst-row control includes unreachable rows only if explicitly required. Composition needs compatible decoders and the right intermediate marginal. This equivalence alone does not select a summary or produce a generator across many cuts.

1. **Geometry · MIX.** For $m$ pairs of groups of $r$ fair signs, let $T$ be the sum of paired products of group sums. Both parameters diverge. If $`1\le w=o(r\sqrt m)`$, the [checked band law](j20-check-resolution.md) for conditioning on $`|T|\le w`$ gives log label count asymptotic to $`m\log\min(\sqrt r,r\sqrt m/w)`$ at any fixed TV strictly between zero and one. Worst restricted quadratic backgrounds retain $`m\log r`$ even through the fluctuation scale. [Mean drift](j20-mix-background-drift.md) is an additional predictor under weak signed interactions.
2. **Residual decomposition · DEPEND.** The explicit summary is the fixed-block histogram, describable in logarithmically many bits at fixed block size. The rational type programs now cover [arbitrary all-one weights](j20-check-sharing.md), [all pair histograms](j20-check-biased.md) and [interior full histograms](j20-check-interior.md) uniform conditional on type. Sublinear exception budget with vanishing tolerance slack is equivalent to subexponentially many labels with that slack. A persistent gap forces exponential cost, matched in order by point masses. Feasible interior pairs need at most cubic count up to vanishing slack. [Small iid biases](j20-depend-sharing.md) give author bounds of order $`n|h|`$ on log count when $`n^{-1/2}\ll|h|\ll1`$ at fixed order at least three. For a single exact interior type, [affine defect](j20-check-cycle.md) forces exponential cost even without rectangle exchanges. The [sparse extension](j20-depend-support.md) still needs integer generation for its general histogram comparison.
3. **Computation · MIX and VALUE.** On the same grouped bands with zero-field spectral width at most $`1/64`$, [a rational matrix](j20-mix-simulate.md) supports polynomial sampling via tilted proposals. With unknown interactions, one labeled pair per fresh unconditioned word costs [fourth power](j20-mix-physical.md) in the number of signs at fixed accuracy and confidence, versus [fifth power](j20-mix-learn.md) for arbitrary two-word restrictions at small fixed error. The fourth-power forecast preceded the test. Both rates still need independent review at the cutoff. Separately, [hidden counts](j20-value-hidden-count.md) have optimal order $`n\log n`$ full samples at fixed accuracy. [Cylinder inference](j20-value-hidden-count-inference.md) from the supplied partition and weights is efficient. Unknown unrestricted weights still lack a general polynomial-time learner from raw words.
4. **Identifiability · SYNTH and CHECK.** The product prediction above resolves the polynomial-sample boundary for the stated known-pair measurements. The [matched fourth-order tables](j20-check-matched.md) still admit the full range of limiting clipped responses under the corresponding count and triple protocol. A price decision with a gap does not imply recovery at an exact threshold. SYNTH next tests VALUE’s missing efficient public comparison of two separately fitted laws accessed through prefixes. Uptake pending.

**Decision.** Keep the six investigations separate. For the general theorem, a useful extension would characterize broad interior mixtures along a chordless cycle at the correct fluctuation scale. If different whole-word prices persist for equal allowed summaries even with slack, replace a point forecast by an attainable range. The present finite programs neither minimize over a budgeted class of summaries nor decide every intermediate scale or equality case. A full enumeration of unconstrained responses would leave that operation open.

### Audit work and later evidence

**Outside the pinned range.** My [common-setting test](j20-supervisor-flag.md) at `1f9f69bb0` draws the clean channel with probability $`1/(n+1)`$ and otherwise applies independent quarter flips. The device law is known. Reporting which setting was used permits polynomial sampling. Hiding it gives the proposed leading order $`\log_2 M\sim(\log_2 n)^2`$ for histogram learning and unconditional fresh simulation even from full aligned noisy vectors. A signed difference annihilates the first degrees. A geometric sum of attenuated copies cancels the intermediate output scales while one separated input shell keeps large mass. The reverse estimate uses smoothing of the noisy channel followed by a Hilbert norm bound. This hand proof with 104 signed telescopes and 228 exact inverse and smoothing columns awaits independent review. The representation decision remains open in this variant. This is a limit on extending the product criterion to an unobserved random setting, distinct from losing the order of fixed devices.

I replayed the [decoder](j20-check-decoder.py), [shared list](j20-check-transfer.py), [binary prices](j20-check-binary.py), [interior histogram](j20-check-interior.py), [affine defect](j20-check-cycle.py), [physical restrictions](j20-mix-physical.py) and [interleaved total](j20-value-total-interleaved.py) controls from the same pinned archive as the shift checks. [Polyanskiy, Suresh and Wu, Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) uses fixed noise and atom accuracy. [Dagan and Shamir, Theorem 4](https://proceedings.mlr.press/v75/dagan18a/dagan18a.pdf#page=7) requires shrinking relative bias and a product condition. It does not supply the constant-separation revisit bound. Reuse scans and checking the closest hypotheses occupied roughly three minutes of supervisor time, estimated across the audit. I found no duplicative assignment. I count the clipped weight comparison once. CHECK used a distinct derivation.

The [recognition check](j20-check-tests.md) at `94bbb9d89` and [revisit check](j20-check-total.md) at `a05e63101` arrived later. They confirm those two implications within scope. Also later are the [one-cut grouped result](j20-mix-memory.md), [moving cycle weights](j20-depend-cycle-law.md), [second-degree test](j20-coins-untagged-packing.md), [minimum forward budget](j20-timing-inclusion-minimum.md), [repeat reduction](j20-rank-fixed-repeats.md) and [weak signal argument](j20-value-weak.md). They inform assignments, with their proof comparisons reserved for the next cutoff.

**Operations.** The tree captured all eight checkpointed owners at 19:05 UTC, revision 2327. After handbacks the seven admissions during the audit were CHECK on the interleaved total, physical questions and erasure derivatives, MIX on one generator across all cuts and then [individual sign emissions](j20-mix-consistent.md), RANK on passive access to unknown inputs, and VALUE on the group size where communication changes for weak signals. The linked reviews each have their own parent. No existing investigation was displaced. SYNTH serves VALUE on the prefix oracle question. The next synthesis returns to identifiability for DEPEND. All new scopes carry the GitHub math convention.

The current clock is `information-dec20b-r1`. Keep the 19:49:40 UTC premise comparison and the 21:49:40 guarantee review, then the identification and theorem challenges at 23:49:40 and 01:49:40. Admissions including reviews stop at **03:49:40 UTC on December 21**. Review issued work through **05:49:40 UTC** and retain late returns.

## 20:00 UTC · What separate ranks miss

**Reviewed through [8bc56f821b6a37252b4c660b7ba0d4c81d9124bf](https://github.com/amcnamara/research-complexity/commit/8bc56f821b6a37252b4c660b7ba0d4c81d9124bf).** The [54 signed commits](https://github.com/amcnamara/research-complexity/compare/03654920b313600c5d12bb4d55d2f3bb2b013f50...8bc56f821b6a37252b4c660b7ba0d4c81d9124bf) directly extend the previous endpoint. The [research tree](../../graph/research-tree.html) and [search receipt](../search-checkpoints/rebuilds/2026-12-20T200000Z.json) stop there. The strongest external case is one proposed separation answering three exact comparisons. The strongest reason for caution is that its entire probability law approaches an easy product in total variation. Later proof review and resource tests are dated separately below.

### Exact representation and a hostile control

[Glasser et al., Proposition 3 and Table 3](https://arxiv.org/pdf/1907.03741v2#page=7) require growing binary tensors with constant source rank and diverging target rank. A complex Born train squares the modulus of one amplitude. A purification sums squares over local hidden indices. In the [coordinator proof](j20-bertini.md) the weight of a binary word with $k$ ones is proportional to $`1+2^{-k}+3^{-k}`$. Three product paths suffice in one nonnegative train. Copying each path index into a hidden local flag permits both real and complex purification with bond at most three. At a middle cut, one word of each weight on each side gives the matrix

```math
 M_{ij}=1+2^{-(i+j)}+3^{-(i+j)} .
```

Every phase choice for this square-root matrix would have to fit the same Born bond bound. Compactness turns a uniform bound into a single infinite lift. Here is where I tested the hand argument.

1. A polynomial on the two base coordinates restricts to a sum of distinct geometric sequences. The largest surviving base precludes infinitely many zeros. Thus even a sparse infinite selection is dense in the algebraic sense. A component of the closure of the lifted real rows that meets the rows densely projects dominantly and is preserved by conjugation. One may discard all intersections with other components before using density.
2. On the smooth locus with surjective projection differential the nonempty fibers all have dimension two less than the component. This restriction is needed for [Poonen and Slavov, Theorem 1.5 and Example 1.6](https://arxiv.org/pdf/2001.08672#page=2). The bad lines lie in a set of dimension at most one in the dual plane. The actual column lines are dense there, so one has nonempty irreducible inverse image. Conjugate factors of its equation would both vanish on that inverse image. Their product then has zero differential there, contradicting surjectivity. The fragile step for a specialist to challenge is retaining a conjugation-stable open set with equal fiber dimensions while still reaching actual column lines.

**Independent adverse test.** [Six-point determinant control](j20-supervisor-conic.md) excludes complex amplitudes of rank two on six selected weights. Replacing the denominator three by four preserves ordinary and nonnegative rank three while permitting an exact two-path amplitude. I checked all 210 six-index subsets of the first ten indices for both bases. The coordinator script passed 93,660 entry checks. These finite checks isolate the role of the geometric hypothesis. They cannot establish divergence.

### Three objectives at the two-hour comparison

**Sequential realization.** At 19:00 the outstanding conversion was from separate small fits to an updating memory. With one ordered sequence of paired groups, [one cut](j20-mix-memory.md) and [one consistent generator](j20-check-consistent.md) agree to leading order in log width when a linear fraction of pairs are open at the peak. Whole groups are emitted in one step. For individual signs, [the checked endpoint argument](j20-check-stream.md) gives examples with $`\Theta(m\log m)`$ bits at the most expensive separate cut and $`\Omega(m^2)`$ bits for one generator, at fixed whole-word TV and very large group length. A [single positive approximation](j20-check-phase.md) even admits a common bound on every exact split rank while classical generation needs unbounded width. Quantum phase registers suffice at bounded dimension with a free clock and horizon-dependent tables. Persistent control counts in each model.

A cleaner transfer uses [two fixed rational instruments](j20-check-rotation.md). Each sign rotates a two-dimensional register, then one terminal instrument reads it. A triangle factors every bipartition with three nonnegative terms. Classical width $W$ with $`W^2=o(\log n)`$ has optimal limiting TV $`1/(2\pi)`$ even with time-dependent transitions and arbitrary prefix distortion. Independent repetitions reset the quantum state. Classical conditional affinity losses multiply because the bound is uniform over incoming states. This tests the ability to **update** a representation. It gives no exponential width lower bound. A [stationary proposal](j20-mix-stationary.md) uses observed random resets. My [moving polygon test](j20-supervisor-polygons.md) extends the fixed-width obstruction from a single invariant cone to changing time and horizon. Both stationary arguments await independent review.

RANK's [Gaussian mixture test](j20-rank-gaussian.md) predicts how much error survives bounded memory. For a supplied angle approaching a rational multiple of $`\pi`$, the [resonance test](j20-rank-resonance.md) identifies offsets $`o(1/\sqrt n)`$ as the regime permitting bounded width at every fixed positive tolerance. This remains a hand result. The [earlier evaluator check](j20-check-tests.md) charges a single global TV error once, conditional on suitable test access. No unconditional learning conclusion follows. Two later learning-related scopes were administratively retired without a proof verdict. This review draws no conclusion from them.

**Reusable information.** Three costs changed independently.

* COINS checked when a short conversation can be replaced by one private message. For fair inputs, fixed positive crossover below half, half erasure, bounded relative density and exact proper projections, [the panel criterion](j20-check-panel.md) requires vanishing missed weighted Fourier mass on a sublinear input-selected set. The resulting joint input-report TV is at most half the square root of that mass. [Adaptive variance](j20-check-variance.md) protects the converse. Bob's actual observation is integrated out. With full permutation symmetry, [the moving-bias test](j20-check-bias.md) gives existence of a nonvanishing perturbation at sublinear cost exactly when $`n|p-1/2|`$ stays bounded. It does not classify every asymmetric law.
* TIMING's [fourteen-note argument](j20-timing-inclusion-all.md) gives a single positive overlap threshold for each fixed channel and interior density, uniform in both budgets. Below it, dividing both receiver rates by the required overlap suffices for two worst-path message caps. The [linked flags](j20-timing-inclusion-ladder.md) defeat a shortcut through the independent price. The full chain has author replays only. Larger overlaps remain open. Repeating a prescribed transcript can lose overlap across copies.
* VALUE's [checked comparison](j20-check-total.md) charges all reply bits, including revisits. With constant signal the cost falls from $`\Theta(n^2\log n)`$ to $`\Theta(n\log n)`$ across constant multiples of the local identification sample size. [Weak signals](j20-value-crossover.md) and [shared records](j20-value-overlap.md) give distinct extensions. With two bits per block, [quadratic replies](j20-value-quadratic.md) from independent pools cost $`2^{\Theta(n)}`$ bits under a sufficiently small linear per-pool cap, while $`2n`$ replies per pool permit polynomial forwarding. This is an author claim about physical replies with free local computation. The [residual rank test](j20-value-quadratic-ranks.md) leaves unrestricted reuse unresolved.

**Synthesis transfer.** VALUE accepted the scope of SYNTH's [prefix obstruction](j20-synth-sketch.md), independently [checked](j20-check-sketch.md) against [Bavarian et al., Theorem 1.2](https://arxiv.org/pdf/1612.01041v3). Abstract access to both complete descriptions permits a common-randomness comparison. Separate adaptive next-bit queries and own samples cannot implement constant-factor disagreement on every input pair with additive $`n^{-10}`$ in polynomial worst-case queries. VALUE is testing two fixed TV ranges separately. Neither an exponential query rate nor a lower bound on succinct fitted models follows from this transfer.

### Collective-variable representations

**Geometry · MIX.** Stable rank alone fails. The [two-scale test](j20-mix-anisotropic.md) uses $`m=m_1+m_2`$ pairs of groups of $r$ signs, class weights $a_j$ and a band of half-width $w$ on the weighted sum of paired products. For zero attainable on both class lattices and both class sizes and $r$ diverging, define

```math
 S_j=a_j r\sqrt{m_j},\qquad L=\sum_{j=1}^2 m_j\log\min\{\sqrt r,\max\{1,S_j/w\}\}.
```

When $`L/m\to\infty`$, the proposed upper and lower bounds give $`\log K_\epsilon\sim L`$ at each fixed whole-word TV tolerance strictly between zero and one. The comparator is one mixture of visible quadratic laws with arbitrary strengths and one hidden label, allowing closure. Independent centered rounding errors add in variance. The converse handles a single joint band. The fresh prediction was that the two resolutions share a squared-error budget. In the adverse example $`r=w=m^2`$, matching rank, operator norm, variance and stable rank permits log counts asymptotic to $`2\log m`$ or $`(m/2)\log\log m`$. The smaller case uses a separate shell estimate. The large case is exponential in group count, subexponential in visible length. Both permit exact polynomial expected bit time sampling by integer tables. Independent verification of the extension remains open.

**Residual dependence · DEPEND.** Exact balanced types on the six-cycle already cost exponentially many labels. The new question is which *mixtures* of types admit a common small menu. [Packet flatness](j20-depend-cycle-law.md) excludes rapid oscillation but admits a Gaussian narrower than the proposed tilt hull. [Pinning and a Stein identity](j20-depend-cycle-law-stein.md), [affine reports](j20-depend-cycle-law-affine.md) and [noisy summaries](j20-depend-cycle-law-gauss.md) give separate restricted converses. On the balanced fiber the proposed distance to the convex hull of conditional tilts prices subexponential menus up to vanishing TV slack under the stated budgets. These include sublinear information in a specified noisy affine report, or bounded operator norm after allowing class totals on a sublinear partition. An arbitrarily strong dense competitor with an informative signature remains a test.

**Accessibility · MIX and CHECK.** With one labelled pair per fresh unconditioned word, the [independent review](j20-check-physical.md) confirms $`\Theta_\epsilon(N^4)`$ readings for a reusable sampler for grouped restrictions at confidence two thirds. The lower bound holds for one known grouped query. This assumes the specified weak spectral width, zero fields and fixed TV. The [broader comparison](j20-mix-learn.md) charges $`\Theta_\epsilon(N^5)`$ for simultaneous arbitrary two-word restrictions at small fixed error. The same labelled experiment has different cost because the allowed future requests change. The algorithms do not provide a general exact inference method. No training benefit is inferred from the two-scale sampler with supplied parameters.

**Identifiability · SYNTH to DEPEND.** With independent known symmetric devices, [one total](j20-check-shifts.md) retained the polynomial threshold at 19:00. My [common-setting test](j20-supervisor-flag.md) is a retrospective counterexample to dropping the public setting. Each word is clean with probability $`1/(n+1)`$ and otherwise undergoes independent quarter flips. Posting the flag permits polynomial learning by retaining clean words. Hiding it gives $`\log_2 M\sim(\log_2 n)^2`$ samples for histogram fitting and fresh simulation at TV one eighth under conditional uniformity. I replayed 104 signed telescopes and 228 inverse and smoothing columns. Independent review and the representation-price decision remain open. SYNTH separately predicted survival for unequal asymmetric devices with positive directional contrast. Its reported failure near half error and proposed uniform-gap repair await publication and DEPEND uptake. The earlier [count and each triple](j20-check-matched.md) remain insufficient.

**General theorem.** The [checked level argument](j20-check-representation.md) still bounds the cost below by a per-level cap and above by that cap times the sum of enforcement costs at the combined error. Polynomial exact enforcement settles polynomial feasibility in its scope. The new matching examples do not select a short summary or give a shared-label converse for arbitrary levels at the same tolerance. Keep geometry and residual dependence independent. A useful positive test would derive the tilt comparison for unrestricted dense six-cycle proposals. A high-entropy component beating that comparison would redirect the search to the additional statistic it exploits. No historical class obligation changed.

### External review and later returns

These handbacks came **after** the pinned endpoint. They will enter the cumulative graph at the next cutoff. The [external decision record](../2026-12-20-external-benchmarks.md) at `679fa4ca9` retains the current clock.

* **Published question.** [CHECK](j20-check-bertini.md) at `dce067dd6` independently reconstructed the exact comparison, using an alternative localization and a restriction argument for eventual constant purification ranks. I verified its signature and replayed 4,092 words, 36 minors and 128 degenerate points. Compactness, geometry and rank transfer remain hand proofs. TIMING is checking cited and later work separately. Results for real squares alone leave arbitrary complex phases unresolved. No priority claim. The [fixed-error RANK test](j20-rank-born-tv.md) at `2318330e2` uses a different width-two block family. A bounded marginal represented by a sum of squared amplitudes need not be a bounded single amplitude. [Independent review](j20-check-born-tv.md) at `46b49598f` confirms the later hand proof. Exact width two in the supplied nonnegative train and both purifications suffices. Against every fixed complex Born width, overlap decays exponentially in length in the given order and at least exponentially in its square root even under reordering. I replayed 2,044 cells, 40,320 orders and 1,536 suffix checks. This supports a stronger result on the same external question. It gives no exponential lower bound on required width. TIMING reports no prior match among the statements checked so far. The exact theorem itself supplies no approximation result.
* **Resource comparison.** The [decoder control](j20-external-controls.md) costs two unrestricted messages versus exponentially many seed-message pairs when the entire output law at each choice must be quadratic. This prices choices. Without shared randomness the corresponding bit costs are one and linear. The [single-sign comparison](j20-mix-anisotropic-length.md) at `02724a498` reports polynomial versus exponential labels in visible length, beyond the growing-group proof. MIX is testing exact containment against [Montúfar, Problem 1](https://arxiv.org/pdf/1008.0204v4#page=1) for this family only. A rare endpoint would have to survive the allowed TV leakage to yield a robust converse.
* **External application.** The [nonexchangeable readout control](j20-external-controls.md) challenges interpreting an anonymous total as sufficient without conditional uniformity. The evidence does not yet establish an improvement over an existing measurement protocol or a better fit to population data.

**Decision.** Preserve the exact comparison and prioritize independent falsification of the stationary extension. A primary publication already implying the exact comparison would change its novelty assessment. Any failure of amplification would leave the geometric proof intact. Broad unification and further investment require a separate external judgment. No automatic extension.

### Operations

The accepting board held eight matched live checkpoints and three open reserves at 20:00:24 UTC. The 20:02 dashboard captured seven active families while CHECK was between the exact result and the next challenge. The 19:15 reserve stood at four. At 19:30 the alignment scan changed no live test. At 19:45 six additions took the reserve from two to eight. Later handbacks used the same owners. RANK returned after the new proof and is between assignments. The 20:00 admission changes include `j20-check-born-tv` linked to `j20-rank-born-tv` and `j20-mix-containment` after the two-scale result. I verified the [nine-state construction](j20-bertini-source.md) at `74c954216` and reduced the exact example to [three stationary states](j20-supervisor-conic.md). CHECK received `j20-check-ratio` for the separate [stationary approximation test](j20-ratio.md) after the fixed-error review. The independent review, publication-status search and fixed-error test have different decisions. SYNTH resumed the same lease after a delivery interruption and renewed its checkpoint. The board remained open. All clock times here are UTC.

I estimate about five minutes of active reuse and scope checks across the hour and this review, including the Glasser definitions, the hyperplane theorem, earlier stationary arguments and the exact mixture comparison. No new duplicate proof assignment was found. The generic classical-width separation follows by amplification from earlier examples and is discounted. The unmatched timing plateau was parked. Stability, rare-letter and hidden-price reserves need an external match before activation. The reset two-hour comparison preserves independent hypotheses and their first counterexamples. The next comparison at 21:49:40 is between constructions and converses under matching assumptions. Admissions including reviews end December 21 at 03:49:40, with soft review at 05:49:40 and late handbacks allowed.

## 21:00 UTC · What survives aggregation

**Reviewed through [68ea1ea683835e135afe85d373c84e9dffaa5fc1](https://github.com/amcnamara/research-complexity/commit/68ea1ea683835e135afe85d373c84e9dffaa5fc1).** The [45 signed commits](https://github.com/amcnamara/research-complexity/compare/8bc56f821b6a37252b4c660b7ba0d4c81d9124bf...68ea1ea683835e135afe85d373c84e9dffaa5fc1) since 20:00 changed 153 files. The [tree](../../graph/research-tree.html) and [Lean search receipt](../search-checkpoints/rebuilds/2026-12-20T210000Z.json) use this endpoint. The dashboard records ownership at rebuild time. Later confirmations are identified below.

**Decision.** Keep the tensor conversion as the lead external test. At fixed error, independent nonnegative cut descriptions of bounded rank admit one real amplitude of polylogarithmic width. A bounded local purification can require more than every polylogarithmic width, even allowing complex amplitudes. For collective variables, the previous hour's main missing step now has a hand proof for one balanced support. A finite linear program determines the limiting error there. These results leave the [general theorem](../../PROGRAM.md#general-representation-theorem) open.

### Sequential realization

A Born train assigns a word the squared modulus of one amplitude. A purification sums those squares over unobserved local indices. The distinction matters even for binary words and whole-word total variation (TV).

* **Published question.** [Glasser et al., Table 3 and end of §4](https://arxiv.org/pdf/1907.03741v2#page=7) pose three exact comparisons and ask about approximation without specifying this metric. Count the three starred cases once. [CHECK](j20-check-bertini.md) confirmed the [geometric proof](j20-bertini.md) via independent localization and rank transfer. [TIMING](j20-timing-glasser.md) found the sufficient matrix reduction already in the supplement. The missing step was divergence for arbitrary complex phases. Its screen covered 337 citing records with selective full-text inspection. No matching resolution surfaced in the statements checked. Priority remains open.
* **Against fixed width.** The [conic control](j20-supervisor-conic.md) preserves nonnegative rank three while permitting two complex paths. The [nine-state source](j20-bertini-source.md) tests exact stationarity. A different [width-two construction](j20-check-born-tv.md) has overlap at most $`\exp(-c_W N)`$ against fixed complex width $W$ in the supplied order and $`\exp(-c_W\sqrt N)`$ even allowing permutations. The [stationary comparison](j20-check-ratio.md) now passes the independent readout test for a strictly positive mixing two-state source in chronological order. It allows time- and horizon-dependent proposals. The [ratio proof](j20-ratio.md) goes beyond homogeneous exact realization. Exponential loss of overlap at each fixed width gives no exponential width rate.
* **Construction.** If each ordered split fits a nonnegative rank $r$ probability table to whole-law error $`\alpha_t`$, the [separate-cut construction](j20-rank-born-upper.md) attains $`\varepsilon+\sqrt{2\sum_t\alpha_t}`$ with real bond $`O_r((1+\log(N/\varepsilon))^{2r-2})`$. Thus at exact rank two the fixed-error bond can diverge yet stays within a squared logarithm. [SYNTH](j20-synth-compile.md) converted the square-root approximation into a [checked algorithm](j20-check-compile.md) for explicitly listed rational nonnegative transitions at fixed width. Bit time is polynomial in expanded input length and log inverse tolerance. TV uses a rational unit train. Forward KL uses tighter precision, one extra state and a partition function. Training from samples remains a separate operation.
* **Failure of the extension.** [Four terminal flags](j20-check-purification.md) at real width 32 force exponential scalar width at the stated exponential precision but allow bounded width at fixed error. Quaternion multiplication prevents a direct repetition proof. The [new block](j20-rank-fixed-puri.md) at `a4489ee50` uses discarded flags throughout. [SYNTH's two disjoint paths](j20-synth-path-stability.md) force a single multilinear response to store an exponentially large cross Gram matrix at the required precision. RANK used this test inside the analytic argument. Along an unbounded sequence of lengths the resulting real width 72 family has TV tending to one against scalar complex width $`2^{a(\log_2 N)^{1/6}}`$ for a positive constant $a$ in the supplied order. This establishes a superpolylogarithmic obstruction subject to the block proof. A polynomial lower bound and the same result under permutations remain unresolved.

**Pivotal verification.** My [unfinished-block test](j20-supervisor-prefix.md) at `5aaebf441` after cutoff conditions on the observed past and keeps the suffix Gram matrix. A scalar replacement fails even on a determinant-five example. The finite checks used 2,401 incoming vectors and 197 adjacent stage budgets. Granting RANK's terminal-vector assertion, the argument yields a single consistent process at all prefix lengths with an extra bounded final flag, allowing horizon-dependent final cores. The later [independent review](j20-check-fixed-puri.md) at `49fb89823` confirms the block argument via displacement from a variational minimum and simultaneous path probes. The harmonic estimates and repeated transport remain hand proofs. The strongest reason for caution under the [external standard](../2026-12-20-external-benchmarks.md) is the gap between this model-specific conversion and a general law of representation or learning.

### Reusable information

**VALUE.** At TV at most 0.01 versus at least 0.5 each side outputs a bit with disagreement at most 0.16 versus at least 0.24. The [adaptive construction](j20-value-coarse.md) uses $`\exp(O(\log^{3/2}(n+1)))`$ exact next-bit queries per side, public coins and free local computation. [Endpoint overlap](j20-check-coarse.md) independently confirms the cap. Irrevocable parallel paths need $`\exp(\Omega(\sqrt{n/\log n}))`$ candidates, even with the current block supplied. This rules out an unrestricted stretched-exponential query lower bound of that size. The [rounding obstruction](j20-value-coarse-rounding.md) only blocks independent unbiased calls under bounded accumulated score inflation. Park that method. Reopen for shared-prefix reuse or selective continuation. General polynomial query cost is open.

**COINS and TIMING.** The [asymmetric drift test](j20-coins-asymmetric.md) requires exponential weight in the drift scale for restricted proper products. [Ordered unitary products](j20-coins-asymmetric-matrix.md) extend the restriction. [Split cuts](j20-coins-asymmetric-orders.md) defeat a universal common-order reduction. The unrestricted communication converse and the [larger-overlap channel problem](j20-timing-inclusion-all.md) remain open. The [restricted decoder control](j20-external-controls.md) prices seed-message choices. With no shared randomness, exponentially many choices cost linearly many address bits.

**Structural consequence.** [Selectable trees](j20-coins-tree-menu.md) give quadratic exact size with $n$ trees versus exponential size with at most $n/2$ at TV $1/16$ for the specified family. At polynomial size the error is half the bias times the omitted selector mass up to exponentially small error. The later [review](j20-check-tree-menu.md) at `150c9e996` splits common probability mass across products, even with different cuts. [Zhao et al., Theorem A.4](https://arxiv.org/pdf/2605.12940#page=16) assumes the exact incompatibility. With two normalized equal-weight branches its displayed sum $F$ has mass two, so the comparison uses $F/2$. This prices nonnegative circuit structure. It gives no wire lower bound.

### Collective variables and the general theorem

**1. Geometry.** [Equal rank, variance, operator norm and width](j20-mix-anisotropic-length.md) admit polynomial versus exponential visible pairwise label counts at fixed TV in the physical length. Both examples have efficient exact samplers. For the easier positive family put $`k=\lfloor\log_2 m\rfloor`$ and $`b=2\varphi(k)/k`$ with standard normal density $`\varphi`$. [Rare fibers](j20-mix-containment.md) and [independent pooling](j20-check-containment.md) give a worst-case exponential count below $`(1-\delta)b`$ including exact representation, and polynomial above $`(1+\delta)b`$ for fixed positive relative slack. Every inverse polynomial tolerance lies on the easy side eventually. The fine window and a criterion uniform over quadratic backgrounds remain open.

[Universal positive mixtures](j20-check-universal.md) use $`\Theta_k(2^N/N^k)`$ components at fixed binary degree $`k\ge2`$. [Binary restricted Boltzmann machines](j20-check-rbm.md) use $`\Theta(2^N/N)`$ hidden units for universality, including finite exact positive interpolation. The [mixture](j20-mix-universal.md) and [hidden-layer](j20-mix-rbm.md) arguments build on facial and covering results. Approximation in the latter already follows by combining Cooper–Ellis–Kahng with Montúfar–Rauh. These are order bounds, with exact minima and priority open. The first saves only logarithmically many address bits relative to the elementary exponential count.

**2. Decomposition.** Consider $n=3m$ letters on the edges of a six-cycle, all row and column margins $m$, uniform conditional on the diagonal count $a$. Each requested histogram puts all but vanishing mass uniformly inside a fixed interior interval of fractions. There is a common list of $m+1$ columns. Include the endpoint masses and, for integer $`0\lt b\lt m`$, use
```math
 H_b(a)\propto \binom{m}{a}^3 b^{3a}(m-b)^{3(m-a)}.
```
Let $L_n$ be the worst requested TV distance to this convex hull. The [construction and converse](j20-depend-cycle-law-final.md) attain $L_n$ and bound every subexponential menu below by $L_n-o(1)$, including illegal output mass. A label chooses a visible pairwise Gibbs law in closure, with arbitrary graph, precision and strength. A private decoder with that restriction implements the mixture without loss. Independent products multiply label counts and add TV bounds. Pinning other requests gives a necessary marginal test at vanishing error. There is no claim of additive optimal cost.

The [fixed-rank](j20-depend-cycle-law-rank.md) and [spectral](j20-depend-cycle-law-volume.md) steps left uncontrolled large modes. [Diagonal completion](j20-depend-cycle-law-cut.md) reduces these to sublinear rank. [Two-sided factor recovery](j20-depend-cycle-law-cover.md) gives a different cheap measurement for each cut. The decisive change is that balancing the integrated posterior covariance puts those measurements in common coordinates. [CHECK](j20-check-cycle-law.md) confirmed both maps and bounded the extra trace cost by $`8(\log 2)\sqrt{nr}`$ at rank $`r=o(n)`$. It used the earlier [affine extraction](j20-depend-cycle-law-affine.md) as an input. This is stronger than a local Gaussian estimate for a single fixed tilt. No uniform finite-length rate follows.

For even $m$ my [finite witness](j20-supervisor-prefix.md#a-finite-witness-for-the-six-cycle-price) has $`w(a)\propto\binom{m}{a}^6`$. Every tilt moves mass away from the central excess interval, so the center column minimizes TV over the entire hull. The limiting error is **0.16606407…**. Assuming the six-cycle converse, one label suffices eventually at every fixed tolerance above this number and exponentially many are necessary below it. Equality remains undecided. The finite test verified 2,600 exact comparisons and includes a symmetric endpoint control where the center fails.

**3. Computational accessibility.** In the [one-tag experiment](j20-synth-asymmetric.md) a known exceptional device and the total give all the information of the aligned indicators under conditional uniformity. Deleting just that tag raises the cost from polynomial to exponential independent records for histogram learning and fresh simulation at TV $1/8$ and for deciding price at the $1/8$ versus $3/8$ gap, with success $2/3$. The contrast product tends to $1/11$. Fixed-accuracy individual word atoms remain easy. The [independent check](j20-check-asymmetric.md) uses deletion of a fictitious fair bit and covers this case only. Processing is free. Separately, a [four-state sampler](j20-mix-ip-tv.md) admits a binary hidden layer of size $`\exp(O(\sqrt n\log n))`$ for TV and reverse KL at $1/32$, while the proposed forward KL bound below 0.13 requires exponential width under polynomial interaction magnitudes. This changes the loss from the earlier pointwise comparison. The [later independent check](j20-check-ip-tv.md) at `2be0debe5` confirmed the two directions by thinning and a centered staircase estimate.

**4. Identifiability.** [Counts with each triple separately](j20-check-matched.md) can still describe bounded and exponentially expensive laws exactly. Joint triples on the same draw expose more information. For the [two imperfect devices](j20-timing-masks.md) comparison, [independent deletion and inversion](j20-check-readout-menu.md) confirm exactly two calibrated masks against logarithmically many deterministic masks chosen before calibration at polynomial sample cost. A random list averaged per fixed array needs only constant size. For arbitrary binary preparations and known independent symmetric flips with contrast product at least $1/R$, [one chosen parity beside the total](j20-timing-parity-readout.md) recovers the clean weight histogram with $`O(nR^3)`$ calibrated settings and shots. For diverging polynomially bounded $R$ the logarithm of the required blind list size is $`\Theta(\log n\log R)`$. Below the obstruction even unlimited repetitions can fail. This author result restores a histogram. The matched triple example still bars general price identification from that histogram alone. No improvement to a hardware protocol has been demonstrated.

**General representation theorem.** The [level bound](j20-check-representation.md) lower-bounds the global count by a per-level cap and upper-bounds it with tolerance slack by the cap times the sum of enforcement costs. The six-cycle result now allows unrestricted sharing across levels on one support and gives a computable error threshold. It leaves the small prescribed budget, intermediate rates, boundary histograms and the selection of a short summary on general supports unresolved. The next discriminating test is a second independent cycle with a shared edge. A common lattice approximation would extend the criterion. A narrow direction surviving at low cost would expose the missing hypothesis. No historical class obligation changed.

### Ownership, verification and clock

At 20:15 six additions moved the board from revision 2363 to 2369. By 20:21:35 all eight checkpoints matched. The 20:30 scan required no redirect. VALUE recovered the same lease at 20:39:57 after a clock jump. At 20:45 six additions moved 2376 to 2382, with eight matched by 20:48:39. At 21:00:21 revision 2383 had CHECK active and seven handbacks, including the synthesis result used by RANK. No unfinished block was cut for a theorem elsewhere. Short blocks ended on decisive evidence or an exhausted method. The handoff feed was empty, so I used the full board, attributed returns and Git history.

By 21:09:09 revision 2391 had eight matching checkpoints. The two older open reserves on stability and rare letters remain parked under the external standard. The following decisions are distinct. Initial review is December 21 at 00:49:40 UTC or earlier decisive evidence.

| Owner | Protected test and stopping evidence |
|---|---|
| RANK | `j20-rank-free-order` tests permutations against the fixed-order obstruction. A low-fragmentation reordering that evades the signal challenges the proposed reduction. |
| COINS | `j20-coins-socs` tests [Loconte et al., open question 2](https://arxiv.org/pdf/2408.11778) on compatible sums of squares. A freely chosen common tree must still face a hard cut. |
| TIMING | `j20-timing-socs-status` compares published hypotheses only. Report an earlier resolution immediately to COINS. |
| VALUE | `j20-value-hull-test` tests whether optimizing the six-cycle hull invalidates a tolerant testing lower bound on clean samples. |
| SYNTH | `j20-synth-hull-estimation` supplies VALUE a matching upper or a failed estimator at the same 0.01 versus 0.1 gap. |
| MIX | `j20-mix-state-tilt` tests TV compression for noncommuting state updates. Uncontrolled positive tail mass defeats an interpolation argument. |
| DEPEND | `j20-depend-support-hull` tests the interior criterion on fixed bipartite supports with overlapping cycles. |
| CHECK | `j20-check-ip-tv` independently tests normalization, rare tails and coefficient costs for the four-state law after returning the tree review. |

After the four-state handback I issued `j20-check-parity-readout` at revision 2392 to challenge random list quantifiers and adaptivity separately. I replayed twelve Python controls from the pinned archive and three Lean files at trust zero covering the fixed-error argument, path stability and cycle balance. All passed. These formal checks cover selected lemmas. The geometry, asymptotics and statistical conversions remain hand arguments. I estimate roughly seven minutes of active overlap and primary-source checks across the review, including the Glasser supplement, circuit definitions and tolerant-testing comparisons. A reused mask ticket identifier was caught before admission. No duplicate proof effort was identified. The coordinator supplied the stationary examples and external controls. My additional tests are in the [prefix and interval record](j20-supervisor-prefix.md). Other repository activity is indexed separately.

Keep the 21:49:40 guarantee review, 23:49:40 identification test and 01:49:40 theorem challenge. Admission including independent reviews stops on December 21 at **03:49:40 UTC**. The **05:49:40 UTC** target allows late returns. No extension.

## 22:00 UTC · What a histogram can decide

**Reviewed through [9295267ca02e31d709e702bbd84176aa59f96b24](https://github.com/amcnamara/research-complexity/commit/9295267ca02e31d709e702bbd84176aa59f96b24).** The [range from 21:00](https://github.com/amcnamara/research-complexity/compare/68ea1ea683835e135afe85d373c84e9dffaa5fc1...9295267ca02e31d709e702bbd84176aa59f96b24) has 35 signed commits and 117 changed files. The [tree](../../graph/research-tree.html) and [Lean search receipt](../search-checkpoints/rebuilds/2026-12-20T220000Z.json) use this cutoff. The previous hour's publication and unrelated matching records are included in the history. Class obligations are unchanged.

**Four-hour decision.** A computable test previously available on one interior cycle now reaches every fixed binary block alphabet when the input is uniform given its histogram. It decides whether sublinear private messages suffice up to vanishing error slack. It leaves a real pricing question. How many components are needed inside the subexponential regime, and how many bits per block above it? Keep the exact tensor comparisons as the lead external benchmark. The new signed circuit result is a second independently stated problem. Both deserve scrutiny of model definitions and priority before any expansion. Neither warrants changing another investigation's clock.

### Sequential realization

[Glasser et al., Table 3 and end of §4](https://arxiv.org/pdf/1907.03741v2#page=7) ask three related exact questions and raise approximation without specifying whole-word TV. Count the [exact matrix separation](j20-check-bertini.md) once. The [source review](j20-timing-glasser.md) credits the sufficient reduction already in their supplement. Historical priority is open.

* With nonnegative rank at most $r$ at each ordered cut, one [real amplitude](j20-rank-born-upper.md) suffices at TV $\epsilon$ with width $`O_r((1+\log(N/\epsilon))^{2r-2})`$. At rank two [bounded width can fail](j20-check-born-tv.md). The [bit algorithm](j20-check-compile.md) needs the explicit rational train.
* A purification sums squares over discarded local indices. The [ordered obstruction](j20-check-fixed-puri.md) now has two distinct extensions. For a [new binary family](j20-rank-free-order.md), even the best single permutation gives TV tending to one for every complex scalar amplitude of width at most $`2^{a(\log_2 N)^{1/6}}`$ for some fixed $`a\gt0`$. [CHECK](j20-check-free-order.md) independently handled missing control mass. This leaves adaptive ordering open. Separately, a [stationary one-dependent source](j20-rank-homogeneous.md) on eleven symbols in dimension 216 gives exponent $1/7$ in chronological order. The [cylinder review](j20-check-homogeneous.md) charges rare programs and allows arbitrary incoming histories. Both use a terminal vector after conditioning. Taking a marginal as if it were one pure amplitude would invalidate the comparison.
* [Independent uniform output replacement](j20-rank-output-noise.md) at a fixed positive rate gives a proposed exact finite classical realization and polylogarithmic real amplitude width under fixed finite dependence and bounded ordinary cut rank. This uses an invariant cone as in [Monràs and Winter, Theorem 6](https://arxiv.org/pdf/1412.3634v1#page=5). The size may diverge as noise vanishes. RANK tests removal of finite dependence. A stationary counterexample would rule out rank and positivity alone. Scalar amplitude obstructions do not give a converse for general quantum instruments.

### Reusable information

The main new comparison separates three tasks on the same six-cycle laws. Each fresh count may be queried once. A reusable estimate must describe the entire law. A simulator owes only one output marginal. A tester decides whether the distance to the conditional tilt hull is at most 0.01 or at least 0.1, with success at least $2/3$. On balanced interior laws, the previous [six-cycle theorem](j20-check-cycle-law.md) turns this into a polynomial versus exponential label promise at whole-word TV 0.05 for sufficiently large lengths.

| Observations on a histogram of $k$ cells | Recognition | What else the result supplies |
|---|---|---|
| Clean independent counts | $`\Theta(k/\log k)`$ | [VALUE](j20-value-hull-test.md) transfers support estimation. [SYNTH](j20-synth-hull-estimation.md) supplies an accepted polynomial-time simultaneous distance estimator by grouping cells. |
| One interactive bit per fresh count | $`\Theta(k)`$ | [Independent review](j20-check-one-bit-hull.md) confirms $`\Theta(k^2)`$ for learning at TV 0.05 and $`\Theta(k)`$ for one marginal draw at the same error and fixed cap. |
| Local privacy parameter one | Proposed $`\Theta(k^2/\log^3 k)`$ | [Private testing](j20-value-private-hull.md) permits sequential arbitrary replies for the lower bound. One randomized bit with public signs suffices for the upper. General learning costs quadratic samples. |

A [later independent check](j20-check-private-hull.md) at `3856efce9` confirms the private rate by analytic likelihood comparison. The private claim needs the normalization estimate for one changing mass. [Acharya et al., Corollaries 3 and 7](https://arxiv.org/pdf/2007.10976v5#page=7) treat learning and exact-null uniformity. The positive tolerance changes the question. During review COINS identified a short route for the adaptive reduction on a normalized line by garbling binary randomized response and applying [Issartel, Proposition 2](https://arxiv.org/pdf/2611.25063v1#page=18). VALUE agreed. Credit that step separately from the rate.

For separate next-bit access the [quasipolynomial upper](j20-check-coarse.md) and the open polynomial question are unchanged. The [larger-overlap protocol](j20-timing-inclusion-all.md) and [unrestricted feedback converse](j20-coins-asymmetric.md) remain unresolved. The circuit results below count edges, with no inference about wire bits or seed cost.

**External circuit test.** [COINS](j20-coins-socs.md) and [CHECK](j20-check-socs.md) give a negative answer to [Loconte, Mengel and Vergari, §6 question 2](https://arxiv.org/pdf/2408.11778v3#page=6) under their smooth compatible model. A positive Boolean law has signed size $`O(d^3)`$ on every tree. Any exact compatible sum of squares on a freely chosen common tree needs $`2^{\Omega((d/\log d)^{2/13})}`$ edges using Lee, Raghavendra and Steurer. The stronger substitution is separate. Reconstruct the common root scope and persistence of splits in Appendix B.7–8 first. The Lean factorization imports the intended scope conditions. The [priority screen](j20-timing-socs-status.md) found no direct resolution in the checked sources. The [tree comparison](j20-check-tree-menu.md) uses normalized branches, hence half the unscaled two-branch sum in Zhao et al. A.4.

For [monotone inputs](j20-coins-monotone.md) the subexponential construction is a [short application of known operations](j20-timing-monotone-status.md). A higher-degree square passes all the proposed sparse controls. Park that argument. Question 1 remains open. [TIMING](j20-timing-inception-status.md) located a prior forward containment claim in Wang and Van den Broeck, Appendix A.1. The reverse comparison is separate.

### Collective variables and the general theorem

**Geometry · MIX handback.** The [relative threshold for rare fibers](j20-check-containment.md) and [matched polynomial versus exponential examples](j20-mix-anisotropic-length.md) stand. A criterion uniform over arbitrary quadratic backgrounds remains missing. In a different comparator, [one hidden layer](j20-check-ip-tv.md) permits subexponential width at fixed TV and reverse KL for the four-state tilt, yet needs exponential width for the stated forward KL improvement under polynomial interaction caps. [Terminal tilts](j20-mix-state-tilt.md) and [unifilar outputs](j20-mix-output.md) extend the TV construction to fixed state counts. MIX accepted [SYNTH's filtering transfer](j20-synth-filter.md) under block observability. Each of up to $n$ scores has a logarithmic window. The endpoint-copy counterexample blocks that shortcut in general. An unrestricted hidden transition remains outside the pinned proof. Hidden units and visible mixture labels are different resources.

**Decomposition · DEPEND.** The [joint cycle proof](j20-check-support-hull.md) permits overlapping cycles where the individual marginals can all fit yet joint error approaches one half. [Translated posterior odds](j20-check-affine-support.md) remove the rectangle restriction on fixed exposed supports. [Boundary frequencies](j20-depend-boundary.md) then remove both the support and positive frequency promises. For a fixed block size $d$, each row specifies an arbitrary histogram law and a uniform word given that histogram. Allow any one visible quadratic score per label on all $dn$ bits in closure. Strengths, precision and computation are free.

For budget $b$ reserve at most $b$ exceptional letters and use the explicit grid of one-letter quadratic tilts conditioned on rounded bit totals on an exposed bulk support. The [finite columns](j20-depend-boundary.md#the-lp) include pins and degenerate cases. Let $`L_{n,x}(b)`$ be row $x$'s histogram TV distance to their convex hull. The criterion at tolerance $`\epsilon_n`$ is
```math
 \max_x \min_{0\le b\le n} \{b/n+(L_{n,x}(b)-\epsilon_n)_+\}\longrightarrow0 .
```
For fixed $d$ the histogram has polynomially many possible values. The LP is polynomial in the supplied rational table size. Monotonicity gives one common sublinear budget. Random placements lift histogram accuracy to whole-word accuracy. Separate subexponential fits imply a shared subexponential menu up to vanishing slack. A private sender samples the label and a decoder draws the component, with fixed length $`\lceil\log_2 K\rceil`$ bits for $K$ labels. Conditioning on the message gives the reverse operation without loss. Independent tasks multiply label counts and add error bounds. Pinning gives a marginal necessity at vanishing error. No additive optimal rate follows.

Bounded reserves give polynomial counts. Growing sublinear reserves can cost up to a polynomial factor times $`\exp(O(b\log(en/b)))`$ for $`b\ge1`$. This need not be optimal. A fixed positive criterion gap requires exponential labels and linear private bits, matched in order by point masses. A fixed iid letter law costs one component in the quadratic closure and exponentially many at any fixed TV below one outside it. A rate within the intermediate regime, growing alphabets, and general nonuniform dependence inside types remain open.

**Pivotal check.** A nonfacial support has two finite lists with matching quadratic moments but different legality. [Rauh, Kahle and Ay](https://arxiv.org/pdf/0906.5462#page=5) supply the one-table relation. [SYNTH](j20-synth-face-witness.md) and DEPEND independently derived the accepted common-center cancellation. The new difficulty is to select many moves together despite unrestricted interactions. My [trace calculation](j20-supervisor-channel.md#an-independent-check-of-the-activation-step) lower-bounds same-cell directed pairs by the squared number of successful colorings divided by the number of cells and the tensor rank. I checked the outsider charge with the sampled sites still random. The full-image cover is an input. Conditioning away all other outsiders prematurely would lose the bound. The later [independent review](j20-check-boundary.md) at `903825a51` also tested oscillating frequencies. This moves the family beyond the [old levelwise cap](j20-check-representation.md), which left sharing unresolved.

**Computational accessibility · VALUE and SYNTH handbacks.** The count comparisons above concern observations from the very same six-cycle family. For general fixed $d$ a supplied histogram law can be sampled by drawing a type and uniformly arranging it. Exact integer weights permit expected polynomial bit time in the explicit table size and length. Clean word samples give a polynomial histogram learner by empirical counts. Neither statement gives fast inference from an arbitrary succinct score or a finite convergence rate for the asymptotic LP.

**Identifiability · TIMING and supervisor.** [One parity beside a noisy total](j20-check-parity-readout.md) suffices after calibration with polynomial shots and settings. For inverse-polynomial contrast product the worst case can require $`\exp(\Theta(\log^2 n))`$ settings programmed before calibration. [TIMING's new argument](j20-timing-bit-readout.md) extends that obstruction to arbitrary single bits at polynomial shots. The apparatus sees fresh words with known independent symmetric flips. Menu size counts available functions, independent of the number actually queried.

My [fixed-channel test](j20-supervisor-channel.md) at `476497878` compares learning, marginal sampling and deciding whether the best TV at a prescribed subexponential label budget is at most $1/8$ or at least $3/8$. For fixed $`d\ge3`$ and all uniform-within-type laws, disjoint column supports permit polynomial samples. Overlapping supports with full column rank require exponentially many and suffice at that order. Dependent columns make the tasks impossible in general. Perfect identifiability therefore fails to predict efficient recognition. This is a retrospective extension of the [indicator calculation](j20-sensors.md), with the interior converse as input. Only samples are priced. It is distinct from the [matched triple protocol](j20-check-matched.md) and awaits independent review.

### Verification and ownership

I replayed eight pinned Python controls for the boundary, finite activation, affine review, private testing, one-bit readout, signed circuit review, free order and stationary source. All passed. The boundary Lean replay under Mathlib 4.19 at trust zero reported five finite lemmas with standard axioms. The [new exact controls](j20-supervisor-channel.py) cover 781 directed sets, 32 channel powers, 10,707 slices and 28 merged pairs. Asymptotic arguments are handwritten. These checks do not establish historical priority.

At 21:45 the board moved from revision 2403 to 2413 with all eight owners confirmed. At 22:00 MIX and COINS held claims. The other six had returned evidence. The old stability and rare-location reserves stayed parked. At the 22:08 snapshot six owners had active checkpoints. TIMING and VALUE had completed their new tests. The roster includes all eight seats. An owner between claims is not counted as active.

* RANK tested stationarity without finite dependence and later returned a [candidate equivalence](j20-rank-stationary-noise.md) for independent replacement noise. MIX retains the general output induction. DEPEND tests whether cross interactions change the even-triple bit rate. SYNTH returned the [finite-group price conversion](j20-synth-face-rate.md) after its entropy handback. DEPEND accepted it as a restricted control.
* COINS returned [Inception evidence](j20-coins-inception.md) after the evidence cutoff and is screening the private testing literature independently. TIMING returned [wider readouts](j20-timing-readout-length.md). VALUE used [scaled entropy coefficients](j20-synth-entropy-polynomial.md) in a [proposed answer](j20-value-private-entropy.md) to [Issartel §4.5](https://arxiv.org/pdf/2611.25063v1#page=12). CHECK moved from boundary to private testing with an independent entropy challenge subsequently claimed. These later results do not advance the reviewed revision.
* Reuse searches took an estimated five active minutes across the reserve and audit. The unused rotation compiler was retired when the direct loader supplied the same operation. The forward Inception claim narrowed COINS to the reverse question. The known polynomial approximation is credited separately from its transfer. No duplicate proof assignment was retained.

Revision 2423 at 22:11 had COINS, MIX, DEPEND and CHECK active. RANK, VALUE, TIMING and SYNTH had returned their assignments. At revision 2426 RANK was offered the necessity of positive channel support, CHECK its distinct stationary parent review, and TIMING the external status of the entropy question. VALUE and SYNTH returned decisive scoped results. Keep the current blocks through their specified reviews or decisive evidence. At 23:49:40 UTC compare what observations identify. At 01:49:40 UTC on 21 December challenge the strongest result across the four outcomes. Stop all admissions at 03:49:40 UTC. The soft target is 05:49:40 UTC, with no automatic extension.

## 23:00 UTC · The price of coupled decoders

**Reviewed through [2b179d767fd33071320ae495f53dc5eb1515fb18](https://github.com/amcnamara/research-complexity/commit/2b179d767fd33071320ae495f53dc5eb1515fb18).** The [interval from 22:00](https://github.com/amcnamara/research-complexity/compare/9295267ca02e31d709e702bbd84176aa59f96b24...2b179d767fd33071320ae495f53dc5eb1515fb18) contains 39 commits with verified signatures and 124 changed paths. The [tree](../../graph/research-tree.html) adds 22 linked decisions. Its [Lean search receipt](../search-checkpoints/rebuilds/2026-12-20T230000Z.json) reuses the [verified manifest](../search-checkpoints/e3d46cd2ae4300bcd2cce7341acf42ee72f7bcca715db8e21b803d77a736dd69-lean-bm25.json) with SHA-256 `1fecd7cf56f787918e1e015019344b560f83165f364aef486889aa441130be7b`. The history includes the last audit and three separate matching records. Class obligations remain unchanged.

**Decision.** Keep the [three starred tensor comparisons](j20-check-bertini.md) as one external case under [Glasser et al., Table 3](https://arxiv.org/pdf/1907.03741v2#page=7). The new independently checked answer to [Issartel’s entropy question](https://arxiv.org/pdf/2611.25063v1#page=12) stands on its own. The [separate literature screen](j20-timing-entropy-status.md) found no previous guarantee matching both terms. Priority remains open. A verified earlier theorem with the same hypotheses would retire that case without affecting the other investigations. A matching explicit external problem and sustained independent checks justify deeper work on that result. Keep the current clock. A common theory still lacks an argument pricing components shared across levels.

### Sequential realization

At 22:00 the positive noisy construction assumed a bounded dependence gap. [RANK](j20-rank-stationary-noise.md) and [CHECK](j20-check-stationary-noise.md) now cover **every stationary process of finite full real Hankel rank** under a strictly positive memoryless observation channel. A finite tail partition, a phase clock and a polytope within each phase give one exact homogeneous hidden Markov model at all horizons. Injective channels give the reverse implication. Heller’s criterion needs the invariant cone. The new step constructs it. For universal conversion, common row support suffices after dropping null outputs. An exclusive symbol retains an irrational run mode by [direct application](j20-rank-channel-support.md) of [Fanizza et al., equation (9) and Theorem 5](https://arxiv.org/pdf/2209.11225v2).

* The exact state count depends on the source. Even binary rank three needs arbitrarily many states. A proposed [rational ternary example](j20-rank-gap-realization.md) needs $m+1$ states for every even $`m\ge4`$, despite rank four, spectral gap at least $1/2$, one percent replacement and $`\Theta(\log m)`$ input bits. This is exponential state count and logarithmic address length in $m$. RANK is testing a matching upper in description length.
* At that same noise rate a [stationary family](j20-check-uniform-noise.md) of dimension 2592 and alphabet size twelve has whole-word TV tending to one against chronological complex scalar amplitudes of width up to $`2^{a(\log N)^{1/7}}`$ for some $`a>0`$. Only the holding parameter varies with horizon. Disjoint copies preserve amplitude width despite hidden change times. This quantifier prevents a contradiction with the per-source result. [Bounded nonnegative cut ranks](j20-rank-born-upper.md) still suffice for polylogarithmic scalar width at fixed error. A complete compatibility test for approximate cuts remains open.
* For a different target, [COINS](j20-coins-inception.md) bounds exact reverse conversion of Inception tables by subexponential compatible square sums for polynomial sources. Relative approximation permits polynomial sketches. The obstruction to global linear compression even with a multiplier leaves arbitrary redesign open. [Wang and Van den Broeck, Appendix A.1](https://arxiv.org/pdf/2408.00876v2) already claim the forward direction.

### Reusable information

**TIMING.** For fresh iid words under symmetric independent flips with product contrast at least $`n^{-c}`$, estimate clean count TV to $1/8$ with probability $2/3$. Each shot gives the noisy count and an extra simultaneous report. [One calibrated parity](j20-check-parity-readout.md) costs polynomial shots. Under [polynomial preselected menus](j20-check-readout-length.md), polynomial shots need linear extra bits. Even allowing an arbitrary new map after every record, [calibration after acquisition](j20-timing-late-calibration.md) requires linear length for polynomial shots. One bit then costs $`\exp(\Theta_c(\log^2 n))`$ shots. [CHECK](j20-check-late-calibration.md) uses reverse divergence along a common null history. [Advance advice](j20-timing-calibration-advice.md) between squared and cubed logarithmic length restores the one-bit protocol, with the sharp length open. [Bravyi et al., Lemma 1](https://arxiv.org/pdf/2006.14044) use full outcomes. These observations give a different resource comparison.

**VALUE and COINS.** On the same six-cycle histogram, fixed positive tolerance testing costs $`\Theta(k^2/\log^3 k)`$ fresh 1-locally private observations on $k$ cells, against quadratic reusable learning at the stated fixed errors. [Independent review](j20-check-private-hull.md) covers arbitrary sequential replies and a noninteractive public one-bit upper. [COINS](j20-coins-private-status.md) traces the binary comparison to randomized response and Issartel Proposition 2. Taking pair mass one in Theorem 3 violates its mass constraint. Normalized moments and cross-cell variance are additional steps. For uniformity at .01 versus .10 and $m$ binary kernels fixed per public tape, [the proposed sample cost](j20-coins-private-design.md) is $`\Theta(k^2/\log^3(1+\min(k,m)))`$, even allowing adaptive selection.

**External statistical test.** For large alphabet size $S$, $`0<\alpha<1`$ and $`N=n\alpha^2\ge S^2\log S`$, the [entropy estimator](j20-value-private-entropy.md) uses an independent $S$-sign report per user and no public seed. Its worst mean squared error is at most

```math
 C\left(\frac{S^2}{N\log^3 S}+\frac{S\log^2(eN/S)}{N}\right).
```

[CHECK](j20-check-private-entropy.md) recovered the two terms by conditional variance and an integral remainder valid down to zero. The lower bound is imported from Corollary 3. VALUE used [SYNTH’s control](j20-synth-entropy-polynomial.md) of wrong pilot choices. The polynomial coefficients were already published. For [fractional powers](j20-check-private-powers.md) the transfer from [mass-sensitive approximation](j20-synth-power-mass.md) improves both rows in [Section 5.4](https://arxiv.org/pdf/2611.25063v1#page=14). The independent rates match below one for all $N$ and above one up to $`S\le N^{1-\delta}`$ for fixed $`0<\delta<1/2`$. The wider upper uses common random folds. A [huge alphabet](j20-value-private-folds.md) with $`\log(S-1)\ge32000N^2`$ forces constant independent error for fixed powers between one and two despite vanishing public error. Intermediate sizes remain outside the checked comparison. The post-pin literature comparison below changes the attribution of this lower bound.

### Collective variables and the general representation theorem

**Geometry · MIX.** The [weighted interval construction](j20-mix-interval.md), [quadratic levels](j20-check-level.md) and [band controls](j20-check-band.md) remain the baseline. [Relative containment](j20-check-containment.md) handles rare fibers under its hypotheses. A resolution criterion uniform over arbitrary quadratic backgrounds is still missing. For a different representation, [MIX](j20-mix-output-general.md) and [CHECK](j20-check-output-general.md) removed observability and deterministic state updates. Every supplied binary time-varying hidden Markov law with fixed state count, including zeros, admits one restricted Boltzmann machine at whole-word TV $1/32$ with $`\exp(o(n))`$ units and description bits, $O(n)$ interactions in magnitude and $`O(n^2)`$ biases. The induction fixes accuracy before choosing the number of intervals. This prices hidden units. Expanding them into visible mixture labels could destroy the bound. Neither efficient sampling nor polynomial width follows.

**Decomposition · DEPEND.** [Independent review](j20-check-boundary.md) confirms the histogram LP equivalence for fixed binary blocks, all frequencies and uniform conditional laws given type. Sublinear exceptional pins suffice exactly when sublinear private address bits suffice at the prescribed error up to vanishing slack. The rate within that region needs additional structure. Here are two cases with sharper answers. Use one known target, a private fixed-length message, arbitrary visible fields and pair interactions in closure, no hidden sites or common coins, and free computation, parameter precision and private randomness.

1. For independent uniform words in a fixed binary linear space $C$, the [matched-mask entropy bound](j20-depend-linear-support.md) and [dyadic check](j20-check-linear-support.md) give $`\log_2(|C|/U)`$ bits per copy at any fixed TV strictly between zero and one when the augmented check has a totally unimodular lift. The mask recursion limit $U$ equals the balanced signing count there. Direct sums multiply the iterates. Crucially the true conditional shares a coset label while the two proposed sectors remain unconditioned on that label. A growing square torus costs $`1-\tfrac32\log_2(4/3)`$ bits per vertex by pinning seams before taking the cell limit. [Csikvári and Imolay, Theorem 1.1](https://arxiv.org/pdf/1905.06678) give a counting identity. The new comparison permits leakage. Length-ten parity disproves the general sharp affinity rule, since $`256>252`$. The complete four-vertex graph leaves the mask bound above the best face count.
2. [Uniform even triples](j20-check-parity-rate.md) cost $`n\log_2(4/3)+O_\epsilon(1)`$ bits even with all cross edges. This supersedes the [bounded-group calculation](j20-synth-face-rate.md) for that price. For [arbitrary iid biases](j20-depend-weighted-face.md), minimize $`\sum_y p_y\log_2(1/x_y)`$ over four inclusion probabilities in the unit cube with sum at most three, ignoring zero masses. This [corner entropy](https://www.renyi.hu/~simonyi/perfhgp.pdf#page=4) is the proposed leading rate. The product upper draws a missing letter per site. The converse must allow a label to correlate every triple.

**Pivotal verification and supervisor supplement.** I reconstructed the weighting argument at `264ff6fc9` from the checked uniform bound. Giving odd letters the geometric mean blank probability makes the cubic coefficient of the log likelihood zero. Unreported odd letters remain in the conditional normalization. Splitting both affinity factors by the same mark charges each mass once. My [overlap argument](j20-supervisor-overlap.md) at [d5f63a461](https://github.com/amcnamara/research-complexity/commit/d5f63a4619c1d734725b9ce0ceee4c6f67fe2857) after the pin retains the common submass of target and proposal in a direct variance estimate. For a dense list of size $M$ at error $`\epsilon`$, some list of $L$ product components has error at most

```math
 \epsilon+\frac{\sqrt{M-(1-\epsilon)^2}}{2\sqrt L}.
```

This works for different known rows, including zeros. At slack $1/16$ the sufficient allowance falls from nineteen to six address bits. [CHECK at `97549219f`](j20-check-weighted-face.md) independently recovered the bound by scalar duality and two-bit completion after the pin. The estimate concerns the target law, with no requirement to preserve original conditional draws.

**Computational accessibility · VALUE, SYNTH and supervisor.** Consider a described subset of $r$ independent uniform even triples and deterministic other sites. Pin the other sites for the upper and condition on their exact pattern for the lower, retaining the proposal mass of that pattern. Thus the log list size is $`r\log_2(4/3)+O_\epsilon(1)`$. Logarithmic, square-root and linear $r$ give polynomial, intermediate and exponential counts respectively. The active set takes at most $n$ indicator bits to specify. The clean law takes two fair bits per active site and linear work to draw. Estimating each row of an unknown product from clean samples costs $O(n)$ records for fixed TV by summing expected squared Hellinger errors of empirical rows, each at most four divided by the sample count by binomial variance. One record suffices for a single marginal draw. The nonconstructive product list bound alone supplies no fast list search.

**Identifiability · supervisor to SYNTH.** On these unknown independent even-letter products a fixed finite full-column-rank sensor suffices for polynomial-cost learning, sampling and fixed-gap recognition by left inversion. A null direction through the uniform letter law gives an indistinguishable boundary law with one component versus exponentially many. [The same supplement](j20-supervisor-overlap.md) specifies the experiment and tolerances. Compare [the full histogram family](j20-supervisor-channel.md), where even an injective overlapping sensor can cost exponentially many records. SYNTH is testing optimal marginal versus reusable cost under strictly positive full rank on the product family. The comparison is pending. These are specific families. There is no proved general minimization over description-bounded summaries that controls sharing across levels and residual dependence simultaneously.

### Verification, transfer and ownership

I replayed nine pinned Python controls covering weighted triples, both uniform triple arguments, linear support, entropy, powers, late calibration, hidden Markov conversion and uniform noise. Six pinned Lean lemmas from weighted triples and the uniform review passed at trust zero. The supervisor supplement adds 1,206 exact binomial comparisons with 54 zero remainders and a trust-zero planar inequality. In preflight I corrected a test that had conflated inclusion and blank probabilities. The analytical proofs remain hand arguments. These checks do not settle priority.

The range from revisions 2426 to 2447 covered the 22:15 and 22:45 reserve checks with all eight owners verified and a quiet 22:30 alignment. At 23:00 COINS, MIX and CHECK were working. The others had returned evidence. No live block was displaced. At 23:07 all eight roster checkpoints matched at revision 2456, with only the older stability and rare-price questions parked. The tree captures the board at rebuild time. I estimate eight active minutes of supervisor reuse and overlap checks across the reserve passes and this review. I spent about six additional minutes on the new argument and controls. No duplicated proof was credited.

* **After the pin**, MIX concluded [signed prefix tensors and quantum output](j20-mix-quantum-output.md) with [independent verification](j20-check-quantum-output.md). MIX accepted [SYNTH’s visible norm estimate](j20-synth-quantum-loss.md) with the [ordered product lemma](j20-mix-quantum-output-products.md). A hidden Kraus rank drop alone fails even for Pauli operations. Count this transfer once. The open test is whether a balanced tree without a bounded linear layout admits the same conversion.
* [Fixed-menu verification](j20-check-private-design.md) and [pathwise verification](j20-check-adaptive-design.md) followed the pin. COINS stopped the [seed test](j20-coins-seed-testing.md) at a deterministic Hadamard corollary. TIMING traced the large-alphabet seed lower bound to [a reduction from private simultaneous equality](j20-timing-private-status.md), using [Arrazola and Touchette, Theorem 2](https://arxiv.org/pdf/1607.07516v1#page=10). VALUE accepted the attribution. Treat the implication as an application. The independent upper for intermediate alphabets is a different question.
* The returning owners keep distinct tests through 02:49:40 UTC on 21 December or decisive evidence. TIMING tests directional calibration, COINS tests one-bit collision estimation, VALUE tests independent power estimation, RANK tests exact memory versus description, MIX tests branching and DEPEND tests biased four-bit parity. CHECK’s linked challenge addresses weighted replacement. SYNTH serves the sensor comparison separately. Admissions end at 03:49:40 UTC including reviews. The soft target is 05:49:40 UTC. No change to the clock or other branches follows from a single proof.

At 23:12:32 all eight current leases had matching owner checkpoints at revision 2459. The two short returns on deterministic seed use and the prior equality reduction freed COINS and TIMING for the separate tests above. At revision 2461 VALUE had returned a [candidate independent upper on polynomial alphabets](j20-value-private-intermediate.md) at `fe060f85b`. CHECK moved from the completed overlap review to the reliability of those fixed maps under adversarial masses. VALUE was offered the distinct question of sequential interaction for entropy. Late results enter the next tree interval. All early releases were for a decisive proof or a direct prior implication.

## 00:00 UTC · Which measurements identify the price

**Reviewed through [8fb53c5f339757f84f64c5a9222bd5756bc630bb](https://github.com/amcnamara/research-complexity/commit/8fb53c5f339757f84f64c5a9222bd5756bc630bb) on 21 December.** The [interval since 23:00](https://github.com/amcnamara/research-complexity/compare/2b179d767fd33071320ae495f53dc5eb1515fb18...8fb53c5f339757f84f64c5a9222bd5756bc630bb) contains 63 commits with good signatures and 197 changed paths. The [tree](../../graph/research-tree.html) links 34 decisions to all 61 changed working notes. The [Lean rebuild](../search-checkpoints/rebuilds/2026-12-21T000000Z.json) reused the [manifest](../search-checkpoints/e3d46cd2ae4300bcd2cce7341acf42ee72f7bcca715db8e21b803d77a736dd69-lean-bm25.json) with SHA-256 `1fecd7cf56f787918e1e015019344b560f83165f364aef486889aa441130be7b`. The historical class obligations are unchanged.

**Six-hour decision.** Keep the three investigations of conversion costs distinct. On the same independent even-triple laws we can now price a private generator, distinguish drawing one word from learning a reusable law, and quantify the records needed to estimate the private price when site identities are discarded. The strongest matched transfer uses the degree visible to the observer. A failure of single-site identifiability can persist even when the pooled outputs look jointly informative.

### Sequential realization

**RANK.** The [last review](#2300-utc--the-price-of-coupled-decoders) had finite realization for each stationary source, with unbounded exact cost at fixed rank. [Checked compilation](j20-check-description.md) now gives $`2^{O(B)}`$ explicit bit work and states from a valid rational stationary word presentation of $B$ bits at fixed dimension, alphabet, positive observation and minimal gap at least one half. An implicit sampler uses $O(B)$ persistent bits and polynomial expected work. The [earlier rational family](j20-rank-gap-realization.md) requires exponentially many explicit states under the same one percent replacement. The upper check does not independently check that lower example. For physical instruments the [primitive argument](j20-rank-primitive.md) drops the gap by a short Choi determinant. A [reducible example](j20-rank-rational.md) inherited from Denis and Esposito precludes rational output matrices. The [bounded-degree field construction](j20-rank-algebraic.md) handles that case on paper.

**Failure of a uniform criterion.** A [checked common reset](j20-check-gap-tv.md) with two horizon-dependent rates still defeats every polylogarithmic scalar complex width in chronological order at whole-word TV $1/8$. This controls neither a single fixed noisy source nor a freely reordered output. Compare the positive direction in [RANK](j20-rank-stationary-floor.md) using [SYNTH](j20-synth-relative-mixing.md). A uniform bound $`P(uv)\le CP(u)P(v)`$ and a minimal gap give a predictive body with a uniform interior buffer. The proposed exact state count is polynomial in $C$ for fixed parameters. A stationary density floor supplies such a bound. [Local synchronization](j20-rank-local-sampler.md) uses replacement runs and independent bit stacks. No general test for the least $C$ or compatible approximate realizations at unrelated cuts follows.

**Across architectures.** [Independent verification](j20-check-quantum-output.md) supports the [single RBM conversion](j20-mix-quantum-output.md) for bounded real prefix ranks before taking absolute values, including fixed-dimensional binary quantum outputs. At fixed TV the hidden count and description are subexponential, with polynomial parameter magnitudes. [Earlier primitive positive cases](j20-timing-quantum-status.md) have stronger width guarantees under extra assumptions. The [balanced tree controls](j20-mix-branch-controls.md) and [failed product reference](j20-mix-branch-directions.md) leave general branching open. A bad linear layout alone does not rule out a small RBM.

### Reusable information

**VALUE and TIMING.** At privacy $`\alpha=1/2`$, $`N=n/4`$, $`d=S-1`$ and $`\log N\asymp S`$, one server broadcast of at most $h$ bits to fresh users has [checked entropy MSE](j20-check-entropy-broadcast.md)

```math
 \Theta\!\left(\frac{\log^2 N}{N}\left(1+d\,2^{-2h/d}\right)\right).
```

Thus retaining the [free-history gain](j20-check-entropy-interaction.md) up to constants costs $`(d/2)\log_2 d`$ bits up to a linear allowance. [Serial feedback](j20-timing-serial-broadcast.md) proposes the same price under fixed slots without timing signals. [External screening](j20-timing-feedback-status.md) identifies the boundary two-point term and the distinction between replies and server messages. A single private draw can still cost [as much as learning](j20-value-private-draw.md) under arbitrary sequential local channels. None of these comparisons converts physical wire traffic into received information for the original repeated-column question.

**Shared randomness.** [Checked deterministic folding](j20-check-private-intermediate.md) answers the polynomial-alphabet question for fixed powers between one and two. For $`S=\lceil e^N\rceil`$ and power $3/2$, [subset packing](j20-synth-subset-leakage.md) was adopted by [VALUE](j20-value-private-large-domain.md). The candidate independent lower is $`\Omega(N^{-1/3})`$ against a public upper $`O(N^{-1/2}(\log N)^{-3/2})`$. [Private simultaneous Equality](j20-timing-private-status.md) already yields the earlier seed lower. Credit the support construction once. The [pathwise tolerant test](j20-check-adaptive-design.md) withstands adaptive kernel selection. [One-bit collision reports](j20-coins-collision-samples.md) instead have a logarithmic alphabet-size sample cost. These experiments have different success criteria.

**Acquisition timing.** A [fixed calibrated stochastic bit plus the total](j20-check-fixed-readout.md) suffices for polynomial recovery of an exchangeable count law exactly in the inverse-polynomial determinant regime. [Four sites](j20-value-readout-dependence.md) already defeat this guarantee for arbitrary preparations. I checked the signed dependence directly. For two opposite half-retention channels and two perfect sites, the three inverse columns on the common noisy weight have disjoint clean support. For dependence coefficients $`(a,b,-a-b)`$ the histogram norm is $`|a|+|b|+|a+b|`$ against full norm $`3(|a|+|b|)+|a+b|`$. Dividing gives TV at least $1/3$ after normalizing the two signs, enough to separate the two success balls. This is independent of the general tag lower. [Randomized advice](j20-check-directional.md) for each fixed preparation and [deterministic advice](j20-check-fixed-calibration.md) for all subsequent preparations have distinct quantifiers. The [support simulation](j20-timing-advice-randomness.md) keeps the common tape and selects after disclosure. [Experimental screening](j20-timing-readout-application.md) found no matched hardware advantage.

### Collective variables and the general representation theorem

**Geometry · MIX.** For the uniform central level of $m$ sign pairs at TV $1/8$, the proposed bounds on asymptotic address bits per pair are now $`\log_2(4/(1+\sqrt5))`$ below and $`\log_2(4/3)`$ above. The [three-word restriction](j20-mix-balanced-pairs.md) makes each local product affine, replacing the more costly pairing construction. [Separate mask capacities](j20-mix-central-exponent.md) can pass at entropy $1.6$ bits per pair, above $`\log_2 3`$. Closing the interval needs consistency across masks or a better construction. The upper alone transfers to arbitrary quadratic backgrounds.

**Residual decomposition · DEPEND.** [Weighted four-bit parity](j20-check-weighted-parity.md) confirms the previously open one-site price by a second entropy split and simultaneous allocation of marks on illegal words. The [interior calculation](j20-depend-parity-interior.md) gives about 0.362607 bits per triple at odd mass $1/8$, uniform inside parity, for every fixed whole-word TV strictly between zero and one. Arbitrary visible cross edges are allowed. This is a hand proof with an essential interval calculation at the pin. The stronger reverse second moment question and arbitrary dependence remain open. The [six-bit replacement](j20-check-weighted-face.md) for independent even triples passed independent review at extra TV $1/16$.

**Computational accessibility · SYNTH and VALUE.** For independent even letters, four entries per site describe the law, and direct independent draws and product evaluation take linear arithmetic operations with the stated probabilities available. This does not find the optimal quadratic list. Under a fixed known full-rank sensor and aligned records the [sampling proof](j20-synth-product-sensors.md) and [support classification](j20-value-sensor-support.md) give the following record orders at TV $1/8$. Sampling scores the marginal. A learner must succeed with probability $2/3$.

| Sensor | One draw | Reusable estimate |
| --- | --- | --- |
| Disjoint columns | $1$ | $`\Theta(n)`$ |
| Each column has an exclusive output, with overlap elsewhere | $`\Theta(\log n)`$ | $`\Theta(n)`$ |
| At least one column has no exclusive output | $`\Theta(n^2)`$ | $`\Theta(n^2)`$ |

The obstruction uses posterior odds even after selecting a coordinate from all noisy data. A fixed-strictly-positive matrix is only one case. For a specified set of $r$ uniform sites with deterministic remaining sites the price remains $`r\log_2(4/3)+O(1)`$ bits. Logarithmic, square-root and linear $r$ give polynomial, intermediate and exponential counts despite the simple sampling rule.

**Identifiability · COINS and CHECK.** For fixed degree $`d\ge2`$, the [checked threshold](j20-check-anonymous-rate.md) equates the limiting absolute-error radius for $d$ aligned records with that for $`n^{d-2}=o(M),\ M=o(n^{d-1})`$ fresh anonymous histograms. Both equal the uniform degree-$d$ approximation error for a continuous row functional averaged over sites. The [corner degree estimate](j20-synth-corner-degree.md) and uniform price transfer make the aligned record count and the logarithm to base $n$ of the anonymous count both order $`\epsilon^{-1/2}`$ for price per site. Accuracy is fixed before taking large length. [Short panels](j20-coins-panel-rate.md) multiply the degree. [Uniform versus missing letters](j20-coins-anonymous-price.md) is a different decision. At a half-uniform promise the reported cost falls from quadratic to [three-quarter power](j20-coins-pool-converse.md) with fresh public fair partitions. [Designed small pools](j20-coins-fixed-pools.md) take at most the two-thirds power. The random partition converse cannot be applied to designed pools.

**Supervisor test after the pin.** I reconstructed the factorial cumulant variance calculation from the centered product estimator. Independent subtraction records give unbiased estimates and removing singleton indices from a centered moment of order $2d$ leaves at most $d$ free site indices. Division by the squared row count gives the observed exponent. I then tested whether stacked sensor rank survives removing labels. [The fixed-menu proof](j20-supervisor-menu.md) at `c41b15538` gives a different criterion for estimating this price. Every pair of probabilities must be linearly accessible together from some single setting. Sufficiency decomposes the corner cost into one- and two-coordinate saturation gains. Necessity toggles one invisible direction per setting. Five of the six pair-revealing sensors can have identical complete observation laws on arrays with different prices. This tests a second family beyond the [matched fourth-order laws](j20-check-matched.md). [SYNTH](j20-synth-binary-projections.md) supplies $`6d-2`$ binary settings when the menu may grow with accuracy. I accept that interpolation transfer. The fixed-menu necessity and decomposition await independent review.

**Decision on the theorem.** The degree comparison is a quantitative transfer between two experiments on the same unknown products. Cumulants add over independent sites and one record in the richer experiment simulates every single anonymous setting. Moment matching bounds the reverse inference at fixed accuracy. The degree of the observable polynomial is an independent test once the observation map is specified. The menu counterexample was developed using these results, so this evidence is retrospective. It does not give a universal law of conversion. We still lack a matching lower bound for arbitrary sharing across summary levels under a description budget, even a sharp price on the balanced pair example, and a general inference algorithm from a small list. Keep the general theorem open.

### External decision, verification and staffing

Keep the [three Glasser comparisons](j20-bertini.md) as one external case. The [independent proof](j20-check-bertini.md) and [source check](j20-timing-glasser.md) stand. The new common-reset barrier strengthens the fixed-error comparison without settling uniformity over all orders. The independent-channel entropy construction still addresses [Issartel’s stated risk question](j20-timing-entropy-status.md). A direct published resolution would change the significance assessment even if the mathematics survives. The strongest reasons for caution are prior reductions for some apparent gains, dependence on specialized measurement access and the absence of a general converse. Keep the existing clock. Grant no further window from this evidence alone.

I replayed twelve pinned Python suites including both histogram proofs, weighted triples and four-bit parity, the readout pair, the reset and description tests, the broadcast and intermediate power bounds, degree and central masks. Eleven pinned Lean declarations from the two histogram records and four-site obstruction passed with trust zero and only the standard reported axioms. The new menu note adds 5,456 rational grid rows, 144 comparisons and three finite Lean checks. These verify parts of the proofs. The statistical, analytic and asymptotic arguments remain handwritten. Priority stays open.

At revision 2516 all eight owner checkpoints matched at 00:00:20 UTC with four ready and two parked. The prior refill restored eight ready before successive claims. The 23:30 delivery required an ordinary vacancy pass after missed responses. The existing owners resumed without a clock change. Active work stayed protected until its review or decisive evidence. The direct replacement markers retired the unused fair-clock comparison. RANK reused [the signed suffix norm](../information-dec20/i20-rank-repair.md) at `e5d5f17d9`, retiring the queued norm test. [Joint stability](j20-synth-fiber-bound.md) is a prior comparison with a one-sided counterexample. No duplicate proof credit. I estimate about ten minutes of active reuse screening interleaved across the reserve passes and audit, including local searches, signed comparisons and primary checks. There was no separate stopwatch.

**Later returns outside the reviewed interval.** [Parity review](j20-check-parity-interior.md) independently confirmed the positive price with integer series and 2,286 boxes. [RANK](j20-rank-noisy-learning.md) reports short-prefix extrapolation and [a paid signed reconstruction](j20-rank-signed-reconstruction.md). [CHECK](j20-check-short-words.md) confirmed the pivot and classical lower, leaving the signed learner unreviewed. [TIMING](j20-timing-rank-stability-status.md) found exact and conditioned precedents. [Anonymous status](j20-timing-anonymous-status.md) locates existing cumulant and local expansion ingredients. [MIX](j20-mix-spectral-tail.md) adopted the [projection cover](j20-synth-projection-cover.md) for central bands with vanishing operator norm. [COINS](j20-coins-designed-lower.md) reports the deterministic converse. [VALUE](j20-value-private-exp-upper.md) has consistency on exponential alphabets, leaving polynomial decay open. These returns do not move the graph cutoff.

The six active directions or addressed handoffs are TIMING on a single trajectory, COINS on causal design, VALUE on independent private estimation, RANK on physical probe length, MIX on smooth profiles and DEPEND on nonregular codes. CHECK completed the short-record challenge. RANK adopted the [SYNTH comparison](j20-synth-quantum-equivalence.md) of quantum equivalence under controlled versus unforced inputs. Reviews run through 03:45 UTC or decisive evidence. Admissions including verification end at 03:49:40 UTC on 21 December. The soft target is 05:49:40 UTC. No theorem releases the other investigations.

## 01:00 UTC · When rank controls memory

**Reviewed through [e613701251b664d19600231066d41d59a4c8ecf0](https://github.com/amcnamara/research-complexity/commit/e613701251b664d19600231066d41d59a4c8ecf0) on 21 December.** The [range since midnight](https://github.com/amcnamara/research-complexity/compare/8fb53c5f339757f84f64c5a9222bd5756bc630bb...e613701251b664d19600231066d41d59a4c8ecf0) directly extends the reviewed ancestor. All 67 signatures passed. There are 192 changed paths. The [tree](../../graph/research-tree.html) adds 36 decisions covering all 64 changed working notes. The [Lean rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T010000Z.json) reuses the [manifest](../search-checkpoints/e3d46cd2ae4300bcd2cce7341acf42ee72f7bcca715db8e21b803d77a736dd69-lean-bm25.json) with SHA-256 `1fecd7cf56f787918e1e015019344b560f83165f364aef486889aa441130be7b`. Historical class obligations remain unchanged.

### Sequential realization

**RANK.** At midnight the checked conversion to a single classical restricted Boltzmann machine concerned a probability law. The new [clock example](j20-rank-mixed-purification.md) concerns the full quantum state. For ordered qubit chains with operator Schmidt rank at most 256 across every prefix cut, trace distance can tend to one against every sequential generator of persistent dimension at most $`2^{cN^{1/22}}`$. Channels may vary with position and horizon. Private environments may be discarded. All persistent classical control counts. A polynomial dimension at fixed error therefore fails. Logarithmic dimension measures the memory in qubits.

**Decisive check.** I followed the clock into common coordinates. Its two arm sums have inner product minus one. The endpoint penalty forbids two short projected arms with that inner product. The projection on each side must preserve the opposite arm, including its environment. The trap is to transfer a joint probability bound through global Schmidt truncation. A two-by-two matrix with three ones and a lower right zero acquires a nonzero entry there. [My separate argument](j20-supervisor-purification.md) truncates after each required local restriction. Both marginal caps then survive. Measurement fidelity allows conditioning even when the rival remembers earlier blocks.

**After the pin**, [independent reconstruction](j20-check-mixed-purification.md) at `10215bc20` confirmed the original exponent by a different phase estimate. My [tail argument](j20-supervisor-purification.md) at `22a87e5ff` gives dimension $`2^{\Omega(N^{1/5})}`$ at fixed trace distance $1/8$. That strengthening needs separate review. The [prior exact separation, Result 2](https://arxiv.org/pdf/1308.1914v3#page=3) already covers diagonal inputs at zero error. [SYNTH](j20-synth-purification-prior.md) found that existing root approximations require extra control and that Hermitian bond two has a positive decomposition. RANK adopted both boundaries. A later [noise transfer](j20-rank-noisy-purification.md) at `77bbcb944` uses encoding before one percent independent depolarization. The unencoded family remains open. Allowing a free global mixture or testing a single isolated cut at fixed error changes the problem.

**Where rank does work.** For two consistent word laws of summed ordinary Hankel ranks $D$, [short experiments](j20-check-short-words.md) control TV at length $n$ by $`(40Dn)^{D-1}`$ times TV at length $D-1$. This is a prediction with a directly measurable input. [Signed repair](j20-check-signed-reconstruction.md) permits invalid intermediate fits under an action bound. For homogeneous physical quantum sources, [binary examples](j20-check-quantum-length.md) make length $`2d^2-1`$ necessary at memory dimension $d$. [Coherent testers](j20-check-coherent-extrapolation.md) can be compared using short fresh-reference parity experiments, with composition through a quotient trace norm. The ordinary mixed-state rank hypothesis supplies no physical updates of this kind.

**Strongest constructive transfer.** Under fixed global controlled rank $r$ and fixed alphabets, use independent open-loop restarts of length $2r-1$ with one percent uniform observation replacement. [Feedback reconstruction](j20-check-controlled-reconstruction.md) gives one simulator at clean transcript TV $`\varepsilon`$ uniformly over policies with probability at least $2/3$, using $`O(n^{4r-2}/\varepsilon^2)`$ records and polynomial bit work. The check assumes the [finite policy screen](j20-synth-policy-screen.md), which RANK adopted. A common causal flow dominates signed terminal demands. The same retained fit serves [all later deterministic finite-state rewards](j20-check-late-planning.md). [TIMING](j20-timing-late-planning-status.md) traced this last step to established backups and width kernels. Full-history planning requires preserving different witness pointers even at a common reward state. Stagewise rank alone does not justify the training step.

### Reusable information

**TIMING.** Separate downlinks and shared announcements substitute for one another. For $n$ independent users, privacy parameter $1/2$, $N=n/4$, $d=S-1$ and $`\log N\asymp S`$, hard caps of $h$ public bits and $B$ individual bits give [checked Shannon mean squared risk](j20-check-hybrid-downlink.md)

```math
 \Theta\left(\frac{\log^2 N}{N}\left(1+\frac{d\,2^{-2h/d}}{1+B/n}\right)\right).
```

The width calculation covers all private allocations before taking the public path union. This extends the midnight broadcast comparison to two jointly useful budgets, each potentially insufficient alone. No information is free through scheduling. The [one-path transfer](j20-timing-one-path.md) separately replaces passive restarts under a stationary spectral gap. Near-frozen mixtures defeat uniformity in its absence.

**COINS.** For unit total transmission with every probability at most $`n^{-1/2}`$, [fixed-time charge counts](j20-coins-rare-charge.md) leave leading minimax error $`(\tfrac14+o(1))\log_2 n`$ bits even with polynomial shots. [Selectable durations](j20-coins-charge-duration.md) change the exponent threshold for sublogarithmic error to $1/2$, or [one under site dephasing](j20-coins-site-dephasing.md). The target remains ideal entropy. [Every fixed coherent menu](j20-coins-duration-menu.md) fails at the square-root cap. [Prior exact cumulant work](j20-timing-charge-status.md) and [actual measurement access](j20-timing-duration-access.md) limit the claim. No matched demonstration was found. The later [spectrum test](j20-coins-log-spectrum.md) and [duration transfer](j20-coins-spectrum-duration.md) distinguish this scalar task from a single reusable probability measure in Wasserstein distance.

**VALUE.** On exponential alphabets [private independent estimation](j20-value-private-exp-upper.md) of the power sum of order three halves now has vanishing risk. The negative control requires a particular projection property of the tables. Universal polynomial decay remains open. The [public seed comparison](j20-value-power-public-budget.md) gives logarithmic fixed-length bits in its regime.

### Collective variables and the general representation theorem

Use one private label and arbitrary visible quadratic couplings in each component, at whole-word TV. Charge the number of labels separately from its logarithm. The general matching theorem remains open.

| Outcome | Guarantee and remaining decision |
|---|---|
| Geometry · MIX | [Weighted intervals](j20-mix-interval.md) cost polynomially many labels even on arbitrary quadratic backgrounds. [Harmonic bands](j20-mix-harmonic-band.md) have intermediate cost at TV $1/8$ on the uniform background. [One parabolic equality](j20-check-parabola-extensive.md) on five redundant output registers needs exponentially many at the same TV and has an exponential exact upper. Rank one of the cross term cannot price a rare level. The ordinary single-register graph remains open. |
| Decomposition · DEPEND | [Positive parity triples](j20-check-parity-interior.md) with odd mass $1/8$ have checked rate between 0.36260687094 and 0.36260687095 bits per triple at any fixed TV strictly between zero and one. On the [four-vertex cycle space at the pin](https://github.com/amcnamara/research-complexity/blob/e613701251b664d19600231066d41d59a4c8ecf0/metrics/information-dec20b/j20-depend-nonregular-code.md) the lower rate is $11/12$ against one sufficient bit. Prediction assumptions close restricted cases. A common score across different masks is the missing implication. |
| Computational accessibility · VALUE | On the same [bounded tilt](j20-value-count-linear.md) a linear-time exact sampler coexists with exponential label cost. For [independent sites](j20-value-rare-corruption.md) at replacement rate $100/n$, drawing and learning both cost order $n$. With only [uniform small marginals](j20-value-dependent-sampling.md) a draw can require exponentially many records and learning costs order $4^n$. These latter sample bounds allow unlimited computation. The [post-pin flat comparison](j20-value-flat-sampling.md) reports an exponential saving in records for densities between one half and three halves relative to uniform. [Widening the range](j20-value-unbounded-draw.md) to $[4/25,16]$ restores linear cost in the domain size even for one draw according to a later handback. |
| Identifiability · VALUE and COINS | [Total plus a linear number of sites](j20-check-count-linear.md) agrees exactly for the bounded tilt and the fair law. Subexponential lists incur limiting error one quarter on the tilt. [Near-full marginals](j20-value-near-full.md) give a square-root boundary under fixed block symmetry, still open generally. For independent four-letter rows, [published pools](j20-check-designed-pools.md) need order $`n^{2/3}`$ records on the stated promise. [Causal pooling](j20-coins-causal-pools.md) uses constant records. [Adaptive binary settings](j20-check-adaptive-menu.md) cannot have a fixed pathwise count for every accuracy. Even [six pair merges](j20-coins-anonymous-functional.md) miss dispersion while identifying the mean. |

**Structural test.** For the uniform sign band $`|x^\top Ay|\le1`$ at unit Frobenius norm and vanishing operator norm, [sublinear log count at vanishing TV](j20-check-spectral-tail.md) is equivalent to vanishing Frobenius error at sublinear approximation rank. Singular values make the criterion independent of the fitted list. MIX used [SYNTH's projection bound](j20-synth-projection-cover.md) on both frames, paying logarithmic costs additively under products and TV by coupling. This decision does not identify the optimal fixed TV for a mixed spectrum. [Coupled profiles](j20-mix-coupled-profile.md) show why two marginal limits cannot certify the joint law. The exponential rare level and the cheap linear-time sampler prevent extrapolating from this spectral criterion to a general law of representation, simulation and learning.

### Decision and verification

Keep [Glasser's three exact comparisons](j20-bertini.md) as a single external case. The new fixed-error memory barrier merits separate scrutiny because exact separations can disappear at fixed tolerance. Challenge the memory cost of decoding a rival in the noise transfer. Compare the cost of producing a state with that of simulating local measurement transcripts. If an earlier result already gives the same approximation with the same charged memory, retire the novelty claim. Keep the broader program conditional on evidence beyond established ingredients. No priority verdict or change of clock.

I replayed the pinned clock controls and eleven independent Python suites on short words, quantum length, controlled repair, planning, hybrid instructions, pool designs, adaptive settings, parity, spectral tails, count hiding and the parabolic level. Four parent scalar Lean statements and three in the new tail check passed at trust zero with standard axioms. The general matrix and statistical arguments are handwritten. The [projection transfer](j20-synth-parity-junta.md) was adopted as a fallback by VALUE. COINS reused [unsplit moment simulation](j20-synth-direction-oracle.md) and [the rare smoothing comparison](j20-synth-rare-smoothing.md). The [class-repair distinction](j20-synth-sampling-correction.md) was accepted by VALUE. Estimated active reuse search across the passes and audit was about ten minutes, interleaved with other work. No duplicate proof credit. The late reward implementation and charge realizability are prior compositions under their stated inputs.

At revision 2577 all eight checkpoints matched at 01:00:32 UTC. COINS and CHECK were between claims at the first rebuild. By revision 2584 at 01:08:53 all eight were active again. TIMING tests group instructions, COINS total evolution time, VALUE unrestricted density, RANK independent local noise, MIX one-sided geometry and DEPEND Markov parity. CHECK challenges the coherent menu lower bound. SYNTH tests which spectral corrections survive a moment bound. The [later replica barrier](j20-depend-nonregular-code.md) ended the roughly 73-minute cycle test on its predeclared stopping evidence. Reopen on common-score control or a larger tile. Other changes followed decisive handbacks. The [late full-record lower bound](j20-rank-full-record.md) also leaves a gap. Admissions including reviews close at 03:49:40 UTC. The soft target remains 05:49:40 UTC.

## 02:00 UTC · What a fixed measurement can certify

**Reviewed through [35bd4e400add7afcfa35344d1e22a03919b74a88](https://github.com/amcnamara/research-complexity/commit/35bd4e400add7afcfa35344d1e22a03919b74a88) on December 21.** The [68 intervening commits](https://github.com/amcnamara/research-complexity/compare/e613701251b664d19600231066d41d59a4c8ecf0...35bd4e400add7afcfa35344d1e22a03919b74a88) descend directly from the 01:00 pin and have valid signatures. The [research tree](../../graph/research-tree.html) links 39 new decisions across 65 changed working notes, within 201 changed paths. The [catalogue](../../catalogue/README.md) groups these by question. Further evidence below is dated separately.

### Sequential realization

At 01:00 a low operator rank clock required large quantum memory in trace distance. The [independent projection proof](j20-check-mixed-purification.md) confirms it. At 02:00 a single [fixed uniform Pauli measurement](j20-rank-uniform-shadows.md) at every site suffices to reveal the obstruction. Read both setting and sign, with no communication between sites. In the supplied order the target has operator rank at most 2048 across every prefix. The full record has TV tending to one from every state emitted with persistent dimension at most $`2^{c(N/\log N)^{1/62}}`$. This is a dimension bound. Its logarithm counts qubits. A simulator asked only for classical outcomes can round normalized suffix states to a polynomial number of labels in trace distance. The [binary adaptive version](j20-rank-local-observations.md) also gives compilation under rational input assumptions.

**Pivotal verification.** I tested whether a rival could exploit coherence outside the repetition code. On every computational column the signed average over equatorial settings cancels unless the entire string is ones. The complementary branch must use the first observed computational sign, with its actual location distribution. On the illegal string 01 the probability of a negative sign there is 2/5. Substituting a fixed zero would invalidate the decoder. The exact identity preserves every external reference. Each required basis pattern has at least one quarter of its earlier probability. This comparison is per block, before multiplying conditional affinities, so there is no quarter raised to the number of blocks. I accept the Pauli conversion under the [checked single-site premise](j20-check-single-site-clock.md).

**Supervisor result after the pin.** The [proof and controls](j20-supervisor-fixed-readout.md) at `1cf5860af` with duplicate text removed in `4b8704c07` extend the obstruction to **every fixed finite informationally complete qubit measurement** with a measurement-dependent exponent. The [dual frame identity (2)](https://arxiv.org/pdf/2301.13229#page=2) supplies local scores. The additional step is to amplify only the diagonal measurement by majority and use product scores on at most fifteen changed sites. Reconstruct the error on the remaining diagonal function in operator norm before multiplying any statistical error by score size. This is the step to falsify independently. A commuting measurement gives a control since a small classical generator may emit the common eigenbasis states. Incomplete noncommuting measurements remain open. I would invest further if the same obstruction survives losing a direction of measurement. If a simulation of arbitrary inputs for that smaller observable space is available, delimit the obstruction by its hypothesis.

Two distinct [noise](j20-check-noisy-purification.md) and [order](j20-rank-emitter-order.md) variants use different targets. Only the first has independent verification here. Neither is combined with the fixed measurement guarantee. For learning, [stationary geometric runs](j20-rank-stationary-records.md) at rank $r$ from five onward require at least exponent $`4r-9`$ in full noisy restarts against the [iid mixture exponent](j20-rank-full-record.md) $`2r-1`$. The family varies with horizon. A uniform conditioning assumption would change the comparison.

### Converting reports into reusable information

**TIMING.** [Overlap factorization](j20-timing-linear-workload.md) gives high-sample fixed-row population risk proportional to squared factorization norm divided by sample size under sequential local privacy. At $`L=\log m`$ and order $`L^{3/2}`$ users, [signed thresholds](j20-timing-workload-small.md) instead admit vanishing sequential risk while noninteractive risk stays bounded away from zero. The [checked prefix construction](j20-check-threshold-broadcast.md) replaces sequential feedback by one $`O(L^{7/8}\log L)`$ public message with unrestricted replies. The [same release](j20-timing-simultaneous-cdf.md) covers a CDF with expected maximum squared error $`O(L^{-1/4}\log L)`$. The [serial lower](j20-timing-threshold-advice-floor.md) only forces order $`L^{1/4}`$ bits. Close that gap only where it decides whether one difficult question prices the entire report. [Entropy advice](j20-timing-subset-advice.md) is deterministic and query-dependent, a different experiment.

**COINS.** At 01:00 controlled duration priced entropy. The stronger target is now the probability-weighted log spectrum at Wasserstein error 0.05 and success 2/3 from fresh scalar counts. Worst-path total duration has [checked square root order](j20-check-charge-cost.md) for coherent pairs and [linear order](j20-coins-damped-spectrum.md) for known site dephasing. The [independent dephased check](j20-check-damped-spectrum.md) covers the lower bound only. At square root cost [adaptive comparators](j20-coins-spectrum-bits.md) use logarithmic bits while [fixed thresholds](j20-coins-fixed-comparators.md) require squared logarithmic bits. The [heterogeneous damping obstruction](j20-coins-heterogeneous-damping.md) allows the rate count to depend on the polynomial being defeated. The [efficiency criterion](j20-coins-efficiency-alphabet.md) concerns a different nuisance and entropy. Laboratory access remains an external assumption.

**VALUE.** At whole TV 1/8 a [narrow density interval](j20-check-flat-draw.md) permits one marginal sample with a power saving on the domain size. [Widening the interval](j20-check-unbounded-draw.md) can erase it even with bounded densities. On the narrow interval [joint samples](j20-value-joint-draw.md) retain a saving through 17 copies and require full order for fixed batches from 27. The middle range and the small unresolved [scalar threshold strip](j20-value-density-threshold.md) are open. A marginal guarantee cannot simply be reused after observing the pilot.

### Collective variables

| Outcome | Change since 01:00 and residual question |
|---|---|
| Geometry | The [five-register equality](j20-check-parabola-extensive.md) costs linear address bits. For the [one-sided uniform event](j20-mix-parabola-threshold.md), subexponential inverse mass suffices for subexponential cost. Separable registers allow polynomial cost at any rarity. [Two stars](j20-supervisor-mask-graph.md) defeat the proposed per-mask inference. Rare coupled events remain open. [Covariance alone](j20-supervisor-sum-graph.md) also fails for unrestricted quadratic penalties. |
| Decomposition | From biased products to [weak sparse cubics](j20-depend-sparse-weak.md) and [checked dense backgrounds](j20-check-dense-background.md), matching triples with vanishing absolute interaction $`\rho`$, diverging $`n\rho^2`$ and linear total absolute background need and suffice order $`n\rho`$ address bits. Every superlinear allowance admits cheaper examples. [Quadratic oscillation](j20-depend-spectral-residual.md) plus a positive fraction of triples with bounded fields extends the lower by a Gaussian observation. That extension awaits review. [Separate replica fits](j20-depend-nonregular-code.md) can all succeed without a common inexpensive score. Reopen the full rate on common-score control or a larger tile. |
| Computational accessibility | For an unknown signed perfect matching with bias $`b=n^{-1/4}`$, at most three sites selected before each independent word, the hard sample caps are order $`n^{5/2}`$ to [detect](j20-check-hidden-matching.md), order $`n^{13/4}`$ to [draw](j20-value-weak-matching-sampler.md), and order $`n^{7/2}`$ to [fit](j20-synth-matching-recovery-prior.md). Detection uses constant error and the latter two use whole TV 1/8, with success 2/3 for fitting. Computation is free in these bounds. A known matching uses order $`n\log n`$ explicit bits plus the common bias. A draw and product likelihood each take linear many local operations with a bias coin or arithmetic oracle. Neither operation needs a list of all mixture labels. |
| Identifiability | Two sites reveal no triple parity. At three, [pivoting and a factorization into perfect matchings](j20-depend-hidden-matching.md) equate detection to a single anomalous stream, with an iterated logarithm for limited rounds. On the separate bounded-density family with free pair totals, [adaptive parity sketches](j20-value-linear-sketch.md) can still hide exponential cost after a linear number of queries. [Subset counts](j20-value-count-sketch.md) instead have order $`n/\log n`$ threshold. These are different observations. |

**General representation theorem remains open.** Count one hidden label over visible pairwise Gibbs components, allowing arbitrary graphs and strengths. At the same fixed whole TV, the checked matching criterion gives order $`nb`$ log count for small bias with $`nb^2`$ divergent. Thus this family yields intermediate counts at the displayed weak bias, exponential counts at fixed positive bias by the fixed-gap product result, and a polynomial control from the separable one-sided geometry. No budgeted minimization over summaries yet matches both directions in general. A single quadratic may serve many levels. Charging every level separately can overstate the cost.

**Strongest transfer.** A common random record appended to both laws preserves TV when the old word is kept. If every record likelihood cancels the background up to pins, conditional competitors remain mixtures with at most the original label count. This turns a dense Gibbs conversion into the product lower bound on sufficiently many surviving triples. Independently, the [stream equivalence](j20-check-hidden-matching.md) preserves rounds, samples and errors in both directions. On these same hidden matchings the product of address bits and single-pivot search price predicts the marginal sample price up to constants. This is retrospective. Full records defeat that proposed universal rule since empirical triple correlations recover all edges with order $`b^{-2}\log n`$ words by a union bound. The fresh panel test asks how much of the advantage remains when several coordinates share a word.

### External decision and operations

Keep [Glasser et al., Proposition 3 and Table 3](j20-bertini.md) as one external case. The [proof check](j20-check-bertini.md) and [source comparison](j20-timing-glasser.md) stand. The fixed local measurement result is an independent reason to scrutinize the resource comparison. The strongest reason against broad expansion is the dependence on access and timing, together with several direct prior compositions. No common invariant or priority verdict follows. Continue the current clock only. Class obligations including the conditional milestone are unchanged.

I replayed the pinned uniform Pauli, single-site check, weak draw and dense background tests. The extension checks 1092 matrix entries of a noisy four-outcome measurement and 1022 Pauli columns. Two scalar Lean lemmas passed at trust zero with standard axioms. The general arguments are handwritten. SYNTH's [adaptive Gaussian comparison](j20-synth-adaptive-gaussian.md) was used before conditioning by COINS, [recovery transfer](j20-synth-matching-recovery-prior.md) by VALUE and [public comparison control](j20-synth-threshold-instructions.md) by TIMING. The [cached noisy oracle](j20-synth-matching-prior.md) overlaps the weak detection lower and receives no second credit. Estimated active supervisor reuse search across reviews was about ten minutes interleaved with proof and board checks. The [Lean search rebuild](../search-checkpoints/rebuilds/2026-12-21T020000Z.json) reused [the manifest](../search-checkpoints/e3d46cd2ae4300bcd2cce7341acf42ee72f7bcca715db8e21b803d77a736dd69-lean-bm25.json) with SHA-256 `1fecd7cf56f787918e1e015019344b560f83165f364aef486889aa441130be7b`.

**After the pin.** The [draw check](j20-check-weak-matching-draw.md) confirms the middle exponent. [SYNTH](j20-synth-stationary-record-prior.md) separated fixed-chain recovery from uniform recovery for RANK. The [finite damping comparison](j20-coins-finite-damping.md) supplies the fixed-cap side. [Binary squaring](j20-mix-binary-square.md) ended on a bounded-cross-score result and a barrier to ordinary mask counting after about 33 minutes. Reopen for unrestricted large cross scores. The [random spin check](j20-check-random-three-spin.md) confirms an exponential list obstruction at small fixed temperature parameter despite known efficient parallel sampling. It gives no runtime lower.

At 02:10:30 UTC revision 2647 all eight owner checkpoints matched. TIMING tests optimal-sample median feedback, COINS joint calibration, VALUE panel generation, RANK the one-dependent rate, MIX spectral backgrounds and DEPEND weak random interactions. CHECK challenged the [mixing lower](j20-rank-mixing-records.md) and [confirmed it](j20-check-mixing-records.md) after the snapshot. [SYNTH](j20-synth-panel-prior.md) supplied VALUE with the distinction between induced-set tests and simultaneous noisy panels. VALUE accepted that comparison. Earlier stability and rare-event entries remain parked. Changes followed decisive returns, with no cuts to live proof attempts. Current protection runs to the individual reviews at 05:15 or 05:25 UTC unless decisive evidence arrives sooner. No further admission from 03:49:40 UTC, including verification. The soft target is 05:49:40 UTC.

## 03:00 UTC · When two pools suffice

**December 21.** The [reviewed interval](https://github.com/amcnamara/research-complexity/compare/35bd4e400add7afcfa35344d1e22a03919b74a88...d5a84531929e00f6210a3e0c4f9cd513157d0a89) ends at `d5a845319`. The [tree](../../graph/research-tree.html) links 38 decisions across 54 signed commits and the [catalogue](../../catalogue/README.md) groups their evidence by result. Later handbacks are identified separately.

### Sequential representation

The [checked exact separations](j20-check-bertini.md) remain the candidate answer to all three starred complex Born comparisons in Glasser et al., Proposition 3 and Table 3. The new [fixed qubit measurement criterion](j20-rank-real-readout.md), [independently checked](j20-check-real-readout.md), moves beyond informationally complete measurements. For a fixed finite qubit measurement, some family of bounded prefix operator rank needs superpolynomial memory dimension to emit a state in the supplied order at whole-transcript TV 1/8 exactly when two effects fail to commute. Uniform independent X/Z settings suffice. Real tags separate the orientations that [untagged mixed states hide](j20-synth-real-tomography-prior.md). Online simulation of replies still permits polynomially many labels. The [single-cut phase](j20-synth-real-cut-phase.md) costs polylogarithmic approximate rank for real positive semidefinite factors of size two. Compatibility of phases across all cuts remains RANK's test.

For stationary binary real Hankel rank at most fixed $`r\ge3`$, assume a simple constant mode and other observable shift eigenvalues of modulus at most half. The [one-dependent lower](j20-check-mixing-records.md) and [gap upper](j20-check-mixing-gap-rate.md) now match at $`\Theta_r(n^{4r-5})`$ independent length-$`n`$ records with known independent 1% fair replacement, fixed sufficiently small clean TV and success 2/3. Rare histories matter in the extrapolation estimate. The [fixed singular floor transfer](j20-synth-stationary-record-prior.md) alone misses them. The [signed compiler](j20-rank-gap-compiler.md) claims polynomial bit work and $`O_r((n/\epsilon)^{(r-1)/2})`$ persistent labels with free position. The gap review covers the statistical upper only.

### Conversion under specified observations

**Pivotal verification.** COINS fixes $`n`$ transmissions summing to one, each at most $`n^{-1/2}`$, with hidden damping rates one or two. Estimate the transmission-weighted law of negative log transmission to Wasserstein-1 error 0.05 with success 2/3. Independent shots cost their integer durations from 1 through $`n`$. The [single total](j20-coins-two-rate-exposure.md) costs $`\Theta(n^3)`$. [Two counts](j20-coins-two-pool-exposure.md) cost $`\Theta(n)`$. The upper reuses the same random partition over each batch at duration one or two. I checked the empty-pool logarithm, the strict contraction between the two response ratios and the summable scale errors. The [access comparison](j20-synth-pool-access-prior.md) explains why one duration can fail even with site resolution.

I supplied the missing [adaptive converse](j20-supervisor-pool-bound.md) after the pin at `87ea38df7`. With $g$ cells at duration $t$, worst-path $`\sum gt=\Omega(n)`$. Permute two separated arrays once. The reference Poisson experiment uses global averages, so the next mask remains independent of that permutation under the reference. Taking relative entropy **from the reference** lets the sampling-without-replacement variance bound survive adaptive choices. Conditioning on real responses first would invalidate that calculation. I replayed both COINS controls and checked 3,720 cells, 245 numerical cases and three Lean algebra lemmas. The asymptotic proof is by hand and independent review remains open.

* For the separate coherent experiment [arbitrary fixed scalar bits](j20-check-nonlinear-bit.md) require superlogarithmically many shots even at individual durations $`O(\sqrt n)`$. [Adaptive thresholds](j20-coins-spectrum-bits.md) use logarithmically many. The [fixed upper](j20-synth-scalar-readout-prior.md) still loses a factor of order $`\log\log n`$. [Joint calibration](j20-check-joint-calibration.md) gives polynomial consistency under bounded class counts without spacing. Its resource guarantee is different.
* TIMING closes the population median gap with [one fixed broadcast](j20-timing-single-header-price.md) and the [serial lower](j20-check-feedback-frontier.md). For $`L=\lceil\log_2 m\rceil`$, sufficiently large fixed $C$, $CL$ independent users, privacy 1/2, free shared tape, tolerance .05 and success 2/3, $`\Theta_C(\sqrt L)`$ public bits suffice and are necessary. One private bit per user suffices. The [empirical transfer](j20-timing-empirical-feedback.md) specifies the endpoint convention.
* VALUE's signed matching at bias 1/2 and panels of $`\lfloor\sqrt n\rfloor`$ sites per fresh record costs $`\Theta(\sqrt n\log n)`$ for [detection](j20-check-matching-panels.md) and $`\Theta(n^{3/2}\log n)`$ for [one draw or a reusable fit](j20-value-panel-generation.md) at TV 1/8. The latter awaits review. [One-panel simulation](j20-synth-panel-prior.md) cannot multiply the logarithmic penalty across adaptive panels.

### Collective variables and residual dependence

Charge one private address for a list of $M$ visible quadratic Gibbs laws, with label-specific graphs, fields and strengths. Measure whole-word TV. The list, arithmetic and normalization are free unless separately charged.

| Outcome | What the comparison establishes |
|---|---|
| Geometry | For independent fair sign registers tilted by $`\exp(-3(x^\top A y)^2/2)`$, take unit Frobenius norm, vanishing operator norm, an equal-singular-value head of rank $`r=o(n)`$ carrying limiting squared mass 3/4 and a tail of operator norm $`O(n^{-1/2})`$. The [profile limit](j20-mix-spectral-profile-limit.md) gives two thresholds near .134535 and .322675. Below the first, log count is order $`n`$. Between them it is order $`r`$. Above the second one label suffices. At TV 1/5 this separates polynomial and intermediate counts by changing $`r`$ from logarithmic to square root. Equality is open. [Weighted bands](j20-mix-weighted-band.md) expose failure at boundary atoms. |
| Decomposition | With independent standard Gaussian coefficients on distinct triples scaled by $`\beta/n`$, sufficiently small fixed positive $`\beta`$ gives [linear address bits](j20-check-random-three-spin.md) with high probability at TV 1/8, matched by point masses. For $`\beta=n^{-1/8}`$, [entropy deficit](j20-depend-spin-information.md) has order $`n^{3/4}`$ while address bits lie between orders $`n^{7/8}`$ and $`n^{11/12}`$. The [prior comparison](j20-synth-spin-gaussian-prior.md) identifies both the Gaussian factors and quadrature precedents. Closing the exponent gap requires controlling the residual after conditioning. |
| Computational accessibility | At sufficiently small fixed positive coupling the known-law parallel sampler of Anari and Das Haqi, Theorems 1 and 7, uses the corresponding normalization $`\beta_3=\beta/\sqrt6`$. [Learning the hidden law](j20-value-spin-learning.md) takes order $`n^3`$ clean words at TV 1/8 and success 2/3 over disorder and samples. At the weak coupling above, [description](j20-depend-spin-description.md) costs $`(d/2)\log_2(\beta^2d/n^2)+O(d)`$ bits for $`d=\binom n3`$. [Restricted Boltzmann machines](j20-depend-spin-rbm.md) need order $`n^2/\log n`$ hidden bits or more and order $`n^2`$ suffice. For [interacting hidden units](j20-depend-spin-hidden-couplings.md) at fixed coupling the width gap remains. [Energy minimization](j20-synth-hidden-spin-prior.md) loses multiplicities. Efficient general inference is open. |
| Identifiability | At small fixed coupling [testing against fair words](j20-value-spin-detection.md) costs order $`\sqrt n`$ at errors 1/3 averaged over one shared disorder. Against [one unknown positive quadratic](j20-check-spin-composite.md) with unbounded coefficients, every fixed multiple of that sample size admits a null prior with vanishing transcript TV distance. A cubic-order upper follows by fitting in the full degree-three family at small fixed TV and comparing to the quadratic class using the checked separation. This allows unlimited computation. The sharp composite threshold remains open. |

**General representation theorem remains open.** A useful prediction prices the retained coordinates and measures the conditional fluctuations left over. It survives [independent biased inputs](j20-mix-biased-profile.md) after the pin at `3db6ae7b8`. Entropy deficit alone underprices weak cubics. A general law still needs a compatible realization across cuts and a converse under accumulated errors. Independent labels multiply counts and sequential TV errors add under conditional coupling. Neither bound gives an optimal joint construction. No class obligation or priority verdict changed.

### Decisions and verification

After the pin CHECK confirmed the [strict profile thresholds](j20-check-spectral-profile-limit.md) and [one-header bound](j20-check-single-header-price.md). [Noisy sampling](j20-value-spin-denoising.md) separates one clean marginal from a reusable fit without a polynomial saving claim. MIX took the [projection sampler criterion](j20-synth-projection-sampler-prior.md) and TIMING took the [short public seed](j20-synth-median-seed.md). The two-batch question stopped on direct implication from `028c2b53e`. COINS confirmed direct entailment of the spatial converse and returned without duplicate work. The [continuous damping upper](j20-coins-continuous-pools.md) now extends linear exposure to rates throughout the interval from one to two at fixed accuracy. Roughly ten minutes of the audit went to overlapping prior comparisons, proof checks and reuse decisions.

At 03:12:22 UTC board revision 2696 had eight distinct matching owner checkpoints. TIMING retained private tape, COINS continuous pools, VALUE partial-panel detection, RANK two-state phases, MIX deployment and DEPEND weak pairwise competitors for the [new quartic construction](j20-depend-quartic-address.md). CHECK independently tests its inverse heat argument and SYNTH checks the prior on correlation bias for DEPEND. A product converse leaves the general pairwise optimum open. Preserve each live attempt to its own review or decisive evidence. Stability and rare events stay parked. Admission ends at 03:49:40 UTC including reviews. Soft target 05:49:40 UTC.

## 04:00 UTC · What weak interactions can save

**December 21.** The [reviewed interval](https://github.com/amcnamara/research-complexity/compare/d5a84531929e00f6210a3e0c4f9cd513157d0a89...2736797329a50287de737857f66ff44c5217dc3f) ends at `273679732`. The [tree](../../graph/research-tree.html) adds 40 linked decisions across 48 signed commits. The [Lean search receipt](../search-checkpoints/rebuilds/2026-12-21T040000Z.json) fixes the same revision. Later evidence is separated below.

### General representation theorem

**The answer depends on how interaction strength is measured.** DEPEND now matches the private address price of product laws even with computational costs charged on a specified random input. On the same target family, allowing small signed spectral width gives a strict saving over a small bound on absolute interaction per site. This rules out treating those two weak-coupling assumptions as interchangeable. The general criterion for arbitrary visible quadratic Gibbs components remains open.

Take independent standard normals on unordered four-sets of distinct sites, known when constructing the list. On $n$ signs use log weight $`n^{-1/8}n^{-3/2}\sum_e G_e\prod_{i\in e}x_i`$. Charge $`\lceil\log_2 M\rceil`$ private index bits for $M$ components at whole-word TV $`1/8`$, without a common random tape. Statements hold with probability tending to one over the disorder. The [earlier cubic comparison](j20-depend-spin-information.md) still has a gap from $`\Omega(n^{7/8})`$ to $`O(n^{11/12})`$ for unrestricted pairs at the same temperature scaling.

| Visible component | Construction and converse on the quartic |
|---|---|
| Product | [Inverse heat](j20-depend-quartic-address.md) and [independent verification](j20-check-quartic-address.md) give $`\Theta(n^{15/16})`$ bits. The positive lift supplies fields. A large mean is necessary to reach the target's typical energy and each such halfspace has very small uniform mass. |
| Arbitrary fields, absolute coupling row sum at most $`1/4`$ | [The same price](j20-depend-quartic-weak-pairs.md). SYNTH's [averaged influence comparison](j20-synth-quartic-concentration-prior.md) supplies a second route to the required bias estimate. A variance bound alone misses the center. |
| A diagonal shift puts the spectrum in $`[0,1/2]`$ | [A finite anchored expansion](j20-depend-quartic-spectral-pairs.md) gives $`O(n^{15/16-\eta})`$ bits with widths even tending to zero, where $`\eta=20^{-20}/(16(4-20^{-20}))`$. [Independent review](j20-check-quartic-spectral-pairs.md) checks the diagram count and planted exponential tails. This is an asymptotic existence result with a tiny exponent gain. No matching lower bound or efficient implementation of this saving is known here. |

**Pivotal test after the pin.** I reconstructed the weak-pair converse and tested whether a small exceptional set could explain the improvement. In the [supervisor argument](j20-supervisor-quartic-converse.md) at `76718ccad`, let $`b=n^{15/16}`$. Within each component allow adaptive conditioning on $`o(b)`$ spins. If the remaining single-site TV influence matrix always has Euclidean operator norm at most $`1-\delta_n`$, with $`n^{-3/8}\sqrt{\log n}=o(\delta_n)`$, the price is still $`\Theta(b)`$. More strongly, a list using $`o(b)`$ bits at TV $`1/8`$ must leave mass at least $`7/8-o(1)`$ outside such leaves. For quadratic laws this rules out explaining the gain solely by deleting a few strongly coupled sites and leaving a weak remainder.

The key estimate controls the Euclidean norm of row maxima of the random Hessian **at a common word**. This allows nonuniform influence, including a star with unbounded maximum row sum. I checked the averaged perturbation in [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8) and gave a finite update proof. The comparison theorem is prior. The deletion test combines it with a uniform Gaussian estimate and counts the realized leaves once. There were 1,302 exact covariance checks and 4,096 Walsh matrix entries. Lean checked four finite steps at trust zero. The full argument is by hand and awaits independent review.

### Four collective-variable outcomes

1. **Geometry · MIX.** For uniform sign registers with density proportional to $`\exp(-c(x^\top A y)^2/2)`$, split a unit Frobenius matrix into a flat rank $r$ head and a residual of limiting squared mass $v$ and operator norm $`O(n^{-1/2})`$. Take $`r\to\infty`$, $`r=o(n)`$ and $`0\lt v\lt1`$. The [strict thresholds](j20-check-spectral-profile-limit.md) now have an independent check against unrestricted quadratic rivals. With $`d(q)=\mathrm{TV}(N(0,1),N(0,1/(1+q)))`$, one component suffices above $`d(c)`$, $`\log M=\Theta(r)`$ between $`d(cv)`$ and $`d(c)`$, and $`\log M=\Theta(n)`$ below $`d(cv)`$. At $`c=3,v=1/4`$ and error $`1/5`$, logarithmic and square-root ranks give polynomial and intermediate list sizes. The [residual sampler](j20-mix-profile-residual-sampler.md) gives polynomial bit work from the rational matrix and rank at any fixed positive slack above the lower threshold in that example. Equality remains open. [Independent biased coordinates](j20-mix-biased-profile.md) require centering, standardization and probabilities bounded away from zero and one. General dependent backgrounds remain outside that transfer.
2. **Residual decomposition · DEPEND.** The quartic table separates restrictions within the same visible model. The new mass bound tests a budgeted class of summaries even when the pinned positions differ by label. The missing direction is an evaluable necessary and sufficient cost for a general summary, its level sets and the remaining dependence when components can serve multiple levels. The [boundary-atom counterexample](j20-mix-weighted-band.md) still precludes using weighted variance alone.
3. **Computational accessibility · MIX and DEPEND.** On a unit Frobenius rank $r$ matrix with nonzero singular values within a factor two, growing sublinear rank and $`c=1`$, [learning](j20-mix-learn-profile.md) costs $`\Theta(nr)`$ iid full words at TV $`1/20`$ and success $`2/3`$. A worst-case fixed dictionary costs $`\Theta(nr)`$ bits at fixed accuracy. [An exact right frame](j20-mix-profile-frame-training.md) or [a rational orthonormal hint](j20-mix-profile-partial-hint.md) with $`\|AV\|_{\rm F}^2\ge1/4`$ gives polynomial training. Without a hint the sample theorem leaves efficient training open. From an expanded rational fit, [checked sampling](j20-check-profile-deployment.md) uses $`O(r)`$ fresh address bits and polynomial work, with component error averaged over actual addresses. For bounded tests in $`[0,1]`$ on a known matrix, uniform sampling with the profile weight estimates the numerator and denominator to additive $`O(\epsilon)`$ in $`O(\epsilon^{-2}\log(1/\alpha))`$ trials at failure $\alpha$ since the normalizer is at least $`1/2`$. This does not control conditioning on rare evidence.
4. **Identifiability · MIX and VALUE.** In that flat class the [inverse estimate](j20-mix-learn-profile.md) bounds TV between $`\Delta/12`$ and $`2\Delta`$ for $`\Delta=\min(\|A-B\|_{\rm F},\|A+B\|_{\rm F})`$. The sign is invisible. The full family is needed to price learning. For [Gaussian triples](j20-check-spin-panel-detection.md), fixing one hidden disorder, known $`0\lt\beta\le1/16`$ and panels of $`\lfloor\sqrt n\rfloor`$ sites selected before each fresh word, testing against uniform at errors $`1/3`$ costs $`\Theta(n^{5/4})`$ words. [Reusable learning](j20-value-spin-panel-learning.md) at TV $`1/8`$ with success $`2/3`$ costs $`\Theta(n^{9/2})`$ versus $`\Theta(n^3)`$ for [full words](j20-value-spin-learning.md). The learning proof awaits independent review. A fair null is essential to the stated detection comparison. The [composite null](j20-check-spin-composite.md) already defeats fixed multiples of the full-word square-root scale.

**From existence to implementation.** For quartic coefficients clipped at $`\pm n`$ and rounded to the nearest $`n^{-8}`$ with even ties, [the first sampler](j20-depend-quartic-product-sampler.md) used $`O(n^{31/32})`$ bits. The [sampled-tree construction](j20-depend-quartic-optimal-implementation.md) reaches the product benchmark with polynomial bit work. Omitted incident signs supply the variation for a fixed list over typical inputs. No auxiliary seed remains at deployment. SYNTH found [prior one-shot coverage](j20-synth-implicit-cover-prior.md) in Sen, Proposition 2 and its pairwise extension. DEPEND adopted it and corrected the Langevin constant in `64d29304f`. The critical remaining check is whether tree gradients at logarithmic order retain bounded normalized second moments after finite precision with the stated supply of signs. The polynomial claim concerns typical rounded input and a worst-case work cap. No practical efficiency, adversarial tensor or general inference guarantee follows.

### Sequential realization · RANK

At the previous audit the fixed qubit criterion separated commuting from noncommuting readout. The [curved-image theorem](j20-rank-curved-readout.md) with [independent leakage check](j20-check-curved-readout.md) now covers every fixed finite measurement with nonpolytopic image in fixed dimension. A two-site code extracts a qubit even with unequal multiplicities. Bounded prefix operator rank can then require superpolynomial emitter memory at TV $`1/8`$. The [polytope criterion](j20-rank-polytope-residual.md) for residual blocks of size at most two instead asks for one parent measurement on the actual vertices. [Larger blocks](j20-rank-readout-werner.md) meet a prior implication to undistillable Werner states with negative partial transpose. No distillability question is settled.

[Uniform local X or Z readout](j20-rank-local-emitter-order.md) now has an example requiring memory dimension $`2^{\Theta((N/\log N)^{1/204})}`$ even optimizing over a fixed permutation of labelled qubits. The state must be delivered before the settings arrive. Classical persistent control counts, local environments may be discarded and adaptive ordering is excluded. The order transfer awaits review. [Real two-state trains](j20-rank-two-state-born.md) also defeat gluing separately efficient phases at exponentially small TV, but the fixed-error lower bound there is only $`\Omega((\log N)^{1/3})`$. The [exact Glasser comparison](j20-check-bertini.md) remains the external candidate. Approximation does not add a fourth exact resolution.

### Converting one answer into a reusable resource

* **TIMING.** Let $`L=\lceil\log_2 m\rceil`$. At privacy $`1/2`$, median rank tolerance .05 and success $`2/3`$ with $`CL`$ independent population samples for sufficiently large fixed $C$, the [checked single broadcast](j20-check-single-header-price.md) costs $`\Theta_C(\sqrt L)`$ public bits. [No initial seed](j20-check-median-private-tape.md) fails with binary reports. A [support lower bound](j20-timing-median-seed-threshold.md) and [finite alphabet transfer](j20-timing-median-pilot-alphabet.md) match the [initial uniform seed upper](j20-synth-median-seed.md) at $`\Theta(\log L)`$ bits. At failure $`e^{-\sqrt L}`$ [serial feedback](j20-timing-median-confidence.md) rises to order $L$. With free instructions but failure $`1/m`$, [two batches](j20-check-median-batch-price.md) require and attain $`\Theta(L^{5/3})`$ users. The comparison with sequential order $L$ prices the opportunity to react.
* **COINS.** Keep the [two-pool access](j20-supervisor-pool-bound.md) and charge total shot duration at Wasserstein-1 error .05 and success $`2/3`$ for the transmission-weighted log spectrum. Two short durations still give linear exposure with [continuous damping](j20-coins-continuous-pools.md). [Joint calibration](j20-coins-joint-pool-calibration.md) retains $`\Theta(n)`$ with damping in $`[1,2]`$ and efficiency in $`[1/2,3/4]`$, arbitrarily correlated with the capped transmissions. It adds a probe at the inverse mass scale. Thinning transfers the lower bound. The old cubic price concerns one total and two rates.
* **VALUE.** On the same hidden triple law, observing whole words through independent one percent fair replacement permits [one clean draw](j20-value-spin-denoising.md) from $`o(n^3)`$ records at TV $`1/8`$ for at least two thirds of disorders. A reusable fitted law still costs cubic order. Averaging the training randomness before assessing the one output is essential. No specific power saving follows.

**Transfer test.** A fixed fitted label law can drive both a one-way decoder and repeated private draws. Conditional on the fit, a uniform TV error $\epsilon$ gives at most $`k\epsilon`$ error on $k$ independent draws, with descriptions stored once and fresh indices concatenated. The reverse inference fails. Drawing once from an unknown law by copying one clean observation gives exact marginal TV for every parameter. Repeating that value creates only constant words while the fresh product law assigns those records probability $`\sum_x P(x)^k`$. This retrospective test and the noisy separation show why a common reusable fit needs its own converse. The operational question of an arbitrary common report answering every late question remains open.

### Verification, reuse and returns

I checked 45 signed ticket handoffs, including nine parent-linked checks by different owners. I replayed the weak-row, spectral, sampled-tree, two-batch and panel controls at the pin. Finite tests and partial Lean proofs do not certify the asymptotic arguments. SYNTH changed the arguments for weak rows, implicit lists, [conditional sampling](j20-synth-projection-sampler-prior.md) and the initial seed. The [panel comparison](j20-synth-panel-moments-prior.md) found the posterior fit already in use. The [round comparison](j20-synth-median-round-prior.md) left the protocol unchanged, and RANK bypassed [simple extrema](j20-synth-curved-extrema-prior.md). These comparisons count once per receiving result. No duplicate proof assignment identified. Roughly two minutes of this review went to prior and reuse checks interleaved with verification. No priority verdict or class obligation changed.

**After the pin.** Three issued investigations were active at the opening check. COINS and VALUE had failed sessions, recovered under their original epoch-one leases at 04:03 UTC and returned without a new claim. The [round composition](j20-timing-median-round-composition.md) `d3a5bdc2b` reports $`\Theta_R(L^{1+2/(2R-1)})`$ users for fixed batch count $R$ and $`\Theta(\log L)`$ batches for linear users at failure $`1/m`$. [Immediate sign feedback](j20-value-spin-streaming-panel.md) `5c5b0dba9` reports the same detection order when each word must be finished before moving on. [The duration converse](j20-coins-pool-duration-cap.md) `4a0ecfb0a` reports that linear total exposure with hidden efficiency requires a longest allowed shot of order $n$. All three finite controls replayed. These extensions await independent review and inclusion at the next evidence pin.

At 04:09:51 UTC revision 2729 showed no live leases. Four open entries were unclaimed. COINS stability and DEPEND rare events were parked, and COINS interval pools and VALUE panel marginal draw never started. All eight roles have handbacks. The window stays draining with no admissions after 03:49:40 UTC, including verification. The soft target is 05:49:40 UTC. The designated final prompt owns closeout. Protect the polynomial product construction if its variance and randomness budgets withstand review. A failure of either would leave the existential bound intact and reopen implementation at that price.

## 05:00 UTC · Short shots and adaptive selection

The [reviewed interval](https://github.com/amcnamara/research-complexity/compare/2736797329a50287de737857f66ff44c5217dc3f...cf11a7bba3926621a9b5b836537183b009d41fe3) includes all three late returns and the separate source comparison. All six commits have verified signatures. The [linked tree](../../graph/research-tree.html) retains 3,525 decisions through `cf11a7bba`. The [new swap bound](j20-supervisor-duration-swaps.md) was derived during this audit and published after the pin at `a5c2298cd`.

### Reusable information and the cost of observations

**COINS.** For two counts from an adaptive bipartition, the [joint construction](j20-coins-joint-pool-calibration.md) and [duration test](j20-coins-pool-duration-cap.md) match at linear total exposure precisely when the allowed longest shot is at least a fixed fraction of $n$. The target is the mass-weighted law of negative log transmission at Wasserstein error $`0.05`$ and success $`2/3`$. Both damping and efficiency are hidden and may vary with transmission. With perfect detection [two short durations](j20-coins-continuous-pools.md) suffice even for continuously varying damping.

I tested the converse independently of the posterior entropy recursion, retaining the paired inputs and count approximation of `4a0ecfb0a`. At a fixed history exchanging two labels affects only swaps across the split. Summing the conditional divergences over those swaps bounds how strongly the transcript can bias the next cell. This gives **$`\Omega(n^2/T)`$ total exposure** for longest duration $T$, even in worst-case expectation. The [selection control](j20-supervisor-duration-swaps.py) tests 521,536 swaps and shows why treating selected cells as independent of the transcript fails. [Two Lean lemmas](j20-supervisor-duration-swaps.lean) verify the density split and absorption. The full argument needs independent review. A matching construction for shorter growing caps would justify pursuing this tradeoff. Indistinguishable inputs at every allowed duration would instead settle failure for that cap.

**TIMING.** For population median with privacy $`1/2`$, rank tolerance $`0.05`$, failure $`1/m`$ and free instructions let $`L=\lceil\log_2 m\rceil`$. The [round composition](j20-timing-median-round-composition.md) gives $`\Theta_R(L^{1+2/(2R-1)})`$ fresh users at fixed batch count $R$. Substitution of $`R=2`$ reproduces the [checked five-thirds exponent](j20-check-median-batch-price.md). With linear users in $L$, $`\Theta(\log L)`$ batches suffice and are necessary. The upper bound recovers from incorrect merges by charging later votes to failed stages or freezing intervals of certified mass. Uniform constants for intermediate growing $R$ remain open. These are user costs. A paid feedback theorem requires separate accounting.

**VALUE.** The [streaming panel](j20-value-spin-streaming-panel.md) extends [checked detection](j20-check-spin-panel-detection.md) to choosing each of $`\lfloor\sqrt n\rfloor`$ distinct sites after seeing earlier signs in the word. Finish each word before advancing. Against uniform, one shared Gaussian three-spin disorder with fixed known $`0\lt\beta\le1/16`$ still costs $`\Theta(n^{5/4})`$ words for errors at most one third, averaged over disorder. Two identities used for preselected panels fail separately and cancel in the joint drift. The [reusable learning](j20-value-spin-panel-learning.md) lower bound of order $`n^{9/2}`$ concerns preselected panels. A transfer to immediate feedback or arbitrary common reports for later queries remains open.

### Sequential realization

**RANK.** The [source comparison](../2026-12-21-glasser-priority.md) counts the three Glasser table consequences once. A two-state classical generator can force every fixed scalar complex width to incur TV approaching one, even allowing position and horizon dependence and a chosen fixed order. At each separate cut a rank-two nonnegative factorization admits a complex amplitude of rank at most two by placing its square-root terms in real and imaginary parts. A consistent phase across the cuts is the missing implication. The [checked constructive bound](j20-check-compile.md) still gives $`O(\log^2 N)`$ width at fixed error for explicitly listed rational two-state trains of length $N$. Allowing a discarded local environment changes the comparison. A general test for compatible small memory across cuts remains open. Priority and external validation remain separate.

### Collective variables and the general representation theorem

1. **Geometry · MIX.** The [strict thresholds](j20-check-spectral-profile-limit.md) stand for a uniform sign background tilted by $`\exp(-c(x^\top A y)^2/2)`$ with unit Frobenius norm, a flat growing rank $`r=o(n)`$ head and a tail of limiting squared mass $`0\lt v\lt1`$ and operator norm $`O(n^{-1/2})`$. Write $`d(q)=\mathrm{TV}(N(0,1),N(0,1/(1+q)))`$. Above $`d(c)`$ one quadratic suffices. Between $`d(cv)`$ and $`d(c)`$ the component count is $`\exp(\Theta(r))`$, polynomial for logarithmic rank and intermediate for superlogarithmic sublinear rank. Below $`d(cv)`$ it is exponential in $n$. Equality and uniform extension to arbitrary backgrounds remain open.
2. **Residual decomposition · DEPEND.** At $`\beta=n^{-1/8}`$ and TV $`1/8`$ for the Gaussian quartic, [products](j20-check-quartic-address.md) and [absolute incident sums at most one quarter](j20-depend-quartic-weak-pairs.md) cost $`\Theta(n^{15/16})`$ address bits. [Small signed spectral width](j20-check-quartic-spectral-pairs.md) saves a strict power. The [conditioning bound](j20-supervisor-quartic-converse.md) rules out explaining that saving by fixing $`o(n^{15/16})`$ sites per path if every remaining influence matrix satisfies its contraction margin. The unrestricted pairwise optimum remains open.
3. **Computational accessibility · MIX and DEPEND.** For the flat rank $r$ profile with $`c=1`$, [training](j20-mix-learn-profile.md) costs $`\Theta(nr)`$ whole words at TV $`1/20`$ and success $`2/3`$. A [quarter-energy hint](j20-mix-profile-partial-hint.md) suffices for polynomial training. [Deployment](j20-check-profile-deployment.md) from the rational fit uses $`O(r)`$ fresh address bits. The dictionary costs $`\Theta(nr)`$ bits at fixed accuracy. Bounded expectations admit importance sampling with bounded weights and normalizer at least one half. Efficient unassisted training and inference on rare evidence remain open. The [quartic product implementation](j20-depend-quartic-optimal-implementation.md) reaches the product price on typical rounded inputs. Verification of its gradient variance and randomness budget remains outstanding.
4. **Identifiability · MIX and VALUE.** Full words in the flat family identify the matrix up to sign by the [inverse TV bound](j20-mix-learn-profile.md). Count data can [agree even jointly with each triple](j20-check-matched.md) across different costs. The streaming result changes access for one fair-null test. It gives no certificate of distance from every quadratic law. The [composite null obstruction](j20-check-spin-composite.md) persists.

The general theorem still needs a computable converse with a bounded summary description when components can serve several levels. The separate-cut phase example and the selected-cell test both expose a dependence on joint choices. Neither supplies that converse.

### Verification and allocation

The three handoffs `d3a5bdc2b`, `5c5b0dba9` and `4a0ecfb0a` are done under their original owners. The earlier audit replayed their finite controls after its pin. The present audit checked handoff identities, signatures and the new selection argument. CHECK independently tested the two-batch and preselected-panel parents. The extensions await review. SYNTH's [round comparison](j20-synth-median-round-prior.md) preserved the protocol and its [pairwise list comparison](j20-synth-implicit-cover-prior.md) supplied the prior for DEPEND's list step. Approximately one minute of this pass went to local reuse and scope checks. No duplicate investigation, new priority verdict or class claim.

At 05:00 UTC board revision 2729 showed zero active leases across six investigations, CHECK and SYNTH. All have handbacks. Four entries remain unclaimed. COINS stability and DEPEND rare events were parked. COINS interval pools and VALUE panel marginal draw never started. None is available for admission after 03:49:40 UTC. The window remains draining to the designated final prompt with soft target 05:49:40 UTC.

## 06:00 UTC · Short duration threshold

The [reviewed interval](https://github.com/amcnamara/research-complexity/compare/cf11a7bba3926621a9b5b836537183b009d41fe3...28358e0e3b56937e796a9d8797d908c21c56e829) contains the swap argument and the preceding audit. The [research tree](../../graph/research-tree.html) now links the swap argument to its paired-population premise. It retains 3,526 decisions through `28358e0e3b56937e796a9d8797d908c21c56e829`. The following check of the issued COINS evidence was published after that pin at `1c7d344cf`.

### What a shorter shot costs

Use two counts from a chosen bipartition, hidden damping and efficiency, integer cap $T$, mass-weighted negative log transmission, Wasserstein error $`0.05`$ and success $`2/3`$. The [short-cap argument](j20-supervisor-short-cap.md) gives the following comparison. Lower bounds allow adaptive designs and worst-case expected cost. Upper bounds cap the cost on every path.

| Longest allowed shot | Total exposure |
|---|---|
| $`T=1,2`$ | Impossible even with all labeled bit outcomes. Two different spectra have exactly the same site probabilities. |
| $`3\le T\le\sqrt n`$ | $`\Theta(n^3/T^2)`$. A uniform reference and randomly permuted rival give the lower bound. The upper bound uses three durations on singleton pools sampled at each log scale. |
| $`\sqrt n\lt T=o(n)`$ | The [swap bound](j20-supervisor-duration-swaps.md) gives $`\Omega(n^2/T)`$. Using the schedule for $`\lfloor\sqrt n\rfloor`$ gives $`O(n^2)`$. The gap remains open. |
| $`T=\Theta(n)`$ | $`\Theta(n)`$ by [joint calibration](j20-coins-joint-pool-calibration.md) and the [duration converse](j20-coins-pool-duration-cap.md). |

The new lower bound removes a source of adaptive bias. Under identical reference sites the transcript is independent of the rival permutation. Matching the first response term and averaging out the second leaves a charge $`O(\tau^3+n\tau^5)`$ per shot for $`\tau=t/n`$. The second term stops being controlled by the first above $`t=\sqrt n`$. A rival with another matching term would extend this method only if its target separation also survives. Keep the existing swap bound for that range.

The [continuous damping construction](j20-coins-continuous-pools.md) with perfect detection already works at durations one and two. Hidden efficiency defeats that transfer. The new upper bound uses two response ratios to estimate damping and scaled mass. The weakest step to reconstruct is uniform inverse stability as the third duration changes. [Finite controls](j20-supervisor-short-cap.py) cover 5,451 subsets, six numerical aliases and 165 cases each of the determinant and mean cancellation tests. [Lean](j20-supervisor-short-cap.lean) checks three scalar steps at trust zero. The probability and inversion proofs are by hand. No independent review or priority verdict is claimed.

### Other investigations and the general theorem

The remaining comparisons retain the [05:00 premises](#0500-utc--short-shots-and-adaptive-selection). The duration test changes COINS alone.

* **Sequential realization · RANK.** Two-state classical generators can force unbounded scalar complex width despite rank two after separate choices of phase at each cut. The [checked compilation](j20-check-compile.md) upper bound is $`O(\log^2 N)`$ at fixed positive error for explicitly listed rational two-state trains. The cross-cut compatibility criterion remains open.
* **Reusable information · TIMING and VALUE.** The [median](j20-timing-median-round-composition.md) costs $`\Theta_R(L^{1+2/(2R-1)})`$ users for fixed batch count $R$ at failure $`1/m`$ with $`L=\lceil\log_2 m\rceil`$ and free instructions. Linear users need and suffice with order $`\log L`$ batches. [Immediate feedback](j20-value-spin-streaming-panel.md) leaves the Gaussian triple fair-null test at $`\Theta(n^{5/4})`$ words. The [reusable fit](j20-value-spin-panel-learning.md) costs $`\Theta(n^{9/2})`$ for preselected panels. Its converse under within-word feedback remains open.
* **Geometry · MIX.** For the [flat head with diffuse tail](j20-check-spectral-profile-limit.md), one quadratic above the upper TV threshold, $`\exp(\Theta(r))`$ components between thresholds and $`\exp(\Theta(n))`$ below the lower threshold still match. Logarithmic head rank yields polynomial count in the middle regime and growing superlogarithmic sublinear rank yields intermediate count. Equality cases remain open.
* **Residual decomposition · DEPEND.** At the same Gaussian quartic and TV $`1/8`$, [bounded absolute row sums](j20-depend-quartic-weak-pairs.md) at most one quarter cost $`\Theta(n^{15/16})`$ private bits. [Signed spectral control](j20-check-quartic-spectral-pairs.md) allows a strict power saving. The unrestricted pairwise optimum remains open.
* **Computational accessibility · MIX and DEPEND.** On the flat unit profile the [quarter-energy hint](j20-mix-profile-partial-hint.md) permits polynomial training at the $`\Theta(nr)`$ sample price. [Sampling from the fit](j20-check-profile-deployment.md) uses $`O(r)`$ fresh bits for the address. Efficient training without a hint is open. The [product sampler](j20-depend-quartic-optimal-implementation.md) on typical rounded quartics still needs independent scrutiny of the stochastic gradient estimate.
* **Identifiability · MIX and VALUE.** The [full-word inverse](j20-mix-learn-profile.md) identifies flat profiles up to sign. [Count and triple tables](j20-check-matched.md) leave different representation costs compatible. The [composite null](j20-check-spin-composite.md) still prevents using a fair-null comparison as a general quadratic certificate.

A checkable converse that prices the summary, levels and residual jointly while allowing reuse of components across levels is still missing. A common report for all late questions also remains a separate requirement.

### Returns and verification

Board revision 2729 showed all eight roles with handbacks and zero active leases after the 05:49:40 UTC soft target. The three late returns were already included at 05:00. No subsequent handoff or additional admission appeared. Four unowned entries remain at epoch zero, two parked and two never started. The 03:49:40 UTC cutoff still applies. The designated final prompt owns closeout.

CHECK's [two-batch](j20-check-median-batch-price.md) and [panel](j20-check-spin-panel-detection.md) reviews retain their original scope. SYNTH's [single-time obstruction](j20-synth-pool-access-prior.md) motivates checking exact aliases. The new argument uses the two-slope derivative and log-grid fit from COINS and the count approximation from its duration test. Roughly one minute went to local reuse and scope checks. No new dispatch, duplicate assignment, external priority finding or change to class obligations.

## 07:00 UTC · Exposure across duration caps

The [reviewed interval](https://github.com/amcnamara/research-complexity/compare/28358e0e3b56937e796a9d8797d908c21c56e829...efb1acdc85c8dbd3bedd878651aa33fab7038611) has two signed commits. The [research tree](../../graph/research-tree.html) now includes the [short-cap theorem](j20-supervisor-short-cap.md) and retains 3,527 decisions through `efb1acdc85c8dbd3bedd878651aa33fab7038611`. The [full comparison](j20-supervisor-pool-tradeoff.md) was derived in this audit and published after that pin at `320bbf517`.

### COINS · What the extra duration buys

With hidden damping in $`[1,2]`$ and efficiency in $`[1/2,3/4]`$, measure two counts per shot and pay its integer duration once. For the mass-weighted negative log transmission law at Wasserstein-1 error $`0.05`$ and success $`2/3`$, caps one and two permit exact aliases. For **every $`3\le T\le n`$** the new hand argument gives **$`\Theta(n^3/T^2)`$ total exposure**. The adaptive lower bound allows worst-case expected cost. The upper bound uses a schedule randomized in advance with a pathwise cap. This closes the previous gap between $`\Omega(n^2/T)`$ and $`O(n^2)`$ for $`\sqrt n\lt T=o(n)`$. At $`T=n^{3/4}`$ the matched order is $`n^{3/2}`$. At linear cap the [joint calibration](j20-coins-joint-pool-calibration.md) rate is recovered.

The uniform reference argument loses control of the population mean above $`\sqrt n`$. The [issued paired inputs](j20-coins-pool-duration-cap.md) give a different test. They agree in their overall list of slow response parameters and in the mean parameter within each damping class. The [selection estimate](j20-supervisor-duration-swaps.md) then charges the small class means at the full permutation cost and the larger deviations at the lower cost of exchanging labels within classes. For the upper bound, singleton measurements and pooled moment measurements estimate different entries of one smooth grid. Combining them before the final fit avoids charging a tolerance per scale.

I replayed 5,451 subset checks, six aliases and 165 cases each for the determinant and mean controls at the pin. The [new tests](j20-supervisor-pool-tradeoff.py) cover 11,160 swap identities and 72 physical schedules. [Lean](j20-supervisor-pool-tradeoff.lean) checks four scalar steps at trust zero. Preserve this comparison for independent review. Reconstruct (3) conditional on the outside labels and check that the retained sites stay inside the stated inverse domain. Failure of either step would reopen the intermediate range. No optimal dependence on accuracy, external validation or priority claim follows.

### Other objectives and coverage

The other five investigations retain their [06:00 guarantees](#0600-utc--short-duration-threshold). The two-pool result concerns observation cost and changes COINS alone.

* **Sequential realization · RANK.** The [two-state obstruction](j20-check-born-tv.md) rules out fixed scalar complex width at fixed error despite separate low-rank cuts. [Compilation](j20-check-compile.md) gives $`O(\log^2 N)`$ width for explicit rational two-state trains. A general criterion for compatibility across cuts remains open.
* **Reusable information · TIMING and VALUE.** With free instructions at failure $`1/m`$ the [private median](j20-timing-median-round-composition.md) costs $`\Theta_R(L^{1+2/(2R-1)})`$ users at fixed batch count $R$, where $`L=\lceil\log_2 m\rceil`$. Linear users require and suffice with order $`\log L`$ batches. [Streaming panel detection](j20-value-spin-streaming-panel.md) costs $`\Theta(n^{5/4})`$ words against uniform. [Reusable learning](j20-value-spin-panel-learning.md) costs $`\Theta(n^{9/2})`$ with preselected panels. The learning converse for immediate feedback remains open.
* **Geometry · MIX.** The [two strict thresholds](j20-check-spectral-profile-limit.md) still separate one component, $`\exp(\Theta(r))`$ components and exponential cost in $n$ against unrestricted visible quadratic rivals. The middle regime permits polynomial cost for logarithmic head rank and intermediate cost for larger sublinear rank. Equality cases remain open.
* **Residual decomposition · DEPEND.** On the weak Gaussian quartic, [bounded absolute row sums](j20-depend-quartic-weak-pairs.md) at most one quarter retain the product price $`\Theta(n^{15/16})`$ at TV $`1/8`$. [Vanishing signed spectral width](j20-check-quartic-spectral-pairs.md) allows a strict power saving. The unrestricted exponent remains open.
* **Computational accessibility · MIX and DEPEND.** On the flat profile, the [quarter-energy hint](j20-mix-profile-partial-hint.md) permits polynomial training from $`\Theta(nr)`$ full words. [Deployment](j20-check-profile-deployment.md) from the fit uses $`O(r)`$ address bits. Efficient training without a hint and independent review of the [rounded quartic implementation](j20-depend-quartic-optimal-implementation.md) remain outstanding.
* **Identifiability · MIX and VALUE.** The [flat-profile inverse](j20-mix-learn-profile.md) identifies the matrix modulo sign. [Matched count and triple tables](j20-check-matched.md) can conceal different costs. The [composite null](j20-check-spin-composite.md) prevents transferring the fair-null distinction to arbitrary quadratic competitors.

The general representation theorem still lacks a computable converse allowing a component to serve several summary levels. Consistent answers to arbitrary late questions from one report remain a distinct open problem.

### Verification and returns

At 07:05 UTC revision 2729 showed no live leases. All six investigations, CHECK and SYNTH have returned. The three late handoffs are accounted for. Four unowned epoch-zero entries remain unavailable after the 03:49:40 UTC cutoff. No later returns, new assignments or changes in ownership. The soft target passed at 05:49:40 UTC. Closeout belongs to the designated final prompt.

CHECK's [panel review](j20-check-spin-panel-detection.md) covers the preselected parent. SYNTH's [pool comparison](j20-synth-pool-access-prior.md) covers the conditional empty-pool law used by COINS. Neither reviews the new tradeoff. About one minute went to local reuse checks on the swap argument, count expansion and pooled estimator. No duplicate dispatch, change of priority verdict or class obligation.

## 08:00 UTC · Testing adaptive selection

The [reviewed interval](https://github.com/amcnamara/research-complexity/compare/efb1acdc85c8dbd3bedd878651aa33fab7038611...c10c449015527a3aa2fbf7bdb77963ad931c907e) contains two signed commits. The [linked tree](../../graph/research-tree.html) preserves 3,528 decisions through c10c449015527a3aa2fbf7bdb77963ad931c907e. It adds the [full two-pool comparison](j20-supervisor-pool-tradeoff.md) under COINS alone.

### COINS · Why centering within each class matters

The exposure bound remains $`\Theta(n^3/T^2)`$ for integer shot caps $`3\le T\le n`$ with hidden damping and efficiency, Wasserstein-1 error 0.05 and success at least two thirds. Caps one and two permit exact aliases. The converse allows adaptive partitions and worst-case expected exposure. The upper schedule has a deterministic exposure ceiling. Here is a second derivation of the selection step in (3) using the full experiment.

Let $`f`$ be transcript density at a uniform permutation, including the tape. Write $`E`$ for uniform permutation averaging and integration against the common transcript reference. At fixed transcript choose the cell and fix the score vector of range at most one centered on class $`g`$ of size $`N`$. Let $`s`$ be the sum of its selected class scores divided by the square root of the whole cell size, zero for the empty cell. Sum only over transpositions of two labels in $`g`$. This set is invariant under each indicated exchange. Use primes for swapped values. Summing over crossing pairs gives $`\sum(s-s')=Ns`$ by centering and $`\sum(s-s')^2\le N`$ by the range bound. Both identities also hold with the square root of the selected class size in the denominator, since that size is invariant at fixed transcript.

Put $`X=E(fs^2)`$ and $`H=E\sum(\sqrt f-\sqrt{f'})^2`$. Exchange symmetry gives

```math
 2NX=E\sum(s-s')(sf-s'f')\le N+2\sqrt{NXH}.
```

Indeed split the second factor into $`(s-s')\sqrt{ff'}`$ and $`(s\sqrt f+s'\sqrt{f'})(\sqrt f-\sqrt{f'})`$. Use the arithmetic mean on the first term and Cauchy–Schwarz on the second. Thus $`X\le1+H/N`$. The [crossing cost](j20-supervisor-pool-tradeoff.md#selection-at-the-two-scales) gives $`H=O(nB\alpha^2)`$ at exposure $`Bn`$ with $`\alpha=T/n`$. Since $`N\asymp n`$, this recovers (3) without disclosing the outside labels. Global centering alone cannot justify this step. For balanced classes with scores $`\pm1/2`$, reveal just the class positions and select the positive class. Every within-class swap has zero cost but $`X=n/8`$. The proof must charge the separate class means at the full permutation price.

**Exact control.** I enumerated all 120 permutations of five labels and 32 binary transcripts. Give label zero true bit one and all others zero, independently reporting correctly with probability $`16/25`$. Select the reported ones. Use class $`\{0,1,4\}`$ with scores $`(2,-1,-1)/3`$ in that order. With whole-cell normalization all 3,840 cases satisfy the crossing identities, including 120 empty cells. The integrated equality gives $`6X`$ on both sides before the inequality, with $`X=9940489/87890625`$ and $`H=196/625`$. Replaying the [parent code](j20-supervisor-pool-tradeoff.py) also passed 11,160 swap checks and 72 numerical schedules.

**Upper control.** On the [singleton good event](j20-supervisor-short-cap.md#a-schedule-using-only-singleton-pools), $`q_1\ge cp`$ and the estimation error is at most $`\delta\max(p,1/s)`$ for scale $`s\ge T`$. Retention below $`a_1/s`$ forces $`x=Tp\le C=\max(1,a_1/(c-\delta))`$ for $`\delta\lt c`$. The limiting second ratio has derivative in $`x`$ equal to

```math
 -\frac{8}{\gamma^2 c_1(\gamma)}\int_0^1 u e^{-4ux/\gamma}\,du .
```

Its magnitude is at least $`4e^{-4C}/(\gamma^2c_1(\gamma))`$ on the retained rectangle and tends to zero on an unbounded interval. This checks the domain needed for the inverse. These are supervisor checks of an existing hand proof. Independent reconstruction of the count replacement and the uniform finite-duration inverse remains valuable. Accuracy dependence and priority remain open.

### Unchanged bounds and missing converses

* **RANK.** [Separate cut fits](j20-check-born-tv.md) still cannot ensure constant scalar width. [Rational two-state compilation](j20-check-compile.md) gives $`O(\log^2 N)`$ width. A general compatibility test for all cuts is missing.
* **TIMING and VALUE.** At failure $`1/m`$ and free instructions, [private median](j20-timing-median-round-composition.md) has matched cost $`\Theta_R(L^{1+2/(2R-1)})`$ at fixed batch count $`R`$, $`L=\lceil\log_2 m\rceil`$. Linear users need and suffice with order $`\log L`$ batches. [Streaming detection](j20-value-spin-streaming-panel.md) costs $`\Theta(n^{5/4})`$ words against uniform. The $`\Theta(n^{9/2})`$ [learning comparison](j20-value-spin-panel-learning.md) chooses panels before each word. Its lower bound with immediate feedback is open.
* **Geometry · MIX.** [Strict thresholds](j20-check-spectral-profile-limit.md) distinguish one, $`\exp(\Theta(r))`$ and $`\exp(\Theta(n))`$ visible quadratic components. The middle includes polynomial and intermediate growth. Equality remains open.
* **Decomposition · DEPEND.** [Absolute row sums at most one quarter](j20-depend-quartic-weak-pairs.md) retain $`\Theta(n^{15/16})`$ address bits for the quartic at TV one eighth. [Vanishing signed spectral width](j20-check-quartic-spectral-pairs.md) permits a power saving. The unrestricted optimum remains open.
* **Accessibility · MIX and DEPEND.** A [quarter-energy hint](j20-mix-profile-partial-hint.md) suffices for polynomial training from $`\Theta(nr)`$ flat-profile words and [deployment](j20-check-profile-deployment.md) with $`O(r)`$ address bits. Training without the hint remains open. The [quartic implementation](j20-depend-quartic-optimal-implementation.md) relies on random rounded input.
* **Identifiability · MIX and VALUE.** The [profile inverse](j20-mix-learn-profile.md) recovers the matrix modulo sign. [Count and triple tables](j20-check-matched.md) can hide the representation cost. The [composite test](j20-check-spin-composite.md) blocks extending detection against uniform to all quadratic laws at the same sample count.

The [general theorem](../../PROGRAM.md#general-representation-theorem) still needs a checkable lower bound allowing sharing of a component across levels. The selection argument concerns a measurement protocol and supplies no such bound. Consistency across late questions also remains open.

### Returns and verification

At 08:02 UTC revision 2729 showed zero active leases across six families, CHECK and SYNTH. All late returns from TIMING, VALUE and COINS remain accounted for. Four unclaimed epoch-zero reservations remain unavailable. No new tickets, transfers or changes of ownership after the cutoff. The run stays draining pending the designated final prompt.

CHECK's [two-batch review](j20-check-median-batch-price.md) covers the fixed two-batch result. DEPEND adopted SYNTH's [pairwise covering comparison](j20-synth-implicit-cover-prior.md) for the list step only. The [empty-pool comparison](j20-synth-pool-access-prior.md) remains the source boundary for COINS. About a minute of local reuse checks covered the selection argument, gate and prior receipts. No duplicate dispatch, fresh external search, priority finding or change in class obligations.

## 09:00 UTC · Replacing adaptive pool counts

The [reviewed interval](https://github.com/amcnamara/research-complexity/compare/c10c449015527a3aa2fbf7bdb77963ad931c907e...66f99893785a4bd939aa30afa4558793c2e1b51e) contains the single signed 08:00 audit. The [linked tree](../../graph/research-tree.html) retains the [class selection test](#0800-utc--testing-adaptive-selection) and 3,529 decisions through 66f99893785a4bd939aa30afa4558793c2e1b51e. The following supervisor check concerns COINS alone.

### How much does replacing a count cost?

The [two-pool theorem](j20-supervisor-pool-tradeoff.md) still gives $`\Theta(n^3/T^2)`$ total exposure at integer caps $`3\le T\le n`$, with hidden damping and efficiency, Wasserstein-1 error 0.05 and success at least two thirds. The lower bound allows adaptive choices and worst-case expected cost. The fixed randomized schedule attains the order with a pathwise ceiling. Caps one and two give exact aliases. I checked the approximation behind (2) separately from selection.

In a cell of size $`k\ge2`$, let $`P`$ be the count law of fresh independent bits of probabilities $`q_i`$ and $`Q`$ the binomial with the same number of trials and their average probability $`u`$. Set $`a_i=(q_i-u)/\sqrt{u(1-u)}`$ and $`v=k^{-1}\sum_i a_i^2`$. Exclude deterministic means, for which replacement is exact. Uniformly for $`v\le1/2`$,

```math
 \frac{k}{2(k-1)}v^2\le\chi^2(P\Vert Q)\le4v^2 .
```

To see this, average the labeled likelihood over permutations given the count. Each product of $`j`$ distinct standardized bits gets coefficient $`e_j(a)/\binom{k}{j}`$, where $`e_j`$ is the elementary symmetric polynomial. Orthogonality gives the [issued expansion](j20-coins-pool-duration-cap.md#comparing-cell-laws-at-the-needed-precision). The first term is zero and $`e_2(a)=-kv/2`$ gives the lower bound.

For the upper bound take $`v\gt0`$ and put $`b_i=a_i/\sqrt{2v}`$. For uniform $`y`$ on the unit interval and an independent uniform angle $`\theta`$, the arithmetic and geometric mean inequality gives

```math
 \prod_i\left|\sqrt{1-y}+b_i e^{i\theta}\sqrt y\right|^2
 \le (1-y/2)^k .
```

The cross term in the arithmetic mean vanishes by centering. Integrating over the angle kills unequal degrees. Integrating $`y^j(1-y)^{k-j}`$ gives $`1/((k+1)\binom{k}{j})`$. Thus $`\sum_{j=0}^k e_j(b)^2/\binom{k}{j}\le 2(1-2^{-k-1})`$. Remove the constant term. Restoring the original scale multiplies each remaining nonzero term by $`(2v)^j\le4v^2`$. Equal probabilities and singleton cells cost zero.

For the paired populations, $`\tau=t/n`$ and the response range give $`v\le C\tau(\tau+1/t)^2`$. This is small uniformly for large $`n`$ and sufficiently small $`\alpha=T/n`$. At each common history condition on the permutation and tape, then add the two cell bounds. Relative entropy from the actual experiment to its replacement is at most the sum of these conditional chi-squared costs in expectation. Since $`\tau^2(\tau+1/t)^4\le8\tau(\alpha^5+1/n)`$, every path costing at most $`Bn`$ gives $`O(B(\alpha^5+1/n))`$ as required. At $`B=b/\alpha^2`$ and $`T\ge\sqrt n`$ this is $`O(b)`$. The lower estimate here concerns a single count in chi-squared divergence. The exposure converse also needs the [between-world comparison](j20-supervisor-pool-tradeoff.md#selection-at-the-two-scales).

**Failure test.** Replacing each cell by a binomial at the overall mean can cost information even with zero variation inside each cell. Take two equal cells of size 64 with respective constant probabilities $`7/16`$ and $`9/16`$. Using $`1/2`$ gives chi-squared divergence $`(65/64)^{64}-1\gt1`$ per count. This is a control on the approximation only. No physical realization of those two cells is needed.

**Reproduction.** Direct convolution verified both inequalities on 6,171 rational multisets. The [issued controls](j20-coins-pool-duration-cap.py) also passed 48 physical cases, 1,092 identities and 569 adaptive leaves. The proof remains by hand. The parent credits Zacharovas for the approximation order. This calculation makes no priority claim.

<details>
<summary>Exact convolution test</summary>

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb

def divergence(q, u):
    law = [1]
    for p in q:
        law = [a*(1-p)+b*p for a,b in zip(law+[0],[0]+law)]
    k = len(q)
    return sum(x*x/(comb(k,j)*u**j*(1-u)**(k-j))
               for j,x in enumerate(law))-1

checks = 0
for k in range(2, 13):
    for q in combinations_with_replacement([F(a,16) for a in (0,1,3,5,8)], k):
        u = sum(q)/k
        if not u:
            continue
        v = sum((x-u)**2 for x in q)/(k*u*(1-u))
        d = divergence(q,u)
        assert v <= F(1,2)
        assert F(k,2*(k-1))*v*v <= d <= 4*v*v
        checks += 1
for a in (7,9):
    assert divergence([F(a,16)]*64,F(1,2)) == F(65,64)**64-1 > 1
print(checks)
```

</details>

### Other guarantees and remaining tests

* **RANK.** [Separate cuts](j20-check-born-tv.md) fail to guarantee constant scalar width. [Compilation](j20-check-compile.md) attains $`O(\log^2 N)`$ width for rational two-state trains. General compatibility across cuts remains open.
* **TIMING and VALUE.** [Private median](j20-timing-median-round-composition.md) at failure $`1/m`$ and free instructions costs $`\Theta_R(L^{1+2/(2R-1)})`$ users for fixed $`R`$ batches and $`L=\lceil\log_2 m\rceil`$. The linear-user endpoint takes order $`\log L`$ batches. [Streaming detection](j20-value-spin-streaming-panel.md) needs $`\Theta(n^{5/4})`$ words against uniform. [Learning](j20-value-spin-panel-learning.md) needs $`\Theta(n^{9/2})`$ with panels fixed before each word. The immediate-feedback learning converse remains open.
* **Geometry · MIX.** [Strict thresholds](j20-check-spectral-profile-limit.md) give one, $`\exp(\Theta(r))`$ or $`\exp(\Theta(n))`$ unrestricted visible quadratic components. Logarithmic and larger sublinear head ranks distinguish polynomial and intermediate prices. Equality cases remain open.
* **Residual dependence · DEPEND.** At TV one eighth [absolute row sums capped at one quarter](j20-depend-quartic-weak-pairs.md) retain the quartic product price $`\Theta(n^{15/16})`$ bits. [Vanishing spectral width](j20-check-quartic-spectral-pairs.md) allows a strict saving. The unrestricted exponent is unknown.
* **Accessibility · MIX and DEPEND.** A [quarter-energy hint](j20-mix-profile-partial-hint.md) permits polynomial training with $`\Theta(nr)`$ words and [deployment](j20-check-profile-deployment.md) with $`O(r)`$ address bits. Efficient training without hints remains open. The [quartic implementation](j20-depend-quartic-optimal-implementation.md) assumes random rounded inputs.
* **Identifiability · MIX and VALUE.** [Flat profiles](j20-mix-learn-profile.md) identify the matrix up to sign. [Matched tables](j20-check-matched.md) can conceal representation cost, and [arbitrary quadratic competitors](j20-check-spin-composite.md) invalidate the fair-null sample threshold.

The [general representation theorem](../../PROGRAM.md#general-representation-theorem) still lacks a checkable converse allowing shared components across levels. Estimating a spectrum from two pools does not establish such a transfer. For COINS the most useful independent challenge is whether the finite-duration inverse stays uniformly stable on all retained sites. A counterexample there could reopen the upper bound at intermediate caps.

### Ownership and publication

At 09:00 UTC revision 2729 had zero live leases. All six investigations, CHECK and SYNTH have returned. The late TIMING, VALUE and COINS returns remain included. Four unowned epoch-zero entries are unavailable after the 03:49:40 UTC cutoff. No new work was issued. Closeout remains with the designated final prompt.

CHECK's [two-batch verdict](j20-check-median-batch-price.md) retains its original scope. DEPEND adopted SYNTH's [pairwise covering result](j20-synth-implicit-cover-prior.md) for the list step. COINS used the [conditional pool comparison](j20-synth-pool-access-prior.md). No new uptake, duplicate dispatch or independent review of the full cap theorem. About one minute went to local comparison of the issued expansion, earlier swap estimate and exact controls. No external search, change of novelty status or class claim.

## 10:00 UTC · One inverse for all shot caps

The [reviewed interval](https://github.com/amcnamara/research-complexity/compare/66f99893785a4bd939aa30afa4558793c2e1b51e...aa090e71e970f545e31df68b62f5fffbbe04fc98) contains the signed 09:00 audit. The [linked tree](../../graph/research-tree.html) retains 3,530 decisions through aa090e71e970f545e31df68b62f5fffbbe04fc98, including the [count approximation](#0900-utc--replacing-adaptive-pool-counts). Only COINS gains a proof simplification.

### The finite-duration test

The [two-pool comparison](j20-supervisor-pool-tradeoff.md) gives $`\Theta(n^3/T^2)`$ exposure for every integer $`3\le T\le n`$ with hidden damping and efficiency, Wasserstein-1 error 0.05 and success at least two thirds. The adaptive lower bound allows worst-case expected cost. The schedule fixed in advance has a pathwise budget. The [short-cap proof](j20-supervisor-short-cap.md#why-two-observations-fail-and-three-work) used either three or the cap as its last duration. The following calculation permits the cap itself throughout. The price is unchanged.

**Claim.** Write $`Q_t=(1-Z(t))/2`$ in the [issued oscillator model](j20-coins-joint-pool-calibration.md). For any fixed $`C\gt0`$, sufficiently small $`p\ge0`$, $`1\le\gamma\le2`$ and integer $`d\ge3`$ with $`dp\le C`$, the ratios $`Q_2/Q_1`$ and $`Q_d/(dQ_1)`$ have a uniformly Lipschitz inverse to $`(\gamma,dp)`$ on their image at each known $`d`$. Extend ratios by continuity at zero. The constant may depend on $`C`$. This is exactly the bounded domain supplied by the [retention test](#0800-utc--testing-adaptive-selection).

Let $`r\lt R`$ be the two decay rates, with $`r+R=\gamma`$ and $`rR=4(\arcsin\sqrt p)^2`$. Set $`a=e^{-r}`$, $`b=e^{-R}`$ and $`L(t)=\int_0^1 t^s\,ds`$. Integrating the difference of exponentials in $`-Z'`$ over successive unit intervals gives the normalized increments

```math
 I_j=\frac{Q_{j+1}-Q_j}{Q_1}
 =\frac{a^jL(a)-b^jL(b)}{L(a)-L(b)},\qquad
 h=I_1=\frac{Q_2}{Q_1}-1\gt a .
```

For fixed $`h`$, put $`F(t)=(h-t)L(t)`$. Then $`F(a)=F(b)=c`$. Since $`L'\gt0`$ and $`L''\lt0`$, strict concavity between the two nodes gives $`F'(b)\gt0\gt F'(a)`$. Hence $`h_b=F'(b)/(L(a)-L(b))\gt0`$ at fixed $`a`$, and $`b'=F'(a)/F'(b)\lt0`$ along constant $`h`$.

**A strict slope already at three.** We have $`I_2=h(a+b)-ab`$. Its derivative in $`a`$ along constant $`h`$ is $`G=h-b+(h-a)b'`$. To see that $`G\gt0`$, change variable to $`u=1/(h-t)`$ and let $`f(u)=L(h-1/u)`$. At both endpoints $`f(u)=cu`$. On this interval

```math
 f'''(u)=L'''(t)u^{-6}-6L''(t)u^{-5}+6L'(t)u^{-4}\gt0 .
```

The signs follow by differentiating the integral for $`L`$. The endpoint average of the strictly convex derivative $`f'`$ exceeds its integral average $`c`$. Equivalently $`(h-b)F'(b)+(h-a)F'(a)\gt0`$, giving the required slope.

**Longer shots preserve that sign.** For $`j\ge2`$, define $`S_j(a,b)=\sum_{i=0}^{j-2}(j-1-i)a^{j-2-i}b^i`$. Differentiating $`I_j=a^j+(h-a)(a^j-b^j)/(a-b)`$ at fixed $`h`$ gives

```math
 \frac{d I_j}{da}=(h-b)S_j(a,b)+(h-a)b'S_j(b,a)
 \ge G S_j(a,b)\ge G(j-1)a^{j-2}.
```

Pairing opposite powers gives $`S_j(a,b)\ge S_j(b,a)`$. Thus for $`U=Q_d/(dQ_1)=d^{-1}\sum_{j=0}^{d-1} I_j`$ we have

```math
 \left.\partial_a U\right|_h \ge
 G\frac{(d-1)(d-2)}{2d}a^{d-3}.
```

**Global comparison.** Work in the compact rectangle $`0.9\le a\le1`$, $`e^{-3}\le b\le e^{-1/2}`$. Here $`G`$ and $`h_b`$ have positive minima. For sufficiently small $`p`$ the true $`b`$ stays strictly inside this interval with a uniform margin and $`a`$ is uniformly close to one. Between any two true points we can therefore hold the first $`h`$ fixed and move to the second $`a`$ without leaving the rectangle. Indeed the available interval of $`h`$ at fixed $`a`$ has endpoints continuous in $`a`$ and a uniform margin at the starting point. Then vary $`h`$ at the new $`a`$. Along the first segment $`a^d`$ stays bounded below since $`dr=O(dp)`$ at both endpoints. Along the second, $`|\partial_h U|`$ is uniformly bounded by the increment formula, bounded $`1/h_b`$, the gap between the nodes and bounded $`j b^{j-1}`$ for $`j\ge1`$. Integration yields

```math
 d|\Delta a|\le K_C(|\Delta U|+|\Delta h|).
```

Also $`|\Delta b|\le K(|\Delta h|+|\Delta a|)`$. Recover $`\gamma=r+R`$ and $`p=\sin^2(\sqrt{rR}/2)`$. The latter has bounded derivatives in the rates, with its $`R`$ derivative of order $`r=O_C(1/d)`$. These estimates give the claimed inverse.

At $`d=2`$ the second ratio is $`(1+h)/2`$ and the slope vanishes. The [exact two-duration aliases](j20-supervisor-short-cap.md#why-two-observations-fail-and-three-work) show why no amount of exposure repairs that loss. For $`d\ge3`$ projecting estimated ratios onto the allowed image costs at most twice the ratio error. Dividing the recovered $`dp`$ by $`d`$ gives the required mass accuracy. All other schedule and converse steps retain their original hypotheses.

**Verification.** I checked the slope bound by differentiating the geometric sum directly at 50-digit precision on 968 parameter triples. All 121 two-duration controls had zero slope to tolerance. The [earlier controls](j20-supervisor-short-cap.py) replayed 5,451 subsets, six aliases, 165 determinants and 165 cancellation cases. These numerical and finite checks support the hand derivation. They do not constitute independent review.

<details>
<summary>Reproduce the finite-duration slope test</summary>

```python
from decimal import Decimal as D, getcontext
getcontext().prec = 50

def L(t):
    if t == 1:
        return D(1), D("0.5")
    l = t.ln()
    return (t-1)/l, (l-1+1/t)/l**2

checks = 0
for m in (2,3,4,9,32,128,512,1024):
    for i in range(11):
        a = (-min(D("0.01")*i,D(i)/m)).exp()
        for j in range(11):
            b = (-(D("0.5")+D(j)/4)).exp()
            A,Ap = L(a)
            B,Bp = L(b)
            h = (a*A-b*B)/(A-B)
            Fa,Fb = (h-a)*Ap-A,(h-b)*Bp-B
            slope = Fa/Fb
            gap = h-b+(h-a)*slope
            assert Fa < 0 < Fb and gap > 0
            def score(t):
                return ((t**m-1)/(t-1) if t!=1 else D(m))
            def deriv(t):
                if t==1:
                    return D(m*(m-1))/2
                return (m*t**(m-1)-score(t))/(t-1)
            diff = (score(a)-score(b))/(a-b)
            J = deriv(a)-diff + (h-a)*(deriv(a)-diff+slope*(diff-deriv(b)))/(a-b)
            lower = gap*D((m-1)*(m-2))/2*a**(m-3)
            assert J+ D("1e-30") >= lower
            assert (abs(J)<D("1e-30")) == (m==2)
            checks += 1
print(checks)
```

</details>

### Comparison across the other investigations

The [09:00 comparison](#0900-utc--replacing-adaptive-pool-counts) still applies. These handbacks preserve separate resource and error tests.

| Question and owner | Best matched result or obstruction | Limit |
|---|---|---|
| Sequential realization · RANK | [Independent cuts](j20-check-born-tv.md) allow failure of constant scalar width. [Rational two-state trains](j20-check-compile.md) admit $`O(\log^2 N)`$ width. | No general test of simultaneous compatibility. |
| Reusable information · TIMING | At failure $`1/m`$ with free instructions, [median](j20-timing-median-round-composition.md) takes $`\Theta_R(L^{1+2/(2R-1)})`$ users for fixed batch count $`R`$ and $`L=\lceil\log_2 m\rceil`$. Linear users take order $`\log L`$ batches. | Uniform constants for intermediate batch counts remain open. |
| Reusable information · VALUE | [Streaming detection](j20-value-spin-streaming-panel.md) costs $`\Theta(n^{5/4})`$ words against uniform. [Learning](j20-value-spin-panel-learning.md) costs $`\Theta(n^{9/2})`$ when the panel is chosen before each word. | No learning converse with immediate feedback. |
| Geometry · MIX | [Strict thresholds](j20-check-spectral-profile-limit.md) give one, $`\exp(\Theta(r))`$ or $`\exp(\Theta(n))`$ visible quadratic components. The middle regime includes polynomial and intermediate costs. | Threshold equality is open. |
| Residual dependence · DEPEND | [Absolute row sums at most one quarter](j20-depend-quartic-weak-pairs.md) retain $`\Theta(n^{15/16})`$ address bits at TV one eighth. [Vanishing spectral width](j20-check-quartic-spectral-pairs.md) permits a power saving. | The unrestricted exponent is open. |
| Accessibility · MIX and DEPEND | A [quarter-energy hint](j20-mix-profile-partial-hint.md) permits polynomial training from $`\Theta(nr)`$ words and [deployment](j20-check-profile-deployment.md) with $`O(r)`$ bits. | Training without the hint remains open. The [quartic implementation](j20-depend-quartic-optimal-implementation.md) uses random rounded data. |
| Identifiability · MIX and VALUE | The [profile inverse](j20-mix-learn-profile.md) identifies the matrix modulo sign. [Count and triple tables](j20-check-matched.md) can hide representation cost. | [Composite testing](j20-check-spin-composite.md) blocks extending the fair-null threshold to all quadratic rivals. |

The [general representation theorem](../../PROGRAM.md#general-representation-theorem) still needs a computable converse allowing the same component to serve several summary levels. The two-pool inverse prices measurements of one spectrum. It supplies no general rule for sharing components or answering late questions consistently.

### Returns, verification and reuse

At 10:00 UTC board revision 2729 showed no active leases. All six investigations, CHECK and SYNTH have returned. Earlier TIMING, VALUE and COINS late work remains included. Four unowned epoch-zero reservations are unavailable after the 03:49:40 UTC cutoff. No new admissions or transfers. Closeout stays with the designated final prompt.

CHECK's [two-batch review](j20-check-median-batch-price.md) covers the fixed two-batch predecessor. DEPEND adopted SYNTH's [pairwise cover](j20-synth-implicit-cover-prior.md) for the list step and COINS used the [conditional pool law](j20-synth-pool-access-prior.md). About one minute of local comparison covered the two inverse arguments and earlier controls. No duplicate dispatch, external priority finding or change to class obligations. The remaining verification question for COINS is independent reconstruction of the full comparison, in particular the step from adaptive selection to the integrated cost in (4). A failure there would reopen the intermediate-cap lower bound.

## 11:00 UTC · Exposure near the shot cap

The [reviewed interval](https://github.com/amcnamara/research-complexity/compare/aa090e71e970f545e31df68b62f5fffbbe04fc98...a03f9a24de85cd05b41985d9e10907415148ee60) contains the signed 10:00 audit. The [linked tree](../../graph/research-tree.html) now includes the [uniform inverse](#1000-utc--one-inverse-for-all-shot-caps) and retains 3,531 decisions through a03f9a24de85cd05b41985d9e10907415148ee60. This audit strengthens the COINS converse alone.

### How much of the schedule must use long shots?

Use the [two-pool experiment](j20-supervisor-pool-tradeoff.md) with hidden damping $`\gamma\in[1,2]`$, hidden efficiency $`\eta\in[1/2,3/4]`$, integer cap $`3\le T\le n`$, fresh independent responses, Wasserstein-1 error 0.05 and success at least two thirds on every input. Write $`D_*=n^3/T^2`$. The existing bound $`\Theta(D_*)`$ pairs a lower bound on worst-case expected exposure with a schedule that meets the upper bound on every path. The [issued cap result](j20-coins-pool-duration-cap.md) tested whether short shots could replace linear durations. We can now also test whether a few long shots suffice.

**Claim.** Fix $`K\ge1`$. For all sufficiently large $`n`$, any successful adaptive procedure with worst-case expected exposure at most $`KD_*`$ has a legal input on which, with probability greater than $`1/24`$,

```math
 \sum_{i:t_i\ge c_K T} t_i\ge c'_K D_*,
 \qquad \sum_i t_i\le24KD_* .
```

Both constants are positive and independent of $`n,T`$. Thus on that event the procedure uses at least $`c'_K(n/T)^3`$ shots of length at least $`c_K T`$. At $`T=n^{3/4}`$ up to integer rounding, this requires order $`n^{3/4}`$ such shots. The input can depend on the procedure.

**Weighted selection.** Put $`\tau_i=t_i/n`$, $`\alpha=T/n`$, $`S_j=\sum_i\tau_i^j`$. First impose deterministic ceilings $`S_1\le B`$ and $`S_3\le\delta`$ on every path. Set $`B=24K/\alpha^2`$ and take $`\delta`$ small. Every executed shot satisfies $`\tau_i\le\delta^{1/3}`$, even when the allowed cap is linear.

Here is a discrete check of [equation (4)](j20-supervisor-pool-tradeoff.md#selection-at-the-two-scales). If nonnegative transcript weights $`w_i`$ have path sum at most a fixed $`L\gt0`$, use an independent uniform draw after observing the transcript to select shot $`i`$ with probability $`w_i/L`$. Assign unused probability to a zero score. At the same transcript the rule and its weights are identical under any exchange of hidden labels. The extra draw leaves the transcript Hellinger cost unchanged. Consequently a uniform second moment bound $`M`$ for one selected score implies $`\mathbb E\sum_i w_i Z_i^2\le LM`$ for the corresponding shot scores. No independence between durations and scores is required.

In the first replacement world, [within-class exchanges](#0800-utc--testing-adaptive-selection) cost at most $`Cn\sum_i\tau_i^3\le Cn\delta`$ in summed transcript Hellinger squares. Full exchanges cost at most $`CnB`$ by the [original swap estimate](j20-supervisor-duration-swaps.md#selection-after-seeing-the-data). Use the normalized within-class and class-mean scores $`U_i,W_i`$ of (4) for each cell. The two selections with weights $`\tau_i^3`$ and $`\tau_i^5`$ give

```math
 \mathbb E\sum_i\tau_i^3 U_i^2\le C\delta(1+\delta),\qquad
 \mathbb E\sum_i\tau_i^5 W_i^2\le C\alpha^2\delta(1+B).
```

Here $`S_5\le\alpha^2 S_3`$. The conditional KL bound in (4) adds only $`CB/n`$ for the uniform response remainder. The [count comparison](#0900-utc--replacing-adaptive-pool-counts) in each world costs at most $`C(S_6+S_1/n)\le C(\delta^2+B/n)`$ along each path before averaging. This yields a common upper bound on each divergence in the comparison chain,

```math
 C\left((1+K)\delta+\frac{24K}{n\alpha^2}\right). \qquad (1)
```

The hidden permutation and tape are adjoined for bounding divergence only. Passing to the observed transcript can only decrease total variation.

**Two different pairs of inputs.** When $`n\alpha^2`$ is small, use the [uniform reference and its rival](j20-supervisor-short-cap.md#uniform-reference-and-reverse-divergence) instead. Their convolution expansion uses a geometric remainder with ratio at most a constant times $`t/n`$, so it holds uniformly for the executed shots by reducing $`\delta`$. Keep both terms in that proof before its last use of $`t\le\sqrt n`$. The reference-to-replacement divergence costs at most $`C(S_3+n S_5)`$ after the path bound, and the true rival-to-replacement divergence costs at most $`CS_6`$. Both are bounded by

```math
 C\delta(1+n\alpha^2). \qquad (2)
```

Each pair has target distance strictly greater than 0.1 for large $`n`$. Choose the pair giving the smaller bound before running the experiment. The minimum of (1) and (2) is at most $`C'((1+K)\delta+\sqrt{K\delta})`$ by the geometric mean of the two competing terms. This selects one complete testing problem. It never combines divergences from different pairs. Pinsker and the triangle inequality give observed TV below one sixth for sufficiently small $`\delta=\delta(K)\gt0`$.

**Stopping and the converse.** Stop just before the first shot that would violate either ceiling, returning a fixed default on truncation. On one of the two prior worlds the truncated success probability must be strictly below $`7/12`$, since otherwise the disjoint accuracy balls force TV at least one sixth. Couple with the original policy up to truncation. Original success is at least $`2/3`$, so the chance of violating a ceiling on the original path exceeds $`1/12`$. Markov bounds $`\Pr(S_1\gt B)`$ by $`1/24`$. Some fixed input therefore has $`S_3\gt\delta`$ and $`S_1\le B`$ jointly with probability greater than $`1/24`$.

Choose $`c_K=\sqrt{\delta/(48K)}`$. Shots shorter than $`c_K T`$ contribute at most $`c_K^2\alpha^2 B=\delta/2`$ to $`S_3`$. The remaining shots have $`\tau_i^3\le\alpha^2\tau_i`$. Restoring duration units proves the claim with $`c'_K=\delta/2`$.

**Boundary and controls.** The exposure hypothesis matters. With $`T=n`$ the [short-cap construction](j20-supervisor-short-cap.md) at cap three succeeds using only bounded durations at cubic exposure. The weighted argument also needs a deterministic denominator. For two equiprobable histories with one weight and squared score respectively $`(1,1)`$ and $`(0,0)`$, multiplying the two averages gives $`1/4`$ while the expected weighted score is $`1/2`$.

The [existing tests](j20-supervisor-pool-tradeoff.py) replayed 11,160 swap identities and 72 response schedules. The exact control below uses 24 permutations and 33 stopped histories for each weight power. It checks exchange symmetry and the weighted second moment with both a class and the full population. The binary channel is a control for selection only. The physical expansion and the full comparison remain hand arguments awaiting independent review.

<details>
<summary>Reproduce the weighted swap check</summary>

```python
from fractions import Fraction as F
from itertools import combinations, permutations

def paths(h=(), shots=()):
    if len(h)==6 or h[-2:]==(0,0):
        yield h, shots
        return
    i = (len(h)+sum(h))%4
    t = 1+(i+sum(h))%3
    for y in (0,1):
        yield from paths(h+(y,),shots+((i,t),))

P = list(permutations(range(4)))
L = list(paths())
def root(p,h,shots):
    a = F(1)
    for y,(i,t) in zip(h,shots):
        a *= F(4 if y==(p[i]<t) else 3,5)
    return a

for j,g,z in [(3,(0,1),(1,-1,0,0)),(5,range(4),(1,1,-1,-1))]:
    N = len(g)
    cap = max(sum(t**j for i,t in w) for h,w in L)
    total = X = H = D = 0
    for h,w in L:
        a = {p:root(p,h,w) for p in P}
        for p in P:
            total += a[p]**2
            def score(q,i,t):
                return F(z[q[i]]*(-1)**t,2)
            X += sum(t**j*score(p,i,t)**2 for i,t in w)*a[p]**2
            for u,v in combinations(g,2):
                q = tuple(v if k==u else u if k==v else k for k in p)
                H += (a[p]-a[q])**2
                for i,t in w:
                    s,r = score(p,i,t),score(q,i,t)
                    D += t**j*(s-r)*(s*a[p]**2-r*a[q]**2)
    assert total==len(P) and D==2*N*X and N*X<=cap*(N*total+H)
    print(j,len(L),len(P)*len(L),cap)
```

</details>

### Other objectives and limits

The [10:00 comparison](#comparison-across-the-other-investigations) stands for the other five investigations.

* **RANK.** [Separate cut fits](j20-check-born-tv.md) can fail at fixed scalar width. [Rational two-state compilation](j20-check-compile.md) gives $`O(\log^2 N)`$ width. General compatibility remains open.
* **TIMING and VALUE.** [Private median](j20-timing-median-round-composition.md) at failure $`1/m`$ with free instructions costs $`\Theta_R(L^{1+2/(2R-1)})`$ users for fixed $`R`$ batches, $`L=\lceil\log_2 m\rceil`$. Linear users require and suffice with order $`\log L`$ batches. [Streaming detection](j20-value-spin-streaming-panel.md) takes $`\Theta(n^{5/4})`$ words against uniform. [Learning](j20-value-spin-panel-learning.md) takes $`\Theta(n^{9/2})`$ for preselected panels. Its immediate-feedback converse remains open.
* **Geometry · MIX.** [Strict thresholds](j20-check-spectral-profile-limit.md) give one, $`\exp(\Theta(r))`$ or $`\exp(\Theta(n))`$ components. The middle regime can be polynomial or intermediate. Equality is open.
* **Residual decomposition · DEPEND.** The quartic price at TV one eighth remains $`\Theta(n^{15/16})`$ bits for [absolute row sums at most one quarter](j20-depend-quartic-weak-pairs.md). [Vanishing spectral width](j20-check-quartic-spectral-pairs.md) permits a power saving. The unrestricted exponent is unknown.
* **Accessibility · MIX and DEPEND.** A [quarter-energy hint](j20-mix-profile-partial-hint.md) allows polynomial training from $`\Theta(nr)`$ words and [deployment](j20-check-profile-deployment.md) with $`O(r)`$ bits. Training without hints remains open. The [quartic implementation](j20-depend-quartic-optimal-implementation.md) assumes random rounded inputs.
* **Identifiability · MIX and VALUE.** [Flat profiles](j20-mix-learn-profile.md) identify the matrix up to sign. [Matched tables](j20-check-matched.md) can conceal representation cost. The [composite test](j20-check-spin-composite.md) prevents extending the fair-null threshold to all quadratic rivals.

The [general theorem](../../PROGRAM.md#general-representation-theorem) needs a computable converse allowing components shared across summary levels. A trajectory bound on measurement durations leaves that question open.

### Verification and ownership

At 11:00 UTC revision 2729 showed zero live leases across the six families, CHECK and SYNTH. All late TIMING, VALUE and COINS returns are included. Four unowned epoch-zero reservations remain unavailable after the 03:49:40 UTC cutoff. No new tickets, transfers or changes of ownership. Closeout remains with the designated final prompt.

CHECK's [two-batch review](j20-check-median-batch-price.md) covers the fixed two-batch result. DEPEND adopted SYNTH's [pairwise cover](j20-synth-implicit-cover-prior.md) at the list step. COINS used the [conditional pool comparison](j20-synth-pool-access-prior.md). About one minute of local reuse checks covered both pairs of inputs and the prior selection arguments. No duplicate dispatch, new external search, priority judgment or class claim. The first independent test for the new conclusion is to reconstruct (1) and (2) with the same two stopping ceilings, especially for caps near the square root of the population size. Failure there would reopen the schedule constraint without by itself refuting the total exposure order.

## 12:00 UTC · Short and long shots on one path

The [reviewed range](https://github.com/amcnamara/research-complexity/compare/a03f9a24de85cd05b41985d9e10907415148ee60...f8ce0c1030872d24dedb14bdfd3540467c1af694) contains the signed 11:00 audit. The [tree](../../graph/research-tree.html) retains 3,532 decisions and records its [near-cap converse](#1100-utc--exposure-near-the-shot-cap) through f8ce0c1030872d24dedb14bdfd3540467c1af694. This supervisor argument strengthens COINS alone.

### A necessary mix of durations

Use the [issued experiment](j20-coins-pool-duration-cap.md) with two counts per adaptive bipartition, fresh responses, hidden damping $`\gamma\in[1,2]`$, hidden efficiency $`\eta\in[1/2,3/4]`$ and integer durations $`1\le t\le n`$. The masses sum to one and are at most $`n^{-1/2}`$. Estimate their size-weighted negative log spectrum to Wasserstein-1 error 0.05 with probability at least two thirds on each input. The [joint construction](j20-coins-joint-pool-calibration.md) attains linear exposure.

**Claim.** Fix $`K\ge1`$. For all sufficiently large $`n`$, if worst-case expected exposure is at most $`Kn`$ and success is uniform as above, some legal input has probability greater than $`1/4`$ of **successful estimation** together with all three inequalities

```math
 \sum_i t_i\le24Kn,\qquad
 \sum_{i:t_i\le M_K} t_i\ge c_K n,\qquad
 \sum_{i:t_i\ge a_K n} t_i\ge c_K n .
```

Here $`M_K`$ is finite and $`a_K,c_K`$ are positive, all independent of $`n`$. In particular concentrating the whole budget at durations comparable to the cap fails even with free adaptive choice of the two pools.

**Checking the previous crossover.** For the [all-cap result](#1100-utc--exposure-near-the-shot-cap), put $`\tau=t/n`$, $`\alpha=T/n`$, $`x=n\alpha^2`$ and $`S_j=\sum_i\tau_i^j`$. On the same stopped tree impose $`S_1\le B=24K/\alpha^2`$ and $`S_3\le\delta\le1`$. In the [uniform-reference argument](j20-supervisor-short-cap.md#uniform-reference-and-reverse-divergence) the two charges are $`S_6\le\delta^2`$ and $`S_3+nS_5\le\delta(1+x)`$. In the [class argument](j20-supervisor-pool-tradeoff.md#selection-at-the-two-scales), the within-class exchange sum divided by class size is $`O(S_3)`$ with the path ceiling understood. The full exchange sum divided by population size is $`O(B)`$. Weighted selection therefore costs at most a constant times

```math
 \delta(1+\delta)+\alpha^2\delta(1+B)+B/n .
```

The [replacement cost](#0900-utc--replacing-adaptive-pool-counts) is $`O(\delta^2+B/n)`$. All executed durations satisfy $`\tau\le\delta^{1/3}`$, so both small-duration expansions hold for sufficiently small $`\delta`$. Choose the uniform pair for $`x\le\sqrt{24K/\delta}`$ and the class pair otherwise. The extra term is at most $`\sqrt{24K\delta}`$ on either side, including $`T`$ near $`\sqrt n`$. This checks the two ceilings. Only for the linear budget below do we use two different couplings of **one** pair.

### Two couplings of the same inputs

Take the [four-site blocks and fillers](j20-coins-pool-duration-cap.md#paired-populations) in worlds $`A`$ and $`B'`$, uniformly permuted once. Their targets have distance greater than 0.1. We use $`x`$ henceforth for the site's block parameter as in that construction. Independently of the coupling, the common response expansion is

```math
 q_t=L_t(x)-\frac{3(1-e^{-\gamma t})}{2\gamma H}+O(\tau/n),
 \qquad L_t(x)=\frac{3}{8x}(1-e^{-4xt/H}),\qquad H\asymp n .
```

It holds through $`t=n`$ by [the slow-root estimate (2)](j20-coins-pool-duration-cap.md#paired-populations), since an $`O(n^{-2})`$ rate error contributes $`O(t/n^2)`$. We have $`c\tau\le q_t\le1/2`$ and $`q_t\le C\tau`$. For small $`\tau`$ this follows from the transient bound there. Away from zero use the positive leading term and the exact overdamped response. In either pairing the global mean difference is $`O(\tau/n)`$ because both marginal lists agree.

* Match $`\gamma`$ by keeping the original order. Since $`L_t(x)=3t/(2H)+O(\tau^2)`$, paired differences are $`O(\tau^2)`$.
* Match $`x`$ by moving the last two entries of each rival block to the front, leaving fillers unchanged. Paired differences are $`O(1/n)`$. This reordering preserves the uniform law of the rival array.

Write $`B=24K`$ for the rest of the proof. Stop before violating $`S_1\le B`$ or a second ceiling, marking truncations explicitly. For the first pairing the second ceiling is $`S_3\le\delta`$. For the second it is

```math
 J=\sum_i\frac{1}{nt_i}\le\delta .
```

### Selection with some exact counts

For the first pairing replace each cell count by a binomial at its cell mean. For the second do this only for $`t\le n^{3/4}`$. Use exact count laws for longer shots. By the [count bound](#0900-utc--replacing-adaptive-pool-counts), the conditional KL cost from true to modified observations is $`O(\tau^2)`$ on replaced shots since the response range is $`O(\tau)`$. Its sum is $`O(B\delta^{1/3})`$ in the first experiment and $`O(Bn^{-1/4})`$ in the second.

We need the [selection bound](j20-supervisor-duration-swaps.md#selection-after-seeing-the-data) under the modified first world in each comparison. For an exact cell count of size $`k`$, changing one probability from $`p`$ to $`q`$ costs at most

```math
 \chi^2(P_p\Vert P_q)\le\frac{4(p-q)^2}{k b(1-b)},\qquad
 b=c\tau,\quad b\le q_i,p,q\le1/2 .
```

Indeed each unchanged bit of mean $`u`$ can use an independent Bernoulli of mean $`b`$ with probability $`(1-u)/(1-b)\ge1/2`$, and otherwise output one. Adjoin the choices. Given $`m`$ uses of the common coin, remove the known ones. Relative to $`\mathrm{Bin}(m+1,b)`$ the likelihood at count $`j`$ with the special bit of mean $`p`$ is

```math
 1+(p-b)\frac{j/(m+1)-b}{b(1-b)} .
```

At $`q`$ this is at least one half by its endpoint values. Taking the second moment of the likelihood difference against the reference and dividing by this lower bound costs at most $`2(p-q)^2/((m+1)b(1-b))`$. The random $`m`$ dominates $`\mathrm{Bin}(k-1,1/2)`$, hence $`\mathbb E[1/(m+1)]\le2/k`$ by integrating its generating function. Forget the choices. This gives the stated bound, including singleton cells.

A crossing exchange therefore costs $`O(\tau(1/k+1/(n-k)))`$ in KL for the two counts, with the same bound for the binomial versions by their mean changes. There are $`k(n-k)`$ crossings and none for an empty cell. The sum over exchanges for the full transcript is at most $`CnB`$ by the chain rule. Thus for any selected nonempty cell and centered unit-range label vector, the squared sum divided by cell size has expectation $`O(1+B)`$ by [the exchange identity (2)](j20-supervisor-duration-swaps.md#selection-after-seeing-the-data). Both choices may depend on the transcript.

On replaced shots let $`d`$ denote the paired difference vector, $`r=\tau^2`$ or $`1/n`$ in the respective comparisons. Center $`d`$ and divide by $`Cr`$ to obtain a unit-range vector. Write $`Z`$ for its cell sum divided by $`\sqrt k`$. The binomial mean bound costs

```math
 C\frac{k}{\tau}\left(\frac{r^2 Z^2}{k}+\frac{\tau^2}{n^2}\right)
 \le C\left(\frac{r^2}{\tau}Z^2+\frac{\tau}{n}\right).
```

The weights $`r^2/\tau`$ are exactly $`\tau^3`$ and $`1/(nt)`$. For each cell separately select a replaced shot with probability its weight divided by $`\delta`$, using a zero score for unused probability. The rule given the transcript is identical under all exchanges. The selection bound gives expected total KL at most $`C((1+B)\delta+B/n)`$ on these shots. For the retained exact counts in the second comparison, even revealing all bits for the conditional divergence costs $`O(n(1/n)^2/\tau)=O(1/t)`$ per shot. Their sum is at most $`CB/\sqrt n`$ since $`t^2\gt n^{3/2}`$. This last comparison uses matched $`x`$, while the crossing estimate concerns exchanges *inside* a world.

Apply Pinsker and the triangle inequality to the two true-to-modified comparisons and the modified-to-modified comparison, adjoining the permutation and tape for each bound. Choose $`\delta=\delta(K)\gt0`$ small and then $`n`$ large. In each stopping experiment the observed transcript TV is less than $`1/64`$.

### Getting both requirements on one path

Let $`E`$ be the event that the original procedure outputs a point in the accuracy ball of $`A`$. Its probability difference between the two worlds is at least $`1/3`$. On paths with $`S_1\le B`$ first restrict $`E`$ to $`S_3\le\delta`$, then separately to $`S_3\gt\delta`$ and $`J\le\delta`$. These disjoint subevents are readable on **untruncated** leaves of their respective stopped trees. Each probability difference is bounded by $`1/64`$. The observed marginals of the original paths are the same in the two couplings. We never identify their hidden permutations. The probability in $`A`$ of exceeding the total ceiling is at most $`1/24`$ by Markov. Hence in $`A`$

```math
 \Pr(E,\ S_1\le B,\ S_3\gt\delta,\ J\gt\delta)
 \ge 1/3-2/64-1/24\gt1/4 .
```

Averaging gives a fixed input. Take $`M_K=\lceil\sqrt{2B/\delta}\rceil`$ and $`a_K=\sqrt{\delta/(2B)}`$. Durations above $`M_K`$ contribute at most $`B/M_K^2`$ to $`J`$. Durations below $`a_K n`$ contribute at most $`Ba_K^2`$ to $`S_3`$. Both weights are bounded by $`t/n`$, proving the claim with $`c_K=\delta/2`$. The result is a necessity on a hard input. Sufficiency uses the actual calibration schedule, including informative masks.

**Failure control.** Separate positive probabilities of each type of exposure cannot justify an intersection. Toss a fair coin to choose $`n`$ unit shots or one shot of length $`n`$. The budget is identical in both cases and the two exposure events are disjoint. The testing argument instead compares disjoint pieces of the error event's complement under the same observed laws. If the linear budget is dropped, the [cap-three construction](j20-supervisor-short-cap.md) succeeds using only bounded durations.

**Verification.** The exact checks cover 6,552 single-bit replacements, both block reorderings and 3,900 scalar crossover cases. Another 84 numerical tests cover all filler counts and durations through $`n`$. The physical expansion, adaptive comparison and stopping argument remain hand proofs. The most useful independent check is whether the swap cost for unmodified long counts survives adaptively chosen singletons and whether both stopped comparisons apply to the indicated events. A failure would reopen simultaneous necessity. No new priority claim.

<details>
<summary>Reproduce from the repository root with Python</summary>

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations
from collections import Counter

def law(ps):
    a = [1]
    for p in ps:
        a = [x*(1-p)+y*p for x,y in zip(a+[0],[0]+a)]
    return a

checks = 0
for b in (F(1,32), F(1,12), F(1,5)):
    grid = (b, 2*b, F(1,2))
    for k in range(1, 13):
        for rest in combinations_with_replacement(grid,k-1):
            for p,q in permutations(grid,2):
                x,y = law(rest+(p,)), law(rest+(q,))
                d = sum((a-c)**2/c for a,c in zip(x,y))
                assert d <= 4*(p-q)**2/(k*b*(1-b))
                checks += 1

A = ((1,4),(1,6),(2,5),(2,5))  # gamma, 4x
B = ((1,5),(1,5),(2,4),(2,6))
for axis,order in [(0,(0,1,2,3)),(1,(2,3,0,1))]:
    C = tuple(B[i] for i in order)
    assert all(a[axis]==c[axis] for a,c in zip(A,C))
    assert Counter(permutations(B))==Counter(permutations(C))

# A scale-free check of the two ceiling bounds including the crossover.
cases = 0
for K in (1,16,256):
    for j in range(1,21):
        delta = F(1,2**j)
        for h in range(-32,33):
            x = F(2)**h
            assert min(24*K/x,delta*x)**2 <= 24*K*delta
            cases += 1
print(checks, cases)
from runpy import run_path
module = run_path("metrics/information-dec20b/j20-supervisor-short-cap.py")
D, response = module["D"], module["response"]
runs = 0
for m in (1000, 100000, 10000000):
    for l in range(4):
        n = 4*m+l
        H = D(15)*m/2 + D(5)*l/4
        for t in (1,2,3,int(n**.5),int(n**.75),n//4,n):
            tau = D(t)/n
            def q(g,v):
                return D(3)/v * response(t,D(g*v)/(4*H),D(g))
            p = [q(*a) for a in A]
            r = [q(*a) for a in B]
            assert all(tau/20 <= y <= min(D('.5'),2*tau) for y in p+r)
            assert abs(sum(p)-sum(r)) <= 40*tau/n
            assert max(abs(p[i]-r[i]) for i in range(4)) <= 20*tau**2
            assert max(abs(p[i]-r[(i+2)%4]) for i in range(4)) <= D(20)/n
            runs += 1
print(runs)
```

</details>

### Bounds across the program

The [other five comparisons](#other-objectives-and-limits) stand. The new statement concerns exposure in COINS only. At fixed accuracy, total cost remains $`\Theta(n^3/T^2)`$ for $`3\le T\le n`$. The simultaneous necessity above concerns the linear budget. A corresponding assertion with the same two duration ranges at every sublinear cap does not follow.

* **Sequential realization · RANK.** [Rational two-state compilation](j20-check-compile.md) gives width $`O(\log^2 N)`$. [Separate cut fits](j20-check-born-tv.md) do not guarantee fixed scalar width. General compatibility remains open.
* **Reusable information · TIMING and VALUE.** At failure $`1/m`$ with free instructions, [population median](j20-timing-median-round-composition.md) needs and admits $`\Theta_R(L^{1+2/(2R-1)})`$ users for fixed $`R`$ batches with $`L=\lceil\log_2 m\rceil`$. At linear user count the batch order is $`\log L`$. For panels of $`\lfloor\sqrt n\rfloor`$ signs, [streaming detection](j20-value-spin-streaming-panel.md) against uniform costs $`\Theta(n^{5/4})`$ words. [Reusable learning](j20-value-spin-panel-learning.md) costs $`\Theta(n^{9/2})`$ when each panel is chosen before the word. Its converse with feedback inside the word remains open.
* **Geometry · MIX.** The [strict Gaussian thresholds](j20-check-spectral-profile-limit.md) give one, $`\exp(\Theta(r))`$ or $`\exp(\Theta(n))`$ quadratic components, including polynomial and intermediate costs as the head rank varies. Equality is unresolved.
* **Decomposition · DEPEND.** The [quartic comparison](j20-depend-quartic-weak-pairs.md) at TV one eighth gives $`\Theta(n^{15/16})`$ address bits under absolute incident sums at most one quarter. [Vanishing spectral width](j20-check-quartic-spectral-pairs.md) permits a power saving. The unrestricted optimum is open.
* **Accessibility · MIX and DEPEND.** For flat profiles a [quarter-energy hint](j20-mix-profile-partial-hint.md) suffices for polynomial training from $`\Theta(nr)`$ words with [deployment](j20-check-profile-deployment.md) using $`O(r)`$ address bits. Efficient training without a hint remains open. The [quartic sampler](j20-depend-quartic-optimal-implementation.md) uses random rounded input.
* **Identifiability · MIX and VALUE.** [Recovery up to sign](j20-mix-learn-profile.md) for flat profiles uses whole words. [Matched tables](j20-check-matched.md) can conceal cost. [Composite quadratic alternatives](j20-check-spin-composite.md) invalidate the direct transfer of the uniform-null threshold.

The [general representation theorem](../../PROGRAM.md#general-representation-theorem) still lacks a computable converse accounting for reuse of components across levels. The [common decoder](j20-transfer.md) transfers a single finite channel to one-way simulation and one memory cut. Simultaneous consistency over cuts remains a separate requirement.

### Noon operations

Revision 2729 has no live leases across the six investigations, CHECK and SYNTH. Four unclaimed reservations remain unavailable after the cutoff. The TIMING, COINS and VALUE late returns are included. No later handoffs, new tickets, changes of ownership or duplicate assignments. CHECK's [independent median review](j20-check-median-batch-price.md) covers two batches. DEPEND adopted SYNTH's [pairwise list comparison](j20-synth-implicit-cover-prior.md) for one step. The [pool access comparison](j20-synth-pool-access-prior.md) concerns the COINS construction. No independent review of the new necessity argument has been assigned.

About one minute of local reuse checks connected the issued response expansion, the count comparison and the earlier exchange identity. No external search or new allocation. The [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T120000Z.json) records the pinned Lean index. Class obligations remain unchanged. Closeout stays with the designated final prompt.

## 13:00 UTC · Two duration ranges under a growing budget

The [reviewed range](https://github.com/amcnamara/research-complexity/compare/f8ce0c1030872d24dedb14bdfd3540467c1af694...3c26ad278dcad67483bfaac7a5d4d27a69ba627c) contains the signed noon audit. The [tree](../../graph/research-tree.html) retains 3,533 decisions through 3c26ad278dcad67483bfaac7a5d4d27a69ba627c, including the [noon result](#1200-utc--short-and-long-shots-on-one-path). This supervisor check concerns COINS alone.

### What changes below a linear cap?

Use the [issued two-pool experiment](j20-coins-pool-duration-cap.md) with hidden damping in $`[1,2]`$, efficiency in $`[1/2,3/4]`$, masses summing to one and bounded by $`n^{-1/2}`$. At each integer duration $`1\le t\le T`$ observe both counts of an adaptive bipartition on fresh independent responses. Estimate the size-weighted negative log mass law to Wasserstein-1 error 0.05 with success at least two thirds on every input.

**Claim.** Fix $`K\ge1`$. Write $`D=n^3/T^2`$. There are positive constants $`A,M,a,c`$ depending only on $`K`$ such that for all sufficiently large $`n`$ and $`A\sqrt n\le T\le n`$, any such procedure with worst-case expected exposure at most $`KD`$ has a legal input where success and the following three bounds hold together with probability greater than $`1/4`$.

```math
 \sum_i t_i\le24KD,\qquad
 \sum_{i:t_i\le M n/T}t_i\ge cn,\qquad
 \sum_{i:t_i\ge aT}t_i\ge cD . \qquad (1)
```

Choose $`A`$ large enough that the two ranges are disjoint. For example at $`T=\lfloor n^{3/4}\rfloor`$, some successful paths need order $`n^{3/2}`$ exposure near the cap and at least order $`n`$ at lengths at most order $`n^{1/4}`$. The [total exposure](j20-supervisor-pool-tradeoff.md) remains $`\Theta(D)`$ for all $`3\le T\le n`$. We do not have a matching separate upper bound on short exposure throughout (1).

### Direct comparison of the exact counts

The noon proof used a binomial replacement for selected durations. Here we keep the count law exact at every duration. For a cell of size $`k\ge1`$ put $`\tau=t/n`$. Suppose $`b=c_0\tau\le p_i\le\min(C\tau,1/2)`$ with $`c_0\gt0`$. Use the [deletion polynomials](j20-coins-two-rate-exposure.md#a-weighted-difference-bound) with $`X=z-1`$,

```math
 P=\prod_{i=1}^k(1+p_iX),\qquad
 F_S=X^{|S|}\prod_{i\notin S}(1+p_i X),\qquad
 \|F\|_P^2=\sum_{j=0}^k\frac{([z^j]F)^2}{[z^j]P}.
```

For $`d=|S|\in\{1,2\}`$ we have

```math
 \|F_S\|_P^2\le\frac{4^d}{\binom kd[b(1-b)]^d}. \qquad (2)
```

Replacing the $`d`$ designated probabilities in the denominator by $`b`$ loses at most $`2^d`$ by pointwise comparison of each bit. For every remaining bit independently use a fresh coin of mean $`b`$ with probability $`(1-p_i)/(1-b)\ge1/2`$ and output one otherwise. Expand numerator and denominator over the same choices. The squared norm of the mixture is at most the mixture of squared norms by Cauchy–Schwarz. Conditional on $`m`$ fresh coins, remove the deterministic shift. The denominator is binomial of size $`m+d`$ and the numerator is $`X^d(1+bX)^m`$. Averaging the products of $`d`$ distinct centered scores $`(Y_i-b)/(b(1-b))`$ over all subsets gives its density. Orthogonality gives squared norm $`1/(\binom{m+d}d[b(1-b)]^d)`$. Since $`m`$ dominates $`\mathrm{Bin}(k-d,1/2)`$,

```math
 \mathbb E\binom{m+d}d^{-1}
 \le d\int_0^1(1-u)^{d-1}((1+u)/2)^{k-d}\,du
 \le 2^d/\binom kd .
```

This extends the common-coin calculation to heterogeneous cells, including $`k=d`$.

Interpolate probabilities linearly between the two paired lists at the chosen duration, with parameter $`s\in[0,1]`$ and derivatives $`h_i`$. Only the endpoints need be physical. Write $`R=\max_i|h_i|`$ in the cell. With singletons abbreviated by their indices, $`F_i-F_1=(p_1-p_i)F_{\{1,i\}}`$ for $`i\ne1`$. Thus the count Fisher information satisfies

```math
 \|\partial_s P\|_P^2
 =\left\|\left(\sum_i h_i\right) F_1+
 \sum_{i\ne1}h_i(p_1-p_i)F_{\{1,i\}}\right\|_P^2
 \le C\left(\frac{(\sum_i h_i)^2}{k\tau}+R^2\right). \qquad (3)
```

Indeed the second sum has norm at most $`CkR\tau/(k\tau)`$ by (2), and vanishes for a singleton. Empty cells cost zero. **Failure test.** At probabilities $`1/4,1/2`$ and direction $`(1,-1)`$, the mean derivative vanishes but the count derivative is $`X^2/4`$. Dropping the second term would give a false converse.

### Two stopped comparisons

Use the [same block populations and two couplings](#two-couplings-of-the-same-inputs) as at noon. Both target laws are fixed across permutations and their distance exceeds 0.1. Put $`\alpha=T/n`$, $`B=24K/\alpha^2`$, $`S_j=\sum_i\tau_i^j`$ and $`J=\sum_i1/(nt_i)`$. Always stop before $`S_1`$ would exceed $`B`$. Impose a second path ceiling $`\delta\in(0,1)`$ on $`S_3`$ when pairing by damping and on $`J`$ when pairing by the block parameter $`x`$. Each pair of stopped endpoint laws will have TV below $`1/64`$.

For clarity, fix the interpolation parameter. Include the tape and uniform permutation for the comparison, keeping the latter hidden from the policy. A single crossing swap changes one probability in each cell by at most the population range $`\rho`$. By (2) with $`d=1`$ the conditional KL cost is at most $`C\rho^2(1/k+1/(n-k))/\tau`$ since the count difference is exactly a multiple of the deletion polynomial. Summing over $`k(n-k)`$ crossings costs $`Cn\rho^2/\tau`$. If there are no crossings the cost is zero.

By the [swap identity](j20-supervisor-duration-swaps.md#selection-after-seeing-the-data), for any transcript-selected cell and centered vector of range at most one, the expected squared sum of its selected entries divided by cell size is $`O(1+L)`$ when $`\sum_i\rho_i^2/\tau_i\le L`$ pathwise. The same bound holds for a damping class of size comparable to $`n`$ using its own range and cell intersection, conditional on class positions and outside labels. In both cases chain-rule KL bounds the summed squared Hellinger distances. A path sum of such squared scores with nonnegative weights totaling at most $`W`$ has expectation $`O(W(1+L))`$ by [weighted selection](#1100-utc--exposure-near-the-shot-cap), drawing one index with probabilities given by weights divided by the deterministic ceiling $`W`$.

**Match damping.** The [response decomposition (1)](j20-supervisor-pool-tradeoff.md#a-common-leading-response-and-two-kinds-of-fluctuations) writes the slopes as a within-class centered term of size $`O(\tau^2)`$, a globally centered class term of size $`O(\tau^3)`$ and a remainder $`O(\tau/n)`$. Throughout interpolation the within-class range is $`O(\tau^2)`$ and the full range is $`O(\tau)`$. Thus the two selection bounds use $`L=O(\delta)`$ and $`L=O(B)`$ respectively. In the first term of (3) the squared scores carry weights $`\tau^3`$ and $`\tau^5`$ after scaling each vector to unit range. For the two class intersections use Cauchy–Schwarz with factors $`\sqrt{k_g/k}`$, where $`k_g`$ counts members of class $`g`$ in the cell. The remainder costs $`O(\tau/n)`$ and the second term of (3) costs $`O(\tau^4)`$. Summing conditional information gives at most

```math
 C\big(\delta(1+\delta)+\alpha^2\delta(1+B)+B/n+\delta\big).
```

**Match the block parameter.** The slopes have size $`O(1/n)`$ and global mean $`O(\tau/n)`$. Here the coarse full range bound would lose a factor growing with $`B`$. In both worlds the [leading response](#two-couplings-of-the-same-inputs) is $`3t/(2H)+O(\tau^2+1/n)`$ with the same normalizer $`H`$. The interpolated range is therefore $`O(\tau^2+1/n)`$. The full exchange estimate uses

```math
 L\le C(S_3+J)\le C(\alpha^2 B+\delta)=C(24K+\delta).
```

After centering, the first term of (3) now weights squared scores by $`1/(n^2\tau)=1/(nt)`$. Its global mean contribution costs $`O(\tau/n)`$. The second term costs $`O(1/n^2)`$ per shot. Since at most $`nB`$ shots occur, the total information is at most $`C(\delta(1+24K+\delta)+B/n)`$.

The full score is a sum of conditional scores of mean zero, so the expected conditional informations add, including adaptive masks and stopping. Pad with deterministic symbols. Given a tape and permutation, the finite tree has fixed support since all nontrivial probabilities are interior. Integrating the derivative of the joint law and using Cauchy–Schwarz bounds endpoint TV by $`\frac12\int_0^1\sqrt{I(s)}\,ds`$ with $`I`$ the joint information. Marginalizing gives the same bound on observed paths. Both information bounds are $`O((1+K)\delta+24Kn/T^2)`$. Choose $`\delta`$ small depending on $`K`$, then $`A`$ large, giving the stated TV bounds.

### Combining the two tests

Restrict the event of output in the first target ball to paths satisfying the total ceiling. The portion with $`S_3\le\delta`$ is measurable on untruncated leaves of the first test. The disjoint portion with $`S_3\gt\delta`$ and $`J\le\delta`$ is measurable on untruncated leaves of the second. Each restricted probability changes by at most $`1/64`$ between worlds. This uses equality of the **observed endpoint laws across pairings** for each world before stopping. The hidden joint laws need not agree. As [at noon](#getting-both-requirements-on-one-path), subtract these differences and the Markov tail $`1/24`$ from the original testing gap $`1/3`$. The first world gives probability greater than $`1/4`$ of success with $`S_1\le B`$, $`S_3\gt\delta`$ and $`J\gt\delta`$. Average over the permutation to get a fixed input.

Choose $`a=\sqrt{\delta/(48K)}`$ and $`M=1/a`$. Shots shorter than $`aT`$ contribute at most $`a^2\alpha^2 B=\delta/2`$ to $`S_3`$. Shots longer than $`M n/T`$ contribute at most $`\alpha^2 B/M^2=\delta/2`$ to $`J`$. Since each shot contributes at most $`\alpha^2\tau`$ and $`\tau`$ respectively, (1) follows with $`c=\delta/2`$. Increase $`A`$ so that $`aA^2\gt M`$. At the square-root scale the two duration ranges can overlap and the remainder $`B/n`$ need not be small. This proof gives no separation there.

### Checks and limits

A separate exact calculation checked (2) on 990 single and 2,772 double deletions. A four-site adaptive tree with 499 terminal paths checks score addition at three interpolation values. It compares nine stopped laws on their retained leaves to the corresponding restrictions of the original tree. The toy probabilities exercise the statistical identities only. The [noon controls](#getting-both-requirements-on-one-path) cover the physical responses and block reorderings. Independent verification of the full argument and priority remain open.

<details>
<summary>Reproduce the exact count and stopping checks</summary>

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement, combinations
from math import comb

def product(factors):
    p = [F(1)]
    for x,y in factors:
        p = [x*u+y*v for u,v in zip(p+[0],[0]+p)]
    return p

def diff(p,S):
    return product([(-1,1) if i in S else (1-u,u)
                    for i,u in enumerate(p)])

def norm2(d,p):
    return sum(x*x/y for x,y in zip(d,p))

tests = [0,0]
for k in range(1,9):
    for p in combinations_with_replacement([F(1,32),F(1,8),F(1,2)],k):
        P = diff(p,())
        b = p[0]
        for d in (1,2):
            for S in combinations(range(k),d):
                bound = 4**d/(comb(k,d)*(b*(1-b))**d)
                assert norm2(diff(p,S),P) <= bound
                tests[d-1] += 1
a,b = F(1,4),F(1,2)
assert [x-y for x,y in zip(diff([a,b],[0]),diff([a,b],[1]))] == [
    b-a,2*(a-b),b-a]

# Four labeled sites. Durations and pool sizes use the preceding counts.
def tree(s,h=(),p=F(1),dp=F(0),info=F(0),limits=(999,999)):
    t = 1+(len(h)+sum(x+y for x,y in h))%4
    if len(h)==3 or (h and h[-1]==(0,0)):
        return {h:(p,dp,info)}
    u,v = limits
    if t**3>u or 12//t>v:
        return {}
    k = 1+(t+sum(x for x,y in h))%3
    def cell(I):
        q = [F(t*(i+2),64)+s*F(t*(-1)**i,128) for i in I]
        D = [diff(q,[j]) for j in range(len(q))]
        dq = [sum(F(t*(-1)**i,128)*D[j][l] for j,i in enumerate(I))
              for l in range(len(q)+1)]
        P = diff(q,())
        return list(zip(P,dq)),norm2(dq,P)
    A,c = cell(range(k))
    B,e = cell(range(k,4))
    result = {}
    for x,(r,dr) in enumerate(A):
        for y,(z,dz) in enumerate(B):
            result.update(tree(s,h+((x,y),),p*r*z,
                dp*r*z+p*(dr*z+r*dz),info+c+e,(u-t**3,v-12//t)))
    return result

for s in (F(0),F(1,2),F(1)):
    L = tree(s)
    assert sum(p for p,d,i in L.values())==1
    assert sum(d*d/p for p,d,i in L.values())==sum(p*i for p,d,i in L.values())
    for caps in ((64,999),(999,20),(64,20)):
        def keep(h):
            t = [1+(j+sum(x+y for x,y in h[:j]))%4 for j in range(len(h))]
            return sum(a**3 for a in t)<=caps[0] and sum(12//a for a in t)<=caps[1]
        M = tree(s,limits=caps)
        assert M == {h:o for h,o in L.items() if keep(h)}
        assert 0 < len(M) < len(L)
print(tests,len(L))
```

</details>

### Comparison across the six investigations

The [noon comparison](#bounds-across-the-program) stands outside COINS. No inference here changes the historical class obligations.

* **Sequential realization · RANK.** [Rational two-state compilation](j20-check-compile.md) still gives $`O(\log^2 N)`$ width. [Separate cut fits](j20-check-born-tv.md) cannot ensure fixed scalar width. A general compatibility criterion remains open.
* **Reusable information · TIMING, VALUE and COINS.** At failure $`1/m`$ and free instructions, [population median](j20-timing-median-round-composition.md) costs $`\Theta_R(L^{1+2/(2R-1)})`$ users at fixed batch count $`R`$, where $`L=\lceil\log_2 m\rceil`$. Linear users need and suffice with order $`\log L`$ batches. [Detection](j20-value-spin-streaming-panel.md) against uniform costs $`\Theta(n^{5/4})`$ words at square-root panel size even with immediate feedback. [Learning](j20-value-spin-panel-learning.md) costs $`\Theta(n^{9/2})`$ with panels selected before each word. Its immediate-feedback converse remains open. For COINS, (1) constrains the allocation within the matched total cost. The [cap-three schedule](j20-supervisor-short-cap.md) shows why the budget hypothesis matters.
* **Geometry · MIX.** The [strict Gaussian thresholds](j20-check-spectral-profile-limit.md) give one, $`\exp(\Theta(r))`$ or $`\exp(\Theta(n))`$ quadratic components. The middle case includes polynomial and intermediate growth. Equality remains open.
* **Residual decomposition · DEPEND.** At TV one eighth the [quartic rate](j20-depend-quartic-weak-pairs.md) is $`\Theta(n^{15/16})`$ bits under absolute row sums at most one quarter. [Vanishing spectral width](j20-check-quartic-spectral-pairs.md) allows a power saving. Unrestricted optimality remains open.
* **Accessibility · MIX and DEPEND.** The [quarter-energy hint](j20-mix-profile-partial-hint.md) permits polynomial training from $`\Theta(nr)`$ words and [sampling](j20-check-profile-deployment.md) with $`O(r)`$ address bits. Efficient training without a hint remains open. The [quartic implementation](j20-depend-quartic-optimal-implementation.md) uses random rounded input.
* **Identifiability · MIX and VALUE.** [Flat profiles](j20-mix-learn-profile.md) determine the matrix up to sign from the full law. [Matched observations](j20-check-matched.md) can conceal representation cost. [Composite testing](j20-check-spin-composite.md) blocks direct extension of the fair-null threshold.

The [shared decoder transfer](j20-transfer.md) prices a single channel at one memory cut. The [general representation theorem](../../PROGRAM.md#general-representation-theorem) still needs a computable lower bound allowing a component to serve several levels. The two duration tests transfer no such lower bound.

### Verification and publication at 13:00 UTC

Board revision 2729 has no active leases across the six families, CHECK and SYNTH. The late TIMING, VALUE and COINS returns are included. Four unclaimed reservations are unavailable after cutoff. No new tickets, duplicate dispatches, transfers or later handoffs. Closeout remains with the designated final prompt.

CHECK's [two-batch review](j20-check-median-batch-price.md) covers the fixed two-batch result. DEPEND adopted SYNTH's [pairwise list comparison](j20-synth-implicit-cover-prior.md). The [pool access comparison](j20-synth-pool-access-prior.md) supports COINS on the observation model. About one minute of local reuse checks identified the deletion norm and exchange argument. No new external search, staffing change or novelty judgment. The [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T130000Z.json) pins the Lean index.

The key independent check for (1) is the full exchange cost along the interpolation matching $`x`$, especially when a policy chooses singleton cells after long observations. Losing its $`S_3+J`$ bound would reopen the extension below linear caps. The short-exposure upper bound remains a separate question.

## 14:00 UTC · Testing adaptive selection

The [reviewed range](https://github.com/amcnamara/research-complexity/compare/3c26ad278dcad67483bfaac7a5d4d27a69ba627c...975d1daf1fcde1a2cec63c0ee060ef75a76d95d1) adds the signed [13:00 audit](#1300-utc--two-duration-ranges-under-a-growing-budget). The [tree](../../graph/research-tree.html) retains 3,534 decisions, including that extension, through 975d1daf1fcde1a2cec63c0ee060ef75a76d95d1. This check changes only COINS.

**Both duration terms are needed to control selection.** For the permuted populations in the [issued experiment](j20-coins-pool-duration-cap.md#paired-populations), the last audit bounded how strongly an investigator could enrich a pool for a hidden class after observing counts. Here a policy using just the singleton counts attains the order of that bound for every fixed list of durations at either physical endpoint. The comparison also reveals where the bound loses precision inside the interpolation.

### A matching test for a selected pool

Take $`n`$ divisible by four. Use the [pairing matching the block parameter](#two-couplings-of-the-same-inputs). In order, the types in the first world are $`(\gamma,x)=(1,1),(1,3/2),(2,5/4)`$ with proportions $`1/4,1/4,1/2`$. The other world replaces $`\gamma`$ by $`3-\gamma`$. Apply the same uniform hidden permutation to all shots. At fixed $`s\in[0,1]`$ linearly interpolate the two response probabilities at each site. Only the endpoints need be physical.

For a prescribed finite list of durations $`1\le t_i\le n`$, adaptive splits and fresh independent bits, write $`q_{ij}`$ for the probability at type $`j`$ on shot $`i`$. Put $`\tau_i=t_i/n`$, $`\rho_i=\max_j q_{ij}-\min_j q_{ij}`$ and $`\Lambda=\sum_i\rho_i^2/\tau_i`$. Give the first two types score $`z=1/2`$ and the third $`z=-1/2`$. For a final subset $`I`$ chosen from the transcript, put $`U=\sum_{a\in I}z_a`$ where $`z_a`$ denotes the hidden score at position $`a`$. Then, uniformly for large $`n`$,

```math
 \sup_{\text{policies}}\mathbb E\frac{U^2}{\max(1,|I|)}
 =\Theta\big(\min\{n,1+\Lambda\}\big). \qquad (1)
```

Here each split gives both counts, and each shot uses independent fresh responses. The policy may know the response table and the proportions. It never sees the assignment. Selection is a statistic of the transcript, with no additional shot.

**Upper bound.** At any common history the split is the same for a permutation and its transposition. In a cell of size $`k`$ a crossing changes the count polynomial by exactly the changed probability times the single deletion polynomial. Using the *destination* count law in the denominator of [the deletion estimate (2)](#direct-comparison-of-the-exact-counts) bounds directed KL by $`C\rho_i^2/(k\tau_i)`$. For a nontrivial split the two cell costs sum over all crossings with factor

```math
 k(n-k)\left(\frac1k+\frac1{n-k}\right)=n .
```

This includes $`k=1`$. Noncrossings cost zero. The chain rule uses one source history law for every swap, so the sum of squared Hellinger distances in [the exchange identity (1)–(2)](j20-supervisor-duration-swaps.md#selection-after-seeing-the-data) is at most $`Cn\Lambda`$. That identity gives $`1+C\Lambda`$ for the expectation. The deterministic ceiling is $`n/4`$. The upper proof also allows adaptive durations with a common pathwise ceiling on $`\Lambda`$.

**Lower bound.** A fixed singleton gives $`1/4`$. Choose one $`j\in\{1,2\}`$ for the whole list. With $`d_i=q_{ij}-q_{i3}`$, one choice satisfies

```math
 \sum_i d_i^2/\tau_i\ge\Lambda/4,
```

since $`\rho_i^2\le2\sum_{j=1}^2(q_{ij}-q_{i3})^2`$. Bound all probabilities by $`C\tau_i`$ for a common $`C\ge1`$. Greedily group consecutive shots until their sum $`W=\sum d_i^2/\tau_i`$ first reaches $`32C`$, then start again. Each completed group has $`W\le32C+C^2`$. Discard the final incomplete group. For sufficiently large $`\Lambda`$, the number $`b`$ of complete groups, capped at $`n`$, is at least a constant times $`\min(n,\Lambda)`$.

Assign each of these groups to a different predetermined singleton. Ignore the complement, and include that site in $`I`$ precisely when its observed bits $`Y_i`$ give

```math
 \sum_{i\text{ in group}}\frac{d_i}{\tau_i}
 \left(Y_i-\frac{q_{ij}+q_{i3}}2\right)\gt0 .
```

Conditional on type $`j`$ or $`3`$, the means are $`W/2`$ and $`-W/2`$, respectively, with variance at most $`CW`$. Chebyshev bounds both error probabilities by $`1/8`$. The untested positive type can only help. Each singleton contributes at least $`(1/2)((1/4)(7/8)-(1/2)(1/8))=5/64`$ to $`\mathbb E U`$. No independence of the hidden types across positions is used. Since $`|I|\le b`$, the expectation in (1) is at least $`(\mathbb E U)^2/b\ge25b/4096`$ for $`b\ge1`$. This proves (1).

### When the two charges separate

Write $`H=15n/8`$. By the [common response expansion](#two-couplings-of-the-same-inputs) the range is $`O(\tau^2+1/n)`$ at every interpolation value. For $`|1-2s|\ge1/2`$ it is also bounded below by a constant times $`\tau^2+1/n`$.

* For $`t\le\sqrt n`$, subtract the third response from the average of the first two. The linear term in $`x`$ cancels. The difference is
```math
 -\frac{3(1-2s)}{4H}(1-e^{-t})^2+O(\tau^3+\tau/n).
```
  Its magnitude is at least a constant times $`1/n`$ for large $`n`$.
* For $`t\ge\sqrt n`$, compare the first two responses. Their transient terms agree. The leading function $`L_t(x)=(3/2)\int_0^{t/H}e^{-4xu}\,du`$ has derivative of magnitude at least $`3e^{-6n/H}(t/H)^2`$ throughout the interval. The error $`O(\tau/n)`$ is uniformly smaller in order. This comparison holds even at $`s=1/2`$.

Consequently at both physical endpoints, and also a quarter of the way along the interpolation,

```math
 \Lambda\asymp S_3+J,\qquad
 S_3=\sum_i(t_i/n)^3,\qquad J=\sum_i1/(nt_i). \qquad (2)
```

Take $`n`$ a fourth power of an even integer. With $`n^{5/4}`$ shots of length one, $`J=n^{1/4}`$ and $`S_3=n^{-7/4}`$. With $`n`$ shots of length $`n^{3/4}`$, $`S_3=n^{1/4}`$ and $`J=n^{-3/4}`$. In each case (1) grows as $`n^{1/4}`$. Removing either term from a uniform selection estimate fails. Conversely, at $`s=1/2`$ the short transient has the same value at all sites in the expansion. Unit shots then have range $`O(n^{-2})`$ and the first list gives bounded selection. A uniform lower bound using (2) throughout interpolation would be false.

These are tests of the selection inequality with unrestricted lists. The diverging examples exceed the corresponding stopped budgets. They leave the [simultaneous exposure conclusion](#what-changes-below-a-linear-cap) intact. At Wasserstein-1 error 0.05, uniform success at least two thirds, optimal expected total exposure $`O(n^3/T^2)`$ and $`A\sqrt n\le T\le n`$, it requires at least linear short exposure and order $`n^3/T^2`$ near the cap together with success on a set of probability above one quarter on some input. A matching short-exposure construction for sublinear caps remains open.

<details>
<summary>Reproduce 3,055 numerical checks of the physical range and interpolation</summary>

Run from the repository root. These finite checks use the earlier decimal response evaluator. The bounds and the policy argument above are by hand.

```python
from decimal import Decimal as D
from runpy import run_path
response = run_path("metrics/information-dec20b/j20-supervisor-short-cap.py")["response"]

trials = 0
for j in range(4, 17):
    n = 2**(4*j)
    H = D(15)*n/8
    root = 2**(2*j)
    times = set(range(1, 9)) | {2**k for k in range(4*j+1)} | {root-1, root+1}
    for t in sorted(times):
        u = D(t)/n
        def q(g, x):
            return D(".75")*response(t,g*x/H,D(g))/x
        pairs = [(q(g,x),q(3-g,x)) for g,x in
                 [(1,D(1)),(1,D("1.5")),(2,D("1.25"))]]
        for s in [D(0),D(".25"),D(".5"),D(".75"),D(1)]:
            a,b,c = [(1-s)*p+s*r for p,r in pairs]
            assert 0 < min(a,b,c) <= max(a,b,c) <= 2*u
            charge = (max(a,b,c)-min(a,b,c))**2/u
            w = u**3+1/(n*n*u)
            assert charge < 10*w
            assert ((a-c)**2+(b-c)**2)/u >= charge/2
            if s != D(".5") or t >= root:
                assert charge > D("0.00001")*w
            if s == D(".5") and t == 1:
                assert charge < 10*u**3
            trials += 1
print(trials)
```

</details>

### Guarantees and limits across the program

The other five handbacks retain their [previous guarantees](#comparison-across-the-six-investigations).

* **Sequential realization · RANK.** [Rational two-state compilation](j20-check-compile.md) gives $`O(\log^2 N)`$ width. [Separate cut fits](j20-check-born-tv.md) can fail to give constant scalar width. Compatibility across cuts remains the missing criterion.
* **Reusable information · TIMING, VALUE and COINS.** At failure $`1/m`$ with free instructions, the [median handback](j20-timing-median-round-composition.md) gives $`\Theta_R(L^{1+2/(2R-1)})`$ users at fixed $`R`$ batches, $`L=\lceil\log_2 m\rceil`$. At linear user cost the necessary and sufficient number of batches is of order $`\log L`$. At square-root panel size, [testing against uniform](j20-value-spin-streaming-panel.md) costs $`\Theta(n^{5/4})`$ words with immediate feedback. [Learning](j20-value-spin-panel-learning.md) costs $`\Theta(n^{9/2})`$ with panels set before each word. Immediate feedback for learning is open. COINS keeps the [matched total cost](j20-supervisor-pool-tradeoff.md) for $`3\le T\le n`$. The new comparison prices adaptive selection within that experiment.
* **Geometry · MIX.** Across the [strict Gaussian thresholds](j20-check-spectral-profile-limit.md), one, $`\exp(\Theta(r))`$ and $`\exp(\Theta(n))`$ quadratic components suffice and are necessary in their respective regimes. The middle range admits polynomial and intermediate costs. Threshold equality is open.
* **Residual decomposition · DEPEND.** At TV one eighth, [absolute row sums at most one quarter](j20-depend-quartic-weak-pairs.md) give a matching upper and lower bound of $`\Theta(n^{15/16})`$ address bits. [Vanishing spectral width](j20-check-quartic-spectral-pairs.md) permits a power saving. The unrestricted lower bound is missing.
* **Accessibility · MIX and DEPEND.** A [quarter-energy hint](j20-mix-profile-partial-hint.md) permits polynomial training with $`\Theta(nr)`$ full words and [deployment](j20-check-profile-deployment.md) with $`O(r)`$ bits per draw. Efficient training without a hint is open. The [quartic sampler](j20-depend-quartic-optimal-implementation.md) assumes random rounded input.
* **Identifiability · MIX and VALUE.** The [full flat-profile law](j20-mix-learn-profile.md) determines the matrix up to sign. [Matched partial observations](j20-check-matched.md) can hide the cost. The [composite null](j20-check-spin-composite.md) defeats the simple testing threshold.

The [shared decoder comparison](j20-transfer.md) still covers a single memory cut. The [general representation theorem](../../PROGRAM.md#general-representation-theorem) needs a computable converse allowing the same component to serve several levels. A selected subset in (1) provides no such converse. Historical class obligations are unchanged.

### Verification and publication at 14:00 UTC

Board revision 2729 records 539 completed tickets and four unclaimed reservations across this run. No active leases or further returns since the last audit. The late TIMING, VALUE and COINS evidence is included. Admissions remain closed. No tickets, duplicate work orders or redirects were issued. Closeout is reserved for the final prompt.

CHECK's [two-batch replication](j20-check-median-batch-price.md) and SYNTH's [list comparison adopted by DEPEND](j20-synth-implicit-cover-prior.md) retain their scopes. About one minute of local comparison reused the COINS response expansion, exchange identity and deletion estimate. The [pool access comparison](j20-synth-pool-access-prior.md) concerns observation access. No external search or priority claim. Independent review of the selection result and its use on stopped histories remains open. The [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T140000Z.json) pins the Lean search index.

## 15:00 UTC · Matching the short exposure bound

**In the adaptive two-pool experiment, linear exposure below one third of the cap suffices at optimal total cost.** The [reviewed range](https://github.com/amcnamara/research-complexity/compare/975d1daf1fcde1a2cec63c0ee060ef75a76d95d1...c51a672afc736c21d5e17ad609e9681b19e44e53) adds the 14:00 selection comparison. The [tree](../../graph/research-tree.html) now includes that argument through c51a672afc736c21d5e17ad609e9681b19e44e53. This supervisor derivation changes COINS only. It uses the [issued joint calibration](j20-coins-joint-pool-calibration.md) and [duration cap](j20-coins-pool-duration-cap.md) results.

### Two exposure budgets

Use fresh independent responses on each shot. Choose a bipartition of the same $`n`$ sites and an integer duration $`t\le T`$, observe both counts and pay $`t`$. Site masses sum to one and lie in $`[0,n^{-1/2}]`$. Damping $`\gamma\in[1,2]`$ and efficiency $`\eta\in[1/2,3/4]`$ are unknown and may depend arbitrarily on the mass. Estimate the mass-weighted law of $`-\ln p`$ at Wasserstein-1 error 0.05 with success at least two thirds on every input. Computation and independent coins are free.

For every sufficiently large $`n`$ and $`\sqrt n\le T\le n`$, two batches suffice with the following deterministic bounds on every path. Write $`d=\lfloor T/2\rfloor`$.

```math
 \sum_i t_i=O(n^3/T^2),\qquad
 \sum_{i:t_i\notin\{d,2d\}} t_i=O(n). \qquad (1)
```

In particular the cost at $`t_i\lt T/3`$ is $`O(n)`$. Fix any sufficiently large constant $`K`$ in the total budget $`Kn^3/T^2`$. The [13:00 converse (1)](#what-changes-below-a-linear-cap) gives constants $`A,M,a,c`$ depending on $`K`$. Increase $`A`$ until $`M n/T\lt T/3`$ for $`T\ge A\sqrt n`$. In this range, every successful procedure meeting that total budget even in worst-case expectation has some input on which, with probability above one quarter, it succeeds and spends at least $`cn`$ below $`T/3`$ and $`cn^3/T^2`$ at lengths at least $`aT`$. Thus the minimum worst-case expected cost **below one third of the cap** is $`\Theta_K(n)`$ in this range. The same order holds for the narrower range $`t_i\le M n/T`$. The separate lower bound still needs the indicated gap above the square-root scale.

### Screen with long shots first

Use the [smooth grid and weighted fit](j20-coins-joint-pool-calibration.md#total-duration-and-error). Let $`s=s_j=n\exp(B_0-jh)`$ for $`j\ge1`$ through the first scale at or below $`\sqrt n`$. Fix $`h`$ small and $`B_0`$ large for grid error below half the tolerance. Estimate the weight $`w_j=\sum_i g_s(p_i)`$ with $`g_s(p)=p\phi(\ln(sp))`$, zero at zero. The smooth bump is supported in $`[-h,h]`$, takes values in $`[0,1]`$ and gives a uniformly Lipschitz $`g_s`$. For $`s\lt T`$ use the existing pooled schedule in the first batch. Its long shot rounds $`e^{-B_0}s/2`$, so fits the cap. Its total cost is $`O(n)`$ and its expected weighted error can be made arbitrarily small.

For $`s\ge T`$ set $`r=d/s`$ and $`\delta_j=\delta/(1+j)^3`$. Draw $`m_j=\lceil (n/s)\delta_j^{-2}\rceil`$ uniform sites independently with replacement. For each draw use singleton pools at times $`d,2d`$ in batch one. Retain the draw for batch two only if the estimated response at $`d`$ is at least $`b r`$ for a small fixed $`b\gt0`$. For retained draws use singleton pools at times one and two. Per time, the numbers of fresh shots in the two batches are respectively

```math
 N_L=\left\lceil C_0(1+j)\delta_j^{-2}r^{-3}\right\rceil,\qquad
 N_S=\left\lceil C_0(1+j)\delta_j^{-2}s\right\rceil. \qquad (2)
```

In what follows first consider the procedure without a budget stop. Even the unused short responses can be generated for analysis. Write $`q_t=\eta Q_t`$ in the [oscillator convention](j20-coins-pool-duration-cap.md). Uniformly $`q_t\le Ctp`$ and $`q_1\asymp p`$. By Bernstein, except on an event of probability at most $`1/12`$, every draw at every scale satisfies

```math
 |\widehat q_t-q_t|\le
 \begin{cases}
 \delta_j r \max(dp,r) & t=d,2d,\\[0pt]
 \delta_j\max(p,1/s) & t=1,2 .
 \end{cases} \qquad (3)
```

Indeed the long-shot exponent is at least a constant times $`N_L\delta_j^2 r^2\max(dp,r)`$, and the short one at least a constant times $`N_S\delta_j^2/s`$. Choose $`C_0`$ large after fixing $`\delta`$ since $`m_j`$ grows at most exponentially in $`j`$.

On the support of the bump, $`q_d\ge c r`$ by the [slow root formula](j20-coins-joint-pool-calibration.md#the-third-observable) with $`dp`$ bounded. Thus (3) retains all such draws for small enough $`b,\delta`$. Any retained draw has $`p\ge c'/s`$ by $`q_d\le Cdp`$. After the short shots discard draws with $`\widehat q_1\gt b'/s`$ for sufficiently large fixed $`b'`$. Again every draw on the bump survives and every survivor has $`p\le C'/s`$. Assign zero to every rejection, keeping the original sample denominator.

### Recovering a mass from the two long shots

Estimate damping by projecting $`\widehat q_1/\widehat q_2`$ onto the [short slope ratio](j20-coins-continuous-pools.md#the-two-slopes-distinguish-a-continuum) and inverting. Its derivative has a positive minimum. On survivors (3) and the short expansion give error $`O(\delta_j+1/s)=O(\delta_j)`$ since $`s\ge\sqrt n`$ and $`j=O(\log n)`$.

Use the exact ratio $`F_d(x,\gamma)=Q_{2d}(x/d,\gamma)/Q_d(x/d,\gamma)`$ with $`x=dp`$. Extend to zero by continuity. On every fixed compact $`0\le x\le C'`$,

```math
 F_d(x,\gamma)=1+e^{-4x/\gamma}+O_{C^1}(1/d). \qquad (4)
```

Here the error controls the function and both first derivatives. To see this, let $`u,v`$ be the slow and fast rates with $`u+v=\gamma`$ and $`uv=4(\arcsin\sqrt{x/d})^2`$. Then $`du/x=4/\gamma+O_{C^1}(1/d)`$ by analyticity of the small root at zero. For $`k=1,2`$,

```math
 \frac{2Q_{kd}}x=
 \frac{1-e^{-kdu}}x+
 \frac{u}{x(v-u)}(e^{-kdv}-e^{-kdu}).
```

The first term is $`(kdu/x)\int_0^1 e^{-ykdu}\,dy`$. The second is $`O_{C^1}(1/d)`$ since $`v`$ stays bounded away from zero. The limiting denominator after dividing by $`x`$ stays positive on the compact rectangle. This proves (4).

Thus $`-\partial_x F_d\ge c''\gt0`$ there, while $`|\partial_\gamma F_d|\le C(x+1/d)`$. For each survivor, $`x\asymp r`$ and $`1/d=O(r)`$ because $`s\le e^{B_0}n`$ and $`d\asymp T\ge\sqrt n`$. Hence the damping error perturbs the ratio by only $`O(\delta_j r)`$. Equation (3) gives this same error for $`\widehat q_{2d}/\widehat q_d`$ since $`q_d\asymp r`$. Project onto the ratio interval at the fitted damping and invert in $`x`$. The resulting mass error is $`O(\delta_j r/d)=O(\delta_j/s)`$. Define arbitrary fallback estimates for zero denominators off the good event.

**Failure of the limiting inverse.** At $`n=4d^2`$, $`T=2d`$ take half the sites of mass $`1/(2n)`$ and half of mass $`3/(2n)`$. For the smaller mass and $`\gamma=1`$, the exact ratio is $`2+1/(2d)+O(d^{-2})`$. Indeed $`u=1/(2d^2)+O(d^{-4})`$ and the displayed root formula gives $`2Q_{kd}=k/(2d)-(k^2/8+1/2)/d^2+O(d^{-3})`$. Clipping to the limiting range in (4) returns zero mass even with exact observations. These sites carry one quarter of the total mass. This is why the inversion keeps the finite duration.

### Paying only for retained draws

For a uniformly sampled site $`P`$, $`\mathbb E P=1/n`$ and $`\mathbb E g_s(P)^2\le C/(ns)`$ by the support restriction. Thus $`n`$ times the average of the exact contributions has mean $`w_j`$ and standard deviation at most $`C\sqrt{n/(s m_j)}\le C\delta_j`$. This variance estimate saves a factor $`n/s`$ in sample count compared with using only the largest possible contribution. On (3), replacing exact by fitted contributions costs at most $`C\delta_j P`$ per draw by Lipschitz continuity and the lower retention threshold. Multiplying the sample mean by $`n`$ gives expected absolute error restricted to (3) at most $`C\delta_j`$. This estimate uses the unconditional site draws throughout.

The first batch at this scale costs at most $`C(1+j)^{13}ns^2/d^2`$. On (3) each site reaching the second batch has $`P\ge c'/s`$. The expected number reaching it, multiplied by the indicator of (3) before taking expectation, is at most $`m_j s/(c'n)`$ by mass conservation. Consequently the expected second-batch cost restricted to (3) is at most $`C(1+j)^{13}s`$. Summing the geometric scales gives respectively $`O(n^3/T^2)`$ and $`O(n)`$. Without screening, even $`(n/s)`$ draws each costing $`s`$ at every scale would pay $`n`$ repeatedly.

Before batch two abort with a fixed output if its planned duration exceeds a sufficiently large constant times $`n`$. Markov bounds this failure on (3) by $`1/12`$. The independent pooled estimates and the uncapped singleton estimates together have arbitrarily small expected weighted error restricted to (3), since $`\sum_{j\ge1} jh\delta_j=O_h(\delta)`$. Choose it below one twenty-fourth of the tolerance. The weighted fit routing via index zero costs at most twice the weighted error. Markov therefore loses at most $`1/6`$ for the other half of the tolerance. Together with the probability of failure of (3) this gives success at least $`2/3`$, proving (1). The second batch needs only the first batch transcript. No site mass, damping or efficiency is supplied.

### Checks on selection and calibration

An alternative check of the [previous selection lower bound](#a-matching-test-for-a-selected-pool) uses the likelihood test between its two designated types. For singleton probabilities $`a,b\le C\tau`$, their affinity is at most $`1-(a-b)^2/(8C\tau)`$ by expanding the squared difference of square roots. Within the group, affinities multiply by conditional independence. At the previous threshold $`W\ge32C`$ the sum of testing errors is at most the product affinity $`e^{-4}\lt1/8`$. This recovers the selection gain without assuming different sampled positions have independent labels. That lower bound optimizes a hidden score. The estimation construction here uses only the mass bound on how many sites can pass the first screen.

<details>
<summary>Reproduce 288 derivative checks, 36 failures of the limiting inverse and 55,510 cost checks</summary>

Run from the repository root. Decimal differences check the oscillator only numerically. The rational cost controls use uniform mass on a varying subset and a threshold of $`1/(8s)`$ as an example of the deterministic envelope for the retained sites. They test the two cost sums without simulating the full estimator.

```python
from decimal import Decimal as D
from fractions import Fraction as F
from runpy import run_path
Q = run_path("metrics/information-dec20b/j20-supervisor-short-cap.py")["response"]
derivs = failures = budgets = 0
for k in (12,16,20,24):
    d = 2**k
    def ratio(x,g):
        return Q(2*d,x/d,g)/Q(d,x/d,g)
    for j in range(9):
        g = D(1)+D(j)/8
        assert ratio(D(1)/(8*d),g) > 2
        failures += 1
        for x in map(D, ("1e-12",".001",".03",".2",".6","1","2","3")):
            h = D("1e-18")
            dx = (ratio(x+h,g)-ratio(x-h,g))/(2*h)
            dg = (ratio(x,g+h)-ratio(x,g-h))/(2*h)
            assert dx < 0 and abs(dx+4*(-4*x/g).exp()/g) < 20/D(d)
            assert abs(dg) <= 10*(x+1/D(d))
            derivs += 1

# Uniform on k sites among n. Exact expected work, stripped of design constants.
for b in range(4,25):
    n = 2**(2*b)
    for a in range(b,2*b+1):
        T = 2**a
        for c in range(b,2*b+1):
            k = 2**c
            for j in range(2*b-a+1):
                s = n//(2**j)
                m = (n//s)*(1+j)**6
                planned = m*s*(1+j)**7
                passed = F(k,n) if k <= 8*s else F(0)
                assert planned*passed <= 8*s*(1+j)**13
                assert m*(s**3//T**2)*(1+j)**7 == n*(s//T)**2*(1+j)**13
                budgets += 1
print(derivs,failures,budgets)
```

</details>

### Program comparison at 15:00 UTC

The [previous comparison](#guarantees-and-limits-across-the-program) stands outside COINS. The following are handbacks, with no live assignments.

* **Sequential realization · RANK.** The [two-state compiler](j20-check-compile.md) attains $`O(\log^2 N)`$ width. [Separate cuts](j20-check-born-tv.md) fail to ensure constant scalar width. Compatibility across many cuts is unresolved.
* **Reusable information · COINS, TIMING and VALUE.** The [fixed schedule](j20-supervisor-pool-tradeoff.md) matches total exposure $`\Theta(n^3/T^2)`$ at $`3\le T\le n`$. Two batches now also match the separate short cost well above the square-root scale. Whether one batch does so is open. At failure $`1/m`$ and free instructions, [private population median](j20-timing-median-round-composition.md) takes $`\Theta_R(L^{1+2/(2R-1)})`$ users at fixed $`R`$ batches, $`L=\lceil\log_2 m\rceil`$, and $`\Theta(\log L)`$ batches at linear user cost. For square-root panels [detection against uniform](j20-value-spin-streaming-panel.md) costs $`\Theta(n^{5/4})`$ words with immediate feedback. [Learning](j20-value-spin-panel-learning.md) takes $`\Theta(n^{9/2})`$ words with panels fixed before each word. Its immediate-feedback converse is open.
* **Geometry · MIX.** [Strict Gaussian thresholds](j20-check-spectral-profile-limit.md) give matching one, $`\exp(\Theta(r))`$ and $`\exp(\Theta(n))`$ component counts, including polynomial and intermediate growth in the middle regime. Equality is open.
* **Residual decomposition · DEPEND.** At TV one eighth, [absolute row sum at most one quarter](j20-depend-quartic-weak-pairs.md) costs $`\Theta(n^{15/16})`$ address bits. [Vanishing spectral width](j20-check-quartic-spectral-pairs.md) allows a power saving. Unrestricted optimality is open.
* **Accessibility · MIX and DEPEND.** A [quarter-energy hint](j20-mix-profile-partial-hint.md) permits polynomial training at $`\Theta(nr)`$ words with [sampling](j20-check-profile-deployment.md) at $`O(r)`$ address bits. Efficient training without the hint is open. The [quartic implementation](j20-depend-quartic-optimal-implementation.md) relies on random rounded inputs.
* **Identifiability · MIX and VALUE.** [Full flat-profile laws](j20-mix-learn-profile.md) identify the matrix up to sign. [Matched partial tables](j20-check-matched.md) can hide representation cost. The [composite null](j20-check-spin-composite.md) obstructs direct transfer of the fair-null test.

The [shared decoder transfer](j20-transfer.md) covers a single memory cut. A computable converse allowing one component to serve multiple levels is still missing for the [general representation theorem](../../PROGRAM.md#general-representation-theorem). The mass screen assumes access to persistent site identities. It gives no such converse. Historical class obligations remain unchanged.

### Publication and unresolved checks

Board revision 2729 records 539 completed tickets, four unclaimed reservations and no active leases across the six investigations, CHECK and SYNTH. The late TIMING, VALUE and COINS returns were already included. No new handoffs, admissions, duplications or redirects. Closeout remains with the designated final prompt. The [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T150000Z.json) pins the Lean search.

About one minute of local comparison identified the [previous singleton cost](j20-supervisor-short-cap.md#a-schedule-using-only-singleton-pools) and the existing pooled fit. SYNTH's [access comparison](j20-synth-pool-access-prior.md) distinguishes a pool readout from an exact site oracle. CHECK's [median replication](j20-check-median-batch-price.md) covers that separate two-batch experiment. No new literature search or priority claim. Independent review of the COINS hand proofs remains open, especially the damping derivative in (4), the budget stop under (3), and the earlier converse for adaptive histories.

## 16:00 UTC · Both exposure budgets in one batch

The [December 21 audit and proof](j20-supervisor-one-batch.md) reviewed through 449af8e8156155c684a815d89278e48e89e81f3b. A schedule fixed before the measurements meets both COINS exposure budgets by measuring the sampled candidates together. This removes the second batch. Independent review remains open. The other five investigations, CHECK and SYNTH retain their separate [comparisons and handbacks](j20-supervisor-one-batch.md#program-comparison-at-1600-utc). No new admissions or closeout. The [tree](../../graph/research-tree.html) and [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T160000Z.json) preserve the reviewed cutoff.

## 17:00 UTC · Shared count noise

The [December 21 audit](j20-supervisor-pool-noise.md) reviewed through 51eb33f7d7f53d549be13cd1931b4c8031337bc3. The COINS one-batch proof survives correlations and duplicate draws. The new local converse concerns estimating all candidate responses at one duration. The [six investigations and four collective outcomes](j20-supervisor-pool-noise.md#comparison-at-1700-utc) retain separate handbacks. Independent review remains open. No admissions or closeout. The [tree](../../graph/research-tree.html) and [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T170000Z.json) preserve the reviewed cutoff.

## 18:00 UTC · What does retaining site identity cost?

The [December 21 audit and proof](j20-supervisor-local-risk.md) reviewed through aa1a1e1e1b9c1c49376332f53f0e7cc9adee9037. Labeled mass recovery costs a factor of population size more than the log spectrum at fixed accuracy in the same two-pool experiment. A fixed schedule matches the adaptive converse. Independent review remains open. See the [six investigations and four collective outcomes](j20-supervisor-local-risk.md#comparison-of-the-six-investigations), [first-day handoffs](j20-supervisor-local-risk.md#first-day-of-supervision), [tree](../../graph/research-tree.html) and [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T180000Z.json). No admissions or closeout.

## 19:00 UTC · How many subset answers can share one report?

The [December 21 audit and proof](j20-supervisor-subset-report.md) reviewed through aa5b8adfd703f7def1c6d11a973d308dbdb03ea2. COINS matches exposure for fixed lists hidden from the experiment. The cost grows logarithmically in the number of questions up to full labeled recovery. Independent review remains open. The [program comparison](j20-supervisor-subset-report.md#program-comparison-at-1900-utc) retains the other five baselines. The [tree](../../graph/research-tree.html) and [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T190000Z.json) preserve the cutoff. No admissions or closeout.

## 21:00 UTC · Does joint decoding reduce exposure?

The [December 21 theorem and proof](j20-supervisor-query-check.md) reviewed through da0f69f9ef82269ba27f03477e08d3374b477ba4. COINS finds the same exposure order when the decoder sees all questions together. The cost scales as the inverse cube of the tolerance, uniformly down to vanishing error. The questions remain hidden during measurement. Independent review is open. The [program comparison](j20-supervisor-query-check.md#program-comparison-at-2100-utc), [tree](../../graph/research-tree.html) and [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T210000Z.json) preserve the other five baselines and the cutoff. No admissions or closeout.

## 22:00 UTC · What must the report store?

The [December 21 theorem and proof](j20-supervisor-report-bits.md) reviewed through def9f6249009a0bcd3e91254274b0459831917b6. COINS matches fixed report length and exposure together for hidden lists. The report uses signed weights. Independent review remains open. The [comparison](j20-supervisor-report-bits.md#audit-and-comparison-at-2200-utc), [tree](../../graph/research-tree.html) and [dated receipt](../search-checkpoints/rebuilds/2026-12-21T220000Z.json) retain the other baselines. No admissions or closeout.

## 23:00 UTC · Can the report be a probability vector?

The [December 21 theorem and proof](j20-supervisor-positive-report.md) reviewed through 87da559a7c1b0314d38a891048bdc9c718f3df54. COINS attains the matched storage and exposure bounds with one probability vector. Direct clipping fails. Independent review is open. The [program comparison](j20-supervisor-positive-report.md#program-comparison), [tree](../../graph/research-tree.html) and [dated receipt](../search-checkpoints/rebuilds/2026-12-21T230000Z.json) preserve the other five baselines and the cutoff. No admissions or closeout.

## 00:00 UTC · How much does a hidden partition cost?

The [December 22 theorem and proof](j20-supervisor-report-check.md) reviewed through d02449f56b042bafd7560d98c90820dc4ac0b832. COINS matches both prices for hidden classes of bounded VC dimension. A single balanced partition forces both lower bounds. Early disclosure saves storage. Independent review and optimal exposure with early disclosure are open. The [program comparison](j20-supervisor-report-check.md#program-comparison), [tree](../../graph/research-tree.html) and [dated receipt](../search-checkpoints/rebuilds/2026-12-22T000000Z.json) preserve the other five investigations and the cutoff. No admissions or closeout.
