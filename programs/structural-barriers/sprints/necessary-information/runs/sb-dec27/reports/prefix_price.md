# The value of a short common prefix on rare verticals

**Supervisor calculation for [reuse](../../../../../OBLIGATIONS.md) · sb-dec27 · 28 December UTC.** The three-window argument and the full-disclosure example suggest a test between their access rules. Give a vertical taking its third short read one extra fixed prefix of the supplier message, of length at most $`\lfloor\epsilon h\rfloor`$. Only those verticals see it. Let $R(\epsilon)$ be the infimum of achievable limiting upper report rates $`\limsup q/h`$. Put $`\theta=1/1000`$, $`L_0=3000/3499`$ and $`d_0=2^{-L_0}`$. The candidate conclusion for all sufficiently small fixed $`\epsilon\gt0`$ is

```math
d_0^{1+\epsilon}\le R(\epsilon)\le
2^{-(L_0+\epsilon/200000)}.
\qquad (1)
```

Thus the saving from a small linear prefix is of order $\epsilon$. An $o(h)$ common prefix preserves the original rate. The lower estimate even allows the observer to see this prefix on every vertical before its first read. The upper estimate still uses three short intervals in addition to the prefix. It leaves open the cost when the third interval alone must contain all the extra information.

Use the model of [the three-read proof](https://github.com/amcnamara/research-complexity/blob/7fdcc85d38c78b96205fdda09ef84de84aaecdd6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/proof.md). For growing primes $D$ put $h=D^3$. The supplier sends $h$ bits about an arbitrary word on $`\mathbb F_D^3`$ over $[h]$ before demand. The observer knows a binary table on letters and the request. Singletons and lines of slopes $1,2,3$ in horizontal layers have full access. Each ordinary vertical read is an adaptive contiguous interval of at most $u=o(h)$ bits. The third-read probability under uniform independent word, table and vertical, and the public tape, has upper limit at most $\theta$. The reader gets the request, its letters, public tape and one fixed report of $q$ bits including control. After each input is fixed, independent coins must give probability at least $2/3$ of at most $o(D)$ wrong answers jointly on a line and none on a singleton. Work and descriptions are free. The bound optimizes over admissible short lengths.

## Paying for the prefix once

Write $Y$ for the supplier message. In the cited list extraction fix the prefix along with each trial's window contents when replaying tables. For a fixed word and tape the prefix is constant across the tables. No extra class count is needed. Include the prefix in the initial observations of the sampling argument. Conditional laws of $Y$ there are arbitrary, so the increments, overlap estimates and the stripwise predictions still apply. The prefix is the same throughout each strip. In particular the vertical indicator is known with the specified windows. The line credits and the lower bound $`7/6-\theta/3-o(1)`$ on the mean weight are unchanged.

Let $Q$ contain all independent coins, $W$ the trace and exposed contents including the prefix, and $X_r$ the actual uniform independent letters before conditioning. The trace still uses $o(h)$ bits and the other sampled contents have expected length $o(h)$. Hence

```math
H(W\mid Q)\le\epsilon h+o(h),\qquad H(Y,W\mid Q)\le h+o(h).
```

The second inequality uses that all exposed contents are recoverable from $Y$, the trace and the coins. The [last information inequality](https://github.com/amcnamara/research-complexity/blob/7fdcc85d38c78b96205fdda09ef84de84aaecdd6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/proof.md#the-information-charge) puts weight at most two on the divergence from the uniform letter law. After averaging, its entire left side summed over rows is at most

```math
\begin{aligned}
\sum_r \left[I(X_r;Y\mid W,Q)+2I(X_r;W\mid Q)\right]
&=\sum_r \left[I(X_r;Y,W\mid Q)+I(X_r;W\mid Q)\right]\\[0pt]
&\le H(Y,W\mid Q)+H(W\mid Q).
\end{aligned}
```

For any subsequence with $q\le Rh$ and fixed $0\lt R\lt1$, this gives $`(3499/3000)\log_2(1/R)\le1+\epsilon+o(1)`$. Taking limits proves the first bound, including the case of a vanishing prefix. With zero prefix the [three-strip construction](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#matching-the-credit) attains $d_0$.

## A weak bias on the full rows

Use the [common letter set of REUSE](../tickets/sb-rare-full/proof.md). I used the proof with SHA-256 `bf30dbf17489acaeba855bdb3abb105bccf99e65526195bf2187c57b024b617a`. The change here is to let its bias go to zero and charge only the included full-row letters against list size. Take $r=\epsilon$ fixed and small, $\delta=1/100000$, and set

```math
\begin{aligned}
b&=499/3000-\delta r,&x&=1-1/(2(1-b)),\\[0pt]
a&=1-1/(3x),&c&=\theta/x,\\[0pt]
L&=L_0+\delta r/2,& d&=2^{-L}.
\end{aligned}
```

With probability $x$ use choice A, serving all horizontals and the union of three strip families of limiting union and triple fractions $a,c$. Otherwise use choice B, serving all verticals, one uniform horizontal slope and fraction $b$ of layers. The two miss probabilities are $`x(1-a)=(1-x)(1-b)2/3=1/3`$. The third read is taken just on the triple intersections in A. At zero bias $`x=1001/2501`$, $`c=2501/1001000`$, and $`0.163908\lt a-c\lt0.171837`$. The shifted intervals of the cited three-strip construction still work by strict inequalities. Use $`3p(1-p)=a+D^{-1/4}-c`$ with $0.058\lt p\lt0.061$ and $`3p^2/4\gt1/400\gt c`$. Use $`\lceil(b+D^{-1/4})D\rceil`$ layers in B. Shift rounding costs $O(1/D)$ in each fraction, so both miss probabilities have slack of order $`D^{-1/4}`$ and the third-read frequency tends to $\theta$.

Put $g=r/2$, $\rho=g+(r-g)c$, and define

```math
s^3=(d-\rho)/(1-\rho),\quad J=\log_2(1/s),\quad
K=r+(1-r)\log_2((1-r)/(1-r/2)).
```

Here $K$ is the relative entropy in bits of Bernoulli $r$ against Bernoulli $g$. By continuity $s^2\gt d$. In A sample a common set $C$ with independent letter density $g$. Let $F$ be the distinct letters at triple intersections, called full rows, and $c_D=c+O(1/D)$ their **row** fraction. Require

```math
|C\cap F|\le r|F|+D^2,\qquad
|F_B\setminus C|\le (1-r)m_B+D^{3/2}
```

for each selected strip and each layer $B$ with $m_B$ full rows and distinct full letters $F_B$. Changing density to $r$ on $F$ gives joint probability at least $1/2$ eventually by the same bounded independent tails, since $`|F_B|\le m_B\le D^2`$ and there are at most $4D$ blocks. On this event the log likelihood ratio in bits is at most

```math
c_DhK+D^2\log_2\left(\frac{r(1-g)}{g(1-r)}\right).
```

The index of the first acceptable candidate therefore fits a prefix of $`c_DhK+O_r(D^2+\log h)`$ bits, allowing the usual $`3\log_2 h`$ extra bits for each independent search. Since $K\le r$ and $c\lt1/400$, the prefix fits for sufficiently large $D$. It is stored once inside the supplier's $h$ bits.

Use the permission sets of density $s$, nested layer sets of densities $d,s^2$ and vertical residuals of density $d/s^k$ for $k=1,2$ incident selected strips as in the cited construction. Strip permissions cover nonfull letters and full letters outside $C$. The small layer set covers nonfull letters and the large one covers full letters outside $C$. A selected horizontal uses the union of $C$ with the intersection of its permission and large layer set. A full vertical uses the union of $C$ with the intersection of its three permissions. It reads the three strip fields and the prefix. Other served verticals need just their incident strip fields, including the residual in the first. Unselected horizontals use the small layer set. Each strip field costs at most $`(J+L)D^2+o(D^2)`$ bits. Choice B is unchanged.

**List check.** Conditioning on $C\cap F$ leaves independent density $g$ off $F$. Apart from at most $4D^2$ local letters the three intersected tests have product density $s^3$, independently across letters, even on $F$ outside those local blocks. Their search conditions only involve local letters once $C\cap F$ is fixed. For either union with $C$, the mean size is at most

```math
s^3h+(1-s^3)\left[gh+(r-g)|F|+D^2\right]+4D^2
\le dh+O(D^2).
```

This uses $`|F|\le c_Dh`$ and the definition of $s^3$. The indicator tails conditional on $C\cap F$ apply off the local blocks. Charging all of $F$ as included instead would leave a fixed loss at zero bias. The remaining served lists have density $d$ off their local requirements. As in the source, a union bound gives size at most $`\ell=dh+O(D^2)`$ after rounding except with probability $o(D^{-1/4})$. The common table family uses $`\ell+O(\log h)`$ bits and answers all requested letters correctly on success, including singletons via a served horizontal. All field searches have failure at most $`\exp(-h^3)`$ per field. Use defaults at overflow and the full table at finitely many small sizes.

## Storage at zero bias and its derivative

In A the nonfull strip charges cancel the discounts in vertical residuals. The nonfull layer charge is $(1-c)L$ per row on average, and short served verticals add $(a-c)L$ after cancellation. Each full row contributes at most $(1-r)5J$ on average, from three permissions and the larger layer set, besides the prefix. This counts distinct requirements inside each block using the inequalities above. Thus the two normalized costs up to $o(1)$ are

```math
A=(1+a-2c)L+c[K+5(1-r)J],\qquad B=(1+b)L .
```

Both equal one at $r=0$ by continuous extension. Write $`A=(1+a-c/3)L+cE`$, where $`E=K+5(1-r)J-5L/3`$. At zero $E=0$ and

```math
E'(0)=1-\frac1{2\ln2}
+\frac53\left[\frac{(1+c(0))(1/d_0-1)}{2\ln2}-L_0\right]\lt-1/10.
```

Indeed $0.69\lt\ln2\lt0.70$, $d_0\gt11/20$, $L_0\gt0.85$ and $c(0)\lt1/400$. Also $`(a-c/3)'(0)=\delta(1+\theta)/(6x(0)^2(1-b(0))^2)\lt2\delta`$. Hence $`A'(0)\lt3\delta-c(0)/10\lt0`$ and $`B'(0)=\delta((1+b(0))/2-L_0)\lt0`$. Fixing sufficiently small positive $r$ first leaves strict slack for every rounding, layer perturbation and search overhead as $D$ grows. This gives (1).

[Arithmetic checks](prefix_price.py) verify the derivative signs by rational bounds and test the field charges numerically. The rate comparison is conditional on the cited candidate arguments. The entropy modification and density calculation are hand deductions. Independent verification, the exact marginal constant and priority remain open. No unrestricted computation claim follows.
