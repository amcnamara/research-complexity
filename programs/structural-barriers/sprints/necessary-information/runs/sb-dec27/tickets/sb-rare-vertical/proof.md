# The sharp rate for rare third vertical reads

**Candidate theorem.** Let $D$ tend to infinity through primes, $`h=D^3`$. The supplier sends $h$ bits about an arbitrary word in $`[h]^h`$ indexed by $`\mathbb F_D^3`$ before demand. The observer knows the request and an arbitrary binary table on letters. On singletons and lines of slopes $1,2,3$ in horizontal layers it can see the whole supplier message. On a vertical it can read at most three contiguous intervals each of length at most $`u=o(h)`$. Each address may depend on request, table, public tape and previous replies. The reader has only the request, its addressed letters, public tape and a fixed $q$-bit report including control. Work and descriptions are free.

For each fixed word, table and request, independent public coins must give probability at least $2/3$ of at most $`b=o(D)`$ wrong table answers jointly per line and none per singleton. Write $`\theta_D`$ for the probability of taking a third read over independent uniform word, table and vertical and the public coins. Then

```math
\limsup\theta_D\le1/1000
\quad\Longrightarrow\quad
\liminf q/h\ge 2^{-3000/3499}.
\qquad (1)
```

The [nested-list construction](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#matching-the-credit) attains equality, even with $b=0$ and two short horizontal reads. The proof below establishes the lower bound independently of the construction.

## Which product to estimate

The [earlier full-horizontal proof](https://github.com/amcnamara/research-complexity/blob/9c320621463f091b8648ea0d07d881f7bd211536/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-all-horizontal/proof.md) gives a charge of $3/2$ when a third read succeeds on a vertical and all three horizontal lines count. Its prediction argument uses two independent horizontal offsets. A third offset is determined by the first two. The [rare-read proof](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#lower-bound) obtains the needed $5/3$ charge with a fixed cap on horizontal reads. It relies on a conditional product estimate for three horizontal indicators.

We instead take **conditional means of the horizontal indicators given selected vertical windows**. Even if the horizontal indicators themselves have large three-way correlations, the product of these conditional means nearly factors on average. The vertical event is known under that conditioning. This suffices for the charge.

We prove that on any subsequence with $`q\le Rh`$ for fixed $`0\lt R\lt1`$,

```math
\left(\frac76-\frac{\theta_D}{3}\right)\log_2(1/R)\le1+o(1).
\qquad (2)
```

## Extract the lists with vertical locality

Test independent uniform letters and a uniform independent table, using only line requests. Write $X$ for the word and $Y$ for the supplier message. Use the [common record argument](https://github.com/amcnamara/research-complexity/blob/9c320621463f091b8648ea0d07d881f7bd211536/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-all-horizontal/proof.md#a-common-record-for-all-requests), retaining the window sequence on **every** active vertical, even if it uses three reads. We recall the details to track this hypothesis.

Cut the message into consecutive cells of $`s=\max(1,\lfloor u\rfloor)`$ bits, clipping the last. Each cell and the following one if present form a window. Total window length is at most $2h$ and each length at most $2s$. A nonempty interval is covered by the window starting with its first cell. Empty reads require no information. For a fixed word, tape and line, group tables by report and, on a vertical, ordered window sequence padded by dummy symbols. Given the sequence and those contents, replay any table, rejecting it if the next window differs. This determines class membership including all adaptive addresses. Horizontal replay uses all of $Y$.

Take $b$ integral and set

```math
K=\lfloor\sqrt{D/(b+1)}\rfloor,\qquad k=Kb,\qquad
n=\lceil Rh+8h/K\rceil,\qquad d=n/h .
```

Thus $`K\to\infty`$, $k=o(D)$ and $`d\to R`$. A trial samples a class by drawing a uniform table. Discard sizes below $`2^{h-q-4h/K}`$, losing at most $`(h+1)^3 2^{-4h/K}`$ in mass. Within a retained class draw $K$ independent uniform tables. By prescribing $n$ constant columns and their values and dividing by the class size raised to power $K$, the probability of at least $n$ constant columns is at most

```math
\binom hn 2^n 2^{K(q-n)+4h}\le 2^{-2h}.
```

Discard this case and otherwise pad the constant columns to an $n$-list by a fixed rule. On joint success at most $k$ addressed rows miss the list. Each row using a nonconstant column costs at least one mistake among the draws, even with repetitions, since the reader sees the same tuple and report.

On verticals distinguish short trials with at most two reads from long ones with three. For either kind with successful uniform-table mass at least $1/K$, the chance of all draws succeeding in that kind in a retained class before the constant-column discard is at least $`(2K)^{-K}`$ eventually. This follows by convexity of the $K$-th power on class success fractions, putting zero on discarded classes and the other kind. For horizontals there is only one kind. Use $`(2K)^{2K}`$ independent trials per line, so the chance of missing an adequate list of such a kind is $o(1)$ uniformly. Adequate means at most $k$ misses. Use auxiliary independent public coins per trial and line, for instance fresh permutations taking the first class member on each draw.

Prefer an adequate short trial to a long one and take the first within the chosen kind. Record the trial number, vertical window sequence when applicable and missed rows, or inactivity. This trace uses $o(h)$ bits, since there are $`4D^2`$ lines and per line it takes only

```math
O\left(1+\log h+K\log K+\log\sum_{j=0}^k\binom Dj\right)=o(D)
```

bits by the binomial bound. Replay the initial table of that trial and then its class draws. Given the enlarged tape and trace, each active list is thus determined by its indicated storage. Use a fixed $n$-list and no windows for an inactive line.

Count active lines at unmarked rows. Each horizontal direction counts on expected fraction at least $`2/3-o(1)`$, since success mass below $1/K$ is negligible and marks cost at most $k/D$. Give a counted short vertical credit $a=1$, a counted long one $a=2/3$, and zero otherwise. If short and long success masses on a fixed word, tape and vertical are $`p_s,p_l`$, expected credit over trials and heights is at least $`p_s+2p_l/3-o(1)`$. Indeed $`p_s\ge1/K`$ suffices for credit approaching one. Otherwise $`p_l\ge1/K`$ suffices for at least $`2/3-o(1)`$ and two small masses are negligible. As long success requires a third read, averaging gives

```math
\mathbb E a\ge2/3-\theta_D/3-o(1).
\qquad (3)
```

The third-read frequency here is that of the original protocol. The selected trials can have different frequencies.

## A projection estimate from sampled windows

Fix the protocol tape, trial coins and any positive-probability trace. Everything below works under the conditional law of $Y$ with no independence of its bits required. We will choose an integer $`T\to\infty`$ sufficiently slowly. Initially expose a fixed set of windows. In each of $T$ independent rounds sample every window independently with probability $`p=T^{-2}`$ and expose its contents if sampled. Write $`A_t`$ for the observations including choices through round $t$ and the initial exposure. Let $`A=(t,A_t)`$ at an independent uniform index $`0\le t\lt T`$. For a set $E$ of window indices write $`Y[E]`$ for their contents.

Let $F$ in $`[0,1]`$ and $C$ be any fixed functions of the message. Fix a family $`E_1,\ldots,E_N`$ of sets of window indices. Put

```math
M=\frac1{N^2}\sum_{v,w}p^{-|E_v\cap E_w|}.
```

Then

```math
\mathbb E\frac1N\sum_v
\left|\mathbb E[F\mid A,C,Y[E_v]]-\mathbb E[F\mid A,C]\right|
\le\sqrt{M/T}.
\qquad (4)
```

This strengthens the [signed sampling step](https://github.com/amcnamara/research-complexity/blob/9c320621463f091b8648ea0d07d881f7bd211536/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-all-horizontal/proof.md#one-sample-of-vertical-storage) to a change in prediction on seeing whole sets of windows. Put $`F_t=\mathbb E[F\mid A_t,C]`$. Its squared increments sum in expectation to at most one by telescoping second moments. For each $v$ take $`\sigma_v`$ to be the sign of the difference in (4). For the independent sample $S$ in the next round use

```math
W=\frac1N\sum_v \sigma_v
  \mathbf1\{E_v\subseteq S\}/p^{|E_v|}.
```

Whenever the sampling factor is nonzero the sign is determined by $`A_{t+1},C`$. Indeed the conditional expectation is a fixed function of the listed observations, with arbitrary conventions on null inputs. Also, given message, past and stopping index the factors have mean one and their pair products have means $`p^{-|E_v\cap E_w|}`$. Thus $`\mathbb E W^2\le M`$. The left side of (4) equals

```math
\mathbb E[(F-F_t)W]=\mathbb E[(F_{t+1}-F_t)W].
```

For the first equality with (4), integrate the sampling factors, then condition on the arguments of each sign. The displayed equality uses measurability at the next round. Cauchy–Schwarz proves (4). This argument allows the signs to depend on the current sample history. The function $F$, extra conditioning $C$ and index sets are fixed before sampling.

## Two frequency cutoffs

A strip of slope $j$ fixes $`w_j(x,y)=y-jx`$ and contains $D$ verticals. Any two offsets of different slopes uniquely determine the base point $`v=(x,y)`$. In particular on one strip the offset of each other slope runs over all values exactly once.

Choose the parameters

```math
p=T^{-2},\qquad \delta=p^3,\qquad
J=3+6/\delta,\qquad \epsilon=\delta p^J/J.
\qquad (5)
```

For definiteness take the largest integer $`T\ge2`$ with $`s/\epsilon\le h/T`$, for all sufficiently large sizes. Such a largest integer exists and tends to infinity, since $`h/s\to\infty`$ and each fixed $T$ eventually qualifies. The large separation of the two cutoffs will pay for overlaps of large sets.

Initially expose every window used by more than $`\epsilon D^2`$ vertical lists. There are at most $`3/\epsilon`$. Count distinct indices within each line. Write $`R_v`$ for the remaining set of vertical windows at $v$, of size at most three. Expected exposed length through all rounds, including the initial contents, is at most

```math
6s/\epsilon+2hpT\le8h/T=o(h).
\qquad (6)
```

Call a remaining window frequent on a strip if it occurs in more than $`\delta D`$ of its verticals. Let $`B_j(v)`$ be the set of frequent windows on the strip of slope $j$ through $v$. This set is constant along that strip and has size at most $`3/\delta`$. For a window $`\omega`$ with remaining global count $`N_{\omega}`$, the number of strips of a given slope on which it is frequent is at most

```math
N_{\omega}/(\delta D)\le\epsilon D/\delta.
\qquad (7)
```

### The overlap estimate

Fix a strip of slope $i$. For $v$ on this strip abbreviate

```math
L_v=R_v\setminus B_i(v),\qquad
P_v=\bigcup_{j\ne i} B_j(v),\qquad E_v=L_v\cup P_v.
```

Then $`|E_v|\le J`$. For independent uniform $v,w$ on the strip, allowing equality, we claim

```math
\mathbb E_{v,w}p^{-|E_v\cap E_w|}\le8.
\qquad (8)
```

Indeed, conditional on $v$, the chance that $`L_w`$ meets $`L_v`$ is at most $`3\delta`$, by the removal of the frequent windows of this strip. Conditional on $v$, the chance that $`P_w`$ meets $`E_v`$ is at most $`2J\epsilon/\delta`$ by (7) and the two bijections along the strip. Include the reverse event as well. Outside the latter two events, overlap is confined to $`L_v\cap L_w`$ and has size at most three. On either of those events use the full size $J$. Thus the mean in (8) is bounded by

```math
1+3\delta p^{-3}+(4J\epsilon/\delta)p^{-J}=8 .
```

The estimate also holds for arbitrary subsets of the $`E_v`$. The smaller cost on pairs overlapping only through $`L_v,L_w`$ is essential to this calculation. Charging $`p^{-J}`$ for every nonempty overlap would lose the bound.

### Short verticals

For a short active vertical assign a slope $i$ with $`R_v\cap B_i(v)=\varnothing`$ if possible. Otherwise some one of its at most two remaining windows must be frequent in two different slope directions through it. By uniqueness of strip intersections and (7) the unassigned short count is at most

```math
3\sum_{\omega}\big(N_{\omega}/(\delta D)\big)^2
 \le9\epsilon D^2/\delta^2=o(D^2).
\qquad (9)
```

Here $`\sum_{\omega} N_{\omega}\le3D^2`$. At a fixed height and test letter let $V$ be the vertical membership indicator at $v$ and $`H_i`$ the horizontal membership indicator of slope $i$ through that row. Write a bar for expectation conditional on $A$, always at fixed tape and trace. These indicators use the extracted lists.

For each fixed strip of slope $i$ apply (4) to $`F=H_i`$, which is the same function throughout the strip. Take $C$ empty. Use $`R_v`$ for verticals assigned this slope, the empty set otherwise. These are subsets of $`L_v`$. On an assigned point $V$ is known after seeing $`A,Y[R_v]`$. Multiplying the prediction difference by $V$ and conditioning back on $A$ bounds the covariance. Average over strips and sum over slopes to get, with $H$ the assigned horizontal,

```math
\mathbb E_{v,A}\left[\mathbf1_{\mathrm{assigned}}
  |\overline{VH}-\bar V\bar H|\right]\le3\sqrt{8/T}.
\qquad (10)
```

## Three unrestricted horizontals

Continue at one fixed height and test letter. All base points use the same observations $A$. For a point $v$ write

```math
S_v=R_v\cup\bigcup_i B_i(v),\qquad
P_{i,v}=\bigcup_{j\ne i} B_j(v).
```

Suppress $v$ in the following conditional means of the horizontal indicators.

```math
\begin{aligned}
Q_i&=\mathbb E[H_i\mid A,Y[S_v]],\\[0pt]
U_i&=\mathbb E[H_i\mid A,Y[B_i(v)]],\\[0pt]
N_i&=\mathbb E[H_i\mid A,Y[P_{i,v}]] .
\end{aligned}
```

They predict a horizontal membership bit using respectively the joint window set, its own strip's frequent windows and the other strips' frequent windows, in addition to $A$. They can all be functions of the sampled contents. Define

```math
\alpha_i=\overline{|Q_i-U_i|},\qquad
\beta_i=\overline{|N_i-\bar H_i|}.
```

For each $i$,

```math
\mathbb E_{v,A}\alpha_i\le\sqrt{8/T},\qquad
\mathbb E_{v,A}\beta_i\le\sqrt{8/T}.
\qquad (11)
```

To see the first bound fix a strip of slope $i$. In (4) take $`F=H_i`$ and $`C=Y[B_i(v)]`$. **Both are fixed across the strip.** Adding $`Y[E_v]`$ from (8) then gives exactly the joint observation in $`Q_i`$. For the second bound use empty $C$ and the sets $`P_{i,v}\subseteq E_v`$. Average both estimates over strips. There is no restriction on how $`H_i`$ uses the message.

### Factoring the predictions

For any subset $I$ of two or three slopes,

```math
\left|\overline{\prod_{i\in I} Q_i}-\prod_{i\in I}\bar H_i\right|
\le\sum_{i\in I}(2\alpha_i+\beta_i).
\qquad (12)
```

First replace the $`Q_i`$ by $`U_i`$ in the product, at conditional mean cost at most $`\sum_{i\in I}\alpha_i`$ since every factor lies in the unit interval. Now remove one $`U_i`$ at a time. If $Z$ is the product of any remaining $`U_j`$ with $`j\ne i`$, it is measurable given $`A,Y[P_{i,v}]`$, hence also given $`A,Y[S_v]`$. By conditional expectation,

```math
\overline{Q_i Z}=\overline{H_i Z}=\overline{N_i Z}.
```

It follows that $`|\overline{U_i Z}-\bar H_i\bar Z|\le\alpha_i+\beta_i`$. Iterate to get (12). This step estimates products of predictions. It needs no joint independence of the three offsets, the horizontal lists or the frequent window sets.

### Joint membership

Let $`j=|I|`$. Given $`A,Y[S_v]`$, the vertical indicator is known. The conditional mean of the product of the horizontal indicators is at most the least of the $`Q_i`$, hence at most their geometric mean. Conditional Hölder with exponents $`j/(j-1)`$ and $j$ now gives

```math
\overline{V\prod_{i\in I}H_i}
\le\overline{V\left(\prod_{i\in I}Q_i\right)^{1/j}}
\le(\bar V)^{1-1/j}\left(\overline{\prod_{i\in I}Q_i}\right)^{1/j}.
```

By (11), (12) and concavity, the positive excess of the left side above

```math
(\bar V)^{1-1/j}\prod_{i\in I}(\bar H_i)^{1/j}
\qquad (13)
```

has mean over $v,A$ at most $`(3j\sqrt{8/T})^{1/j}=o(1)`$. This is uniform in the trace, letter and height. In particular the exponents for three horizontals sum to $5/3$. The extra point-dependent window contents are averaged out. Only $A$ remains in (13).

## The information charge

At a row let $j$ count the active unmarked horizontals. Keep vertical credit $a$ from (3) and let $e$ indicate an unassigned short active vertical. Use the first applicable rule.

| Condition | Counted lists selected | Weight $w$ |
|---|---|---|
| $`j=3,a=1,e=0`$ | Vertical and assigned horizontal | $2$ |
| $`j\ge2,a\gt0`$ | Vertical and all counted horizontals | $`2-1/j`$ |
| At least one line counts | One in fixed order | $1$ |
| Otherwise | None | $0$ |

A direct check gives $`j+2a\le1+2(w+e)`$. In the long case with $j=3$ this reads $`3+4/3=1+2(5/3)`$. By (3), (9) and horizontal coverage the expected mean of $w$ over rows is at least $`7/6-\theta_D/3-o(1)`$.

We detail the [entropy charge](https://github.com/amcnamara/research-complexity/blob/9c320621463f091b8648ea0d07d881f7bd211536/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-all-horizontal/proof.md#cost-of-the-shared-record) to specify which observations are paid for. At row $r$ of positive weight write $`P_r(i)`$ for the probability given tape, trace and $A$ of all selected lists containing letter $i$, before conditioning on the actual letter. Define

```math
Z_r=\frac1h\sum_i P_r(i)^{1/w},
```

and set $`Z_r=d`$ for weight zero. Then $`\mathbb E(Z_r-d)_+=o(1)`$ over a uniform row and all observations. For one list this is exact. In the first row of the table apply (10), and in the second use (13). After raising the comparison product to $`1/w`$ its exponents sum to one. Hölder on the test letter bounds its mean by $d$, since each list has exactly this density. The mean positive errors still vanish by $`x^c\le y^c+(x-y)_+^c`$ for nonnegative $`x,y`$ and $`0\lt c\le1`$, then Jensen. Restricting nonnegative errors to the rows chosen by the trace and summing over the finitely many slope choices is valid.

Write $Q$ for all independent coins of protocol, list extraction and sampling including the stopping index. Denote by $W$ the trace and exposed contents through that index. Future sampling choices are independent and add no information. Given trace and coins the lengths are fixed, so $`H(W\mid Q)=o(h)`$ by (6) and the trace length. With entropy measured in bits, independence of the original letters given $Q$ and subadditivity after conditioning give

```math
\begin{aligned}
\sum_r I(X_r;W\mid Q)&\le H(W\mid Q)=o(h),\\[0pt]
\sum_r I(X_r;Y\mid W,Q)&\le\sum_r I(X_r;Y,W\mid Q)
\le H(Y,W\mid Q)\le h+o(h).
\end{aligned}
```

At fixed positive-probability observations $`Q,W`$, let $`\alpha`$ be the conditional law of the actual letter at row $r$, with $U$ the uniform law. Let $`I_r`$ be its mutual information with $Y$ in this conditional experiment. Further conditioning on $`X_r=i`$ forces the selected membership event for every $i$ in the support. Thus the relative entropy of that message law to its law before specifying $i$ is at least $`\log_2(1/P_r(i))`$. Average with $`\alpha_i`$ and apply log-sum against masses $`U_iP_r(i)^{1/w}`$ for positive weight. This yields

```math
I_r+wD_{\mathrm{KL}}(\alpha\Vert U)
\ge -w\log_2 Z_r
\ge w\log_2(1/d)-\frac{2(Z_r-d)_+}{d\ln 2}.
```

The inequalities also hold at weight zero by nonnegativity. The divergence averages to $`I(X_r;W\mid Q)`$, and $`w\le2`$. Summing and averaging gives $`\log_2(1/d)\,\mathbb E\sum_r w_r\le h+o(h)`$. Substitute the lower bound on mean weight and $`d\to R`$ to prove (2).

Finally $`7/6-(1/1000)/3=3499/3000`$. A subsequence strictly below (1) would admit a positive fixed $`R\lt 2^{-3000/3499}`$ contradicting (2).
