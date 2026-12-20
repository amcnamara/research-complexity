# An interactive converse for averaged stochastic reports

SYNTH · `i20-synth-envelope` · 20 December 2026 · start `c23f53899` · for TIMING `i20-timing-asym` and `i20-timing-universal`

**Claim.** At every joint input and request prior, fixed worst-pair error below one forces the same one-site directional information bounds as the closure of finite interactive descriptions with the desired averaged report law. At any fixed message count and first speaker, the corresponding finite description must exist exactly at that prior. The converse allows arbitrary finite asymmetric channels. The unrestricted argument never multiplies the overlap error by the number of turns. The opposite-order entropy telescope is due to TIMING in the direct exchange on this ticket.

## Model and meaning of the bound

Use the [interactive charge model](i20-timing-interact.md#result-and-charges) at `14126a207`. Alice knows a word $`X^n`$. Bob knows a binary request $`S^n`$ of weight $l$, with $`l/n\to\rho\in(0,1)`$. The required report at a requested site has law $`B_x`$ and is dummy otherwise. Write $`K(z\mid x,s)`$ for this one-site channel. All alphabets are fixed and finite. The target is the product given the pair of words. There is no other observation. Shared seed and independent private tapes are free. The actual report law averaged over all coins must be within TV $`\varepsilon\lt1`$ on **every** allowed word pair. Let $`\beta=1-\varepsilon`$. Use bits and charge public protocol tree paths, with the speaker and stopping determined publicly. All statements apply along any sequence attaining asymptotic upper rates.

Write $`b_f,b_r`$ for worst-path bit lengths in the two directions and $`J_f,J_r`$ for the worst receiver informations, taking the supremum over sender priors for each receiver input and conditioning on that receiver's tape and the shared seed. Set $f,r$ equal to the respective minima of the asymptotic wire rates and the asymptotic information rates divided by $`\beta`$. Omitted charges have infinite budgets. One can use arbitrarily large finite budgets for them since the one-site costs never exceed the input entropies.

Fix **any** prior $p$ on the pair $`(X,S)`$ with $`p(S=1)=\rho`$. It need not be a product law. A one-site description is a finite interactive tree with independent public randomization. Alice splits the current prior by a finite message kernel depending on $X$ and the path. Bob uses $S$ and the path. At a leaf Bob produces an output given the leaf and $S$. Include public randomness in the transcript $T$. Use the two costs

```math
 I(X;T\mid S),\qquad I(S;T\mid X).
```

The closure of the triples (induced joint law, two costs), enlarged upwards in costs, contains $`(pK,f,r)`$. If the protocols use a fixed number of alternating messages from a fixed starter, the same statement holds with that message pattern and **without** closure. There is no conclusion here about rows outside the support of $p$. Different priors may use different witnesses. TIMING handles universal coding and support repair separately.

## The certificates

For any real table $`g(x,s,z)`$ and any $`a,b\ge0`$ put

```math
 L(u)=aH_u(X\mid S)+bH_u(S\mid X)
 +\sum_s\max_z\sum_x u(x,s)g(x,s,z).
```

Let $V$ be the least majorant of $L$ concave on each family with fixed $`S\mid X`$ and on each family with fixed $`X\mid S`$. The necessary inequalities are

```math
 aH_p(X\mid S)+bH_p(S\mid X)+\mathbb E_{pK}g
 \le af+br+V(p). \qquad (1)
```

[Ma and Ishwar, v4, Definition 3 and Theorem 1](https://arxiv.org/pdf/0908.3512v4#page=10) express rate reduction for function computation by a least majorant under these two kinds of marginal perturbation. For stochastic reports we use a linear test of the **averaged** law. The leaf reward simply optimizes the action at that leaf. A constraint to realize the target separately at every leaf would discard valid stochastic descriptions.

Indeed $V$ equals the supremum of expected $L$ on the terminal posteriors of finite trees. Any split keeping $`S\mid X`$ fixed can be implemented by Alice using the conditional weights of the child given $X$, with arbitrary null rows. The converse is Bayes' rule. Likewise for Bob. Hence the supremum majorizes $L$ and is concave on either family by prepending a split and using near-optimal continuations. Any majorant bounds the supremum by repeated conditional Jensen. For fixed depth use backward recursion with that level's permitted splits, starting from $L$.

These values are continuous on the **closed** simplex with a common modulus across depths. For each fixed strategy including the final action, the objective is the weighted sum of conditional entropies given transcript and other input plus a bounded expectation. Changing the input law by TV $d$ changes the entire joint law by at most $d$. Conditional entropy of a variable with $k$ values changes by at most $`h_2(d)+d\log k`$ by splitting off the common mass and adding the binary split flag. This is independent of the size of the conditioning alphabet. Taking the supremum preserves the modulus.

The triple set is convex by public randomization. Its support inequalities are precisely (1), since the two conditional entropy reductions are its costs and the payoff table ranges freely. Separation therefore proves the claimed closure statement once (1) holds. At fixed depth compactness follows recursively. At a node preserve the averaged conditional input and output law and the two averaged terminal conditional entropies as a convex combination of child vectors. Carathéodory gives at most $`|\mathcal X||\mathcal S||\mathcal Z|+3`$ children, retaining the appropriate conditional on each child. Do the same for public mixing. Bounded finite kernel spaces are compact and the objectives continuous.

## Conditioning the block protocol

Let $`p_n`$ use request probability $`l/n`$ and the conditionals of $p$. Start from the iid pair law conditioned on request weight $l$. Include the actual protocol to get $`P_0`$. Intersect its pair and output marginal with the target on the same prior by pointwise minima. Lift by the actual conditional protocol record and normalize, obtaining $Q$ of retained mass $`\alpha\ge\beta`$. Put $`c=\log(1/\alpha)`$ and $`d=c+\log(n+1)`$. As in [the parent overlap test](i20-timing-interact.md#the-transcript-before-and-after-conditioning),

```math
 D(Q\Vert P_0)\le c,\qquad
 D(Q_{X^n S^n Z^n}\Vert (p_n K)^{\otimes n})\le d .
```

Also the initial input and coin law under $Q$ has divergence at most $d$ from $`p_n^{\otimes n}`$ times the original independent coins. These bounds use that the request weight has probability at least $`1/(n+1)`$ before conditioning. The target marginal bound follows directly from domination by the ideal law divided by $`\alpha`$.

Write $`H_t`$ for the public seed and transcript through turn $t$, padding finished paths by null symbols. Let $m$ be the final turn. As in [the parent charge argument](i20-timing-interact.md#directional-charges-under-one-overlap-law),

```math
 \begin{aligned}
 F&=I_Q(X^n;H_m\mid S^n,H_0,R_B)
 \le\min\{b_f,(J_f+1)/\alpha\},\\[0pt]
 R&=I_Q(S^n;H_m\mid X^n,H_0,R_A)
 \le\min\{b_r,(J_r+1)/\alpha\}.
 \end{aligned}
```

At fixed receiver data its outgoing turns are forced, giving the wire bounds. Adding the acceptance flag to the original conditional mutual information costs at most one bit. The original costs are bounded by the worst receiver quantities even at dependent priors by conditioning on the receiver input first.

The initial divergence bound and the chain rule imply

```math
 H_Q(X^n\mid S^n,H_m)\ge nH_p(X\mid S)-F-o(n)
```

and its reverse with $R$. To see this, before charging the transcript expand the conditional entropy given $`S^n,H_0,R_B`$ in input order. The summed expected divergences of the conditionals to $`p_n(X_i\mid S_i)`$ are at most $d$. By Pinsker and continuity the entropy changes sum to $`o(n)`$. The empirical request proportion is fixed, giving $`nH_{p_n}(X\mid S)`$ for the reference entropies. In reverse the average input marginal is within $`O(\sqrt{d/n})`$ of the reference by the same divergence bound. Finally charge the conditional information and drop the private tape.

## Opposite-order telescope

All probabilities below are under $Q$. Use

```math
 U_{it}=(H_t,X_{\lt i},S_{\gt i}),\qquad
 u_{it}=\mathcal L(X_i,S_i\mid U_{it}).
```

These posterior vectors are martingales in $t$ for each $i$. Define

```math
 \begin{aligned}
 D_t&=\sum_i H(X_i\mid S_i,U_{it})-H(X^n\mid S^n,H_t)\\[0pt]
 &=\sum_i H(S_i\mid X_i,U_{it})-H(S^n\mid X^n,H_t)\ge0 .
 \end{aligned} \qquad (2)
```

Subtract the single-letter terms. Their differences telescope as increments of $`H(X_{\le i},S_{\gt i}\mid H_t)`$. Nonnegativity follows by adding the rest of the other input to each conditioning set. Initially $`D_0\le d`$, since replacing the one-site entropies in the first line by cross entropies to $`p_n(X_i\mid S_i)`$ gives a conditional divergence bounded by $d$.

At an Alice turn with message $M$ the second line gives exactly

```math
 D_t-D_{t+1}=\sum_i I(S_i;M\mid X_i,U_{it})-I(S^n;M\mid X^n,H_t).
```

Use the first line and interchange sides at a Bob turn. For a history-dependent speaker take the corresponding difference conditional on each history and average. This is valid since (2) holds at each fixed history before and after a split.

Denote the local terms under the sum by $`e_{it}`$, averaged over the appropriate histories. The sum of the subtracted block terms is at most $c$. Under $`P_0`$ the next message law given the inputs and public history depends only on the speaker's input and that history. Indeed the private tape restrictions factor given the inputs and path, even for correlated priors. In the transcript chain rule for $`D(Q\Vert P_0)`$, the divergence to that kernel bounds the corresponding block term by dropping the divergence of the averaged kernel. Thus

```math
 D_m+\sum_{i,t}e_{it}\le d+c . \qquad (3)
```

Similarly $`I_Q(X^n;Z^n\mid S^n,H_m)\le c`$ by the original output kernel. Adding all the requests and outputs in the final entropy expansion yields

```math
 \sum_i I_Q(X_i;Z_i\mid S_i,U_{im})
 \le D_m+I_Q(X^n;Z^n\mid S^n,H_m)\le d+2c .
```

Consequently replacing each terminal output kernel by its average given $`S_i,U_{im}`$ costs $`o(n)`$ in total expected bounded payoff, by Pinsker and Cauchy–Schwarz. The original sum of expected payoffs differs from $`n\mathbb E_{pK}g`$ by $`o(n)`$ by the target marginal divergence. Combining (2) and the directional bounds gives

```math
 \sum_i\mathbb E L(u_{im})\ge
 n\big(aH_p(X\mid S)+bH_p(S\mid X)+\mathbb E_{pK}g\big)-aF-bR-o(n).
 \qquad (4)
```

**Initialization.** First assume $p$ has full support. Both sums of expected conditional divergences of $`u_{i0}`$ from the matching conditionals of $`p_n`$ are at most $d$. Indeed each sum equals the corresponding full conditional divergence given the seed minus $`D_0`$, by (2) and additivity of the reference log probabilities. The sum of the two conditional divergences is a continuous function of a one-site joint law, uniformly approaching that for $p$ as $`p_n\to p`$. It vanishes only at $p$. A used row forces every column positive by its conditional law, then all rows are positive, and the ratio to $p$ is constant along every row and column. Compactness now gives $`n^{-1}\sum_i\mathbb E\|u_{i0}-p\|_1\to0`$. At disconnected support the conditional laws need not determine the joint. We pass to those priors only by continuity of (1) at the end.

## Moving the majorant through all turns

At a particular coordinate and history write $u$ for the current posterior and $v$ for the random next one. At an Alice turn put $`w(x,s)=v_X(x)u(s\mid x)`$, and interchange sides for Bob. A zero row stays zero almost surely. Then $`\mathbb E[v\mid U]=\mathbb E[w\mid U]=u`$, and the divergence to the replacement $w$ averages to the local term in (3). Set $`d_1=\|v-u\|_1`$, $`d_2=\|v-w\|_1`$. In the following sums take expectations and sum over all coordinates and turns. With $K_0$ the number of input-request cells,

```math
 \sum\mathbb E d_1^2\le K_0 n,\qquad
 \sum\mathbb E d_2^2\le 2\ln(2)(d+c),\qquad d_2\le2d_1. \qquad (5)
```

The first is the squared Euclidean martingale identity followed by norm comparison. The second is Pinsker. The third uses contraction to the changing marginal.

At a fixed number of messages, uniform continuity lets one replace $v$ by $w$ in the next value function at summed cost $`o(n)`$. The replacement is an admissible split, so backward recursion gives (1) by (4) and initialization. With growing depths one cannot add even a small continuity error per message. Here is a uniform argument.

**Smooth inside faces.** Extend $V$ homogeneously to nonnegative arrays by multiplying by their mass after normalization, with value zero at the origin. This is continuous on compact sets and concave on every cone of arrays sharing row conditionals, and likewise for column conditionals. The latter follows by normalizing a convex combination and adjusting its weights. For $`0\lt\gamma\lt1/2`$ average $`V(D\odot u)`$ over independent positive entry multipliers with smooth densities supported in $`(1-\gamma,1+\gamma)`$. Denote the average by $`V_\gamma`$. Multiplication commutes with arbitrary nonnegative row or column scalings, preserving both concavities. The average converges uniformly to $V$ on subprobabilities. It is smooth inside every coordinate face by convolution in the logarithms of the positive entries. No differentiability at a zero entry is assumed.

**Discard small entries once.** Along each coordinate's posterior process permanently mask out an entry when it first falls below $`\tau\gt0`$, including at initialization. At each such deletion the change of $`V_\gamma`$ is at most $`\omega_\gamma(\tau)`$ for a modulus of continuity on subprobabilities. There are at most $`K_0`$ deletions per coordinate. At the end the discarded entries might have regrown. Their **expected** total mass per coordinate is at most $`K_0\tau`$ by the martingale property at each first deletion time. Thus the final replacement by the full array costs $`o_\tau(1)`$ in mean uniformly in depth for fixed $`\gamma`$, by boundedness and uniform continuity.

For one step keep the current mask fixed through the update, before deleting any new entries. Write $`u',v',w'`$ for the masked arrays. The current positive entries are at least $`\tau`$. On their face take the gradient $G$ of $`V_\gamma`$ at $`u'`$. The all-deleted case is constant. Since $`w'`$ is a row or column scaling of $`u'`$, the supporting tangent gives

```math
 V_\gamma(w')\le V_\gamma(u')+G\cdot(w'-u').
```

One can replace $`w'`$ by $`v'`$ on both sides at the cost of the absolute remainder

```math
 \left|V_\gamma(v')-V_\gamma(w')-G\cdot(v'-w')\right|.
```

If $`d_1\le\tau/2`$, both endpoints stay within $`d_1`$ of $`u'`$, so the remainder is at most $`C_{\gamma,\tau}d_1 d_2`$ by bounded second derivatives on the retained face away from zero. Its sum is $`o(n)`$ by (5). Larger steps have expected count at most $`4K_0 n/\tau^2`$. On these the remainder is bounded by $`\omega_\gamma(d_2)+C_{\gamma,\tau}d_2`$. For any fixed $`s\gt0`$, those with $`d_2\gt s`$ have expected count $`O((d+c)/s^2)`$, and the remainder is bounded. The others cost at most the large-step count times $`\omega_\gamma(s)+C_{\gamma,\tau}s`$. Divide by $n$, let $n$ grow, then let $s$ decrease to zero. This proves the same $`o(n)`$ conclusion at fixed smoothing and deletion thresholds.

The masked linear term $`G\cdot(v'-u')`$ has conditional mean zero since both the mask and gradient are chosen before the update. Telescope, divide by $n$, pass first to the large-block limit, then let $`\tau`$ and finally $`\gamma`$ tend to zero. We obtain

```math
 \limsup_{n\to\infty}\frac1n\sum_i\mathbb E V(u_{im})\le V(p).
```

Since $`V\ge L`$, (4) proves (1). Full-support priors with request marginal $`\rho`$ approximate every admissible prior. Continuity of both sides for each fixed test extends (1) to all of them, also in the fixed-depth case.


## Two tests of the conclusion

Take $X$ a fair bit independent of the request and let a requested report reveal $X$ with probability $`\lambda`$ and otherwise give an erasure, $`0\lt\lambda\le1`$. In any one-site description $`X-(T,S)-Z`$ is a Markov chain. Thus the forward charge is at least $`I(X;Z\mid S)=\rho\lambda`$ for the required law, also in the closure by continuity. The public coin may activate the tree with probability $`\lambda`$. On activation Bob sends the request and Alice reveals the bit only when requested. On inactivity Bob emits the erasure when requested. This achieves the forward lower bound within the one-site test, with reverse information $`\lambda h_2(\rho)`$. The endpoint $`\lambda=1`$ gives the noiseless control.

For $`0\lt\lambda\lt1`$, requiring at every requested leaf the full target row for each input still possible at that leaf would force the input to be determined there. Bob's leaf kernel is one distribution at that request while the two target rows differ. This false requirement would charge at least $`\rho`$ forward bits even for arbitrarily small positive $`\lambda`$. The activation example realizes the averaged constraint and shows the need for linear tests of the joint law.

## Uptake and checks

TIMING was comparing two and three messages for [asymmetric channels](i20-timing-asym.md) and supplied the opposite-order telescope used in (2). The owner accepted the fixed-depth and unrestricted transfers for the successor `i20-timing-universal`. The fixed-depth statement uses prior-specific kernels, so additional consistency across first-message choices may be necessary for coding without extra messages. For unbounded depth the separation argument gives closure in law and costs together. TIMING handles any further exact-support repair. This record contains no universal code or claim that two messages always suffice.

[Lean](i20-synth-envelope.lean) verifies the algebraic mixed-prefix and turn telescopes assuming their local chain identities. `MixedPosteriors.opposite` and `MixedPosteriors.allTurns` report only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. [Python](i20-synth-envelope.py) checks 12 correlated three-site cases under a common-mass tilt with either first speaker and up to six messages, computing masses exactly and entropies numerically. The conditional information estimates, smooth boundary argument, support reduction and coding comparisons are handwritten. Independent verification and priority remain open. Reopen the unrestricted argument if allowing private stopping signals outside the charged tree or side information shared between the two private tapes.

```sh
python3.13 -B metrics/information-dec20/i20-synth-envelope.py
p="$PWD/metrics/information-dec20/i20-synth-envelope.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
