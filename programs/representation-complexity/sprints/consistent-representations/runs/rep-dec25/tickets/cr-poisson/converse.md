# One test before and after disclosure

MIX · cr-poisson · rep-dec25 · [partition obligation](../../../../../../OBLIGATIONS.md) · candidate hand proof

## Experiment and units

Use the [reviewed timing experiment](../cr-timing/review.md#claim-checked) at `c876a5e045a36312e5b3babd6e7d37ccbe11e6e7`. The $n$ site masses are nonnegative, at most $`n^{-1/2}`$, and sum to one. Damping $`\gamma_i\in[1,2]`$ and efficiency $`\eta_i\in[1/2,3/4]`$ are fixed, unknown and arbitrary. Suppress the site index in

```math
 q_t=\eta (1-Z(t))/2,\qquad
 Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0,\qquad Z(0)=1,\quad Z'(0)=0 .
```

Choose any bipartition and integer $`1\le t\le T`$, paying $t$ once. In each pool $A$ observe a **fresh Poisson count** with mean $`\mu=\sum_{i\in A} q_{i,t}`$, independently between the two pools. Allow arbitrary feedback and stopping, free independent randomness, storage and joint decoding. The partition to be queried has $d$ cells with sizes differing by at most one. It may depend on the input, independently of the experiment randomness given the input. For every input and partition, require error at most $`\varepsilon`$ simultaneously on all unions with probability at least two thirds. Throughout,

```math
 d=10j,\quad 1\le j\le n/40960,\qquad
 3\le T\le n,\qquad 0\lt\varepsilon\le 1/4096
```

with integer $`j,T`$, fixed tolerance, and sufficiently large $n$. Let $E$ and $B$ be infimal worst expected total duration with disclosure before the first and after the last shot, respectively. More generally, a blind stopping rule may request disclosure mid-experiment. Let $`x,y`$ bound worst expected duration before and **additional** duration after disclosure. These bounds need not have a common maximizing input. Define

```math
 B_0=d n^3/T^2,\qquad H=d n^2/T,\qquad L=d^2 n^2/T^2 .
```

I obtain, for absolute positive constants,

```math
 B\ge c B_0,\qquad E\ge c\max(H,L),\qquad x\le c B_0\ \Longrightarrow\space
 y\ge c'\max\{L,H^2/(H+x)\}. \qquad (1)
```

The proof works for a wider condition on the **actual pool laws**. On the comparisons below at positive comparable means $`\mu,\nu`$, suppose the divergence in nats obeys

```math
 D(P_\mu\Vert P_\nu)\le C(\mu-\nu)^2/\nu . \qquad (2)
```

Identical zero means cost zero. In particular (2) requires identical laws when the means match in these comparisons. For Poisson counts the divergence is $`\mu\log(\mu/\nu)-\mu+\nu`$ and (2) follows from $`\log s\le s-1`$ with $`C=1`$. No bound on the count or the pointwise likelihood ratio follows or is required.

## Fourteen positions per hidden orientation

Combine [the seven-site comparison](../cr-timing/lower.md#different-masses-with-equal-expected-counts) at the timing revision with the swap device of [the disclosure report](../../reports/2026-12-26-043558-disclosure.md) at `ff7efeac1650a2ff5dcf333f3ad51e184febea98` and [cr-prefix](../cr-prefix/lower.md#the-same-hidden-variables-through-disclosure) at `2d92bf5c04abe4c683dd634ecc43c1cff679d7fe`. The physical units here are those of the seven-site test.

Take $`g=d/2`$ logical cell pairs with independent fair signs $`\sigma_j`$. Each has $`b=\lfloor n/(7d)\rfloor`$ physical pairs of seven-site blocks. In each block select an independent uniform four-subset. Write $S$ for these choices. One fair independent swap $`W_{jl}`$ per pair of blocks determines which physical block goes to the first cell. Pad each cell to its assigned balanced size with zeros. This fits since $`7b\le\lfloor n/d\rfloor`$. Damping is $`3/2`$ throughout. Use efficiency $`1/2`$ on zeros. Set $`a=2/(119db)`$. The sign chooses whether the first cell has type A or B, the second taking the opposite type.

| Positions | Type A, mass and efficiency | Type B, mass and efficiency | Score |
|---|---|---|---|
| Selected four | $`(9a,1/2)`$ | $`(8a,9/16)`$ | $3$ |
| Remaining three | $`(8a,3/4)`$ | $`(9a,2/3)`$ | $`-4`$ |

Block totals are $`60a,59a`$. Total mass is one and $`a\asymp1/n`$, so the cap holds. Orientations $`\xi_{jl}=\sigma_j\oplus W_{jl}`$ encode the type order on the physical blocks. They are independent fair bits, independently of $S$. The partition is determined by $W$ and can reveal it in the proof. Sampling this world first and then using independent experimental coins respects the partition condition.

At $`v=t/n`$ every active $`q_t\asymp v`$. Also $`q_t=\eta p c_t(\gamma)+O(v^2)`$ there with $`c_t=2\int_0^t(t-s)e^{-\gamma s}\,ds\asymp t`$. Indeed the [integrated equation](../cr-late/exposure.md#physical-experiment) at `e5bcd2f8108c159c16ca6eefec19f525bdfbf503` gives this expansion. In its positive kernel integral, $Z$ lies between one and a positive absolute constant since the slow rate is $`O(1/n)`$ and $`t\le n`$. Replacing it by one costs $`O(v^2)`$ in the response. Reversing a type preserves $`\eta p`$ positionwise. The sum of efficiencies at mass $`9a`$ is two and at $`8a`$ is $`9/4`$ in either type. Hence a **whole block has identical Poisson law** at both endpoints for every duration, and its two individual changes are a common $`O(v^2)`$ multiple of the two scores.

## Three pool comparisons

For a pool containing $k$ active positions, write $`k_j`$ for how many belong to cell pair $j$, $`w_j=k_j/k`$, and $`V_j`$ for their summed scores, negating in the second logical cell. Zero terms are omitted. Both compared means are comparable to $`kv`$. The same pool at a common history obeys the following bounds.

| Change | Size of mean difference | Upper bound on KL |
|---|---|---|
| Replace one physical orientation | $`O(v^2)`$ | $`C v^3/k`$ |
| Replace one selected subset within a block | $`O(v)`$ | $`C v/k`$ |
| Reverse sign $j$ with $`S,W`$ fixed | $`O(v^2)\lvert V_j\rvert`$ | $`C v^3 V_j^2/k`$ |

The first two changes touch at most fourteen positions. The last entry also gives $`C v^3 k_j^2/k`$ by absolute values. For squared Hellinger distance $`h^2(P,Q)=\sum(\sqrt P-\sqrt Q)^2`$ the same upper bounds hold since $`h^2\le D(P\Vert Q)`$. In particular a zero score gives **zero** cost. For sums of unequal Bernoulli bits an equal mean alone does not yield this last conclusion. That channel required the [second-deletion remainder](../cr-timing/lower.md#controlling-a-whole-count-law). Independence lets us add the two pool bounds.

## Information through the blind prefix

Fix all independent coins, including decoder coins, then integrate the inequalities over them. Use a finite shot horizon with padding after stopping and count unfinished runs as failures. At a truncated blind horizon we may disclose the partition to the test there. The transcript for a fixed tape is countable. All inequalities sum over its full support. In particular for independent finite coordinates $`U_i`$, information about their vector from a record is at most the sum of the informations about each given all the others, by the entropy chain rule. Each is bounded by the expected record KL to an independent replacement of that coordinate by convexity in the reference. The sequential KL chain rule evaluates **every** such bound on the original histories. Choices of masks, durations and stopping at a common prefix agree. This reasoning uses finite information about the hidden coordinates and nonnegative conditional KLs, and applies to unbounded Poisson counts.

Write $X$ for the blind prefix including its stopping decision. Conditional on $S$, the likelihood only depends on physical orientations. Thus, with subscript $j$ denoting all blocks of that pair,

```math
 \begin{aligned}
 I(\sigma_j;X\mid W,S,\sigma_{-j})
 &\le I(\sigma_j,W_j;X\mid W_{-j},S,\sigma_{-j})\\[0pt]
 &= I(\xi_j;X\mid \xi_{-j},S).
 \end{aligned}
```

Conditional on the other signs and swaps, the other orientations are fixed, the new ones still uniform, and the remaining latent variables do not affect the likelihood. This gives the equality. Upper bound the sum on the right by the single-orientation replacement calculation just described. At most $k$ physical block pairs touch a pool. The first KL bound therefore costs $`Cv^3`$ per shot, so the information sum is at most $`C T^2 x/n^3`$ after averaging tapes.

Compare fair neighboring signs, retaining $`S,W`$ and the other signs in the **test**. By the triangle inequality for $h$ through the fair mixture and $`h^2\le D`$, squared distance is at most four times the binary information. Averaging over the reversed pair and all hidden choices, we get mean squared distance through disclosure at most $`C x/B_0`$. This step uses blindness of all prefix decisions, including when to request disclosure.

## Selection and concentrated spending after disclosure

Let $`\overline h^2`$ refer to the same comparison of complete records. At a common node of the policy tree the loss of affinity is the geometric mean of endpoint visit probabilities times the local affinity loss. Bound by the arithmetic mean and relabel the second endpoint when averaging over signs. Thus a local squared-distance bound can be averaged under the true histories. Since $`\sum_j k_j^2/k\le14 b`$, the absolute-value estimate yields

```math
 \overline h^2\le C(x/B_0+y/L). \qquad (3)
```

For the other bound let $`R_0`$ be the full **observable** record excluding $S$, and fix signs, swaps and tape. By the second KL estimate, at most $k$ affected blocks per pool and initial independence, after averaging these fixed variables

```math
 I(S;R_{0}\mid \sigma,W,\mathrm{tape})\le C(x+y)/n .
```

For comparing sign $j$ only, charge a post-disclosure shot by the sum over pools of $`t w_j`$. Keep it up to but excluding the first shot taking the charge over $R$. On each first-excess subtree charge at most the sum of the two endpoint visit probabilities for the **entire remainder**. These nodes are disjoint for each comparison. Since charges sum over pairs to at most twice the post-disclosure duration, their averaged cost is at most $`4y/(gR)`$. This is an accounting device for testing. No policy is required to follow quotas.

For each fixed full record and fixed swaps, under a fresh prior draw of the assignments in pair $j$ the score in any selected occurrence is a sum of independent centered block contributions. Each block's range is at most seven times the number of its chosen positions, with at most seven such positions. Hoeffding and tail integration give $`\mathbb E_{\rm prior}\exp(V_j^2/(C k_j))\le 3`$. Thus at that record the posterior expectation of $`V_j^2/k_j`$ is at most $`C(\log 3+D_j)`$, where $`D_j`$ is the marginal posterior divergence from the prior for that pair, at fixed signs, swaps and tape. This follows by Jensen applied to the exponential times the prior-to-posterior density ratio. The sum of expected $`D_j`$ is at most the information about $S$ by independent priors. Fixing the full record fixes which terms were kept. Their total charge per pair is at most $R$. Applying the last KL bound in the table gives

```math
 \begin{aligned}
 \overline h^2
 &\le C x/B_0+4y/(gR)
 + C T^2 R\,n^{-3}\big(1+(x+y)/(gn)\big)\\[0pt]
 &\le 4/K+C_K\big((x+y)/B_0+y(x+y)/H^2\big)
 \quad (R=K y/g). \qquad (4)
 \end{aligned}
```

At $`y=0`$ use the blind term alone. Countable sums of affinity losses and charges are nonnegative. Bounds (3)–(4) are uniform in the horizon. Finite expected duration gives almost sure termination and vanishing probability of an unfinished run by Markov. Equivalently one may use the testing inequality at each finite horizon and take its limit.

## From records to joint answers

Two sign vectors differing on fraction $f$ of pairs give cell vectors separated by $`f/119`$ in maximum union distance. Indeed each swapped pair has a positive difference $`ba=2/(119d)`$ in one cell, and all positive cells may be selected together. Nearest-list decoding in the supremum distance to the reported union answers makes at most $`238\varepsilon`$ fractional sign errors on success, even for inconsistent reports. Its expected fraction is at most $`1/3+238/4096\lt7/16`$ in the limit. But $`\overline h^2\le1/64`$ forces mean neighbor TV at most $`1/8`$, giving at least $`7/16`$ error by fair binary testing even with the extra test information.

Take $K$ large and $`x/B_0`$ sufficiently small. Then (3) requires $`y\gtrsim L`$ and (4) requires $`y(dn+x+y)\gtrsim H^2`$ since $`H^2/B_0=dn`$. Use $`dn\le H`$ and split at $`y=H`$ to get (1). At $`x=0`$ this gives the early bound. At $`y=0`$ the blind estimate requires $`x\gtrsim B_0`$.
