# What changes on the same pattern

Use the active prefix controls and notation of [the lower bound](lower.md#substitution-of-the-published-controls), with the fixed $J$ large enough for [the stronger ball estimate (7)–(9)](https://github.com/amcnamara/research-complexity/blob/7221a0b77fa483496de67a498862ce8a5deca1e9/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-meet-laws/coupling.md#removing-heavy-balls). In particular $`K\ge2^{cn/2}`$ and $`S_0(f)\ge K^\rho`$ for one fixed $`\rho\gt1`$. Write $T$ for the original ballot and $T'$ for the ballot of the [enlarged clip](lift.md). Both use the same two-verifier pattern with padding. Every vertex of $T'$ receives the same format and all its input bits are free to vary. Only the substitutions used to prove hardness are slot specific.

## Cost of an arbitrary circuit

In this comparison $n$ is the old active length. The number of edges $t$ and the new block length $N$ are polynomial in $n$. The three bounds on the new ballot are

```math
\frac{S_0(f)}{n^{O(1)}}\le S_q(T')+1
\le S_0(T')+1\le n^{O(1)} S_0(f).
\qquad (23)
```

Indeed (18) gives the first inequality since $`B\ge2^{\Omega(n^2)}`$ and $`S_0(f)\le n2^n`$. For the last one compute the joins and meets, all the positive overrides and (15) at the meets using $m$ positive copies of $f$ per edge. Even without sharing across edges this costs $`O(t(N+s'+m(S_0(f)+1)))`$. Now use $`s'\le Kn^{O(1)}`$ and $`K\le S_0(f)`$.

With one more NOT the cost is at most $`Kn^{O(1)}`$ by (21). On the **original** ballot [the group counts (1)](group.md) already attain that price at $q$ NOTs on the full cube. All the circuits in these comparisons pay for the raw meets and joins. A hard rank on arbitrary marks alone would have predicted no distinction.

In particular for each fixed $`0\le\theta\lt\rho`$ even $`(s'+1)^\theta`$ times a fixed polynomial in $`N+t+1`$ fails on the new examples. If a polynomial source price in the block length is required, use (22) with $`z(\rho-\theta)`$ larger than the degree of that fixed polynomial. This varies the starting exponent. It cannot decide whether some larger exponent suffices at each fixed starting exponent.

## Independent meets still have cheap covers

This comparison concerns the very same $f'$ that gives (23). For **every** law on rejections of $f'$, let $`Z_1,\ldots,Z_h`$ be independent samples, $`h\ge2`$. There is a positive cover $`C'\ge f'`$ depending on that law with

```math
|C'|\le s'+o(K),\qquad
\Pr\left[C'\left(\bigcap_{j=1}^h Z_j\right)=1\right]\le
\frac{m}{\sqrt{K}}=o(1).
\qquad (24)
```

Take $`P_0=K+\lceil K^{9/10}\rceil`$. By (15), at a rejection $Z$ of $f'$, every $`a_i(Z)`$ rejects under $f$. For each type take the old cover $`C_i`$ from [the ball estimate](https://github.com/amcnamara/research-complexity/blob/7221a0b77fa483496de67a498862ce8a5deca1e9/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-meet-laws/coupling.md#removing-heavy-balls) for the marginal of $`a_i(Z)`$ at price $`P_0`$. Use

```math
C'(Z)= U'(Z)\lor\bigvee_i C_i(a_i(Z)).
```

This covers (15). It uses exactly the old $L$ circuits on the $`a_i`$ already present in the supplied price, with extra ball clauses and conjunctions costing at most $`m\sqrt{P_0}\,K^{1/3}=o(K)`$ by the parent's (7). The OR gates cost $`O(m)`$ extra. This works with the separate supplied copies in (12).

The override $U'$ is zero on the meet by monotonicity. So is each term except with probability at most $`1/\sqrt{P_0}`$. Indeed,

```math
a_i\left(\bigcap_{j=1}^h Z_j\right)
\ \subseteq\ \bigcap_{j=1}^h a_i(Z_j)
```

by monotonicity, and the words on the right are independent with the prescribed marginal. Apply the parent's (9), positivity and a union bound over the types. No independence between types within a word is used. This proves (24) even for laws on maximal rejections. The same argument works after the padding in (22) by ORing in the new coordinates, all zero on rejections.

### A different law on the very same clip

Set $`P_*=\lfloor S_0(f)/(4(n+1)L_+)\rfloor`$, which exceeds the price in (24) for large $n$. By the [one-draw argument](lower.md#positive-cuts-and-a-hard-one-draw-law) and (17), one joint drawing on **all** potential marks has rejecting conflict joins, independence on each packing, and

```math
\forall i\quad\forall C\ge f'\text{ positive of size at most }P_*,
\qquad \Pr[C(Z_i)=1]\gt1-\frac{1}{2L_+}.
\qquad (25)
```

The notation $Z_i$ in (25) indexes slots of (17). These are projections of single old samples. They need not have the law of intersections of independent samples from any new rejecting distribution. In fact (24) rules out that representation for each of them.

Even with different fixed covers at the different slots, every full yes packing survives with probability greater than $`1/2`$ by a union bound. Thus the minimum yes probability of some surviving packing is at least $`1/2`$ against **any** such fixed covers. Compare [the old (13)](https://github.com/amcnamara/research-complexity/blob/7221a0b77fa483496de67a498862ce8a5deca1e9/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-meet-laws/packing.md#set-up-and-conclusion), which bounds that probability for certain cheap covers by $`a(a+1)/B`$ on the old controls, where $a$ counts public bits here. The stronger property used there was control of whole balls of rejecting words around a common neighbor. In (25), separate incidence labels permit a common rejecting neighbor even when the two payloads are unrelated. Packing independence also permits history-dependent covers as in (18), by revealing only the chosen packing in order.

## Direct test of the two-word condition

The price of [the sufficient test (2)](group.md#a-test-on-two-words) itself jumps. Let $P'$ be any such positive circuit for $f',H'$. Choose first-side types $i,j,h$ with $i,h$ separate copies of one atom and $j$ a copy of a conflicting alternative. Such atoms occur already in any two-choice public group. There exists a high rejection $z$ of $f$, since otherwise $`L=f`$ would contradict $`K\lt S_0(f)`$. At $i,h$ use the fixed projections $`\pi_i,\pi_h`$ with every letter zero, meaning the designated zero letter carries the appropriate input bit at each replica.

For **every** high rejection $x$ of $f$, there is a common high neighbor of $`\pi_i(x),\pi_h(z)`$ whose join with each rejects. Use the projection at $j$ of $z$. On its port for the conflict with $i$ use the encodings of the pair of payloads $x,z$ in the order of that conflict. On its other relevant port encode $z,z$. Each opposite port has the zero vector. The sum under decoding therefore gives the designated pair on each conflict. The join verification after (17) applies to both. This neighbor can depend on $x$, and is absent from the input of $P'$.

Consequently

```math
f(x)=L(x)\land P'(\pi_i(x),\pi_h(z)),\qquad
|P'|\ge S_0(f)-K-1 .
\qquad (26)
```

A positive $x$ uses the first requirement of (2) and a low rejection fails $L$. A high rejection uses the second requirement with the common neighbor. All projections and the fixed second argument are free. This explains the failure of the particular counting test. The stronger (23) rules out avoiding that cost by redesign up to polynomial factors on this family.
