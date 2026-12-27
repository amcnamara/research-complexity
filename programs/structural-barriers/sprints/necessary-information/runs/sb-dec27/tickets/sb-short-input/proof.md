# Polynomial private inputs and a linear chain lower bound

**Chain obligation.** Yes. Fixed $a=9$ and $C=8$ suffice. There are finite tasks with optimal supplier cover weight $w$ tending to infinity, private alphabet lengths bounded by $`w^C`$, a nine-bit first code at pointwise error at most $1/3$ and an exact one-bit second code, yet

```math
\min_{\text{chains}}\max(p,q)=\Theta(w).
\qquad (1)
```

The [previous constant-budget example](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/proof.md) stored information separately for exponentially many possible observer sets. Here each set is still available, but it selects a collection of **pairs**. The supplier needs only quadratically many labels. When the intersection is a singleton, all requested flags agree with a fixed reference, irrespective of which position is common.

## Task

The answer is required exactly on $`P(x,i)\land Q(y,i)`$. The separate decoders and the chain have the forms

```math
D_1(\alpha(x),y,i),\qquad D_2(\beta(x,y),i),\qquad D(B(A(x),y),i).
```

The fixed binary lengths of $`\alpha,\beta,A,B`$ include all control. Only the observer sees the first chain message and only the reader sees the second. The maps may also use independent public coins drawn after the legal triple is fixed. The first code and the chain each require success at least $2/3$ on every such triple. The second code must be exact. Public descriptions and local work are free. There is no additional channel.

Let $N$ be a sufficiently large power of two, $`s=N/4096`$, $`k=N^2`$ and $`J=[N]^2`$. Let $`E(A)`$ be all ordered pairs of **distinct** members of $A$. Use the [pair transfer lemma](https://github.com/amcnamara/research-complexity/blob/f012bddf16a397321e30f68d955eb65bdaf2b0bc/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/transfer.md) with $`F=\mathbb F_2^{10N}`$ and its fixed balanced coloring $`c:F^k\to\{0,1\}`$.

* A supplier $`x=(S,R)`$ has an $s$-subset $S$ of $`[N]`$ and an array of blocks $`R_{j,v,l}\in F`$ for $`j,l\in J`$, $`v\in[k]`$. For each $`j\in J`$ the diagonal tuple $`D_j=(R_{j,v,j})_{v\in[k]}`$ must satisfy $`c(D_j)=[j\in E(S)]`$. All such arrays are allowed.
* An observer $`y=(u,G,W,V)`$ has a slot $`u\in[k]`$, a set $`G\subseteq[N]`$, a binary linear map $`W:H_{u,G}\to F^J`$ and a table $`V\in\{0,1\}^N`$. All choices are allowed, including every false proposal for $W$.
* A reader $`i\in[N]`$ has $`P(x,i)=[i\in S]`$ and $`Q(y,i)=[i\in G]`$.

Here the map $R$ and the hyperplane use

```math
R(z)_j=\sum_{v,l}z_{v,l}R_{j,v,l},\qquad
H_{u,G}=\left\{z\in\mathbb F_2^{[k]\times J}:\sum_{l\notin E(G)}z_{u,l}=0\right\}.
```

For $`j\in E(G)`$ every unit vector $`e_{v,j}`$ lies in the hyperplane. The observer can compute a bit $`h(y)`$ locally. Define the required answer by

```math
\begin{aligned}
h(y)&=\left[\forall j\in E(G),\space
 c\left((W(e_{v,j})_j)_{v\in[k]}\right)=0\right],\\[0pt]
f(x,y,i)&=[W=R|_{H_{u,G}}]\,h(y)\,V_i.
\end{aligned}
\qquad (2)
```

On a true restriction the tested tuples equal $`D_j`$. Thus $`h(y)=1`$ exactly when $`E(S)\cap E(G)=\varnothing`$, or equivalently $`|S\cap G|\le1`$. Every legal triple already supplies one common position. Consequently the only nonzero answers arise at a singleton, including when $G$ itself has size one. False restrictions and multiple intersections force zero. All compatibility conditions on $R$ are internal to the supplier alphabet.

## Weight and private description lengths

One rectangle per position covers $P$. Conversely sample $S$ uniformly among the $s$-sets, choose a fixed compatible array for each $S$, and take $i$ uniform in $S$. A rectangle inside $P$ with $`v\ge1`$ right positions requires all $v$ in $S$. By sampling without replacement, its mass is at most $`(v/s)(s/N)^v\le1/N`$, since $`v\le2^{v-1}`$. Averaging the fractional cover inequalities proves $w=N$.

The ambient input to the linear map has $`k|J|=N^4`$ bits. Its output has $`10N|J|=10N^3`$ bits. The hyperplane has codimension one because $`(1,1)\notin E(G)`$ for every $G$. Encode a proposed map by its values on a publicly fixed basis for this hyperplane, determined by $u,G$. Therefore

```math
\begin{aligned}
\log_2 |X|&\le N+10N^7,\\[0pt]
\log_2 |Y|&\le 2\log_2 N+2N+10N^3(N^4-1),\\[0pt]
\log_2 |Z|&=\log_2 N.
\end{aligned}
\qquad (3)
```

All are at most $`N^8=w^8`$ eventually. The construction uses $`2^N`$ observer sets, each named by $N$ bits. The coloring can have a very large public description. It is fixed once per size, independently of every private input and coin draw. No description of a privately chosen coloring is omitted from (3).

## The messages

**First code.** Draw nine independent public pairs consisting of a uniform ambient vector $z$ and a uniform binary linear functional $`\lambda`$ on the output space, drawn independently. Send the nine bits $`\lambda(R(z))`$. For each probe with $`z\in H_{u,G}`$ reject if this bit differs from $`\lambda(W(z))`$. On rejection output zero, otherwise output $`h(y)V_i`$. These public vectors and functionals do not depend on the inputs.

Every true restriction passes. For a false restriction, $z$ lies in the hyperplane with probability $1/2$. Given this, the difference map on that space takes a nonzero value with probability at least $1/2$, since its kernel is proper. A random functional detects a nonzero value with probability $1/2$. False acceptance is at most $`(7/8)^9\lt1/3`$. This holds at each fixed legal triple, even simultaneously across reader positions at one fixed $x,y$. No simultaneous guarantee across proposed maps is used.

The [four-bit observation](https://github.com/amcnamara/research-complexity/blob/312495a66ce7521d00505a29e55e4032f14eef98/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/gate_cost.md#four-bits-for-the-linear-restriction-example) also applies directly. Its only geometric requirement here is a binary hyperplane of codimension one. After checking the proposed map the receiver can compute $`h(y)V_i`$ itself. This refinement is unnecessary for (1).

**Second code.** Given $x,y$, send zero if either gate in (2) fails. Otherwise send the bit at the unique intersection if one exists, with default zero for an empty intersection. The reader returns the sent bit. Varying the table entry on a valid singleton forces one bit.

**Chain upper bound.** Send the nine probes. The observer checks them and sends $V$ if the test accepts and $`h(y)=1`$, otherwise a zero table. The reader uses its own position. This gives $`p=9,q=N`$. One may instead append $S$ as $N$ membership bits to the probes and send one report bit by locating the intersection at the observer. The observer uses the same checks and defaults to zero if the intersection is not a singleton.

## Lower bound

Suppose both $`p\le N/2^{16}`$ and $`q\le N/2^{21}`$. Use the following distribution on legal triples, chosen before the public tape.

1. Draw a uniform $s$-set $S$ and an array $`R_S`$ uniform among all compatible arrays for this $S$.
2. Given $S$, independently of the array, draw $I$ uniformly in $S$ and an independent uniform $`\ell`$-set $Z_0$ in its complement, $`\ell=N/2`$. Put $`G=Z_0\cup\{I\}`$.
3. Choose a uniform independent slot $u$, the true map $`W=W_{u,G}(R_S)`$, an independent uniform table $V$ and reader $I$.

The target is always $`V_I`$. Fix a chain tape with mean success at least $2/3$ and give unused arguments arbitrary defaults. The supplier message $`M=A(S,R_S)`$ can depend on every block of the array.

### Arbitrary reports give short lists

For fixed $`m,u,G,W`$, let

```math
g_i=\mathbb E_V\left[2[D(B(m,u,G,W,V),i)=V_i]-1\right],\qquad
\Lambda(m,u,G,W)=\{i\in G:g_i\ge1/6\}.
```

The [squared-bias inequality](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean) yields $`\sum_i g_i^2\le 2q\ln 2`$. Indeed for a fixed report the signed agreements with the table are independent fair signs. Their sum weighted by $`g_i`$ has exponential moment at one bounded by $`\exp(\sum_i g_i^2/2)`$. For the chosen report, the exponential is at most the sum over all $`2^q`$ reports and the mean score before exponentiation is $`\sum_i g_i^2`$. Jensen's inequality gives the stated bound. Hence

```math
|\Lambda|\le72q,\qquad
\Pr[I\in\Lambda(M,u,G,W)]\ge1/5.
\qquad (4)
```

For the second inequality the bias at the target averages at least $1/3$. It is at most one if listed and below $1/6$ otherwise. No assumption on the format of the report was used.

### Replacing the array by one public reference

For fixed $S$ take $`\nu`$ to be the law of $G$ in step two. Its support obeys $`|S\cap G|=1`$. The analyst knows the unique $`I=I(S,G)`$ on this support. Use the Boolean tests

```math
T_{u,m,G}(W)=[I(S,G)\in\Lambda(m,u,G,W)]
```

there and zero elsewhere, for the entire menu of $`2^p\le2^N`$ messages. For fixed $S,R_S$ the actual hit probability is $`\mu_{A(S,R_S)}(R_S)`$ in the notation of the [transfer lemma](https://github.com/amcnamara/research-complexity/blob/f012bddf16a397321e30f68d955eb65bdaf2b0bc/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/transfer.md). It is bounded above by the maximum over the menu. By (4) here and (4) there,

```math
1/5\le\mathbb E_{S,R_S}\max_m\mu_m(R_S)
\le \mathbb E_{S,R_\varnothing}\max_m\mu_m(R_\varnothing)+\delta_N.
\qquad (5)
```

The reference array, with all colors zero, is independent of $S$. There is no accuracy premise on it. Only the lists are evaluated there.

Fix a public reference array attaining at least the average on the right before adding $`\delta_N`$. A sender knowing $S$ alone can compute the maximizing message $`U=U(S)`$ using the known conditional law, with fixed tie breaking. It sends these $p$ bits. Given $G$ and $U$, a receiver can draw a uniform slot, form the reference restriction and return the corresponding list of at most $`C_0=72q`$ positions. Fix one slot retaining at least the mean success. This gives deterministic lists $`\Lambda_U(G)`$ with hit probability at least $`1/5-\delta_N`$. The receiver used neither the original array nor the common position.

### Dense list contradiction

Here is the [dense list argument](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/proof.md#cost-of-listing-the-common-position) with the constants needed here. Given a message and a background set put

```math
H(m,Z_0)=\{i:\Pr[i\in S\mid U=m,Z_0]\gt1/4\},
```

empty at null conditionings. This set has size at most $4s$. Conditional on $`Z_0`$ alone, $S$ is uniform over $s$-subsets of its complement, since the background likelihood is constant on disjoint selections. Expose $S$ in uniform order. For a fixed $m$, the chance of landing in $`H(m,Z_0)`$ in $`t=s/16=N/2^{16}`$ prescribed slots is at most $`(8s/N)^t`$, by sampling without replacement from $`N/2`$ positions. Union over slot sets and messages gives

```math
\Pr[|S\cap H(U,Z_0)|\ge t]
\le 2^p\binom st(8s/N)^t
\le 2^p(e/32)^t\le(e/16)^t.
```

The target is uniform in $S$ given $`S,U,Z_0`$. Its probability of being heavy is at most $`1/16+(e/16)^t`$.

For a fixed message $m$ of positive probability write $`a(L)=\Pr[S\cap L=\varnothing\mid U=m]`$ and $`b_i(L)=\Pr[S\cap L=\varnothing,\ i\in S\mid U=m]`$. The joint probability of background $`Z_0`$ and target $i$ given this message is $`b_i(Z_0)/(s\binom{N-s}{\ell})`$. For light positions the constant background likelihood gives $`4b_i(Z_0)\le a(Z_0)`$. Thus

```math
3b_i(Z_0)\le a(Z_0)-b_i(Z_0)=a(Z_0\cup\{i\}).
```

Only $`i\notin Z_0`$ contributes. Group by $`G=Z_0\cup\{i\}`$. At most $`C_0`$ contributing pairs per group can hit because $i$ must belong to the list and determines $`Z_0`$ given $G$. Summing $`a(G)`$ over all $`(\ell+1)`$-sets gives $`\binom{N-s}{\ell+1}`$ by counting the sets avoiding each selection. The light hit probability at each message is at most

```math
\frac{C_0}{3s}
 \frac{\binom{N-s}{\ell+1}}{\binom{N-s}{\ell}}
\le \frac{24q}{s}\le \frac3{64}.
```

Thus the total hit probability is at most $`7/64+(e/16)^t`$, contradicting $`1/5-\delta_N`$ eventually. Every successful chain has $`p\gt w/2^{16}`$ or $`q\gt w/2^{21}`$, proving (1). The same inference holds for any larger allowed fixed budgets. There is no assertion of minimality for $a$ or $C$.

## Verification boundary

From the checkout root run `sh programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/verify.sh`. The [script](verify.sh) checks the algebra and pair tests specified in the [transfer proof](https://github.com/amcnamara/research-complexity/blob/f012bddf16a397321e30f68d955eb65bdaf2b0bc/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/transfer.md), the [squared-bias argument](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean), [list capacity and success](https://github.com/amcnamara/research-complexity/blob/184f5ea895a9a29d61ac4beb6ad51626dd0818c5/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-mixed/Lists.lean) and [light counting](https://github.com/amcnamara/research-complexity/blob/184f5ea895a9a29d61ac4beb6ad51626dd0818c5/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-mixed/Charge.lean). Here the list parameters can include $`m,u,G,W`$ and the table is independent of all preceding elementary choices, which are uniform on the finite admissible tuples by balance. The counting lemma permits conditional weights on $s$-sets. Strict replay used `--trust=0` and warnings as errors. Printed declarations used only `propext`, `Classical.choice` and `Quot.sound`. The coloring, probabilistic comparison, code analysis, heavy estimate and assembly are hand arguments. Independent review and priority remain open.

### What changes in one column

[Step.lean](Step.lean), declaration `PairViews.colorStep`, additionally checks the change in expectation for **one column** with the sampled sets held fixed. In its notation, $G$ is the vector of exposed label sets, $d$ is the probability mass of the old diagonal law minus that of the new one, and $a$ aggregates the Boolean tests by taking the maximum across messages of their mean across slots. The hypothesis `bound` is the balanced coloring estimate for this aggregation.

To instantiate the weight called `w` in that declaration, take the reciprocal of the number of residual arrays with column $j$ diagonal zero and all other columns satisfying their current constraints, or zero on arrays failing the other constraints. This weight ignores the entire changed column. Its sum over the zero-diagonal residual arrays is one. For each fixed diagonal tuple, (6) of the transfer proof gives the same number of completions, so multiplying by $d$ gives the signed difference of the two full array laws. The formal inequality then bounds the absolute change by $`2^{-2N}`$. This identification of the weights, the count of Boolean tests, concentration over the sampled sets and the use of a single reference in (5) remain hand steps.
