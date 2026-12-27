# Characterizing an asymptotically free second request

**Candidate theorem for reuse.** Let $G$ be any public simple graph on $`h\ge2`$ rows. A supplier sees an arbitrary word $`x\in[h]^h`$ and sends the observer $h$ private bits before the addresses are known. The observer has only this message, an arbitrary common binary table $`V\in\{0,1\}^h`$ and an ordered pair $`(u,v)`$ of equal or adjacent rows. The reader sees the pair and $`(x_u,x_v)`$ and after receiving one report may choose either $`V_{x_u}`$ or $`V_{x_v}`$. All messages have fixed lengths. Codes are public, deterministic, exact on all legal inputs and have free local computation. Write $Q(G)$ for the least report length.

For **arbitrary** graph sequences, $`Q(G_h)=h/2+o(h)`$ holds if and only if there exist

* a fixed set $Z$ of $z=o(h)$ rows, and
* one distribution on partitions of the remaining rows in which every block has size at most $b=o(h)$ on every draw and every remaining edge has separation probability at most $`\eta=o(1)`$.

A block may be disconnected. Put $`\rho(G)=\min\max\{z/h,b/h,\eta\}`$ over all choices of a set and partition law on the finite graph, using zero for either empty maximum. For fixed $Z$ the partition space is finite and the simplex is compact. The following quantitative necessity bound is useful. With $`d=Q(G)/h`$, let

```math
L=h\ln(2d)+7(1+\ln h),\qquad
\lambda=\max\left\{\sqrt{512L/h},(16L/h)^{1/3}\right\}.
```

Then $`\rho(G)\le\lambda`$. The key is to accumulate expected losses at **rows** during random recursive splitting. We decide which rows to set aside from this expectation, once for the whole distribution.

## What the same protocol implies on each large subset

Fix an optimal protocol. For a nonempty supplier cell $F$ let $`S_u=\{x_u:x\in F\}`$. Each legal pair satisfies $`|S_u\cup S_v|\le dh`$. Indeed two table assignments on this union differing at any index must give different reports. Use the same witnessing word from the cell in both cases and ask for that index. Equal requests in particular force $`|S_u|\le dh`$. Some cell has at least $`(h/2)^h`$ words, each cell lies in the product of its projections, and the whole table suffices. Thus $`1/2\le d\le1`$.

For every nonempty set $W$ of $m$ rows put $`\beta=m/h`$. The [injection estimate from sb-neighbors](https://github.com/amcnamara/research-complexity/blob/7f5b5f22e3b90c30f0d1876357830d02d11e1701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-neighbors/proof.md#necessity-via-injective-words-on-a-chosen-subset) gives a cell of this same protocol with

```math
\begin{aligned}
\ell_W(u)&=d-|S_u|/h\quad (u\in W),\qquad
f_i=\frac{|\{u\in W:i\in S_u\}|}{m},\\[0pt]
\sum_{u\in W}\ell_W(u)&+\frac{\beta^2}{4}\sum_{i=1}^h(f_i-d)^2\le L .
\end{aligned}
\qquad (1)
```

There is no degree restriction in this estimate. The cell can change with $W$. Extend $`\ell_W`$ by zero off $W$.

**Derivation of (1).** Test the protocol on a uniform injection on $W$ and independent uniform letters elsewhere. Some cell has probability at least $`2^{-h}`$. Enlarge it to its product of projections. Conditional on the visited set $J$ of $m$ letters, the assignment inside $W$ is a uniform bijection onto $J$. Its chance to fit the projections is at most $`\prod_{i\in J}a_i`$ where

```math
B(0)=0,\quad B(j)=(j!)^{1/j}\ (j\ge1),\qquad
a_i=B(mf_i)/B(m)\le\min\{1,f_i+2(1+\ln m)/m\}.
```

This is [Brégman's permanent bound as in Radhakrishnan, 1997, pp. 161–164](https://doi.org/10.1006/jcta.1996.2727) applied to the columns, divided by $m!$. To see the counting step, if any allowed bijections exist, expose a uniform one in an independent uniform order of the letters. Given the order and earlier assignments the entropy of the next row is at most the expected log of its number of available choices. For a fixed bijection, among the $`mf_i`$ letters assigned to rows that allow $i$, the rank of $i$ is uniform. Hence its available count is uniform from one to $`mf_i`$ before averaging over bijections. The entropy chain rule bounds the log count by $`\sum_{i\in J}\ln B(mf_i)`$.

For the estimate on $`a_i`$, $B$ is increasing and comparison with the integral of the logarithm gives $`j/e\le B(j)\le(j/e)\exp((1+\ln j)/j)`$ for $`j\ge1`$. Use $`e^t\le1+2t`$ on $`[0,1]`$.

For a random subset formed by including each letter independently with probability $`\beta`$, size $m$ is a mode by the ratio of consecutive binomial probabilities, with certainty if $m=h$. The chance of this size is at least $`1/(h+1)`$ and conditioned on it the subset has the law of $J$. Retaining its contribution to the nonnegative expectation of the product of $`a_i/d`$ over the subset gives

```math
2^{-h}\le d^{h-m}\mathbb E_J\prod_{i\in J}a_i
\le(h+1)d^h\prod_{i=1}^h(1+\beta(a_i-d)/d).
```

All factors in the last product are positive. For $`-1\lt t\le1`$ use $`\ln(1+t)\le t-t^2/4`$. This polynomial is increasing and has slope at most $3/2$ on $`[-1,1]`$. Both arguments $`\beta(a_i-d)/d`$ and $`\beta(f_i-d)/d`$ lie in that closed interval. Replacing the first by the second in the polynomial upper bound costs at most $`3\beta(1+\ln m)/(dm)`$ per letter. Sum, use $`\beta\sum_i(d-f_i)=\sum_{u\in W}\ell_W(u)`$ and take logs in the last display to get

```math
\frac1d\sum_{u\in W}\ell_W(u)+\frac{\beta^2}{4d^2}\sum_i(f_i-d)^2
\le h\ln(2d)+\ln(h+1)+6(1+\ln m).
```

Since $`d\le1`$ and the deficits are nonnegative this proves (1).

## Random splits with a cost at each endpoint

Fix a threshold $`T\ge\sqrt{512hL}`$. For each potential part $W$ with $`m\ge T`$, fix one witnessing cell from (1). Then $`L/h\le1/512`$ and $`d\le5/8`$ since $`\ln(2d)\le L/h`$. At most $`256L/\beta^2\le h/2`$ letters have $`|f_i-d|\ge1/8`$. Thus the set $`J_W`$ of letters whose membership cut has both sides of size at least $m/4$ has size at least $h/2$. Such a cut groups the rows having $`i\in S_u`$ on one side and the others on the other side.

Choose a letter uniformly in $`J_W`$. For **each** edge $uv$ inside $W$ its probability $`p_W(u,v)`$ of crossing this cut satisfies

```math
\begin{aligned}
p_W(u,v)
&\le\frac{2}{h}|S_u\mathbin{\triangle}S_v|\\[0pt]
&=\frac{2}{h}\big(2|S_u\cup S_v|-|S_u|-|S_v|\big)\\[0pt]
&\le 2\big(\ell_W(u)+\ell_W(v)\big).
\end{aligned}
\qquad (2)
```

Set $`p_W(u,v)=0`$ when either endpoint is outside $W$. Inequality (2) then holds for all edges.

Start with all rows and keep splitting each part of size at least $T$ this way, always using fresh randomness. Equivalently, sample independent choices for all potential large sets in advance. Final parts form a partition $`\Pi`$ with every block smaller than $T$. Each set can be visited at most once. Reaching $W$ depends only on choices at strict supersets, so its own choice retains the stated law given the event of reaching it.

Write $`r_W`$ for the probability of reaching a potential split. If the root splits, every leaf has size at least $T/4$ and the number of internal nodes is the number of leaves minus one. With no split the count is zero. Taking expectations gives $`\sum_W r_W\le4h/T`$. Define a deterministic charge for each row

```math
c_u=2\sum_W r_W\ell_W(u),\qquad
\sum_u c_u\le2L\sum_W r_W\le8hL/T .
\qquad (3)
```

The first split separating two vertices is unique whenever they finish apart. Hence for each edge, before any rows are removed,

```math
\Pr_{\Pi}[u,v\text{ finish apart}]
=\sum_W r_Wp_W(u,v)\le c_u+c_v .
\qquad (4)
```

This step pays no factor for the number of edges at a row. It uses the expected charge over all possible histories, including histories that use different supplier cells.

## One fixed exceptional set

Take $`T=\lambda h`$ and define $`Z=\{u:c_u\gt\lambda/2\}`$. By (3),

```math
\frac{|Z|}{h}\le \frac{16L}{T\lambda}
=\frac{16L}{h\lambda^2}\le\lambda .
```

This set is computed from the law, before the final draw. Sample $`\Pi`$ as above on **all** rows and restrict its blocks to the complement of $Z$, dropping empty blocks. No new splits are made. Sizes only decrease and (4) bounds the separation probability of every surviving edge by $`\lambda`$. This proves $`\rho(G)\le\lambda`$, even when $`T\gt h`$ and no split occurs. If $`Q(G_h)=h/2+o(h)`$ then $`L=o(h)`$ and $`\lambda=o(1)`$.

## Reverse direction and one common decoder

Apply the [distribution construction in sb-separators](https://github.com/amcnamara/research-complexity/blob/fc85fc04dd5717f04f7c34986c4560a976406f1c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-separators/proof.md#a-distribution-on-row-partitions-suffices) with this same contract. Here are the parameters and the reason it covers even the original edges incident to $Z$. With $z=o(h)$ set

```math
\gamma=\frac{z\ln(h/z)+\ln(2(1+h\ln h))}{h-z},\quad
p=1/2+\gamma,\quad
M=\left\lceil hp+b+h\eta+\sqrt{h\ln(2h)}\right\rceil .
```

At $z=0$ use zero for the first numerator term. Eventually $`p\le1`$ and $`M\ge z`$. In one box, draw the row partition independently for each table index and put that index on every row of each block marked by an independent coin of bias $p$. Each exceptional row independently gets a uniform list of $z$ indices.

For any fixed word, force each ordinary row's index to be marked in its block. For repeated requirements of the same mark require one extra independent success per duplicate, used only for this probability calculation. Include the required letters in the exceptional lists as well. The event has probability $`P=p^{h-z}(z/h)^z`$ given **any** choices of partitions, with last factor one at $z=0$. The partition law is unchanged by conditioning on it. For each ordinary pair the conditional union size is a sum of independent indicators with mean at most $`hp+b+h\eta`$. Indeed, on one partition draw the index costs at most $p$ plus indicators for splitting the pair and for the index occurring in the word on the first row's block. Summing the marginal expectations uses the same partition law at every index. That block has at most $b$ distinct letters.

The exponential bound for independent indicators in the linked proof gives failure probability at most $`1/(4h^2)`$ per ordinary legal pair at cap $M$. Thus a box covers the word and meets every ordinary cap with probability at least $P/2$. The union bound here includes equal rows. Then all legal pairs, including those touching $Z$, have union size at most $`M+z`$. Since $`2^hP/2\ge1+h\ln h`$ by $`\ln(1+2\gamma)\ge\gamma`$, the chance that any word lacks such a box among $`2^h`$ independent draws is at most $`h^h\exp(-2^hP/2)\le e^{-1}`$. Discard boxes violating a cap and fix a successful cover. The supplier names the first covering box in $h$ bits.

Put $`D=M+z`$ and $`c_h=\lceil\log_2(1+h\ln 3)\rceil`$. Among $`2^{D+c_h}`$ independent uniform binary tables the chance of missing any one prescribed assignment on at most $D$ indices is at most $`\exp(-2^{c_h})`$. There are at most $`3^h`$ partial assignments, so fix a list missing none. The observer sends the number of a table agreeing on the whole union. The reader uses the selected actual index with this one public list. The price is $`D+c_h=h/2+o(h)`$ bits when $`b=o(h)`$ and $`\eta=o(1)`$. No random coins or cell identifier are required by the reader.
