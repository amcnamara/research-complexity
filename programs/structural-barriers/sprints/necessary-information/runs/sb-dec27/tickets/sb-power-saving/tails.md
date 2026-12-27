# Conditional forecasts with logarithmic precision cost

**Candidate lemma for the [chain obligation](../../../../../../OBLIGATIONS.md).** At a fixed margin, an alternating walk can have polynomially small directional tails on surviving paths at logarithmic communication cost. The forecasts always refer to the original walk at the chosen transcript. Discarding edges serves only to prove existence of endpoints.

## What to replace

In the [previous parameter choice](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md#parameters-and-transcripts), suppose there are $n$ rectangles and $R$ reverse bits. To get a power saving from the displayed budgets one would take the two sparsities $`\rho,\sigma`$ polynomially small, with $`2^R H_2(\rho)`$ also polynomially small. Then $`a=\rho^2\sigma/16`$ and (3) there require variance precision $`\delta=O(a^2)`$ or finer. The [old variance refinement](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/refinement.md#refining-until-scalar-projections-concentrate) budgets order $`1/\delta`$ probes for a direction and can require reverse messages. Even one such reverse block in a move that is retained gives a superpolynomial table allowance by that accounting. The final analysis-only move is free, but any earlier move can be retained. This identifies a loss in the guarantee, without ruling out a cheaper protocol.

We instead remove transitions on which some chosen direction has a **constant** deviation. We arrange that the union removed has small global mass and that each direction has very small residual tail, uniformly in the conditioning value. We need the first bound only at an absolute constant. The second bound will control returns even to small sets.

## Statement

Take any joint law of finite $X,Y$ and a vector $`f(X)`$ of norm at most one in a finite dimensional real Hilbert space. Use $`K=10^{10}`$, $`\tau=10^{-14}`$. At a current deterministic two-way transcript $C$ put $`U=(X,C)`$, $`V=(Y,C)`$. Define $`F_0=f(X)`$ and $`F_{j+1}`$ as the conditional mean of $`F_j`$ given the opposite variable, starting with $V$. Write $P$ for expectation given $V$ on functions of $U$, so $`F_{2k}=T^k f`$ with $`T=P^*P`$. Work on positive marginal atoms.

At each stage specify any $`0\lt\theta\lt1`$ and one designated forward block from $U$, both rules chosen for the current law before the stage. The precision is one number for the whole stage. There exists an absolute integer $M$ such that, starting from the empty transcript, in at most $M$ stages we achieve all of the following.

1. Each retained stage appends the designated block and at most $`L\log_2(2/\theta)`$ further bits in total, with $L$ absolute. Directions and maximum lengths of the messages are fixed for that stage.
2. At the stopping stage retain the transcript **before** its extension. Appending just its designated block increases $`\|P f\|_2^2`$ by at most $`10^{-100}`$, where the subscript includes the law.
3. At that same pre-extension transcript there is a set of good edges of the joint law of $`U,V`$ with bad mass below $`10^{-24}`$. For every $`0\le j\lt2K`$, every value $v$ of the variable supporting $`F_{j+1}`$ and every unit direction $e$,

```math
\Pr\big[\text{good edge},\ |\langle F_j-F_{j+1},e\rangle|\gt\tau
 \mid \text{opposite variable}=v\big]\le\theta .
\qquad (1)
```

Here and below either orientation uses the very same set of edges. Null joint pairs may be declared bad. In a zero dimensional space the direction conditions are vacuous.

## Lists and sketches

At a stage use the old forecasts throughout. For fixed $`j,v`$ repeatedly pick a unit direction whose event in (1), restricted to as yet unremoved edges at $v$, has conditional mass greater than $`\theta`$. Charge and remove that part of the event. Stop when no such direction exists. This takes at most $`1/\theta`$ directions, since the charges are disjoint. Start afresh for each $`j,v`$. Declare an edge bad if removed on **any** list. Then (1) holds by construction, also for directions outside the lists. We must still bound the mass lost.

For each $j$ append a sketch from the side holding $`F_j`$. The opposite side can estimate $`\langle F_j,e\rangle`$ within $`\tau/4`$ simultaneously for all directions on its own list except with probability at most $`\beta=10^{-60}`$ over the input law. The lists need no transmission. To see this, lift $`F_j`$ to a unit vector by an additional coordinate and extend $e$ by zero. Send the signs of independent uniform hyperplanes through zero on the lifted vector. The disagreement probability is the angle divided by $`\pi`$, by rotation in their plane. Taking the cosine of $`\pi`$ times the observed disagreement fraction gives the estimate. With

```math
l=\left\lceil 8\pi^2\tau^{-2}\ln\!\left(\frac{2}{\beta\theta}\right)\right\rceil
```

bits, the bounded independent sample inequality gives failure at most $`\beta\theta`$ per direction. Take a union bound on the given list for each input pair, then fix the planes by averaging. Public descriptions can store all the finite tables. Thus all $2K$ sketches cost at most $`L\log_2(2/\theta)`$ bits, for instance with $`L=10^{44}`$. Both sides use just their old variables, so the order of appending these and the designated block can be fixed.

Write $`H_{j+1}`$ for the mean of the **old** $`F_j`$ given the **extended** opposite variable, and $`a_j=\|H_{j+1}-F_{j+1}\|_2^2`$. The opposite side chooses the first listed direction with estimated absolute deviation from the old mean above $`\tau/2`$, changing its sign so the estimated deviation is positive. Set $D$ to that signed vector, or zero if no choice exists. If all estimates are accurate, any edge removed at this $j$ forces selection, and every selection has actual signed deviation at least $`\tau/4`$. On an inaccurate edge the deviation is at least $-2$. If $`m_j`$ is the total mass removed at this $j$, conditioning and Cauchy–Schwarz give

```math
\begin{aligned}
(\tau/4)(m_j-\beta)-2\beta
&\le\mathbb E\langle F_j-F_{j+1},D\rangle\\[0pt]
&=\mathbb E\langle H_{j+1}-F_{j+1},D\rangle
\le\sqrt{a_j}.
\end{aligned}
\qquad (2)
```

In particular if every $`a_j\le10^{-100}`$ then $`m_j\le\beta+4(10^{-50}+2\beta)/\tau\lt5\cdot10^{-36}`$. Summing over $2K$ indices suffices. This selection argument uses the information available **after** the sketches, even though the bad sets and forecasts all refer to the old law.

## A bounded number of stages

Use the [alternating projection argument](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/refinement.md#uniform-bound-on-the-number-of-changes) at constant precision. For completeness denote the recomputed forecasts by primes and let $`b_j=\|F'_j-F_j\|_2`$. Nested information, norm at most one and contraction yield

```math
\begin{aligned}
a_j &= \|H_{j+1}\|_2^2-\|F_{j+1}\|_2^2
 \le\|F'_{j+1}\|_2^2-\|F_{j+1}\|_2^2+2b_j,\\[0pt]
b_{j+1}&\le b_j+\sqrt{a_j},\qquad b_0=0.
\end{aligned}
```

Indeed $`\|F'_{j+1}-H_{j+1}\|_2\le b_j`$. Over $m$ extensions, averaging and telescoping show

```math
\bar a_j\le m^{-1}+2\sum_{i\lt j}\sqrt{\bar a_i}
\le D_0^2 m^{-1/2^j},\qquad D_0=1+4K .
```

For the last inequality induct on $j$, using $`1+4K D_0\le D_0^2`$. Thus one may take

```math
M=(10^{100}\cdot 2K D_0^2)^{2^{2K}}.
```

At some extension by then $`\sum_{j\lt2K} a_j\le10^{-100}`$ by averaging. Stop at the first such extension. Part 2 of the statement follows by nested projection since the block alone gives no more information than the extension. Part 3 follows from (2). The stage count is independent of the sequence of precisions.

## Returning on good paths

All operators in this section use the stopping transcript **before** extension. For a function $u$ of the supplier let

```math
G u=\mathbb E[1_{\text{good}} u(U)\mid V],\qquad L_0=G^*G .
```

The adjoint is the reverse conditional expectation with the same edge indicator. The kernel $`L_0^k`$ counts paths of $2k$ alternating draws on which every edge is good, at their original probabilities. It preserves nonnegativity, has row sums at most one and is positive semidefinite. Define $`S_*=\{U:L_0^K1(U)\ge1/2\}`$. Each half step of the original stationary walk has bad probability below $`10^{-24}`$, hence $`\Pr[S_*^c]\le4K\cdot10^{-24}`$. On $`S_*`$ survival is at least $1/2$ at every earlier step.

Let $A$ be any set of suppliers, $`1\le k\le K`$ and $`\eta\gt0`$. Write $`J=A\cap S_*\cap\{L_0^k1_A\lt\eta\}`$. By Cauchy–Schwarz for the positive semidefinite form,

```math
\frac{\Pr[J]^2}{4}
\le \langle1_J,L_0^k1\rangle^2
\le \langle1_J,L_0^k1_J\rangle\langle1,L_0^k1\rangle
\le\eta\Pr[J].
\qquad (3)
```

Thus $`\Pr[J]\le4\eta`$. Excluding the low-survival starts **once**, before choosing $A$, lets us apply this bound even to very many rare events.

For any start $`W_0=U`$ and any fixed direction $e$ of norm at most one, let $`W_1,\ldots,W_{2k}`$ be the alternating draws. At half step $r$, given the past, the two consecutive forecasts are $`F_{2k-r+1}(W_{r-1})`$ and $`F_{2k-r}(W_r)`$. By (1), the probability of a good step with absolute projected difference above $`\tau`$ is at most $`\theta`$. A union bound and telescoping give

```math
\Pr\big[\text{all steps good},\ |\langle f(W_{2k})-T^k f(U),e\rangle|\gt2k\tau
 \mid U\big]\le 2k\theta.
\qquad (4)
```

A direction may depend on the start. There is no conditioning on survival in (4). If $`L_0^k1_A(U)\ge 8K\theta`$, for **any two specified** directions there exists a good path to $A$ meeting both projection tolerances, since their combined failure mass is at most $`4K\theta`$. Different directions may use different paths. This is the form needed to compare a pair of tiles for each observer.

The argument is a hand proof. Its use for the chain still requires the transcript simulation, a sign test and decoding in the presence of overlaps.
