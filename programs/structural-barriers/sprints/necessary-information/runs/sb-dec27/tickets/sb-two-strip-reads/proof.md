# Two short reads still require the plane rate

**Candidate theorem.** Let $D$ grow through primes, $`h=D^3`$, and give the $h$ rows of $`\mathbb F_D^3`$ arbitrary letters in $`[h]`$. Use the [four-direction problem](https://github.com/amcnamara/research-complexity/blob/7908c4cca50c1baf0ec2891f0f1485e51e246716/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/proof.md). Requests are all singletons, all verticals and all lines of slopes $1,2,3$ within a horizontal layer. The supplier sends $h$ bits before demand. The observer, given the request and an arbitrary binary table on letters, sends the report and can read at most two contiguous intervals of the message, each of length at most $`u=o(h)`$. The first address can use the request, table and public tape. The second can also use the first reply. The reader has the request, addressed letters, public tape and a fixed $q$-bit report including control. Descriptions and computation are free.

For each fixed word, table and request, require at most $`b=o(D)`$ wrong table answers jointly per line and none per singleton with probability at least $2/3$ over independent public coins. Then

```math
\liminf_{D\to\infty} q/h\ge 2^{-6/7}.
\qquad (1)
```

The [one-interval construction](https://github.com/amcnamara/research-complexity/blob/aae99be6696798671b207dc0ce2d59ca3be3a11d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/one_interval.md#attaining-the-rate-with-one-interval) attains equality in the limit using $`O(D^2)`$ bits per read and $b=0$. The [three-interval construction](https://github.com/amcnamara/research-complexity/blob/aec596f3a3c602438d35ee9b69e6816ac5f9db4c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-beat-planes/proof.md) attains $`0.55199\lt 2^{-6/7}`$. Both comparisons are separate from the proof of (1).

## How to count two reads

Use independent uniform letters. Successful requests give small lists of possible letters. Each list can depend jointly on two windows of storage, so it need not be determined by either alone. We reveal a small sample of windows in stages. For a fixed test letter, if one list indicator correlates with many others using infrequent windows, another sample can help predict it. There is a bounded total improvement in prediction.

Two features of the geometry make this useful.

* When all four lines succeed at a row, some horizontal line usually crosses a family of verticals whose pairs of windows have low frequencies within that family. We can charge two lists there.
* With just two horizontals and the vertical, first expose the few windows used frequently in their layer. The two horizontal indicators then have small average conditional covariance. The vertical prediction changes little on average. Cauchy–Schwarz gives a charge of three half lists.

The proof uses neither recovery of [three specific names](https://github.com/amcnamara/research-complexity/blob/5d68fea7c02b801f1c61a7293b1bbaf4212007c8/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/strip_reads.md) nor any independence between the bits of the supplier message.

## From an adaptive report to lists

Suppose $`q\le Rh`$ on a subsequence with fixed $`0\lt R\lt1`$. Let the word $X$ have independent uniform entries and use a uniform independent binary table. We only test lines. All experiments are finite, since for fixed size even the public tape can be replaced by its induced deterministic protocol. The supplier message $Y$ is shared by all requests.

Take $`s=\max(1,\lfloor u\rfloor)`$. Cut storage into consecutive cells of $s$ bits with a possibly shorter last cell. A window consists of a cell and its successor if present. Use the window starting with the cell of the first bit of an interval. Use a dummy empty window for no read. Each window has length at most $2s$ and the sum of lengths is at most $2h$. With the tape, request and **ordered** pair of windows and their contents, we can test whether a table would use exactly this pair and give a specified report. Reject at the first departure from the pair. The second address is computed only after replaying the first read.

Here is the [list extraction](https://github.com/amcnamara/research-complexity/blob/aae99be6696798671b207dc0ce2d59ca3be3a11d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/one_interval.md#from-intervals-to-records) with that replay condition. Set

```math
K=\left\lfloor\sqrt{D/(b+1)}\right\rfloor,\qquad
k=Kb,\qquad r=\lceil Rh+8h/K\rceil,\qquad d=r/h.
```

We may take $b$ integral. Then $`K\to\infty`$, $k=o(D)$ and $`d\to R`$. Fix tape, word and line. In one auxiliary trial draw a uniform table and group it by the ordered window pair and report. Discard a class smaller than $`2^{h-q-4h/K}`$. There are at most $`(h+1)^2 2^q`$ classes, so the discarded mass is at most $`(h+1)^2 2^{-4h/K}`$. For the sampled retained class draw $K$ new independent uniform tables in it. The chance of at least $r$ constant columns is at most

```math
\binom hr 2^r 2^{K(q-r)+4h}\le 2^{-2h}.
```

Prescribe the columns and their values on all draws, then divide by the class size raised to power $K$. Discard this exceptional trial too. Otherwise pad the constant columns deterministically to an $r$-list. If all $K$ draws succeed, at most $k$ rows miss the list. Each nonconstant addressed column costs a mistake on some draw at each row using it, since the reader has the same inputs on all draws.

When success on uniform tables is at least $1/K$, convexity of the $K$-th power gives probability at least $`(2K)^{-K}`$ of joint success in a retained class before the constant-column discard, eventually. Use zero success on small classes. Try $`M=(2K)^{2K}`$ independent trials, leaving failure probability at most $`\exp(-(2K)^K/2)`$ eventually. Use auxiliary public randomness per line and trial for the initial table and fresh independent randomness for the class draws, for instance random permutations of all tables taking the first member. Any retained trial can be replayed from its number and both windows alone given the enlarged tape. Recompute the report on the initial table and enumerate the class using the pair test above.

Make a trace $L$ with the first trial giving at most $k$ misses, its ordered window pair and the missed rows, or inactivity, on each line. The trace need not be found by the observer. It uses $o(h)$ bits since each of the $`4D^2`$ lines needs only

```math
O\left(1+K\log K+\log h+\log\sum_{a=0}^k\binom Da\right)=o(D)
```

bits. For $k\ge1$ bound the sum by $`(k+1)(eD/k)^k`$. Count a line at a row if active and unmarked there. For each direction the expected fraction of rows counted is at least $`2/3-o(1)`$. Indeed small success fractions contribute at most $1/K$, the trial failure at larger ones is negligible, and marking loses at most $k/D$. We use separate expectations, with no need for a single table to witness success across lines.

Fix the enlarged tape and a positive-probability trace for the next steps. The conditioning is on the auxiliary draws for lists as well as the original tape. Each active line now has a fixed set of at most two real windows determining its list. Keep their order in the trace for replay. An inactive line uses the empty set and an arbitrary fixed $r$-list. Marks affect only which charges we claim. For each letter $i$, write $`V_v`$ and $`H_{j,a,z}`$ for the zero-one indicators that its vertical or horizontal list contains $i$. Here $`v=(x,y)`$ is a base point, $z$ is height, and $`a=w_j(v)=y-jx`$ is the offset for horizontal slope $j$. We suppress $i$ when fixed. The indicators are functions of the actual message conditional on the trace.

## Which windows to reveal

Set

```math
T=\lfloor(h/s)^{1/16}\rfloor,\qquad
p=T^{-2},\qquad \delta=p^2,\qquad \epsilon=T^{-10}.
```

Thus $`T\to\infty`$. Initially reveal the windows used by more than $`\epsilon D^2`$ verticals. There are at most $`2/\epsilon`$ such windows. In counting vertical uses below, omit these windows. For the other windows $a$ let $`N_a`$ be their vertical use counts, with $`\sum_a N_a\le2D^2`$.

For each slope $j$, the base points with a common $`w_j`$ form a strip of $D$ verticals. Call a remaining window frequent there if used by more than $`\delta D`$ of them. A vertical can be assigned slope $j$ when neither of its remaining windows is frequent in its strip of slope $j$. Choose the first possible slope for each vertical. If no choice exists, some one of its at most two windows is frequent in two different directions through it. Two distinct directions determine at most one intersection for any pair of strips. In any one direction window $a$ is frequent on at most $`N_a/(\delta D)`$ strips. Hence the number of unassigned verticals is at most

```math
3\sum_a\left(\frac{N_a}{\delta D}\right)^2
 \le 6\epsilon D^2/\delta^2=6D^2/T^2.
\qquad (2)
```

In each strip the family **assigned** to that slope consequently uses each remaining window at most $`\delta D`$ times. This is the only place we need three horizontal directions versus just two vertical reads.

In each layer $z$ let $`B_z`$ denote the contents of all windows used by more than $`\delta D`$ horizontal lines of that layer across its three slopes. There are at most $`6/\delta`$ such windows per layer.

In every one of $T$ independent rounds, reveal each window independently with probability $p$, and also reveal $`B_Z`$ for one independent uniform layer $Z$. Write $`A_t`$ for the initially revealed contents and the first $t$ rounds including their random choices. Use an independent uniform stopping index $`t\in\{0,\ldots,T-1\}`$. All sampling coins are independent of the message. The expected number of bits exposed, even allowing repetitions through all rounds, is at most

```math
4s/\epsilon+2hpT+12sT/\delta=o(h).
\qquad (3)
```

This follows from $`sT^{16}\le h`$. The choices themselves are free auxiliary coins. Conditioning on the trace first fixes all window sets for lines, with no distributional assumptions on the remaining message.

## Predicting a list indicator by sampling

We give the estimate used twice below. Still work at a fixed trace and tape. Let $G$ be any fixed $`[0,1]`$-valued function of the message and let $C$ be fixed extra information from it, possibly empty. Put $`\mathcal F_t=(A_t,C)`$ and $`G_t=\mathbb E[G\mid\mathcal F_t]`$. Orthogonal increments give

```math
\sum_{t=0}^{T-1}\mathbb E(G_{t+1}-G_t)^2
=\mathbb E G_T^2-\mathbb E G_0^2\le1 .
\qquad (4)
```

Consider $D$ variables $`F_y`$ in $`[0,1]`$, each determined by the initial information, $C$ and a set $`e_y`$ of at most two further windows, fixed before sampling. Each further window occurs in at most $`\delta D`$ sets. Empty sets and constant zeros are allowed. Then with the average also over $t$,

```math
\mathbb E\frac1D\sum_y
 \left|\mathrm{Cov}(G,F_y\mid\mathcal F_t)\right|
 \le \sqrt{3/T}.
\qquad (5)
```

Indeed, take $`\sigma_y`$ to be the sign of this conditional covariance. Use just the independent window sample $S$ in round $t+1$ and form

```math
W=\frac1D\sum_y \sigma_y F_y
       \frac{\mathbf 1\{e_y\subseteq S\}}{p^{|e_y|}} .
```

This is known at $`\mathcal F_{t+1}`$. For two summands the expected product of the sampling factors is $`p^{-|e_y\cap e_{y'}|}`$. At most $`2\delta D^2`$ ordered pairs have nonempty intersection by summing the frequencies of the windows in each $`e_y`$. Consequently $`\mathbb E W^2\le1+2\delta/p^2=3`$. Independence of the new sample from the message and past gives

```math
\mathbb E\frac1D\sum_y|\mathrm{Cov}(G,F_y\mid\mathcal F_t)|
=\mathbb E[(G-G_t)W]
=\mathbb E[(G_{t+1}-G_t)W].
```

The last equality uses measurability, including the sign. Apply Cauchy–Schwarz and (4) at the uniform stopping index. This proves (5) even if the original windows overlap.

A second consequence of (4), now with $C$ empty, is

```math
\mathbb E_{t,A_t,z,B_z}
\left(\mathbb E[G\mid A_t,B_z]-\mathbb E[G\mid A_t]\right)^2
\le 1/T ,
\qquad (6)
```

for a fresh uniform $z$. In the next round the information $`(A_t,Z,B_Z)`$ lies between $`A_t`$ and $`A_{t+1}`$. Revealing just that much gives at most the full squared increment in expectation. The layer choice itself is independent.

## Two estimates for joint membership

In this section a bar denotes expectation conditional on $`A_t`$, keeping the index, enlarged tape and trace fixed. We average errors over the stopping index, observations, a uniform row and an independent **test** letter. All bounds hold for each fixed test letter before averaging it. Every list indicator $F$ satisfies $`\mathbb E_i\bar F(i)=d`$ at every observation because its size is $r$.

**A vertical and its assigned horizontal.** For each slope, strip and height use (5) with $G$ the indicator of the corresponding horizontal and $C$ empty. Take $`F_y`$ to be vertical indicators on that strip, set to zero for those assigned elsewhere or unassigned. By (2) and the assignment rule we meet the required frequency bound. Sum over the three choices of slope and average over offsets and heights. At assigned rows write $V,H$ for this pair. Then

```math
\mathbb E\left[\mathbf 1_{\mathrm{assigned}}
   \left|\overline{VH}-\bar V\bar H\right|\right]\le 3\sqrt{3/T}.
\qquad (7)
```

**A vertical and any two horizontals.** Fix two distinct slopes. In their coordinates $`x'=w_j(v)`$ and $`y'=w_l(v)`$ a uniform row has three independent uniform labels $`x',y',z`$, since the offsets form a bijection on the base. Denote the vertical and the horizontals by $`V=V_v`$, $`F=H_{j,x',z}`$, $`G=H_{l,y',z}`$. Use a prime on a bar for additional conditioning on $`B_z`$. With $`x',z`$ fixed apply (5) to the single variable $F$ and the family of $G$ indexed by $`y'`$, taking $`C=B_z`$. After exposing $`B_z`$, any remaining window is used at most $`\delta D`$ times in that family. Thus

```math
\mathbb E\left|\overline{FG}'-\bar F'\bar G'\right|\le\sqrt{3/T}.
```

For fixed $v$, the vertical is the same at all heights. By (6), $`\mathbb E|\bar V'-\bar V|^2\le 1/T`$ after averaging. Conditional Cauchy–Schwarz for indicators gives

```math
\begin{aligned}
\overline{VFG}' &\le \sqrt{\bar V'\,\overline{FG}'}\\[0pt]
&\le\sqrt{\bar V}\sqrt{\bar F'\bar G'}
   +\sqrt{|\bar V'-\bar V|}
   +\sqrt{|\overline{FG}'-\bar F'\bar G'|}.
\end{aligned}
```

Average over the extra revelation given $`A_t`$. Cauchy–Schwarz bounds the conditional mean of $`\sqrt{\bar F'\bar G'}`$ by $`\sqrt{\bar F\bar G}`$. By concavity of the square root the resulting average positive error satisfies

```math
\mathbb E\left(\overline{VFG}-\sqrt{\bar V\bar F\bar G}\right)_+
\le T^{-1/4}+(3/T)^{1/4}.
\qquad (8)
```

These estimates bound nonnegative errors. We may keep arbitrary subsets of incidences determined by the trace, without requiring the coordinates of a row selected from such a subset to be independent.

## Charging the word

For a row $m$ let $j$ count its active unmarked horizontals and $a$ indicate its active unmarked vertical. Let $e$ indicate an unassigned vertical whether active or not. Use the following selections from the counted lines, with weights $w$.

| Condition | Selected lines | $w$ |
|---|---|---|
| $`j=3,a=1,e=0`$ | Vertical and its assigned horizontal | $2$ |
| $`j=2,a=1`$ | All three | $3/2$ |
| Any other nonempty case | One counted line in fixed order | $1$ |
| Empty case | None | $0$ |

In every case

```math
j+2a\le 1+2(w+e).
\qquad (9)
```

For $`w\gt0`$ let $`P_m(i)`$ be the conditional probability given the observations that **all** selected lists contain $i$. This uses the conditional distribution of the message without specifying the actual letter at $m$. Put

```math
Z_m=\mathbb E_{i\ \mathrm{uniform}} P_m(i)^{1/w},
```

and set $`Z_m=d`$ when $w=0$. Then

```math
\mathbb E_{m,t,A_t}(Z_m-d)_+=o(1)
\qquad (10)
```

uniformly in the trace and tape. For one list this is exact. For two lists use (7) and $`\sqrt{x}\le\sqrt y+\sqrt{|x-y|}`$. The test-letter mean of $`\sqrt{\bar V\bar H}`$ is at most $d$ by Cauchy–Schwarz. For three lists use (8) and $`x^{2/3}\le y^{2/3}+(x-y)_+^{2/3}`$. The mean of $`(\bar V\bar F\bar G)^{1/3}`$ is at most $d$ by Hölder. Concavity lets the averaged errors tend to zero, even after adding all three slope pairs.

We return to the random trace. Write $U$ for the uniform law on letters, $Q$ for all independent public and auxiliary coins and $A$ for the trace and exposed contents at the stopping index. Include in $Q$ the sampling choices and stopping index, using independent coins even for rounds after stopping. Those later choices add no information given the earlier observations. Thus (10) applies with conditioning on $`Q,A`$. By the trace bound and (3),

```math
H(A\mid Q)=o(h).
```

Indeed, given trace and coins, the lengths are known. From here use bits for entropy and logs. Independence of the original letters given $Q$ and subadditivity after conditioning yield

```math
\begin{aligned}
\sum_m I(X_m;A\mid Q)&\le H(A\mid Q)=o(h),\\[0pt]
\sum_m I(X_m;Y\mid A,Q)&\le\sum_m I(X_m;Y,A\mid Q)
  \le H(Y,A\mid Q)\le h+o(h).
\end{aligned}
\qquad (11)
```

Fix positive-probability observations $`Q,A`$. Let $`\alpha`$ denote the resulting letter law at $m$ and $`I_m`$ the mutual information of its letter and the message under this law of the experiment. For $`w\gt0`$,

```math
I_m\ \ge\ \sum_{i:\alpha_i\gt0}\alpha_i\log_2(1/P_m(i)).
```

Indeed, further conditioning on $`X_m=i`$ forces membership in each selected list by construction. The relative entropy of this message law against the law before specifying $i$ is at least the negative log probability of that event. In particular $`P_m(i)\gt0`$ on the support of $`\alpha`$. Applying the log-sum inequality with the unnormalized weights $`U_iP_m(i)^{1/w}`$ gives

```math
I_m+w\,D_{\mathrm{KL}}(\alpha\Vert U)
\ \ge\ -w\log_2 Z_m
\ \ge\ w\log_2(1/d)-\frac{2(Z_m-d)_+}{d\ln 2}.
\qquad (12)
```

This also holds with zero right side when $w=0$. It accounts for possible bias in the actual letter after revealing advice. The expected divergence is exactly $`I(X_m;A\mid Q)`$ and $`w\le2`$. Summing (12), averaging and applying (10) and (11) proves

```math
\log_2(1/d)\,\mathbb E\sum_m w_m\le h+o(h).
\qquad (13)
```

By (2), the mean of $e$ over rows tends to zero. The expected mean of $`j+2a`$ is at least $`10/3-o(1)`$ by extraction. Thus (9) gives $`\mathbb E\sum_m w_m\ge(7/6-o(1))h`$. Equation (13) implies $`(7/6)\log_2(1/R)\le1`$. Any subsequence strictly below (1) would allow a contradictory choice of $R$.

## Scope of the argument

The lower bound also works for two adaptive reads from a public family of polynomially many fixed windows of maximum length $o(h)$ and total length $`O(h)`$, since only the polynomial trace count and (3) change by constant factors. The family may depend on the public coins. Overlap is allowed. With a third window for a vertical the pigeonhole step in (2) can fail on every strip intersection. The proof gives no corresponding plane bound in that model and no class separation.
