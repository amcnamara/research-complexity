# The price of allowing one isolated double row

**Confirmed for all three domains.** Fix $`A\ge0`$ and let $`n\to\infty`$ through integers with $`|m-2n|\le A\sqrt n`$. Put

```math
d=m-n,\qquad I(d,q)=\int_0^1 u^{d-1}(2-u)^q\,du,\qquad
C=n\binom m2 I(d,n-1).
```

On Boolean boards with $m$ rows and $n$ holes, let $`\mathcal M`$ be the maps, with exactly one mark per row. Let $`\mathcal E`$ consist of those maps together with boards having exactly one double row, all other rows single and avoiding both holes of that row. Write $`\mathcal F`$ for all boards. Then, uniformly in this window,

```math
T(\mathcal M)/C\longrightarrow 1,\qquad
T(\mathcal E)/C\longrightarrow 3/2,\qquad
T(\mathcal F)/C\longrightarrow 3/2.
```

Here $`T`$ is the infimum of $`\sum_W|c_W|`$ over finite real identities $`1=\sum_W c_W W`$ on the indicated domain. Each column fixes an empty row, a pair of ones in distinct rows of one hole, or a pair of ones in distinct holes of one row. Each can impose any additional literals of either polarity. There is no degree limit, error or new variable. The infimum need not be attained for the argument.

## Review boundary and first test

This checks the three comparisons in [equation (8)](https://github.com/amcnamara/research-complexity/blob/1f8e9beb7eb49563fc90a5f8b2ceae552a44a402/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-cube/cube.md) for `ge-surplus-cube` at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402`, including [the price calculation](https://github.com/amcnamara/research-complexity/blob/1f8e9beb7eb49563fc90a5f8b2ceae552a44a402/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-cube/price.md) and [the uniform estimates](https://github.com/amcnamara/research-complexity/blob/1f8e9beb7eb49563fc90a5f8b2ceae552a44a402/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-cube/boxes.md). I verified the twelve files of the default pin by hash. The separate refinement by source is outside this verdict.

I had checked the [earlier constant-factor comparison](https://github.com/amcnamara/research-complexity/blob/7e4aa8b652110be998830768fe22caa3247891d3/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-six/review.md) and knew its signed matching weights, the price split and nearby literature. I also reviewed ordering, degree and communication statements in this run. The [result record](../../results/ge-check-eight.json) preserves the exposure and test frozen before seeing this proof.

Could cross-row terms pay for the double rows as well? Fix a double in holes $`s,t`$ and keep the other rows unchanged. Both singleton resolutions are maps. All three boards have identical cross-row violations. A bare collision therefore cancels on taking the average of the two map identities minus the double identity. The resolution with neither mark would leave the promised domain, so it cannot supply a fourth identity here.

Refinements defeat a direct subtraction proof. For a row test $f$ the discrepancy is

```math
L_f(s,t)=\tfrac12(f(\{s\})+f(\{t\}))-f(\{s,t\}).
\qquad (1)
```

Requiring both marks gives $`-1`$ despite two zero singleton values. For a negative-only test the discrepancy is half the indicator that exactly one singleton is allowed. Below I retain these discrepancies inside one signed measure. Key independent checks are a permutation argument for sign concentration, a paired logarithm estimate for the sharp Gaussian constant and an error bound on (1) charging at most one star of pairs per row.

## Finite prices and normalization

On each line with marks choose a marked pair and exclude marks **after** its later member. Summing over pairs counts the marks other than the last one. For $b$ total marks, $z$ empty holes and $e$ empty rows, the hole count minus the row count plus empty rows gives

```math
(b-n+z)-(b-m+e)+e=d+z.
```

This works with simultaneous defects. Multiply every term by the indicator that the holes of a subset $H$ are empty, with coefficient

```math
\int_0^1 u^{d-1}(u-1)^{|H|}\,du
=\frac{(-1)^{|H|}}{d\binom{d+|H|}{|H|}}.
```

Sum over all subsets. Only subsets of the actual empty holes survive, giving the inverse $`1/(d+z)`$. With $q$ eligible holes the absolute sum is $`I(d,q)`$. There are respectively $`n-1,n-2,n`$ eligible holes for a collision, a within-row pair and an empty row. Thus after discarding contradictions and before merging, the map certificate costs $C$ and the full certificate costs

```math
C+L+mI(d,n),\qquad L=m\binom n2 I(d,n-2).
```

The map certificate drops the two types vanishing on maps. The full certificate uses at most $`2^n(n\binom m2+m\binom n2+m)`$ terms of degree at most $`mn`$. The individual rational magnitudes are at most $`1/d`$ with denominators at most $`m2^m`$.

Let $`F_j=\Pr[\mathrm{Bin}(m-j,1/2)\le n-j]`$ and $`\beta=\binom{m-2}{d-1}/(n^2 2^{m-2})`$. Expanding $`(2-u)^q=(1+(1-u))^q`$ and integrating each term gives

```math
I(d,q)=\sum_{i=0}^q\frac{\binom qi}{d\binom{d+i}i}
=\frac{\sum_{i=0}^q\binom{d+q}{i}}{d\binom{d+q}q}.
```

Consequently, with $`r_0=n/m`$,

```math
\beta C=F_1/r_0,\qquad
\frac LC=\frac{n-1}{m-1}\frac{I(d,n-2)}{I(d,n-1)}
=\frac{F_2}{2F_1}
=\frac12-\frac{\Pr[\mathrm{Bin}(m-2,1/2)=n-1]}{4F_1}.
\qquad (2)
```

The last identity exposes the exact finite correction by adding one trial. The largest fair binomial atom is $`O(n^{-1/2})`$ here by Stirling's formula. The central limit theorem bounds $`F_1`$ away from zero uniformly for fixed $A$, and $`mI(d,n)/C\le4/(n(m-1))`$. This verifies both upper prices and the factor corrected in the pin. At $`m=2n`$, $`F_1=r_0=1/2`$ and $`C\sim\sqrt\pi\,n^{5/2}`$.

## Signed maps on two sizes

I use a fixed cutoff $`W\ge1`$ first and take $`W\to\infty`$ after $n$. Constants in the finite estimates may depend on $A,W$. Put

```math
a=\frac{2n-m}{\sqrt{2n}},\qquad r=r_0(1-u/\sqrt m),\qquad
r_*=\frac{n-2}{n-1}r,\qquad |u|\le2W.
```

Take $`(p,l,R)=(n,m,r)`$ or $`(n-2,m-1,r_*)`$, with $`h=l-p`$, and write $`\beta_{p,l}=\binom{l-2}{h-1}/(p^2 2^{l-2})`$. The star subscript refers to the smaller size. Eventually $`0\lt R\lt1`$ and $`h\ge2`$ in both cases.

For a map word $w$ on $l$ rows and $p$ holes give weight

```math
P_{p,l}(u)(w)=\frac{h\binom lp}{l!}
\sum_{S}(-1)^{p-k}(l-k-1)!\,(R/p)^{l-k},
\quad k=|S|,
```

where $S$ ranges over subsets of rows whose images are distinct. These are signed weights, zero off maps. This is the map construction from the [earlier boundary proof](https://github.com/amcnamara/research-complexity/blob/2422111e1b38ffc1406b4b0c6c7e0deeac3940b4/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-transition/boundary.md). To recover its diagonal polynomial, for a row function $f$ with mean $v$ sum the weights against $`\prod_i f(w_i)`$. A set of $k$ different images can be placed in $`l!/(l-k)!`$ ways. The remaining factors give $`(pv)^{l-k}`$. Expanding the product in the integral gives precisely

```math
h\binom lp\int_0^{Rv}s^{h-1}\prod_{c=1}^p(f(c)-s)\,ds .
```

At all ones the mass is $`\Pr[\mathrm{Bin}(l,1-R)\le p]`$, by differentiating in $R$ and matching zero at $`R=0`$.

### Pinning two rows by counting

On each row $i$ take an arbitrary allowed set $`S_i`$ of holes. Set $`z_{ic}=2\mathbf1_{c\in S_i}-1`$, $`x_i=p^{-1}\sum_c z_{ic}`$. Form the $l$ slots

```math
V_i=R(1+x_i)=1+b_i\quad(h\ \text{copies}),\qquad
H_{ic}=z_{ic}-b_i=2\mathbf1_{c\in S_i}-V_i.
```

A bracket means the mean of the product over all bijections from the input rows to the indicated slots. For $`G=\prod_c H_c`$ use $`G_j`$ for the product omitting $j$. Define

```math
U=[V^hG],\quad D=[V^{h-2}G],\quad B_j=[V^{h-1}G_j],\quad
Z_j=2R B_j+\frac{R^2}{p}\left((h-1)D-\sum_c B_c\right).
```

The first takes all $l$ rows and the others take the $`N=l-2`$ rows outside two pins. On a collision pinning two rows to $j$ the mass with these outside sets is exactly $`\beta_{p,l}Z_j`$.

To verify, put $`q=R/p`$ and fix a compatible partial injection on the outside rows with image $J$ of size $k$. Give it factor

```math
w_J=(-1)^{p-k}(N-k)!\, q^{N-k}\prod_{i\ \text{unassigned}} |S_i|.
```

Sum over partial injections with multiplicity, even for identical images. In the word sum, using neither pin or exactly one of the pins gives the combined factor $`q^2(N+1-k-2\mathbf1_{j\notin J}/q)w_J`$ before the common prefactor. Both pins cannot be used. Expanding the hole slots, each choice of indicator terms is a partial injection. The remaining slots are filled in $`(N-k)!`$ ways. Thus $`N!D/2^N=\sum w_J`$ and $`N!B_c/2^N=-\sum_{c\notin J} w_J`$. Now $`N+1-k=h-1+p-k`$ and $`h\binom lp/(l(l-1)2^N)=p\beta_{p,l}`$. These prove the formula, including both possible single pins.

For a full product of row sets $E$ one also has

```math
-\partial_u P_{p,l}(u)(E)
=\frac{p\,l(l-1)\beta_{p,l}}4\,\lambda U,\qquad
\lambda=-R'/R=\frac1{\sqrt m-u}.
\qquad (3)
```

Differentiating the diagonal integral at its moving endpoint supplies $`R'v`$. Averaging the resulting product of linear factors over permutations of the row arguments gives its unique symmetric multilinear evaluation. The factor $`2^{-l}`$ undoes doubling the row indicators. This also checks the distinction between the $l$ and $`l-2`$ slot normalizations.

## Uniform control of the brackets

Use the permanent inequality of [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/pdf/math/0508096v1#page=1). The normalized permanent is bounded in modulus by the product of column root mean squares, or of row root mean squares by transposition. A [prior Lean proof](https://github.com/amcnamara/research-complexity/blob/7e4aa8b652110be998830768fe22caa3247891d3/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-six/Permanent.lean) of the common row bound also suffices by rescaling each nonzero row and handling a zero row separately.

Let $`r_p=p/l`$, $`\delta=h/p`$, $`w=\sqrt l(1-R/r_p)`$. On the large board $`w=u`$. On the small board $`R/r_p=n(m-1)(1-u/\sqrt m)/(m(n-1))`$, so $`w=u+O(n^{-1/2})`$. With $`b_i=r_p(x_i-\delta)-r_p(1+x_i)w/\sqrt l`$, completing the square gives

```math
\sum_c H_{ic}^2+h V_i^2
=l-pr_p(x_i-\delta)^2+r_p^2 w^2(1+x_i)^2 .
\qquad (4)
```

After any bounded number of deletions the dimension is $`l-O(1)`$ and the squared row norm is at most $`l+O(1)`$. Thus every such bracket and any bounded additional minor is $`O(1)`$, also for rows taken from either size with matching surviving slot types. The row argument only uses the common bound on their squared norms.

Suppose a bracket reaches $`n^{-4}`$ in modulus anywhere in the interval. Write expectations over its input rows. By the column inequality, twice the logarithm of the modulus is at most the sum of the mean squares minus one per slot. By (4) this is at most $`O(1)-pr_p S`$, with $`S=\mathbb E(x_i-\delta)^2`$. Hence throughout the interval

```math
S=O(\log n/n),\quad \mathbb E(1-x_i)^2=O(\log n/n),\quad
A_b=\mathbb E b_i^2=O(\log n/n).
\qquad (5)
```

The first two are independent of $u$, and the third follows from the formula for $`b_i`$.

### A sharp bound using two mean squares

Let $`\rho(u)=\exp(-u^2/6)/\sqrt{6\pi}`$ and $`\bar b=\mathbb E b_i`$. For each of $`P=U,B_j`$ I obtain

```math
\int_{-2W}^{2W}\rho(u)|P(u)|\,du\le 1/2+o(1).
\qquad (6)
```

If the threshold is never reached this is immediate. Otherwise every column mean square is $`1+O(\sqrt{\log n/n})`$ by (5). Restoring omitted slots in the logarithmic bound costs $`o(1)`$. Average the hole mean squares by the arithmetic-geometric mean inequality. Denote this average by $X$ and the mean square of each repeated slot by $Y$. Then

```math
X=1+A_b-2\mathbb E b_i x_i,\qquad Y=1+A_b+2\bar b,\qquad
\mathbb E b_i x_i=\bar b+O(\log n/n).
```

The last estimate follows by Cauchy–Schwarz. Pair $`s=\min(p,h)`$ of the $X$ factors with $Y$ factors before applying $`\log z\le z-1`$. This retains the necessary quadratic loss without a Taylor expansion of every column.

```math
\begin{aligned}
2\log |P|&\le p\log X+h\log Y+o(1)\\[0pt]
&\le p(X-1)+h(Y-1)+s(X-1)(Y-1)+o(1)\\[0pt]
&=w^2-pr_p S-2l\bar b^2+o(1).
\end{aligned}
```

Indeed the linear sum is given by (4) and $`r_p^2\mathbb E(1+x_i)^2=1+O(\sqrt{\log n/n})`$. The product correction is $`-4s\bar b^2+O(l(\log n/n)^{3/2})`$, with $`2s=l+O(\sqrt n)`$. For $`v=\sqrt{pr_p}\,\mathbb E(x_i-\delta)`$ we have $`v^2\le pr_p S`$ and $`\sqrt l\,\bar b=v-u+O(\sqrt{\log n/n})`$. Squaring the latter still gives uniform error $`o(1)`$ because $`v=O(\sqrt{\log n})`$. Thus even allowing zero permanents,

```math
\rho(u)|P(u)|\le
\rho(u)\exp\left(\frac{u^2-v^2}2-(v-u)^2+o(1)\right)
=\frac{\exp(-2(u-3v/2)^2/3+o(1))}{\sqrt{6\pi}}.
```

The shift $v$ is fixed across the interval. The whole-line integral without the error is exactly $`1/2`$ for every shift, proving (6).

### A sign test by two swaps

For the collision calculation, suppose some $`B_c`$ or $D$ on the large board or on **any** board obtained by removing one outside row and two holes reaches the threshold. On that array I need the sum of minority fractions over holes to be $`O(\log n)`$. The pin uses [Roos, Theorem 1.2 (19)](https://arxiv.org/pdf/1906.06176v2#page=7) with singleton and pair blocks. Its pair factor squared on normalized columns is at most the independent-row value $`(1+\tau^2)/2`$ times the dimension divided by one less than the dimension, by dropping the repeated-row exclusion on a nonnegative square. Here $`\tau`$ is the uncentered correlation. The cumulative logarithmic loss for restoring distinctness is bounded. I used the following separate argument.

In a bracket of dimension $D_0$ pair distinct hole columns with distinct copies of $V$. At a fixed uniform assignment of rows, average over swapping the two slots in each pair independently. If a pair has products $`x,y`$ in its two orders and its assigned rows disagree on the hole, then $`xy\le0`$. Indeed $H$ is $`-V`$ when denied and $`2-V`$ when allowed, with $`0\le V\le2`$. Thus the squared mean of the two products is at most half their mean square in this case, and at most their mean square otherwise.

Let $T$ be the original product and $X_0$ the number of disagreements. This count is invariant under the swaps. Averaging over rows and applying Cauchy–Schwarz to the square root of the conditional second moment gives

```math
|P|^2\le \mathbb E T^2\ \mathbb E 2^{-X_0}.
\qquad (7)
```

The first expectation is a normalized permanent of the entrywise squares. The column bound applied to those squares gives $`\log\mathbb E T^2\le O(\log n)`$. Indeed for any entry $z-b$ with $`|z|=1`$, $`|b|\le1`$,

```math
(z-b)^4-1\le 2((z-b)^2-1)+9b^2.
```

This also covers $V$ up to sign. Sum the first excess using (4) and the last using (5).

For the second expectation, expose the penalty factors one at a time. Fix the next pair of slots. Partition all bijections by the ordered pair of distinct rows there. Any two such classes are in bijection by changing the row labels with at most two transpositions. The permutation of labels is supported on the two source and two target names. Only two other slots can change, so the product of **earlier** penalties drops by at most a factor four. Each class therefore holds at least a quarter of the mean weight of a class. If the bare disagreement probability is $p_0$, imposing its half penalty keeps at most $`1-p_0/8`$ of the current sum. For minority fraction $e$,

```math
p_0=\frac{2D_0}{D_0-1}e(1-e)\ge e,\qquad
\mathbb E 2^{-X_0}\le\exp\left(-\sum_{\rm pairs} e/8\right).
```

Equations (5) and (7) and the threshold give $`\sum e=O(\log n)`$ for the paired holes. Two batches cover all surviving holes since $`h/p\to1`$ and only boundedly many slots are deleted. Restoring holes increases this sum by $`O(1)`$, as does restoring one row using the old signs and then taking the best signs. The second bound in (5) also persists, since each restored hole changes an old row mean by $`O(1/n)`$ and the extra row contributes $`O(1/n)`$ to the average.

### Uniform comparison after deletions

Fix the majority signs $`\sigma_c`$ on the original $`N=m-2`$ outside rows. Let $`e_c=\Pr_i[z_{ic}\ne\sigma_c]`$, let $k$ count negative signs and put

```math
x_\sigma=1-2k/n,\qquad y=a-\sqrt{2/n}\,k,\qquad
b_0=r(1+x_\sigma)-1.
```

Use $`\Lambda`$ for a possibly changing fixed power of $`\log n`$ in upper bounds. We have

```math
\sum_c e_c=O(\log n),\quad
\mathbb E |x_i-x_\sigma|\le 2\sum_c e_c/n,\quad k=O(\sqrt{n\log n}).
```

The last claim follows by (5) and the middle estimate. Removing any two holes and one row changes each retained mean by $`O(1/n)`$ and at most doubles each surviving disagreement fraction. These same signs work throughout, without a separate selection for each smaller case.

In any bracket, changing one slot costs at most its mean absolute change times a common bound for normalized minors, by expansion along that slot. In either size $`\mathbb E|b_i|=O(\Lambda/\sqrt n)`$. Replacing $`H_c`$ by $`\sigma_c V`$ therefore costs $`O(e_c+\Lambda/\sqrt n)`$. In particular $`B_c=\sigma_c D+O(e_c+\Lambda/\sqrt n)`$ by applying the replacement in $D$ and multiplying by $`\sigma_c`$. Averaging over $c$ and using the formula for $`Z_j`$ yields

```math
Z_j=B_j+O(\Lambda/\sqrt n),\qquad Z_j^*=B_j^*+O(\Lambda/\sqrt n).
\qquad (8)
```

Here the mean sign, $`2R`$ and $`(h-1)/p`$ all equal $`1+O(\Lambda/\sqrt n)`$.

On the large board,

```math
\mathbb E |b_i-b_0|=O(\log n/n),\quad
b_0=(y-u)/\sqrt{2n}+O(\Lambda/n),\quad
\lambda=1/\sqrt{2n}+O(\Lambda/n).
```

Write $`B_{jc}`$ for $`B_j`$ with $`H_c`$ replaced by $V$. For a denied majority $`V_i+H_{ic}=1+z_{ic}`$. For an allowed majority,

```math
V_i-(1+2b_0)H_{ic}
=2(b_i-b_0)+2b_0 b_i+(1+2b_0)(1-z_{ic}).
```

These comparisons have no small denominators. They give $`B_{jc}=-B_j+O(e_c)`$ on a negative majority and $`B_{jc}=(1+2b_0)B_j+O(e_c+\Lambda/n)`$ on a positive one. Since $`H_c'=\lambda V`$ and $`V'=-\lambda V`$,

```math
\begin{aligned}
B_j'&=\lambda\left(\sum_{c\ne j}B_{jc}-(d-1)B_j\right)\\[0pt]
&=\lambda(n-d-2k+2n b_0)B_j+O(\Lambda/\sqrt n)\\[0pt]
&=(2y-u)B_j+O(\Lambda/\sqrt n).
\end{aligned}
\qquad (9)
```

Omitting the pinned hole and replacing $`(n-k)b_0`$ by $`nb_0`$ cost $`O(\Lambda)`$ before multiplying by $`\lambda`$.

Now take a denied majority hole $s$ and an allowed majority hole $t$, both different from $j$. In $`B_j`$ replace $`H_s`$ by the constant $`-1`$ and $`H_t`$ by $V$. The error is $`O(e_s+e_t+\Lambda/\sqrt n)`$. Expanding the constant column gives **minus** the average over the removed row $i$ of brackets on the others, with $d$ repeated slots and all holes except $`j,s,t`$. These are the correct counts for $`B_j^*(i,s,t)`$.

To compare the centers, a remaining row with $q$ allowed holes and allowed bits $`\xi_s,\xi_t`$ at the removed pair has absolute shift at most

```math
\left|\frac{2r(q-\xi_s-\xi_t)}{n-1}-\frac{2rq}{n}\right|
\le\frac{2r}{n-1}\left(1-q/n+\xi_s+1-\xi_t\right).
```

This uses the factor $`(n-2)/(n-1)`$ in $`r_*`$. Sum over remaining rows, bounding by the whole nonnegative sum. It costs $`O(\Lambda/\sqrt n+e_s+e_t)`$. Every changed entry in one row moves by the same magnitude. Change one row at a time and expand along that row, invoking the mixed minor bound from (4). Thus

```math
\mathbb E_i B_j^*(i,s,t)=-B_j+O(e_s+e_t+\Lambda/\sqrt n).
\qquad (10)
```

This estimate is for the average over the deleted row. Taking absolute values of the smaller brackets before averaging would lose its sign.

## A common test on the restricted union

Let $`g(u)=\rho(u)\chi(u/W)`$ for a twice continuously differentiable cutoff with $`0\le\chi\le1`$, equal to one on $`[-1,1]`$ and zero outside $`[-2,2]`$. Define

```math
w_a=g+a g'+(g''-u g')/2,\qquad
\gamma=\sqrt2/n^{5/2},\qquad
Q_{i,st}=\frac\gamma{\beta_*}\int g' P_*\,du.
```

In $`Q_{i,st}`$ delete row $i$ and both holes $`s,t`$. With $P$ the large map measure, use

```math
\begin{aligned}
\mu_0&=\int gP\,du,\\[0pt]
\mu&=\int w_a P\,du+\beta\sum_{i=1}^m\sum_{s\lt t}
\left(\frac{\delta_{\{s\}}+\delta_{\{t\}}}{2}-\delta_{\{s,t\}}\right)_i
\otimes Q_{i,st}.
\end{aligned}
\qquad (11)
```

All integrations here are on the cutoff interval. The measures are fixed before any column is chosen. The added terms have zero total mass and use exactly the double and its two map resolutions. Because both holes are excluded elsewhere, $`\mu`$ is supported on $`\mathcal E`$. There is no contribution from empty rows.

### The total masses

Write $`F(u)=P(u)(1)`$. It is decreasing and $`0\le F\le1`$. Its beta density gives the exact equation

```math
F''=\lambda\left(\frac{nr}{1-r}-(d-1)\right) F'
=(2a-u+O(n^{-1/2}))F'.
```

For the second equality write the coefficient as $`1/(\sqrt m-u)+(mr-d)/((1-r)(\sqrt m-u))`$ and use $`mr-d=2n-m-nu/\sqrt m`$. Integration by parts twice gives

```math
\mu(1)=\frac32\int gF\,du+
\frac12\int g\left(F''-(2a-u)F'\right)du
=\frac32\mu_0(1)+o(1).
```

The error uses $`\int |F'|\le1`$. This finite calculation checks the tilt independently of a differentiable central limit approximation.

Along any subsequence with $`a\to\alpha`$ the binomial defining $F$ has mean $`d+nu/\sqrt m`$ and variance asymptotic to $`n/2`$. The central limit theorem gives $`F(u)\to\Phi(2\alpha-u)`$ and $`F_1\to\Phi(\alpha)`$, with $`\Phi`$ the standard normal distribution function. The normal sum with variances three and one gives $`\int_{\mathbb R}\rho(u)\Phi(2\alpha-u)\,du=\Phi(\alpha)`$. Dominated convergence and compactness of the possible $a$ therefore give uniformly

```math
|\mu_0(1)-F_1|\le \delta_W+o(1),\qquad
\delta_W=\int_{|u|\gt W}\rho(u)\,du .
```

Choose $W$ large relative to the positive lower bound on $`F_1`$ for this fixed $A$.

### Within-row pairs

Only the negative atom at the specified row and pair can survive. Additional literals there either accept it or kill the event. All other rows give a product of allowed sets on the smaller board. By (3) and integration by parts the value of $`Q_{i,st}`$ there is

```math
\int g \frac{\gamma(n-2)(m-1)(m-2)}{4(\sqrt m-u)}\, U_*\,du.
```

The scalar beside $g$ is $`1+O(n^{-1/2})`$ uniformly. Equation (6) bounds the resulting column under $`\mu`$ in modulus by $`\beta(1/2+o(1))`$.

### Cross-row pairs

In a collision at hole $j$, the two pinned rows are necessarily singletons on this support. Neither can be exceptional, since the other row could not then use $j$. No contributing exceptional pair contains $j$. Extra literals on the pinned rows are therefore either redundant or contradictory. For the other $`N=m-2`$ rows use $`f_i`$ for the full row test and use its singleton trace for the allowed sets. By (1) and the pin calculation, the mass divided by $`\beta`$ is exactly

```math
\int w_a Z_j\,du+\gamma\int g'\!
\sum_{i=1}^{N}\sum_{\substack{s\lt t\\[0pt]j\notin\{s,t\}}}
L_{f_i}(s,t)Z_j^*(i,s,t)\,du .
\qquad (12)
```

There is no residual factor $`\beta_*`$. If all relevant brackets on both sizes stay below $`n^{-4}`$ in modulus, the entire expression is $`O((1+\gamma n^3)n^{-4})=o(1)`$. Otherwise use the common signs and (8)–(10).

For any conjunction on one row with no positive literal, the double test is the product of the singleton tests. When there is a positive literal choose one required hole. For pairs missing it both the double test and the product vanish. The discrepancy between the double test and that product is bounded by one on the remaining at most $`n-1`$ pairs. Consequently replacing $`L_{f_i}`$ by half the disagreement indicator of the two singleton values costs at most $`n-1`$ in absolute sum for each row. This includes incompatible tests and tests with several positive literals. Changing singleton signs to the common signs costs at most another $`(n-1)/2`$ per disagreeing entry. Altogether,

```math
\sum_{i,s\lt t}
\left|L_{f_i}(s,t)-\tfrac12\mathbf1_{\sigma_s\ne\sigma_t}\right|
\le N(n-1)\left(1+\tfrac12\sum_c e_c\right)=O(n^2\log n).
```

By the uniform minor bound and $`\gamma=O(n^{-5/2})`$ this replacement in (12) costs $`o(1)`$. The remaining factor is independent of $i$, so sum over the deleted row before using (10). At most $`kn`$ opposite pairs remain and the sum over them of $`e_s+e_t`$ is at most $`n\sum_c e_c`$. The total error from (8) and (10) after scaling is bounded by

```math
O\left(\gamma N\left(n\sum_c e_c+\frac{kn\Lambda}{\sqrt n}\right)\right)
=O(\Lambda/\sqrt n).
```

Excluding pairs through $j$ removes at most $n$ pairs. The main coefficient, with its sign from (10), is therefore

```math
-\frac{\gamma N}{2} k(n-k) B_j
=-(a-y)\frac{N}{2n}(1-k/n)B_j
=-(a-y)B_j+O(\Lambda/\sqrt n).
```

Here $`a-y=\sqrt{2/n}\,k=O(\sqrt{\log n})`$, so even the accumulated error in this coefficient tends to zero. Substituting in (12) and integrating by parts,

```math
\begin{aligned}
\int (w_a-(a-y)g') B_j\,du
&=\int gB_j\,du
 +\tfrac12\int g'\big((2y-u)B_j-B_j'\big)\,du\\[0pt]
&=\int gB_j\,du+o(1).
\end{aligned}
```

The endpoints vanish because $g'$ is zero there. Equations (6) and (9) prove the required peak bound $`\beta(1/2+o(1))`$. For $`\mu_0`$ alone, (6) and (8) give that same bound immediately, with the below-threshold case as before.

### Taking limits

For any finite identity, integrating against the corresponding signed measure bounds its total mass by the peak absolute column value times the sum of absolute coefficients. This uses the same measure for all the columns, regardless of the number, magnitudes or signs of coefficients. Apply this to $`\mu_0`$ on $`\mathcal M`$ and $`\mu`$ on $`\mathcal E`$. By (2), $`\beta C=F_1/r_0`$ with $`r_0\to1/2`$. Dividing by $C$ gives lower limits at least $`1-\delta_W/c_A`$ and $`\tfrac32(1-\delta_W/c_A)`$ respectively, where $`c_A\gt0`$ is an eventual lower bound on $`F_1`$. Send $W$ to infinity. The upper prices and $`T(\mathcal E)\le T(\mathcal F)`$ complete all three comparisons.

The fixed-cutoff proof suffices for uniformity because $W$ only depends on the desired accuracy and $A$. I also checked the growth used in the pin. With $`W=\sqrt{\log\log n}`$ the minor bound becomes $`\exp(O(1+W^2))`$, a fixed power of $`\log n`$. The large-value threshold still gives (5) and the pair argument still gives logarithmic total disagreement. The errors above acquire at most fixed powers of $`\log n`$ multiplying $`n^{-1/2}`$. The four weights $`g,g',g'',ug'`$ have integrable majorants given by fixed polynomials in $`|u|`$ times $`\rho`$. The tilt argument and box estimates therefore remain uniform on the growing interval. All tested identities are exact at finite size. Approximation enters only in estimating the costs.

## A refinement that needs the correction

Take $`n=2t^2`$, $`m=2n`$ and even $t$ tending to infinity. Pin a collision at an allowed hole. On every outside row exclude the same $`k=t`$ other holes. Thus $`a=0`$ and $`y=-1`$. Every row is identical with $`V=(1-1/(2t))(1-u/(2t))`$. The bracket is

```math
B_j=V^{n-1+t}(2-V)^{n-1-t}
\longrightarrow B(u)=\exp(-3/2-2u-u^2/2).
```

Indeed write the product as $`V^{2t}(1-(V-1)^2)^{n-1-t}`$. It reaches the threshold at zero and converges uniformly on every fixed interval. The same limit holds for $`Z_j`$ by (8). The density $`\rho B`$ has mass $`1/2`$ with mean $`-3/2`$ after normalization, so $`\int\rho' B=1/4`$. Equation (9) in the limit is $`B'=(-2-u)B`$. After the cutoff is removed the tilt alone therefore gives normalized mass $`1/2+1/4=3/4`$. The perturbation contributes $`-1/4`$. This tests the sign, the half in (1) and the size of $`\gamma`$. The uncorrected tilt fails to attain the claimed peak.

## Verification coverage

- [verify.py](verify.py) sums the signed partial injections directly at rational endpoints before integrating. It compares them to permanents computed by enumerating slot bijections. Across four sizes it checks 1,136 smaller-board derivative boxes and 791,679 ordered collision tests, keeping all distinct row traces on the supported singleton and double states. Symmetry fixes a pin, with all outside row orders included. In 300,319 cases the correction is nonzero. In 42,084 of these the whole singleton product is impossible. For $`(n,m)=(4,6)`$ at $`r=n/m`$, requiring one specified outside pair away from the pin and leaving other rows unrestricted gives $`-48640/59049`$ for the sum in (12) before multiplication by $`\gamma g'`$.
- [stress.py](stress.py) checks (2) by a separate polynomial expansion for 276 parameter pairs and checks (7) and every successive pair penalty by exact enumeration on 2,564 matrices up to row order. Its final quadrature is diagnostic only. With $`W=8`$ and $`t=8192`$ the tilted and corrected values are about $`0.75011`$ and $`0.50007`$. The proof of the limits is analytic.
- [Pairs.lean](Pairs.lean) proves the two-slot inequality, the comparison of weights given the switching bijection and its loss, the next penalty bound and the minority comparison. [Gaussian.lean](Gaussian.lean) proves the row energy identity, paired logarithmic bound, fourth power estimate and shifted Gaussian integral. [Trace.lean](Trace.lean) proves the exceptional-pair and aggregate discrepancy bounds for arbitrary conjunctions. [Deletion.lean](Deletion.lean) proves the center estimate, telescoping under the one-row minor bound, the derivative comparisons and the finite multiplier error.
- I reran the pinned price and finite witness scripts and [Cube.lean](https://github.com/amcnamara/research-complexity/blob/1f8e9beb7eb49563fc90a5f8b2ceae552a44a402/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-cube/Cube.lean). The sixteen printed declarations here and the three in that pinned file use only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 at trust zero. The law construction, permutation coupling, asymptotic estimates, integration argument assembling the bounds and full comparison remain hand proofs. This review covers no further result in the parent directory.

From the repository root, with Python 3.10 or newer, Node and the sibling Lean environment, run

```sh
set -e
root="$PWD"
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-eight
rev=1f8e9beb7eb49563fc90a5f8b2ceae552a44a402
src=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-cube
for name in price exact
do
  git show "$rev:$src/$name.py" | python3 -B -
done
python3 -B "$d/verify.py"
python3 -B "$d/stress.py"
node graph/github_math.cjs "$d/review.md"
(
  work="$root/$d"
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  git -C "$root" show "$rev:$src/Cube.lean" | lean -t 0 -DwarningAsError=true -j 3 --stdin
  for name in Pairs Gaussian Trace Deletion
  do
    lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$name.lean"
  done
)
```

## Comparison and decision

[Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and 13, Proposition 12 and [§4 question 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13), give the paid decompositions and ask how extra pigeons and functionality affect the cost. Each paid multiplier expansion induces the columns here on Boolean evaluation. Boolean and twin identities vanish. The map and isolated-double domains enable a separate comparison of how much of the full cost survives restriction.

[Tripodo, Hexagon v1, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6) supplies the upper construction. Lemma 15 gives a lower bound on matching-supported inputs and [Corollary 16](https://hexagonmath.org/pdf/2611.01187v1#page=7) gives transition estimates. The earlier constant-factor check established the scale in this window. The present comparison determines the leading costs relative to $C$, including the restricted domain. I checked primary texts, the citation ledger, lexical and semantic program and historical search, and local and external literature results. Local S2AG computer science coverage is dated 2026-11-10, Crossref to arXiv coverage 2026-07 and arXiv metadata through 2026-12-25. Citation linkage was incomplete, including for Roos's preprint. Priority remains open.

**Decision for surplus.** Accept the three sharp limits at the pinned revision. I found no missing step in the assigned comparison. Reassess on a change to the evidence, window, domains or column language. This gives no matching upper theorem without the within-row sources, no integer upper bound and no binary length comparison.
