# Randomizing the advance request can reduce total traffic

TIMING · `i20-timing-random` · 20 December 2026 · starting revision `2a42d260a`

On a request for half the input bits with independent fair erasures, the best deterministic hint and answer cost **0.5 transmitted bits per input site** in total. With a random hint the sharp limit is **0.422599**. Bob can coordinate which requested positions need an answer. This advantage disappears for noiseless bit reports.

The theorem gives the two directional rates for every finite report channel with a transitive input symmetry, a criterion for when deterministic hints are optimal, and bounds for general channels. The prior observation at the decoder in other versions of this problem is absent here.

## Model and prior results

Alice has $`x^n`$. Bob has a request vector $`S^n\in\{0,1\}^n`$ with exactly $l$ ones. Assume $`l/n\to\rho\in(0,1)`$. With unlimited independent shared randomness $C$ and private coins, Bob sends a reverse message $T$ and Alice sends a forward message $M$, each of fixed budget. For a finite channel $`B_x(z)`$, Bob must give independent draws from $`B_{x_i}`$ at the ones of the request and a fixed dummy elsewhere. Require TV at most $`\varepsilon\in(0,1)`$ for **every pair of words** after averaging the coins. Thus the request and answers are jointly tested under any input and request law. We impose no joint law with a latent simulation mask, seed or transcript.

Write $`r,f`$ for reverse and forward log alphabet sizes per input site, allowing $`o(n)`$ bits overhead. Write $`\beta=1-\varepsilon`$. At given reverse wire rate also price the forward receiver information

```math
J=\max_{s^n}\sup_\mu I_\mu(X^n;M\mid C,T,S^n=s^n)
```

in bits for arbitrary input priors $\mu$ at that fixed request. Bob's residual coins given $`C,T,s^n`$ are independent of the input and forward message. With fixed reverse budget in the transitive case, the sharp receiver rate below equals $\beta$ times the sharp forward wire rate.

The [deterministic index result](i20-timing-hint.md) at `515e412c2` uses blocks of fraction $`a\in[\rho,1]`$, with optimal boundary

```math
r=H(\rho)-aH(\rho/a),\qquad f=aR,
\qquad R=\max_\pi I_\pi(B).
\qquad (1)
```

Here $H$ is binary entropy, $`I_\pi(W)`$ is the mutual information of channel $W$ under prior $\pi$ and prices use base-two logs. The present question allows the reverse message to depend on coins. [Yassaee, Gohari and Aref, v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) already give interactive simulation rates for prescribed iid inputs, joint accuracy and vanishing error. With unlimited common randomness and two messages their auxiliary has the two directional information costs used below. Here we need arbitrary fixed-weight requests, worst input and request pairs, a fixed positive TV tolerance and a separate information charge. The [VALUE overlap proof](i20-value-overlap.md) at `8d7b2a024` provides the mixed entropy identities. Its coding step that learns a prior from a full-row-rank observation does not apply here.

## A one-letter region

Call $B$ input-transitive if a finite group acts transitively on inputs, permutes outputs and satisfies $`B_{gx}(gz)=B_x(z)`$. This includes symmetric noise, independent erasures and uniform alternatives to the input. Let $`c(W)=I_{\rm unif}(W)`$. For transitive $B$, $`R=c(B)`$ by concavity and averaging the prior over the group.

Use a finite auxiliary $U$ and a bit $`S\sim\mathrm{Bernoulli}(\rho)`$. Write $`w_u=\Pr(U=u)`$ and $`q_u=\Pr(S=1\mid U=u)`$. Choose a channel $`W_u`$ at each atom. The sharp wire region for input-transitive $B$ consists of the upper closure of

```math
\begin{aligned}
&\sum_u w_u q_u=\rho,\qquad \sum_u w_u q_u W_u=\rho B,\\[0pt]
&r=H(\rho)-\sum_u w_u H(q_u),\qquad
f=\sum_u w_u c(W_u).
\end{aligned}
\qquad (2)
```

Here $w$ is a probability vector and $`q_u\in[0,1]`$. At zero posterior take any constant channel at zero cost. By finite convex combination reduction it suffices to take at most $`|\mathcal X||\mathcal Z|+4`$ atoms, preserving the displayed averages. The resulting region is closed. Rate pairs on the lower boundary are attainable with vanishing TV. For fixed error, $`J/n`$ can simultaneously approach $\beta$ times the boundary forward rate.

For arbitrary finite $B$, (2) with $c$ replaced by $`I_\pi`$ is necessary for every prior $\pi$, allowing the witnesses to vary with it. Atoms for null-prior inputs can use the original row at every positive posterior. Replacing $`c(W)`$ by $`\max_\pi I_\pi(W)`$ gives a sufficient region. These two statements alone need not identify the same formula.

## Converse with the request included in the target

Fix $\pi$ and take independent $`X^n\sim\pi^{\otimes n}`$ and a uniform request of weight $l$. Under this base law $`P_0`$, with $`J_0=(C,T)`$, the kernels factor as

```math
P_{X^n}P_{S^n}P_C P_{T\mid S^n,C}P_{M\mid X^n,J_0}P_{Z^n\mid S^n,J_0,M}.
```

The output includes the dummy positions. One may reduce a public seed to finite support by preserving all pairwise output laws and the average conditional information for this prior via finite convex combination. Equivalently the conditional entropies below can be integrated over the seed.

Intersect the actual marginal on $`(X^n,S^n,Z^n)`$ with its target, lift by the actual conditional protocol law, and normalize to $Q$. The mass $\alpha$ is at least $\beta$. Let $`P_*`$ be the one-site independent input and membership law with membership probability $`l/n`$ and the required conditional output. Replacing the uniform request law by the iid law costs at most $`\log_2(n+1)`$ bits of divergence, since weight $l$ is a binomial mode. Thus

```math
D(Q\Vert P_0)\le\log_2(1/\alpha),\qquad
D(Q_{X^nS^nZ^n}\Vert P_*^{\otimes n})\le L,
\quad L=\log_2((n+1)/\alpha).
```

Replacing the base request by the iid law in the first divergence also gives at most $L$. Under $Q$ draw a uniform independent index $i$ and use the law $P'$ of

```math
(X,S,Z)=(X_i,S_i,Z_i),\quad U=(i,J_0,X_{\lt i},S_{\gt i}),\quad V=M.
```

Then $`nD(P'_{XSZ}\Vert P_*)\le L`$ by entropy subadditivity and convexity. With all one-letter quantities evaluated at $P'$, define

```math
G=D(P'_{XS}\Vert P_{*,XS})+I(X;U\mid S)+I(S;V\mid X,U)+I(X;Z\mid S,U,V).
```

The [mixed identities (5)–(8)](i20-value-overlap.md#converse-with-a-single-change-of-law) give, writing $`\delta_S=nH(S)-H_Q(S^n)`$ and analogously for $X$,

```math
\begin{aligned}
nG+\delta_S+I_Q(S^n;C)&\le L,\\[0pt]
n[I(S;U)-I(X;U)]&=I_Q(S^n;J_0)-I_Q(X^n;J_0)+\delta_S-\delta_X\\[0pt]
&\le \log_2|\mathcal T|+L,\\[0pt]
n[I(X;V\mid U)-I(S;V\mid U)]
&=I_Q(X^n;M\mid J_0)-I_Q(S^n;M\mid J_0)\\[0pt]
&\le I_Q(X^n;M\mid J_0)\le\log_2|\mathcal M|.
\end{aligned}
\qquad (3)
```

In detail, the iid-base divergence pays the source divergence, the seed term $`I_Q(S^n;C)`$ and the three dependencies of the block kernels on variables absent from their factorization. Expanding them leaves differences $`H_Q(S^n\mid J_0)-H_Q(X^n\mid J_0)`$ and the opposite difference given $`J_0,M`$. Replacing positions from left to right gives the mixed histories in $U$ exactly. The remaining negative input entropy given request, transcript and output is bounded below by the sum of its local versions after dropping earlier memberships and other outputs. This gives the first line and the same differences give the directional identities. The membership type enters only through $L$.

To control receiver information use a binary flag $D$ accepting the lifted intersection with the corresponding conditional probability on each record. The accepted conditional law is $Q$. By the chain rule

```math
J\ge I_{P_0}(X^n;M\mid J_0)
\ge \alpha I_Q(X^n;M\mid J_0)-1.
```

The first inequality uses the original independence of $X^n$ from request and reverse transcript and the forward kernel's independence of the request given input and transcript. The last inequality charges at most one bit for adding the flag.

For compactness one can use the [auxiliary reduction](i20-value-overlap.md#compact-optimization) preserving $`P'_{XSZ}`$, $G$ and both displayed information differences, with at most $`2|\mathcal X||\mathcal Z'|+3`$ values of $U$ and one fewer of $V$, where $`\mathcal Z'`$ includes the dummy. Along a convergent subsequence the three dependence costs vanish. The limit has independent $`X,S`$, the desired joint output law, and kernels $`U\mid S`$, $`V\mid X,U`$, $`Z\mid S,U,V`$. The differences in (3) become $`I(S;U)`$ and $`I(X;V\mid U)`$.

At each positive-posterior atom compose the forward kernel with the decoder at membership one to obtain $`W_u`$. Because the input is independent of membership and $U$ in this limit, the composition gives the required channel average and $`I_\pi(W_u)\le I(X;V\mid U=u)`$. This proves the outer bounds, including the factor $\beta$ for $J$. For transitive $B$ take uniform $\pi$.

## Achievability for every pair

For known finite target distribution $D$ at a sender and common proposal $P$, the following elementary simulation suffices. Share $N$ independent proposals with independent uniforms. Accept the first draw $y$ passing a test of probability $`\min(1,D(y)/(KP(y)))`$, communicating its index or failure. If $`D\{D\gt KP\}\le e`$, the accepted draw conditioned on success is the normalized clipping of $D$ at $KP$, within TV $e$ of $D$. Failure probability is at most $`\exp[-N(1-e)/K]`$. With $`K=2^{n(d+\eta)}`$ and $`N=\lceil 2^{n(d+2\eta)}\rceil`$, a vanishing upper tail of the log ratio past $`n(d+\eta)`$ gives simulation at rate approaching $d$ by diagonalization.

1. Bob simulates the product of $`P_{U\mid S}`$ on the fixed request with proposal $`P_U^{\otimes n}`$. The log ratio is a sum of independent bounded variables on their support. For every allowed request the mean per site converges to $`I(S;U)`$ since the request fraction tends to $\rho$. The simulation therefore shares the ideal $U$ word up to vanishing TV.
2. Independently share uniform group elements $`g_i`$ per position. Alice transforms $`x_i`$ to $`g_ix_i`$. For any fixed word these letters are now independent uniform inputs. On the ideal $U$ word use fresh simulation coins for the product of $`W_{u_i}(\cdot\mid g_ix_i)`$, with product proposal from uniform inputs to those same channels. Under ideal sampling and the group draws, the log ratio is again a sum of independent bounded variables with mean per site tending to $`\sum_u w_u c(W_u)`$. The average upper-tail probability vanishes uniformly over the original input and request words. For the clipping simulation this suffices by discarding the vanishing fraction of conditioning records with conditional tail larger than its square-root mean.
3. On requested positions apply $`g_i^{-1}`$ to the results. Given the group elements and fixed original pair the ideal output has exactly the product target by (2) and equivariance of $B$. The first simulation error adds at most its TV by applying the same subsequent kernels. No conditioning on agreement is needed.

For arbitrary channels one can omit the group transformation and give Alice and Bob a universal product proposal per channel type. Group the coordinates by $u$, and let Alice include their conditional input histograms in the forward header at logarithmic cost. In group $u$ use the output proposal under that empirical input prior. The total conditional mean log ratio is at most the sum of the channel capacities over the realized $u$ letters. With high probability its normalized upper bound tends to $`\sum_u w_u\max_\pi I_\pi(W_u)`$. On the support each log ratio is between the log of the smallest positive channel entry and $`\log_2 n`$, since the empirical input gives the actual letter mass at least $`1/n`$. Conditional independence and Chebyshev suffice. This proves the stated inner bound.

To reach receiver factor $\beta$, use an independent public switch abandoning with probability $`(\varepsilon-e_n)/(1-e_n)`$ on a code of vanishing error $`e_n\lt\varepsilon`$. Both messages are then fixed constants on the inactive branch. The budgets stay fixed. Each receiver information is bounded by the active probability times the forward budget. Continuous coin constructions here induce distributions on finitely many deterministic strategies per block and can be approximated in TV by sufficiently many fair bits, with a small allowance in the error.

## An exact test for deterministic optimality

For transitive $B$ with $`R\gt0`$, price $`f+\lambda r`$ with $`\lambda\gt0`$. The minimizing deterministic design from (1) has active posterior

```math
p=\max(\rho,1-2^{-R/\lambda}),\qquad a=\rho/p.
```

Let $`W\ll B`$ mean that each row of $W$ is supported on the corresponding row of $B$. Let $`s(W)`$ be the directional derivative of $c$ at $B$ toward $W$. This is finite and linear in $`W-B`$ on the support face, with coefficients $`|\mathcal X|^{-1}\log_2(B_x(z)/\overline B(z))`$ on positive cells, using the output law $\overline B$ induced by $B$ on uniform inputs.

**Deterministic hints remain optimal for this price exactly when**

```math
c(W)-R+\lambda D_{\rm bin}(q\Vert p)-\frac qp s(W)\ge0
\qquad(0\lt q\le1,\ W\ll B).
\qquad (4)
```

Here $`D_{\rm bin}`$ is binary relative entropy. The scalar minimization in $q$ can include zero by continuity. In fact for an arbitrary zero-posterior atom with no support constraint the left side, omitting its derivative term, is nonnegative since $`-\lambda\log_2(1-p)\ge R`$.

For sufficiency average (4) over (2). The weighted derivative term vanishes by the channel constraint. Use $`D_{\rm bin}(q\Vert p)=H(p)+(q-p)H'(p)-H(q)`$. The resulting bound is

```math
f+\lambda r\ge R+\lambda[H(\rho)-H(p)-(\rho-p)H'(p)].
```

If $`p=\rho`$ this is $R$. Otherwise $`R=-\lambda\log_2(1-p)`$ makes it the deterministic value at $`a=\rho/p`$.

For necessity fix a violating atom $`(q,W)`$ and add it at small weight $t$. For $`p\gt\rho`$ reduce the weight of the main atom at $p$ from $a$ to $`a-tq/p`$ and put remaining weight on zero posterior with constant output. For $`p=\rho`$ use a main atom of weight $`1-t`$ at posterior $`(\rho-tq)/(1-t)`$. In both cases adjust the main channel to

```math
B_t=B+\frac{tq}{\rho-tq}(B-W).
```

For sufficiently small $t$ it is stochastic by the support condition. The mean membership and channel are preserved. Differentiating the weighted price at zero gives exactly the left side of (4), using $`R=-\lambda\log_2(1-p)`$ in the first case. The strict decrease proves necessity.

Two consequences show how the support matters.

- If some prior $\pi$ satisfies $`I_\pi(W)\ge R`$ for every $`W\ll B`$, then deterministic hints attain the **entire** boundary even without transitivity. The outer bound charges at least $`aR`$ where $a$ is the total mass of positive posteriors. Concavity gives $`r\ge H(\rho)-aH(\rho/a)`$. Identity has this property. Uniform choice of a different letter on a fixed alphabet does too, since the input given any output has support size at most $`|\mathcal X|-1`$ under every supported channel. For uniform input the target attains conditional entropy $`\log_2(|\mathcal X|-1)`$.
- If every row shares a positive output symbol and $B$ is transitive with positive capacity, take $W$ constant at that symbol. Whenever $`p=1-2^{-R/\lambda}\ge\rho`$, (4) has zero limit at $`q=0`$ and is strictly negative for small positive $q$ by the $`q\log_2 q`$ term. Thus even an arbitrarily noisy nonconstant binary symmetric channel admits some weighted traffic advantage.

## Sharp example with independent erasures

Let each requested bit be revealed with probability $`0\lt t\le1`$ and blank otherwise. Put $`d\in[0,t]`$ and $`v=\rho t+(1-\rho)d`$. The full lower boundary is

```math
f=v,\qquad r=H(v)-\rho H(t)-(1-\rho)H(d).
\qquad (5)
```

To see necessity, at each atom with positive posterior let $`t_u`$ be its mean probability of revealing a uniform bit. With a zero posterior set it to zero. Support forces the revealed bits to be correct. Given a blank there is at most one bit of uncertainty, hence $`c(W_u)\ge t_u`$ even if blank probabilities depend on the input. Generate a binary flag from $U$ with these probabilities. Conditional on membership one it has mean $t$ by (2). Its mean on membership zero gives $d$. Then $`f\ge v`$ and the reverse cost dominates the information between membership and the flag, the expression in (5). Values $`d\gt t`$ are dominated by $`d=t`$. Conversely use that flag as the auxiliary, with the identity channel on a one and all blanks on a zero. This realizes (5).

For $`t=1`$ the flag must be one on the request, recovering (1). For $`0\lt t\lt1`$ compare a deterministic covering fraction $`a\lt1`$ at the same forward rate $`at`$. Its covering indicator equals one on requested sites and has probability $`(a-\rho)/(1-\rho)`$ elsewhere. Independently thinning that indicator with probability $t$ gives exactly (5) at $`d=t(a-\rho)/(1-\rho)`$. It strictly decreases reverse information since a thinned zero mixes both covering statuses, which have different membership posteriors. At the no-hint end $`d=t`$, decreasing $d$ slightly decreases forward traffic linearly and costs only quadratically in reverse. Thus **total fixed traffic strictly improves for every interior density and every nontrivial erasure probability**, even if the deterministic optimum uses no hint.

For unit weight on both directions, the derivative of $`f+r`$ in $d$ vanishes at $`2d(1-v)=v(1-d)`$. The objective is strictly convex in the interior since $`v(1-v)\gt(1-\rho)d(1-d)`$ and its derivative goes from negative infinity to a positive value when $`t\lt1`$. Thus for $`0\lt t\lt1`$ the optimum uses $`d=v/(2-v)`$ and the smaller root of

```math
v^2-(1+\rho+\rho t)v+2\rho t=0.
```

For $`\rho=t=1/2`$ this gives $`v=(7-\sqrt{17})/8`$, about 0.359612 forward and 0.062987 reverse bits per site. By (1) the deterministic total minimum is 0.5.

## Checks and scope

The [Lean checks](i20-timing-random.lean) formalize the weighted aggregation of (4) given its premises, the compensating channel identity and elimination of the stationary equation. They report propext, Classical.choice and Quot.sound at trust zero. The [Python checks](i20-timing-random.py) test 960 exact joint erasure laws on five sites. Floating-point checks cover 8,181 traffic comparisons, 441 asymmetric reveal channels and 48 directional perturbations of binary symmetric mixtures.

```sh
p="$PWD/metrics/information-dec20/i20-timing-random"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The region proof, type reduction, information inequalities, limits and criterion derivation are hand arguments. The general nonsymmetric bounds can differ in their prior requirements. No side observation, further communication rounds or restricted shared seed are covered. Independent verification and priority remain open.
