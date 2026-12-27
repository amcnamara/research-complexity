# A linear obstruction to composing two one-way codes

**Chain obligation.** For every fixed $C\gt0$, the proposed uniform sublinear conversion is false. There is a sequence of finite tasks with optimal fractional cover weight $`w\to\infty`$, an available first message of length $`a=o(\sqrt w)`$, and an exact one-bit second message, for which

```math
\min_{\text{chains}}\max(p,q)=\Theta(w).
\qquad (1)
```

In particular the first length is at most $`C\sqrt w`$ eventually for every such $C$. The same sequence works throughout. The [earlier grouped construction](https://github.com/amcnamara/research-complexity/blob/a47ffca4c18d68c417503767e23d35c703e4234e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-distinguish/proof.md) had optimum $`\Theta(w^{2/3})`$. Here the sets both have positive density, but on the hard inputs there is just one legal question. A short check certifies that there is one, without giving the observer an equally cheap way to answer at it.

## Model

All maps are public and local computation is free. The Boolean function is defined exactly on $`P(x,z)\land Q(y,z)`$. The two separate forms are $`D_1(\alpha(x),y,z)`$ and $`D_2(\beta(x,y),z)`$. The chain has form $`D(B(A(x),y),z)`$. Charge the entire fixed binary lengths $a,b,p,q$ of the four messages $`\alpha,\beta,A,B`$ respectively. Maps may also use public coins drawn after the legal triple is fixed. The first separate code and the chain must each be correct with probability at least $2/3$ on each such triple. The second separate code is exact. The reader in the chain receives only the second report, its question and the public tape.

## Task and codes

Use the parameters and public matrix of the [certificate simulation lemma](https://github.com/amcnamara/research-complexity/blob/0ff7df8a8aa31ebd8e24ee2faffec2b674791061/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear/simulation.md). Explicitly $`d=2^m`$, $`h=\lfloor d/m^3\rfloor`$, $N=hd$ and $F$ is a prime field of size $`d^2\lt L\lt2d^2`$. Identify subsets of $`[N]=\{1,\ldots,N\}`$ with their binary arrays of $h$ columns of length $d$, in fixed order. Put $`s=N/4096`$, an integer for large $m$.

* The supplier has $`x=(S,R)`$ with $`|S|=s`$ and an arbitrary array $`R\in F^{d\times h}`$.
* The observer has $`y=(G,Y,W,V)`$. Here $G$ is any subset of $`[N]`$, $`Y\in F^{d\times h}`$ is arbitrary, $W$ is any homogeneous binary form of degree $`2d-2`$ over $F$ (including zero), and $`V\in\{0,1\}^N`$ is any table.
* The reader has $`z=i\in[N]`$. Use $`P(x,i)=[i\in S]`$ and $`Q(y,i)=[i\in G]`$.

For column vectors let $`u*v`$ be the product of their degree $`d-1`$ forms, reversing the coefficients of the second form first. Write $`\iota`$ for the middle coefficient. Use

```math
\begin{aligned}
\Phi&=\sum_{j=1}^h
\big(S_j*G_j+(T^{\mathsf T}R_j)*Y_j-R_j*(TY_j)\big),\\[0pt]
f(x,y,i)&=[W=\Phi]\,[\iota(W)=1]\,V_i .
\end{aligned}
\qquad (2)
```

Here $T$ is fixed for the entire task. The middle coefficient of $`u*v`$ is the scalar product. The last two terms cancel at this coefficient, giving $`\iota(\Phi)=|S\cap G|`$ in $F$. This determines the ordinary count since $`N\lt L`$. The certificate is part of the observer input, with **no promise of validity**. Every pair of sets is allowed, and false certificates and multiple intersections force answer zero wherever legal.

**Weight.** One rectangle per position covers $P$. For the converse choose a uniform $s$-subset $S$, take any fixed $R$, and choose $i$ uniformly in $S$. A complete rectangle inside $P$ with $v$ positions on the right needs all of them in $S$. For $`v\ge1`$ its mass is bounded by

```math
\frac vs\left(\frac sN\right)^v\le\frac1N,
```

using sampling without replacement and $`v\le2^{v-1}`$. Averaging the fractional covering inequalities shows that $`w=N`$ is optimal even with fractional weights.

**First separate code.** Evaluate forms at $`(u,1)`$ for $u$ drawn uniformly from a fixed set of $`d^2`$ distinct field elements. Send those evaluations of the $3h$ forms for $`S_j,T^{\mathsf T}R_j,R_j`$. The receiver knows $G,Y,W$ and computes the evaluation of (2), including the specified reversals. Accept the certificate when the two evaluations agree and $`\iota(W)=1`$. On acceptance return $`V_i`$, otherwise zero. True equalities always pass the evaluation test. A nonzero difference remains a nonzero univariate polynomial of degree at most $`2d-2`$ after setting the second variable to one. Thus the error is at most $`(2d-2)/d^2\lt1/3`$. The length is

```math
a=3h\lceil\log_2 L\rceil,\qquad
\frac{a}{\sqrt w}\le 3(2m+1)\sqrt{h/d}=O(m^{-1/2}).
```

The guarantee even holds simultaneously over reader positions at fixed $x,y$. Different observer inputs may fail on different tapes.

**Second separate code.** The sender knows $x,y$. Send zero if either gate fails. Otherwise the unique common position exists, so send its table bit. The reader returns this bit. Varying the table at a fixed valid singleton intersection forces $b=1$.

**Chain upper bound.** Send the same first evaluations. The observer performs the check and sends the entire table on acceptance and the all-zero table otherwise. The reader returns its entry, giving $q=N$. Alternatively include the $N$-bit selection in the first message. The observer can then check for a singleton intersection and send just the gated bit, giving $q=1$. Both lengths in each chain are fixed.

## Lower bound

Suppose there were a subsequence with $`p,q=o(N)`$. We use a test distribution supported on legal triples. All of the following choices precede the public tape.

1. Draw $S$ uniformly among the $s$-subsets. Given $S$, draw a uniform $`I\in S`$ and an independent uniform $`\ell`$-set $Z$ in the complement, $`\ell=N/2`$. Set $`G=Z\cup\{I\}`$.
2. Draw independent uniform $R,Y$, independent of the sets, and set $`W=\Phi(S,G,R,Y)`$. Draw an independent uniform table $V$ and use reader position $I$.

The answer is always $`V_I`$. Fix a tape of mean success at least $2/3$. The first message $`M=A(S,R)`$ may use all the auxiliary columns in any way. It is independent of $G$ given $S$.

### Turning arbitrary reports into lists

For fixed $`u,G,Y,W`$ let

```math
g_i=\mathbb E_V\big[2[D(B(u,G,Y,W,V),i)=V_i]-1\big],\qquad
\Lambda(u,G,Y,W)=\{i\in G:g_i\ge1/6\}.
```

The [squared-bias bound](https://github.com/amcnamara/research-complexity/blob/558727e7d40f1b3c4dd4248b03ce48a6d1459e49/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean) gives $`\sum_i g_i^2\le 2q\ln 2`$. For a fixed report the signed agreements are independent fair signs under a uniform table. Their sum weighted by $`g_i`$ has exponential moment at one at most $`\exp(\sum_i g_i^2/2)`$. Bound the exponential for the chosen report by the sum over all $`2^q`$ reports. Jensen's inequality and the actual mean score $`\sum_i g_i^2`$ give the claim. Consequently

```math
|\Lambda|\le 72q,\qquad
\Pr[I\in\Lambda(M,G,Y,W)]\ge1/5.
\qquad (3)
```

Indeed the signed mean is at least $1/3$, at most one on a listed position and at most $1/6$ otherwise. No simultaneous correctness is assumed. The list is a device for analyzing any possible report, including one that does not describe a position.

### Removing the certificate from the test

For each fixed $S,G$ in the test, the value of $I$ is determined by them. Use the indicator in (3) as the test in the [simulation lemma, equation (2)](https://github.com/amcnamara/research-complexity/blob/0ff7df8a8aa31ebd8e24ee2faffec2b674791061/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear/simulation.md). Its extra encoder is independent of $G$. In the resulting two-party experiment a sender knowing $S$ samples $R$ and transmits a message $U$ of length $`p'=O(p+\log_2 d)=o(N)`$ including $M$. The receiver knows $G$ and takes the count to be one throughout this experiment. It uses $U,G$ to simulate $Y,W$ and computes the same list, without knowing $S,I$ or the table. Free local randomness in this experiment only strengthens the list model. Averaging over $S,G$ gives a list of size $`C_0=72q=o(N)`$ with

```math
\Pr[I\text{ listed}]\ge1/5-2^{-12}-1/64-o(1).
\qquad (4)
```

The receiver never gets the index of a leaf from the lemma. Only the bits counted in its equation (6) are used. This step matters because a polynomial supplied by the observer might otherwise reveal the answer's address, especially in combination with a specially chosen first message.

### Dense selections with one common position

Here is the needed bound in the two-party experiment. The sender may choose any randomized $U$ given $S$, independently of $I,Z$ conditional on $S$. Fix the receiver's private randomness so its list $`\Lambda_u(G)`$ is deterministic. The bounds below are uniform in that choice.

Let $`\tau=1/4`$ and put

```math
H(u,Z)=\{i:\Pr[i\in S\mid U=u,Z]\gt\tau\}.
```

Use the empty set for null conditionings. There are at most $4s$ such positions. Conditional on $Z$ **alone**, $S$ is uniform among the $s$-subsets of its complement by the constant background likelihood. For any fixed $u$ expose $S$ in random order. If $`t=s/16`$ or more members lie in $`H(u,Z)`$, some $t$ slots all lie there. Union over slots and all possible messages gives

```math
\Pr[|S\cap H(U,Z)|\ge t]
\le 2^{p'}\binom{s}{t}(8s/N)^t
\le 2^{p'}(e/32)^t=o(1).
\qquad (5)
```

Use sufficiently large $m$ so $t$ is integral. The last estimate follows since $`p'=o(N)`$ and $t$ is a fixed positive fraction of $N$. Given $S,U,Z$, the target remains uniform in $S$. Its probability of being heavy is at most $`1/16+o(1)`$.

For the remaining positions fix $U=u$ of positive probability. Under this conditioning put $`a(Z)=\Pr[S\cap Z=\varnothing\mid u]`$ and $`b_i(Z)=\Pr[S\cap Z=\varnothing,\ i\in S\mid u]`$ for any proposed background $Z$. The joint probability of this background and target $i$ is $`b_i(Z)/(s\binom{N-s}{\ell})`$ for $`|Z|=\ell`$. On a light pair $`b_i(Z)\le\tau a(Z)`$, and

```math
(1-\tau)b_i(Z)\le\tau a(Z\cup\{i\})
```

by splitting the avoidance event. Only $`i\notin Z`$ can contribute. For fixed $`G=Z\cup\{i\}`$ at most $`C_0`$ contributing pairs are hits, since $`i\in\Lambda_u(G)`$ and $`Z=G\setminus\{i\}`$. Summing $a(G)$ over $`(\ell+1)`$-sets gives $`\binom{N-s}{\ell+1}`$ by counting sets avoiding each selection. Hence the light hit probability is at most

```math
\frac{\tau C_0}{(1-\tau)s}
\frac{\binom{N-s}{\ell+1}}{\binom{N-s}{\ell}}
\le\frac{C_0}{3s}=o(1).
\qquad (6)
```

This bound is conditional on each message so averaging has no message factor. Equations (5)–(6) put the total hit probability at most $`1/16+o(1)`$, contradicting (4). This completes the proof. If the optimal larger length were not $`\Omega(N)`$, its ratio to $N$ would tend to zero on a subsequence, which is exactly what was excluded.

## Coverage

Run `sh programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear/verify.sh` from the repository root. The [script](verify.sh) checks the two lemmas described in the [simulation evidence](https://github.com/amcnamara/research-complexity/blob/0ff7df8a8aa31ebd8e24ee2faffec2b674791061/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sublinear/simulation.md), the pinned squared-bias proof and the earlier [list](https://github.com/amcnamara/research-complexity/blob/184f5ea895a9a29d61ac4beb6ad51626dd0818c5/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-mixed/Lists.lean) and [light counting](https://github.com/amcnamara/research-complexity/blob/184f5ea895a9a29d61ac4beb6ad51626dd0818c5/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-mixed/Charge.lean) lemmas. In (3) the list message parameter can include $`u,Y,W`$ and the experiment before drawing the table is finite and uniform on its elementary choices. The two-party light bound uses arbitrary conditional weights on $s$-sets. All printed declarations used only `propext`, `Classical.choice` and `Quot.sound` under `--trust=0` with warnings as errors. The construction, probability laws, application of the simulation, heavy estimate and asymptotics are hand arguments. Independent review and priority remain open.
