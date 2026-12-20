# Decoder-only observations give additive seed thresholds at the transitive endpoint

**COINS · i20-coins-privateproduct · 20 December 2026.** For two independent input-transitive experiments, the least external shared seed rates at minimum communication **add** when only Bob sees the side observations. Both the message and seed are operational prices. More generally the two successive minima add at any fixed independent pair of input priors. A conditional information identity explains why the [strict two-site improvement](i20-coins-seed-region.md) at `8f3c7999a` does not contradict this theorem.

## Model and prerequisite

For each factor $i$ use a finite experiment $`A_i(y_i\mid x_i)`$ and target $`B_i(z_i\mid x_i)`$. In their product the input pairs are unrestricted and both channels are products conditional on the input. Across time repeat the product independently. Alice sees only the input word. Bob alone sees the actual observation word. They have independent private coins and an independent uniform shared seed. Alice sends one fixed-length message without feedback. Bob emits a single reusable report before any questions. Require vanishing maximum row TV of its law after averaging observations and coins. There is no required coupling of the report to the observation. Both budgets count bits per site (per pair for a product), allowing sublinear overhead.

The prerequisite is [the decoder-only endpoint theorem](i20-coins-regular-endpoint.md) at `d8c40627c`. At a fixed independent and identically distributed input prior $`\pi`$ on a single experiment, use a finite auxiliary drawn before the observation and a decoder with joint law

```math
\pi(x)P(u\mid x)A(y\mid x)V(z\mid u,y),\qquad \mathcal L(Z\mid X=x)=B_x
```

on each supported input. Write

```math
a=I(X;U\mid Y),\qquad c=I(Z;U\mid X),\qquad r(\pi)=\min a,\qquad s(\pi)=\min_{a=r(\pi)} c .
```

That theorem identifies $`r,s`$ with the minimum message rate and the minimum seed rate there for vanishing **mean** row TV at that prior. It also proves that for an input-transitive experiment the uniform-prior pair gives the exact **worst-input** operational endpoint. Input transitivity means a finite group preserving the simultaneous channel entries on state, observation and report labels acts transitively on the states. The product has this property under the product group. The endpoint result uses the prior-component and independent observation splice argument for the converse, and [the paid one-way coding theorem](i20-coins-conversion.md) at `e42652db9` for attainment. We do not assume the one-letter region is optimal away from this endpoint.

## Two ways to supply the other coordinate

Take the product prior $`\pi_1\otimes\pi_2`$ and any exact single-site product witness $U$. It may correlate both inputs in its encoder and use both observations jointly in its decoder. Denote the product charges by $a,c$. For $`\{i,j\}=\{1,2\}`$ use the two auxiliaries

```math
V_i=(U,Y_j),\qquad W_i=(U,X_j),\qquad D=I(X_1;X_2\mid U,Y_1,Y_2).
```

Both are legal individual witnesses. Given the actual input $`X_i`$ the hypothetical encoder can draw a dummy $`X_j\sim\pi_j`$ and draw $U$ with the product encoder. For $`V_i`$ it also draws the other observation by its channel. For $`W_i`$ it leaves that draw to the hypothetical decoder, which has the dummy input. In both cases the decoder runs the joint kernel and keeps report $i$. Both reproduce the original input-report margin of factor $i$ and are independent of its actual observation given its input. In particular no actual side letter is communicated back to Alice.

Write $`a_i(V_i),a_i(W_i),c_i(W_i)`$ for the corresponding individual information charges. We have exact identities

```math
\boxed{ \begin{aligned} a&=a_1(V_1)+a_2(V_2)+D,\\ a_i(W_i)&=a_i(V_i)+D,\\ c&=c_1(W_1)+c_2(W_2)+I(Z_1;Z_2\mid U,X_1,X_2). \end{aligned}} \qquad (1)
```

For the first equality, expand $`H(X_1,X_2\mid Y_1,Y_2)`$ using independent input-observation pairs, then subtract the joint conditional entropy given $U$ as well. The difference between the two single conditional entropies and their joint one is $D$.

For the second equality the key relation is

```math
H(X_i\mid U,X_j,Y_i)=H(X_i\mid U,X_j,Y_i,Y_j),
```

because $`Y_j`$ is drawn independently through its own row once $`X_j`$ is known. Thus changing from the other observation to the other input costs exactly $D$.

Finally $`H(Z_1,Z_2\mid X_1,X_2)`$ is the sum of the two single conditional entropies by the product target. For $`W_i`$, the conditional entropy subtracted in $`c_i`$ is exactly $`H(Z_i\mid U,X_1,X_2)`$. This retains **all** the randomness coming from the other observation, since it was simulated at the decoder. Subtracting gives the last equality of (1). Using $`V_i`$ here could wrongly remove that randomness.

## Consequences

**Theorem.** At independent priors the operational fixed-prior endpoints satisfy

```math
r(\pi_1\otimes\pi_2)=r(\pi_1)+r(\pi_2),\qquad s(\pi_1\otimes\pi_2)=s(\pi_1)+s(\pi_2).
```

Indeed the first identity of (1) gives the wire lower bound. Take independent minimizing auxiliaries and decoders for attainment. At minimum product wire, $`D=0`$ and both $`a_i(V_i)=r(\pi_i)`$ since all three gaps are nonnegative. The second identity gives $`a_i(W_i)=r(\pi_i)`$ as well. Now the last identity forces $`c\ge s(\pi_1)+s(\pi_2)`$. Independent endpoint choices achieve equality. All minima exist by the cardinality reduction of the prerequisite.

At minimum wire **and** seed, every optimizing product witness therefore has inputs conditionally independent given the auxiliary and observations, and reports conditionally independent given the auxiliary and inputs. Both $`W_i`$ attain their individual seed minima. These are statements about the auxiliary witness. They need not imply that the original joint decoder processes the two observation words separately.

For input-transitive factors take independent uniform priors. The prerequisite now proves the two equalities for worst-input operational rates, including against long codes, stochastic encoders and arbitrary observation mixing. Independent codes can use one concatenated message and disjoint seed fields, with product TV at most the sum of the errors. This proves attainment directly too. Iteration gives additivity for any finite product of transitive factors.

A sufficient condition beyond symmetry is that each factor has **some** prior attaining its worst-case message rate and, at that prior's endpoint, its worst-case seed threshold. Their product prior gives the same lower bound by the fixed-prior theorem. The worst-case wire rates add by [the general wire result](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed), and independent protocols give the upper bound. The condition cannot simply be dropped, as [the positive binary no-observation examples](i20-coins-noside.md) at `46f4a7e7c` show.

**Away from the minimum.** If the product witness has wire excess $`\delta=a-r(\pi_1)-r(\pi_2)`$, each $`a_i(W_i)\le r(\pi_i)+\delta`$ and $`D\le\delta`$. But the **sum** of these wire charges is $`a+D`$. In particular one must account for the extra $D$ before attempting to prove a direct sum elsewhere. As a control use the noisy sign product from [the six-state pair construction](i20-coins-seed-region.md#a-pair-of-sites). Each independent uniform sign is revealed as part of the full state with probability one half. The auxiliary is the sign product through crossover $`2/5`$. With $`l=1-h_2(2/5)`$, one has

```math
D=l/4,\qquad a=3l/4,\qquad a_i(V_i)=l/4,\qquad a_i(W_i)=l/2 .
```

Only the double blank contributes to the conditional input dependence, and all patterns except the double reveal contribute $l$ to the wire charge. The positive difference is consistent with a joint gain away from the endpoint. In the [both-informed experiment](i20-coins-product.md) at `c51f15830`, the transitive endpoint adds by a different scalar optimization argument. Here it is essential to the second equality of (1) that the encoder does not see the observations.

## Two controls on the observation law

**Positive rows.** Take $`d\ge3`$ labels, target a uniformly different letter, and let the observation copy the input with probability $`1-\eta`$ and otherwise draw uniformly from all $d$ letters, where $`0\lt \eta\le1`$. Write $`h_A(v)=H_v(X\mid Y)`$ and $`u_k`$ for a prior uniform on any $k$ labels. The endpoint is

```math
r=h_A(u_d)-h_A(u_{d-1}),\qquad s=\log_2(d-1).
```

For each auxiliary the supported inputs and possible reports form a rectangle of allowed pairs, since all observations have positive probability at every supported input. Thus the posterior before observing $Y$ is supported on at most $`d-1`$ letters. The function $`h_A`$ is strictly concave here. At every observation, unequal priors yield unequal posteriors by positivity, so strict concavity of posterior entropy survives averaging. Symmetry then gives the maximum among the permitted supports at $`u_{d-1}`$ alone up to relabeling. Choose a uniform excluded label different from the input as the auxiliary to attain that maximum in every posterior. Equality at minimum wire forces exactly one possible report at each used auxiliary, giving the seed price. In particular the product of such three- and four-label experiments needs $`\log_2 6`$ seed bits at its minimum wire for any two positive noise levels. This is consistent with the [positive observation rectangle bound](i20-coins-regular-support.md) at `0d4159ffd`.

**Two erasure experiments.** Keep the uniform exclusion target. Now independently reveal the label except for a blank of probability $`q\in(0,1]`$. Under uniform input a blank makes every input in the auxiliary support possible. Thus every used auxiliary again excludes at least one label, and

```math
a=q I(X;U)\ge q\log_2(d/(d-1)).
```

Equality requires the posterior at each used auxiliary to be uniform on $`d-1`$ labels. Let the missing label be $L$. On a blank the report is forced to equal $L$, so given $`X,U`$ this label has mass at least $q$. For $`q\ge1/(d-1)`$ the report entropy is at most $`h_2(q)+(1-q)\log_2(d-2)`$. This follows by maximizing entropy at fixed mass on $L$ and using monotonicity above the uniform mass. Equality holds by taking $L$ uniform different from the state, using it on a blank, and on a reveal choosing uniformly outside the state and $L$. This yields the correct target. Thus the endpoint is

```math
r=q\log_2(d/(d-1)),\qquad s=\log_2(d-1)-h_2(q)-(1-q)\log_2(d-2).
```

For $`q\lt 1/(d-1)`$ the same wire holds with zero seed. On reveals choose $L$ with probability $`(1/(d-1)-q)/(1-q)`$ and otherwise a uniform remaining allowed label. This makes the conditional report uniform even given $`X,U`$.

Take the two distinct experiments $`(d,q)=(4,2/3),(5,3/4)`$. Each has every separately requested event free because the reveal probability equals the range bound $`1/(d-1)`$ on event probabilities. Choose the common blank contribution to leave only the reveal mass needed at each state. Threshold averaging and lifting successive arguments give the same promise on the product and its words. At minimum wire the product needs exactly

```math
R=\tfrac23\log_2(4/3)+\tfrac34\log_2(5/4),\qquad S=\tfrac13+\tfrac12\log_2 3 .
```

Both seed terms are positive. Using the erasure randomness from one experiment to alter the other's reports cannot lower their sum.

## Checks and scope

[Python](i20-coins-privateproduct.py) verifies the entropy identities by exact exponentiation on finite laws, including hidden cross-observation rules and positive conditional input dependence, and enumerates the two erasure kernels. [Lean](i20-coins-privateproduct.lean) checks `HiddenProduct.wire`, `endpoint`, `seed` and `slack` using `propext`, `Classical.choice` and `Quot.sound`. The operational conclusion uses the handwritten fixed-prior endpoint proof. The checks do not formalize that prerequisite. Independent verification and priority remain open. No direct sum claim is made for fixed nonvanishing error or away from minimum communication.

```sh
python3.13 -B metrics/information-dec20/i20-coins-privateproduct.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-privateproduct.lean)
```
