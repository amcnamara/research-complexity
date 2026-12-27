# A noisy membership test and an exact one-bit report

**The proposed mixed bound is false.** In one family with fractional cover weight $w$ the optimal first separate length is $`a=\Theta(\sqrt w)`$, the exact second length is $b=1$ and the optimal larger chain length is $`\Theta(\sqrt w\log_2 w)`$. In fact, keeping the first chain message at $`O(\sqrt w)`$ forces the report to have length $`\Omega(w)`$. The supplier can recognize a short list of marked sets by a randomized membership test. The observer has to retain enough of a new table to answer at the unique intersection of the queried set with a hidden set of positions.

This settles the question left by the [mixed upper bound](https://github.com/amcnamara/research-complexity/blob/189b86e5dfcbbd1bf0571d997693b8305ea1e90b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-cover/proof.md). Only the extension with error in the first code is at issue. All alphabets are finite. Maps, local computation, descriptions and independent public randomness are free. Every legal triple is fixed before the tape. The first separate decoder and the chain must each succeed with probability at least $2/3$ on every such triple. The second separate decoder is exact. Each communication cost counts a fixed binary length including any metadata and padding.

## The family

Take $`k=2^m`$, $`m\ge1`$, $`N=k^2`$ and $`[N]=\{1,\ldots,N\}`$.

* The supplier has $`x=(S,(G_s)_{s\in S})`$ where $`S\subseteq[N]`$ has size $k$. For each $`s\in S`$ it marks one arbitrary set $`G_s\subseteq[N]`$ with $`G_s\cap S=\{s\}`$. These $k$ sets are distinct.
* The observer has $`y=(G,V)`$ where $`G\subseteq[N]`$ and $`V\in\{0,1\}^N`$ are arbitrary.
* The reader has $`z=i\in[N]`$. Legality and the Boolean answer are

```math
P(x,i)=[i\in S],\qquad Q((G,V),i)=[i\in G],\qquad
f(x,(G,V),i)=[G\text{ is marked by }x]\,V_i.
\qquad (1)
```

Every pair of sets meeting at the reader's position is allowed. The case with several common elements has answer zero. Uniqueness for a marked set is a property of the **supplier input**, with no added two-party promise.

**Cover weight.** One complete rectangle per position gives weight $N$. Conversely draw a uniform $k$-set $S$, mark the singleton of each member, then draw $i$ uniformly from $S$. A rectangle contained in $P$ with $j$ positions on the right requires all of them in $S$. Its mass, for $`1\le j\le k`$, is at most

```math
\frac{j}{k}\frac{\binom{N-j}{k-j}}{\binom Nk}
\le \frac{j}{k}\left(\frac{k}{N}\right)^j
\le \frac1N
```

since $`j\le 2^{j-1}\le k^{j-1}`$. Other rectangles have zero mass under this law. Integrating the fractional covering inequalities gives $w=N$. This also proves the exact integral cover number.

**Separate codes.** Use a public function assigning independent uniform buckets in $`[4k]`$ to all subsets of $`[N]`$. Send the $4k$-bit indicator of occupied buckets of the marked sets. The receiver checks the bucket of $G$ and returns $`V_i`$ on a hit, zero otherwise. Marked sets always pass. Each fixed unmarked set passes with probability at most $1/4$. For the second cut, the sender knows $x,y$ and transmits zero for an unmarked set and $`V_s`$ for $`G=G_s`$. The reader outputs that bit. Varying the table proves $b=1$ is optimal.

The first cost is also optimal up to constants. Fix $S$ and $`j\notin S`$. Encode independent fair bits by marking either $`\{s\}`$ or $`\{s,j\}`$ for each $s$. Test the latter set at reader position $s$ with an all-ones table. The first message and the public tape permit random access to all $k$ bits. The entropy of the bits given message and tape is at most $`kH_2(1/3)`$, by summing the binary prediction bounds, where $`H_2`$ is binary entropy in bits. Hence $`a\ge k(1-H_2(1/3))`$.

## The cost of a chain

In the chain only the observer receives $`A_T(x)`$ of length $p$. It sends $`B_T(A_T(x),G,V)`$ of length $q$. The reader applies $`D_T`$ with just that report and $i$. There is no feedback, public transcript or extra input channel. For any such protocol,

```math
q\ge 2^{-398}N\,2^{-192p/k}.
\qquad (2)
```

The constants make the finite estimates explicit. The useful intermediate bound is that for every integer $`128\le n\le m-1`$,

```math
p\le kn/64 \quad\Longrightarrow\quad
q\gt \frac{N}{2^{14}2^{3n}}.
\qquad (3)
```

For example take $`n=\lfloor m/4\rfloor`$ for large $m$. Either $`p\gt k\lfloor m/4\rfloor/64`$ or $`q\gt k^{5/4}/2^{14}`$. The larger message costs $`\Omega(k\log_2 k)`$. Conversely send the bucket indicator and the sorted elements of $S$, at most $`4k+2mk`$ bits. On a bucket hit and a unique intersection send its table bit, otherwise zero. Thus $q=1$ suffices at this first cost. Here both $ab+b$ and $`\sqrt{wb}`$ are of order $k$. Their sum misses a logarithmic factor on this single instance.

## From a report to a list of positions

Fix $n$ as in (3). Write $`d=2^n`$, $`\ell=N/(2d)`$ and assume $`p\le kn/64`$. Draw the following **test distribution** independently of the protocol tape.

1. Choose $S$ uniformly among $k$-subsets of $`[N]`$. Conditional on $S$, choose $k$ independent uniform $`\ell`$-subsets $`Z_s`$ of $`[N]\setminus S`$, one per member. Mark $`G_s=Z_s\cup\{s\}`$.
2. Choose $I$ uniformly from $S$, independently of these draws given $S$. Set $`G=G_I`$ and use $I$ as reader position. Choose an independent uniform table $V$.

All tested triples are legal, with target $`V_I`$. Fix a public tape attaining mean success at least $2/3$ on this distribution. Write $`M=A(x)`$ for its deterministic first message, which **can depend on every original background** $`Z_s`$. We call the set of other positions in a marked set its background.

For each possible message $u$ and set $G$, let

```math
g_{u,G}(i)=\mathbb E_V\big[2[D(B(u,G,V),i)=V_i]-1\big],\qquad
\Lambda_u(G)=\{i\in G:g_{u,G}(i)\ge1/6\}.
```

The [squared-bias estimate](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean) gives $`\sum_i g_{u,G}(i)^2\le 2q\ln 2`$. Indeed, for any fixed report the signed agreements with all entries of a uniform table are independent fair signs. Their sum weighted by $`g_{u,G}(i)`$ has exponential moment at one at most $`\exp(\sum_i g_{u,G}(i)^2/2)`$ by $`\cosh v\le e^{v^2/2}`$. For the actual report bound the exponential by the sum over all $`2^q`$ possible reports, then use Jensen. The actual weighted score has mean $`\sum_i g_{u,G}(i)^2`$, proving the estimate.

Consequently $`|\Lambda_u(G)|\le 72q\ln 2\le 72q=:C`$. Here and below the list is an analytical device. The observer is charged only for the actual report. Since the signed mean on the test is at least $1/3$ and a listed index scores at most one,

```math
\Pr[I\in\Lambda_M(G_I)]\ge1/5.
\qquad (4)
```

We will bound this probability for **all** families of lists of size at most $C$ and all choices of $M$ with at most $`2^p`$ values.

## Controlling a message chosen after the marked sets

For a fixed $S$, message $u$ and position $`i\in S`$, define

```math
\lambda_i(S,u)=\Pr_Z[i\in\Lambda_u(Z\cup\{i\})],
```

using a fresh uniform $`\ell`$-subset of the complement of $S$. The original background indexed by $I$ need not have this law conditional on $M$.

### Rare hits in the original sample

Call a position rare for $S,u$ if $`\lambda_i(S,u)\le1/d`$. For fixed $S,u$, hits of rare positions using their own original backgrounds are independent because they use different $`Z_i`$. For $`t=k/32`$, the probability of at least $t$ such hits is at most $`\binom kt d^{-t}`$. Sum over every possible message **before** evaluating the supplier's selection. The exceptional probability is at most

```math
\epsilon_1=2^{p+k}d^{-t}\le 2^{-k}.
\qquad (5)
```

The last inequality uses $`n\ge128`$. Off this exception, at most a $1/32$ fraction of positions are both rare for the chosen message and hit.

### Frequent positions tested with shared fresh sets

Independently of the original backgrounds given $S$, draw $`\mathbf Z=(Z^1,\ldots,Z^d)`$ from the same law, independently with replacement. Use this **one array for all positions**. For each $S,M,I$ with $`\lambda_I(S,M)\gt1/d`$, the probability of a hit on at least one of these new sets exceeds $`1-(1-1/d)^d\gt1/2`$. Thus

```math
\Pr[I\in\Lambda_M(G_I)]\le
1/32+\epsilon_1+2\Pr[E],\qquad
E=\{\exists j:\ I\in\Lambda_M(Z^j\cup\{I\})\}.
\qquad (6)
```

This comparison allows the supplier to exploit correlations with all the original sets. Fresh sets are used only in the proof.

### Positions of high conditional probability

For each $u$ and array $`\mathbf Z`$, put

```math
\pi_i=\Pr[i\in S\mid M=u,\mathbf Z],\qquad
\tau=d/k\le 1/2,\qquad H(u,\mathbf Z)=\{i:\pi_i\gt\tau\}.
```

Take $H$ empty on zero-probability conditionings. Since $`\sum_i\pi_i=k`$ on positive conditionings, $`|H|\le k/\tau=N/d`$. Conditional on the array **alone**, $S$ is uniform among the $k$-subsets of its uncovered positions. Indeed every disjoint $S$ has the same likelihood $`\binom{N-k}{\ell}^{-d}`$. Their available universe has at least $`N-d\ell=N/2`$ elements.

For fixed $u$ and array, expose $S$ in uniform random order. The probability that any prescribed $t$ of its slots are all in $H$ is at most $`(2/d)^t`$, by sampling without replacement. Union over slots and messages. The chance that $S$ contains at least $t$ members of the selected $`H(M,\mathbf Z)`$ is at most

```math
\epsilon_2=2^{p+k}(2/d)^t\le 2^{-k/2}.
\qquad (7)
```

Since $I$ is still uniform in $S$ given $S,M,\mathbf Z$, the probability it is in this selected set is at most $`1/32+\epsilon_2`$. There is just one such exceptional set for the whole array.

### The remaining positions

Fix a slot $j$. Condition on $M=u$ and the other $d-1$ fresh sets, with positive probability. Let $`\mu(S)`$ be the resulting law on supplier sets. Given $S$, the remaining fresh set $`Z^j`$ is uniform on the $`B_\ell=\binom{N-k}{\ell}`$ backgrounds avoiding $S$, and $I$ is independently uniform in $S$. Define masses

```math
W(Z)=\sum_{S:S\cap Z=\varnothing}\mu(S),\qquad
h_i(Z)=\sum_{S:S\cap Z=\varnothing,\ i\in S}\mu(S).
```

For $`Z^j=Z`$ with positive mass the conditional membership probability defining $H$ is $`h_i(Z)/W(Z)`$. The joint probability of $`Z^j=Z,I=i`$ is $`h_i(Z)/(kB_\ell)`$. If $`h_i(Z)\le\tau W(Z)`$, putting $`G=Z\cup\{i\}`$ gives

```math
(1-\tau)h_i(Z)\le \tau W(G)
\quad\text{since}\quad W(Z)=h_i(Z)+W(G).
\qquad (8)
```

Only $`i\notin Z`$ can contribute. For each enlarged set $G$ there are at most $C$ contributing pairs giving a hit, because $`i\in\Lambda_u(G)`$ and $`Z=G\setminus\{i\}`$. Also $`\sum_{|G|=\ell+1}W(G)=\binom{N-k}{\ell+1}`$ by counting sets avoiding each $S$. Summing (8) and dividing by $`kB_\ell`$ bounds the probability of a hit in this slot outside $H$ by

```math
\frac{\tau}{1-\tau}\frac{C}{k}\,
\frac{\binom{N-k}{\ell+1}}{\binom{N-k}{\ell}}
\le \frac{2d}{k}\frac{72q}{k}\,2d
= \frac{288q d^2}{N}.
\qquad (9)
```

The bound is uniform in the conditioning, so averaging costs no factor for the message alphabet. Union over the $d$ slots only for this last estimate. Combining (6), (7) and (9) yields

```math
\Pr[I\in\Lambda_M(G_I)]
\le 3/32+\epsilon_1+2\epsilon_2+576q d^3/N.
\qquad (10)
```

If $`q\le N/(2^{14}d^3)`$, the right side is strictly below $1/5$, contradicting (4). This proves (3). To obtain (2) set $`n=\max(128,\lceil64p/k\rceil)`$. If $`n\le m-1`$, use (3) and $`n\le128+64p/k`$. Otherwise $`m\le128+64p/k`$ and the right side of (2) is at most one. A zero-length report is impossible by varying the requested table bit at fixed reader input.

## Intermediate budgets

An upper bound on the same family shows exponential dependence on $p/k$ up to constants in the exponent. For each integer $`0\le r\le m`$, partition the universe into $`k2^r`$ consecutive blocks of size $`k/2^r`$. In addition to the bucket indicator, name a set of exactly $k$ blocks containing every block touched by $S$, padding by unused blocks. The binomial estimate $`\binom{k2^r}{k}\le(e2^r)^k\le2^{k(r+2)}`$ gives $`p\le k(r+6)`$. The union has $`D=N/2^r`$ positions.

Use an independent public library of $`2^{D+2}-1`$ uniform $N$-bit tables, plus the all-zero table at index zero. On a bucket hit, the observer sends the index of a table agreeing with $V$ throughout the union, defaulting to zero. On a bucket miss send zero. The reader consults only the indexed table at $i$. The cost is $`q=D+2`$. For a marked set, a match exists except with probability at most $`(1-2^{-D})^{2^{D+2}-1}\le e^{-3}`$. For an unmarked set the error is at most the bucket collision probability $1/4$. The reader never has to know the blocks. When $r=m$, they disclose $S$ exactly to the observer and the one-bit report already described suffices. No sharp coefficient in the exponent is claimed.

## Verification boundary

From the checkout root run `sh programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-mixed/verify.sh`. The [script](verify.sh) uses Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and the [pinned energy proof](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean). [Lists.lean](Lists.lean) checks the list cap and (4) after fixing a good tape on a finite uniform experiment. Such an experiment can use the equally likely choices of $S$, the family of backgrounds and $I$. [Charge.lean](Charge.lean) checks (8) summed over hits and the binomial normalization for arbitrary weights on equal-sized sets. With `--trust=0` and warnings as errors, all four new declarations report only `propext`, `Classical.choice` and `Quot.sound`. The probability model, conditioning, menu union bounds, protocol construction and parameter arithmetic are proved here by hand. Independent review and priority are open.
