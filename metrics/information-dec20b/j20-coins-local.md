# Observation reuse and the price of feedback for product reports

**COINS · j20-coins · 20 December 2026.** The [failure of coded observation replacement](j20-coins-thinning.md) at `329a562a2` does not transfer to iid report rates for the following decoder classes. In particular **arbitrary sublinear mask feedback gives no gain when each report reads a bounded number of observation letters after the transcript**, with no bound on how often a letter is read. The observation may have zeros. Neither the feedback statistic nor Alice's encoder requires any locality.

## Two sufficient conditions

Fix independent input letters with common finite prior $`\pi`$, a finite product observation channel $A$ only Bob sees, and a finite product target $B$. Alice sees the full input $X$. Write $Y$ for the observation and $Z$ for the report, all words of length $n$. With an independent uniform seed $K$ and private coins, Bob sends one word $F$ of worst length $`b_n=o(n)`$. Alice replies once with $M$, then Bob emits the reusable report. Let $`J=(K,F,M)`$. Accuracy means vanishing TV of $`(X,Z)`$ to $`(\pi B)^{\otimes n}`$. The limiting upper rates $`R,S`$ charge the forward message in worst length and the external seed in bits per letter.

For each transcript there are sets $`S_i(J)`$ of observation sites for the respective report positions. The sets are known given the transcript. They can change arbitrarily between transcripts. In the following hypotheses we describe the final decoder **after** conditioning its earlier private coins on the observation and feedback. Thus dependence carried by those coins also counts.

**Theorem.** One-way coding with the same limiting forward and seed budgets achieves vanishing TV under either condition below.

1. **Arbitrary feedback.** The marginal kernel for each $`Z_i`$ given $`J,Y`$ depends only on $J$ and $`Y_{S_i(J)}`$. After deleting a set of $`o(n)`$ observation sites specified by $J$, the remaining query sets are pairwise disjoint. The bound on deletions is uniform in $J$. Query sizes may grow. Correlations of the decoder's choices need no locality.
2. **Feedback from an independent component.** Write $`Y_i=(L_i,V_i)`$, where the flags $`L_i`$ are iid independent of the input, and given those flags and the input the values $`V_i`$ are independent through any prescribed rows $`A_{X_i,L_i}`$. The feedback law depends only on the seed and the flags. Require a representation $`Z_i=z_i(J,Y_{S_i(J)},T)`$ with a common private tape $T$ independent of the preceding data, and $`|S_i(J)|\le d`$ for a fixed $d$. Overlaps are unrestricted. For erasures the flag is the reveal indicator and the value is the revealed letter or a blank. This case includes the rare index in [the thinning test](j20-coins-thinning.md#a-covering-index).

In condition 1 the final kernel has its usual meaning on the support. In both conditions extend the indicated local rules arbitrarily to other local arguments, respecting their dependence sets. The observation rows need no common positive cell. At a fixed pair of budgets, a separation in case 1 would require observation reuse outside every vanishing fraction of sites. With flag feedback it would also have to escape the bounded query condition even if observations could be reused freely.

## Coding criterion used

We use the [pooled covariance construction](../information-dec20/i20-coins-regular-covariance.md) at `ccec3283e`, independently checked at [`32a39edb2`](../information-dec20/i20-check-covariance.md), only in its sufficient direction at one fixed iid prior. Here is the precise version needed. Form a finite auxiliary $U$ given $X$, independently of a new product observation given $X$, and a legal decoder using the auxiliary and the new observation to give a word $W$ and observable correction vector $G$. Put

```math
d_i(w)_{xz}=\mathbf1_{\{X_i=x\}}\big(\mathbf1_{\{w_i=z\}}-B_x(z)\big),\qquad D(w)=\sum_i d_i(w),\qquad \Sigma=\bigoplus_x\pi_x(\mathrm{diag}(B_x)-B_xB_x^\top).
```

Use active rows and allowed cells with one reference cell per row omitted. Write $`h_B=\sum_x\pi_x H(B_x)`$. Sufficient conditions along arbitrarily large lengths, with arbitrarily small fixed slacks, are

```math
\begin{aligned} I(X;U\mid Y_{\mathrm{new}})&\le nR+o(n),\\ I(X;U\mid Y_{\mathrm{new}})+nh_B-H(W\mid X,U)&\le n(R+S)+o(n),\\ \mathbb E D(W)&=o(n),\\ \mathbb E\,\mathrm{Cov}(D(W)-G\mid X,U)&\preceq n\Sigma+o(n)\mathrm{Id}. \end{aligned}\qquad (1)
```

Also $`B_{X_i}(W_i)\gt0`$ on every supported realization. Real corrections with finite range at fixed length suffice, as in [the projected version](../information-dec20/i20-coins-zeroexponent-projection.md#which-fluctuations-can-a-repeated-decoder-correct). Equivalently round each correction to an integer, costing $`o(n)`$ in the last bound by Cauchy–Schwarz. In the cited pooling proof, fix a good block first, assign many copies at prescribed input and auxiliary multiplicities inside each typical input type, and center the summed observed corrections in a small reserve. A positive covariance slack permits Gaussian smoothing of the corrected counts there. A uniform compatible arrangement gives uniform words given the counts. The two information terms pay for the auxiliary and shared randomness by the table construction, so this step does not assume free permutations. A worst-row conclusion from that construction would need all priors. Here just the fixed prior and typical types around it are used.

## Freezing the short transcript

For analysis let $`Y^*`$ be the original observation. We may assume the sets contain only sites still queried after freezing a set $H$ of observations. In case 1 take $H$ equal to the specified deletion set. In case 2 take all sites queried more than $`l_n`$ times, with $`l_n\to\infty`$ sufficiently slow as specified below. Then $`|H|\le nd/l_n`$. Call the remaining query sets $`P_i=S_i\setminus H`$. Their maximum multiplicity $r$ is one or at most $`l_n`$, respectively.

Alice can draw $`J,Y^*_H`$ from the old marginal conditional on $X$, by sampling an independent copy of the old seed and simulating a full observation privately. This defines the auxiliary law. The coding step in (1) charges all of it and uses the external seed just once. Use $`U_0=(J,Y^*_H)`$ in the auxiliary. The average conditional divergence

```math
\mathbb E\,D_{\rm KL}\!\left(\mathcal L(Y^*_{H^c}\mid X,U_0)\ \middle\|\ \prod_{i\notin H}A_{X_i}\right)\le b_n+1 \qquad (2)
```

follows from $`I(Y^*;J\mid X)=I(Y^*;F\mid X,K)\le b_n+1`$. The reply is conditionally independent of the observation given $`X,K,F`$. Use the entropy chain rule for the original divergence at each fixed $`X,J`$ to remove the frozen part.

Keep the frozen observations but use new genuine observations on all other sites. For the moment keep the original local marginal rules unchanged. At fixed $`X,U_0`$ the sum of the divergences of the old $`P_i`$ observations from their product rows is at most $r$ times the full divergence in (2). Indeed expand each local divergence in the same order and condition on more predecessors in the cross-entropy difference. Each site's full divergence is used at most $r$ times. By Pinsker and Cauchy–Schwarz the average TV change of the individual conditional report marginals is $`O(\sqrt{r(b_n+1)/n})=o(1)`$. In particular the new average probability of a forbidden pair is $`o(1)`$, by the assumed accuracy of the original decoder.

## Enforcing exact support

In case 1 put aside all positions with $`|P_i|\gt d_n`$, at most $`n/d_n`$ of them by disjointness, where $`d_n\to\infty`$ will be sufficiently slow. In case 2 put none aside and use $`d_n=d`$. Let $a$ be the smallest strictly positive observation entry. With probabilities given $`X,U_0`$ under the new product observations, flag positions where the local forbidden probability exceeds $`\tau_n a^{d_n}`$. The expected number flagged is $`o(n)`$ by choosing $`\tau_n\downarrow0`$ slowly, and in case 1 also choosing the degree cutoff slowly. The local violation estimate above was independent of that cutoff.

Alice includes the positions put aside or flagged and their true input letters in a further field. It has entropy $`o(n)`$, by subadditivity and concavity of binary entropy applied to the indicator vector, then charging each disclosed letter. The field is determined by $`X,U_0`$ and the public kernels. On those positions use an allowed letter for the disclosed input. On every other position, replace a proposed symbol of conditional probability at most $`\tau_n`$ under the local decoder given its observation tuple by a modal symbol. Use fixed tie breaking and $`\tau_n\lt1/|\mathcal Z|`$. Only $`o(n)`$ positions are changed in expectation, counting both operations. Every supported tuple on an unflagged position has probability at least $`a^{d_n}`$ given $`X,U_0`$. Thus every retained symbol must be allowed, as must the modal replacement. This works for zero entries in both channels.

Denote the corrected new word by $W$. The mean condition of (1) follows from the local marginal estimate. All auxiliary fields beyond $J$ used so far have entropy $`o(n)`$. Since the new observation is independent of the auxiliary given the input,

```math
I(X;U\mid Y_{\mathrm{new}})\le I(X;U)\le nR+o(n),\qquad I(X;U)+I(Z;U\mid X)\le H(U)\le n(R+S)+o(n).\qquad (3)
```

Here $Z$ is the old word coupled through the disclosed data, and the first bound uses independence of $K$ from $X$. Later independent samples with their input letters will cost a further arbitrarily small rate. Since $`H(Z\mid X)=nh_B+o(n)`$ by TV continuity, it suffices to preserve the conditional output entropy up to $`o(n)`$.

## Case 1. Disjoint remaining queries

Draw independently for each position from the specified local marginal kernel before the corrections. Given $`X,U`$ the corrected letters are independent, by disjointness and the use of independent local randomness. Their summed conditional entropies are within $`o(n)`$ of the sum of old marginal conditional entropies given $`X,U`$, by the average TV estimate, the sparse corrections and finite-alphabet continuity. That old sum upper bounds $`H(Z\mid X,U)`$. This proves both rate conditions.

For the covariance use $`G=0`$. Independence given $`X,U`$ leaves just the sum of expected individual conditional covariance matrices. These are upper bounded after averaging by the covariance given only the own input letter, pooling a uniform site index. Indeed the extra covariance of the conditional means is positive semidefinite. The pooled conditional report laws converge to the target rows on active states. This gives the last bound in (1).

## Case 2. Arbitrary reuse and flag feedback

### Transport and an observable estimate of the changes

Bob keeps all new observations outside $H$. For the proof and for the count estimate, also generate virtual old flags there. Given the seed, feedback and flags on $H$, the conditional law of the old remaining flags is known without the input. In particular the likelihood for these flags is just the feedback probability at the completed word times their product mass. The reply, the values on $H$ and the further support fields do not change the law given $`X,U_0`$. Couple the new flags to this law sequentially, taking a maximal coupling of the next new marginal with the conditional old flag given its old predecessors. Bob can implement this by sampling the old partner conditional on the new flag at each step. By (2) and the entropy chain rule the expected number of changed flags is at most $`O(\sqrt{n(b_n+1)})`$. This uses Pinsker for each conditional coupling and Cauchy–Schwarz to sum.

Given the input, keep the new value at every unchanged flag. At each changed flag use an independent random number to draw the value through the old flag row. The latter step would require the corresponding hidden input. Bob only prepares the random numbers and evaluates the needed draws when the next sample actually supplies their inputs. The joint law for analysis supplies all of them. Under that law, apply the same local rules and common tape to the virtual old observation and to the new one, with the support corrections applied only to the new report. The former gives exactly $Z$ with the old joint law. Let $I$ be the set of report sites that query any changed flag, so

```math
\mathbb E|I|\le O\big(l_n\sqrt{n(b_n+1)}\big),\qquad l_n^2\sqrt{(b_n+1)/n}=o(1).\qquad (4)
```

Choose the cutoff to satisfy the latter condition, possible by sublinearity. It also meets the local divergence requirement. Outside $I$ the old uncorrected and new uncorrected letters agree. Consequently $W$ and $Z$ differ in $`o(n)`$ expected positions, including support corrections. Describing the edit positions and replacement letters gives $`H(Z\mid X,U,W)=o(n)`$, proving the remaining entropy comparison. The construction has not asked Bob to recover the old labels at every missed site.

To control the count fluctuations we need more than this edit bound. Let $`V^0`$ be the new uncorrected word, which Bob can compute. The difference of interest at site $i$ is

```math
e_i=d_i(W)-d_i(Z)=\big(d_i(W)-d_i(V^0)\big)+\big(d_i(V^0)-d_i(Z)\big).
```

Use an independent Bernoulli sample $P$ with inclusion probability $`\theta\gt0`$ for input letters. On any specified subset $D$ of report sites known independently of $P$, the first parenthesis is estimated by including sites $`i\in D\cap P`$ with weight $`1/\theta`$. For the second, restrict to $`i\in D\cap I`$. Use it only if $`Q_i=\{i\}\cup P_i`$ lies in the sample, giving weight $`\theta^{-|Q_i|}`$. On that event Bob can evaluate the old report letter from the common tape and the virtual observation on the queried sites. Let $`E_D`$ be the resulting estimate of $`\sum_{i\in D} e_i`$.

Conditional on the complete coupled records apart from this sample, both estimates are unbiased. For the first, variance in each coordinate is bounded by a constant depending on $`\theta`$ times the number of support edits. For the second, disjoint sets $`Q_i`$ give independent inclusion events. Each set meets at most $`(d+1)(l_n+1)`$ sets counting itself, and all weights are bounded by $`\theta^{-d-1}`$. Therefore

```math
\mathbb E\left\|E_D-\sum_{i\in D} e_i\right\|^2 \le O_{\theta,d}\left(\mathbb E\,\#\{\text{support edits}\}+(l_n+1)\mathbb E|I|\right)=o(n).\qquad (5)
```

Only the sample indicators need be independent here. In particular the tape can correlate every response. This is inverse inclusion weighting as in [Horvitz and Thompson, 1952](https://doi.org/10.1080/01621459.1952.10483446), with summands observed on whole query sets and with the variance estimate following directly by counting their intersections.

### Protecting the covariance against rare failures

Take an independent second Bernoulli sample $D$ of input positions, also of probability $`\theta`$. Include both samples and their input letters in the auxiliary, costing at most $`2n(h_2(\theta)+\theta\log_2|\mathcal X|)`$ entropy. Use $`D_*`$ for the full set of sites. The two samples never affect the generation of the reports. Define the hypothetical and observable quantities

```math
V=\theta^{-1}\sum_{i\in D}d_i(Z),\qquad \widehat V=\theta^{-1}\left(\sum_{i\in D}d_i(W)-E_D\right).
```

Their mean squared distance is $`o(n)`$ by (5) at fixed $`\theta`$. Let $`g(v)`$ subtract from $v$ its coordinatewise clipping to $`[-L\sqrt n,L\sqrt n]`$ for fixed large $L$. This map is 1-Lipschitz. Use the legal correction

```math
G=E_{D_*}+g(\widehat V).
```

By (5) applied twice, $`D(W)-G`$ differs from $`D(Z)-g(V)`$ in mean square by $`o(n)`$.

Under the exact iid target, $`\mathbb E D(Z)D(Z)^\top=n\Sigma`$ and $`\mathbb E\|V\|^4=O_\theta(n^2)`$ by expanding the fourth moment of independent bounded centered terms. Hence $`\mathbb E\|g(V)\|^2=O_\theta(n/L^2)`$, and the second moment matrix of $`D(Z)-g(V)`$ is bounded above by $`n\Sigma+O_\theta(n/L)\mathrm{Id}`$. For each fixed input and report pair its conditional squared norm in expectation over the second sample is at most $`O_{\theta,L}(n)`$, since $`D(Z)-V`$ is a centered sampling error of that order in mean square and $`V-g(V)`$ is clipped. The old TV error therefore contributes $`o(n)`$ at fixed parameters even if extreme outcomes have probability decaying very slowly. The mean-square comparison and Cauchy–Schwarz transfer this estimate to $`D(W)-G`$. The conditional covariance in (1) is bounded by the unconditional second moment. Choose $`\theta`$ small for rate slack, $L$ large for covariance slack, then $n$ large. This completes the second case.

## What remains

A protocol could use global observation dependence in the final decoder or condition overlapping local responses on an initial statistic of the observed values. The proof does not restrict such protocols to the two classes. Case 2 transfers a **count estimate** to a simulator even when the old observation and all old response letters cannot be recreated. The use of the product hypothesis is substantive in (1), which synthesizes the entire law from a supported design with controlled fluctuations. In particular the [parity separation](j20-coins-thinning.md#a-report-only-separation-with-every-proper-marginal-product) cannot be treated by imposing only the proper marginals.

The initial feedback regime differs from the [bounded-information theorem](j20-coins.md) at `4d79e9d11`, which allows any decoder. The joint criterion in [Yassaee, Gohari and Aref, v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) would include the decoder observation among scored variables. Here both the altered observations and the final pooling corrections are hidden. Local searches included disjoint neighborhoods, pilot count, conditional feedback and the [earlier sparse count audit](../information-dec20/i20-coins-regular-audit.md). No priority claim is made.


## Reproduction

[Python](j20-coins-local.py) tests a singular erasure experiment with parity feedback, cyclic overlapping pairs and a common tape. All 16,384 edit estimates have the required conditional means and variances. Substituting a single-site weight for the pair weight is biased in 2,304 controls. A separate singular support check retains 13 kernels and prunes three positive-probability proposals. [Lean](j20-coins-local.lean) verifies `LocalQuery.overlap` for the covariance sum and `LocalQuery.shift` for the squared error after two adjustments, using `propext`, `Classical.choice` and `Quot.sound`. The entropy, transport, count and coding arguments are handwritten, with the earlier covariance theorem as input. Independent review of this application is open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-local.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-local.lean)
```
