# Odd order and bounded mean log odds force exponential visible mixture size

DEPEND · Family 442 · j20-depend-odd · 20 December 2026. Author proof, pending adversarial review and independent verification. Literature priority open. No class obligation changes. Follows [the cubic theorem](../information-dec20/i20-depend-cubicmean.md) `cb2e8571e`, [the even counterexample](j20-depend.md) and [the aggregate argument](j20-depend-odd-aggregate.md).

## Claim

Fix odd $`d\ge3`$ and positive $`\alpha,b,C,a_0`$. Let $P$ be a positive law on $n$ visible bits with multilinear log density $H$ of degree at most $d$ in zero-one coordinates. Suppose

```math
\sum_{j=1}^n \mathbb E_P|\partial_j H|\le Cn,\qquad |T_i|\ge b\quad\text{on at least }\alpha n\text{ disjoint blocks of size }d. \qquad (1)
```

Here $`T_i`$ is the coefficient of the whole block, also its alternating log contrast at every exterior. The derivative is the singleton log odds at the sampled exterior. Allow any other interactions through order $d$, including arbitrary overlaps and strengths.

Let $Q$ be any mixture of $K$ laws on the same visible bits with log density of degree at most $`d-1`$. Only the mixture label is hidden. Cross interactions, strengths, label probabilities, computation and randomness are free. Then

```math
1-\mathrm{TV}(P,Q)\ge a_0\quad\Longrightarrow\quad\log K=\Omega_{d,\alpha,b,C,a_0}(n). \qquad (2)
```

The claim extends to limits of such rivals at each size by positive approximation with half the overlap. Logs are natural. This is a fixed-error component bound. We do not infer exponential decay of overlap.

The proof uses two ways of changing one block. One changes the input in the actual polynomial. The other changes the displayed letter while keeping a short record fixed. A central step proves that a sequence of alternating sums in these two substitutions vanishes once the sum of the orders exceeds the polynomial degree. It allows both substitutions on the same bit many times. This gives a finite polynomial in the repetition counts of certain reversible moves. Odd dilation then tests both signs of its highest part. No commutation of different moves is assumed.

## A high entropy section

Argue by contradiction along a sequence with $`\log K=o(n)`$. Apply [the harmonic section reduction](j20-depend-odd-aggregate.md#reduce-to-a-near-product) with no aggregate or remainder condition in that step. Recall why it applies. Pin all but a uniform subset of $m$ of the $r$ matched blocks and use $`U=\bigotimes_i u_i`$ for the product of free block marginals conditional on pins. If $`T_m'`$ is mean conditional total correlation, removing a free block gives $`\sum_{m=2}^r T_m'/(m(m-1))\le d\log2`$. Choose $`1+\log K\ll m\ll r`$ with $`T_m'=o(m)`$, where $`\ll`$ here and below denotes little-oh. Under the pins of the normalized common part $`\mu=\min(P,Q)/(1-\mathrm{TV}(P,Q))`$, fix sections with

```math
D(P_*\Vert U)+D(\mu_*\Vert U)+D(\mu_*\Vert Q_*)=o(m),\qquad \sum_{j\text{ free}}\mathbb E_{P_*}|\partial_j H|=O(m).
```

Indeed domination bounds the mean of the first and last quantities, splitting $P$ into the common part and the rest costs at most $`\log2`$ before dividing by overlap for the second, and domination by $`Q/a_0`$ bounds the third in mean by $`\log(1/a_0)`$. Use Markov jointly. At least half the free blocks have bounded summed expected absolute logits, hence marginal floor $`s\gt 0`$ and tight full log ratios for moves between any two letters by the [finite path argument](j20-depend-odd-aggregate.md#transferring-arbitrary-integer-shifts). In detail, transport a sampled word by a sequence of at most $d$ bit flips. A first excessive absolute logit costs at most the expected absolute logit divided by the next threshold times the exponential of previous thresholds summed, by injectivity at fixed start. Choose thresholds successively and sum over finitely many starts and paths. A bounded range of log ratios on a positive fraction of exteriors gives the marginal floor.

The two common-part divergences bound minus twice log affinity between $`U,Q_*`$ above by comparison with their normalized geometric mean. The [product theorem](../information-dec20/i20-mix-order.md#product-lemma), [checked independently](../information-dec20/i20-check-order.md), therefore implies $`\sum_i (\min_t u_i(t))(1-1/\cosh(\Delta_i/2))=o(m)`$, since component conditioning preserves order and mixing costs at most $`\log K`$. Here $`\Delta_i`$ is the alternating log contrast of $`u_i`$. Retain a fixed linear fraction of blocks with floor, tight ratios and $`|\Delta_i|=o(1)`$ uniformly.

For each retained block of letter $t$ activate independently given the word with probability $`s/u_i(t)`$. Under $U$ this activates with probability $`2^ds`$ and gives an independent uniform letter. Keep the first $N$ active blocks for a fixed sufficiently small positive fraction $`N/m`$ up to rounding. Failure has exponentially small reference probability by the binomial tail, hence true probability $`o(1)`$ by the binary divergence bound. Condition on success. Put the mask and all unused letters into the environment $Z$. By the chain rule the conditional law $`p_Z`$ of the kept letters $X$ has

```math
\delta_N=\mathbb E D(p_Z\Vert\mathrm{Unif}(\mathcal A^N))=o(N),\qquad \mathcal A=\{0,1\}^d. \qquad (3)
```

Its log density equals $H$ on the section minus the sum of $`\log u_i`$ over kept blocks up to an additive constant. In particular it has degree at most $d$, its whole-block coefficients have magnitude at least $`b/2`$ eventually, and its log ratios at a uniform kept index remain tight by the fixed fraction and floor. A substitution below always acts on an entire letter.

## Two substitutions

We state the tools for any fixed finite alphabet $`\mathcal A`$ that is a disjoint union of Boolean cubes, including points. Call a function affine on the pieces if it restricts to an affine function on each cube. A polynomial of degree at most $h$ is a linear combination of products of at most $h$ such single-letter factors, allowing repeats, with coefficients depending arbitrarily on $Z$ and the query index. All experiments can be taken finite. The size parameter tends to infinity. In addition to (3) require positivity given the environment and tight log ratios for single-letter changes at a uniform independent index $i$. All convergence and tightness of fields $`f_i(X,Z)`$ below are at this random index. Identify two fields if their difference tends to zero in probability. This permits linear operations with fixed real coefficients.

A physical substitution $`R_t`$ evaluates at $`X^{i:t}`$ obtained by setting the letter at $i$ to $t$. This preserves tightness and equality in the stated sense. Indeed the probability of a failure after the change is at most the probability of exceeding a log ratio threshold $B$ plus $`|\mathcal A| e^B`$ times the original failure probability, by counting preimages.

Call a tight field readable if it can be approximated to vanishing error in probability as

```math
f_i(X,Z)=b_i(Z,J,X_i)+o_{\Pr}(1),\qquad H(J\mid Z)=o(N), \qquad (4)
```

with a common deterministic record of the word and environment prepared before the query. Call it recorded if the last letter input can be omitted. A finite list of records can be joined. In particular

```math
\sum_i\mathbb E D(\mathcal L(X_i\mid Z,J)\Vert\mathrm{Unif}(\mathcal A)) \le \delta_N+H(J\mid Z)=o(N).
```

Thus the law at a uniform index against any bounded record test changes by $`o(1)`$ on replacing the letter by an independent uniform letter, by Pinsker. Define $`V_t f`$ by reading (4) with displayed letter $t$. This is recorded, tight and independent of the approximation chosen modulo vanishing error. To check uniqueness join both records and use the preceding estimate for the disagreement event. Both substitutions are linear on their domains. At the event $`X_i=t`$ each substitution agrees with the input up to vanishing error. Transport physically or by the record estimate to obtain

```math
R_t V_t f=R_t f,\qquad V_t R_t f=V_t f \qquad (5)
```

whenever the fields used are readable. For recorded $f$ we have $`V_t f=f`$.

A thinning leaves a uniform subset of $M$ sites free and adds the mask and pins to $Z$. Choose $`\delta_N+1\ll M\ll N`$. The new deficit is at most the old one in mean, and log ratios are unchanged. Any finite list of already readable fields and operations persists if previous record entropies are also $`o(M)`$. This follows by using the old records and predictions, since a uniform free query is still uniform in the parent. All thinning sizes are chosen from the laws, independent of realized values. Masks at each stage are sampled uniformly within the current set independently of the letters. Successive thinnings retain the intermediate masks in the environment. Activation in the proof of the zero identities below is an auxiliary experiment undone before returning to this system. Arbitrary finite extra lower budgets $`o(N)`$ can be respected by choosing the successive sizes to decrease sufficiently slowly.

## Substitution lemma

For finitely many tight polynomial fields of degree at most $h$ and any fixed finite length bound, after suitable thinnings all words of substitutions through that length are readable. Furthermore, in each position allow either a single substitution of cost zero or an alternating sum of the same kind of substitution over a face in one cube of $`\mathcal A`$, of cost its dimension. Use sign $`(-1)^{k-|u|}`$ at corner $u$ of a $k$-face. Then

```math
\text{a word of total cost greater than }h\text{ gives zero in probability.} \qquad (6)
```

Any prescribed lower budget $`o(N)`$ may be dominated by the final size by a diverging factor. The assertion holds jointly for every such word of bounded length. We prove both assertions by induction on $h$. Degree zero is immediate since all fields then depend only on the environment and index.

### Reading one more field

At degree $h$ first construct the words by ordinary length. At a given stage let $g$ be the initial polynomial or a new field formed by applying a substitution to a previously readable field. It is tight. We need to make it readable. Earlier expressions are represented by fixed actual functions on the current experiment, with the identities already obtained holding up to vanishing error.

Choose a size $`\ell\ll N`$ dominating all current deficits, record entropies, lower budgets and one. First reveal a random initial set of pins so that revealing an additional uniform mask $L$ of size $`\ell`$ adds little information about the tested field at a uniform index in $L$, given its own letter. Here is the precise selection. For fixed $i$, keep $i$ out of an independent uniform ordering of the other sites. Expose successive groups of $`\ell-1`$ other letters, for a number of groups tending to infinity but with total size $`o(N)`$. For any fixed finite binning $`B_i`$ of $`g_i`$, the sum of successive information gains about $`B_i`$ conditional on the ordering, $Z$ and $`X_i`$ is at most $`\log|\mathrm{range}(B_i)|`$. Average also over $i$. Choose one common group number with averaged gain tending to zero, allowing the number of bins to increase sufficiently slowly to cover a growing interval at vanishing mesh with two overflow bins. This is exactly the law obtained by pinning a uniform initial set of the preceding size, then choosing $L$ uniformly among remaining sites and $i$ uniformly in $L$. The remaining order carries no information. Include the initial pins in $Z$ henceforth. By Pinsker,

```math
\mathbb E\,\mathrm{TV}\big(\mathcal L(B_i\mid Z,L,i,X_L),\mathcal L(B_i\mid Z,i,X_i)\big)=o(1). \qquad (7)
```

Generate a second word $Y$ independently from the same law given $`Z,L,X_L`$, agreeing there. In the paired system the letters in $L$ are free and both exteriors are in the environment. The deficit is at most $`2\delta_N`$ by the chain rule, since the exteriors are conditionally independent given the shared letters. For a simultaneous letter change in $L$ the log ratio is the sum of the two original log ratios minus the log ratio of the marginal on $L$. The latter is tight too. In fact at a sampled word the marginal ratio is the conditional expectation of the original ratio given $`Z,L,X_L`$ and the index. Its upper tail is bounded by Markov since the mean ratio is at most $`|\mathcal A|`$. Its lower tail is tight on the log scale since outside a set of probability at most twice the original lower-tail probability, at least half the conditional mass is above that lower threshold.

The difference of the two initial polynomials, evaluated at $`X,Y`$, has degree at most $`h-1`$ in the shared letters. Every term using only shared letters cancels exactly, including all coefficients fixed by the parent environment. It is tight by the marginals. Apply induction in this paired experiment, thinning further to a set $`D\subseteq L`$ of size $m$ dominating the parent deficits, records and lower budgets. All previously constructed operations on either marginal agree with the corresponding operations in the pair. For physical substitutions this is the same change, and for virtual ones use the old records and uniqueness, since their conditional entropies are still $`o(m)`$ and each marginal at a uniform free index is unchanged. By linearity the difference $`g_i(X)-g_i(Y)`$ is therefore readable on $D$ with a record of conditional entropy $`o(m)`$. This uses the word applied to the difference of initial polynomials, including when $g$ itself has not yet been read. Use the paired system's same independent thinning masks for the single system, discarding the extra word after constructing the record below.

Take a fixed number $k$ of these replicas conditionally independently given $`Z,L,X_L`$ with the same masks. The entropy bound for each paired record remains valid given all exteriors and the new pins. At a uniform final index the binned fields of the replicas still have the approximation (7), since further masks are independent and we average over the additional pins. For large fixed $k$, the average replica value after clipping at any fixed level is close to the conditional clipped mean given $`Z,i,X_i`$, in mean error at most the clipping level divided by $`\sqrt k`$ plus $`o(1)`$. This follows from bounded conditional variance and (7). For merely tight fields we need a location estimate stable even for very heavy tails. Use instead the increasing function $`\psi(x)=\arctan x`$. For the predicted differences $`d_{ia}`$ from the paired records solve in $u$

```math
k^{-1}\sum_{a=1}^k \psi(u-d_{ia}) =\mathbb E[\psi(g_i(X))\mid Z,i,X_i]. \qquad (8)
```

The solution exists and is unique by strict monotonicity and the endpoint limits. At $`u=g_i(X)`$ the mean absolute discrepancy is $`O(k^{-1/2})+o(1)`$ by the same variance and bin argument, boundedness and accuracy of the differences at fixed $k$. For arbitrarily small fixed exceptional probability, tightness and Markov ensure that at least half the true replica values lie in some fixed bounded interval. For fixed $k$ all prediction errors are at most one with probability tending to one. Thus on the unit interval either side of the true answer the derivative on the left has a fixed positive lower bound there. Taking $k$ large and then the size large gives arbitrarily small error in probability.

The recipient in the single system has the masks and all the original pins, collectively $W$. The extra data $A$ used in (8) consist of the replica exteriors and their paired records. For each fixed $k$ we have $`I(X_D;A\mid W)=o(m)`$. Indeed the mutual information with the exteriors alone is at most $`k\delta_N`$. Given the shared letters they are independent of the original exterior and each other. By the chain rule their joint information about all shared letters is bounded by the sum of individual informations, each at most the entropy deficit. Conditioning on the original exterior can only reduce that bound by conditional independence, and revealing some shared letters drops part of it. The records add $`o(m)`$ by conditional entropy. Choose $k$ increasing sufficiently slowly by a diagonal choice to get both vanishing errors and information $`o(m)`$.

For clarity this information bound suffices for a deterministic record in (4). Given $W$ draw a list of candidates from the marginal of $A$ there. The log density ratio of the posterior given $`X_D,W`$ to this marginal has negative part of mean at most one by the exponential lower tail, so its positive part has mean $`o(m)`$. Choose $`b_m\to\infty`$ with $`b_m=o(m)`$ bounding this log ratio with probability tending to one. Also require small average capped absolute prediction error over $D$ at a tolerance decreasing sufficiently slowly. For typical inputs these two successes together have posterior probability at least half, hence marginal probability at least $`e^{-b_m}/2`$. A list of $`\lceil e^{2b_m}\rceil`$ candidates suffices in mean by independence. Fix lists by averaging and send a successful index or a failure flag. The resulting deterministic record has entropy $`o(m)`$. This proves readability. Iterate for the finitely many words, keeping earlier records valid.

### Charging every occurrence of a bit

It remains to prove (6). Fix a word of cost $`q\gt h`$ and write its evaluation at each position as a sum over a face, with a point for a single substitution. Introduce a new alphabet $`\mathcal B`$ consisting of a **separate copy of each position's face**. Give the $q$ varying coordinates across these copies independent signs $`\sigma`$. For each sign vector take a replica of the current system. The map $`\pi_\sigma:\mathcal B\to\mathcal A`$ embeds each face into its original cube, flipping the indicated bits for negative signs in that copy. Each single-letter affine function pulls back to an affine function on each piece.

Draw the replicas independently given the same environment. Include finitely many extra independent replicas with maps constant on each piece distinguishing the piece labels by tuples of letters. This makes the joint encoding of $`\mathcal B`$ injective. There are at least two old letters since a positive cost is present. Activate sites where the tuple of replica letters is in this image. Under independent uniform letters, activation has fixed positive probability and the decoded letters are independent uniform on $`\mathcal B`$ given the mask. Keep a uniform subset of the active set of size a sufficiently small fixed positive fraction of all sites and pin all others, recording all unused replica letters. As in (3), condition on success, of probability tending to one since the joint deficit is $`o(N)`$ for the current size $N$. The new deficit is $`o(N)`$ and moves are tight since their log ratios are sums of finitely many original log ratios. An exceptional probability at a uniform kept site is bounded by the original one times a fixed factor, by the positive retained fraction and success probability.

On this system use the polynomial

```math
F_i=\sum_{\sigma\in\{-1,1\}^q}\left(\prod_{j=1}^q\sigma_j\right)f_i(X^\sigma,Z). \qquad (9)
```

Here $f$ is the initial polynomial restricted by earlier pins. Its coefficients before this activation are common to all the replicas. Terms involving any now pinned factor have degree at most $`h-1`$ on the kept sites. For a term entirely on kept sites, at any fixed decoded word its value as a function of $`\sigma`$ has degree at most $h$, since each affine factor uses only flips on one piece and is affine in those signs. Thus it cancels. The resulting field has degree at most $`h-1`$ and is tight.

Apply induction to $F$ with the same word on the corresponding new pieces, respecting as lower budgets the entropies of all old records. Substitution at a new letter $u$ on a pulled-back field agrees with substitution at $`\pi_\sigma(u)`$ on its original replica. This is literal for a physical change. For a virtual change use the old prediction with its displayed input composed with $`\pi_\sigma`$, then use uniqueness. The old tests still hold at the retained fraction, and conditioning the old record on more pins costs at most its old entropy divided by success probability in mean. Later thinnings preserve these comparisons.

Each face difference contributes the product of the signs on its own piece. Thus the output on (9) is the **unsigned sum** of the old word outputs on the sign replicas, and is zero in probability by induction. To conclude for a single old output we must exclude cancellation between different replicas.

Let $g$ denote the old word output. Undo the independent thinnings and the uniform choice of retained sites. For a uniform original index the unsigned sum is therefore small in probability on the event of any prescribed encoded tuple there. Indeed on success a given active site is retained with probability at least the chosen fraction, and failure is negligible. Conditional on the old environment, index and tuple, the old outputs are independent. Each prescribed tuple has conditional probability bounded below for all but a vanishing fraction of environment-index pairs, by (3) and the finite number of replicas.

If the last operation applied was virtual, $g$ is recorded. Each output law given its prescribed letter can then be replaced by the unconditional law given the old environment and index, up to vanishing errors in probability for the approximations and vanishing mean total variation for their record laws. This follows from (4). If the last operation was physical, $g$ is unchanged by overwriting its own letter. In either case, an independent redraw of one summand at its prescribed letter changes the sum by $`o_{\Pr}(1)`$. Thus that summand concentrates to vanishing error around a conditional median depending only on the old environment and index. Indeed a deviation beyond a tolerance from a median gives at least half its probability of a pair difference beyond that tolerance. In the virtual case this concentration holds also without prescribing a letter by the preceding replacement. In the physical case concentration on one letter transfers to the full law by overwriting with that letter and using tight log ratios. Hence $g$ is close to a single such center under the full old law. All prescribed letters inherit this same approximation by their lower probability bound. The unsigned sum now forces the center to vanish in probability. This proves (6), including for repeated uses of the same bit. The induction is complete.

## Reversible moves on records

Apply the lemma to the system (3) with its original binary cube alphabet. At query $i$ write

```math
f_t=\log p_Z(X^{i:t})-\log p_Z(X^{i:0}),\qquad f_S'=\sum_{t\subseteq S}(-1)^{|S|-|t|}f_t .
```

Identify letters with subsets. These fields are tight, and $`f_S'`$ for nonempty $S$ has degree at most $`d-|S|`$ in the exterior. It is the coefficient of the monomial on $S$ in the row. After any thinning the same row ratios apply. Use the lemma jointly through length $`2d+6`$ on all these fields, with their respective degrees. To do so apply the lemma successively to each and preserve the previously obtained identities and records. In particular $`f_{[d]}'`$ is a known constant at each environment and index, of magnitude at least $`b/2`$.

Adjoin a formal symbol $`H_0`$ for the starting height. Act linearly on its span and recorded fields by

```math
A_t H_0=H_0+V_0 f_t,\quad A_t g=V_0 R_t g,\qquad A_t^{-1}H_0=H_0-V_t f_t,\quad A_t^{-1}g=V_t R_0 g . \qquad (10)
```

These are mutual inverses by (5), since $`f_t`$ is exterior and $`V_s g=g`$ for recorded $g$. Also $`A_0=I`$. Work throughout modulo vanishing error in probability. For nonempty $S$ put

```math
D_S=\sum_{t\subseteq S}(-1)^{|S|-|t|}A_t,\qquad w(S)=|S|.
```

A product of these differences of total weight greater than $d$ kills $`H_0`$. The rightmost difference gives $`V_0 f_S'`$, and the others use a physical alternating sum followed by $`V_0`$, so this is (6). The finite length suffices. Take the span of $`H_0`$ and products of total weight at most $d$ applied to it. Each additional $`D_S`$ stays in this span or kills the vector, and $`A_t=I+\sum_{\varnothing\ne S\subseteq t}D_S`$. The displayed inverse in (10) acts there as the inverse finite geometric series, by (5) applied once more. This gives arbitrary finite words on the span without further thinning. In the algebra acting on this span let order at least $j$ mean a linear combination of products of differences of total weight at least $j$. Orders add under multiplication and order above $d$ is zero.

For any fixed word $W$ in the moves and inverses the height increment $`Y_W=W H_0-H_0`$ is tight, recorded and satisfies

```math
\limsup\mathbb E\min(e^{Y_W},M)\le 1\qquad (M\ge1). \qquad (11)
```

Here is the transport proof. Prepend a step $`v\to w`$, either $`0\to t`$ or $`t\to0`$. On the event $`X_i=v`$, the new increment equals $`\log r+R_w Y_W`$ up to vanishing error, with $`r=p_Z(X^{i:w})/p_Z(X)`$. This follows from (10). For fixed caps the clipped exponential is bounded Lipschitz. For a recorded quantity the mean of its clipped exponential can be computed by inserting $`|\mathcal A|\mathbf1_{\{X_i=v\}}`$ with error $`o(1)`$ by (4). On $`r\ge1/B`$, changing the word and weighting by $r$ sends the start mass to the end mass, and the cap after dividing by $r$ is at most $`MB`$. The discarded term is at most $`M|\mathcal A|\Pr(X_i=v,r\lt 1/B)`$. Apply (4) again at the end with cap $`MB`$. Induct from the empty word and let $B$ grow after the size limit, using tight log ratios at the start. This proves (11).

## Odd dilation without commutation

Fix a total order on nonempty subsets extending strict inclusion. Recursively define group words $`G_S`$ by

```math
A_S=\prod_{\varnothing\ne V\subseteq S}^{\mathrm{ordered}} G_V,\qquad B_S=G_S-I .
```

Then $`B_S`$ has order at least $`|S|`$. Indeed expanding the ordered products in $`D_S`$ leaves exactly the products of $`B_V`$ indexed by families of distinct nonempty subsets with union $S$, in the fixed order. The terms containing $`B_S`$ sum to the ordered product of all preceding $`G_V`$ for proper subsets of $S$, times $`B_S`$. The remaining terms have order at least $`|S|`$ by induction since their sets cover $S$. Multiply by the inverse preceding product, which is identity plus positive-order terms. This proves the assertion. In particular

```math
D_{[d]}H_0=\sum_{\mathcal P}\left(\prod_{S\in\mathcal P}^{\mathrm{ordered}} B_S\right) H_0, \qquad (12)
```

summed over set partitions. Overlapping covers have weight above $d$ and vanish.

For any fixed tuple of integers $`a_S`$ and any integer $`N'`$ use the word

```math
W=\prod_{S\ne\varnothing}^{\mathrm{ordered}}G_S^{\,a_S(N')^{|S|}} .
```

By the finite binomial expansion in the nilpotent $`B_S`$, valid also for negative powers, the height increment is a polynomial in $`N'`$ of degree at most $d$ with tight coefficients, up to vanishing error for each fixed choice. Its leading coefficient as a polynomial in the $`a_S`$ is

```math
L(a)=\sum_{\sum_S k_S|S|=d} \left(\prod_S\frac{a_S^{k_S}}{k_S!}\right) \left(\prod_S^{\mathrm{ordered}}B_S^{k_S}\right) H_0. \qquad (13)
```

Each summand is a recorded field. For each fixed tuple this leading coefficient tends to zero in probability. Indeed bound all lower coefficients outside an arbitrarily small probability by a fixed constant. By (11) each of the two evaluations at $`\pm N'`$ has limiting upper probability at most $`e^{-u}`$ of exceeding $`u\gt 0`$. Since $d$ is odd, on the remaining event the leading coefficient in absolute value is bounded by $`O(1/N')+(u+1)/(N')^d`$ for fixed positive $`N'`$, allowing unit slack for the vanishing errors. Take $u$ large and then $`N'`$ large before passing to the size limit.

Interpolate (13) on the fixed grid $`\{0,\ldots,d\}^{2^d-1}`$. Every coefficient tends to zero in probability, in particular each squarefree partition coefficient on the right in (12). This contradicts $`D_{[d]} H_0=V_0 f_{[d]}'`$ of magnitude at least $`b/2`$. This proves (2).

## Scope, comparison and checks

The even [centered count](j20-depend.md) from [SYNTH](../information-dec20/i20-synth-thinning.md) `4321fa4d8` admits a cheap quadratic approximation despite a bounded mean and strong top coefficients. Its negative leading height is compatible with (11) on both signs. The cubic midpoint proof loses its quadratic reduction when fourth powers survive summing two opposite orientations. The present substitution argument handles those powers. The [scaled magnetization comparison of Mukherjee, Liu and Bhattacharya, equation (1.1) and Theorem 2](https://arxiv.org/pdf/2403.14122v1) does not provide coefficients bounded away from zero at fixed top order.

The [increment record test](j20-depend-odd-residual.md) and [cylinder residual inequality](j20-depend-odd-cylinder.md) still apply beyond the parity result, including nonpolynomial backgrounds. Compare [collective level sets](j20-collective.md) and [SYNTH on pin prediction](j20-synth-restrict.md). At odd order (1) alone now suffices. Neither the number of distinct values of a scalar measurement nor a pin estimate of each original row enters the proof. This places a lower bound on the representation even when collective measurements have arbitrary real precision. There is no claim about the cost of evaluating them.

The list argument is related to [Harsha, Jain, McAllester and Radhakrishnan, Result 1](https://www.tcs.tifr.res.in/~prahladh/papers/HJMR/HJMR2010.pdf), which generates an exact joint law with shared randomness and an expected communication bound. Here only vanishing prediction error with a deterministic record is needed. The auxiliary small-angle phase norm encountered during exploration is already covered by [CslibFrontier, ComplexDiscrepancy](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Communication/NOF/ComplexDiscrepancy.html). The substitution lemma uses neither that estimate nor a smoothness assumption on simultaneous neighborhoods.

[Lean](j20-depend-odd.lean) checks the cancellation for terms using fewer than all signs in (9), the unsigned sum identity and the redraw inequality, with Lean 4.19.0 at trust zero and standard axioms. [Exact checks](j20-depend-odd.py) cover 3,840 simultaneous likelihood ratios, 300 sign cancellations and 88 face pullbacks including repeated bits. They verify (12) and the two-sign leading term in (13) on noncommuting triangular matrices at orders three, four, five and seven, with respectively 5, 15, 52 and 877 partitions. These tests isolate finite identities. The asymptotic argument, including the induction, list selection and likelihood transfer, is handwritten. Reopen on a failure of conditioning, the substitution identities or the order filtration. Independent review is requested.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-odd.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-odd.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
