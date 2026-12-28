# A cube-root bound from charging all the rows on a line

**Candidate converse.** Fix $`0\lt\epsilon\le 1`$ before taking growing primes $D$. Use the [interval model](https://github.com/amcnamara/research-complexity/blob/996e9f6e0971cb908f2a68a73c1722906e9fbefe/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interval-saving/proof.md) with a public address for the third read. For $`h=D^3`$, a supplier sends $h$ bits about a word over $`[h]`$ on $`\mathbb F_D^3`$ before demand. The observer has an arbitrary binary table on letters and a request. It has full access for singletons and horizontal lines of slopes $1,2,3$ in any layer. On a vertical it has two adaptive contiguous reads of length at most $`u=o(h)`$ and optionally a third of length at most $`\lfloor\epsilon h\rfloor`$. Its start and length use only the vertical and public coins. **Whether to use it** can also depend on the table and earlier replies. The reader has only the request, its addressed letters, public coins and a fixed $q$-bit report including control. Computation and descriptions are free.

Every fixed input must succeed with probability at least $2/3$ over independent coins, allowing $`b=o(D)`$ wrong answers jointly per line and none per singleton. Third-read probability $`\theta_D`$ under independent uniform word, table, vertical and the coins satisfies $`\limsup\theta_D\le1/1000`$. With $`L_0=3000/3499`$ and $`d_0=2^{-L_0}`$ we obtain, for an absolute $C$,

```math
\liminf q/h\ \ge\ 2^{-L_0(1+C\epsilon^{1/3})}.
\qquad (1)
```

The argument also works with adaptive addresses as in the cited model. It replaces the fourth root in the [previous converse](https://github.com/amcnamara/research-complexity/blob/996e9f6e0971cb908f2a68a73c1722906e9fbefe/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interval-saving/proof.md#charge-the-exposed-bits-once). Two mechanisms constrain a cheap vertical. Its window can substantially change predictions in two directions at once, which limits the possible crossings. Otherwise the window must make membership in a horizontal list extremely unlikely on many tests. That effect is felt by **every unmarked row of the horizontal**, even at crossings with verticals using other addresses.

## Reductions and observations

Consider a subsequence with $`q\le Rh`$ for fixed $`0\lt R\lt d_0`$. Let $X$ be independent uniform letters, $Y$ the supplier message. Use the [trace and list extraction](https://github.com/amcnamara/research-complexity/blob/996e9f6e0971cb908f2a68a73c1722906e9fbefe/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interval-saving/proof.md#trace-and-short-observations), including the one-direction lower bound $`R\ge2^{-3/2}`$. We give the inputs and outputs of that reduction explicitly.

* Group tables by report, read kind and ordered window indices on each vertical, replaying decisions to test membership from the indicated windows. A public third address gives a fixed covering window before any such tests. It need not be read in a short trial. On horizontals, group by report and replay from all of $Y$.
* Sample a class with a uniform table, discard small classes and take $`K=\lfloor\sqrt{D/(b+1)}\rfloor`$ draws in a retained class as in the cited reduction. Keep the common columns padded to a list of size $`n=\lceil Rh+8h/K\rceil`$, discarding overflows. With $`(2K)^{2K}`$ trials per line, prefer a short trial with at most $`Kb=o(D)`$ missed rows, then a long one meeting that test. Record the chosen trial, windows, activity and marked misses at total cost $o(h)$. Every counted list contains the actual letter. Inactive lines get dummy lists of the same size.
* At a row $r$, $j$ counts active unmarked horizontals and $a$ is $1$ for a counted short vertical, $2/3$ for a counted long one and zero otherwise. The success and frequency estimates in the reduction give

```math
\mathbb E j\ge2-o(1),\quad \mathbb E a\ge2/3-\theta_D/3-o(1),
\quad w_r=(j+2a-1)/2,\quad \mathbb E w_r\ge7/6-\theta_D/3-o(1).
\qquad (2)
```

Here averages include the uniform row and all randomness. In particular $`\theta_D`$ uses the original decisions. Trial selection need not preserve that distribution. Write $`d=n/h\in[1/4,3/5]`$ eventually, $`L=\log_2(1/d)`$. We have $`-1\le w_r L\le4`$.

Use the same $`M\le 2/\epsilon`$ double cells for third reads, each of length at most $`2\epsilon h`$ bits. They consist of a cell of length $`\lfloor\epsilon h\rfloor`$ and its successor with clipping at the end. Use the first cell touched for the label and a fixed default for an empty read. Put $`B_g`$ for the contents of window $g$. Every selected long vertical at base $v$ has one label $`g(v)`$ for **all heights**.

Use the [short sampling rule](https://github.com/amcnamara/research-complexity/blob/7fdcc85d38c78b96205fdda09ef84de84aaecdd6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/proof.md#two-frequency-cutoffs) with only the first two reads of each selected vertical. Initial exposures and the independent stopped sample cost $o(h)$ bits in expectation. Assign each active vertical a slope $k$ whose strip's frequent short windows miss its two remaining short reads, except on $`o(D^2)`$ bases by the [overlap count](https://github.com/amcnamara/research-complexity/blob/7fdcc85d38c78b96205fdda09ef84de84aaecdd6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/proof.md#short-verticals). This assignment applies to long verticals too by ignoring the last window. A strip means the offset $`y-ix`$ of slope $i$ at all heights.

Let $A$ denote all observations, including the coins $Q$, trace, short sample and a sequence of additional whole windows selected below. For fixed $A$, base, height and test letter $l$, denote list membership indicators by $`H_i`$ and $V$. Bars mean conditional expectation given $A$. For any slope set $I$ of size $`j=2,3`$ put $`P=V\prod_{i\in I}H_i`$. At a long base condition further on $`B_{g(v)}`$, writing $`c_i,t,p`$ for the resulting means of $`H_i,V,P`$ respectively. Then

```math
p\le t^{(j-1)/j}\left(\prod_{i\in I}c_i\right)^{1/j},
\qquad
\mathbb E[VH_k\mid A,B_{g(v)}]\le t c_k
\qquad (3)
```

up to nonnegative additive errors with mean $o(1)$. The second estimate uses an assigned slope. At a short base the same estimates hold with just $A$. These are the [projection and conditional product estimates](https://github.com/amcnamara/research-complexity/blob/7fdcc85d38c78b96205fdda09ef84de84aaecdd6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/proof.md#three-unrestricted-horizontals), with the assigned pair from equation (10) there. Once the long window is known, the short windows determine $V$. No distributional assumption on the remaining message enters those estimates.

Here and below let $`\xi_r`$ include the errors in (3) averaged over a uniform test letter and the extra window conditional on $A$, summed over the finitely many applicable choices. Include one for any unassigned active vertical or marked active vertical row. Thus $`\mathbb E\xi_r=o(1)`$. To justify this with additional observations selected **after** the short sampling, first apply the estimates separately with every fixed subset of the $M$ windows exposed, and also with each possible extra label. The short sampler uses only the trace and fresh coins to choose windows. For a deterministic rule querying further labels from the current observations, a terminal branch is determined by the original observations and the queried contents. The conditional law there agrees with that for the corresponding fixed subset at the same observations. The sum of the nonnegative bounds over all subsets and labels still vanishes at fixed $`\epsilon`$. This argument permits arbitrary overlaps and correlations.

## Stop when no window predicts much on average

For each horizontal line $H$ (also denoting its indicator at the test letter) define

```math
f_g(H)=\mathbb E[H\mid A,B_g],\qquad
e_g(H)=\mathbb E_{l,B_g\mid A}\left(f_g(H)-\bar H\right)^2 ,
\qquad (4)
```

using a uniform independent test letter. Use the same definitions with any current observations in place of $A$. Fix $`0\lt\lambda\le1`$. While some label has average $`e_g(H)`$ over all $`3D^2`$ lines exceeding $`\lambda`$, reveal the least such label's contents. This terminates after at most $M$ steps. The average of the squared predictions over lines and test letters is at most one and its expected increase conditional on the current observations equals the chosen average in (4). Telescoping with idle steps after termination bounds the expected number of revelations by $`1/\lambda`$. At every terminal observation, for each slope and label,

```math
\mathbb E_{\text{offset},z}\ e_g(H_i)\le 3\lambda .
\qquad (5)
```

Write $`A=(Q,W)`$ with all independent seeds including those of the short sampler in $Q$. Given these seeds and the trace, the queried addresses, lengths and stop decisions are determined successively from the previous contents. Hence the transcript is prefix free given the seeds, using fixed-length padding for the trace. We have

```math
H(W\mid Q)\le (2\epsilon/\lambda)h+o(h),
\qquad H(Y,W\mid Q)\le h+o(h).
\qquad (6)
```

The second bound uses reconstruction from the trace, seeds and $Y$. No observation here changes the protocol.

## Information at one observation

Fix $A$. Write $U$ for the uniform letter law, $`\alpha_r`$ for the law of the actual letter at row $r$ and $`D_r=D_{\mathrm{KL}}(\alpha_r\Vert U)`$ in bits. All mutual informations with subscript $A$ use this conditional experiment. Put

```math
C_r=I_A(X_r;Y)+3D_r,\qquad
T_A=\sum_r H_A(X_r)-H_A(X),\qquad
K_A=T_A+\sum_r D_r .
\qquad (7)
```

Thus $`K_A=h\log_2 h-H_A(X)`$. By original independence given $Q$ and conditional subadditivity,

```math
\mathbb E K_A\le H(W\mid Q),\qquad
\mathbb E\sum_r C_r
=\sum_r\left[I(X_r;Y,W\mid Q)+2I(X_r;W\mid Q)\right]
\le H(Y,W\mid Q)+2H(W\mid Q).
\qquad (8)
```

For a counted intersection with conditional probability $`\bar P(l)`$ given $A$ at each test letter, the actual letter forces that event. Conditioning $Y$ on $`X_r=l`$ therefore costs at least $`-\log_2\bar P(l)`$ in divergence for every supported letter. Averaging over $`\alpha_r`$ and applying log-sum gives

```math
C_r\ge -3\log_2 Z,\qquad Z=\mathbb E_{l\sim U}\bar P(l)^{1/3}.
\qquad (9)
```

Use a single counted list when $`w_r\le1`$ and a line counts, giving $`C_r\ge L`$ by Jensen. If no line counts $`w_r\le0`$. For $`w_r\gt1`$ use the vertical and assigned horizontal on a short vertical with $j=3$ and otherwise all counted lists. Write $`S_r=(C_r-w_r L)_+`$ and $`F_r=w_r L-C_r+S_r/2`$. We keep half the surplus to pay for exceptional lines later. Always $`F_r\le4`$. On a long base with label $g$ define

```math
E_r=\sum_{i\lt i'}\sqrt{e_g(H_i)e_g(H_{i'})}.
\qquad (10)
```

Use $`E_r=0`$ on other bases. We have for an absolute constant $`C_*`$

```math
F_r\le (w_r L-C_r)_+\le C_*(E_r+\xi_r).
\qquad (11)
```

Indeed, in (3) average back over the window and use Hölder. The product estimate [equation (6)](https://github.com/amcnamara/research-complexity/blob/996e9f6e0971cb908f2a68a73c1722906e9fbefe/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interval-saving/proof.md#products-at-the-chosen-address) and Cauchy–Schwarz over the test letter bound the mean absolute error in replacing $`\mathbb E[\prod c_i\mid A]`$ at each letter by $`\prod\bar H_i`$ by $`E_r`$. Consequently

```math
\bar P^j\le \bar V^{j-1}\prod_{i\in I}\bar H_i+\text{error},
\qquad
\mathbb E_l\,\text{error}\le E_r+j\xi_r
\qquad (12)
```

for the all-list rule, since taking the power costs at most $j$ times the additive error in (3). Use (3) directly for short rows including the separate assigned pair. An unassigned or marked vertical already has $`\xi_r\ge1`$.

To recall the [padded arithmetic mean](https://github.com/amcnamara/research-complexity/blob/996e9f6e0971cb908f2a68a73c1722906e9fbefe/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interval-saving/proof.md#keep-the-product-error-before-taking-roots), put $`m=2j-1`$, $`N=3j`$ and let $`p_i`$ be the $m$ factors in (12), with repeats. Take $`m=2,N=3`$ for the short assigned pair. With $`B=(\sum_i p_i/d+N-m)/N`$, the product is at most $`d^m B^N`$ and the $N$-th root of this comparison is at least $1/12$. The positive excess of $`\bar P^{1/3}`$ over $`d^{m/N}B`$ is therefore at most $`12^8`$ times the error. Since $`\mathbb E_l B=1`$, (9) gives (11), in fact with $`3m/N`$ in place of $`w_r`$ in the middle deficit for these rules. For two horizontals and a counted long vertical this stronger weight is $3/2$ while $`w_r=7/6`$.

## A necessary alternative on cheap long rows

For a line and label say the line is **low** for $g$ if it is active and

```math
\Pr_{l\sim U,B_g\mid A}\{f_g(H)\le 2^{-100000}\}\ge1/10 .
\qquad (13)
```

There is an absolute $`0\lt\eta\lt1`$ such that at an active long vertical, if $`C_r\le w_r L+\eta`$ and $`\xi_r\le\eta`$, then either

* two different incident lines have $`e_g(H_i)\ge\eta`$ each, or
* the assigned line is low for $g$.

Here the numerical threshold in (13) is chosen only to simplify the information accounting. The proof needs no lower estimate for $`\eta`$.

Suppose this fails along $`\eta\downarrow0`$. Pass to a subsequence with $d$ convergent in $`[1/4,3/5]`$, with fixed slope choices and all but at most one direction $s$ having $`e_g(H_i)\to0`$. Thus $`E_r\to0`$. There is an assigned slope $k$ and the vertical counts. The single-list bound excludes $`j\le1`$ and the strengthened weight after (12) excludes $j=2$ by a uniform gap. Hence $j=3$, $`w_r=5/3`$.

By (9) and the padded comparison, $`Z-d^{5/9}\to0`$. The positive excess over the padded comparison vanishes in mean, so the absolute difference does as well. It follows that the nonnegative arithmetic–geometric mean gap $`d^5 B^9-\bar V^2\prod_i\bar H_i`$ tends to zero in mean over test letters. Indeed, take ninth powers of the root comparison, using boundedness, and use (12). With four extra ones in the comparison, equality requires all five factors equal to $d$. By compactness of the bounded factors and $d$, each of $`\bar V,\bar H_i`$ thus tends to $d$ in mean absolute difference. The same root comparison then gives $`\mathbb E_{l,B_g}p=d^{5/3}+o(1)`$.

For $`i\ne s`$ it follows from (4) that $`c_i=d+o(1)`$ in mean absolute difference. Put $`c=c_s`$. Replacing these other two factors in (3) by $d$ costs $o(1)$ in mean by uniform continuity. Therefore up to vanishing mean positive errors,

```math
p\le d^{2/3}(t^2 c)^{1/3}\le d^{2/3}(2t+c)/3,\qquad
p\le t c_k .
\qquad (14)
```

Both $t$ and $c$ have mean $d$ over the letter and window. Hence the first chain is tight in mean. The equality case of the arithmetic–geometric mean on $`[0,1]^2`$ gives $`\mathbb E|t-c|\to0`$ by the same compactness argument. We get

```math
\mathbb E\left[c(d^{2/3}-c_k)_+\right]\longrightarrow0 .
\qquad (15)
```

If $`k\ne s`$ this is impossible since $`c_k`$ approaches $d$ and $`d^{2/3}-d`$ is bounded away from zero. Otherwise $`c=c_k`$. The probability of $`2^{-100000}\lt c\le (49/50)d^{2/3}`$ tends to zero by (15). The probability above that interval is at most $`(50/49)d^{1/3}\lt 9/10`$ with uniform slack. This proves (13), a contradiction. In particular it matters here that the designated missing horizontal and the vertical have to hit **together**.

## Charge low lines across all their crossings

Work still at fixed $A$. For every unmarked row of a low line set

```math
J_{r,g}=D_r+I_A(X_r;B_g).
```

This is the divergence of the actual joint law of letter and window from the product of $U$ and the conditional window law. If $`J_{r,g}\lt 1/1000`$, the event in (13) has actual probability at least $1/20$ by Pinsker's inequality. Given the actual letter and window the message must realize the hit. The chain rule, since $`B_g`$ is a function of $Y$, gives

```math
C_r\ge I_A(X_r;Y\mid B_g)\ge
\mathbb E_{\mathrm{actual}}[-\log_2 f_g(H)(X_r)]\ge5000 .
\qquad (16)
```

In (16) the function is evaluated at the actual window as well as the actual letter. This uses only membership in that horizontal list, regardless of the status or address of the vertical crossing it.

Call a horizontal line expensive if the average of $`S_r`$ on its $D$ rows is at least $1000$. A low line that is not expensive has

```math
\sum_{r\text{ on line}} J_{r,g}\ge c_*D,\qquad c_*=1/2000 ,
\qquad (17)
```

eventually. Otherwise more than half its rows have $`J_{r,g}\lt1/1000`$ and only $o(D)$ rows are marked. Each remaining such row has $`S_r\ge4996`$.

The $`K_A`$ term in (7) must be paid only once per slope. For one slope set aside all expensive lines. While some label has more than $`4\epsilon D^2/c_*`$ remaining low lines, remove all of those lines and assign them to this label. Suppose $n'$ lines are removed in $b'$ steps. The lines of one slope are disjoint. Let $G$ contain the $b'$ labels used. By (17) and monotonicity of mutual information on adding variables,

```math
\begin{aligned}
c_* D n'
&\le\sum_r \left[D_r+I_A(X_r;(B_g)_{g\in G})\right]\\[0pt]
&\le K_A+ H_A((B_g)_{g\in G})\le K_A+2\epsilon h b'.
\end{aligned}
\qquad (18)
```

The second line follows by conditional subadditivity, since $`\sum_r I_A(X_r;Z)\le T_A+I_A(X;Z)`$. All choices here depend only on $A$ and conditional laws. By the removal threshold $`2\epsilon h b'\le c_* D n'/2`$, so $`n'/D^2\le 2K_A/(c_*h)`$.

Apply this separately to each slope. Call a row exceptional if any of its lines was expensive or removed, or if $`\xi_r\gt\eta`$. The fraction $`b_A`$ of such rows satisfies

```math
b_A\le \frac{3}{1000h}\sum_r S_r+
 \frac{6K_A}{c_*h}+\frac{1}{\eta h}\sum_r \xi_r .
\qquad (19)
```

At every slope and label, the remaining low lines have fraction at most $`4\epsilon/c_*`$ of all $`D^2`$ lines of that slope. Using $`K_A`$ separately for each window in (18) would lose this conclusion at the required cost.

## Count verticals before averaging over heights

For an active long base with label $g$ call a row cheap if it is nonexceptional and $`C_r\le w_r L+\eta`$. Put $`\gamma=\eta/32`$. On bases with fewer than $`\gamma D`$ cheap rows, the average of $`F_r`$ is bounded above by eight times the exceptional fraction on the vertical. Indeed if the exceptional fraction is at least $1/2$ use $`F_r\le4`$. Otherwise at least fraction $`1/2-\gamma`$ of all rows have $`F_r\le-\eta/2`$, offsetting $`4\gamma`$ for the cheap rows.

Every remaining active long base has at least $`\gamma D`$ cheap rows. By the necessary alternative, such bases are covered by the following two cases.

**Two directions change substantially.** For some pair of directions both energies exceed or equal $`\eta`$ at the same heights on at least fraction $`\gamma/6`$ of the vertical. For each direction the mean energy over heights at its offset is at least $`\gamma\eta/6`$. At fixed $g$ the fraction of such offsets in each direction is at most $`18\lambda/(\gamma\eta)`$ by (5). At a uniform base, any two offsets of different directions are independent uniform by the linear bijection. Ignoring the label restriction after fixing the offset sets, the fraction of bases in this case is bounded by

```math
3M\left(18\lambda/(\gamma\eta)\right)^2 .
\qquad (20)
```

Use the trivial upper bound four for $`F_r`$ on these bases.

**One direction is often low.** Otherwise on at least fraction $`\gamma/2`$ of the vertical the assigned line is low and was neither expensive nor removed. The assigned slope $k$ is fixed on the vertical. At slope $k$ and label $g$ the set $`U_{k,g}`$ of offsets with that many remaining low heights has fraction at most $`8\epsilon/(c_*\gamma)`$ by (19) and the line count following it.

Use (11) on the whole vertical in this case. In each pair in (10) choose a direction $`i\ne k`$ and bound the summand by $`\sqrt{e_g(H_i)}`$. Let $`m_g`$ be the fraction of all bases active long with label $g$. Writing $`u_k`$ for the offset of slope $k$, Cauchy–Schwarz gives

```math
\begin{aligned}
&\mathbb E_{v,z}\ \mathbf1_{\{v\text{ long with label }g\}}
     \mathbf1_{\{u_k\in U_{k,g}\}}\sqrt{e_g(H_i)}\\[0pt]
&\qquad\le
\sqrt{m_g}\left(\mathbb E_{v,z}\ \mathbf1_{\{u_k\in U_{k,g}\}} e_g(H_i)\right)^{1/2}
\le\sqrt{m_g}\sqrt{\frac{24\epsilon\lambda}{c_*\gamma}} .
\end{aligned}
\qquad (21)
```

The last step uses independence of the two offsets on the **full** base and (5). The offset restriction is independent of height. Summing over labels uses $`\sum_g\sqrt{m_g}\le\sqrt M`$, giving $`O(\sqrt\lambda)`$ even after summing over the three choices of $k$ and the three pairs. This counts correlations with weak changes at any height. Restricting (21) to the low heights alone would leave the other heights uncontrolled.

## Combine the charges

Use (11) on the bases without a selected long vertical. On long bases use the preceding cases. With constants independent of the parameters and $`M\le2/\epsilon`$ we obtain

```math
\frac1h\sum_r F_r\le 8 b_A+
O\left(\frac{\lambda^2}{\epsilon}+\sqrt{\lambda}+\frac1h\sum_r\xi_r\right).
\qquad (22)
```

Substitute (19). Its surplus coefficient after multiplying by eight is $`24/1000\lt1/2`$, covered by the $`S_r/2`$ in $`F_r`$. Average, use (6) and (8), and then (2). This yields

```math
(7/6-\theta_D/3)L
\le 1+O\left(\frac{\epsilon}{\lambda}
             +\frac{\lambda^2}{\epsilon}+\sqrt{\lambda}\right)+o(1).
\qquad (23)
```

Take $`\lambda=\epsilon^{2/3}`$. For fixed $`\epsilon`$ send $D$ to infinity, using $`7/6-1/3000=1/L_0`$. This proves (1) by excluding any subsequence below the asserted bound. The proof charges actual letter information for nearly impossible horizontal events. It does not limit two simultaneous substantial changes to a linear total, nor does it bound the weak changes in (21) at that scale.
