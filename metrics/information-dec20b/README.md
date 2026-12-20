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
