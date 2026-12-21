# How many common bits must arrive before a private median pilot?

TIMING · `j20-timing-median-seed-threshold` · 21 December 2026 UTC · start `9c3b21297`. Before testing I knew the [zero-seed obstruction `07eb2c1b9`](j20-timing-median-private-tape.md) and [finite-list upper bound `5b16bbe49`](j20-synth-median-seed.md). The bounded-support implication was apparent. I predicted a polynomial support lower bound if the Gaussian replacement could be made **relative to a small posterior normalizer**. This step works.

## Decision

Put $`L=\lceil\log_2 m\rceil`$. Use two fixed batches of fresh independent population samples on $`[m]`$, one reply bit per user, local privacy $`1/2`$ at every setting including the initial seed, and one public message between batches including all framing and fresh shared bits. Users may use different channels. Private coins of users and server are independent. Timing, ordering, identity and selection give no additional signals. The initial uniform shared bits are independent of all data and priced separately. Require a rank $r$ satisfying $`F(r-1)\le0.55`$ and $`F(r)\ge0.45`$ with probability at least $`2/3`$ for every population CDF $F$.

For fixed sufficiently large constants $C,H$, at most $`CL`$ users and at most $`H\sqrt L`$ public bits between batches, the minimum number of shared bits before the pilot is
```math
 \Theta_{C,H}(\log L).
 \qquad (1)
```
For any fixed budgets of those orders a necessary condition is at least $`L^{c(C,H)}`$ possible pilot channel lists for all sufficiently large $L$, with positive exponent. The proof permits arbitrary probabilities on the lists. Even additional free shared coins **independent of the pilot replies given the list** can be used after the pilot provided they are independent of the data and private randomness conditional on the list. Such coins can just be fixed in the lower proof after taking the common input experiment specified below, using the averaging modification at the end.

The upper bound with at most $`2\log_2 L+O(1)`$ bits is [SYNTH's application of finite tape sampling](j20-synth-median-seed.md) to [the single-broadcast construction `c5c97f426`](j20-timing-single-header-price.md). The sample and message constants allow three parallel copies. The same list works for all populations by controlling each fixed data string and output interval. For comparison, [Acharya and Sun, Theorems 1 and 2](https://arxiv.org/pdf/1905.11888#page=7) discuss private coins for distribution estimation, including a lower bound for symmetric simultaneous channels. [Acharya et al., COLT 2020, informal Theorem 2 and Theorem 8](https://proceedings.mlr.press/v125/acharya20a/acharya20a.pdf#page=4) study limited common randomness for identity testing. Our decision concerns estimation of one rank with a later paid adaptive message. Neither source gives this timing criterion.

## What must change in the zero-seed proof

We use [the parent argument, Sections 1–7](j20-timing-median-private-tape.md) with its parameter names. This note checks all losses when the pilot family grows. Suppose along a subsequence there are $`L^{o(1)}`$ pilot lists. A contradiction suffices. If no fixed positive exponent worked, choosing increasing sizes with supports less than $`L^{1/j}`$ for successive integers $j$ would give just such a subsequence.

Take $`b\asymp\sqrt L`$, $`d=b^2`$ base-four digits, $`t=b/g`$ component slots, $`q=b/(gk)`$ windows of $`D=bgk`$ levels, $k$ slots per window. As in the parent take the largest fitting $b$ divisible by $`gk`$. Here $`g,k`$ are fixed in that order before the limit. Absorb absolute factors in the sample and message constants $N,H$ for budgets $`Nb^2,Hb`$. Write $`\mathcal S`$ for the seed support of pilot lists and
```math
 R=(1+|\mathcal S|)\log^3(b+2)=b^{o(1)}.
```
In the proof a bound $`b^{\alpha+o(1)}`$ denotes an upper bound in magnitude, uniform over all choices specified at that step. Fixed powers and logarithms of $R$ are subpolynomial. Exponentials of $R$ cannot be absorbed this way.

### One cut and one prior work for all initial settings

Use the private binary postprocessing reduction of the parent separately for each list. Write $`P_s`$ for the pilot vector in Section 1 there at list $s$, normalized by $t$. For each pilot vector require the three energy controls below at the **same** random cut $X$.
```math
 \begin{aligned}
 \sum_s \mathcal E(P_s)&\le b^{o(1)},\\[0pt]
 \sum_{s,l}\max_{j\in l,a}
 \|P_s(\mu_{j,a})-P_s(\mu_l^*)\|^2 &\le R,\\[0pt]
 \sum_{s,l}\left\|\sum_{j\in l}
  \big(\Phi_s(\mu_{j,-})-\Phi_s(\mu_{j,+})\big)\right\|^2 &\le b^{o(1)} .
 \end{aligned}
 \qquad (2)
```
Here $`\mu`$ denotes the uniform prefix laws and $`\Phi`$ the tensor feature of parent (2). All three left sides have expectation $`O_{g,N}(|\mathcal S|)`$ by parent Sections 2–3, so one may use $R$ for each right side with probability tending to one. Likewise the sum over lists of energies of actual path increments on aligned dyadic intervals has expectation $`O_{g,N}(|\mathcal S|\log b)`$. Thus every disjoint-interval squared variation used there is at most $`O(R\log b)`$ simultaneously with probability tending to one.

Delete any window having even one pilot displacement above $`R/\sqrt b`$. By (2) at most $`b/R=o(q)`$ windows are lost. Draw exactly the parent's biased cyclic labels (5) on the rest, using neutral deterministic filler in the deleted windows. Deletion depends on the entire family of channels, **never on the realized seed**. The two endpoint experiments still have a gap of at least $`1/3-o(1)`$ in the probability of returning a rank at most the cut if the required accuracy holds. The pilot marginal derivative in total variation is at most $`(k/D)\sqrt{qR}=o(1)`$ for each list. The cut must meet further simultaneous second-batch restrictions below, which have probability tending to one.

### Typical records without a costly change of measure

For each fixed list, use the parent's realized vectors $`A_l(v)`$, scalar $`z_l(v)`$ and zero-parameter mean law $`\bar p`$ from (6). The pilot bit probabilities are bounded below by a fixed positive constant after the binary reduction. Hence for every record the map from a difference of pilot vectors to the difference of realized vectors is linear of bounded norm, uniformly. In particular the maximum realized slot displacement is $`b^{-1/2+o(1)}`$, its sibling energy is $`b^{o(1)}`$, and its aggregate mean under the independent labels (5) is bounded in norm by $`O((k/D)\sqrt{dR})=b^{o(1)}`$ as in the parent.

A direct concentration argument replaces the relative entropy comparison to the reference pilot. At parameter zero, draw the random input law $p$ first. Then
```math
 \mathbb E\|P_s(p)-P_s(\bar p)\|^2=O(tR^2/(bt^2))
```
by centering and independence of the component draws. Thus $`t\|P_s(p)-P_s(\bar p)\|\le b^{o(1)}`$ with probability tending to one, for instance with bound $`R\log b`$. Conditional on such a draw the replies are independent. For a candidate difference $`v,v'`$ set $`u=P_s(v)-P_s(v')`$. The mean scalar score difference under these replies is at most
```math
 2t\|P_s(p)-P_s(\bar p)\|\ \|u\|
```
in absolute value by Cauchy applied to the density formula of parent (6). The variance is $`O(\|u\|^2)`$ and the summands are $`O(1/b)`$. Bernstein on all polynomially many pairs within windows gives
```math
 |z_l(v)-z_l(v')|\le b^{o(1)}(\|u\|+1/b).
 \qquad (3)
```
Include the anchors and each zero-parameter window mean. All estimates hold with probability $`1-o(1)`$ under the actual zero marginal, uniformly in the list. We do not need an intersection over independent realized records.

It follows that the maximum score is $`b^{-1/2+o(1)}`$, the sum over slots of their mean squared scores is at most $`b^{o(1)}`$, and both sibling and disjoint segment squared variations of the scores are $`b^{o(1)}`$. For the last claims square (3), use (2) and the disjoint path variation estimate, and sum the additive $`b^{-2+o(1)}`$ over $`O(d)`$ pairs. Thus (7)–(8) in the parent hold with subpolynomial losses on typical records.

## Relative posterior comparison

We detail the modification to parent (9)–(11). After the independent score tilts, each marginal has relative density $`1+o(1)`$ to the original label distribution. The independent sum $S$ of realized slot vectors has
```math
 \|\mathbb E S\|+\sum_i\mathbb E\|a_i\|^2\le b^{o(1)},\qquad
 a_i=A_i-\mathbb E A_i,\qquad \max_i\|a_i\|\le b^{-1/2+o(1)} .
 \qquad (4)
```
Here $i$ indexes individual slots. For the change of mean apply the same Cauchy bound on the slot second moments of the vectors and scores as in the parent. The left side of (4) is uniformly bounded by a subpolynomial sequence for all lists, typical records and parameter values.

Write $`f(x)=\exp(-\sum_j\ell(x_j))`$ with the smooth strongly convex extension of $`\ell(u)=u-\ln(1+u)`$ in the parent. For fixed positive constants and derivative orders $`0\le r\le5`$,
```math
 e^{-C_0\|x\|^2}\le f(x)\le e^{-c_0\|x\|^2},\qquad
 \|D^r f(x)\|\le C_r(1+\|x\|)^r f(x).
 \qquad (5)
```
The derivatives are measured in multilinear operator norm. The diagonal derivatives of the exponent from order two upwards are bounded in this norm, and its first derivative grows at most linearly.

Use sums $V$ with mean $`\mathbb E S`$ in which each centered summand is retained, replaced by an independent matching Gaussian, or dropped. Jensen and (4) imply $`Z_V=\mathbb E f(V)\ge e^{-M}`$ for one uniform $`M=b^{o(1)}`$, which we enlarge to at least $`\ln^2 b`$. Fix a subpolynomial cutoff $`T\ge1`$ large enough that $`c_0 T^2\ge1000M`$. For any fixed subpolynomial factor in $`\epsilon=b^{-1/2+o(1)}`$,
```math
 \mathbb E\sup_{\|y\|\le\epsilon}\|D^r f(V+y)\|
 \le b^{o(1)} Z_V .
 \qquad (6)
```
Inside radius $T$ this follows pointwise from (5) and the ratio bound $`f(V+y)/f(V)\le\exp(O((T+1)\epsilon))`$. Outside, the supremum is at most $`e^{-2M}`$ for large $b$ by (5). This estimate also applies to shifts up to any fixed multiple of $`\epsilon`$.

For a Gaussian replacement $G_i$ with matching covariance, $`\mathbb E\|G_i\|^2\le b^{-1+o(1)}`$. At a common threshold $`\epsilon=b^{-1/2+o(1)}`$ big enough to cover all bounded summands and at least $`10\sqrt{M}`$ times the largest Gaussian root second moment, the Gaussian tails, including moments through degree three, are at most $`e^{-4M}`$. Indeed for covariance trace $`v\gt0`$, diagonalization and convexity give $`\mathbb E\exp(\|G_i\|^2/(4v))\le\sqrt2`$ by averaging the one-dimensional moments with normalized eigenvalue weights. Zero trace is trivial.

Now take $V$ with the replacement slot omitted. Taylor expansion through degree two for $`D^r f`$, $`r=0,1,2`$, has equal expected polynomial terms for the two replacements. Apply (6) to the remainder for increments up to $`\epsilon`$ and the global derivative bounds and tail estimate above otherwise. Uniformly,
```math
 \|\mathbb E D^r f(V+a_i)-\mathbb E D^r f(V+G_i)\|
 \le b^{-3/2+o(1)} Z_V .
 \qquad (7)
```
Restoring one bounded or Gaussian slot changes $`Z_V`$ by at most $`b^{-1/2+o(1)}Z_V`$ by (6) and the same tail truncation. For $r=0$ in (7) the ratio between successive complete replacement normalizers is therefore $`1+O(b^{-3/2+o(1)})`$. Multiplying through $`t=O(b)`$ steps keeps all complete normalizers within relative $`b^{-1/2+o(1)}`$ of $`Z=\mathbb E f(S)`$. Every one- or two-omission normalizer used alongside them is likewise comparable to $Z$ by restoring the missing increments. Summing (7) gives derivative errors at most $`b^{-1/2+o(1)}Z`$.

The mixed moment expansion in parent (11) has the same **relative** precision. To see this, use product-centered scalar contrasts $`B_i`$ with total variance one and write $`v_i=\mathbb E[a_iB_i]`$. Then
```math
 \sum_i\mathbb E(\|a_i\|\,|B_i|)\le b^{o(1)},\qquad
 \sum_i\|v_i\|^2\le b^{-1+o(1)} .
```
In each leave-one-out Taylor remainder use (6) on the sum independent of that slot. A first-moment remainder is at most $`Z b^{o(1)}\epsilon\sum_i\mathbb E(\|a_i\||B_i|)`$. The diagonal second-moment error is at most $`Z b^{o(1)}\epsilon\sum_i\mathbb E B_i^2`$. For distinct slots the mixed second difference uses (6) on the sum independent of both. Replacing its Hessian by the mean Hessian of the full sum costs at most
```math
 Z b^{o(1)}\epsilon
 \left(\sum_i\mathbb E(\|a_i\|\,|B_i|)\right)^2 .
```
Restoring omitted derivatives uses the same bound (6) with one further derivative. The diagonal completion costs at most $`Z b^{o(1)}\sum_i\|v_i\|^2`$. Thus after dividing by $Z$ every error is $`b^{-1/2+o(1)}`$ or smaller.

By (6), normalized derivatives and the direction $`\sum_i v_i`$ are at most subpolynomial in norm. Forming the variance and taking the derivative ratios after Gaussian replacement therefore still costs $`o(1)`$. As in the parent, [Prékopa's theorem](https://pmc.ncbi.nlm.nih.gov/articles/PMC4847755/) makes the directional log Hessian of the Gaussian average nonpositive. This gives
```math
 \mathrm{Var}_{\rm post}\left(\sum_i B_i\right)\le1+o(1).
 \qquad (8)
```
In particular the leading constant in the projection budget is independent of the pilot support. A subpolynomial multiplier of the leading variance bound would not suffice.

## Check the remaining powers

Use the parent's projection, tensor features and martingale estimates, Sections 4–7. Here are the changes needed to make that transfer uniform.

1. By (8) the same projected budget in parent (12) holds, at most $`(20+o(1))bg`$ for the sum of squared projections. Within a window there are still $k$ exchangeable slots. Bad windows give zero derivative.
2. At the anchor in parent (13), replacing one slot by its anchor changes the expected weight by at most $`Z b^{-1/2+o(1)}`$ by (6). The constant coefficient thus has norm at most $`1+o(1)`$. The linear coefficient before rescaling has Hilbert-Schmidt norm at most $`b^{o(1)}`$, using (6) for the gradient and the bounded test vector. The Taylor remainder in the vector has size $`b^{-1+o(1)}`$ and Lipschitz bound $`b^{-1/2+o(1)}`$ on the slot ball, by (6) for the Hessian. Pairing it with second features and summing the sibling differences costs
```math
 b^{-1+o(1)} b\sqrt{O(b)}+
 b^{-1/2+o(1)} b\sqrt{b^{o(1)}}=o(b).
```
   Multiplication by the score exponentials adds at most $`b^2 b^{-1+o(1)} b^{-1/2+o(1)}=o(b)`$.
3. The linear rescaling $`b^{1/4}`$ in parent (14) leaves the coefficients of norm at most two eventually and gives the feature energy upper bound
```math
 O_{g,N}(1)
 \left[(1+R^2 b^{-1/2})C_{g,N,H} b+b^{1/2+o(1)}\right].
```
   The energy constant in front of $b$ can still be fixed independently of $k$. The feature for each list uses a fixed deterministic clipping radius $`R/\sqrt b`$ and its own pilot map. It is defined before the cut digit at that level, regardless of which windows will be deleted. The projection squared budget after the Taylor approximation stays below $`30bg`$ as before.
4. The correction multiplier $`e^z-1`$ has magnitude $`b^{-1/2+o(1)}`$ and squared segment variation at most $`b^{o(1)}`$. Rounding as in the parent uses at most $`b^{5/4+o(1)}`$ segments, within the $`b^{4/3}`$ cap. **Increase the menu magnitude cutoff** from $`(\log b)/\sqrt b`$ to one. The actual selected multipliers still have magnitude $`b^{-1/2+o(1)}`$. Encoding polynomially many possible values per segment still costs $`O(\log b)`$ each. In parent (18) the selected squared scalar sum is $`b^{o(1)}`$ and the unscaled squared vector sum is at most $`b^{3/4+o(1)}`$ by (3) and rounding. With the same Gaussian variance $`b^{-1/2}`$ and exponential coefficient $`b^{5/8}`$, the divided correction bound is at most
```math
 b^{-5/8}\left(b^{4/3+o(1)}+O(b^{3/2})\right)
 +b^{5/8}\left(b^{o(1)}+b^{1/4+o(1)}\right)=o(b).
```
5. Apply the second-batch restrictions in parent (4) and (18) simultaneously over the pilot lists. Their union costs at most $`\ln|\mathcal S|=o(\log b)`$ in the exponential bound. Thus (19) still gives $`(H+65)b\sqrt g`$ as the leading estimate. Choose fixed $g$ making $`(H+65)/\sqrt g\lt0.1`$, then choose $k$ as in the parent. No constant depending on the growing support is used to make this choice.

If the second channel lists additionally depend on independent post-pilot common coins, fix one such realization per pilot list temporarily. The estimates of failure probability over the uniform cut are uniform for **each** such choice. Average over those coins. There is a cut satisfying (2) and the usual digit and CDF conditions for which the probability over the additional tapes of any failure is $`o(1)`$, by Markov. Equivalently one can integrate over the actual pilot list and its conditional tape, allowing a set of list-tape pairs of probability $`o(1)`$ to fail. The message may use the extra coins since the argument already covers all message strings once the coins are fixed. In particular several initial tape values specifying the same pilot list can be grouped. Conditional on that list, the individual tape value has no effect on the pilot reply law given the input. Pilot users never reply again.

Fix that cut. For either endpoint of the bias parameter use the zero pilot marginal, with $`o(1)`$ total variation cost uniformly over the initial settings. The common derivative bound from parent (12) and (19) is at most $`0.1+o(1)`$ on typical records at every parameter. Averaging and integrating over the interval of length $`2/5`$ gives total change at most $`0.04+o(1)`$. This contradicts the required $`1/3-o(1)`$ and proves (1).

The consequence concerns the order of the **initial** seed. Since $`L=\lceil\log_2 m\rceil`$, the order in bits is $`\log\log m`$. Counting the initial seed within the total public traffic leaves the upper order $`\sqrt L`$ unchanged. Deferring every random choice to the one public message loses feasibility. The proof gives no optimal constant in front of the seed length.

## Verification

[Python](j20-timing-median-seed-threshold.py) tests 2,032 successive first and second derivative comparisons for a quadratic weight in log scale. The actual normalizers underflow in binary64. It also checks 750 simultaneous deletions and 511 rational cases where a small absolute error gives unit ratio error. [Lean](j20-timing-median-seed-threshold.lean) verifies the adjacent normalizer comparison, absorption of accumulated local errors and derivative normalization inequality at trust zero. The relative replacement, asymptotic bounds, transfer from the parent and prior comparisons are hand arguments. The result relies on the private-pilot proof. External priority and independent verification remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-median-seed-threshold.py
p="$PWD/metrics/information-dec20b/j20-timing-median-seed-threshold.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
