# When a second row is asymptotically free

**Candidate theorem for `reuse`.** Let $G$ be a public simple graph on $h$ rows with maximum degree at most $\Delta$. The supplier sees $`x\in[h]^h`$ and sends $h$ bits before the addresses are known. The observer knows only that message, an arbitrary independent binary table $`V\in\{0,1\}^h`$ and an ordered pair $`(u,v)`$ consisting of equal rows or either orientation of an edge. The reader knows those addresses and $`(x_u,x_v)`$, receives only the observer's report, then selects the first or second table bit. Codes are deterministic, exact on all legal inputs, fixed length, with public descriptions and free local work. Let $Q(G)$ minimize the report length over all supplier partitions and all common decoders.

For any sequence with uniformly bounded degree,

```math
Q(G_h)=h/2+o(h)
\quad\Longleftrightarrow\quad
\text{deleting }o(h)\text{ edges leaves every component of size }o(h).
```

Both small quantities on the right must hold for the same deletion. Component size means the largest size. The two directions have different mechanisms. An exceptional set of rows can be given shorter lists at a small supplier cost. Conversely, testing a code on words injective inside **each large subset of rows in turn** produces a balanced cut there. Uniform independent letters alone would miss this obstruction.

## Reduction to unions

Fix a nonempty supplier cell $F$ and set $`S_u=\{x_u:x\in F\}`$. Every legal pair requires at least $`|S_u\cup S_v|`$ report bits. Two assignments to the union differing at one index admit the same witnessing word and reader input selecting that index. They cannot share a report. This uses no product assumption on the cell. Conversely, if $D$ is the largest such union over all legal pairs and cells, one common decoder suffices with

```math
D+c_h\text{ bits},\qquad c_h=\left\lceil\log_2(1+h\ln 3)\right\rceil .
```

Draw $`2^{D+c_h}`$ independent uniform binary tables. Any assignment on at most $D$ indices is missed with probability at most $`\exp(-2^{c_h})`$. There are at most $`3^h`$ partial assignments. Fix a list missing none. Send the number of a table agreeing on the union. The reader uses the selected actual index, with no cell header. This is the [fixed-partition bound from sb-reuse](https://github.com/amcnamara/research-complexity/blob/3c6677b0129c11e276b6dc2465962d993dc068f9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-reuse/pairs.md#fixed-messages-and-the-right-union) restricted to legal pairs.

In particular, $`h/2\le Q(G)\le h`$. A largest cell has at least $`(h/2)^h`$ words and size bounded by the product of its projection sizes. Equal addresses test every projection. The whole table always suffices. With only equal addresses the supplier can name one of two fixed halves per coordinate and the reader uses the offset, giving exactly $`\lceil h/2\rceil`$.

## Sufficiency including the removed edges

Let $Z$ be a set of $z=o(h)$ rows whose deletion leaves components of size at most $s=o(h)$. One may take all endpoints of the removed edges. Set

```math
\gamma=\frac{z\ln(h/z)+\ln(1+h\ln h)}{h-z},\qquad
A=\lceil(1/2+\gamma)h\rceil+s
```

with the first numerator term zero at $z=0$. Then $`\gamma=o(1)`$ and eventually $`z\le A\le h`$, $`0\le\gamma\le1/2`$.

Form a random product of lists. Independently for each component of $G-Z$ draw one uniform $A$-subset of the alphabet and use it for every row of that component. Independently for each row of $Z$ draw a uniform $z$-subset. For any fixed word, a component requiring $k\le s$ distinct indices is covered with probability

```math
\prod_{j=0}^{k-1}\frac{A-j}{h-j}\ge(1/2+\gamma)^k .
```

Thus each word is covered with probability at least $`P=(1/2+\gamma)^{h-z}(z/h)^z`$, interpreting the last factor as one for $z=0$. Since $`\ln(1+2\gamma)\ge\gamma`$ in this range,

```math
\ln(2^h P)=(h-z)\ln(1+2\gamma)+z\ln 2-z\ln(h/z)
\ge\ln(1+h\ln h).
```

For $`2^h`$ independent products the probability of any uncovered word is at most $`h^h\exp(-2^hP)\le e^{-1}`$. Fix a successful cover and send the first covering product's number. This defines one partition before any request. Each projection is contained in its list. Edges off $Z$ see the same list, edges hitting $Z$ need at most $A+z$ entries, and two exceptional rows need at most $`2z\le A+z`$. This charges **every** request on the original graph. The common list of tables gives $`Q(G)\le A+z+c_h=h/2+o(h)`$.

## Necessity via injective words on a chosen subset

Write $`q=Q(G)`$, $`d=q/h`$ and

```math
L=h\ln(2d)+7(1+\ln h).
```

Fix **any** nonempty set $W$ of $m$ rows, $`\beta=m/h`$. There is a cell, potentially depending on $W$, for which the row deficits and the column frequencies within $W$ obey

```math
\begin{aligned}
s_u&=|S_u|/h,\qquad f_i=|\{u\in W:i\in S_u\}|/m,\\[0pt]
\sum_{u\in W}(d-s_u)&+\frac{\beta^2}{4}\sum_{i=1}^h(f_i-d)^2\le L .
\end{aligned}
\qquad (1)
```

**Choose the cell.** Sample a uniform injection into the $h$ indices on $W$ and independent uniform indices outside $W$. Some cell has probability at least $`2^{-h}`$. Enlarge it to its product of projections, preserving all the projection bounds of the original cell. The rows outside $W$ contribute at most $`d^{h-m}`$ to the probability of this product. On $W$, condition on the uniform $m$-subset $T$ of visited indices. The possible bijections onto $T$ are counted by the permanent of the incidence matrix on $`W\times T`$. Its column sums are $`m f_i`$ for $`i\in T`$.

**Bound the conditional count.** Put $`B(j)=(j!)^{1/j}`$ for $j\ge1$ and $B(0)=0$. Brégman's inequality on the transpose bounds the conditional probability by $`\prod_{i\in T}a_i`$ with

```math
a_i=B(m f_i)/B(m)\le\min\{1,f_i+\epsilon_m\},\qquad
\epsilon_m=2(1+\ln m)/m .
```

A zero column makes the probability zero. Otherwise divide the permanent bound by $`m!=B(m)^m`$. Monotonicity of the geometric means gives the cap one. For the additive estimate compare the log factorial sum with its integral to get $`B(m)\ge m/e`$ and $`B(j)\le(j/e)\exp((1+\ln j)/j)`$. Apply $`e^x\le1+2x`$ on $`[0,1]`$. This is the established [permanent bound](https://doi.org/10.1006/jcta.1996.2727) and the [earlier factorial estimate](https://github.com/amcnamara/research-complexity/blob/3c6677b0129c11e276b6dc2465962d993dc068f9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-reuse/tradeoff.md#converse-for-every-partition). Using a single permutation of all rows would only constrain global frequencies.

**Keep the loss in the symmetric mean.** Include indices independently with probability $\beta$ to get a set $J$. Its size has a mode at $m$, by the consecutive binomial probability ratio, including the deterministic case $m=h$. Thus $`\Pr(|J|=m)\ge1/(h+1)`$. Conditioned on that event the set is uniform. Comparing its contribution with the whole nonnegative expectation of $`\prod_{i\in J}(a_i/d)`$ gives

```math
2^{-h}\le d^{h-m}\mathbb E_T\prod_{i\in T}a_i
\le(h+1)d^h\prod_i\left(1+\frac{\beta}{d}(a_i-d)\right).
\qquad (2)
```

The product is positive. On $`-1\lt x\le1`$, $`\ln(1+x)\le P(x)=x-x^2/4`$ by differentiation. On the closed interval $`[-1,1]`$ this polynomial increases with derivative at most $3/2$. Both scaled deviations using $`a_i`$ and $`f_i`$ lie there because $`1/2\le d\le1`$. Each log factor in (2) is therefore at most

```math
\frac{\beta}{d}(f_i-d)-\frac{\beta^2}{4d^2}(f_i-d)^2
+\frac{3\beta}{2d}\epsilon_m .
```

The summed error is at most $`6(1+\ln m)`$. Also $`\beta\sum_i(d-f_i)=\sum_{u\in W}(d-s_u)`$ by double counting. Taking logs in (2), using $`s_u\le d\le1`$ and $`\ln(h+1)\le1+\ln h`$, proves (1).

## From a cell to components

Set $`R=\sqrt{512hL}`$. If $m\ge R$, then $`L/h\le1/512`$ and $d\le5/8$. By (1) at most $`256L/\beta^2\le h/2`$ indices have $`|f_i-d|\ge1/8`$. At least half the indices therefore cut $W$ into two sets each of size at least $m/4$, using membership in $S_u$ as the side of row $u$.

For an edge $uv$ internal to $W$, the number of indices cutting it is

```math
|S_u\mathbin{\triangle}S_v|
=2|S_u\cup S_v|-|S_u|-|S_v|
\le h((d-s_u)+(d-s_v)).
```

Sum over internal edges. The total number of crossings counted over indices is at most $`h\Delta L`$, since each deficit occurs at most $\Delta$ times. Some balanced membership cut thus costs at most $`2\Delta L`$ edges. This reasoning selects a new *witness cell* as needed for each subset. The code being tested stays fixed throughout.

Recursively split parts of size at least $R$ using these cuts, deleting only edges between the two children. If any split occurs, every final part has at least $R/4$ vertices. The number of splits is less than $`4h/R`$. Consequently the largest component has size less than $R$ after deleting at most

```math
8\Delta hL/R=\Delta R/64
```

edges. The same bounds hold with no split when $R\gt h$. If $`q=h/2+o(h)`$, then $`L=o(h)`$ and $`R=o(h)`$. This proves necessity. For a quantitative obstruction, if reaching components of size less than $`\alpha h`$ requires at least $`\tau h`$ deletions for positive $\alpha,\tau,\Delta$, then $`R/h\ge\min\{\alpha,64\tau/\Delta\}`$. Use $`\ln(2d)\le2d-1`$ to get

```math
Q(G)\ge\frac h2+
\frac h{1024}\min\{\alpha,64\tau/\Delta\}^2
-\frac72(1+\ln h).
```

No frequency of requests is assumed. The only probabilistic inputs are a test distribution on legal words and an existence proof for fixed deterministic codes.
