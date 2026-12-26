# Transferring a signed advantage at depth three

At every large native order $V$, let $`N=\binom V2`$, $`\ell=\log_2 N`$ and $`q=\lfloor\ell\rfloor`$. Use HALF-CLIQUE (HC) with threshold $`\lceil V/2\rceil`$ and the [single input-independent law and depth-three cost assumptions](restart.md#model) at `5597631ca8889a19dd8ab15036c40b7d118fd0a3`. Suppose success has probability at least $`(1+\gamma_N)/2`$ at **each** word of weight between $`N/3`$ and $`2N/3`$. No ordinary-size assumption is required.

## One choice of fixed edges

With $A$ chosen for the truncation in the model, take the constants in [(1) of the anchored comparison](../sim-limit-raw/anchor.md#parameters-and-comparison) at `4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d`. In particular $`\lambda,\beta\gt0`$, $`\beta=\lambda/16`$, $`1/\beta`$ is an integer and $`\delta=V^{-\lambda}`$. Put

```math
v=\lfloor V^\beta/2\rfloor,\qquad t=\lceil v/2\rceil,\qquad
n=\binom v2,\qquad b=\lfloor V/4\rfloor,\qquad L=\binom b2 .
```

Join a fixed clique on $`\lceil V/2\rceil-t`$ vertices completely to a pool of $b$ vertices and isolate all others. All pool words have total weight in the promised interval eventually. The limiting extreme weight fractions are $`1/2`$ and $`9/16`$. The ambient label asks for a clique of size $t$ in the pool.

Use these pins to define **one** cost $`F=F_N`$ by [equation (4)](restart.md#the-minimum-cost-on-the-restricted-function), with $p$ uniform on $`I=[5/32,3/16]`$ and $X$ a product pool graph of bias $p$. The query optimization and its fallback take place before any data set is chosen. The following conclusions use the same cost.

* **Arbitrary positive continuation.** If $`\gamma_N\ge 1/N`$, then HC at order $v$ has one exact positive circuit for every band of $d$ consecutive weights satisfying

```math
1\le d\le n+1,\qquad (d-1)F\le c_0 N\gamma_N . \qquad (7)
```

The constant $`c_0\gt0`$ and one polynomial size degree work for all starts and orders. When $`F=0`$ this includes the whole cube. In particular $`F=O(\ell^{5/2})`$ always suffices as an upper estimate.

* **Positive logic on weight cuts and clipped band answers.** If each such answer is exact on at most $D$ consecutive weights and clipped to zero below and one above, for $`1\le D\le\ell^c`$ with any fixed $c$, then

```math
N\gamma_N\le O(DF)+o(1). \qquad (8)
```

This second claim concerns the prescribed continuation. The comparison attaining its worst-case order requires a separate supply of the positive answers.

## Two sizes of live vertex set

Independently choose a uniform set $S$ of $s$ pool vertices and leave its internal edges $`E(S)`$ live, fixing every other pool edge from $X$. The analytical masks from the read procedure are independent of this choice and distinct from the geometric restriction. Use $`s=v`$ for (7) and $`s=2v`$ for (8).

For either size, except with probability below every inverse polynomial in $V$, every outside pool vertex sees at most $`s/5`$ neighbours in $S$ and the outside pool has no clique larger than $`s/32`$. Indeed $`p\le3/16\lt1/5`$ gives the first by Hoeffding and a union bound. For the second, at $`j=\lfloor s/32\rfloor+1`$ the failure probability is at most $`b^j(3/16)^{\binom j2}`$. A clique meeting the outside then has at most $`s/5+s/32\lt t`$ vertices. This gives the correct label for **all** internal completions. In particular the first size gives native HC on $v$ vertices.

Write $`T_S`$ for the restricted transcript. Its probability $`\xi_s`$ of needing at least two internal positions satisfies

```math
\xi_s\le 2V^{-6}+(q V^{1/100})^2(s/U)^3,\qquad
U=\lfloor bV^{-1/8}\rfloor,\qquad n\xi_s=o(1/N). \qquad (9)
```

This is the [support argument (9)](../sim-limit-raw/bands.md#restrictions). For each actual answer, expand over all earlier paths, taking their outcome conditions and the corresponding next frozen test. Pushing complements down keeps a signed circuit of constant depth and polynomial size since $`2^q\le N`$. A further level of guard depth changes only a constant in the [clique switching estimate (6)](../sim-limit-shallow/switching.md#iteration-and-the-support-bound) at `9a99866c5e800af2857eca8ea9f3e911494447ee`. At a uniform intermediate set of size $U$ all $q$ descriptions have at most $`V^{1/100}`$ relevant edges each outside the stated exceptional mass. Two distinct survivors in the final uniform thinning require at least three vertices. Multiplying by $n$ gives exponent at most $`2/100+5\beta-21/8\lt-2`$ in $V$ apart from logarithms.

## Unrestricted branches

Take $`s=v`$. As in [the joint estimate for a marked continuation](../sim-limit-raw/reads.md#the-continuation-at-a-queried-edge), let $`A_e`$ indicate that at one of $`X^{e=0},X^{e=1}`$ the continuation frozen at the corresponding transcript still varies over $`E(S)\setminus\{e\}`$ with that setting fixed. Let $`b_e`$ be the normalized read probability of [the restarted tree](restart.md#signed-and-unsigned-estimates). Its basic properties hold for each fixed $p$. In particular a transcript pivot has $`b_e=1`$. We need

```math
J=\mathbb E\sum_{e\in E(S)} b_e A_e
=O\left(\frac nL V^{-\lambda}\ell^6\right).
\qquad (10)
```

Here are the changed costs in the older proof, including both uses of the mask retention.

1. Fix $X$, the draw and the queries. Conditional on $`e\in E(S)`$, the set $S$ is uniform with the two endpoints prescribed. The [anchored comparison (2)](../sim-limit-raw/anchor.md) compares the extreme fillings at each fixed setting of $e$ to independent additions and deletions at rate $`\delta`$, up to $`V^{-1/2}`$ per comparison. Apply it to the frozen positive continuation before changing any other edges.
2. In the sum on queried positions, membership of $e$ is invariant under its own value. The sum over its two possible settings is therefore bounded in expectation by eight times the term at the actual setting, since each bit probability is at least $`1/8`$. Enlarge the independent shifts to the whole pool by positivity. For the resulting $`X^+,X^-`$ put $`G=C_{T(X)}(X^+)-C_{T(X)}(X^-)`$ for frozen continuations $`C_t`$. This single gap in $`[0,1]`$ bounds the corresponding gap omitting any marked position. Using the query tail from (5) and the marginal $`n/L`$ gives

```math
J\le\frac{n}{L\theta}\left(O(\ell V^{-1/2})+
            O(\ell)\mathbb E G+O(LN^{-6})\right).
```

3. For the actual output $`y(X)=C_{T(X)}(X)`$, bound $G$ by $`y(X^+)-y(X^-)`$ plus indicators of a transcript change in either shift. The mean of the signed difference is at most $`O(\delta)`$ by integrating the bounded output mean at the two translated biases $`(1-\delta)p+\delta`$ and $`(1-\delta)p`$. For a change of transcript, couple each ordered pair by independent uniform arrival times. At any bias in $`[1/8,1/4]`$ the sum of the pivotal probabilities is at most $`O(\ell/\theta)=O(\ell^3)`$ by (5) and forcing. Each shifted interval has length at most $`\delta`$ and is inside this range eventually. Integrate the pivotal sum, conditioning on each edge's arrival time, to bound the probability of a change. Thus $`\mathbb E G=O(\delta\ell^3)`$. Since $`\theta^{-1}=O(\ell^2)`$, this proves (10).

In particular $`nJ=o(1/N)`$ since $`4\beta\lt\lambda`$. Write $`y_S`$ for the restricted output. Apply the [two literal replacements](../sim-limit-raw/bands.md#remove-both-signs-of-a-literal) to the truncated law, with $`b_e`$ in place of the earlier mark.

* Discard to zero if $`T_S`$ has at least two relevant positions or if it has one and $`y_S`$ has at least two. The latter case forces $`b_e=A_e=1`$ at the unique transcript position $e$, as one of its two settings leaves a variable output with the transcript fixed. The total discard probability is at most $`\xi_v+J`$.
* On other draws replace a single literal $`x_e`$ by zero with probability $`b_e`$, or a literal $`1-x_e`$ by one with certainty. A falling output forces a change of transcript by positivity, hence $`b_e=1`$ in this case. The change of mean is $`-a x_e`$ for $`a=b_e`$ and $`a=-1`$ respectively.
* In every other case take $`a=0`$. Keep constants and use the frozen positive continuation when $`T_S`$ is constant and $`y_S`$ has at least two relevant positions.

On constants or single literals outside the discards, $`P=\sum_{e\in E(S)} b_e\Delta_e y`$ equals $a$. If the transcript is constant but the output depends on at least two positions, for each internal $e$ at least one setting leaves a variable function of the other edges. Then $`A_e=1`$ for every such $e$. Therefore

```math
\mathbb E|P-a|\le n(\xi_v+J)+J=o(1/N).
```

By independence of $S$, each position in the full signed sum of (6) enters $P$ with probability $`n/L`$. Thus $`|\mathbb E a|\le O(n F/N)+o(1/N)`$, including the exceptional tree term. Condition **now** on the good exterior event. The same bound holds since $`|a|\le1`$ and the failure probability is superpolynomially small. The discard probability remains $`o(1/N)`$.

Finally label $S$ with the data vertices by an independent uniform bijection. For each data input $x$, every previously selected edge has mean $`|x|/n`$ over these labels. Relative to the original acceptance probability averaged over good embeddings the new mean changes by

```math
-\mathbb E[a\mid\text{good}]\,|x|/n+o(1/N),
```

uniformly, including truncation and discards. All these embeddings have the intended label, and success was pointwise under one law. The difference in drift between any two weights of a band is bounded by $`O((d-1)F/N)+o(1/N)`$, since $`d-1\le n`$. Under (7) take $`c_0`$ small enough to keep the mean separation between yes and no at least $`\gamma_N/2`$ eventually, also when $`F=0`$.

Take $`m_0=\lceil 2^{10}(n+1)/\gamma_N^2\rceil`$ independent positive circuits. The probability of any empirical mean error above $`\gamma_N/8`$ is bounded by $`2^{n+1}\exp(-m_0\gamma_N^2/32)\lt1`$. Use one successful list and an integer threshold between the two sets of counts, or a constant in the one-label case. Positive prefix counting by binary gates costs $`O(m_0^2)`$ on top of $`O(m_0(V^A+1))`$ for that list. All coins and the continuous bias have disappeared. As $`V=O(v^{1/\beta})`$, the degree is fixed. In particular $`V=(2v)^{1/\beta}`$ realizes each requested order $v$.

## Shifted comparison for clipped answers

Use the [two-weight comparison (17)–(21)](../sim-synth-mixtures/shift.md#a-comparison-of-two-different-weights) at `ac03f2bdf876f238dd30fcc5058c54fda2d82685`. Here there are **no** designated atoms or survival conditioning. We check the premises for the restarted marks. The final combination has no raw inputs other than weight cuts and clipped answers. In a fixed branch $`\tau`$ let $`U_\tau,V_\tau`$ be the responses at provisional labels zero and one. Both are nondecreasing and $`U_\tau(W)\le V_\tau(W)\le U_\tau(W+D)`$ whenever in range, by the two endpoints of each clip and positive composition.

Use $`s=2v`$, $`m=\binom{2v}2`$, and let $W$ be the total weight of the auxiliary completion, with $k$ ones in $`E(S)`$. Except for a superpolynomially small probability, $`m/8\le k\le m/4`$ by the bias interval. On this event with good exterior use the two placements

* a yes graph at $W$ by using $k$ internal edges including a $t$-clique,
* a no graph at $`W+D+2`$ by using $`k+D+2`$ internal edges of a balanced bipartite graph.

There is room since $`\binom t2\le m/8`$ and $`m/4+D+2\le v^2`$ eventually. At $`s=v`$ the typical count would be too low for the required clique. The larger size changes neither the pins nor the read cost. Both placements are central. Uniform internal vertex permutations give edge means $`u=k/m`$ and $`u+\omega`$ for $`\omega=(D+2)/m`$, with $`\min(u,1-u-\omega)\ge1/8`$.

In (6) use exactly the provisional **zero** response

```math
Y(X)=U_{T(X)}(W(X)+D+1). \qquad (11)
```

Recompute the weight on both settings in $`\Delta_e Y`$. The two arguments are in $`[W+D,W+D+2]`$ relative to the original completion. This bounded function uses neither $S$ nor any read information. When at most one internal edge affects the transcript, (20) of the cited comparison charges its increment with coefficient $`-\omega`$ and leaves at least $`1/8`$ times each branch gap $`U_\tau(W+D+2)-V_\tau(W)`$ as credit. The unique affecting edge, if present, has $`b_e=1`$. For the constant-transcript case the single gap is available in full. All other increments are nonnegative and bounded by the sum of available gaps before multiplication by their credit coefficients. For their marks use the pointwise bound

```math
\omega\sum_{e\in E(S)} b_e
\le \frac{(D+2)C_1\ell}{m\theta}
+\frac{D+2}{\theta}
 \Pr_M(|Q|\gt C_1\ell\mid X,p,\text{draw}).
```

Indeed the intersection has at most $m$ reads even on long paths. The first term is $`O(D\ell^3/m)=o(1)`$ and is paid by the credit. By (5) the second costs $`O(D\ell^2 N^{-6})=o(1/N)`$ on average, using the unconditional tail after dropping any success indicators. Multiple-position transcripts cost $`O((D+2)\xi_{2v})=o(1/N)`$ by (9), since the scaled sum has magnitude at most $`D+2`$. Failed placements cost less than any inverse polynomial even at this scale.

Thus (21), using the pointwise difference in acceptance on the two graphs before truncation and counting its $`O(V^{-10})`$ loss, gives

```math
\gamma_N \le -\frac{D+2}{m}
 \mathbb E\sum_{e\in E(S)} b_e\Delta_e Y +o(1/N)
 \le O(DF/N)+o(1/N).
```

For the last step average first over $S$ independently, giving $`m/L`$, and use (6). This proves (8). In particular for $`\gamma_N\ge1/N`$ the remainder can be absorbed.

## A necessary read probability

If a clipped law has $`\gamma_N=\Omega(D\ell^{5/2}/N)`$, (8) forces $`F=\Omega(\ell^{5/2})`$, so $`R=\Omega(\sqrt q)`$. For **any** choice of exact transcript trees in (4), the random variable $`\sqrt{\min(J_B,q)/q}`$ is at most one with mean at least $2a$ for some fixed $`a\gt0`$. Its probability of being at least $a$ is at least $a$. Thus at least $`a^2q`$ live reads occur with probability at least $a$ in the joint experiment. This is an average over the truncated law, bias, masks and completions. It gives no such guarantee at each individual restriction.

For arbitrary continuations at $`\gamma_N=\Omega(\ell^{5/2}/N)`$, (7) already gives growing width if $`R=o(\sqrt q)`$, for instance width $`\Omega(\sqrt\ell)`$ if $`R=O(1)`$. The cost here uses the minimum on the restricted function, so adding redundant queries to a particular tree cannot defeat that test.

## Checks

[Pool.lean](Pool.lean) checks the crossing and join inequalities, the restart count, and the finite weighted and square-root inequalities for the last implication. All five printed axiom sets are within propext, Classical.choice and Quot.sound in the [pinned setup](restart.md#checks-and-scope). [pool.py](pool.py) checks 4,712 capacity cases and 6,048 shifted weight settings. It also checks 1,404 identities on unread product bits and 576 binomial mass ratios as independent controls. The shifted proof does not need those two controls. The probability, restriction and full circuit conclusions are hand arguments.
