# Two vertical reads suffice for the plane lower bound

**Candidate theorem.** For growing primes $D$ put $`h=D^3`$. Give the rows of $`\mathbb F_D^3`$ arbitrary letters in $`[h]`$. Requests are all singletons, all verticals and all lines of slopes $1,2,3$ within horizontal layers. The supplier encodes the word into $h$ bits before demand. The observer knows the request and an arbitrary binary table on letters. On a horizontal or singleton it can use the **entire** supplier message. On a vertical it may read two contiguous intervals each of length at most $`u=o(h)`$. Addresses can depend on request, table and public tape, the second also on the first reply. The reader has only the request, its addressed letters, the public tape and the fixed $q$-bit report including control. Work and descriptions are free.

For every fixed word, table and request, require probability at least $2/3$ over independent public coins of at most $`b=o(D)`$ wrong table answers jointly on a line and none on a singleton. Then

```math
\liminf q/h\ge 2^{-6/7}.
\qquad (1)
```

The [one-read plane construction](https://github.com/amcnamara/research-complexity/blob/aae99be6696798671b207dc0ce2d59ca3be3a11d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/one_interval.md#attaining-the-rate-with-one-interval) attains this rate with $b=0$ and $`u=O(D^2)`$.

We prove a little more to compare with the [three-strip construction](https://github.com/amcnamara/research-complexity/blob/aec596f3a3c602438d35ee9b69e6816ac5f9db4c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-beat-planes/proof.md). Allow an adaptive third vertical read of the same maximum length. Write $`\theta_D`$ for the probability of using it on a uniform vertical, an independent uniform word, an independent uniform table and the public coins. On any subsequence with $`q\le Rh`$ for a fixed $`0\lt R\lt1`$,

```math
\left(\frac76-\frac{\theta_D}2\right)\log_2(1/R)\le1+o(1).
\qquad (2)
```

In particular, $`\theta_D=0`$ gives (1) by ruling out any smaller subsequential rate.

## The new issue

In the [two-read argument](https://github.com/amcnamara/research-complexity/blob/58a3d9a33dfbd0d4716cd04989d3e20efa9eab36/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-strip-reads/proof.md) a short description selects lists of letters that cover almost all the rows of the successful lines. Sampling storage bounds the correlation of a vertical list with an assigned horizontal list. The other comparison, for a vertical together with **two** horizontals, relied on exposing popular horizontal windows in a layer. The [fixed-read extension](https://github.com/amcnamara/research-complexity/blob/d8ea80fc5d8c2420f69de3b2905331350caacb91/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/read_threshold.md#sampling-for-products) still uses a horizontal read cap for that step.

Here we temporarily condition on a few horizontal list membership bits for a single test letter. This makes the horizontal indicators nearly uncorrelated on average. Sampling vertical windows controls how much the same bits can affect predictions of the vertical indicators. We average the temporary conditioning away **before** charging information. There is no record of these bits across layers or letters.

## A common record for all requests

Use the input law of (2). Test only lines. Write $X$ for the word and $Y$ for the supplier message. For fixed size all inputs and observable actions have finite range, so the public coins can be represented by the resulting deterministic protocol.

Let $`s=\max(1,\lfloor u\rfloor)`$. Divide the storage into cells of $s$ bits, clipping the last. A window contains a cell and its successor if present. Thus the maximum window length is $2s$ and their total length is at most $2h$. The window starting with the cell of the first bit of a read contains the read. Omit empty reads, which return no information.

We spell out the [adaptive extraction](https://github.com/amcnamara/research-complexity/blob/58a3d9a33dfbd0d4716cd04989d3e20efa9eab36/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-strip-reads/proof.md#from-an-adaptive-report-to-lists) to specify which lists need local access. Take $b$ integral and put

```math
K=\left\lfloor\sqrt{D/(b+1)}\right\rfloor,\qquad
k=Kb,\qquad n=\lceil Rh+8h/K\rceil,\qquad d=n/h.
```

Thus $`K\to\infty`$, $k=o(D)$ and $`d\to R`$, with $`n\lt h`$ eventually. Fix the tape, word and line. Group tables by report, on a vertical also recording the ordered window sequence, padded by a dummy to length three. Given the sequence and these window contents one can decide membership in a specified vertical class by replay, stopping at the first departure. This computes the exact later addresses as needed. A horizontal class can be enumerated from $Y$.

In a trial draw a uniform table to sample its class by mass. Discard classes smaller than $`2^{h-q-4h/K}`$ at a total loss at most $`(h+1)^3 2^{-4h/K}`$. Draw $K$ fresh independent uniform tables in the retained class. The probability of at least $n$ constant columns is bounded by

```math
\binom hn 2^n 2^{K(q-n)+4h}\le 2^{-2h},
```

by choosing the columns and values and dividing the count of possible draws by the class size to power $K$. Discard this case. Otherwise pad the constant columns to an $n$-list by a fixed rule. When all draws succeed the list misses at most $k$ rows. Every row with a nonconstant letter costs at least one mistake over the draws, because the whole reader input is the same. Repetitions still count by row.

Use $`(2K)^{2K}`$ independent trials, with auxiliary coins for each line and trial. Fresh random permutations of all tables can give the class draws by taking the first member each time. Replay the initial table and then its class draws using the trial number and the required storage. Call a trial adequate if it gives a list with at most $k$ misses. On verticals prefer an adequate trial with at most two reads, called short, over one using three, called long. Use the first adequate trial within the preferred available kind. On horizontals just take the first adequate trial. If none exists declare the line inactive and give it a fixed $n$-list.

For a given kind with uniform-table success mass at least $1/K$, one trial gets joint success in that kind before the constant-column discard with probability at least $`(2K)^{-K}`$ eventually. Apply convexity of the $K$-th power to class success fractions, zeroing discarded and other kinds. The trials then miss an adequate list of that kind with probability at most $`\exp(-(2K)^K/2)`$ eventually.

Record the trial number or inactivity, vertical window sequence if applicable, and missed rows on each active line. This trace costs $o(h)$ bits since there are $`4D^2`$ lines, each needing

```math
O\left(1+\log h+K\log K+\log\sum_{i=0}^k\binom Di\right)=o(D)
```

bits. For $`k\ge1`$ bound the sum by $`(k+1)(eD/k)^k`$. Active lines count on their unmarked rows. Each horizontal direction counts on expected fraction at least $`2/3-o(1)`$ since smaller success fractions cost at most $1/K$ and marks at most $k/D$.

Give a counted vertical credit $a=1$ for short or $a=1/2$ for long, and use $a=0$ otherwise. With short and long success masses $`p_s,p_l`$ on a fixed vertical, expected credit over trials and a uniform height is at least $`p_s+p_l/2-o(1)`$. If $`p_s\ge1/K`$ the credit approaches one, otherwise $`p_l\ge1/K`$ suffices for at least half up to vanishing loss, and if both are small the claim is immediate. Averaging gives

```math
\mathbb E a\ge 2/3-\theta_D/2-o(1).
\qquad (3)
```

We used the probability of actually making a third read to bound the long **success mass**. The selected trials need not have the same address distribution as the original observer.

## One sample of vertical storage

Now fix the original tape, the coins for all trials, and any trace of positive probability. Window sets are fixed and the lists are functions of $Y$. Each vertical uses at most three windows for its list, at most two if short. Use an empty set for inactive lines. No structure on horizontal lists is assumed.

Put
```math
T=\lfloor(h/s)^{1/16}\rfloor,\qquad p=T^{-2},\qquad
\delta=p^3,\qquad \epsilon=\delta^2/T^2 .
```

Initially expose windows used by more than $`\epsilon D^2`$ verticals. There are at most $`3/\epsilon`$. In each of $T$ independent rounds expose each window independently with probability $p$. Write $`A_t`$ for the observations through round $t$, including initial contents and choices. Use an independent uniform stopping index $`0\le t\lt T`$, and write $`A=(t,A_t)`$. The expected number of exposed bits, even through all $T$ rounds, is bounded by

```math
6s/\epsilon+2hpT=o(h)
```

because $`T\to\infty`$ and $`sT^{16}\le h`$. The choices use independent auxiliary randomness.

We recall the [signed sampling estimate](https://github.com/amcnamara/research-complexity/blob/58a3d9a33dfbd0d4716cd04989d3e20efa9eab36/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-strip-reads/proof.md#predicting-a-list-indicator-by-sampling) for a family of arbitrary size $N$. Let $`B,C`$ be fixed functions of the message, $`0\le B\le1`$, with no range bound needed on $C$. Let $`U_1,\dots,U_N`$ in $`[0,1]`$ each depend only on the initial contents and a fixed set $`e_j`$ of at most three further windows. Suppose each further window occurs in at most $`\delta N`$ sets. Then

```math
\mathbb E\frac1N\sum_{j=1}^N
 \left|\mathrm{Cov}(B,U_j\mid A,C)\right|\le 2/\sqrt T.
\qquad (4)
```

In particular $C$ may be any preselected sequence of horizontal bits, regardless of their storage dependence. It must be fixed as a function before sampling.

For the proof put $`B_t=\mathbb E[B\mid A_t,C]`$. The expected squared increments sum to at most one by telescoping second moments. At a given $t$, take $`\sigma_j`$ to be the sign of the covariance conditional on $`A_t,C`$. Let $S$ denote the next independent window sample and put

```math
\widehat U=\frac1N\sum_j\sigma_j U_j\,
 \mathbf1\{e_j\subseteq S\}/p^{|e_j|}.
```

The sampling factor has mean one given message and past. Two factors have mean product $`p^{-|e_j\cap e_l|}`$, with at most $`3\delta N^2`$ ordered pairs intersecting. Hence $`\mathbb E\widehat U^2\le1+3\delta/p^3=4`$. The left side of (4) is $`\mathbb E[(B-B_t)\widehat U]=\mathbb E[(B_{t+1}-B_t)\widehat U]`$, since $`\widehat U`$ is known after the next round given $C$. Cauchy–Schwarz at the uniform stopping index proves (4). Overlap and dependence of the stored bits are allowed.

## The assigned pair

Use a fixed test letter $i$. Write $`V_v`$ for its membership indicator on the vertical over $`v=(x,y)`$ and $`H_{j,r,z}`$ for membership on the horizontal of slope $j$, offset $`r=w_j(v)=y-jx`$ and height $z$. A bar means conditional expectation given $A$, still at the fixed tape and trace.

For each short active vertical, assign a slope in whose strip of constant offset neither of its remaining windows is used by more than $`\delta D`$ verticals, if possible. Write $`N_{\omega}`$ for the remaining vertical use counts of windows $`\omega`$ after initial exposure. An unassignable short vertical must use some one window frequent in two different directions through it. Each window is frequent on at most $`N_{\omega}/(\delta D)`$ strips per slope. As strips of different slopes determine a unique intersection, there are at most

```math
3\sum_{\omega} (N_{\omega}/(\delta D))^2
\le 9\epsilon D^2/\delta^2=o(D^2)
\qquad (5)
```

such verticals. We used $`\sum_{\omega} N_{\omega}\le3D^2`$ and $`N_{\omega}\le\epsilon D^2`$.

For any strip and height use its horizontal indicator as $B$ in (4), with $C$ empty. Use the $D$ vertical indicators along that strip as the family, replacing by zero any not assigned to that slope. This meets the frequency cap. On averaging and adding the three slopes, at a uniform row we get

```math
\mathbb E\left[\mathbf1_{\mathrm{assigned}}
 \left|\overline{VH}-\bar V\bar H\right|\right]\le6/\sqrt T
\qquad (6)
```

where $H$ is the assigned horizontal indicator when defined, $`V=V_v`$. This is the earlier pair estimate with full horizontal access.

## A vertical and two unrestricted horizontals

Fix a height $z$, letter $i$ and two distinct slopes. Their offsets $x',y'$ are independent uniform coordinates for a uniform base point $v$, since the offset map is invertible. Suppress $z,i$ and denote the horizontal indicators by $`F_{x'},G_{y'}`$. We will show

```math
\mathbb E_{v,A}\left(
\overline{V_v F_{x'}G_{y'}}
 -\sqrt{\bar V_v\bar F_{x'}\bar G_{y'}}
\right)_+=o(1).
\qquad (7)
```

**Two orders of conditioning.** Set $`m=\lfloor T^{1/3}\rfloor`$. Independently draw $m$ uniform offsets $`J_1,\ldots,J_m`$ with replacement. For $`0\le l\le m`$ use the additional observations

```math
C_l=(G_{J_1},\ldots,G_{J_l}).
```

Conditioning on a prefix always includes the chosen offset indices. Equivalently first fix the indices, then regard each prefix as a function of the message. Choose $L$ uniformly in $`\{0,\ldots,m-1\}`$ independently. A prime on a bar means extra conditioning on $`C_L`$, including $L$ and the indices. These extra data are only used within this comparison.

**Horizontal covariance.** Fix $A$ and $`x'`$. Reveal the independent offsets and their bits in order. Put $`M_l=\mathbb E[F_{x'}\mid A,C_l]`$. Given the observations through $l$, exposing a new bit $`G_y`$ at an independent uniform index $y$ yields $`M_{l+1}`$. For each fixed next index the conditional covariance with that bit equals

```math
\mathbb E[(M_{l+1}-M_l)G_y\mid A,C_l,J_{l+1}=y].
```

Indeed the new prediction can replace the original indicator in this product because the bit is observed. The sum over steps of expected squared prediction changes is at most one, by telescoping the second moments of $`M_l`$. Cauchy–Schwarz and the uniform stopping index give, after also averaging over $`x'`$ and $A$,

```math
\mathbb E\left|\overline{FG}'-\bar F'\bar G'\right|\le m^{-1/2},
\qquad F=F_{x'},\quad G=G_{y'}.
\qquad (8)
```

Here $`y'`$ can be a fresh uniform offset because the next index is independent of the prefix and $`x'`$. Unused indices give no additional information.

**Vertical change.** Now fix the offset sequence first. For every step use (4) with $`C=C_l`$, $`B=G_{J_{l+1}}`$ and the family of **all** $`D^2`$ vertical indicators. Each remaining window occurs at most $`\epsilon D^2\le\delta D^2`$ times. For a bit $B$ and any observation $P$,

```math
\mathbb E\left[
\left|\mathbb E[V\mid P,B]-\mathbb E[V\mid P]\right|
\ \middle|\ P\right]
=2\left|\mathrm{Cov}(V,B\mid P)\right|.
\qquad (9)
```

The two signed contributions of $B=1$ and $B=0$ sum to zero and the first equals the covariance. This includes deterministic bits. Thus each step changes the vertical prediction by at most $`4/\sqrt T`$ in mean absolute value over observations and a uniform vertical. Sum the changes up to $L$ and average the offset sequence to get

```math
\mathbb E|\bar V'-\bar V|\le4m/\sqrt T.
\qquad (10)
```

A single prefix at this fixed height and letter works across the entire base. A prefix chosen using the tested base point could invalidate this use of (4).

**Remove the extra bits.** Conditional Cauchy–Schwarz for indicators gives

```math
\begin{aligned}
\overline{VFG}'&\le\sqrt{\bar V'\,\overline{FG}'}\\[0pt]
 &\le\sqrt{\bar V}\sqrt{\bar F'\bar G'}
     +\sqrt{|\bar V'-\bar V|}
     +\sqrt{|\overline{FG}'-\bar F'\bar G'|}.
\end{aligned}
```

At fixed $v,A$ average over the extra observations and their coins. The left side becomes $`\overline{VFG}`$, and the first term has mean at most $`\sqrt{\bar V\bar F\bar G}`$ by Cauchy–Schwarz. Taking the positive part of the difference and averaging over $v,A$, (8) and (10) bound the error by

```math
2\sqrt{m/\sqrt T}+m^{-1/4}=o(1).
```

This proves (7), uniformly in the letter, height, slope pair and fixed trace. The shared observations remain just $A$. In particular we never include the horizontal bits for all possible test letters in the record.

## Cost of the shared record

Use the [entropy charge](https://github.com/amcnamara/research-complexity/blob/58a3d9a33dfbd0d4716cd04989d3e20efa9eab36/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-strip-reads/proof.md#charging-the-word) with fractional vertical credit. At a row let $j$ count active unmarked horizontals and $a$ be the vertical credit. Let $e$ indicate an unassignable short vertical. Choose counted lists in fixed order under the following rule.

| First applicable case | Selection | Weight $w$ |
|---|---|---|
| $`j=3,a=1,e=0`$ | Vertical and assigned horizontal | $2$ |
| $`j\ge2,a\gt0`$ | Vertical and two counted horizontals | $3/2$ |
| Some line counts | One counted line | $1$ |
| Otherwise | None | $0$ |

A case check gives

```math
j+2a\le1+2(w+e).
```

In particular $j=3$ with $a=1/2$ needs only the second row. By (3), (5) and the horizontal coverage fractions, the expected mean of $w$ over all rows and inputs is at least $`7/6-\theta_D/2-o(1)`$.

At a fixed row $r$ of positive weight, let $`P_r(i)`$ be the probability given the tape, trace and $A$ that all selected lists contain $i$, without specifying the actual letter. Set

```math
Z_r=\frac1h\sum_{i=1}^h P_r(i)^{1/w},
```

and set $`Z_r=d`$ at weight zero. Then $`\mathbb E(Z_r-d)_+=o(1)`$ over a uniform row and observations. For a single list this follows from its size. For a pair or triple use respectively (6) or (7). The main terms after powering become $`\sqrt{\bar V\bar H}`$ or $`(\bar V\bar F\bar G)^{1/3}`$, with letter mean at most $d$ by Hölder since every list has density $d$. For $`0\lt c\le1`$ we have $`x^c\le y^c+(x-y)_+^c`$ on nonnegative arguments. The averaged error still vanishes by concavity. The estimates use nonnegative errors, so restricting to trace-selected rows and adding the three possible slope pairs is valid.

Write $Q$ for all independent coins of the protocol, extraction and storage sampling including stopping index. Let $U$ be the uniform law on letters and $W$ the trace and exposed contents. Future independent choices do not change the conditional probabilities above. We have $`H(W\mid Q)=o(h)`$ by the trace and sample bounds, since the contents have known lengths given trace and coins. Independence of the original letters given $Q$ and entropy subadditivity give in bits

```math
\begin{aligned}
\sum_r I(X_r;W\mid Q)&\le H(W\mid Q)=o(h),\\[0pt]
\sum_r I(X_r;Y\mid Q,W)&\le\sum_r I(X_r;Y,W\mid Q)\le h+o(h).
\end{aligned}
```

Fix positive-probability observations $`Q,W`$. Let $`\alpha`$ be the resulting letter law at row $r$, and $`I_r`$ its mutual information with $Y$ in this conditional experiment. For positive weight, conditioning further on $`X_r=i`$ forces the selected membership event. Relative entropy to the message law before specifying $i$ therefore costs at least $`\log_2(1/P_r(i))`$ for each $i$ in the support. Average with weights $`\alpha_i`$ and use log-sum with reference masses $`U_iP_r(i)^{1/w}`$ to obtain

```math
I_r+wD_{\mathrm{KL}}(\alpha\Vert U)
\ge -w\log_2 Z_r
\ge w\log_2(1/d)-\frac{2(Z_r-d)_+}{d\ln 2}.
```

The bound also holds for weight zero. The mean divergence costs $`I(X_r;W\mid Q)`$ and $`w\le2`$. Sum and average to get $`\log_2(1/d)\,\mathbb E\sum_r w_r\le h+o(h)`$. Substituting the lower bound on the mean weight and $`d\to R`$ proves (2).
