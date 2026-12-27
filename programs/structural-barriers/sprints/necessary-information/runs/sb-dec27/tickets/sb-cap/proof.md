# An arbitrarily slow batch cap permits the full asymptotic gap

**Candidate theorem.** For every integer-valued $`s(h)\to\infty`$, there are public request families on every sufficiently large number $h$ of rows, containing the singletons and with maximum size at most $s(h)$, for which

```math
Q_B=h-o(h),\qquad Q_P=h/2+o(h).
\qquad (1)
```

Here $`Q_B`$ is the optimal report for the family. For $`Q_P`$ keep the singletons and allow all pairs that occur together in some request. Optimize the codes separately. In particular the requested absolute constant can be $c=1/4$ for all sufficiently large $h$.

Use the [exact protocol of sb-balls](https://github.com/amcnamara/research-complexity/blob/5d08a0253e7e2f355b3fb19efe2abe6574af1c5a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-balls/proof.md). The supplier privately sends $h$ bits about an arbitrary $`x\in[h]^h`$ before the request. The observer sees that message, a request $S$ and one arbitrary binary table $`V\in\{0,1\}^h`$. The reader gets $S$, the addressed entries $`(x_u)_{u\in S}`$ and one report. It can then choose any $`u\in S`$ and must output $`V_{x_u}`$. Messages have fixed lengths, all maps are public and deterministic, answers are exact and local work is free.

## Replicate the vertices

Take $m$ to be the largest positive integer with $`2^{m^3}\le\min\{s(h),h\}`$. This exists eventually and tends to infinity without any monotonicity hypothesis on $s$. Put

```math
d=m^3,\qquad r=m^2,\qquad C=\{0,1\}^d,\qquad n=|C|=2^d.
```

For each vertex $v$ assign a nonempty group $`R_v`$ of rows, partitioning all $h$ rows as evenly as possible. In particular $`|R_v|\le\lceil h/n\rceil\le2h/n`$. A **transversal** selects one row from each group. For every closed Hamming ball $`B_c`$ of radius $r$ centered at $`c\in C`$, allow every choice of one row from each group indexed by $`B_c`$. Also allow all singletons. Every batch has size at most $`n\le s(h)`$.

Two distinct rows can occur together precisely when their vertices differ and have distance at most $2r$. Indeed, necessity follows from the selection rule and the triangle inequality. For sufficiency, center a ball at a midpoint of a shortest path and complete the two representatives arbitrarily. In particular the pair family excludes different rows in a single group.

## The global supplier cell

In any supplier cell $F$ let $`P_u=\{x_u:x\in F\}`$ and $`A_i=\{u:i\in P_u\}`$. Every allowed request satisfies

```math
\left|\bigcup_{u\in S}P_u\right|\le Q,
\qquad (2)
```

where $Q$ is that protocol's report length. Extend assignments on this union by zeros elsewhere in the table. Any two different assignments disagree at an index witnessed by one row and one word in $F$. Use that same word for the two assignments. The reader's side information is identical, and selecting the witnessing row forces different outputs. Thus the reports must distinguish all assignments on the union.

For the batch problem, choose a cell containing at least $`h!/2^h`$ permutation words. A permutation assigns each letter $i$ a distinct inverse row in $`A_i`$. Ignoring distinctness only enlarges the count. With $`f_i=|A_i|/h`$ we obtain

```math
0\lt f_i\le1,\qquad
h^h\prod_i f_i\ge h!/2^h,\qquad
\sum_i\ln(1/f_i)\le h(1+\ln2).
\qquad (3)
```

The last inequality uses $`h!\ge(h/e)^h`$. This pays for the full private message once on the full word. A restriction to a single transversal would still have $h$ supplier bits for only $n$ rows.

## Two estimates for random representatives

Independently choose $`U_v`$ uniformly from $`R_v`$ for each $v$. Use the **same** transversal for all centers and all indices. Fix an index $i$ for now. Write

```math
A=\{v:U_v\in A_i\},\qquad
X=|A|/n,\qquad
Y=\frac1n\sum_{c\in C}\mathbf 1\{A\cap B_c=\varnothing\}.
```

The group sizes give $`\mathbb E X=n^{-1}\sum_v |A_i\cap R_v|/|R_v|\ge f_i/2`$. We need to control $`p_i=\mathbb E Y`$, the probability of missing this index for a random transversal and independent uniform center.

**Distance on the cube.** For every realized $A$, including the empty set,

```math
XY\le e^{-r^2/d}=e^{-m}.
\qquad (4)
```

When $A$ is nonempty, let $D$ be the distance from a fresh uniform vertex to $A$. Then $`X=\Pr(D=0)`$ and $`Y=\Pr(D\gt r)`$ for this fixed $A$. The distance changes by at most one per bit. By the [bounded differences inequality](https://arxiv.org/pdf/1212.5796v1#page=2), writing $`a=\mathbb E D`$,

```math
X\le e^{-2a^2/d},\qquad Y\le e^{-2\max\{r-a,0\}^2/d}.
```

Indeed, exposing the independent fair bits in turn gives successive conditional mean changes of the form $`\pm b/2`$ with equal chances and $`|b|\le1`$ by pairing the remaining suffixes. Thus the conditional exponential moment at $t$ is at most $`\cosh(t/2)\le e^{t^2/8}`$ by the power series. Iterating and optimizing exponential Markov gives both tails. Now $`a^2+\max\{r-a,0\}^2\ge r^2/2`$, proving (4).

**Cost of dependence.** The density and the fraction of missed centers depend on the same choices. Nevertheless

```math
(\mathbb E X)(\mathbb E Y)\le\mathbb E[XY]+1/n .
\qquad (5)
```

For one ball $B$ let $M$ indicate that it misses $A$. Write $`I_v=\mathbf 1\{v\in A\}`$ and let $`M_v`$ indicate that $`B\setminus\{v\}`$ misses $A$. Since $`M\le M_v`$ and $`I_v`$ is independent of $`M_v`$,

```math
\mathbb E|A|\cdot\mathbb E M
\le \sum_v \mathbb E[I_v M_v]
=\mathbb E[|A|M]+\Pr(|A\cap B|=1).
```

For the equality, when $B$ is missed every selected vertex contributes. With one hit only the unique hit contributes. With more hits no vertex contributes. Divide by $n$ and average over all centers to get (5). No estimate on the number of different transversals is needed.

## Almost the entire table is necessary

For $`m\ge2`$, $`n=2^{m^3}\ge4e^m`$ since $`m^3\ge2m+2`$ and $`e\lt4`$. Combining (4) and (5) gives

```math
f_i p_i\le 2(e^{-m}+1/n)\le e^{1-m}.
```

If $`p_i\gt0`$, take logs and multiply by $`p_i`$. Since $`p_i\le1`$ and $`p_i\ln(1/p_i)\le1-p_i`$,

```math
(m-1)p_i\le p_i\ln(1/f_i)+p_i\ln(1/p_i)
\le\ln(1/f_i)+1-p_i .
```

Thus $`mp_i\le1+\ln(1/f_i)`$ also for $`p_i=0`$. For every center and transversal the resulting request is permitted. Its union in (2) contains precisely the indices hit by the selected rows. Averaging (2) and using (3) yields

```math
Q_B\ge h-\sum_i p_i\ge
h\left(1-\frac{2+\ln2}{m}\right).
\qquad (6)
```

The report can always send the $h$-bit table. This proves the batch assertion without any assumption of independence among different indices.

## One common report code for the pairs

Singletons force $`Q_P\ge h/2`$ since some cell contains at least $`(h/2)^h`$ words, while (2) bounds its product of projection sizes by $`Q_P^h`$. For the upper bound specialize the [random partition code](https://github.com/amcnamara/research-complexity/blob/5cdf4f4f0da97c991fefea627ad780dbf0b62a26/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partitions/proof.md#reverse-direction-and-one-common-decoder) to the replicated cube, as follows.

Let $`k=\lceil\log_2 m\rceil`$ and group rows by their vertex's restriction to a uniformly random $k$-set of coordinates. Every block contains at most $`b=(n/2^k)\lceil h/n\rceil\le2h/m`$ rows. A permissible pair is separated with probability at most $`\eta=2rk/d=2k/m`$, by a union bound over differing coordinates. Include singletons as repeated pairs.

**Random product of lists.** For each table index $i$ draw a fresh such partition. Independently mark each block in this column with probability $`p=1/2+4(\ln h)/h`$, eventually below one. Give a row $u$ the list of indices for which its block is marked. The product of these lists is one candidate supplier box.

Fix an arbitrary word $x$. In each column $i$ force a mark on every block containing some row $u$ with $`x_u=i`$. Leave all other marks random and keep the original partition law. Given the partitions, this produces the original law conditioned on those required marks. There are at most $h$ distinct requirements, so that conditioning event has probability at least $`p^h`$, including when letters repeat. Consequently the original probability of covering $x$ and satisfying all list caps below is at least $`p^h`$ times the probability of the caps in the forced experiment.

For a legal pair $u,v$ the list union has one independent indicator per column in the forced experiment. Its mean in column $i$ is at most $p$ plus the probability of separation and the probability that $i$ occurs in $x$ within the block of $u$. These bounds include forced marks due to rows outside the pair. Summing the last probabilities gives at most $b$. Indeed the partition law is the same in every column, so the sum is the expected number of distinct entries on $u$'s block in one partition. Thus the total mean is at most $`h(p+\eta)+b`$. Use the cap

```math
D=\left\lceil h(p+\eta)+b+\sqrt{2h\ln h}\right\rceil .
```

Bounded differences on the $h$ independent column indicators gives violation probability at most $`h^{-4}`$ per pair. At most $`h^2`$ demands must be checked. Under the original law the probability of covering $x$ and obeying all caps is therefore at least $`p^h/2`$ eventually.

**Fix the public code.** Draw $`2^h`$ independent boxes. Discard any violating a cap. The probability some word lacks a retained box is at most $`h^h\exp(-(2p)^h/2)\lt1`$ eventually because $`(2p)^h\ge h^4`$ by $`\ln(1+t)\ge t/2`$ for $`0\le t\le1`$. The supplier names the first covering box in a fixed successful collection, using $h$ private bits.

For $`a=\lceil\log_2(1+h\ln3)\rceil`$, take $`2^{D+a}`$ uniform independent binary tables. Any prescribed partial assignment on at most $D$ indices is missed with probability at most $`\exp(-2^a)`$. There are at most $`3^h`$ partial assignments. Fix a list missing none. The observer sends the number of the first table agreeing with $V$ on the entire requested list union. The reader looks up the selected row's actual entry in that table. The same decoder works for all boxes and requests. This proves

```math
\frac12\le\frac{Q_P}{h}\le\frac{D+a}{h}
\le\frac12+\frac{2k+2}{m}
+O\left(\sqrt{\frac{\ln h}{h}}\right).
\qquad (7)
```

Since $`m\to\infty`$, equations (6) and (7) give (1) on the original row counts. The gap is asymptotically maximal by the full-table upper bound and the singleton lower bound.
