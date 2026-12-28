# A uniform modulus for an addressable third interval

**Candidate partial converse.** Use the [third interval experiment](https://github.com/amcnamara/research-complexity/blob/12cba4cede99d89b6d7ae42f541eddfa5848a0ac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-third-interval/proof.md) with $`0\lt\epsilon\le1`$ fixed before growing primes $D$. The supplier describes an arbitrary word on $`\mathbb F_D^3`$ over $`[h]`$ using $`h=D^3`$ bits before demand. The observer has a request and a binary table. It has full access for singletons and horizontal lines of slopes $1,2,3$ in each layer. For each vertical it has at most two contiguous reads of length at most $`u=o(h)`$ followed optionally by one interval of length at most $`\lfloor\epsilon h\rfloor`$. Each address and use may depend on the request, table, public coins and earlier replies. The reader has the request, actual addressed letters, public coins and a fixed $q$-bit report including control. Computation and descriptions are free.

After fixing any input, public coins must give probability at least $2/3$ of at most $`b=o(D)`$ errors jointly on a line and none on a singleton. Write $`\theta_D`$ for third-read frequency on independent uniform word, table and vertical with the public tape. For $`\limsup\theta_D\le1/1000`$, let $`R(\epsilon)`$ be the infimum of achievable $`\limsup q/h`$. Put $`L_0=3000/3499`$ and $`d_0=2^{-L_0}`$. Then for an absolute $C$,

```math
R(\epsilon)\ge 2^{-L_0(1+C\epsilon^{1/4})},
\qquad d_0-R(\epsilon)=O(\epsilon^{1/4}).
\qquad (1)
```

The claim concerns the rate of convergence. Compactness alone gives no such exponent. To prove (1), keep the short reads on their original scale. Sample the larger windows with probabilities proportional to the **square roots** of their frequencies on one fixed trace. No independence of the supplier bits will be used.

## Trace and short observations

Consider any subsequence with $`q\le Rh`$ for fixed $`0\lt R\lt1`$. In fact this requires $`R\ge 2^{-3/2}\gt1/4`$ by the one-direction argument below. Denote independent uniform letters by $`X_r`$, their word by $X$, and the supplier string by $Y$.

Partition $Y$ into consecutive cells of $`\lfloor\epsilon h\rfloor`$ bits with the last clipped, and take each cell together with its successor if any as a window. There are $`M\le 2/\epsilon`$ such windows eventually, each at most $`2\epsilon h`$ bits. Write $`B_g`$ for the contents of window $g$. Assign a third interval to the window starting at its first cell. Use the first window for a zero-length third read. Separately use the [short windows](https://github.com/amcnamara/research-complexity/blob/7fdcc85d38c78b96205fdda09ef84de84aaecdd6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/proof.md#extract-the-lists-with-vertical-locality) for the first two reads.

Use the cited list extraction with the third window index from this new partition. To detail the inputs to that argument, at fixed word, protocol tape and vertical, group tables by report, read kind and ordered window indices, using dummy symbols for missing reads. Class membership can be checked from these windows by replay, rejecting a table at its first differing window or decision. This includes dependence of the third address on the first two replies. On horizontals group by report and replay using $Y$. The extra number of classes per report is at most a constant times $`(h+1)^3`$.

With $`K=\lfloor\sqrt{D/(b+1)}\rfloor`$, $`k=Kb=o(D)`$ and $`n=\lceil Rh+8h/K\rceil`$, discard classes smaller than $`2^{h-q-4h/K}`$. Their mass vanishes faster than $1/K$. In a class chosen by a uniform test table, take $K$ independent uniform tables from that class using fresh coins. The chance in a retained class of at least $n$ constant columns is at most $`\binom hn2^n2^{K(q-n)+4h}\le2^{-2h}`$. Otherwise pad the constant columns to a list of size $n$, of density $`d=n/h\to R`$. Joint success of the draws implies at most $k$ row misses since a nonconstant addressed column incurs at least one mistake. By convexity a kind with successful table mass at least $1/K$ has an adequate list except with probability $o(1)$ after $`(2K)^{2K}`$ independent trials, as in the cited proof.

Prefer an adequate short trial to a long one. Store activity, chosen trial, kind, window indices and marked misses on a trace. This costs $o(h)$ bits over all lines by the same binomial estimate. Use fixed dummy lists on inactive lines. Given the trace and tape including trial coins, lists are functions of the stated storage. In particular a long vertical at base $v$ uses only two short windows and $`B_{g(v)}`$, with **label fixed on the trace**.

At a row write $j$ for the number of active unmarked horizontals, and $a$ for vertical credit, equal to $1$ for an active unmarked short vertical, $2/3$ for an active unmarked long one and zero otherwise. Averaging over uniform rows and coins including the random input,

```math
\mathbb E j\ge2-o(1),\qquad
\mathbb E a\ge2/3-\theta_D/3-o(1).
\qquad (2)
```

Indeed conditional short and long successful table masses $`p_s,p_l`$ give expected credit at least $`p_s+2p_l/3-o(1)`$ by the two $1/K$ tests and $`k/D=o(1)`$. This uses the original frequency. The selected long labels can have a different distribution.

For the one-direction bound use just one slope and let $`Q'`$ denote protocol and trial coins. The message and trace reveal which rows count and give an $n$-list containing each counted letter. Thus each counted row has conditional entropy at most $`\log_2 n`$, and the rest at most $`\log_2 h`$. Since that direction counts on fraction at least $`2/3-o(1)`$ in expectation and the original letters are independent given $`Q'`$, conditional subadditivity gives $`(2/3-o(1))h\log_2(1/d)\le H(Y,\text{trace}\mid Q')\le h+o(h)`$. Taking the limit gives the claimed floor.

### Precisely which short-read estimates are used

At a fixed trace perform the [short sampling](https://github.com/amcnamara/research-complexity/blob/7fdcc85d38c78b96205fdda09ef84de84aaecdd6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/proof.md#two-frequency-cutoffs) only on the first two windows of every selected vertical. Use the fixed initial exposure, then independent sampling stopped at a uniform round as there. The expected exposed length is $o(h)$. This sample uses the trace and fresh coins only to choose addresses. It works under an arbitrary conditional law of $Y$.

Here are the consequences needed from [equations (8) to (13)](https://github.com/amcnamara/research-complexity/blob/7fdcc85d38c78b96205fdda09ef84de84aaecdd6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/proof.md#three-unrestricted-horizontals). At a fixed height and test letter let $V$ and $`H_i`$ indicate membership in the vertical and incident slope $i$ lists. With bars denoting conditional means given the short observations and any other **common** conditioning fixed before the short sampling, we use the following.

* Except for $`o(D^2)`$ short base points, a slope assigned from the short window incidences has $`\overline{VH_i}\le\bar V\bar H_i`$ up to mean positive excess $o(1)$.
* If $V$ is determined by its short windows given the common conditioning, for any subset $I$ of $j=2,3$ slopes the mean positive excess is $o(1)$ in

```math
\overline{V\prod_{i\in I} H_i}
\ \le\ (\bar V)^{(j-1)/j}\left(\prod_{i\in I}\bar H_i\right)^{1/j}.
\qquad (3)
```

The bars in (3) denote conditional means. The errors average over the sample and uniform base points. They are uniform in the conditional law, trace, height and letter. The projection argument bounds horizontal prediction errors using the fixed sets of short windows, then uses measurability of $V$ only in the final conditional Hölder step. Thus for a fixed $g$ we may condition throughout on $`B_g`$, apply (3) on points labelled $g$, and take the other vertical indicators to be zero in that application. The same sampling rule works in every application. Summing the nonnegative errors costs at most $M$ times a vanishing term, still $o(1)$ at **fixed** $\epsilon$. This does not expose all $`B_g`$ in the entropy accounting.

## Sampling the long windows

Let $`m_g=D^{-2}|\{v:\text{active long at }v,\ g(v)=g\}|`$ before marks. For the trace put

```math
S=\sum_g\sqrt{m_g}\le\sqrt M,\qquad
\pi_g=\sqrt{m_g}/S.
\qquad (4)
```

If $S=0$ skip these exposures. Otherwise draw $T$ indices independently with replacement according to $\pi$, using coins independent of the message and short sample given the trace. Take an independent uniform $`t\in\{0,\ldots,T-1\}`$ and expose the first $t$ contents. Denote all observations so far by $A$, including tape, trace, short sample and these long observations. The short sample can equally be made after the long exposures, as their index choices are conditionally independent and the short rule does not depend on the long contents.

Fix a height, a test letter and one horizontal strip of slope $i$, meaning a fixed offset $`y-ix`$ at all heights. Its horizontal indicator $H$ at this height is constant as a function of storage along that strip. Put

```math
f_g(H)=\mathbb E[H\mid A,B_g],\qquad
\bar H=\mathbb E[H\mid A],\qquad
e_g(H)=\mathbb E[(f_g(H)-\bar H)^2\mid A].
```

Conditional on the original tape, trial coins and trace, the following holds even after fixing the short sample and its contents.

```math
\mathbb E\sum_g\pi_g e_g(H)\le 1/T.
\qquad (5)
```

Indeed let $`F_t`$ be the prediction of $H$ after the first $t$ long exposures, with the short sample already known. The next independent index gives expected squared increment equal to the weighted sum at that step. The increments telescope in second moment from $`\mathbb E F_0^2`$ to $`\mathbb E F_T^2\le1`$. Repeated or overlapping windows require no change.

### Products at the chosen address

For any two or three slopes the conditional error satisfies

```math
\left|\mathbb E\left[\prod_{i\in I} f_g(H_i)\mid A\right]
               -\prod_{i\in I}\bar H_i\right|
\le\sum_{i\lt j,\ i,j\in I}\sqrt{e_g(H_i)e_g(H_j)}.
\qquad (6)
```

For two factors this is Cauchy–Schwarz on centered variables. For three, center the first and subtract the product of the other two means from the remaining product. Its absolute change is bounded by the sum of their absolute changes since both factors lie in the unit interval. Apply Cauchy–Schwarz twice and use the two-factor case on the remaining term.

At fixed $A$ let $`E_{i,g}`$ be the mean of $`e_g(H_i)`$ over all offsets of slope $i$. The two offsets of distinct slopes at a uniform base point are independent uniform. Therefore

```math
\begin{aligned}
\mathbb E_v\,\mathbf1_{\{v\text{ long},\ g(v)=g\}}\sqrt{e_g(H_i)e_g(H_j)}
&\le \sqrt{m_g E_{i,g} E_{j,g}}\\[0pt]
&\le \tfrac12\sqrt{m_g}(E_{i,g}+E_{j,g}).
\end{aligned}
\qquad (7)
```

The first step drops the address restriction **after** Cauchy–Schwarz, before factoring the two energies. It does not assert independence within the address class. Sum over $g$ and the three pairs, apply (4) and (5) strip by strip, and average over $A$. This bounds the mean of the right side of (6) at the actually selected long address, restricted to long points, by $`3S/T`$. The estimate uses only pairwise independence, and also bounds the error on any marked or unmarked subfamily.

## Keep the product error before taking roots

Return to one row. Bars now condition on $A$. For a counted vertical and $`j=2,3`$ counted horizontals, let $P$ denote their joint membership probability at the test letter given $A$. At a long point first use (3) with the extra $`B_{g(v)}`$ and average it out. By Hölder,

```math
P\le(\bar V)^{(j-1)/j}
\left(\mathbb E\left[\prod_{i\in I} f_{g(v)}(H_i)\mid A\right]\right)^{1/j}
+\xi,\qquad \mathbb E\xi=o(1).
```

Here $\xi$ is the conditional mean of the positive excess and the last average includes uniform base points restricted by an indicator. For short points apply (3) directly. Since probabilities are bounded by one, taking the $j$-th power costs at most $`j\xi`$ in additive error. With (6) and (7) this gives

```math
P^j\le(\bar V)^{j-1}\prod_{i\in I}\bar H_i + E,
\qquad E\ge0,\qquad \mathbb E E\le 3\sqrt M/T+o(1).
\qquad (8)
```

Selections of the counted subset depend on the trace. The finitely many short projection errors can be summed, while the same three pair terms dominate every subset.

Use the following choices of lists and weight $w$ in order. Take $P$ to be the probability of the selected intersection.

| Row | Lists | $w$ |
|---|---|---|
| Three counted horizontals and a counted short vertical with assigned slope | Vertical and assigned horizontal | $2$ |
| Two or three counted horizontals and a counted vertical | All counted | $`2-1/j`$ |
| At least one line counts | One counted list in fixed order | $1$ |
| Otherwise | None | $0$ |

Writing $e$ for the indicator of an unassigned active short vertical gives $`j+2a\le1+2(w+e)`$ in every case. The short exception estimate and (2) imply

```math
\mathbb E w\ge 7/6-\theta_D/3-o(1).
\qquad (9)
```

At a positive weight each bound has the form $`P^k\le\prod_{i=1}^{m}p_i+E`$, where $`p_i`$ are conditional membership probabilities of individual lists, possibly repeated. In (8) take $`k=j`$ with $`j-1`$ vertical copies. For the first row use the assigned pair estimate with $k=1$, $m=2$ and mean error $o(1)$. For one list take $`k=m=1`$ and zero error. Thus $`m=kw`$ in every case. Here $k$ is a power index local to this estimate.

The useful change to the [information argument](https://github.com/amcnamara/research-complexity/blob/7fdcc85d38c78b96205fdda09ef84de84aaecdd6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/proof.md#the-information-charge) is to pay **three** times the letter divergence at every row. This permits a linear bound on the error even at zero membership probability. Put $`N=3k`$ and

```math
B=\frac{1}{N}\left(\sum_{i=1}^m p_i/d+N-m\right)\ge1/3.
```

By arithmetic–geometric mean with $`N-m`$ extra ones, $`\prod p_i\le d^m B^N`$. The root of this upper comparison is $`b_*=d^{w/3} B\ge1/12`$ since $`d\ge1/4`$. Consequently

```math
P^{1/3}\le d^{w/3}B+12^8 E.
\qquad (10)
```

Indeed with $`x=P^{1/3}\gt b_*`$ we have $`(x-b_*)b_*^{N-1}\le x^N-b_*^N\le E`$ and $`N\le9`$. Every $`p_i`$ averages to $d$ over uniform test letters because the lists have size $n$. Thus $B$ averages to one. Set $`Z_r=h^{-1}\sum_i P_r(i)^{1/3}`$ and use $`Z_r=1`$ at zero weight. We have

```math
\mathbb E (Z_r-d^{w/3})_+
\le 12^8(3\sqrt M/T+o(1)).
\qquad (11)
```

## Charge the exposed bits once

Write $Q$ for all independent random seeds, including the sampling seeds and stopping indices, and $W$ for the trace and exposed contents. Sampling with probabilities from (4) can use independent uniforms mapped through the trace. Given trace and seeds all addresses and lengths are known. Future independent seeds give no new information about $Y$ or $X$. Hence $`A=(Q,W)`$ for the conditional probabilities above, up to unused independent randomness. With entropies in bits,

```math
H(W\mid Q)\le 2\epsilon Th+o(h),\qquad H(Y,W\mid Q)\le h+o(h).
```

The second inequality uses recovery of every exposed bit from $Y$, trace and seeds. Given $A$, let $\alpha$ be the conditional law of the actual letter at row $r$, and $U$ the uniform law on letters. Specifying $`X_r=i`$ forces the selected event whenever $`\alpha_i\gt0`$. Relative entropy against the message law before this specification is at least $`\log_2(1/P_r(i))`$. Average over $\alpha$ and use log-sum against the masses $`U_i P_r(i)^{1/3}`$ to obtain, in the conditional experiment,

```math
I_r+3D_{\mathrm{KL}}(\alpha\Vert U)
\ge -3\log_2 Z_r
\ge w\log_2(1/d)-\frac{12}{\ln2}(Z_r-d^{w/3})_+ ,
```

where $`I_r`$ is the conditional experiment's mutual information of the letter with $Y$. The last step uses $`d^{w/3}\ge1/4`$. The left side averaged and summed over rows is at most

```math
\begin{aligned}
\sum_r\left[I(X_r;Y,W\mid Q)+2I(X_r;W\mid Q)\right]
&\le H(Y,W\mid Q)+2H(W\mid Q)\\[0pt]
&\le (1+4\epsilon T)h+o(h).
\end{aligned}
```

This uses independence of the original letters given $Q$ and conditional subadditivity. Combining (9) and (11) gives for every fixed positive integer $T$,

```math
(7/6-\theta_D/3)\log_2(1/d)
\le 1+4\epsilon T+\frac{36\cdot12^8}{\ln2}\frac{\sqrt M}{T}+o(1).
\qquad (12)
```

Take $`T=\lceil\epsilon^{-3/4}\rceil`$ before sending $D$ to infinity. Since $`M\le2/\epsilon`$, the two explicit losses are $`O(\epsilon^{1/4})`$ with absolute constants. Since $`7/6-1/3000=1/L_0`$, this proves the claimed lower bound by excluding any subsequence below it. The one-direction bound already excludes rates below $1/4$. The elementary bound $`1-2^{-x}\le x\ln2`$ for $`x\ge0`$ yields (1) in conjunction with the [known upper construction](https://github.com/amcnamara/research-complexity/blob/12cba4cede99d89b6d7ae42f541eddfa5848a0ac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-third-interval/proof.md). This proof yields no linear bound.
