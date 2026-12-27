# A ball of late requests costs more than its pairs

**Candidate theorem.** Write $`h=2^d`$ and index rows by $`C=\{0,1\}^d`$ with Hamming distance. Let $`1\le r\le d`$ be an integer. Both request families contain all singletons. For $`Q_B`$ also allow every closed ball of radius $r$. For $`Q_P`$ also allow every two-element subset of any such ball.

In each problem the supplier sees any $`x\in[h]^C`$ and privately sends $h$ bits before the request. The observer sees that message, the request $S$ and one arbitrary binary table $`V\in\{0,1\}^h`$. The reader gets $S$, $`(x_u)_{u\in S}`$ and a fixed-length report. It may then choose **any** $`u\in S`$ and must return $`V_{x_u}`$. Minimize report bits separately over all deterministic exact public codes with free local work.

For arbitrary sequences as $`d\to\infty`$,

```math
\begin{aligned}
Q_B=h/2+o(h)&\quad\Longleftrightarrow\quad r=o(\sqrt d),\\[0pt]
Q_P=h/2+o(h)&\quad\Longleftrightarrow\quad r=o(d).
\end{aligned}
\qquad (1)
```

For $`r=\lceil\sqrt d\rceil`$ the following bounds hold, with $`\Phi`$ the standard normal distribution function.

```math
1-\frac{\ln 2}{3}-o(1)\le\frac{Q_B}{h}\le 1-\Phi(-2)+o(1),
\qquad
\frac{Q_P}{h}=\frac12+O\left(\frac{\ln d}{\sqrt d}\right).
\qquad (2)
```

Thus the gap between the two optima is at least $`(1/2-(\ln 2)/3-o(1))h`$. We prove both lower bounds directly on a single supplier cell. We also check what happens to the [label criterion in sb-incidence](https://github.com/amcnamara/research-complexity/blob/6ca9000e077b4f0976e5b2f054eb5b7bcfc62ae1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-incidence/proof.md) under arbitrary deletion. The proof of (1) does not require that candidate equivalence as a premise.

## One cell tested on permutations

Let $Q$ be the cost of any protocol for the family under consideration. Within a supplier cell $F$ write $`P_u=\{x_u:x\in F\}`$. For every permitted $S$,

```math
\left|\bigcup_{u\in S}P_u\right|\le Q.
\qquad (3)
```

Extend each assignment on this union by zero elsewhere in the table. Any two assignments that differ at an index can be tested on the same word in $F$ witnessing that index at a requested row. The reader gets identical side information but can choose that row, so the reports must differ. The witness word can depend on the differing index. By singletons and the product of the projections, a largest cell gives $`Q^h\ge(h/2)^h`$. Singletons alone attain $h/2$ by naming the half of the alphabet at each row, reporting the requested half and decoding by the index within it.

Now choose a cell containing at least $`h!/2^h`$ permutation words, which exist because rows and letters have the same size. Let $`A_i=\{u:i\in P_u\}`$ be the support of index $i$, $`m_i=|A_i|`$, $`f_i=m_i/h`$. Every support is nonempty. Put

```math
b(j)=(j!)^{1/j},\qquad y_i=b(m_i)/b(h),\qquad E_h=2(1+\ln h)/h.
```

Writing a bar for the average over the $h$ indices, we have

```math
0\lt y_i\le1,\qquad y_i\le f_i+E_h,\qquad
\overline{\ln y}\ge-\ln 2 .
\qquad (4)
```

Indeed, the number of permitted bijections is at most $`\prod_i b(m_i)`$ by [Brégman's bound in Radhakrishnan, 1997, pp. 161–164](https://doi.org/10.1006/jcta.1996.2727). One can see the bound by exposing a uniform permitted bijection in an independent uniform order of indices. For a fixed bijection the available row count at $i$ is uniform from one through $`m_i`$, by the rank of $i$ among the indices mapped to $`A_i`$. The conditional entropy is at most the expected log of that count. Summing gives the log bound. Division by $`h!=b(h)^h`$ gives the last inequality of (4). The geometric means $b(j)$ increase, and integral comparison gives

```math
j/e\le b(j)\le (j/e)\exp((1+\ln j)/j).
```

Use $`e^s\le1+2s`$ for $`0\le s\le1`$ to get the other bounds in (4). This is the full-row instance of the [earlier injection argument](https://github.com/amcnamara/research-complexity/blob/5cdf4f4f0da97c991fefea627ad780dbf0b62a26/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partitions/proof.md#what-the-same-protocol-implies-on-each-large-subset). Retaining the logarithmic bound will give the constant in (2).

## From expansion to bits

For $`K\ge1`$ put $`G_K(x)=Kx/(1+(K-1)x)`$ on $`[0,1]`$. It increases with each argument, is $K$-Lipschitz in $x$, and $`G_K(G_J(x))=G_{KJ}(x)`$. Thus $`\overline{G_K(f)}\ge\overline{G_K(y)}-KE_h`$.

For $`1\le K\le2`$, the function $`s\mapsto G_K(e^s)`$ is convex on $`s\le0`$. Its second derivative is $`Ke^s(1-(K-1)e^s)/(1+(K-1)e^s)^3`$. Jensen and (4) give

```math
\overline{G_K(f)}\ge G_K(1/2)-KE_h
=\frac{K}{K+1}-KE_h.
\qquad (5)
```

For $K=4$ a different inequality is stronger. For $`0\lt x\le1`$,

```math
3(1-G_4(x))=\frac{3(1-x)}{1+3x}\le-\ln x.
```

The right side minus the middle expression vanishes at one and has derivative $`-(1-3x)^2/(x(1+3x)^2)\le0`$. Hence

```math
\overline{G_4(f)}\ge 1-(\ln 2)/3-4E_h.
\qquad (6)
```

## Ball requests

Write $`N_j(A)`$ for the closed $j$-neighborhood of a row set $A$ and $`\mu(A)=|A|/h`$. A ball centered at $v$ requires index $i$ in (3) exactly when $`v\in N_r(A_i)`$. Averaging over **all** centers, even if some balls coincide, gives

```math
Q_B/h\ge \frac1h\sum_i\mu(N_r(A_i)).
\qquad (7)
```

Here and below apply the cell argument to an optimal protocol. By [Christofides, Ellis and Keevash, Theorem 3](https://arxiv.org/pdf/1203.3699v1#page=3), with $`\lambda=\sqrt{2/d}`$ and $`a=\mu(A)`$,

```math
\mu(N_1(A))\ge a+\lambda a(1-a)\ge G_{1+\lambda}(a).
```

For completeness the first inequality follows by their section argument. It holds directly at $d=1$. At $`d\ge2`$ split by the last bit, with section densities $`a\pm s`$ for $`s\ge0`$. The gain is at least $s$ by copying the larger section across the last coordinate. Within the sections induction gives gain at least $`\sqrt{2/(d-1)}(a(1-a)-s^2)`$. If $`s\lt\lambda a(1-a)`$, then $`s^2\le a(1-a)/(2d)`$ and $`1-1/(2d)\ge\sqrt{1-1/d}`$, as needed. The second inequality uses $`G_{1+\lambda}(a)-a=\lambda a(1-a)/(1+\lambda a)`$.

Iterating, since $`N_1(N_j(A))=N_{j+1}(A)`$, yields $`\mu(N_r(A))\ge G_{K_r}(\mu(A))`$ with $`K_r=(1+\lambda)^r`$. Combining (5) and (7) with $`K=\min\{2,K_r\}`$ gives $`Q_B/h\ge K/(K+1)-KE_h`$. If $`r/\sqrt d`$ stays bounded below by a positive constant along a subsequence, then $`K_r\ge1+r\lambda`$ stays separated from one there. At $`r=\lceil\sqrt d\rceil`$ we have $`K_r\to e^{\sqrt2}\gt4`$, so (6) gives the claimed lower bound.

**Check on deleted rows.** Take the proposed label assignment after setting aside any $z$ rows, with $t$ labels per remaining row, at most $b$ rows per label and union cap $`(1+\eta)t`$ per surviving batch. For each label let $A$ be its surviving support. Summing the cap over original centers counts $`|N_r(A)|`$ for that label. For any $`1\le K\le K_r`$, expansion gives

```math
(1+\eta)ht\ge \sum_A |N_r(A)|\ge
\frac{K}{1+(K-1)b/h}\,(h-z)t .
\qquad (8)
```

The sum counts different labels separately even with identical support. A deleted center is still a center of an original request. Thus $`z,b=o(h)`$ and $`\eta=o(1)`$ are impossible for the same subsequences. This verifies the proposed obstruction directly at the level of labels.

## Pair requests

Two rows occur in a common ball exactly when their distance is at most $2r$. Necessity is the triangle inequality and sufficiency follows by taking a midpoint of a shortest path. Put $`\ell=\lceil d/(2r)\rceil`$. Split the coordinates into $`\ell`$ blocks of size at most $2r$. Between independent uniform rows $`U,V'`$ take the path $`U=W_0,\ldots,W_\ell=V'`$ that replaces one block at a time by its values in $`V'`$. Each intermediate row is uniform. Every step is a legal pair or a repetition.

Apply (3) in the permutation cell of the pair protocol. The additions to the starting list at the endpoint are contained in the union of the successive additions. Since $`\mathbb E|P_{W_j}|=h\overline f`$, this gives

```math
\begin{aligned}
h\overline{f(1-f)}
&=\mathbb E|P_{V'}\setminus P_U|\\[0pt]
&\le\sum_{j=1}^{\ell}\mathbb E|P_{W_j}\setminus P_{W_{j-1}}|
\le\ell(Q_P-h\overline f).
\end{aligned}
```

Only the endpoints need independence. Thus with $`K=1+1/\ell`$,

```math
Q_P/h\ge\overline{f+f(1-f)/\ell}\ge\overline{G_K(f)}
\ge\frac12+\frac{1}{4\ell+2}-KE_h.
\qquad (9)
```

This rules out negligible excess if $r/d$ stays bounded away from zero on a subsequence.

## One decoder and the two low-cost constructions

Here is the quantitative part of [the overlapping label code](https://github.com/amcnamara/research-complexity/blob/6ca9000e077b4f0976e5b2f054eb5b7bcfc62ae1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-incidence/proof.md#sufficiency-with-a-single-public-decoder) needed here. There are at most $`h^2`$ requests in either family. Suppose every row has $`t\ge1`$ labels, each label occurs on at most $b$ rows and each request uses at most $`(1+\eta)t`$ labels, with $`0\le\eta\le1`$. Then

```math
Q/h\le \frac12+O\left(\eta+b/h+\sqrt{(\ln h)/h}\right).
\qquad (10)
```

To see this, for large $h$ set $`p=1/2+4(\ln h)/h\le3/4`$ and $`a=1-(1-p)^{1/t}\le(\ln4)/t`$. Independently mark each pair of a table index and a label with probability $a$. Put the index on a row's list if some label there is marked in that column. This defines one random product of lists. Each inclusion has probability $p$.

For fixed $x$ process rows in order. If the required column $`x_u`$ has no marks on row $u$'s labels, redraw just those marks conditioned on a hit. This preserves all earlier hits. Each such test and redraw applied to the original product law gives that law conditioned on the row's hit, by independence outside the tested marks. Its probabilities are bounded by $1/p$ times the original ones. A transition with nonnegative probabilities preserves domination of measures, so the final law is bounded on every event by $`p^{-h}`$ times the original law. This works even at repeated entries of $x$.

For a request with label union $J$, the initial probability of a hit per column is at most $`p+\eta ta`$. A row can add a hit only in its own required column, at cost at most $a/p$ per label it shares with $J$ by the redraw law. There are at most $`b|J|`$ such incidences over **all** rows. Hence the final expected list union has size at most $`h(p+\eta ta)+ab(1+\eta)t/p`$. For fixed $x$ the column indicators remain independent. Hoeffding's inequality and a union bound give probability at least $`1-h^{-2}`$ that every union is at most

```math
D=\left\lceil h(p+\eta ta)+ab(1+\eta)t/p+\sqrt{2h\ln h}\right\rceil .
```

The final law covers the word surely, so the original law covers it and meets every cap with probability at least $`p^h/2`$. Among $`2^h`$ independent products discard any violating a cap. The probability some word is uncovered is at most $`h^h\exp(-(2p)^h/2)\lt1`$ eventually, since $`(2p)^h\ge h^4`$ for large $h$. Fix a successful family and send the number of the first product containing the word in $h$ bits.

**Common decoder.** Whenever the supplier message and request determine a set of at most $D$ indices containing all required entries, a single decoder uses $`D+\lceil\log_2(1+h\ln3)\rceil`$ bits. Take that many bits to name a member of a public list of independent uniform binary tables. A fixed partial assignment on at most $D$ indices is missed with probability at most $`\exp(-(1+h\ln3))`$ and there are at most $`3^h`$ choices. Fix a list missing none. Send the number of the first table agreeing on the determined set. The reader uses its actual chosen entry there, without the supplier message. Taking the union of the named product's lists proves (10).

**Ball labels.** Suppose $`\alpha=r/\sqrt d\to0`$. Put $`w=\sqrt{\ln(1/\alpha)}`$ and $`R=\lfloor d/2-w\sqrt d\rfloor`$. We have $`w\to\infty`$, $`w=O(\sqrt{\ln d})`$ and $`\alpha w\to0`$, so $`R\ge0`$ eventually. Give a row every cube point within distance $R$ as labels. Write $`V_j=\sum_{i=0}^j\binom di`$. Then $`t=b=V_R`$, and a ball request uses exactly $`V_{R+r}`$ labels by shortest paths. Hoeffding gives $`b/h\le e^{-2w^2}=\alpha^2`$.

For $`m=\lfloor\sqrt d/w\rfloor`$ and $`R-m\le j\lt R+r`$, consecutive binomial coefficients have ratio $`(d-j)/(j+1)`$ between one and $`1+O(w/\sqrt d)`$ eventually. Since $`(m+r)w/\sqrt d=O(1)`$, all coefficients in this window are within a constant factor. Compare the $r$ new terms with the last $m$ old terms to get

```math
\eta=V_{R+r}/V_R-1=O(r/m)=O(\alpha w).
```

By (10), $`Q_B/h\le1/2+O(\alpha\sqrt{\ln(1/\alpha)})`$. The remaining error in (10) is smaller since $`\alpha\ge1/\sqrt d`$.

**Pair labels.** Suppose $`\rho=r/d\to0`$. Take $`k=\lceil\log_2(1/\rho)\rceil`$, eventually between one and $d$. Give row $u$ the labels $`(J,u|_J)`$ for **all** $k$-sets $J$ of coordinates. Then $`t=\binom dk`$ and $`b/h=2^{-k}\le\rho`$. The extra labels needed for a pair are the projections on which it differs. A uniformly random $J$ meets its at most $2r$ differing positions with probability at most $`2rk/d`$ by a union bound. Thus $`\eta\le2k\rho`$. Equation (10) gives $`Q_P/h\le1/2+O(\rho\ln(1/\rho))`$, including the pair estimate of (2). This completes (1).

## Saving a fixed fraction at the critical radius

Take $`r=\lceil\sqrt d\rceil`$. Let $`a=\lfloor(d-2r-1)/2\rfloor`$ for large $d$. The rows of weight at most $a$ and those of weight at least $`d-a`$ are at distance at least $`2r+1`$ from each other. Choose fixed sets $L$ and $H$ of size $`s=\min\{V_a,h/16\}`$, one from each tail. Every request misses at least one of the two sets.

For each $`T\in\{L,H\}`$ the supplier chooses $s$ indices absent from all entries outside $T$. There are at least $s$ available since the complement has only $`h-s`$ rows. Unused letters and repetitions cause no difficulty. The supplier names the two sets together since

```math
\binom{h}{s}^{2}\le (eh/s)^{2s}\le (16e)^{h/8}\le2^h .
```

The middle bound uses monotonicity in $s$ up to $h$. The observer skips the indices named for a missed set, using a fixed tie rule. The remaining $`h-s`$ indices contain all possible answers. Use the common decoder above. By the binomial central limit theorem, $`V_a/h\to\Phi(-2)`$, since the standard deviation of the weight is $`\sqrt d/2`$. The limit is below $1/16$ by the normal tail bound $`\Phi(-2)\le e^{-2}/(2\sqrt{2\pi})`$. This proves the upper bound in (2).
