# Longer simultaneous requests by stopping likelihood ratios

Use the model of [the universal bound](bound.md) with $`s=\log_2 n`$, $`m=\lceil s^3\rceil`$, $`a=\log_2 m`$, $`k=\lceil m/a\rceil`$. Suppose $A$ has **exact** uniform projections through order $k$ and $`U\subseteq A`$ has relative mass at least $`2^{-cm-1}`$ for a fixed $`0\le c\lt1`$. Fix

```math
0\lt\theta\lt1,\qquad t=\lfloor\theta s\rfloor.
```

**Claim.** One can put aside a set of at most $`n^{\theta+o(1)}`$ positions depending only on $U$ and the parameters. For every column set $B$ of ambient density $`2^{-D}`$ with $`D\le m`$, on at least a fraction

```math
1-D/m-o(1)
```

of the rows of $U$, **every** request of at most $t$ remaining positions realizes every bit pattern as the column varies over $B$. The row fraction is measured separately for each $B$. Fixing $`\lfloor D\rfloor`$ cells at one remaining position to zero shows the leading loss is sharp.

For fixed $`0\lt c\lt1`$ the power of $n$ here is sharp even for a restriction of the full product. More precisely, for any fixed $`\theta\gt0`$ the worst minimum number of omitted coordinates needed for the weaker guarantee of at least half the rows succeeding for every $`D\le m/4`$ is

```math
n^{\min(\theta,1)+o(1)} .
```

Above $`\theta=1`$ a constant fraction can be necessary. At equality the statement is only about the exponent. The threshold for **decoded support** thus differs from the threshold for [near-uniform address probabilities](restriction.md). This distinction matters when choosing the order of the next request in a width simulation.

## Recover two different bounds on address patterns

Put

```math
\xi=(1-c)/2,\quad j_0=\left\lfloor\frac{\theta s}{2(1+2c)a}\right\rfloor,
\qquad j=\left\lfloor\frac{(\theta+a^{-1/2})s}{\xi a}\right\rfloor .
```

Use the upper estimate of [the restriction theorem](restriction.md) through $`j_0`$. This puts aside at most $`n^{\theta/2+o(1)}`$ coordinates and gives the bound $`(1+1/m)m^{-h}`$ on any remaining pattern at $`1\le h\le j_0`$.

For $`j_0\lt h\le j`$, call a coordinate set bad if it has any pattern of probability above $`m^{-\xi h}`$ under $U$. Take a maximal disjoint collection of bad sets of this size, one offending pattern on each. Write $M$ for the collection size, $X$ for the number of patterns attained and $`R=\lfloor k/h\rfloor`$. For the falling factorial $`(X)_R`$, the inequality $`X\le R+((X)_R)^{1/R}`$ holds on nonnegative integers. The $R$-th factorial moment under $A$ is exactly $`(M)_R m^{-hR}`$. Thus if $`M\gt0`$,

```math
M m^{-\xi h}\lt\mathbb E_U X
\le R+\big(2^{cm+1}(M)_R m^{-hR}\big)^{1/R}
\le R+M m^{-h}2^{(cm+1)/R}.
```

Since $`(cm+1)/R\le(c+o(1))ha`$ uniformly, the last summand is at most half the left side eventually. Thus $`M\le 2R m^{\xi h}`$. Put aside the unions of all these collections. Maximality leaves no bad set of those sizes. The total cost is at most $`n^{\theta+o(1)}`$, since $`m^{\xi j}\le 2^{(\theta+a^{-1/2})s}`$ and factors polynomial in $m$ contribute $`n^{o(1)}`$. The bound here needs only the upper factor on the original projections, up to changing the absolute constant in the factorial moment estimate. Exactness is used separately at the smaller orders.

## Reduce to a weighted family of missing patterns

For each failing row select a request and a missing assignment on its selected table cells. Use the mass of that row under the **unconditional** uniform law on $U$. Align all missing patterns to ones. At a single cell, fixing all other bits, this can only shrink the union of the cylinders. If an active cylinder ignores the cell, both values work. Otherwise the active prescriptions now agree. Thus the probability of avoiding all aligned patterns is at least $`2^{-D}`$.

Combine identical cell sets. This gives nonnegative weights $`\mu(S)`$ on sets of size at most $t$, with total mass $`\rho\le1`$ equal to the failing fraction. For every nonempty set of cells $P$ of size at most $j$,

```math
\sum_{S\supseteq P}\mu(S)\le b_{|P|},\qquad
b_h=\begin{cases}
C m^{-h} & h\le j_0,\\[0pt]
m^{-\xi h} & j_0\lt h\le j,
\end{cases}\qquad C=1+1/m.
```

Compatible choices force those addresses and incompatible ones have zero weight. It remains to show $`\rho\le D/m+o(1)`$. Only these truncated bounds are needed from now on.

## Sequential exposure under the avoiding law

In any fixed cell order draw $Y$ uniformly from the strings avoiding all aligned patterns. Let $`q_i`$ be the conditional chance of a one given the bits before cell $i$. Put $`d(q)=1-H_2(q)`$ for the binary entropy deficit. By the chain rule,

```math
\mathbb E\sum_i d(q_i)\le D.
```

Take $`\delta=1/a`$, $`p=1/2-1/a`$ and $`L=\lceil a^4\rceil`$. For each supported $S$ form a separate nonnegative martingale with initial value one and current value $`W_S`$. At each cell in $S$, unless already stopped, do the following **before** reading the bit.

* Stop forever if $`q_i\lt\delta`$, or if this is the $L$-th cell in $S$ with $`q_i\lt p`$.
* Otherwise multiply the weight by $`Y_i/q_i`$ on reading it.

Skip other cells and leave stopped weights frozen. The conditional expectation of each multiplier is one. Any weight never stopped ends at zero by avoidance. All weights throughout are at most $`p^{-t}\delta^{-L}`$ since fewer than $L$ factors have probability below $p$.

At cell $i$ write

```math
a_i=\sum_{S\ni i}\mu(S),\qquad
M_i=\sum_{S\ni i}\mu(S)W_S(i-1),
```

where the latter uses the weights just before that bit, including frozen ones. We have $`a_i\le C/m`$, $`\sum_i a_i\le t`$ and $`\mathbb E M_i=a_i`$.

Every positive final weight either met a cell with $`q_i\lt\delta`$ or met at least $L$ cells with $`q_i\lt p`$. Multiply this indicator bound by its final weight. Each test at $i$ depends only on earlier bits, so the expectation with the final weight equals the expectation with the weight just before $i$. Summing gives

```math
\rho\le
\mathbb E\sum_{i:q_i\lt\delta} M_i+
\frac1L\mathbb E\sum_{i:q_i\lt p} M_i. \qquad (1)
```

## Variance before the tested cell

For two sets $S,T$ containing $i$, let $r$ be the number of their common cells **before** $i$. Their weight product in expectation up to this point is at most $`\delta^{-r}`$. Indeed when both weights update the conditional factor is $`1/q`$, at most $`1/\delta`$. When one or neither updates it is one. We also have the bound $`p^{-t}\delta^{-L}`$ by bounding one weight pointwise and averaging the other.

For fixed $S$ containing $i$, sum the excess over one against the weights $`\mu(T)`$ for $T$ containing $i$. For $`r\lt j-1`$, expand $`\delta^{-r}-1`$ over nonempty subsets of those common cells. Each subset of size $h$ together with $i$ costs at most $`b_{h+1}`$. For $`r\ge j-1`$, charge by an arbitrary choice of $`j-1`$ other common cells and use the second bound. It follows that

```math
\mathrm{Var} M_i
\le a_i\left[
\sum_{h=1}^{j-2}\binom th\delta^{-h} b_{h+1}
+\binom{t}{j-1} b_j p^{-t}\delta^{-L}
\right]. \qquad (2)
```

For $`h\lt j_0`$ the sum is at most $`(C/m)((1+1/(\delta m))^t-1)=O(ta/m^2)`$. The extra factor $`1/m`$ from the tested cell is essential. For $`h\ge j_0`$ the summands are bounded by $`(O(a^2)m^{-\xi})^h`$ since $`et/h=O(a)`$. This part totals $`2^{-\Omega(s)}`$. The final term in brackets has logarithm at most

```math
-(\theta+a^{-1/2})s+O(a)
+O(s\log a/a)+\theta s+O(s/a)+O(a^4\log a)
\le -s/(2\sqrt a).
```

Here use $`\binom{t}{j-1}\le(et/(j-1))^{j-1}`$ and binary logarithms. Therefore

```math
V=\sum_i\mathrm{Var} M_i
=O(t^2 a/m^2)+O(t2^{-s/(2\sqrt a)}).
```

For $`z=\delta,p`$ the expected number of cells with $`q_i\lt z`$ is at most $`D/d(z)`$. Cauchy–Schwarz on cell and history together bounds their expected total $M_i$ by

```math
\frac{CD}{m\,d(z)}+\sqrt{V D/d(z)} .
```

Since $`d(\delta)=1-o(1)`$, $`d(p)=\Omega(a^{-2})`$ and $`t=O(m^{1/3})`$, both square roots are $`o(1)`$. The second main term in (1) is $`O(a^2/L)=o(1)`$. This proves the claim. Neither the cell count nor the number of requests incurs a union bound.

## Matching obstruction even for the full product

Fix $`c\gt0`$ and $`\theta\gt0`$. Take $`t=\lfloor\theta s\rfloor`$. For any fixed $`0\lt\beta\lt\min(\theta,1)`$ take $`H=\lfloor n^\beta\rfloor`$. When $`\theta\gt1`$ we may also take $`\beta=1`$ and $`H=n`$. Choose $`\lambda\gt\theta`$ so close that $`\theta/\lambda\gt1/2`$ and $`\lambda(1-H_2(\theta/\lambda))\gt\beta`$. Use $`r=\lceil\lambda s\rceil`$ and $`N=\lfloor H/r\rfloor`$ disjoint blocks of $r$ positions. In the full product let $U$ consist of the rows addressing zero throughout at least one block. Its mass is at least $`m^{-r}=2^{-o(m)}`$, so it is eligible.

Let $B$ require fewer than $t$ ones among the zero-address cells in **each** block. The fair binomial tail and a union bound give failure probability at most $`N2^{-r(1-H_2(t/r))}=o(1)`$. Thus $`D=o(1)`$. Conditional on $U$, a uniformly chosen all-zero address block of the row is uniform over the blocks by permutation symmetry. If it retains at least $t$ positions, the all-one pattern on any such $t$ positions is impossible. Hence a successful fraction of at least one half requires reducing at least half the blocks below $t$ positions, costing at least $`N(r-t+1)/2=\Omega(H)`$ omissions. This uses a fixed $B$ independent of the deletion. Letting $`\beta`$ approach the target exponent proves the lower bound. The upper bound at and above one is trivial.

The comparison is for the local range condition. The unrestricted full graph is hard. The example also explains why simply testing how concentrated the address projections are can miss an obstruction at longer request lengths. To use the upper estimate in a graph one still needs compatible choices across changes of row side and control of requests involving the discarded positions.
