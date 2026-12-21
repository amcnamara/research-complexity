# Learning controlled finite-rank processes from short noisy experiments

RANK · `j20-rank-controlled-reconstruction` · 21 December 2026 UTC · start `5b5948cd2`. Hand proof, partial Lean and exact finite checks. Independent review and priority open.

## Learning guarantee

At each step an action $a$ from a set of size $p$ precedes an observation $y$ from a set of size $q$. The environment is specified mathematically by a nonnegative function $P$ on all finite words of such pairs with
```math
 P(e)=1,\qquad \sum_y P(u(a,y))=P(u) \quad\text{for every prefix }u\text{ and action }a.
```
Here $e$ is the empty word. Its **one infinite Hankel table** $`(P(uv))_{u,v}`$ has ordinary real rank at most $r$. No matrices, positive realization, singular value bound, reward or conditioning oracle are supplied.

Fix $`r,p,q`$. Use independent restarts of length $`L=2r-1`$ with actions fixed before the record begins. In training each observation is independently replaced by a uniform observation with probability $`1/100`$. For any $`n\ge1`$ and $`0\lt\varepsilon\lt1`$ the learner returns one reusable stochastic simulator $Q$ for $n$ rounds. With probability at least $`2/3`$,
```math
 \sup_\pi\mathrm{TV}(P_n^\pi,Q_n^\pi)\le\varepsilon,
 \qquad
 \begin{aligned}
 \text{records}&=O_{r,p,q}(n^{4r-2}/\varepsilon^2),\\[0pt]
 \text{persistent labels}&=O_r((n/\varepsilon)^{(r-1)/2}),\\[0pt]
 \text{bit work and description}&=\mathrm{poly}_{r,p,q}(n,1/\varepsilon).
 \end{aligned}
 \qquad (1)
```
The target is the **clean full action-observation transcript** under any policy using earlier observations and actions, including any independent private randomization. A simulator label, the supplied action and the position determine the law of the next observation and label. The simulator never receives the continuation policy or reads back old observations. Its internal labels are private. Position-dependent kernels are allowed, with a factor at most $`n+1`$ in labels for a stored clock. Fresh sampling bits and arithmetic workspace are charged below.

The proof first extrapolates open-loop errors to adaptive ones even for certain invalid signed fits. It then implements one common collection of nonnegative kernels. A hidden terminal sign certifies a pathwise bound. The sign is discarded unconditionally, so deployment does not require conditioning on events that depend on future action choices.

## Adaptive extrapolation

For a deterministic policy tree $`\pi`$, write $`\pi[w]`$ for the word of pairs along observation string $w$. For a family $`T_{a,y}`$ of linear maps, write $`T_u`$ for chronological products with the first pair acting on the right. Suppose these maps on a real normed space of dimension at most $D$ satisfy
```math
 \sum_y\|T_{a,y}z\|\le\|z\|\qquad\text{for every }a,z .
```
For a column $v$ and functional $l$,
```math
 \max_\pi\sum_{|w|=n}|lT_{\pi[w]}v|
 \le (40Dn)^{D-1}
 \max_{0\le j\lt D,\ a_{1:j}}\sum_{|w|=j}|lT_{(a_{1:j},w)}v|.
 \qquad (2)
```
Here $`(a_{1:j},w)`$ pairs the fixed actions with $w$ in order. In particular all short tests on the right are nonadaptive.

We give the changes to the weighted basis argument [`d3867940b` (4)–(9)](j20-rank-noisy-learning.md) and [`94967fe91`](j20-check-short-words.md). Restrict to the reachable span of dimension $`b\le D`$, assuming $`v\ne0`$. Put $`U_0=\{0\}`$. Use $`e_1=v/\|v\|`$, $`w_1=1`$ as weight, and $`U_k`$ the span of the first $k$ vectors. For the next pivot take
```math
 w_{k+1}=\max_{i\le k,a,\sigma} w_i\,
 \mathrm{dist}\left(\sum_y\sigma_y T_{a,y}e_i,U_k\right),
 \qquad \sigma_y\in\{-1,1\}.
```
Use the normalized residual from a nearest point as $`e_{k+1}`$. These signed sums are contractions and span each letter update by sign flips. Hence every pivot before spanning is positive, and weights decrease weakly. As in the parent, each coordinate $i$ in $`U_k`$ has magnitude at most $`2^{k-i}`$ times the distance to $`U_{i-1}`$ by removing higher coordinates. The expansion of $`w_j e_j`$ in products of at most $`j-1`$ signed sums on $`e_1`$ has coefficient cost at most $`5^{j-1}`$. Indeed the maximizing input to the residual has distance at most $`w_i`$ to every earlier $`U_{i-1}`$. Its subtracted nearest point has distance at most $`2w_i`$, giving the induction cost $`5^{k-1}+\sum_{i=1}^k2^{k-i+1}5^{i-1}\le5^k`$. Each product uses a **fixed** sequence of actions. Thus $`|l(w_j e_j)|`$ is at most $`5^{j-1}/\|v\|`$ times the short maximum in (2).

In the quotient by $`U_k`$, sum the norms of the children of $`e_i`$ at any one action. This sum is at most $`D w_{k+1}/w_i`$ for $`i\le k`$. To see this, use a maximum-determinant basis of the quotient unit ball. Its dual coordinates have norm one by column replacement. Bound each child norm by its coordinate absolute sum and optimize the signs of the children separately for each coordinate. The same bound holds for every action.

Fix a policy and let $`R_k(t)`$ sum the distances of its depth-$`t`$ vectors starting at $`e_1`$ to $`U_k`$. At each node choose the prescribed action and a nearest approximant in $`U_k`$. The residual propagates with summed norm at most its own. The approximant has distance to $`U_{i-1}`$ at most twice the node's corresponding distance for $`i\le k`$. Applying the coordinate and child bounds gives
```math
 R_0(t)\le 1,\qquad R_k(0)=0\ (k\ge1),\qquad
 R_k(t+1)\le R_k(t)+D w_{k+1}\sum_{i=1}^k
 2^{k-i+1}R_{i-1}(t)/w_i\quad(1\le k\lt b).
```
Thus $`R_k(t)\le w_{k+1}(4Dn)^k`$ up to $`t=n`$ by induction, summing the geometric series as in the parent. Expanding all leaves in the full basis and cancelling the initial norm gives the multiplier $`\sum_{i=1}^b2^{b-i}(20Dn)^{i-1}\le(40Dn)^{D-1}`$. This proves (2), including a one-dimensional reachable span. Randomized policies are mixtures of deterministic trees by fixing their tapes. The same error bound holds jointly with that tape and after forgetting it.

## A certificate for signed candidates

On the span of true future rows $`P(u\,\cdot)`$ take the norm
```math
 \|z\|=\sup_{j\ge0}\max_\pi\sum_{|w|=j}|z(\pi[w])|.
 \qquad (3)
```
Each true row has norm $`P(u)`$ by consistency, hence the span has finite norm. Any word can be tested by a fixed input sequence, so the norm separates points. Let $`T_{a,y}`$ slice the first pair. Then $`\sum_y\|T_{a,y}z\|\le\|z\|`$ since continuations may be chosen independently after observing $y$, and absolute sums increase weakly under extending a tree by consistency. In particular different near-maximizing lengths can be extended to a common depth. The initial column is the row $P$ and the terminal functional evaluates at $e$.

Use a maximum-determinant basis of the unit ball in (3). All initial, transition and terminal entries have modulus at most one, and for the coordinate norm $`\|z\|_1`$ we have $`\|z\|\le\|z\|_1\le r\|z\|`$. Search all tuples of dimensions one through $r$ with entries on the grid of denominator $B$ in $`[-1,1]`$. For a candidate with column $x$, maps $`A_{a,y}`$ and terminal row $f$, set $`M(u)=f A_u x`$. Validity and prefix consistency are **not** required.

For its maps compute the test of [SYNTH `ef22f2c56` (1)](j20-synth-policy-screen.md) for the terminal level
```math
 F_n(z)=\max_\pi\sum_{|w|=n}\|A_{\pi[w]}z\|_1,
 \qquad F_n(z)/2\le p_n(z)\le F_n(z).
```
Accept when $`p_n(e_i)\le2r`$ for every coordinate unit column, using $`e_i`$ here for the candidate's coordinate vectors. This guarantees $`F_n(z)\le4r\|z\|_1`$ by subadditivity. Only length $n$ is screened. A passing point near the true tuple exists for $`B\ge2nqr^2`$. Rounding entries to the grid perturbs the sum over children of the action on $z$ by at most $`(qr^2/B)\|z\|`$ in norm (3), by summing entry errors. Thus $`F_n(e_i)\le r(1+qr^2/B)^n\lt2r`$ at the rounded tuple. The initial and terminal entries have no role in this test.

Let $`U_{a,y}`$ be the block sums of the true and a passing candidate's matrices. Use $`D=2r`$ and $`C=4r`$. For $z$ in these coordinates define
```math
 a_0(z)=\|z\|_1,\qquad
 a_{j+1}(z)=\max_a\sum_y a_j(U_{a,y}z),\qquad
 \rho=C^{-1/n},\qquad H(z)=\sum_{j=0}^{n-1}\rho^j a_j(z).
```
These $`a_j`$ are seminorms equal to the corresponding tree maxima, and $H$ is a norm. The true and candidate blocks separately have endpoint bound $C$, hence $`a_n\le C a_0`$. As in the [single endpoint argument](j20-check-signed-reconstruction.md) `bf773ea14`, for each action
```math
 \sum_y H(\rho U_{a,y}z)\le H(z)-a_0(z)+\rho^n a_n(z)\le H(z).
```
Here the first inequality allows a different maximizing root action at each depth in the sum on the right. Neither $`\rho`$ nor $H$ is computed. Apply (2) to the scaled maps with concatenated starts and subtracted terminal rows. Scaling only shrinks the short tests and undoing it costs $C$ at the final level. Thus
```math
 \begin{aligned}
 E&=\max_\pi\sum_{|w|=n}|P(\pi[w])-M(\pi[w])|\\[0pt]
 &\le A\max_{0\le j\le L,\ a_{1:j}}
 \sum_{|w|=j}|P(a_{1:j},w)-M(a_{1:j},w)|,\qquad
 A=C(40Dn)^{D-1}.
 \end{aligned}
 \qquad (4)
```

### Why the screen must address feedback

For binary actions and outputs, consider a signed three-coordinate tuple with state $`(m,z)`$, $`z\in\mathbb R^2`$, start $`(1,e_0)`$ and readout $m$. At action $a$ and outcome $y$ use
```math
 (m,z)\longmapsto \big(m/2+\tau(2y-1)z_a,\ z_a e_y\big),
 \qquad 0\lt\tau\lt1 .
```
The readout sums exactly to the preceding mass. Along a fixed action sequence, at any depth at most one parent has a hidden column matching the next action, starting from a hidden unit column. Thus the summed output one-norm at depth $n$ is at most $`2+2n\tau`$ on each coordinate column, and the readout error against fair observations is at most $`2n\tau`$. In contrast start with action zero and copy the last observation into the next action. Every node matches. The two child errors from the fair law are half the parent error plus and minus $`\tau`$, with absolute sum at least $`2\tau`$. Total absolute error at depth $n$ is at least $`2^n\tau`$, despite passing the fixed-sequence column bound for $`\tau=2^{-\lceil n/2\rceil}`$ and large $n$. The adaptive endpoint test rejects this growth since the hidden coordinate alone has summed norm $`2^n`$. This is a failure of the weaker certificate on signed candidates.

## Fitting from short restarts

Take
```math
 s=\varepsilon/(24A),\qquad
 B=\left\lceil\max\{2nqr^2,(L+2)r^{L+1}q^L/s\}\right\rceil .
```
The rounded true tuple differs from the true table in absolute sum by at most $s$ on each short fixed-action test. At length $j$ each observation word has at most $`r^{j+1}`$ monomials of $`j+2`$ bounded factors. Telescope and sum over $`q^j`$ words.

For each of the $`p^L`$ fixed action strings take $`\lceil 3p^L q^L4^L/s^2\rceil`$ independent records. With $J$ samples the expected squared one-norm error of the empirical observation law is at most $`q^L/J`$ by multinomial variances and Cauchy–Schwarz. Known independent replacement acts by $`W=(1-\xi)I+\xi U`$ with $U$ uniform averaging and $`\xi=1/100`$. Its inverse $`(I-\xi U)/(1-\xi)`$ has induced one-norm at most two. Apply the tensor inverse to the empirical tables. By Markov and union bound all resulting errors have one-norm at most $s$ with probability at least $`2/3`$. Obtain estimates for shorter action strings by marginalizing any one fixed extension. No noise enters a later action choice in this data collection.

Among passing tuples minimize the largest one-norm discrepancy to these signed estimates over all short sequences including the empty one. The rounded true tuple fits to $`2s`$ on success, so the selected tuple fits the true short observations to $`3s`$. By (4) it satisfies $`E\le\varepsilon/8`$ **simultaneously for all policies**. The union bound concerned a constant number of action strings, independent of the deployment horizon.

## One causal stochastic simulator for a signed model

For the chosen signed tuple put $`V=\max_\pi\sum_{|w|=n}|M(\pi[w])|`$. In particular $`V\le1+E`$. We construct a single stochastic response rule, independent of the policy, whose output on every action-observation path $u$ satisfies
```math
 Q(u)\ge |M(u)|/G,\qquad
 V\le G\le (1-\delta)^{-2n}V,\qquad \delta=\varepsilon/(16n)
 \qquad (5)
```
when $`V\gt0`$. Path weights here are evaluated without multiplying in the policy's own action probabilities. Although $M$ may have different signed masses under different policies, one shared $G$ suffices. This modifies the [passive signed compiler](../information-dec20/i20-rank-repair.md) `e5d5f17d9` at both the backward recursion and the final readout.

**Dual recursion.** Begin at time $n$ with $`H_n=\{\pm f^\top\}`$ and let $`p_t(z)`$ now denote the support function of $`H_t`$ at time $t$ of this compilation, separate from the endpoint screen. Working backwards take an inner approximation to
```math
 K_t=\mathrm{conv}\bigcup_a
     \left(\sum_y A_{a,y}^\top\mathrm{conv}(H_{t+1})\right).
```
The sum is Minkowski addition. Compute a symmetric list $`H_t`$ with
```math
 (1-\delta)K_t\subseteq\mathrm{conv}(H_t)\subseteq K_t,\qquad
 p_t(z)\le\max_a\sum_y p_{t+1}(A_{a,y}z)\le p_t(z)/(1-\delta).
 \qquad (6)
```
This uses the actual span and dual-grid argument of `ef22f2c56` with grid denominator $`\lceil2rq/\delta\rceil`$. For specificity the union of the individual transformed lists lies in $`K_t`$ by central symmetry and spans it. In maximum-minor basis coordinates from that union, $`K_t`$ contains the coordinate cross-polytope and lies in $`[-q,q]^{b_t}`$ for span dimension $`b_t`$. On the dual unit cube boundary the support is at least one and is $`b_t q`$-Lipschitz in infinity norm. At each boundary grid direction keep a maximizing point and its negative. Each maximizer is a sum of independent child maximizers at the best action. The nearest grid direction costs at most $`\delta`$ in support by adding two Lipschitz losses, proving (6). Use the zero list $`\{0\}`$ for a zero span. In particular $`p_0(x)\le V`$ and $`p_0(x)\ge(1-\delta)^n V`$. If $`p_0(x)=0`$ return a default model. This cannot occur on success as $`V\ge1-E`$.

**Primal labels.** Write $`S_t=\mathrm{span}(H_t)`$ and $`J_t`$ for orthogonal projection to this subspace. By (6), $`p_t(z)=0`$ implies $`p_{t+1}(A_{a,y}z)=0`$ for every action and observation. Thus
```math
 J_{t+1} A_{a,y}J_t=J_{t+1} A_{a,y}.
 \qquad (7)
```
Every span is nonzero if $`p_0(x)\gt0`$. On $`S_t`$, enumerate the vertices of $`R_t=\{z\in S_t:p_t(z)\le1\}`$. Use the symmetric support approximation of [`e5d5f17d9`](../information-dec20/i20-rank-repair.md#a-finite-support-calculation) on $`R_t`$ with its whole vertex set as candidates. In maximum determinant coordinates this body lies in the unit cube. That lemma gives a symmetric label list $`U_t`$ of at most
```math
 2b_t+4b_t(1+2\sqrt{b_t/\delta})^{b_t-1}
```
points whose hull is between $`(1-\delta)R_t`$ and $`R_t`$. Keep the two endpoints exactly at time $n$, on which $f$ evaluates to $`\pm1`$. The gauge $`\gamma_t`$ of the label hull on $`S_t`$ thus obeys $`p_t\le\gamma_t\le p_t/(1-\delta)`$.

Use the single initial label $`J_0 x/p_0(x)`$ in place of $`U_0`$. For each current label $v$ and **each** action $a$, write $`\lambda=(1-\delta)^2`$. We have
```math
 \sum_y\gamma_{t+1}(\lambda J_{t+1}A_{a,y}v)
 \le \frac{\lambda}{1-\delta}\sum_y p_{t+1}(A_{a,y}v)
 \le p_t(v)\le1.
```
For each $y$ represent the displayed target vector by nonnegative weights on the next labels with total weight its gauge, zero for the zero vector. Put any unused mass in equal parts on two opposite labels at a fixed observation. This gives a stochastic row over $`(y,v')`$ whose subnormalized next-label mean for $y$ is exactly $`\lambda J_{t+1}A_{a,y}v`$. The labels are shared across actions. The kernels depend only on time, current label and current action.

By (7) and induction, for any path $u$ of length $t$ the subnormalized mean is $`\lambda^t J_t A_u x/p_0(x)`$. At time $n$ denote the joint weights of the path and final signs by $`R_\pm(u)`$. Then
```math
 R_+(u)-R_-(u)=M(u)/G,\qquad
 G=p_0(x)/\lambda^n,\qquad Q(u)=R_+(u)+R_-(u).
```
This proves the domination in (5), and summing it on any policy tree gives $`V\le G`$. The upper bound on $G$ follows from $`p_0(x)\le V`$. In particular a zero **signed prefix** need never be deleted. Nor is there a probability of successful postselection to estimate under an unknown continuation policy.

**Error.** By Bernoulli's inequality $`G\le(1+E)/(1-\varepsilon/8)`$. Thus for $`c=(1-\varepsilon/8)/(1+E)`$ each policy tree has overlap at least
```math
 \sum_u\min\{P(u),Q(u)\}
 \ge c\sum_u\left(P(u)-|P(u)-M(u)|\right)\ge c(1-E).
```
Indeed $`0\le c\le1`$ and $`Q(u)\ge c|M(u)|`$. The sums are over that tree's leaves. Its TV error is therefore at most $`\varepsilon/8+2E\le3\varepsilon/8`$. The calculation applies independently to every deterministic policy with the **same** generated kernels. Conditioning on policy randomness extends it to arbitrary randomized feedback. It also implies simultaneous control of all shorter runs by continuation and marginalization.

**Bit and memory costs.** Use a dyadic tolerance rounded down within a factor of two, in addition to reading the requested precision. The grid has $`(2B+1)^{O_{r,p,q}(1)}`$ tuples. Training tests use `ef22f2c56` at fixed dimension and fixed-length empirical tables. The dual lists in (6) use polynomially many points in $`n,1/\varepsilon`$ at fixed dimension. In original coordinates each new point is a sum of $q$ transformed earlier points for one action. Denominators divide $`B^{n-t+1}`$ and coordinates grow at most as $`(qr)^{n-t}`$ in modulus. Changes of basis, projections and polar vertices use fixed-size rational linear systems. The support algorithm for the primal list selects actual vertices and terminates within the stated bound. One can find the gauge via the polar and solve each convex combination using at most $`r+1`$ points by enumerating subsets and solving independent systems. Thus the rows and all intermediate data require polynomial bit work, including on unsuccessful training events.

For strict worst-case deployment let $k$ bound the number of next observation-label choices in any row. Round each probability down to a multiple of $`2^{-b_0}`$ with $`b_0=\lceil\log_2(2kn/\varepsilon)\rceil`$ and give the residue to a largest entry. Sampling takes $`b_0`$ fresh fair bits, with a counter or lookup in the paid table and polynomial bit work. While histories and labels agree, couple identical policy coins and use a coupling of the two transition rows. The mismatch probability over all rounds is at most $`nk2^{-b_0}\le\varepsilon/2`$. This proves (1). Persistent information is only the label and, if needed, the time. Workspace indexing the dyadic tables and the fresh draw takes $`O_{r,p,q}(\log(2n/\varepsilon))`$ bits and can be erased each round. The guarantee prices approximation of one complete interaction, with no bound independent of the number of repeated calls on joint error.

## Relation to controlled learning

**All-policy TV.** [Liu et al. v3, Condition 7.1 and Theorem 7.2, pp. 29–30](https://arxiv.org/pdf/2209.14997v3#page=30) already target model estimation in maximum trajectory TV by reward-free optimistic maximum likelihood under strong SAIL. The present argument supplies a concrete sufficient condition for their inequalities. For two **valid** processes in the rank class, use (3) on each and the sum norm on the two blocks. Then (2) shows
```math
 \max_\pi\mathrm{TV}(P_n^\pi,\widetilde P_n^\pi)
 \le \kappa d_*,\qquad
 \kappa=(80rn)^{2r-1},
```
where $`d_*`$ is the largest clean TV under fixed action strings of length $L$ when $`n\ge L`$. This controls shorter fixed strings by marginalization. For $`n\lt L`$ use the sum of fixed-string TVs at length $n$ for $`d_*`$. Indeed the paths of a deterministic policy partition according to the action string played, and each part contributes at most that fixed-string TV. Randomized policies follow by conditioning.

Take the exploration set independent of the policy, all fixed strings of length $`\min\{n,L\}`$ padded arbitrarily to the horizon. Its sum of TV distances is at least $`d_*`$ by marginalization. At one stage use the scalar feature $1$ on every policy and the scalar feature $`\min\{1,\kappa d_*\}`$ on models relative to the fixed true model. Use zero at all other stages. These meet the three inequalities of Condition 7.1 with feature dimension one and product bound one. If the convention observes before acting, prepend a deterministic initial observation and append an ineffective final action. The features certify inequalities and need not be known to the learner. This certification does not give an efficient optimizer for their Algorithm 2. Our direct procedure uses noisy short experiments, has no global validity oracle, and returns explicit stochastic kernels.

**Regularity and the time axis.** [Zhan et al. v3, Assumption 1 and Theorem 1](https://arxiv.org/pdf/2207.05738v3#page=15) impose an inverse bound on core matrices in their predictive state representation analysis. [Liu et al. v2, Theorem 4](https://arxiv.org/pdf/2204.08967v2#page=11) bound regret in weakly revealing partially observable models with a revealing parameter. Here rank is fixed across the entire infinite table, the sample exponent depends on rank, and the output is a simulator. The TV guarantee controls bounded reward functionals of the observed transcript for each policy, but no efficient search for an optimal policy follows.

The lower family in [Zhan et al. v3, Appendix G, pp. 51–52](https://arxiv.org/pdf/2207.05738v3#page=51) has a time-dependent correct action and changes its emission rule at the last stage. There is a rank obstruction even before examining the correct actions. For horizon $H$, the probability of seeing the dummy observation at every one of the first $j$ steps under constant action is $`c^j`$ for $`j\lt H`$, where $`0\lt c\lt1`$, and zero for $`j\ge H`$ in every consistent continuation. Thus the minor on dummy prefixes and suffixes of lengths zero through $`H-1`$ is anti-triangular with nonzero anti-diagonal $`c^{H-1}`$. Its rank is $H$ even if the finite episode has only two latent states per time. For observation-first timing ignore the first action and shift the original actions one place, discarding the unused final action. In particular the same constant action can be used at every step. The global rank price is essential. Conversely an environment emitting zero until a prescribed time then revealing a bit can have one state per time and defeat **all** earlier restart experiments. These distinctions explain why the learning theorem does not contradict exponential dependence for time-varying families.

**Sampling lower bound.** Ignore actions and use the two binary alternating mixtures from [`d3867940b` (11)–(12)](j20-rank-noisy-learning.md) or the [independent occupancy check](j20-check-short-words.md#sharpness-by-occupancy). The action-observation Hankel rank is at most $r$ by repeating rows and columns. The noisy observations carry the entire information even if the learner chooses actions based on earlier data. For binary observations, fixed $r$, $`n\ge2L`$ and sufficiently small $`\varepsilon`$ depending only on $r$, fewer than $L$ observations per restart cannot suffice and every fixed length at least $L$ requires $`\Omega(n^{4r-2}/\varepsilon^2)`$ records with constants depending on that length and rank. The observation order in (1) is therefore attained. No optimality claim is made for persistent labels or bit work.

## Exposure and checks

Prior exposure included [passive signed reconstruction](j20-rank-signed-reconstruction.md) `06b6e6f40`, the endpoint refinement `bf773ea14`, the coherent comparison `59347364d` and the proposed action screen. I initially considered repairing first negative prefixes. The proof instead uses a common policy envelope for the absolute terminal table, allowing arbitrary inconsistent signed candidates. Searches included predictive state regularity, reward-free model estimation, homogeneous controlled processes and weakly revealing lower bounds. The proposed contribution is the operational and algorithmic implication (1) under global rank, with sharp record cost and no separate conditioning premise. Priority and independent review remain open.

Run `python3.13 -B metrics/information-dec20b/j20-rank-controlled-reconstruction.py`. [Exact checks](j20-rank-controlled-reconstruction.py) use the support and rational face code of `e5d5f17d9` in two dimensions, with the scalar terminal quotient explicit. They verify 202 stochastic action rows and 3,312 path identities including zero signed prefixes with opposite descendants down to $`2^{-192}`$. They maximize TV and signed errors separately over all deterministic policy trees on those cases. Additional tests check 378 fixed-action column budgets against six feedback controls, and seven delayed-event rank minors. They do not enumerate the full learning grid.

[Lean](j20-rank-controlled-reconstruction.lean) verifies the weighted endpoint shift, the scalar discard of the last sign, tree overlap under domination and the resulting scalar error budget. The earlier triangular induction applies to (2) with any fixed tree. Lean 4.19.0 and repository Mathlib with `--trust=0 -DwarningAsError=true` and `#print axioms` report only standard axioms. The geometric construction, bit analysis, applicability of the reused estimates, statistical and prior comparisons remain hand arguments.
