# A fixed first alphabet can force linear chain cost

**Chain obligation.** The proposed uniform $`o(w)`$ conversion fails for the fixed budget $a=9$. There are finite partial Boolean tasks of arbitrarily large optimal fractional rectangle cover weight $w$ with a nine-bit first code of pointwise error at most $1/3$ and an exact one-bit second code, yet

```math
\min_{\text{chains}}\max(p,q)=\Theta(w).
\qquad (1)
```

The witness uses large finite alphabets and free public maps. A few public probes check a proposed restriction of a linear map. On a correct restriction the observer learns whether the two sets have a unique common position. Even given this information the observer can need a linear report to serve the reader at that position.

## Contract and task

The domain consists of exactly the triples satisfying $`P(x,i)\land Q(y,i)`$. The two separate predictions and the chain prediction are

```math
D_1(\alpha(x),y,i),\qquad D_2(\beta(x,y),i),\qquad D(B(A(x),y),i).
```

The fixed binary lengths of $`\alpha,\beta,A,B`$ are $`a,b,p,q`$, including control. Each map can also see the public coins, drawn independently after fixing the input. The first separate code and the chain must each succeed with probability at least $2/3$ on each legal triple. The second code is exact. Maps and local work are free. The chain reader sees only the report, its question and the public coins. There is no other channel.

Take $N$ a sufficiently large power of two, $`s=N/4096`$, $`k=N^2`$, $`J=2^{[N]}`$ and $`X=\mathbb F_2^{10N}`$. Use the balanced coloring $`c:X^k\to\{0,1\}`$ of the [transfer lemma](https://github.com/amcnamara/research-complexity/blob/3f01f7b5a2360ce2470dd8bcabd92c4fbfed8613/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/transfer.md). All linear algebra below is over the binary field. The array $`R_{j,v,l}\in X`$ has column and row labels $`j,l\in J`$ and slots $`v\in[k]`$. Write

```math
\begin{aligned}
R(z)_j&=\sum_{v,l}z_{v,l}R_{j,v,l},\qquad
D_j=(R_{j,v,j})_{v\in[k]},\\[0pt]
H_{u,G}&=\left\{z\in\mathbb F_2^{[k]\times J}:\sum_{l\ne G} z_{u,l}=0\right\}.
\end{aligned}
```

* The supplier input $`x=(S,R)`$ has $`S\subseteq[N]`$ of size $s$. Its array may be **any** array satisfying $`c(D_j)=\eta_j(S)=[|S\cap j|=1]`$ for every $`j\in J`$. Balance and disjoint diagonal entries allow every such $S$.
* The observer input $`y=(u,G,W,V)`$ consists of a slot $u$, a label $G$, **any** linear map $`W:H_{u,G}\to X^J`$ and any table $`V\in\{0,1\}^N`$.
* The reader input is $`i\in[N]`$. Use $`P(x,i)=[i\in S]`$ and $`Q(y,i)=[i\in G]`$.

For the unit vectors $`e_{v,G}\in H_{u,G}`$ set $`d_G(W)=(W(e_{v,G})_G)_{v\in[k]}`$. Define the answer on the indicated domain by

```math
f(x,y,i)=[W=R|_{H_{u,G}}]\,c(d_G(W))\,V_i.
\qquad (2)
```

The array constraints are internal to the supplier alphabet. There is no promise connecting the two inputs. A true restriction has $`d_G(W)=D_G`$, giving the exact singleton test even on sets with many common positions. A false restriction forces zero on every legal question.

**Cover weight.** One rectangle per position covers $P$. For the reverse inequality take a uniform $s$-set $S$, any compatible array for each such set, and a uniform $`i\in S`$. A complete rectangle inside $P$ with $`v\ge1`$ right positions can contain the sampled pair only if all those positions belong to $S$. Its probability is at most

```math
\frac vs(s/N)^v\le 1/N
```

by sampling without replacement and $`v\le2^{v-1}`$. Average the fractional cover inequalities over this distribution. The total weight must be at least $N$, hence $w=N$.

## Separate codes and chain upper bound

Use nine independent public probes. Each draws a uniform ambient vector $z$ and an independent uniform binary linear functional $`\lambda`$ on $`X^J`$. The supplier sends the bit $`\lambda(R(z))`$. Ignore the probe if $`z\notin H_{u,G}`$. Otherwise reject on a mismatch with $`\lambda(W(z))`$. On any rejection return zero. On acceptance return $`c(d_G(W))V_i`$.

A true restriction always passes. For a false one, $z$ lands in the hyperplane with probability $1/2$. Conditional on that event, it lies outside the kernel of the nonzero difference with probability at least $1/2$. The functional detects a nonzero difference with probability $1/2$. Thus false acceptance has probability at most $`(7/8)^9\lt 1/3`$. The nine transmitted bits suffice. The probes are public finite coin draws and carry no input information.

The exact sender with both inputs sends zero if either factor before $`V_i`$ in (2) vanishes. Otherwise it sends the table bit at the unique common position. The reader returns this bit. Holding a valid singleton pair of sets and the restriction fixed while varying the table forces $b=1$.

For a chain take $p=9$ and let the observer send the entire table if the probes accept and the color is one, or a zero table otherwise. Then $q=N$. Alternatively append the membership vector of $S$ to the probes, so the observer can locate the singleton and $q=1$ suffices with $p=N+9$.

The first guarantee holds simultaneously over reader positions at each fixed pair of inputs. It need not hold over all observers for a fixed supplier. For example, fix any tape and a singleton intersection. In the hyperplane choose a nonzero linear functional vanishing on the at most nine tested vectors and the $k$ unit vectors used by $`d_G`$. This is possible since the dimension is $`k|J|-1\gt k+9`$. Add its product with a fixed nonzero output vector to the true restriction. This false map passes on that tape with the same diagonal. An all-ones table gives an error at the legal position.

## Lower bound

Suppose $`p\le N/2^{16}`$ and $`q\le N/2^{21}`$. We derive a contradiction for all sufficiently large $N$.

Draw a uniform $s$-set $S$ and, conditional on $S$, a uniform compatible array $`R^{\eta(S)}`$. Also given $S$, draw $I$ uniformly in $S$ and an $`\ell`$-set $Z$ uniformly in its complement, with $`\ell=N/2`$. These two draws and the array are conditionally independent. Let $`G=Z\cup\{I\}`$. Choose a uniform independent slot $u$, take the true restriction $`W=W_{u,G}(R)=R|_{H_{u,G}}`$ and draw an independent fair table $V$. Use reader $I$. The answer is always $`V_I`$.

All choices precede the chain tape. Fix a tape with mean success at least $2/3$ on this distribution. Complete the maps arbitrarily on unused arguments. Write $`M=A(S,R)`$, taking values among the $`2^p`$ first messages.

### A short report gives a short list

For fixed $`m,u,G,W`$ define

```math
g_i=\mathbb E_V\left[2[D(B(m,u,G,W,V),i)=V_i]-1\right],
\qquad \Lambda(m,u,G,W)=\{i\in G:g_i\ge1/6\}.
```

Apply the [squared-bias bound](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean). For each fixed report the signed agreements of its predictions with the fair table are independent fair signs. The exponential moment at one of their sum weighted by $`g_i`$ is at most $`\exp(\sum_i g_i^2/2)`$. The exponential for the actual chosen report is bounded by the sum over $`2^q`$ reports, and its mean score before exponentiation is $`\sum_i g_i^2`$. Jensen's inequality gives $`\sum_i g_i^2\le2q\ln2`$. The signed agreement at the target averages at least $1/3$. A listed position has bias at most one and any unlisted target has bias below $1/6$. Therefore

```math
|\Lambda|\le72q,\qquad
\Pr[I\in\Lambda(M,u,G,W)]\ge1/5.
\qquad (3)
```

This covers arbitrary report encodings and requires only average success after fixing the tape.

### Removing dependence on the supplier array

Fix $S$ for analysis. Use $`\nu`$ equal to the above law of $G$ given $S$. Every label in its support satisfies $`\eta_G(S)=1`$. The position $`I=I(S,G)`$ is determined. For each possible message use the test

```math
T_{u,m,G}(W)=[I(S,G)\in\Lambda(m,u,G,W)]
```

on that support and zero elsewhere. Only the analyst uses $S$ to score the list. Conditional on $S,R$ the actual hit probability is $`\mu_{A(S,R)}(R)`$ in the notation of the transfer lemma. It is at most $`\max_m\mu_m(R)`$. Thus [inequality (3) of the transfer lemma](https://github.com/amcnamara/research-complexity/blob/3f01f7b5a2360ce2470dd8bcabd92c4fbfed8613/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/transfer.md) and averaging over $S$ give

```math
\frac15 \le
\mathbb E_{S,R^{\eta(S)}}\max_m\mu_m(R^{\eta(S)})
\le\mathbb E_{S,R^+}\max_m\mu_m(R^+)+\delta_N,
\qquad \delta_N=o(1).
\qquad (4)
```

Here $`R^+`$ has all diagonal colors one, independently of $S$. It need not be a compatible supplier array. There is no call to $A$ on it and no accuracy assumption off the original distribution.

Fix a single reference array with at least the average performance in (4), publicly for the following two-party experiment. Given $S$ alone, the sender computes the maximizing $m$ for this array, breaking ties publicly, and sends its $p$ bits. The receiver given $G$ samples $u$ uniformly, computes the reference restriction and returns the corresponding list. This uses neither $S$ at the receiver nor $G$ at the sender. The hit probability is at least $`1/5-\delta_N`$. Fixing one slot retains at least that mean. We now have a deterministic message $`U=U(S)`$ and lists $`\Lambda_U(G)`$ of size at most $`C_0=72q`$.

### Cost of listing the common position

We spell out the [dense list bound](https://github.com/amcnamara/research-complexity/blob/0c1a93ff02f50cc33eb645ee9c194b615bd6ce85/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear/proof.md) at these linear budgets. Put $`t=s/16=N/2^{16}`$, integral here. For each message and background let

```math
H(m,Z)=\{i:\Pr[i\in S\mid U=m,Z]\gt1/4\},
```

taking the empty set at null conditionings. This set has at most $4s$ members. Conditional on $Z$ alone, $S$ is uniform over $s$-subsets of its complement, because every admissible background has the same likelihood. For each fixed $m$, expose $S$ in random order. If at least $t$ slots belong to $`H(m,Z)`$, some prescribed $t$ slots do so. A union bound over choices of slots and over all messages gives

```math
\Pr[|S\cap H(U,Z)|\ge t]
\le2^p\binom{s}{t}(8s/N)^t
\le 2^p(e/32)^t
\le (e/16)^t.
\qquad (5)
```

Indeed $`N-\ell=N/2`$ and sampling is without replacement. Since $I$ remains uniform in $S$ given $`S,U,Z`$, its probability of being in the heavy set is at most $`1/16+(e/16)^t`$.

For the other positions fix $`U=m`$ of positive probability. For arbitrary sets $E$ let $`a(E)=\Pr[S\cap E=\varnothing\mid U=m]`$ and $`b_i(E)=\Pr[S\cap E=\varnothing,\ i\in S\mid U=m]`$. The joint probability under this conditioning of a particular $`\ell`$-set $Z$ and target $i$ equals $`b_i(Z)/(s\binom{N-s}{\ell})`$. For a light position the constant background likelihood gives $`4b_i(Z)\le a(Z)`$, so

```math
3b_i(Z)\le a(Z)-b_i(Z)=a(Z\cup\{i\}).
```

Only $`i\notin Z`$ contributes. Group pairs by $`G=Z\cup\{i\}`$. At most $`C_0`$ pairs can hit per group, because $i$ must be listed and determines $Z$ given $G$. The sum of $`a(G)`$ over all $`(\ell+1)`$-sets is $`\binom{N-s}{\ell+1}`$, counting the sets avoided by each selection and averaging. Thus the light hit probability for each message is at most

```math
\frac{C_0}{3s}\frac{\binom{N-s}{\ell+1}}{\binom{N-s}{\ell}}
\le\frac{24q}{s}\le\frac3{64}.
\qquad (6)
```

After averaging, total hit probability is at most $`7/64+(e/16)^t`$, contradicting (4) for large $N$. Hence every such chain has $`p\gt N/2^{16}`$ or $`q\gt N/2^{21}`$. The upper bound proves (1).

## Scope and replay

The same example meets every fixed budget $`a\ge9`$. A claim about the smallest sufficient first alphabet would require additional work. Consecutive weights here double, so with a weight **budget** the preceding example always has at least half that budget for large budgets. The [sampled cover upper bound](https://github.com/amcnamara/research-complexity/blob/189b86e5dfcbbd1bf0571d997693b8305ea1e90b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-cover/proof.md) gives $`p\le\lceil6w\rceil+73a`$, $q=1$ in this error regime, matching the linear worst-case order.

From the repository root run `sh programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/verify.sh`. The [script](verify.sh) checks [View.lean](View.lean) as detailed in the [transfer proof](https://github.com/amcnamara/research-complexity/blob/3f01f7b5a2360ce2470dd8bcabd92c4fbfed8613/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/transfer.md), the pinned squared-bias proof and the earlier [list](https://github.com/amcnamara/research-complexity/blob/184f5ea895a9a29d61ac4beb6ad51626dd0818c5/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-mixed/Lists.lean) and [light counting](https://github.com/amcnamara/research-complexity/blob/184f5ea895a9a29d61ac4beb6ad51626dd0818c5/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-mixed/Charge.lean) lemmas. The list parameters include $`m,u,G,W`$ and the table is uniform independently of the preceding finite choices. The light estimate uses conditional weights on $s$-sets. Strict replay used `--trust=0` and warnings as errors. Printed declarations used only `propext`, `Classical.choice` and `Quot.sound`. The probabilistic existence proof, protocol analysis, application of the transfer lemma, heavy estimate and assembly of the lower bound are hand arguments. Independent review and priority remain open.
