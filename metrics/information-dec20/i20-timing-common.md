# Selective refinement defeats a common membership kernel

TIMING · `i20-timing-common` · 20 December 2026 · start `a8d5aa632`

**A single first kernel across joint priors is sufficient but can be too restrictive.** One Bob word followed by one Alice word achieves reverse rate $`0.52`$ and forward rate $1130$ with exponentially small worst-pair TV. A common first kernel at the same forward rate requires more than $`0.527`$ in reverse. This holds even with separate continuations for the different priors and a small error allowance in each requested row.

## The test

Use [the coordinate model](i20-timing-universal.md#setting-and-precise-hypothesis) at `d8528aa56` with exactly two messages, Bob first, unlimited independent shared seed and independent private randomness. Alice has an arbitrary word $`x^n`$ on a fixed finite alphabet. Bob has any binary membership vector $`s^n`$ of fixed weight $`l_n`$ with $`l_n/n\to\rho`$. He has no other observation. Require the product of channel $B$ on requested positions and dummies elsewhere, in joint TV after averaging coins for each word pair. Count all bits including headers in the respective worst-path rates $`r,f`$, with sublinear overhead. Logs are base two and $h$ is binary entropy.

For each joint prior $P$ of $`X,S`$ of membership mean $`\rho`$, consider

```math
 P(x,s) K_s(u) L_P(v\mid x,u) D_P(z\mid s,u,v).
```

Require the target rows after averaging the auxiliaries. The proposed criterion asks for **one** finite $K$ such that each prior has its own continuation with

```math
 I(S;U\mid X)\le r,\qquad I(X;V\mid S,U)\le f.
 \qquad (1)
```

Allow arbitrarily small rate slack. The [fixed-error converse](i20-synth-firstturn.md#model-and-statement) at `87c6e85f3` requires these prices with a possibly different $K$ at each prior. For [transitive channels](i20-timing-tworegion.md) at `a8d5aa632` the uniform independent prior alone suffices. [The earlier two-type obstruction](i20-timing-universal.md) separates per-prior tests from universal coding. Here we separate universal coding from the common-kernel test in the other direction.

### What a common kernel gives

It suffices to check full-support priors. On request, fold the local decoder into Alice's second channel $`W_u(z\mid x)`$ by sampling the potential requested answer given $`x,u`$. Bob can ignore it off requests. This preserves the report and can only decrease the second information. Thus the row constraint is $`\sum_u K_1(u)W_u=B`$. Write $`\pi_s=P_{X\mid S=s}`$. The forward cost becomes

```math
 \sum_{s,u}P_S(s)K_s(u)I_{\pi_s}(W_u).
 \qquad (2)
```

The largest reverse price for fixed $K$ is $`I(S;U)`$, attained under independence. With fixed $K$, even one continuation suffices up to slack if each prior has one. Indeed the forward cost is concave in the pair of conditional input distributions and convex in the feasible channel tuple. For a finite net of priors, if no mixture of continuations meets all bounds up to positive slack, separation gives nonnegative weights summing to one for which every continuation exceeds the bound on average. By concavity this contradicts the premise at the weighted average prior. Mix the continuations, then use uniform continuity to pass from the net to all priors. This continuity is independent of auxiliary size by expressing (2) as the conditional entropy reduction of the fixed alphabet $X$ given $`S,U`$.

The same argument **on independent priors only** permits even the first kernel to vary initially. Each such witness has $`I(S;U)\le r`$. Mix witnesses publicly, including the choice in $U$, to preserve this bound and average the cost vectors. The averaged prior still has independence. Thus per-prior tests over independent priors alone give a common witness on that restricted set, up to slack. The correlated priors below matter.

For completeness, a common witness for all priors yields a same-turn protocol. Bob uses the shared clock rule below to send $`U^n`$ with sender kernel $`K_{s_i}`$ and receiver proposal the marginal of $U$. The iid-letter reference mean log ratio depends on the word pair only through the membership weight and tends to $`I(S;U)`$. Alice uses fresh clocks for the potential output word with sender channels $`W_{u_i}`$. For receiver proposals use their output marginals given $`s,u`$ under a center prior, slightly mixed with a positive uniform distribution. The expected log ratio at the center is at most (2) plus arbitrarily small slack. With proposals fixed this expectation is affine in the joint type and bounded. A finite set of neighborhoods thus suffices by compactness. Bob includes in his first word the memberships at $`\lceil\sqrt n\rceil`$ independent public sample positions. Alice estimates the joint type and includes the selected proposal index in her reply. Choose smaller covering neighborhoods with closures inside the coding ones, so a uniformly accurate estimate suffices. The sample is independent of both races. Its error tends uniformly to zero by bounded variance, and both races have vanishing error with positive slack. This uses two words with no prior type exchange.

## A channel that bypasses (1)

Set $`\rho=1/2`$. A short input contains 1,000 bits and its requested report is that labeled input deterministically. A long input contains 8,192,000 bits. Its requested report reveals the labeled input with probability $`t=1/4096`$, otherwise a blank. The two alphabets are disjoint, finite and fixed. On a long request the expected revealed payload is 2,000 bits.

Use two nested marks $`H\le Y`$ for short inputs and one independent flag $G$ given membership for long inputs. Bob draws the following laws independently by coordinate.

| Membership | Coarse mark $Y$ | Refined mark $H$ | Long flag $G$ |
|---|---|---|---|
| $1$ | $1$ | $1$ | Bernoulli $t$ |
| $0$ | Fair bit | Fair bit if $`Y=1`$, else zero | $0$ |

Bob sends three labels **together in one word**, for $Y$, then $H$ conditional on $Y$, and for $G$. The second encoding uses his own true first draw, with no reply or acknowledgement. Alice always decodes $Y,G$. She decodes $H$ only if the coarse reply would be too long.

### Shared clock rule

Compare the [selective decoding idea](i20-synth-feedback.md) at `f50485e77` for a different observation model and [Li and Anantharam, v2, Theorem 3, proof step (a)](https://arxiv.org/pdf/1812.03616v2#page=5) for conditional agreement. Here we need agreement at each fixed word pair with a deliberately chosen proposal that can differ from the true posterior. The [finite race](i20-value-feedback.md#general-finite-test) works as follows.

For a sender word distribution $P$ and receiver proposal $D$ share independent mean-one exponential clocks for each possible word and each of $M$ labels. Minimize clock divided by $P$ at the sender, transmit the winning label and minimize within it using $D$ at the receiver. Ignore zero denominators. The winning word $v$ has law $P$. Conditional on that word and label, the minimum divided clock has mean $`1/M`$. Given its value $u$, other clocks have independent exponential residuals above their sender thresholds. A union bound over the receiver's competing words gives conditional failure at most $`uP(v)/D(v)`$, so after integration it is bounded by

```math
 \min\{1,P(v)/(M D(v))\}.
```

For product distributions at fixed input and membership words the log ratio is a sum of independent bounded random variables on the ideal support. This includes the refinement if we use the true $Y$ to evaluate it. When the mean per site is uniformly below the label rate, Hoeffding at half the gap and the clock bound give exponentially small error. Use independent clocks for each label family. Finite shared uniform bits suffice to exponential accuracy by rounding the distribution on induced finite deterministic strategies.

### Reply length and decision

Alice sends a type bit and a payload-presence bit per coordinate followed by the chosen payloads in order, padded to the fixed budget. She sends a short payload if its chosen mark is one, and a long payload if its $G$ flag is one. She first tries the coarse marks. If they exceed the budget she uses the refinement throughout. On overflow even then she gives a fixed fallback. Bob reads the short requested payloads, and on long requests uses his own $G$ flag for reveal versus blank.

For a fixed pair, let $`\alpha,\gamma`$ be the proportions of short inputs respectively on requests and nonrequests. At density half the ideal mean reply length per site using a short mark of false-positive probability $d$ is

```math
 2+\tfrac12[1000\alpha+2000(1-\alpha)+1000d\gamma].
 \qquad (3)
```

At $`d=1/4`$ this is at most $1127$ everywhere. At $`d=1/2`$ the same bound holds whenever $`\gamma\le1/2+2\alpha`$. At actual weights it changes by a uniform $`o(1)`$ because the alphabet is fixed. Hoeffding therefore bounds overflow at rate $1130$ exponentially in $n$ on each indicated domain.

### Bob's full communication cost

Use the following receiver proposals and reverse bit rates, rounding each label length up. The proposals are fixed in advance with no estimate of the type.

| Label | Proposal for a one at that site | Rate |
|---|---|---|
| Coarse $Y$ | $`3/4`$ | $`0.315`$ |
| Refinement $H$ | Zero if $`Y=0`$. Otherwise $`7/10`$ for short, $`9/10`$ for long | $`0.200`$ |
| Long $G$ | $`1/8192`$ | $`0.005`$ |

For a mark certain on requests with false-positive probability $d$, put

```math
 E(d)=h((1+d)/2)-h(d)/2 .
```

At density half the mean log ratio is $`E(1/2)\lt0.312`$ for $Y$, and at most $`h(1/8192)\lt0.002`$ for $G$. Write $`P_a=7/10`$ and $`P_b=9/10`$. At the refinement stage put $`D(p)=-\tfrac12\log_2(4p(1-p))`$, the divergence of a fair bit from a Bernoulli of mean $p$. On a nonrequest the refinement needs encoding only when $`Y=1`$. The mean log ratio per site is

```math
 \frac12\left[\alpha\log_2(1/P_a)+(1-\alpha)\log_2(1/P_b)\right]
 +\frac14\left[\gamma D(P_a)+(1-\gamma)D(P_b)\right].
 \qquad (4)
```

On $`\gamma\ge1/2+2\alpha`$ the vertices in $`(\alpha,\gamma)`$ are $`(0,1/2),(0,1),(1/4,1)`$. The respective values of (4) are below $`0.184,0.108,0.153`$ by direct rational power comparisons. Affinity gives a uniform bound below $`0.200`$ over the triangle. Again changing the density to $`l_n/n`$ costs only $`o(1)`$.

In the first domain charge errors in $Y,G$ and overflow of the ideal coarse reply. In the second domain additionally require the ideal-history refinement decoding to succeed and charge overflow of the refined reply, allowing arbitrary coarse overflow. These are unconditional bounds for a fixed pair. We never condition the refinement analysis on the decision to use it. Both marks retain every requested short input. On success the requested long answers use the same ideal draw of $G$ regardless of the branch. Consequently the protocol couples to the desired product report with exponentially small error uniformly over pairs, even though the reply choice can depend on $G$.

The total reverse rate is $`0.520`$. All rates count fixed words on every path. At any fixed TV allowance $`0\lt\varepsilon\lt1`$, independent public activation of probability tending to $`1-\varepsilon`$ from above, with fixed padded inactive words, attains receiver information rates at most that factor times the respective wire rates. This follows by conditioning on the seed and receiver tape, since the active incoming word costs at most its length. The separation below concerns wire prices.

## Two priors rule out a common first kernel

Use uniform payloads given type. Take one full-support prior independent of membership and a second full-support prior with $`\alpha=1/1000`$, $`\gamma=999/1000`$. In the second prior permit even maximum requested-row TV error $`e=10^{-9}`$. Define

```math
 A=\{u:K_1(u)\ge10^{-3} K_0(u)\},\qquad d=K_0(A).
```

Then $`K_1(A)\ge1-10^{-3}`$. Bound the second prior's forward price by conditioning additionally on input type, which is a function of $X$. Use the following two contributions.

1. On a requested long input, a wrong nonblank answer has probability at most $e$, and the correct labeled answer has probability at least $`t-e`$. Given the report, reveal the wrong-nonblank indicator at entropy cost at most $`h(e)`$. The payload is determined on correct reveals and otherwise costs at most its length. Its information in the report is thus at least $`(t-e)8192000-h(e)\gt1999.99`$. By data processing the same lower bound holds for $`U,V`$, and $U$ is independent of the payload given membership and type.
2. On a nonrequested short input, run the requested decoder hypothetically with the observed $`U,V`$. Its conditional error at fixed $u$ is the same as on a requested short input, since the payload law, answer kernel and hypothetical decoder agree. Over $A$ the error weighted by $`K_0`$ is at most $`1000e`$ by the likelihood threshold. For the estimate outside $A$ use an erasure. Giving the error flag within $A$ and bounding residual uncertainty by 1,000 bits on errors or erasures gives information at least $`1000d-1000(1000e)-h(1000e)\gt1000d-0.002`$.

The inequalities use $`h(x)\le x(\log_2(1/x)+2)`$. Thus

```math
 f\ge\frac{999}{2000}(1999.99+1000d-0.002).
```

At $`f=1130`$ this forces $`d\lt0.263`$, with strict slack for small rate perturbations. Now at the independent prior the reverse price is $`I(S;U)`$. From the indicator of $A$ make a corrected bit certain on requests by changing it with probability at most $`0.0005`$ overall. The correction costs at most the binary entropy of this probability, so

```math
 I(S;U)\ge E(d)-h(0.0005)\ge E(0.263)-h(0.0005)
 \gt 0.5338-0.0065\gt 0.527 .
```

Here $E$ decreases by randomly turning further zero marks into ones. This contradicts the achieved $`0.52`$. Since both priors have full support, even vanishing average one-site row error would eventually satisfy the allowance. In the usual exact-row test the same gap therefore applies at vanishing and fixed positive block error. The protocol uses one physical first word in every case. Its different usable refinements prevent its replacement by one common one-site auxiliary within the same budgets.

## Checks and scope

[Lean](i20-timing-common.lean) checks both reply margins, the triangle reduction and the false-positive bound at trust zero, with only propext, Classical.choice and Quot.sound. [Python](i20-timing-common.py) checks the baseline and reverse comparisons and all three refinement vertices by integer powers, plus 4,225 grid points and 88 small coupling controls. For each logarithmic comparison multiply by the common denominator of all coefficients and the proposed bound and exponentiate base two. All resulting comparisons use rationals.

```sh
p="$PWD/metrics/information-dec20/i20-timing-common"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The information and coding arguments remain hand proofs. Independent verification and priority are open. The construction is a separation from the common-kernel criterion. It leaves the full asymmetric two-message region open.
