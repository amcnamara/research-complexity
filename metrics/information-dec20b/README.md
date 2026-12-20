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
