# Sources and scope of the comparison

CLOCK · [clock](../../../../../../OBLIGATIONS.md) · 27 December 2026 UTC

## Comparisons with primary statements

* [Bertoni and Goldwurm, Proposition 8, p. 147](https://www.numdam.org/item/ITA_1993__27_2_135_0.pdf#page=14) give unary counting completeness for one-way deterministic two-head automata. The proof uses a common polynomial duration for computations at a given input and increasing lengths for adjacent configurations. The configuration at step $i$ already has length $`n+i+1`$. There is no squared-logarithmic all-input gap guarantee there. Here the verifier is promised even on failed prefixes, and only its **set of lengths** is transferred.
* [Dawar and Kopczyński, p. 5](https://lmcs.episciences.org/4050/pdf#page=5) define simultaneous nondeterministic time and space classes for spectra on binary numbers. [Chen, Müller and Yokoyama, Theorem 3.7 and equation (2)](https://arxiv.org/pdf/2211.06121v1#page=10) put binary computations at exact blank times. Their [space-sensitive variant, pp. 13–14](https://arxiv.org/pdf/2211.06121v1#page=13) also controls a logarithmic budget. The present question concerns a compiler to a different machine model with arbitrary monotone reindexing, including exclusion of all additional lengths.
* [Goldsmith, Ogihara and Rothe, Theorems 3.2 and 3.4](https://www.cs.uky.edu/~goldsmit/papers/tallysets.pdf#page=9) compare census computation, ranking and tally counting at polynomial time. [Abascal, Hemaspaandra, Maimon and Rubery, Definitions 2.2–2.5](https://arxiv.org/pdf/1611.01696v6#page=3) distinguish what a ranking algorithm must do away from set members. Their [Theorem 5.6](https://arxiv.org/pdf/1611.01696v6#page=13) compares complement and join for semistrong polynomial-time ranking. Here an inverse is a **relation** certified nondeterministically at simultaneous bounds. The additional hypothesis making positive range tests sufficient is an effective recoder on other sources.
* [Glasser and Hemaspaandra, pp. 2–4](https://arxiv.org/pdf/cs/0007025#page=2) explain the census method of verifying enough distinct positives to exhaust a set. We use that elementary principle with sequential certificates for exponentially many indices. The tally construction obtains the exact total by complementary blocks and learns a safe spacing from bounded runs of its own compiled unary caller.
* [Hartmanis, Immerman and Sewelson, Theorem 14, pp. 175–177](https://people.cs.umass.edu/~immerman/HIS85.pdf#page=18) already combine a padded nondeterministic exponential-time language with a competing requirement in one oracle. Here there is an additional dependence from answers placed at **short** addresses back to the computations they describe. The perturbation argument bounds this dependence while enforcing all parity equations and an independent space obstruction. We use only the stated common oracle model.
* For the ordinary endpoint use [Chen and Flum, Theorem 34](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31) and [Definition 6 and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). Their equivalences concern deterministic checking with polynomial time per fixed parameter and p-optimality including proof translation. They do not require computable access to each exponent.

## Checkout dependencies

The [first-hour comparison](../../reports/2026-12-27-064540-hour-01.md) and [squared-logarithmic analysis](../logic-clock-square/transfer.md) concern **eligible** histories. [SYNTH](../logic-synth/queries.md) supplies the fixed-description versus moving-description distinction. The [literal proof](literal.md) states exactly which parts of [the counted correspondence](../logic-clock-count/census.md) are used and notes the limit of [its review](../logic-check-count/review.md). For the isolated range example the [real-time residue construction](../logic-clock-sparse/return.md) is at `b6bd08867afb3cbeffed825704259571133157b7`. The [common charged convention](../logic-oracle-joint/joint.md) is from `6d00ff68bae78acc60c657146274d000c805b2f4`. The present common oracles use fresh tables. None of the earlier independent verdicts assesses these new transfers.

## Search coverage

The local program search used both semantic and lexical matches for exact acceptance spectra, unary increasing maps, simultaneous space, census, tally and rank. The academic index reported S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv 316 with metadata through 25 December 2026 and Crossref to arXiv links from July 2026. I checked titles and both reference and citation directions under the following identifiers.

| Comparison | Identifiers and limits |
|---|---|
| Exact time | `2211.06121` and `10.1017/jsl.2024.44` have different citation and reference lists. The exact locators above are for v1. |
| Simultaneous spectra | `1609.01789` and `10.23638/lmcs-13(4:6)2017` resolve to the same title. Local reference lists were empty. |
| Census | `cs/9809002` and `10.1006/inco.1999.2810` point to the later closure paper. `cs/0007025` and `10.1145/356458.356459` have one local citing item each. No useful backward edges for either. |
| Ranking | `1611.01696` and `10.1016/j.jcss.2021.02.004` give different lookup coverage. The definition and theorem numbering above are for v6. |
| Oracle | `10.1016/S0019-9958(85)80004-8` and `10.1145/800061.808769` have different citing coverage and empty local reference lists. The cited proof is from the journal scan. |
| Two heads | The local title searches did not recover the 1993 comparison reliably. I checked the NUMDAM text directly. |

Public searches also covered monotone tally reductions, two-head censuses, short and long queries, oracle collapse with sparse or tally languages and simultaneous time and space. The searches were selective, some citation lists were sampled, and the editions were not exhaustively reconciled. **Priority is open.** The proposed contributions to test are the effective tally implication, the positive range criterion in its two settings and the two recursive oracle separations. No novelty claim rests on a search miss.
