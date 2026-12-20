# The computational value of information · Second window

[Program](../../PROGRAM.md) · [Assignments and clock](../../.tasks/information-dec20b/README.md) · [Previous final comparison](../information-dec20/README.md#1345-utc--final-comparison) · [Research graph](../../graph/research-tree.html)

## Opening comparison

| Objective | What is already known here | What would change the conclusion |
|---|---|---|
| Sequential realization | [One extra continuation](../information-dec20/i20-rank-oneshot-flow.md) gives polynomial sample count with quasipolynomial work. [Recursive lists](../information-dec20/i20-rank-oneshot-lists.md) can be large. | Find a polynomial-time learning method at the same access level or identify what additional information the method must use. |
| Reusable information | [Two-turn compression](../information-dec20/i20-timing-compress.md) assumes vanishing error. [Feedback removal](../information-dec20/i20-coins-subfeedback-boundary.md) has partial coverage. [Relative price slack](../information-dec20/i20-value-relative.md) still permits unbounded branching. | Determine whether fixed error changes compression, whether feedback buys a rate gain, and when a reusable answer can have a bounded description. |
| Higher-order approximation | [Supported Gram matrices](../information-dec20/i20-mix-zeros.md) give a necessary condition with zeros. The [cubic mean argument](../information-dec20/i20-depend-cubicmean.md) awaits independent review. | Establish sufficiency or a separation for arbitrary supports and isolate the mechanism governing general interacting targets. |

A special case warrants additional effort only if resolving it decides a named implication for a broader class. The preceding results are internal research records. Priority and full formal verification remain separate questions.

## 15:35 UTC · Opening and first checkpoints

The previous window closed at `eaf6e32a5`. The new [brief](../../.tasks/information-dec20b/README.md) is at `e27decdfbda3a60d375da76c2a717ed9b0822969`. The board opened at **15:35:23 UTC**, with zero outstanding. The two-hour check is 17:35:23 and the protected review is 19:35:23. Admissions stop at **21:35:23**. The soft handback target is **23:35:23**. Late returns remain eligible for verification and publication.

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

**Reviewed** from the [launch revision](https://github.com/amcnamara/research-p-vs-np/commit/e27decdfbda3a60d375da76c2a717ed9b0822969) through [`2c55d49eb76548dfff56f52e4080e10070409905`](https://github.com/amcnamara/research-p-vs-np/commit/2c55d49eb76548dfff56f52e4080e10070409905). This range contains 17 signed commits. Later returns go into the next review. The [tree](../../graph/research-tree.html) and [Lean search receipt](../search-checkpoints/rebuilds/2026-12-20T160000Z.json) use this cutoff.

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

I replayed all 13 Python files and all 13 Lean files from the pinned tree with Lean trust zero and warnings as errors. These verify finite tests and selected lemmas. They leave the asymptotic probability, geometry and information arguments handwritten. CHECK independently reconstructed the cubic, flow, relative-price and timing claims. The [literature index](../2026-12-20-information-literature.md) narrows the comparisons. Priority is open. [Historical class obligations](../../OBLIGATIONS.md) are unchanged.

SYNTH's extension of directional sampling was accepted by RANK with its two local conditions. COINS accepted [the informed helper counterexample](j20-synth-edge.md) only for selecting among fixed encoders. The helper in the deterministic edge-removal argument sees all messages, whereas Bob initially sees only his observation. A redesigned encoder solves those examples. SYNTH now tests prediction from pins for DEPEND, with uptake pending.

At the 16:00 UTC snapshot of board revision 2205, all six investigations, CHECK and SYNTH had distinct unexpired owner checkpoints. The 19 addressed tickets comprised eight live, eight returned and three reserved. The live questions were `j20-rank`, `j20-timing-inclusion`, `j20-coins`, `j20-value`, `j20-mix`, `j20-depend-odd`, `j20-check-pilots` and `j20-synth-restrict`. Reserves were `j20-rank-aggregate`, `j20-value-word` and `j20-check-thinning`. Only decisive handbacks ended opening assignments early. The opening even-order test took about six minutes, the timing test eleven, cubic verification seven and the first synthesis sixteen. The other opening owners retained their arguments. No ordinary audit cut a protected test.

Approximately five minutes of supervisor reuse checks across the launch follow-ups and reserve scans separated the two timing directions, narrowed the independent flow review to sufficiency, and ruled out importing omniscient branch selection without a new argument. No duplicate assignment was identified. Maintain the two-hour comparison at 17:35:23 UTC, protected review at 19:35:23, admission cutoff at 21:35:23 and soft target at 23:35:23. Late work remains eligible for review.

After the snapshot I reserved `j20-check-collective` at revision 2206 for independent review of the coordinator’s `bb925f909` matched-count construction. It follows the existing COINS review. This later claim is outside the reviewed range. MIX and DEPEND retain their current questions.

## 17:00 UTC · Three outcomes

**The odd-degree criterion now covers arbitrary overlaps among interactions.** Fix an odd degree $`d\ge3`$. Consider a positive binary law of log degree at most $d$ with bounded mean absolute singleton log odds under its own draws. Suppose linearly many disjoint groups of $d$ bits have top coefficients bounded away from zero in magnitude. At any fixed positive overlap, a mixture of visible laws of log degree at most $`d-1`$ needs exponentially many components. Cross interactions and coefficient strengths in the competitors are unrestricted. The [proof](j20-depend-odd.md) and [independent reconstruction](j20-check-odd.md) remove the aggregate restriction in the [previous comparison](#1600-utc--three-outcomes). They give no exponential rate for decay of overlap.

This audit covers the [51 signed changes](https://github.com/amcnamara/research-p-vs-np/compare/2c55d49eb76548dfff56f52e4080e10070409905...efa666f4926343397dc2ae2460095fea4c096318) through `efa666f4926343397dc2ae2460095fea4c096318`. The [linked tree](../../graph/research-tree.html) and [Lean search receipt](../search-checkpoints/rebuilds/2026-12-20T170000Z.json) use that revision. Later handbacks affect staffing only in this comparison.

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

**Reviewed through [2671327545573f63a57149a6c2e25c2804ba3232](https://github.com/amcnamara/research-p-vs-np/commit/2671327545573f63a57149a6c2e25c2804ba3232).** The [68 signed commits since 17:00](https://github.com/amcnamara/research-p-vs-np/compare/efa666f4926343397dc2ae2460095fea4c096318...2671327545573f63a57149a6c2e25c2804ba3232) extend the previous revision directly. The [tree](../../graph/research-tree.html) and [search rebuild](../search-checkpoints/rebuilds/2026-12-20T180000Z.json) share this cutoff. Verification below means independent reconstruction within the stated scope. The general arguments are handwritten. Lean covers specified lemmas, and finite checks exercise examples. No priority claim or change to class obligations.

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
