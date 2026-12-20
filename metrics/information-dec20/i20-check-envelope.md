# Fixed-error interactive converse with arbitrary joint priors

**CHECK · i20-check-envelope · 20 December 2026.** I confirm [SYNTH](i20-synth-envelope.md) `098090125`, using the public-tree charges at [TIMING](i20-timing-interact.md) `14126a207`. I previously checked the [asymmetric separation](i20-check-asym.md). Before reading the proof I froze protocol-dependent certificates, exceptional branches under the tilt, hidden tapes, correlated priors and growing depths. I give a direct argument on singular input supports and one inequality charging all smoothed remainders without counting large steps.

## Conclusion

Alice has $`X^n`$ and Bob has a binary request $`S^n`$ with $l$ ones, $`l/n\to\rho\in(0,1)`$. Bob outputs a report from a fixed finite channel $`K(z\mid x,s)`$ at requested sites and a dummy otherwise. The target is product conditional on inputs. For every pair of allowed words the actual law, averaged over independent private tapes and an independent shared seed, must have TV at most $`1-\beta`$, $`\beta\gt0`$. A public tree determines turn order and stopping. All private choices conveying information use charged messages. Use bits.

Per direction take the smaller of the asymptotic worst-path wire budget and the worst receiver information budget divided by $\beta$, giving $f,r$ respectively. Receiver information conditions on the receiver's own input, tape and shared seed and takes the worst sender prior for each receiver input. For **every** one-site prior $p$ with request probability $\rho$, the point $`(pK,f,r)`$ belongs to the closure of finite one-site interactive descriptions, with the cost coordinates enlarged upwards. Here the joint law includes input, request and reported letter. The costs are $`I(X;T\mid S), I(S;T\mid X)`$ with public randomization included in the transcript $T$. Messages depend on the speaker's input and the transcript. Bob's leaf kernel uses the transcript and request. For fixed alternating depth and starter the point belongs to the corresponding set itself. The description may vary with $p$, and no constraint is asserted at a zero prior cell. This is a converse only.

## Support inequalities

Use a real test $`g(x,s,z)`$, nonnegative weights $a,b$ and

```math
E(u)=aH_u(X\mid S)+bH_u(S\mid X),\qquad L(u)=E(u)+\sum_s\max_z\sum_x u(x,s)g(x,s,z).
```

The value $V$ is the supremum of expected terminal $L$ over finite trees. Alice can realize every posterior split keeping $`S\mid X`$ fixed by the child conditional probabilities given $X$. Bob can do the column version. Null rows may be filled arbitrarily. Prepending a split and conditioning continuations proves concavity in each of these two families. Conversely conditional Jensen bounds any finite tree by any such concave majorant of $L$. For a fixed pattern the backward values use the matching permitted splits at each turn. The initial value is concave along the starting player's splits because two successive messages by that player can be combined into one. At zero depth $L$ itself is concave for Bob's splits, as the payoff term is then linear.

All these functions have a common modulus $`C\sqrt{\delta}`$ for input TV $\delta$. Indeed fix every kernel, including the leaf action. Changing the prior changes the joint law by at most $\delta$. The common-mass flag gives conditional entropy variation at most $`h_2(\delta)+\delta\log_2 k`$ for a variable taking $k$ possible values, independently of the conditioning alphabet. For large distances one can instead use the trivial entropy bound. The payoff variation is at most $`2\delta\|g\|_\infty`$. Take suprema. The values are uniformly bounded.

The required inequalities are

```math
E(p)+\mathbb E_{pK}g\le af+br+V(p).
```

Indeed $`V(p)-E(p)`$ optimizes payoff minus weighted information costs. Public mixtures give convexity, and upward closure allows only nonpositive cost coefficients in a finite upper supporting functional. Separating the joint law and both costs simultaneously proves the conclusion from these inequalities. At fixed depth, at each split preserve the averaged input-request-output probabilities and two terminal conditional entropies. Carathéodory reduces to at most $`|\mathcal X||\mathcal S||\mathcal Z|+3`$ children with the same legal row or column conditionals. Repeat down the finite tree and at public mixing. The finite kernel parameter sets are compact and all relevant functions continuous. Adding the closed positive cost cone preserves closedness here.

[Ma and Ishwar v4, Definition 3 and Theorem 1](https://arxiv.org/pdf/0908.3512v4#page=10) give the least-majorant principle for function computation. Here each stochastic output law is tested **after averaging**. For instance let a requested fair bit be revealed with probability $\lambda$ and otherwise erased. Public activation of probability $\lambda$, followed on activation by announcing the request and revealing the bit only when requested, costs $`\rho\lambda`$ forward bits of information. Requiring the full stochastic channel at every requested leaf would force the input bit to be determined already, costing at least $\rho$ for every positive $\lambda$.

## One entropy budget

Let $`p_n`$ have the target request marginal $`l/n`$ and the conditionals of $p$ given the request. Start from independent pairs with this joint law, condition on the allowed request weight, and run the protocol. Intersect the marginal on words and outputs with the ideal one at the same prior by cellwise minimum. Retain the protocol conditionally on that marginal and normalize to $Q$. Its retained mass $\alpha$ is at least $\beta$. Write

```math
c=\log_2(1/\alpha),\qquad d=c+\log_2(n+1).
```

The divergence to the actual protocol is bounded by $c$. The weight has probability at least $`1/(n+1)`$ before conditioning because it is a binomial mode. Thus the divergence of the selected triple to $`(p_nK)^{\otimes n}`$ is at most $d$, as is the divergence of inputs and initial tapes from their original unconditioned product across sites and independent tapes. Only the pairs are independent across sites. The two inputs at one site may be dependent.

Let $`H_t`$ be public seed and path through turn $t$, ending at depth $m$ after padding. Use the common selected law throughout. For the forward information $F$ given $`S^n,H_0,R_B`$ and reverse information $R$ given $`X^n,H_0,R_A`$,

```math
F\le\min(b_f,(J_f+1)/\alpha),\qquad R\le\min(b_r,(J_r+1)/\alpha).
```

At a fixed receiver input and tapes its outgoing bits and stopping are determined by incoming bits and path, so the possible incoming paths are prefix-free. For the alternative bound augment the original transcript information by the retention flag, costing at most one bit. Conditional on retention the information contribution has weight $\alpha$. Correlation of inputs is allowed by taking the worst prior separately at every receiver input. Initial conditional entropy given the receiver data is at least the corresponding $n$ times one-site conditional entropy under $p$, up to $`o(n)`$. Expand in input order, apply Pinsker and the finite-alphabet modulus to the summed conditional divergences bounded by $d$. The reference conditioning marginals converge on average by the same divergence bound. Subtract $F,R$ respectively and drop the private tape for lower bounds on terminal block entropies given $`H_m`$ and the opposite input.

For a sharper accounting let $`D_{\rm in}`$ be divergence of the two words and public seed under $Q$ from the iid pair reference times the seed. Let $`\ell_t`$ be the block information in turn $t$ about the **other** input given the speaker's input and current public path, averaged over the path. Put $`o=I_Q(X^n;Z^n\mid S^n,H_m)`$. Then

```math
D_{\rm in}+\sum_t\ell_t+o\le d.
```

Apply the chain rule once to the selected inputs, seed, public messages and output, comparing to the actual law. Changing the reference input to the unconditioned iid law adds just the negative log weight probability. At each fixed path and pair of inputs the original tape restrictions separate by speaker. Hence its next kernel depends only on speaker input and that path. Likewise the final output kernel uses only Bob's input and the path. Each conditional divergence to these kernels dominates the corresponding selected information by averaging the selected kernel over the other input. No statement of tape independence is needed under $Q$ itself.

## Opposite-order conditioning and initialization

Set $`U_{it}=(H_t,X_{\lt i},S_{\gt i})`$ and $`u_{it}=\mathcal L_Q(X_i,S_i\mid U_{it})`$. The gap

```math
G_t=\sum_i H(X_i\mid S_i,U_{it})-H(X^n\mid S^n,H_t)
=\sum_i H(S_i\mid X_i,U_{it})-H(S^n\mid X^n,H_t)
```

is nonnegative by conditioning. To see equality, subtract the local entropies. The resulting increments replace $`S_i`$ by $`X_i`$ successively in the entropy of the mixed string, so they sum to the difference of the two block conditional entropies. This works also at each fixed public history. Replacing local entropies at time zero by cross entropies against the corresponding $`p_n`$ conditional gives $`G_0\le D_{\rm in}`$.

Write $`e_{it}`$ for the local information at turn $t$ about the nonspeaker coordinate given speaker coordinate and $`U_{it}`$. Using the second expression for Alice and the first for Bob gives $`G_t-G_{t+1}=\sum_i e_{it}-\ell_t`$. Adaptive order is handled at each public path before averaging. Adding all requests and all outputs to the final local conditionings shows

```math
\sum_{i,t} e_{it}+\sum_i I_Q(X_i;Z_i\mid S_i,U_{im})
\le G_0+\sum_t\ell_t+o\le d .
```

Thus replacing the terminal report by its average given $`S_i,U_{im}`$ costs $`O_g(\sqrt{nd})`$ in total payoff. The selected triple's divergence gives the same order of error in comparing the original total payoff to that for $`p_nK`$. Together with the directional entropy bounds and $`G_m\ge0`$, this yields

```math
\sum_i\mathbb E L(u_{im})\ge n(E(p)+\mathbb E_{pK}g)-aF-bR-o(n).
```

**Direct initialization on singular supports.** Suppose Alice starts. Replace each initial posterior $u$ by $`w=u_X p_n(S\mid X)`$. The summed mean divergence to these replacements equals the block conditional divergence for requests given inputs and seed minus $`G_0`$, at most $d$. By Pinsker the mean replacement TV vanishes. Their mean law tends to $p$, since the original mean law does by the initial divergence. Each replacement shares the same row conditionals, so Jensen gives mean initial value at most $`V(p)+o(1)`$ using the common continuity modulus twice. The same proof applies with columns for Bob and to the corresponding fixed-pattern values. This bypasses the need to identify the prior from conditional kernels. For example, when $`X=S`$ is fair and the weight is exactly half, the two opposite strings determine every missing pair. Each initial posterior has TV one half from the prior even though per-site divergence tends to zero. The parent's full-support argument and passage by continuity avoid this trap as well.

## A depth-independent charge

In one turn let $u,v$ be the current and next posteriors and $w$ the legal replacement using the changing speaker marginal and the old conditional. All three have current conditional expectation $u$. A zero cell stays zero almost surely. Put $`A=\|v-u\|_1`$, $`B=\|v-w\|_1`$. Then $`\|w-u\|_1\le A`$ and

```math
\sum_{i,t}\mathbb E A^2\le kn,\qquad
\sum_{i,t}\mathbb E B^2\le 2\ln(2)d,\qquad k=|\mathcal X||\mathcal S|.
```

The first follows from Euclidean martingale increments and the simplex norm. The second follows from Pinsker since the average divergence to $w$ is the wrong-direction information. At fixed depth the common continuity modulus already makes replacement in the backward recursion cost $`o(n)`$ in total. This proves the fixed-pattern bound.

For growing depths extend $V$ homogeneously, setting its value at zero to zero. On arrays of mass at most two it retains a square-root modulus in absolute sum distance. Indeed multiply the normalized error by the smaller mass and pay bounded value times the mass difference. Normalized TV is at most the absolute sum distance divided by that smaller mass. Concavity on each family extends by mass-weighted normalization. Average after independent positive cell multipliers with smooth densities supported within $\gamma$ of one. The result $`V_\gamma`$ retains both concavities since these multipliers commute with row or column scalings. It converges uniformly on subprobabilities and has the same type of modulus. Convolution in log coordinates makes it smooth inside each fixed face.

At first passage below $\tau$ delete a cell from evaluation permanently. Each site has at most $k$ such deletions including initialization. The total deletion cost is $`O(k\sqrt\tau)`$ per site. For each deleted cell its expected final mass on the deletion event equals its expected mass at deletion on that event, at most $\tau$ by optional sampling at bounded depth. Thus restoring all cells at the end costs $`O(\sqrt{k\tau})`$ in expectation. This covers regrowth on rare paths.

Through one update keep the old mask and denote masked arrays by primes. At $`u'`$ take the retained-face gradient $G$, or zero on the empty face. The legal $`w'`$ is a row or column scaling of $`u'`$. Concavity gives the supporting tangent bound extending to its boundary by continuity. Thus

```math
V_\gamma(v')-V_\gamma(u')\le G\cdot(v'-u')+
|V_\gamma(v')-V_\gamma(w')-G\cdot(v'-w')|.
```

The linear term has conditional mean zero. Normalize the remainder by a common finite constant depending only on the test, $\gamma,\tau$ and alphabet. Put $`t_0=\tau/2`$. For $`A\le t_0`$ the normalized bound is $AB$ by the Hessian estimate along the segment at distance at most $A$ from $`u'`$, with live entries at least $`t_0`$. Otherwise use $`\sqrt B`$ by the modulus and bounded gradient at $`u'`$.

For **any** $`h\gt0`$ both cases are bounded by

```math
hA^2+\left((4h)^{-1}+(ht_0^2)^{-3}\right)B^2 .
```

Use Young's inequality in the small case. In the large case either $`\sqrt B\le ht_0^2`$ or $`\sqrt B\le B^2/(ht_0^2)^3`$. [Lean](i20-check-envelope.lean) verifies this charge. Sum and divide by $n$, then send $n$ to infinity at fixed parameters and $h$ to zero. No depth multiplier appears. Telescope, restore deleted entries, and send $\tau$ then $\gamma$ to zero. This proves the upper bound $`V(p)+o(1)`$ on the terminal average and hence the support inequalities. This argument uses finite depths with no uniform cap across lengths. It does not cover private uncharged stopping signals.

## Adverse checks

[Python](i20-check-envelope.py) checks the diagonal initialization above and two further controls.

* At two fair binary sites Bob requests one. Alice sends the two input bits masked with her two private fair bits. Bob flips the selected message bit with probability $e$ on his own tape. Retaining the noiseless target has probability one half. For $`e=1/8`$ the selected message leaks about 0.2282 bits about the request given the input and the output has residual dependence about 0.5436 bits given the request and transcript. Both fit inside the same one-bit change of measure. At $`e=2^{-32}`$ the first approaches half a bit. The information numbers use exact probability masses with floating logarithms.
* To stress the depth bound, set $`c=2^{-k}, h=c^2`$ and run a fair walk of step $h$ from one half stopped at one quarter or three quarters. Use posterior entries $`(x/2+c(x-1/2),x/2-c(x-1/2),(1-x)/2,(1-x)/2)`$ at walk coordinate $x$. For a row split comparison $`A=2h`$ and $`B=ch/x`$. Mean absorption time is $`M=1/(16h^2)`$ by the interval exit recurrence, maximal at the start. Truncating at $`4M`$ leaves mean duration at least $`3M/4`$ by Markov and the residual mean bound. Hence expected summed $B$ is at least $`1/(16c)`$ while summed expected $`B^2`$ is at most $`c^2`$. At $`k=32`$ this gives $`2^{28}`$ and $`2^{-64}`$ with finite depth $`2^{126}`$. These are exact formula checks for a local martingale, without assuming it arises from a communication protocol.

The parent Python and Lean replays passed. `EnvelopeReview.turn` reports `propext`, `Classical.choice` and `Quot.sound`. The entropy, separation, compactness and smooth approximation arguments are handwritten. No universal coding implication or priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-envelope.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-envelope.lean)
```
