# Cheap reports when every partition into small blocks splits most large batches

**Candidate answer to the batch question.** The proposed partition condition is sufficient. Necessity fails. There are families with $`Q=h/2+o(h)`$ for which, after **any** fixed deletion of $o(h)$ rows, every partition of the remainder into blocks of uniformly sublinear size splits a $`1-o(1)`$ fraction of the large batches. Consequently even a distribution on such partitions has some permitted batch with split probability $`1-o(1)`$.

## Contract and union price

On $h$ rows a public family $`\mathcal H`$ of nonempty subsets contains all singletons. A supplier sees any $`x\in[h]^h`$ and privately sends $h$ bits before the request is known. The observer gets that message, an arbitrary table $`V\in\{0,1\}^h`$ and $`S\in\mathcal H`$. The reader sees $S$, the entries $`(x_u)_{u\in S}`$ and the report. It may then choose any $`u\in S`$ and must recover $`V_{x_u}`$. Minimize the fixed report length $Q$ with deterministic exact codes, one public decoder and free local work.

In any nonempty supplier cell $F$, let $`L_u=\{x_u:x\in F\}`$. The report length is at least $`|\bigcup_{u\in S}L_u|`$ for every permitted $S$. For any two table assignments differing on an index in this union, use the same witnessing word in both cases and select the row witnessing that index. All of the reader's side information is the same. The two reports must differ. A largest cell has at least $`(h/2)^h`$ words and at most $`\prod_u|L_u|`$. The singletons give $`Q\ge h/2`$.

Conversely, cover the words by at most $`2^h`$ products of lists, called boxes, each with every permitted list union of size at most $D$. The supplier names the first covering box. One decoder costs at most

```math
D+c_h,\qquad c_h=\lceil\log_2(1+h\ln 3)\rceil .
```

Among $`2^{D+c_h}`$ independent uniform tables, a fixed assignment on at most $D$ indices is missed with probability at most $`\exp(-2^{c_h})`$. There are at most $`3^h`$ partial assignments. Fix a list missing none. The observer sends the number of a table agreeing on the whole union. The reader uses the selected actual index in that table. This [common decoder from the pair problem](https://github.com/amcnamara/research-complexity/blob/5cdf4f4f0da97c991fefea627ad780dbf0b62a26/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partitions/proof.md#reverse-direction-and-one-common-decoder) needs no cell identifier, regardless of batch size.

## A sufficient condition allowing overlap

Set aside a fixed set $Z$ of $z=o(h)$ rows. Call the remaining rows ordinary. Suppose a random assignment gives each ordinary row $u$ a set $`A_u`$ of exactly $`t\ge1`$ labels from a finite universe. Use one law for all requests. Assume

* each label occurs on at most $b=o(h)$ rows on every draw, and
* for every $`S\in\mathcal H`$, with $`U_S=\bigcup_{u\in S\setminus Z}A_u`$, the chance that $`|U_S|\gt t+r`$ is at most $`\eta=o(1)`$, where $`r\ge0`$ and $`r/t=o(1)`$.

Then $`Q=h/2+o(h)`$. In particular, for the proposed partition condition use $t=1$, $r=0$ and label each ordinary row by its block. Empty remainders cause no problem.

**Count the demands.** For every $S$ there is some draw with $`|U_S|\le t+r`$ once $`\eta\lt1`$. Counting incidences there gives $`t|S\setminus Z|\le b(t+r)`$. Thus $`s=\max_S|S|\le z+b(1+r/t)=o(h)`$. The family size $M$ satisfies

```math
M\le\sum_{j=0}^{s}\binom hj\le(eh/s)^s=\exp(o(h)).
```

The middle bound follows by weighting with powers of $s/h$ in the binomial expansion. No assumption on the number of permitted sets was made.

**A random box.** Put

```math
\gamma=\frac{z\ln(h/z)+\ln(2(1+h\ln h))}{h-z},
\qquad p=\frac12+\gamma,\qquad a=1-(1-p)^{1/t}.
```

At $z=0$ use zero for the first numerator term. Since $`\gamma=o(1)`$, eventually $`p\le3/4`$, $`a\le-\ln(1-p)/t\le(\ln4)/t`$ and $`2z\le h`$. For each table index $i$ independently draw a label assignment and independently mark each label with probability $a$. Put $i$ in the list of $u$ if at least one label in $`A_u`$ is marked in this column. Each ordinary row includes $i$ with probability $p$ given the assignment. Independently give **all** rows of $Z$ one shared uniform list of $2z$ indices.

**Coverage of a fixed arbitrary word.** To estimate the chance that a box is suitable, first hold all assignments fixed. Write $`\mu`$ for the original product law of the marks. Sweep through the ordinary rows in fixed order. At row $u$ inspect only the marks on its labels in column $`x_u`$. If all are absent, redraw those marks from their original law conditioned on at least one success. Otherwise do nothing. This operation never erases a mark, so the modified law $`\nu_x`$ covers the ordinary part of the word with certainty.

For a single step $K$, starting from $`\mu`$ yields precisely $`\mu`$ conditioned on the required hit. The outside marks are independent and the local marks either already succeed or are replaced by a conditional draw. Thus $`\mu K\le\mu/p`$ on every event. If an input measure is bounded by $`C\mu`$, applying that same random operation bounds the output by $`C\mu K`$, by summing against nonnegative transition probabilities. Iterating gives

```math
\nu_x(E)\le p^{-(h-z)}\mu(E)
\qquad\text{for every event }E .
\qquad (1)
```

This comparison also holds for the joint law after averaging over the unchanged label assignments. It applies to arbitrary repetitions of a letter, even when rows using it have overlapping labels. The modified experiment is only a proof device. The boxes used in the code come from the original experiment.

**Cost after modification.** Let $`Y_S`$ be the size of the union of lists over $`S\setminus Z`$. Under the modified experiment its summands, one indicator per column, remain independent. For fixed $x$ all processing within a column uses just its own data and fresh randomness. Fix $S$. On one assignment draw let $G$ be the event $`|U_S|\le t+r`$. On $G$ the initial probability of a hit on $`U_S`$ is at most $`p+ra`$, by testing the first $t$ labels and bounding any extra hits by a union bound. This holds also for the empty union.

For a row $u$ with $`x_u=i`$, the probability of adding a hit on $`U_S`$ during its step in column $i$ is at most $`(a/p)|A_u\cap U_S|`$. Indeed, if a redraw is needed, a specified label in it is marked with conditional probability $a/p$. On a bad assignment bound the entire column cost by one. Each column has the same marginal assignment law. Thus we can sum their mean bounds using a single draw as the integration variable, because each ordinary row contributes its redraw term only at its own index. We get

```math
\begin{aligned}
\mathbb E_{\nu_x}Y_S
&\le h(p+ra+\eta)+\frac ap\mathbb E\left[\mathbf{1}_{G}
\sum_{u\notin Z}|A_u\cap U_S|\right]\\[0pt]
&\le h(p+ra+\eta)+\frac ap(t+r)b=D_0 .
\end{aligned}
\qquad (2)
```

The last sum counts at most $b$ occurrences per label on $G$. In particular $`D_0=h/2+o(h)`$, independently of the number of rows in this request.

**Fix the code.** Set $`D_1=\lceil D_0+\sqrt{(h/2)\ln(2M)}\rceil`$. For a sum of $h$ independent indicators the upper tail at any distance $`y\gt0`$ above the mean is at most $`\exp(-2y^2/h)`$. Indeed the log moment generating function of a centered indicator has value and derivative zero at zero and second derivative at most $1/4$ by the variance of a tilted Bernoulli variable. Integrate twice, sum and apply exponential Markov at $`4y/h`$. Therefore $`\Pr_{\nu_x}[Y_S\gt D_1]\le1/(2M)`$ for each request. With probability at least $1/2$ all ordinary caps hold, and coverage of the ordinary word is certain. By (1) the joint event has probability at least $`p^{h-z}/2`$ under the original law.

The independent shared exceptional list contains all required letters with probability at least $`(z/h)^z`$, interpreted as one for $z=0$. Indeed there are at most $z$ distinct required letters and each successive inclusion has conditional probability at least $z/h$. Its cost for **any** union is at most $2z$. Thus a random box covers the whole word and obeys every cap $`D=D_1+2z`$ with probability at least

```math
P=\tfrac12 p^{h-z}(z/h)^z,\qquad
\ln(2^h P)\ge (h-z)\gamma+z\ln 2-z\ln(h/z)-\ln 2
\ge\ln(1+h\ln h),
```

using $`\ln(1+2\gamma)\ge\gamma`$. Among $`2^h`$ independent boxes discard any violating a cap. The chance that any word lacks a retained box is at most $`h^h\exp(-2^hP)\le e^{-1}`$. Fix a successful family and use the decoder above. This proves sufficiency with exactly $h$ supplier bits and at most $`D+c_h=h/2+o(h)`$ report bits on the original family.

## A family with cheap reports

For every sufficiently large $h$ choose the largest integer $`k\ge2`$ with $`\binom{k^2}{k}\le h`$, then the largest $n$ with $`H=\binom nk\le h`$. Thus $`k\to\infty`$, $`n\ge k^2`$ and

```math
H/h\gt \binom nk\big/\binom{n+1}k=1-k/(n+1).
```

Use as core rows all $k$-subsets of $`[n]`$. Add $h-H$ further rows. Put $`r=\lceil k^{2/3}\rceil`$ and $`m=k+r`$. Besides all singletons, permit exactly the batches

```math
S_Y=\{R\subseteq Y:|R|=k\},\qquad Y\subseteq[n],\quad |Y|=m .
```

Use any singleton-only family for initial sizes. For the upper bound set aside precisely the added rows and use the deterministic labels $`A_R=R`$. Now $t=k$, each label occurs on $`\binom{n-1}{k-1}=Hk/n=o(h)`$ rows, and each large batch uses exactly $m$ labels. Thus $`\eta=0`$ in the sufficient condition. The report costs $`h/2+o(h)`$ although the batch size $`\binom mk`$ tends to infinity.

In fact the bound here is $`Q\le h/2+O(h k^{-1/3})`$. The exceptional proportion is at most $1/k$, so $`\gamma=O((\ln k)/k+(\ln h)/h)`$. Each $Y$ is the union of two core rows since $`m\le2k`$, giving $`M\le h+h^2`$. In (2) the term $ra$ is $`O(k^{-1/3})`$ and the final incidence cost is $`O(h/k)`$. The rounding, tail and decoder terms fit the stated error since $`h\ge\binom{k^2}k\ge k^k`$.

## Every small-block partition splits almost all large batches

Now allow an arbitrary deleted set $Z$ of $z=o(h)$ rows, including any core rows. Fix any partition of the rest into blocks of size at most $b=o(h)$. Call $Y$ uncut when $`S_Y\setminus Z`$ meets at most one block. Write $w$ for the fraction of uncut $m$-sets.

Group uncut $Y$ by their unique surviving block. Put those with no surviving rows into one additional group. Every group has mass at most $`d=(b+z)/H`$ under the uniform law on all $m$-sets. Indeed a uniform $k$-subset of a uniform $Y$ is a uniform core row. Whenever $Y$ lies in a given group this row lies in the group's block or in $Z$.

Divide whole groups into two families $`\mathcal A,\mathcal B`$ by successively assigning each to the lighter side. The mass difference stays at most $d$, so each family has mass at least $`(w-d)/2`$. No surviving core row can lie below both a member of $`\mathcal A`$ and a member of $`\mathcal B`$. Otherwise their batches share a surviving block and were grouped together.

For a family of $m$-sets write its downward closure for all subsets of its members. Let $A,B$ be the downward closures of $`\mathcal A,\mathcal B`$. On the layer of $k$-sets, $`A\cap B`$ has density at most $z/H$. We transfer this information to an independent sample.

Include every point of $`[n]`$ independently with probability $`\theta=(k+r/2)/n`$ to form $X$. The count has mean $`k+r/2`$ and variance at most its mean. By Chebyshev,

```math
\Pr(|X|\notin[k,m])\le\delta=\frac{4(k+r/2)}{r^2}=o(1).
```

The density of a downward closed family on a uniform layer is nonincreasing in the layer size, by taking initial segments of one uniform random permutation. Conditional on its size, $X$ is uniform on that layer. Hence, for $`w\ge d`$ and all sufficiently large $h$,

```math
\begin{aligned}
\Pr(X\in A),\ \Pr(X\in B)&\ge(1-\delta)(w-d)/2,\\[0pt]
\Pr(X\in A\cap B)&\le\delta+z/H .
\end{aligned}
```

The two decreasing events are positively correlated by [Harris's inequality, 1960, pp. 13–20](https://doi.org/10.1017/S0305004100034241). For completeness, induct on the number of coordinates. Conditional on the last bit, apply induction to the remaining bits. Let $`a_0,a_1`$ and $`b_0,b_1`$ be the two pairs of conditional probabilities. The average of the conditional products minus the product of the averages is $`\theta(1-\theta)(a_0-a_1)(b_0-b_1)\ge0`$. With no coordinates the statement is immediate. Thus

```math
w\le \frac{b+z}{H}+\frac{2\sqrt{\delta+z/H}}{1-\delta}=o(1).
\qquad (3)
```

The bound also holds for $w\lt d$. It is uniform over partitions. Averaging (3) over any proposed partition law, some fixed $Y$ has probability at most the right side of being uncut. Its batch therefore splits with probability $`1-o(1)`$. This disproves necessity with the full quantifiers on the deleted set, block cap and batch family.
