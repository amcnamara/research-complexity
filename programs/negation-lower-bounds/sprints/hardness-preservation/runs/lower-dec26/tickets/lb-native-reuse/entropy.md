# How much uncertainty is needed about the times of increase?

Here is a necessary condition on the **unrestricted** [native experiment](product.md). It allows arbitrary mixtures, histories, repetitions, placements, slack and control bits. There is no assumption of order between samples or of independence. It uses only the wire part of the intervening comparisons. The test can first be applied to a single isolated matching pair.

Use $`R=\log_2 N`$. For $`0\le x\le 1`$ write $`\phi(x)=x\log_2(1/x)`$ with $`\phi(0)=0`$. For each component of stage $i$, let $`a_{iu}`$ be the positive part of the no minus yes probability on physical wire $u$, before averaging over the index. Let $`z_{iu}`$ denote its average and $`z_u=\sum_i z_{iu}`$. Thus $`a_{iu}`$ is a random variable on the component index, and $`z_{iu}`$ is deterministic. The normalized vector $`(z_{iu}/z_u)_i`$ has Shannon entropy $`H_u`$ in bits, set to zero when $`z_u=0`$. The normalization is over **stages**. This does not measure the amount of information in a choice of projection.

For every fixed $`B\ge1`$ there is a fixed price degree $A$ such that at $`s=\lfloor N^A\rfloor`$, $`\epsilon\le1/N`$, eventually
```math
\begin{aligned}
 BKR
 &\le \sum_{i,u}\mathbb E\big[2a_{iu}+\phi(a_{iu})\big]\\[0pt]
 &\le \sum_{i,u}\big[2z_{iu}+\phi(z_{iu})\big]\\[0pt]
 &=\sum_u\big[2z_u+z_u\log_2(1/z_u)+z_u H_u\big].
\end{aligned} \qquad (14)
```
Use zero for the log term at zero even in the last line, where $`z_u`$ can exceed one. At the actual length $`K=\lfloor N/R\rfloor`$,
```math
z_u\le1+2K\epsilon,\qquad Z=\sum_u z_u\le D_K+2KN\epsilon,\qquad
\sum_u z_u H_u\ge BKR-5N . \qquad (15)
```
Here $`D_K=\mathbb E|Q_K|-\mathbb E|P_1|`$. This bounds reuse at **any** fixed polynomial price large enough for the indicated $B$. For a sequence passing arbitrarily increasing price degrees with $`D_K=o(N)`$, it forces $`Z=o(N)`$ and $`Z\bar H/N\to\infty`$, where $`\bar H=\sum_u z_u H_u/Z`$. In particular $`\bar H\to\infty`$. Below we also relate this to the number of occurrences needed at each scale.

## Weighted masks on a single forward pair

Use an increasing predicate on $m$ essential flags with ordinary size $S$. Assign positive integer prices $`w_j`$ to flags. These are analytic weights only. Write $`W=\sum_j w_j`$ and $`w(x)=\sum_j w_j x_j`$. For an integer $`d\ge0`$ define
```math
M_d=\#\left\{C\subseteq[m]:\sum_{j\in C} w_j\le d\right\}
\le 2^d\prod_j(1+2^{-w_j})
\le 2^d\exp\left(\sum_j2^{-w_j}\right). \qquad (16)
```
The first inequality counts each retained term in the product with coefficient at least one after multiplication. Compare [the unweighted third mask](pool.md#a-positive-cut-charging-only-the-pool).

For every integer $`0\le a\le W`$ a positive test accepts all yes words of weight at least $a$ and rejects all no words of weight at most $`a+d`$. Use one state per set counted in $`M_d`$, forcing its flags to zero. Assume that they are originally all low on yes and all high on no. The overridden answer is correct under those assumptions. Feed two rails per flag into a two-polarity copy of the ordinary circuit. For the negative rail of an unmasked flag $u$ substitute the following.

* If $`w(C)+w_u\le d`$, use the child with $u$ added to $C$, where $`w(C)=\sum_{j\in C} w_j`$.
* Otherwise require weight at least $a$ **outside** $`C\cup\{u\}`$.

On a yes low at $u$ the larger mask still contains only zeros or the threshold sees all the weight. On a no high at $u$ the larger mask contains only ones or the threshold loses strictly more than $d$. These bounds suffice by monotonicity in the rails, using descending order of mask weight. A source gate costs at most two binary gates, and NOT swaps rails. Weighted thresholds use at most $`2W^2`$ binary gates each by repeating the input wires into ordinary prefix tables.

Put $`e=d+1`$. For every $`1\le t\le W+e`$ use $`a=\max(0,t-e)`$. OR the threshold at $t$ with the constructed test guarded by the threshold at $a$. This tests $`w(x)+e`$ against $t$ on yes words and $`w(x)`$ on no words. Counting all gates of any one such test costs at most $`M_d(2S+4(W+2)^3)`$. If the price is available, summing the directed comparisons on the original two laws gives
```math
\sum_j w_j(\Pr[Z_j'=1]-\Pr[Y_j'=1])\ge e-(W+e)\epsilon , \qquad (17)
```
where $`Y',Z'`$ are the yes and no flag laws. This is a weighted expected gain bound. Its price depends on the number of affordable **sets**, without a multiplicative cost for all the orders of visiting a set.

## Choosing the weights

Let $`b_j=(\Pr[Z_j'=1]-\Pr[Y_j'=1])_+`$. If $`\sum_j b_j\ge BR`$, then $`\sum_j(2b_j+\phi(b_j))\ge BR`$ already. Otherwise take
```math
w_j=1+\left\lceil \log_2\frac1{\max(b_j,1/N)}\right\rceil,\qquad
d=\lceil(B+4)R\rceil .
```
We have $`W\le N(R+2)`$, $`\sum 2^{-w_j}\le(BR+1)/2`$, and $`w_j b_j\le 2b_j+\phi(b_j)`$. Thus (16) and the ordinary polynomial matching bound give one polynomial price independent of the host, laws, placement and $K$. At $`\epsilon\le1/N`$, the right hand side of (17) is at least $`BR`$ for large $N$. Use one native occurrence per flag and substitute these comparisons componentwise. All other occurrences have nonnegative cost $`2a+\phi(a)`$. Thus (14) follows by averaging, concavity, and expansion of the entropy. In particular circuits are allowed to know their **own** component laws when choosing weights. The experiment is unchanged.

On a given physical wire the mixed forward difference is at least $`z_{iu}-\epsilon`$ by the componentwise wire hypothesis. Intervening links each lose at most $`\epsilon`$. Telescope to obtain the two upper bounds in (15). Finally $`x\log_2(1/x)\le1`$ at all $`x\ge0`$ with our zero convention. For $`K=\lfloor N/R\rfloor`$, $`2z_u+z_u\log_2(1/z_u)\le5`$ eventually. This proves (15).

## A bound with actual occurrence counts

Let $`f_u`$ be the sum over stages of the probabilities that $u$ is a variable occurrence at that stage. Set $`F=\sum_u f_u`$. This counts repeated flags and any variable controls. Conditional on the event of being a variable occurrence, average over stages and indices. Concavity in the **first** line of (14) gives
```math
BKR\le 2Z+\sum_{u:f_u\gt0} z_u\log_2(f_u/z_u)
\le Z\big(2+\log_2(F/Z)\big). \qquad (18)
```
Terms with zero mass are zero. A pin contributes nothing, even when high. The last inequality is Jensen with weights $`z_u/Z`$.

For $`K=\lfloor N/R\rfloor`$, put $`g=(D_K+2KN\epsilon)/N`$. Then
```math
\frac FN\ge g\,2^{BK R/(gN)-2}\qquad (B\ge 8) . \qquad (19)
```
Indeed $`0\lt Z/N\le g\le1+2/R`$, and $`x2^{c/x-2}`$ decreases for $`0\lt x\lt c\ln 2`$, here taking $`c=BKR/N`$ for large $N$. A small proposed mean increment $`D_K/K`$ consequently requires **exponential reuse in the reciprocal of the normalized gain**, even after averaging over random placements. For example $`D_K/K\le C`$ for a fixed $`C\ge0`$ would require $`F/N\ge (K(C+2)/N)\,2^{BR/(C+2)-2}`$ eventually. Since $`F\le NK`$, a sufficiently large fixed $B$ excludes this case. For gain $`O(\sqrt R)`$ the required mean number of uses is $`2^{\Omega_B(\sqrt R)}`$.

A relatively small number of heavily used positions cannot absorb this demand. The same first bound in (18) and $`z_u\le2`$ give
```math
BKR\le5N+2\sum_u\log_2(1+f_u) . \qquad (20)
```
Thus a family of incidence patterns with bounded geometric mean of one plus the number of uses is excluded at a sufficiently large fixed polynomial price. The comparison is with the [disjoint demand](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/switch.md#many-slots-in-the-same-graph) of $`K(m+1)`$ coordinates for $m$ flags and one control per slot. Shared data require sufficiently many occurrences spread among the actual $N$ positions. Large $F$ or large temporal entropy is only necessary. Equations (14)–(20) by themselves permit both $`H_u=\Theta(\log N)`$ on many positions and $`D_K/K=o(\log N)`$.
