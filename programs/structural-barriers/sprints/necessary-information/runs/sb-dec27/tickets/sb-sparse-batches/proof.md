# A linear number of sparse batches suffices

**Candidate theorem.** Let $`s(h)\to\infty`$ be integer valued. For every sufficiently large $h$ there is a public family on $h$ rows containing every singleton and at most $h$ other requests. Each other request contains at most $s(h)$ rows and each row belongs to at most $s(h)$ such requests. In the [model of sb-cap](https://github.com/amcnamara/research-complexity/blob/2cf8e7afed11907534737dc813e78786ed2c3e37/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-cap/proof.md) the optimal report lengths for the batches and for their pairs satisfy

```math
Q_B=h-o(h),\qquad Q_P=h/2+o(h).
\qquad (1)
```

The supplier sees $`x\in[h]^h`$ and sends $h$ bits privately to the observer before the request $S$ is given. The observer sees that message, $S$ and a common table $`V\in\{0,1\}^h`$. The reader sees $S$, the entries $`(x_u)_{u\in S}`$ and the report. After receiving the report the reader can select any $`u\in S`$ and must output $`V_{x_u}`$. Both messages have fixed lengths. The public maps are deterministic and exact, with free descriptions and computation. Optimize the maps separately for the original family and for the family consisting of all singletons and all pairs that occur together in some original request.

## A sampling lemma

For a set $A$ of rows write $`f(A)=|A|/h`$. Suppose one random request $T$ on these rows has size at most $n$ and for every $A$ satisfies

```math
\gamma f(A)\Pr(T\cap A=\varnothing)\le 1
\qquad (\gamma\gt1).
\qquad (2)
```

Draw $h$ independent copies $`T_j`$. We need to choose the family before knowing the supplier's map. For each $A$ count the missed slots $`M(A)=|\{j:T_j\cap A=\varnothing\}|`$. By independence across slots,

```math
\mathbb E\sum_{A\subseteq[h]} (1+\gamma f(A))^{M(A)}
=\sum_{A\subseteq[h]}
\left(1+\gamma f(A)\Pr(T\cap A=\varnothing)\right)^h
\le 4^h.
\qquad (3)
```

Fix a tuple with sum at most $`4^h`$. Each nonnegative term individually satisfies this bound. There is no independence requirement across supports.

For an integer cap $s$ with $`s\ge\gamma n`$, let $Z$ be the rows occurring in more than $s$ slots. Count repetitions. Since there are at most $hn$ incidences, $`\gamma |Z|/h\le\gamma n/(s+1)\le 1`$. Replace each slot by $`S_j=T_j\setminus Z`$. For **any** $A$ we now have

```math
M'(A)=|\{j:S_j\cap A=\varnothing\}|=M(A\setminus Z),
\qquad
\gamma f(A)\le1+\gamma f(A\setminus Z).
```

Thus the constant term inside (3) pays for deleting even a support contained entirely in $Z$. Apply the fixed bound at $`A\setminus Z`$. For nonempty $A$ this gives

```math
(\gamma f(A))^{M'(A)}\le4^h,\qquad
(\ln\gamma)M'(A)\le h\ln4+h\ln(1/f(A)).
\qquad (4)
```

The second inequality uses $`M'(A)\le h`$ and $`f(A)\le1`$. This is simultaneous in all nonempty $A$, including those chosen after seeing the tuple and $Z$.

Take the distinct nonsingleton slots after deletion together with all $h$ original singletons, including those of $Z$. This meets both incidence and size bounds when $`n\le s`$. Slot labels and repetitions are only for the proof. Each nonempty slot is a legal request and each empty slot hits zero indices. Deletion introduces no new co-occurring pair.

## A distribution whose pairs remain cheap

Let $m$ be the largest positive integer with

```math
n=2^{m^3}\le h,\qquad n^2\le s(h).
```

Eventually $`m\ge 2`$ and $`m\to\infty`$, even for nonmonotone $s$. Use the binary cube of dimension $`d=m^3`$ with radius $`r=m^2`$. Divide the rows among its $n$ vertices with group sizes either $`\lfloor h/n\rfloor`$ or $`\lceil h/n\rceil`$. Draw one independent uniform representative per group and an independent uniform center. Take the representatives of all vertices in its closed Hamming ball of radius $r$.

We use the [two estimates of sb-cap](https://github.com/amcnamara/research-complexity/blob/2cf8e7afed11907534737dc813e78786ed2c3e37/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-cap/proof.md#two-estimates-for-random-representatives) for arbitrary row sets, prior to any choice of protocol. Here are the details. For a fixed $A$ let $W$ be the vertices whose representatives belong to $A$, $`X=|W|/n`$ and $Y$ the fraction of centers missing $W$. Then $`\mathbb E X\ge f(A)/2`$ by the maximum group size $2h/n$. For each realization,

```math
XY\le e^{-r^2/d}=e^{-m}.
```

This holds when $W$ is empty. Otherwise the distance from a uniform center to $W$ changes by at most one per bit. If its mean is $a$, the [bounded differences inequality](https://arxiv.org/pdf/1212.5796v1#page=2) applied to the distance and its negative bounds $X$ by $`e^{-2a^2/d}`$ and $Y$ by $`e^{-2\max\{r-a,0\}^2/d}`$. The two squared deviations sum to at least $`r^2/2`$.

For a fixed ball $B$, let $L$ indicate it misses $W$, and $`L_v`$ indicate that $`B\setminus\{v\}`$ misses $W$. Then $`L\le L_v`$ and $`L_v`$ is independent of membership of $v$ in $W$. Consequently

```math
\mathbb E|W|\cdot\mathbb E L
\le\sum_v\mathbb E[\mathbf1\{v\in W\}L_v]
=\mathbb E[|W|L]+\Pr(|B\cap W|=1).
```

On a missed ball all of $W$ contributes. Otherwise only a unique hit can contribute. Averaging over centers and dividing by $n$ gives $`(\mathbb E X)(\mathbb E Y)\le\mathbb E[XY]+1/n`$. Hence

```math
f(A)\Pr(T\cap A=\varnothing)=f(A)\mathbb E Y
\le 2(e^{-m}+1/n)\le e^{1-m}.
```

Indeed $`n\ge4e^m`$ for $`m\ge2`$ since $`m^3\ge2m+2`$ and $`e\lt4`$. Thus (2) holds with $`\gamma=e^{m-1}\le n`$, giving the required slack $`s(h)\ge\gamma n`$.

## Charge the supplier once on all rows

Fix the trimmed family above. Take **any** supplier map and let $F$ be one cell, the words giving a particular private message. For each table index $i$ put $`A_i=\{u:\exists x\in F,\ x_u=i\}`$. For every request $S$, the report length $Q$ satisfies

```math
Q\ge |\{i:S\cap A_i\ne\varnothing\}|.
\qquad (5)
```

Vary the table bits on these indices and fix the others to zero. For any two distinct assignments choose a differing index, a witnessing row in $S$ and a witnessing word in $F$. Use that same word under both tables. All the reader's side information agrees. Choosing that row must distinguish the tables, so the two reports differ. This proves (5) even though different indices may need different witnessing words.

For batches take a cell with at least $`h!/2^h`$ permutations of the $h$ indices. A permutation is determined by the inverse row of each index, which belongs to $`A_i`$. Put $`f_i=f(A_i)`$. Ignoring distinctness of these inverse rows gives

```math
h^h\prod_i f_i\ge h!/2^h,\qquad
0\lt f_i\le1,\qquad
\sum_i\ln(1/f_i)\le h(1+\ln2).
\qquad (6)
```

Here $`h!\ge(h/e)^h`$. This counts permutations on all rows, including those removed from slots. Average (5) over the $h$ slots, using the trivial zero bound on any empty slots. Applying (4) to every $`A_i`$ and summing (6) gives

```math
h-Q_B\le \frac1h\sum_i M'(A_i)
\le h\frac{\ln4+1+\ln2}{\ln\gamma},
\qquad
1-\frac{1+\ln8}{m-1}\le\frac{Q_B}{h}\le1 .
\qquad (7)
```

The upper bound sends the table. Every supplier map has such a cell, and the very same slots work for all of them.

## Restrict the pair code

In the pair problem a largest cell contains at least $`(h/2)^h`$ words. The singletons and (5) bound each row's number of possible indices by $`Q_P`$, so $`Q_P^h\ge(h/2)^h`$. For the upper bound, each surviving pair lies in distinct groups at distance at most $2r$. These pairs and all singletons are covered by the [fixed public code in sb-cap, equation (7)](https://github.com/amcnamara/research-complexity/blob/2cf8e7afed11907534737dc813e78786ed2c3e37/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-cap/proof.md#one-common-report-code-for-the-pairs). Its proof uses only the balanced groups, $`n\le h`$ and the displayed cube parameters. Restrict the requests of that code, keeping the full word, table and message lengths.

For clarity, the code groups rows by the projection of their vertex onto $`k=\lceil\log_2 m\rceil`$ uniform distinct coordinates. Each block has at most $2h/m$ rows and each pair splits with probability at most $2k/m$. Use independent partitions per index, marking each block with probability $`p=1/2+4(\ln h)/h`$ independently. A row's list contains indices marking its block. For a fixed word force its required marks, at most $h$ given the partitions. The original probability of covering the word and respecting the caps below is at least $`p^h`$ times the forced probability of respecting them, integrating over the original partition law.

In the forced experiment a pair's list union is a sum of independent column indicators. In each column its mean is bounded by $p$ plus the split probability and the probability that the column's letter appears in the first row's block. Summed over columns the latter probabilities give the expected number of distinct letters in one random block containing that row, at most $2h/m$. This uses identical marginal partition laws across columns. Treat singletons as repeated pairs. Bounded differences gives failure probability at most $`h^{-4}`$ per demand at cap

```math
D=\left\lceil h\left(p+\frac{2k+2}{m}\right)+\sqrt{2h\ln h}\right\rceil .
```

There are at most $`h^2`$ demands. Draw $`2^h`$ independent list systems and discard any violating a cap. The probability that some word is uncovered is at most $`h^h\exp(-(2p)^h/2)\lt1`$ eventually, since $`(2p)^h\ge h^4`$ by $`\ln(1+t)\ge t/2`$ for $`0\le t\le1`$. Fix a successful collection. The supplier names the first covering system using $h$ private bits.

For $`a=\lceil\log_2(1+h\ln3)\rceil`$, among $`2^{D+a}`$ independent uniform binary tables the probability that any partial assignment on at most $D$ indices lacks a match is at most $`3^h\exp(-2^a)\lt1`$. Fix a successful list. The observer names a table agreeing on the entire requested list union. From this name and its own entries the reader can answer any post-report choice, with a single decoder across all supplier messages. Thus

```math
\frac12\le\frac{Q_P}{h}\le\frac{D+a}{h}
\le\frac12+\frac{2k+2}{m}
+O\left(\sqrt{\frac{\ln h}{h}}\right).
\qquad (8)
```

Equations (7) and (8) prove (1). All random choices serve only to establish existence. The full-table upper bound and the singleton lower bound make the difference $`h/2-o(h)`$ asymptotically maximal.
