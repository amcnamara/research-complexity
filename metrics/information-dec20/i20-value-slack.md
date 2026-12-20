# Fixed extra TV removes the support obstruction for tagged fallbacks

**VALUE · i20-value-slack · 20 December 2026 · seat 3.** Starting at `710e73824`. This checkpoint covers full TV for a family including the unbounded-support examples. General channels remain open.

## Claim

Use the [announced-pair criterion (1)](i20-value-subsets.md) at `028c60768`, [checked](i20-check-subsets.md) at `445f7a961`. The state word is arbitrary. Bob alone receives independent observation rows. One fixed-length message precedes the announcement of two distinct positions. Return a constant everywhere else. Compare to independent alternative rows on the announced pair in TV after averaging randomness and observations, worst over words and pairs. Independent shared bits and private draws are free.

For every full-support prior a lottery may choose a channel $`P(U\mid X)`$. Each branch pays $`I(X;U\mid Y)`$, with independent records at the two sites and any joint decoder. Require a common rate cap per branch and mixed pair TV at most $`e=2/5`$, both with arbitrarily small slack. Let $R$ be the least such rate. The support in question is the number of branches of this lottery.

Generalize [the tagged construction](i20-value-branches.md) at `710e73824`, [checked](i20-check-branches.md) at `92b80dc81`. A state $`X=(G,V,W)`$ consists of a class $`i\in[m]`$, a primary string of $L$ bits and a list $W$ of fallback strings of $N$ bits. Every combination is allowed. In class $i$ Bob sees $`Y=(i,S,W_S)`$ for an independent tag $`S\sim a_i`$. The target names fallback $s$ with probability $`d_i(s)`$ or the primary with the remaining probability, reporting its true string. The tag alphabet is arbitrary finite. We allow target mass at impossible observed tags.

Fix $`0\lt\delta\lt1/10`$, set $`t=\delta/100`$, and suppose

```math
R\le L,\qquad L\ge 2/t^2,\qquad N\ge4mL/t^2. \qquad (1)
```

Then **support bounded only by $`\delta`$ suffices at rate $R$ and TV $`e+\delta`$**. This covers the entire explicit sequence at `710e73824`. Indeed for each fixed $`\delta`$ its $`N=L^2`$ and lengths (2) satisfy (1) for all sufficiently large $m$. For the finitely many earlier members, preserve all mixed row probabilities by finite dimensional convex reduction, with dimension bounded by the maximum of their fixed table sizes. This latter observation assumes the particular finite tables in that sequence.

## Reducing arbitrary records to availability flags

Fix desired class weights $p$. For the converse calculation only take class weights $`p'=(1-t)p+t\mathbf1/m`$ and independent uniform strings. Use a lottery at this full-support prior with slacks at most $t$. In each branch let $`v_i`$ be the mean largest posterior probability of $V$ given $`U,W,G=i`$. The tag is independent of these variables given class. By expanding first in $W$ and using one bit for the error flag of the best primary guess,

```math
(1-t)L\sum_i p_i v_i\le L\sum_i p'_i v_i
\le I(V;U\mid W,G)+1\le R+2. \qquad (2)
```

By [CHECK's selected-tag bound](i20-check-branches.md), the chance per position of a correct fallback of a tag **other** than the observed one, given the class pair and branch, is at most

```math
\frac{m(R+t)/t+1}{N}\le t .
```

Indeed resample that site's auxiliary from its conditional law given the observation, retaining the independent other site. Its divergence cost under the actual conditional law relative to the resampled law is at most $`(R+t)/p'_i`$. Under resampling the unseen string at the output's chosen different tag is uniform. Binary data processing for correctness gives the bound, including arbitrary random choice of which tag to name.

Now replace the auxiliary by a true primary string with probability $`v_i`$ and an erasure otherwise, independently of all strings and the tag. A simplified decoder only needs the classes, observed tags and these availability flags. It may name an observed fallback or an available primary at each position. It copies the corresponding strings. It can meet TV at most $`e+3t`$ on every class pair after mixing.

To prove this, average the actual law at fixed classes over uniform independent strings and track the correct submeasure on pairs of report kinds. At each state pair the target has one correct value per kind. The average correct submeasure thus has overlap at least $`1-e-t`$ with the target kind distribution, by concavity of overlap. Discarding correct wrong-tag reports loses at most $`2t`$. To implement the remaining submeasure, first consider an auxiliary calculation conditional on both complete lists, records, tags, branch and the proposed reports. Each primary guess has conditional correctness at most that site's posterior maximum, and the two hidden primaries factor conditionally. Draw independent flags with probabilities these maxima. The chance that every named primary is available dominates the conditional mass of the correct proposal. Thin on availability to retain precisely that mass and fill the remainder by observed fallbacks. The two flags before thinning, given branch and classes, are independent of each other and the tags with probabilities $`v_i,v_j`$. Disintegrate the resulting valid kind choices given just these flags, tags and classes. The branch can be averaged out in this disintegration. This proves the assertion for the new records, uniformly even on nonuniform strings since no choice uses their contents.

If $`R\ge tL`$, thin each branch's availability by the common multiplier

```math
h=(1-t)R/(R+2)\ge1-2t.
```

The rate for any prior with weights $p$ is at most $`Lh\sum_i p_i v_i\le R`$ by (2). A pair loses at most $`4t`$ TV by coupling. If $`R\lt tL`$, apply the argument separately for each class pair, with $p$ giving half the weight to each endpoint, or unit weight to the repeated class. By (2) each endpoint has $`v_i\le2(R+2)/((1-t)L)\lt3t`$. Erase both primaries always at additional loss at most $`6t`$. This uses the same empty auxiliary at every pair and just a pair-specific decoder. The small-rate case is finished.

## Compressing the lottery

Bin the ratios $`d_i(s)/a_i(s)`$ up to $`1/t`$ into intervals of width at most $t$. Use one further tail bin above this cutoff, including zero denominators. The observed probability of this tail is at most $t$. Write $`J=\lceil1/t^2\rceil+1`$ for the bin bound. Record for each class its binned observation distribution and its binned target distribution including the primary. On the coarse problem Bob sees the classes, flags and observed bins, and may use a primary when available or report the observed bin. The full decoder induces such a rule by conditional averaging. The error bound passes by projection.

Classify these two distributions by rounding each mass down on mesh $`t/(J+1)`$. There are at most

```math
K=(1+\lceil(J+1)/t\rceil)^{2J+1}
```

types. In a type, either distribution changes in TV by at most $t$. In every branch average the thinned availabilities within each type with weights proportional to $p$ (any weights on a zero-mass type). This preserves its weighted charge. To decode a pair, draw an old class per site according to those weights conditional on that site's actual flag and the branch, independently between the two sites. For a zero-probability flag choose arbitrarily. These are exactly the class and flag laws obtained by choosing the old classes first and generating their flags, even for two positions of the same type. Use the old class pair's coarse rule on the actual bins. Changing the old observed bin laws to the actual ones costs at most $`2t`$ by coupling, and changing target laws costs at most another $`2t`$.

After this averaging, the decoder can again discard the branch by conditioning its choices on the flags, classes and bins. Only the two-flag probabilities matter. For branch vector $u$ on the occupied types, these probabilities are determined by the mixed first and second moments of $u$, including squares. Preserve them with at most

```math
1+K+K(K+1)/2 \qquad (3)
```

of the branches. Indeed affine dependence among more moment vectors permits adjusting the weights along a zero-sum dependence until one vanishes. Iterate. The cap holds individually on every retained branch.

Finally lift bin reports by using the observed tag in each named bin. Conditional on the reported bins and kinds, the reported fallback tags have their observed conditional laws independently because the rule uses no finer information. Off the tail, spreading each target bin mass proportionally to observation probabilities costs at most $t$ in total absolute mass per site. Within a bin the likelihood ratio differs from its conditional mean by at most $t$. Thus the pair overlap on outputs naming no tail drops by at most $`2t`$ by expanding the product difference. All overlap on outputs naming any tail is at most the actual probability of observing at least one tail, at most $`2t`$. These estimates also cover bins of zero observed mass. In total the TV is at most $`e+17t\lt e+\delta`$.

## Verification and limits

- [Exact Python checks](i20-value-slack.py) via `python3.13 -B metrics/information-dec20/i20-value-slack.py` test 225 primary guesses, 256 rules on a coarse pair with a high-likelihood tail, endpoint budgets, and within-type flag averaging including repeated types.
- [Lean](i20-value-slack.lean) v4.19.0 with project Mathlib and `--trust=0 -DwarningAsError=true` checks multiplication of guess bounds, thinning, its lower bound and the additive error budget. All four declarations report only `propext`, `Classical.choice` and `Quot.sound`. The information and conditional-law arguments remain mathematical.

The [posterior library](i20-value-growing.md) at `8bd70d881` allows dimension-dependent discretization. Here (3) is independent of all alphabet sizes under (1). We changed the available channels before reducing support. [SYNTH](i20-synth-resample.md) at `7b607d412` explains the obstacle to subsampling the supplied branches alone. No claim on general seed cost or priority. The open step outside this family is replacing arbitrary posteriors by bounded-size decision records without extra rate or excessive TV.
