# Partial sign queries on an arbitrary real matrix space

**Supervisor calculation for queries-dec31, 31 December 2026.** Reviewed main at `4748a37064da48bab74982547bc536078c10d755`. The [hour-two decision](2026-12-31-185917-hour-02.md) leaves the matching lower bound open. The following reduction gives an equivalent test involving the whole cost distribution, even when some requests cannot be answered. It is supervisor work without an independent verdict.

## The test

Let $E$ be a real linear space of $`m\times j`$ matrices, of dimension $`d\gt0`$. Put

```math
 r=\max_{v\in\mathbb R^m}\mathrm{rank}(W\mapsto W^\top v\text{ on }E),
 \qquad B=\log_2(2L).
```

Use $`L\ge1`$ fixed real scalar linear measurements on $E$. Let $`c(x)`$ be the minimum size of a single set recovering all of $`W^\top x`$ linearly for all $`W\in E`$ on a sign word $`x\in\{-1,1\}^m`$. Set $`c(x)=\infty`$ on failure. The list and coefficients may depend only on the design and the request. Use base-two logarithms throughout. No entries are free.

**Claim.** Each of the following estimates, uniform in all the parameters and all real spaces, is equivalent to $`T(u)=\Omega(u^2/\log u)`$ in the [original cubic model](../../../SPRINT.md).

* For every probability law $P$ supported on successful words, with $`s=\mathbb E_P c`$ and $`h=m-H(P)`$,

```math
 d=O(Bs+rh). \qquad (1)
```

* For the uniform sign word $X$, with failed words contributing zero,

```math
 \mathbb E_X (2L)^{-c(X)/r}\le 2^{-\Omega(d/r)}. \qquad (2)
```

In particular, on a fraction $`\delta`$ of successful words one may use their **conditional mean** cost and $`h=\log_2(1/\delta)`$. When that mean is sufficiently small compared with $`d/B`$, (1) would force $`\delta\le2^{-\Omega(d/r)}`$. Conversely, a sequence with $`Bs+rh=o(d)`$ would give exact full-grid dictionaries beating the matching rate on an unbounded sequence. No such sequence is obtained here.

To pass between the two tests, call the left side of (2) $Z$. If $`Z\gt0`$, normalize the weights $`2^{-m-Bc(x)/r}`$ by $Z$ to a law $Q$. Expanding relative entropy gives

```math
 h+Bs/r = D(P\Vert Q)-\log_2 Z.
```

The minimum over $P$ occurs at $Q$. The case $`Z=0`$ is vacuous. This also explains why arbitrary weights can matter even for exact recovery.

## Input and proof plan

Use CONSTRUCT's [all-sign equivalence (12)](https://github.com/amcnamara/research-complexity/blob/a8e73cbb0be26210fc4d5ff9373bae7da8125af3/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-union/average.md) at `a8e73cbb0be26210fc4d5ff9373bae7da8125af3`. It gives precisely the special case of (1) with $`h=0`$ as an equivalent target. That case proves one implication. For the other, assume the all-sign estimate on **every** rectangular space, with its own dimension, measurement count and uniform mean. We build such a scheme from the partial one.

The difficulty is that flipping arbitrary rows of $W$ can take it outside $E$. Also, knowing how to describe a long correction with few bits does not ensure it can be evaluated with a short list from polynomial storage. We use three successful words and store corrections on intervals of rows. Only the total number of intervals affects access.

### Put the answers in a common output space

First $`r=O(s+rh)`$. This is immediate if $`h\ge1/8`$. Otherwise the total variation distance of $P$ from uniform is at most $`\sqrt{h\ln(2)/2}\lt 1/4`$. To see this, group by the event maximizing the probability difference and use the second derivative of binary divergence in the first argument, at least $`4/\ln 2`$. Under uniform signs the mean answer rank is at least $`r/2`$. Indeed take a nonzero minor of order $r$ of the linear pencil $`T_v:W\mapsto W^\top v`$. At a point of rank $k$ its determinant vanishes to order at least $`r-k`$, by expansion in the columns around that point. [Dvir, Kopparty, Saraf and Sudan, Lemma 8, p. 9](https://www.math.toronto.edu/swastik/multiplicities.pdf#page=9) bounds mean multiplicity for a nonzero polynomial of total degree at most $r$ on a product of two-element sets by $`r/2`$. The field here is real and both signs occur in the test grid. [DIMENSION](../tickets/slq-dimension/tiles.md) uses the same multiplicity theorem on directional degree. Thus under $P$ the mean rank is at least $`r/4`$. A list of $c$ scalar readings gives rank at most $c$, proving the assertion.

Choose a real direction $v$ attaining rank $r$. For every $`W\in\ker T_v`$ and every $z$, $`T_z W\in\mathrm{im}\,T_v`$. In bases where $`T_v`$ has an identity block of size $r$ and zeros elsewhere, border that block by one further row and column in $`T_v+tT_z`$. The coefficient of $t$ in the determinant is the corresponding entry of the map from kernel to cokernel, and the determinant vanishes identically. This is the [bounded rank argument](2026-12-31-observations.md#common-observations) used with DIMENSION, here applied to the data side.

Restricting to this kernel costs $r$ data dimensions. All answers there, even sums from different blocks, lie in one fixed $r$-space. This matters when paying for an interval. Take scalar multiples of the identity of side $m$. Each answer has rank at most one, but $m$ independent blocks tested on the respective vectors $`2e_i`$ give a sum of rank $m$. A rank estimate for one block cannot be applied directly to the stack.

### Reduce the dimensions and fix the unused signs

Let $A$ be the support of $P$. Its span has codimension at most $h$ since a space of dimension $k$ contains at most $`2^k`$ sign vectors by pivot projection and $`\log_2|A|\ge H(P)`$. The subspace of $`\ker T_v`$ invisible to $A$ has dimension at most $`rh`$. Indeed, extending a basis of the span to a basis of all row directions adds at most $h$ maps of rank at most $r$, and all row directions together separate the data. Choose a complement $`E_0`$ of that invisible part inside $`\ker T_v`$, of dimension $`d_0\ge d-r-rh`$. If it is zero we are done. The $L$ readings separate it, so $`1\le d_0\le L`$.

First use coordinates on the common output space, equivalently a fixed linear output transformation. Keep the rows and columns of $`d_0`$ pivot positions on $`E_0`$. Projection onto the resulting rectangle is an isomorphism onto a space $F$ with $n$ rows and $q$ columns, each at most $`d_0`$ and with $`q\le r`$. Use its inverse for storage. Condition $P$ on the signs of the discarded rows. The mean of the conditional mean costs is $s$. The mean deficiency on the retained signs is at most $h$, by the entropy chain rule and the bound of one bit per discarded sign. Some fixed fill thus gives both conditional mean $`s_0\le3s`$ and conditional deficiency $`h_0\le3h`$, by Markov's inequality. A zero mean already forces zero almost surely. Call this conditional law $`P_0`$.

On the support of $`P_0`$ the old readings on the fixed lift of $`M\in F`$ yield

```math
 M^\top a + C(M),
```

where $C$ is the fixed contribution of the discarded rows in the new output coordinates. Its rank is at most $q$. Write $`c_0(a)`$ for the old charge with the fill.

### Make uniform signs with a correction of controlled probability

Stack $`b=L`$ independent data blocks from $F$ vertically, of total dimension $`bd_0`$, row count $`N=bn\le L^2`$ and the same $q$ outputs. Write $`\mu=P_0^{\otimes b}`$ and $`H_*=N-H(\mu)=bh_0`$. The cost $`c_*(a)`$ sums the $b$ old charges. We couple three independent words $`A_1,A_2,A_3`$ of law $`\mu`$ to a uniform sign word $X$ of length $N$. For

```math
 Y=A_1+A_2+A_3-X
```

there is a fixed **product** law $`\nu`$ on the five letters $`-4,-2,0,2,4`$ with each coordinate atom at least $`1/(8N)`$ and

```math
 D(\mathcal L(X,Y)\Vert U\otimes\nu)=O(H_*+1), \qquad (3)
```

where $U$ is uniform. The sums are ordinary integers.

Expose one coordinate at a time. Given the full past, draw the next three signs independently from their respective conditional probabilities $`p_1,p_2,p_3`$ of a plus. The past includes previous random choices but the three word transitions use only their own prefixes. Call a prefix severe if its conditional probability differs from $`1/2`$ by more than $`1/6`$. Write $`\rho_i`$ for the probability of a severe prefix at position $i$ under a single word. With $`z_i`$ denoting that word's random conditional probability at position $i$,

```math
 \sum_i\rho_i\le36\sum_i\mathbb E(z_i-1/2)^2=O(H_*).
```

This follows by applying $`1-H_2(p)\ge2(p-1/2)^2`$ to the entropy chain rule. The scalar inequality follows from the second derivative of binary entropy.

When fewer than two prefixes are severe, favor the sign with larger expected count, breaking a tie in favor of plus. Let $`f\ge1/2`$ be its expected fraction and $a$ the probability that all three signs favor it. Then $`a\le(2/3)^2=4/9`$. On unanimous triples take their sign for $`X_i`$. On a mixed triple with favored fraction $w$ choose the favored sign with probability

```math
 wt,\qquad t=\frac{1/2-a}{f-a}.
```

Here $`0\le t\le1`$ and $`a+(f-a)t=1/2`$. Thus $`X_i`$ is fair conditional on the full past and $`Y_i`$ is in $`\{-2,0,2\}`$. When at least two prefixes are severe use an independent fair sign. This preserves the uniform word and may require $`\pm4`$.

For comparison, three fair signs followed by a uniformly chosen member give a fair sign independent of the sum of the other two. That sum has law $`\lambda=(1/4,1/2,1/4)`$. On the first branch the conditional divergence of the resulting pair from this comparison is $`O(\sum_{\ell=1}^3(p_\ell-1/2)^2)`$. Indeed one can first keep the whole triple. The independent input bits cost this much, and the changed mixed choice has baseline parameter $w$ equal to $`1/3`$ or $`2/3`$, with

```math
 |w-wt|\le18(f-1/2).
```

Use $`D(\mathrm{Ber}(z)\Vert\mathrm{Ber}(w))\le(z-w)^2/(w(1-w)\ln 2)`$ from $`\ln t\le t-1`$. Also $`(f-1/2)^2\le\sum_{\ell=1}^3 (p_\ell-1/2)^2/3`$ by convexity. Unanimous choices coincide. Forgetting the triple cannot increase divergence by the log-sum inequality.

Give the two extreme letters total mass $`\tau_i=(\rho_i+1/N)/4`$, split evenly, and give the central three letters law $`(1-\tau_i)\lambda`$. These are the factors of $`\nu`$. On the first branch this adds $`-\log_2(1-\tau_i)=O(\tau_i)`$. The second branch occurs with probability at most $`3\rho_i^2`$ by independence of the three prefixes before conditioning. Its conditional divergence is at most $`O(1+\log_2(1/\tau_i))`$ by the smallest reference atom. Its mean contribution is $`O(\rho_i)`$, including zero at $`\rho_i=0`$. Apply the chain rule and convexity of divergence when replacing the full past by the past pairs alone. Summation gives (3).

### Replace the random correction by a fixed dictionary

For each $x$ let $`g_x`$ be the conditional mean of $`\sum_{\ell=1}^3 c_*(A_\ell)`$ given $`X=x`$. Let $`S_x`$ consist of corrections $y$ attainable with this $x$ by some triple in the support with total charge at most $`2g_x`$. Its conditional probability under the coupling is at least one half. Put $`p_x=\nu(S_x)\gt0`$. By grouping into the event and its complement, (3) gives

```math
 \mathbb E_U\log_2(1/p_x)\le 2\big(1+D(\mathcal L(X,Y)\Vert U\otimes\nu)\big)
 =O(bh_0+1). \qquad (4)
```

Indeed the binary divergence with first probability at least one half is at least $`\tfrac12\log_2(1/p_x)-1`$.

Set $`R=2L`$. We can choose polynomially many fixed row vectors, each supported on a single interval, so every $x$ admits some $`y\in S_x`$ equal to the sum of at most

```math
 1+\frac{\log_2(1/p_x)}{\log_2 R} \qquad (5)
```

of those vectors. The intervals partition the rows.

For a fixed $x$ and a currently fixed prefix of the correction having positive conditional success probability $p$ under $`\nu`$, expose a fresh random suffix from the product law. Stop at the first nonempty extension where the conditional success probability reaches at least $`Rp`$, or at the end. At every stop the remaining probability is at most $`8NRp`$, because one letter has probability at least $`1/(8N)`$ and the preceding probability was below $`Rp`$. Its mean over the stopped partition is $p$ since the stopped prefixes partition the suffixes into disjoint cylinders. Thus a suffix has probability at least $`1/(8NR)`$ of a stop with positive remaining probability.

For each starting position, take $`64N^2R`$ independent suffix samples and keep **all** their nonempty prefixes as interval vectors, zero outside the interval. For any fixed state the chance of no good stop is at most $`\exp(-8N)`$. There are at most $`2^N\sum_{i=0}^{N-1}5^i\le10^N`$ states, counting all words and partial corrections. The union bound gives a single choice working for all. It is essential here that the suffix law is independent of the current prefix. Any nonterminal step multiplies success probability by at least $R$ and the probability never exceeds one. The last step ends in $`S_x`$, proving (5).

### Read and decode

For a data matrix $M$ consisting of the $b$ blocks $`M_i`$, store the following once.

1. Store the old dictionary on the fixed lift of each block.
2. Store a basis of scalar output forms for $`\sum_i C(M_i)`$. This costs at most $q$ because the sum is $`C(\sum_i M_i)`$.
3. For each interval vector $v$ above store a basis of the scalar output forms of $`M^\top v`$. This costs at most $q$ per vector. The common output restriction guarantees $`q\le r`$ for the whole sum.

For a request choose the intervals, $y$ and a witnessing triple using the request alone. Sum the three old answers over blocks, subtract three times the fixed fill contribution and subtract the interval answers. The result is exactly $`M^\top x`$ since $`x=A_1+A_2+A_3-y`$. All operations use one common list that is independent of the data.

The new count $`L'`$ is at most $`bL+q+64qN^4R`$, so $`\log_2(2L')=O(B)`$. By (4), (5) and $`\mathbb E g_X=3bs_0`$, the uniform mean charge $`s'`$ obeys

```math
 s'\le6bs_0+2q+O\left(\frac{q(bh_0+1)}{B}\right).
```

The assumed all-sign estimate now gives

```math
 d_0=O\left(Bs'/b\right)
     =O\left(Bs+qh+qB/b\right)=O(Bs+rh),
```

using $`B\le b=L`$, $`q\le r`$ and the initial rank estimate. Adding back at most $`r+rh`$ dimensions proves (1).

In the reverse construction, if $`(Bs+rh)/d`$ tends to zero then $`d_0/d`$ tends to one and $`s'\log_2(2L')/(bd_0)`$ tends to zero. The intermediate storage is polynomial in $L$. To restore the **exact original cap**, use [CONSTRUCT's conversion from mean to maximum](../tickets/slq-union/average.md#from-average-to-worst-case) on the full sign cube of this new space. It uses signed permutations, fixed right multipliers and a common mask, then two sign calls for bits. With $`L''`$ the resulting number of binary labels, [the integer lift (1)–(3)](../tickets/slq-union/binary.md#from-a-binary-scheme-on-a-subspace-to-the-whole-grid) takes $`u=(2L'')^8`$, uses at most $`u^3`$ stored scalars eventually and has worst cost $`o(u^2/\log u)`$. The growth is unbounded since $`r\ge1`$, $`r=O(Bs+rh)`$ and $`L\ge d_0`$. The lift includes the signed digit construction by CONSTRUCT with parallel TENSOR batching, the supervisor count calculation and [Lee v2, Lemmas 5.1–5.2 and (7)](https://arxiv.org/pdf/2612.07975v2#page=7). CHECK's [review](../tickets/slq-check-address/review.md) covers the signed upper bound, leaving the reductions here and in `slq-union` as author arguments.

## Adverse cases and scope

The term $`rh`$ is necessary even with no unused row or output. Take $k$ pairs of rows $`(w_i,-w_i)`$ with freely varying vectors of length $j$. The $`2^k`$ words agreeing within every pair have identically zero answers. With the uniform law on these words, $`s=0`$, $`h=k`$, $`r=j`$ and $`d=kj=rh`$. Giving the other words arbitrarily small positive probability and storing the $d$ free entries makes the sign support full while the mean charge tends to zero. In [CONSTRUCT's balanced example](../tickets/slq-union/average.md#adverse-case-for-mixing-the-two-hypotheses), $`r=m^2`$ and the deficiency is at least one bit, so that case also pays for the hidden dimension.

For all matrices of shape $`m\times j`$ one has $`r=j`$. The condition $`h=o(m)`$ recovers the scale of [CONSTRUCT's dense-sign test](../tickets/slq-union/binary.md#from-a-dense-sign-family-to-all-signs). For arbitrary subspaces the sufficient deficiency is $`o(d/r)`$ when $`Bs=o(d)`$. These are criteria for a counterexample to the lower bound. Neither that bound nor a violating family has been established. The original three controls are unchanged. The final scheme must cover the entire integer grid, must select the same list for all outputs, and permits dense cancellation. No count treating different lists as independent enters the estimate. No new conclusion about either physical cost follows.

## Prior work and checks

[Li and El Gamal, Theorem 1, v4, p. 2](https://arxiv.org/pdf/1701.02827v4#page=2) represent a random output using the input and an independent seed, with a conditional information bound. An index describing a whole correction can still range over more than polynomially many possibilities. Here the product reference and the stopping argument implement correction by short lists from a fixed polynomial store. [Asadi, Golovnev, Gur and Shinkar, Theorem 3, v1, p. 25](https://arxiv.org/pdf/2202.08996v1#page=25) treats success averaged over data and queries over a prime field. We require correctness on every datum of a real space throughout the support. Neither coding nor finite-field theorem is a premise. The local program and literature searches were incomplete. I checked the linked statements in the primary texts. Priority is open.

* [SignCompletion.lean](SignCompletion.lean) checks the unanimity bound, the fair choice and its squared change, the mass estimate for a stopped partition, and iteration of the multiplicative jumps. All four axiom reports on Lean 4.19.0 with `--trust=0 -DwarningAsError=true` give only `propext`, `Classical.choice` and `Quot.sound`. The rank, entropy, joint law, existence and asymptotic arguments are by hand.
* Run `python3 -B sign_completion.py` here. It computes rational probabilities, exhausts triples and 48 targets over four laws, checks costs against a deliberately uneven charge, checks all feasible prefix states and decodes both outputs on every matrix unit. These synthetic charges test the selection step separately from the linear identities. For frozen signs, 15 of 16 words require an extreme letter and the small interval test uses four pieces. The pair example is checked through ten signs. A separate two-block example grows from individual rank three to joint rank four before the common output restriction. After restriction it checks 16 requests on eight data units. Omitting the fixed fill correction breaks all 32 output maps.
* Replayed [the parent balance test](../tickets/slq-union/balance.py) and [the parent Lean lemmas](../tickets/slq-union/Balance.lean) at the above immutable revision. These include all 16 sign requests on 128 units and the partial-coverage example on 5,460 requests. These checks have no independent review status.
