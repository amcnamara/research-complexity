# Public mixtures of product priors still miss a hidden class cost

TIMING · `i20-timing-strata` · 20 December 2026 · starting revision `c3cbb7ac5`

**Concavifying over all public request densities is insufficient.** In a finite two-class experiment, a pair of rates passes every publicly stratified product test yet fails for an unobserved correlation. The failure survives unrestricted interaction. Revealing the class as part of the requested report costs the sender additional information under the hidden prior. In public tests that get close to the hardest payload price, the stratum already predicts the class well.

## Experiment and tests

Use [the model and channel](i20-timing-priors.md#two-prior-tests) at `c0d01f72d`. Alice sees an arbitrary input word of length $n$, Bob a subset of size $`l_n`$ with $`l_n/n\to1/2`$, and there are no side observations. The short class $A$ has a payload of $K$ bits reported exactly. The long class $B$ has a payload of $`3K`$ bits revealed with probability $`1/2`$, otherwise blank. Each requested report always names the class. Bob must produce the product of the requested laws, with dummies elsewhere. TV averaged over all randomness must be at most a fixed $`\varepsilon\in(0,1)`$ for every word and request pair. Shared independent coins and private tapes are free. Charge every transmitted bit on every path, including headers, with arbitrary finite interaction possibly growing with $n$.

On one letter write $X$ for class and payload, $S$ for binary membership and $T$ for a finite interactive description including public randomness. Each transition uses only history and sender input. Bob reports from $S$ and $T$. Use base-two logs and binary entropy $H$. The directional prices are $`I(X;T\mid S)`$ forward and $`I(S;T\mid X)`$ reverse. Take the closure in joint input, membership and report law and the two price bounds, allowing increases in bounds.

- The **hidden test** requires descriptions at every joint prior of membership mean $`1/2`$.
- The **public test** allows an arbitrary public label $D$, with arbitrary input prior independent of membership given each label, and membership mean $`q_D`$ there. Only $`\mathbb E q_D=1/2`$ is required. For every such mixture require the target within each stratum and bound both prices **on average** with $D$ included in the conditioning. The description can depend on the stratum and on the mixture.

Equivalently, for each nonnegative pair of directional weights take the supremum over input priors of the minimum weighted price at independent density $q$. The public test requires the weighted budget to dominate the least concave majorant of that function at $`1/2`$, simultaneously for all weights. Indeed for a fixed finite mixture the attainable price set is the weighted sum of the closed convex upward sets for its strata, with bounded base sets by the input entropies. Separation uses nonnegative weights. Minimizing such a price separates across strata, and taking the supremum of the averages at fixed mean gives the concave majorant. Finite mixtures suffice. The upper construction below works also for general public labels by conditioning.

[The interactive converse](i20-synth-envelope.md) at `098090125` and [the compilation result](i20-timing-universal.md) at `d8528aa56` identify the hidden test with the universal wire region. They handle fixed positive error and the closure over finite descriptions. [Yassaee, Gohari and Aref, v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) address a specified iid prior at vanishing error and a fixed number of messages. The question here concerns which priors are necessary. On one input-transitive class the independent test already suffices by [the transitive collapse](i20-timing-interact.md) at `14126a207`. A joint test always implies the public one, since one can apply the joint test to the joint law after forgetting the label. With a fixed transcript kernel, conditioning additionally on the label reduces each price, by conditional independence of the transcript from the label given both inputs.

## Prices and separation

Hold the reverse cap at $`r_0=1-3H(1/3)/4\gt1/4`$. Write $`f_{\rm pub}(K),f_{\rm hid}(K)`$ for the least corresponding forward caps in the two tests. We give a compact optimization defining a number $`F_*`$ independent of $K$. For every fixed integer $`K\ge 2^{175}`$,

```math
K F_*\le f_{\rm pub}(K)\le K F_*+2^{-16},
\qquad f_{\rm hid}(K)\gt K F_*+2^{-15}.
\qquad (1)
```

The size threshold is deliberately loose. Each alphabet is finite and fixed before taking the block limit. In fact $`f_{\rm pub}(K)-K F_*\to0`$ as $`K\to\infty`$. For worst receiver information alone, multiply both prices and the reverse cap by $`1-\varepsilon`$ in the corresponding test. For the universal problem this follows from the common overlap flag and public abandonment in the cited converse and coding results. Receiver information uses the worst sender prior at each fixed receiver input, conditioned on receiver tape and shared seed. Wire caps still charge the full active paths.

### Payload optimization

Let $`p_j`$ denote the probability of class $j$, $`q_j`$ its membership probability, and $`\sum_j p_jq_j=1/2`$. Set

```math
(t_A,t_B)=(1,1/2),\qquad (k_A,k_B)=(1,3).
```

Given the class, Bob sends a binary flag with probability $`t_j`$ on requests and $`z_j\in[0,t_j]`$ otherwise. Alice sends the payload on a flag. Define

```math
\begin{aligned}
v(q,t,z)&=qt+(1-q)z,\\[0pt]
R(q,t,z)&=H(v(q,t,z))-qH(t)-(1-q)H(z),\\[0pt]
P(z)&=\sum_j p_j k_j v(q_j,t_j,z_j),\qquad
R(z)=\sum_j p_j R(q_j,t_j,z_j),\\[0pt]
F(p,q)&=\min_{R(z)\le r_0} P(z),\qquad
F_*=\max_{p,q} F(p,q).
\end{aligned}
\qquad (2)
```

The flag reverse price is $`R(z)`$ and the payload forward price is at most $`K P(z)`$ under conditional independence of payload and membership. Constant flags $`z_j=t_j`$ here mean membership-independent flags. They give zero reverse information and $`P\le3/2`$. By convexity of mutual information in the flag kernel, moving any optimum a little towards these flags gives strict slack at arbitrarily small cost. This proves upper semicontinuity of $F$ in the parameters, so the compact maximum exists. Any public lottery over flag kernels can also be replaced in (2) by their average, preserving payload cost and only reducing reverse information. We denote the all-zero vector of false flag probabilities by $0$. Then $`P(0)\le3/4`$.

For uniform payloads independent of membership within class, (2) is also necessary for the payload portion of the prices. The [erasure reduction](i20-timing-random.md#sharp-example-with-independent-erasures) applies separately to each class, multiplying its forward price by the number of payload bits. In detail, within a class the transcript posteriors of payload and membership are independent by the rectangle property. At positive membership posterior, sample Bob's requested output kernel and flag a reveal. Exactness forces the leaf payload to be determined whenever a reveal is possible. At zero posterior set the flag to zero. The forward information conditional on class is thus at least payload length times flag probability. Reverse information dominates membership information in the flag by conditional independence and data processing. A false flag probability greater than $`t_j`$ is dominated by setting it to $`t_j`$. The same argument holds in the closure by preserving each class's joint law and both posterior entropies as averages of products of leaf posteriors and report kernels, reducing to boundedly many leaves, then taking the limit before defining the flag, as in [the prior argument](i20-timing-priors.md#a-growing-gap-with-two-classes).

Public strata equal to classes with uniform payloads therefore force $`f_{\rm pub}(K)\ge K F_*`$. At class weights $`(3/4,1/4)`$ and densities $`(1/3,1)`$, [inequality (3) there](i20-timing-priors.md#a-growing-gap-with-two-classes) uses only the payload costs. It gives $`F_*\gt37/48`$. Indeed if short flags have mean $`d'`$ in that class, reverse is at least $`3(H(1/3)-d'\log_2 3+1/3)/4`$ by predicting request probability $`2/3`$ on flags and zero elsewhere. The cap and $`3^{53}\gt2^{84}`$ force $`d'\gt19/36`$ and $`3/8+3d'/4\gt37/48`$.

### Uniform estimates near the maximum

Suppose $`F=F(p,q)\ge49/64`$. Set

```math
a=p_A q_A,\quad b=p_B q_B,\quad u=p_B(1-q_B),\quad
d=p_A(1/2-q_A)=p_B(q_B-1/2).
```

We show that every minimizing pair of false flag probabilities obeys

```math
d\ge1/64,\qquad a\gt2^{-16},\qquad
1-z_A\gt2^{-16},\qquad 1/2-z_B\ge u/512 .
\qquad (3)
```

**Density difference.** Use $`(z_A,z_B)=(1/2,0)`$. Its payload cost is $`3/4+d`$. The two reverse functions of density are $`H((1+q)/2)-1+q`$ and $`H(q/2)-q`$. Both equal $`r_0`$ at $`1/2`$, with opposite slopes $`1-(\log_2 3)/2`$ and its negative. Concavity gives $`R\le r_0-(2-\log_2 3)d`$. For $`d\ge0`$ this proves the first inequality. For $`d\lt0`$ we have $`q_A\gt1/2`$. Making the short flag constantly one brings reverse within budget, since the long reverse alone is at most $`r_0`$ by Jensen applied to the long function at both densities. Each added unit of normalized payload in a lottery towards that endpoint saves at least one unit of reverse. Indeed a zero short flag certifies nonmembership, so its contribution to the original short reverse information is at least its probability times $`\log_2(1/(1-q_A))\ge1`$ per such outcome. When $`q_A=1`$ there is no change and the cap already holds. Thus excess reverse can be removed at cost at most $`(2-\log_2 3)|d|`$, giving $`F\le3/4`$, a contradiction.

**Requested class masses.** Now $`q_B\gt1/2`$ and $`b\ge d`$. With no false flags the long reverse contribution is at most $`r_0`$ and the short contribution is $`p_A H(q_A)\le H(a)`$ by concavity. If $`a\le2^{-16}`$ then $`H(a)\le18\cdot2^{-16}\lt2^{-11}`$, using $`H(x)\le x\log_2(e/x)`$. Mixing towards constant flags with probability at most $`4H(a)`$ restores the cap and gives $`F\le3/4+6H(a)\lt49/64`$.

**Short flag.** The reverse constraint binds since moving towards zero false flags would otherwise decrease $F$. Long reverse is at most $`p_B r_0`$ since $`R(q_B,1/2,z_B)\le R(q_B,1/2,0)`$ by convexity in the kernel and the latter decreases above density half. So short reverse contributes at least $`p_A r_0\ge 2d r_0\gt1/128`$. If $`1-z_A\le2^{-16}`$ then even the entropy of the short flag is below $`2^{-11}`$.

**Long flag.** If $`u\gt0`$, put $`\eta=u/256`$. If $`1/2-z_B\lt\eta/2`$, change $`z_B`$ to $`1/2-\eta`$. This saves at least $`3u\eta/2`$ in payload and adds at most $`1-H(1/2-\eta)\le8\eta^2`$ in reverse. The latter follows from the divergence to a fair bit bounded by the chi-square divergence times $`\log_2 e`$, using $`\ln x\le x-1`$. Mixing with the constant flags by at most $`32\eta^2`$ restores the cap for at most $`48\eta^2\lt3u\eta/2`$ in payload, contradicting optimality. This proves (3).

### Hidden lower bound

Use a maximizing choice in (2) with conditional uniform independent payloads. On the hidden prior the forward chain rule charges both the conditional payload and the information about class given membership. The latter is at least

```math
\Pr(S=1) H(\text{class}\mid S=1)=\tfrac12 H(2a)
\ge \min(2a,2b)\gt 2^{-15}.
```

Indeed Bob's requested report identifies the class. This lower bound persists under joint approximation by continuity and data processing through that finite report. The payload part still costs at least $`K F_*`$ at reverse cap $`r_0`$. This proves the last inequality of (1).

### Public upper bound

For any public mixture let $`w=\Pr(A\mid D)`$, $`Q=q_D`$ and $`g=\mathbb E H(w)`$. Aggregate the two classes to get $`p_j,q_j`$ as in (2). Alice sends the class at forward price $g$, since input and membership are independent at each public label. Use the minimizing flags in (2) after sending class, and send flagged payloads. The conditional payload prior can depend on $D$. Nevertheless the payload length is an upper bound on its information, and the average normalized payload is at most $F$ by affinity. The reverse price is at most $`r_0`$ by density concavity. If $`F\lt49/64`$, the slack $`F_*-F\gt1/192`$ pays for $`g\le1`$ at the stated $K$.

For the other case put

```math
\begin{aligned}
x&=\mathbb E[w(Q-q_A)^2],\quad y=\mathbb E[(1-w)(Q-q_B)^2],\\[0pt]
V&=x(1-z_A)^2+y(1/2-z_B)^2 .
\end{aligned}
```

We have $`y\le u`$ by the variance bound on the unit interval. Also $`q_B-q_A=d/(p_Ap_B)\ge1/16`$. Completing a square gives

```math
x+y\ge (q_B-q_A)^2\mathbb E[w(1-w)],\qquad
g^2\le64\mathbb E[w(1-w)]\le 2^{18}(x+y).
```

Here $`H(w)\le8\sqrt{w(1-w)}`$ follows by using $`-\ln w\le2(1/\sqrt w-1)`$ and its complement, then $`\log_2 e\lt2`$. We rounded the coefficient upward. By (3),

```math
V\ge 2^{-32} x+2^{-18}y^3
\ge 2^{-35}(x+y)^3\ge2^{-89}g^6 .
\qquad (4)
```

The middle comparison uses the larger of $x,y$ and $`x+y\le1`$.

The public reverse price is at most $`r_0-2V`$. Indeed $`H(t)+2t^2`$ is concave on the unit interval by the second derivative on its interior and continuity. Apply this to the two flag means as functions of $Q$ within each class. The other terms of $R$ are affine in density. Use an independent lottery of probability $V$ to switch to no false flags. That branch costs at most one reverse bit, so the cap still holds. Normalized payload decreases from its upper bound $F$ by at least $`V(F-3/4)\ge V/64`$. All branches give exactly the requested rows.

Consequently public forward cost is at most $`K F_*+g-KV/64`$ in this case. For $`g\ge2^{-16}`$ and $`K\ge2^{175}`$, (4) gives $`KV/64\ge g`$. Smaller $g$ costs at most $`2^{-16}`$ extra. This proves (1), and the same argument with threshold $`(2^{95}/K)^{1/5}`$ proves vanishing excess. There is no penalty for a hidden class in the public test when that label already determines the class. The variance estimate handles every intermediate degree of disclosure.

## Checks and scope

The [Lean checks](i20-timing-strata.lean) establish the square identity, strict perturbation comparison, variance bound from the stated scalar hypotheses, lottery arithmetic and power threshold. All five declarations report propext, Classical.choice and Quot.sound at trust zero. The [Python controls](i20-timing-strata.py) verify the integer constants exactly and test 10,199 aggregate priors and 32,725 public mixture and flag combinations using floating-point entropies. No optimization output is assumed.

```sh
p="$PWD/metrics/information-dec20/i20-timing-strata"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The information, compactness and entropy arguments are hand proofs. Priority and independent confirmation are open. This separates prior tests at fixed directional budgets and gives no minimum alphabet or exact hidden price.
