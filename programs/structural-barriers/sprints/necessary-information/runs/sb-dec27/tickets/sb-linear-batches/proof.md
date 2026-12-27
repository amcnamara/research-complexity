# The maximal report gap on a regular linear hypergraph

**Candidate theorem.** For every integer-valued $`s(h)\to\infty`$, on every sufficiently large number $h$ of rows, there exists a family with all singletons and **exactly** $h$ distinct nonsingletons. There is one integer $`D=D(h)\le s(h)`$ tending to infinity such that each nonsingleton has size $D$ and every row belongs to exactly $D$ nonsingletons. Each pair of distinct rows belongs to at most one request. In the [exact batch model](https://github.com/amcnamara/research-complexity/blob/3ee9cf69d2f3ffdce9d34ee802b524d5fd1e154f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sparse-batches/proof.md) the optimal report costs satisfy

```math
Q_B=h-o(h),\qquad Q_P=h/2+o(h).
\qquad (1)
```

The supplier privately sends $h$ bits about an arbitrary $`x\in[h]^h`$ before demand. The observer knows that message, the request $S$ and one arbitrary binary table $`V\in\{0,1\}^h`$. The reader receives $S$, $`(x_u)_{u\in S}`$ and the report. It then chooses any $`u\in S`$ and must output $`V_{x_u}`$. Messages have fixed lengths. Public deterministic maps and local computation are free. Optimize separately over all exact codes for the full family and for the family of all co-occurring pairs and singletons.

View the nonsingletons as slots on the left of a bipartite incidence graph and the rows as vertices on the right. A slot requests its neighbors. A repeated pair is exactly a four-cycle. In a graph without four-cycles, two slots of degree at least two cannot have identical neighborhoods.

## A regular lift

Choose the largest positive integer $m$ such that

```math
n=2^{m^3}\le s(h),\qquad n^8\le h.
```

Eventually $`m\ge2`$ and $`m\to\infty`$, without monotonicity of $s$. Put $`d=m^3`$ and $`r=m^2`$. On each side of a base graph take the binary cube of dimension $d$. Join a center $c$ to every vertex in its closed Hamming ball $`B_c`$ of radius $r$. Both sides have degree

```math
D=\sum_{j=0}^r\binom dj,\qquad d+1\le D\le n .
```

Use equal fibers on a core of size $H$ per side, reserving $t$ vertices per side for the remainder. Set

```math
N=\lfloor h/n\rfloor-2n^2,\qquad H=nN,\qquad
t=h-H=2n^3+(h\bmod n).
\qquad (2)
```

In particular $`2D^3\le t\lt3n^3`$ and $`N\ge n^7-2n^2\gt2(D+D^3)`$. Make $N$ copies of each vertex. For each base edge $cv$ choose independently a uniform bijection from the $N$ copies of $c$ to the $N$ copies of $v$, and take its matching edges. This is a random lift. Every lifted vertex has degree $D$. A slot takes just one row per neighboring base vertex, so any two rows together in a core slot project to vertices at distance at most $2r$.

## Simultaneous control without replacement

Fix a subset $A$ of the $H$ core rows. Write $`f_0=|A|/H`$, let $`z_v`$ be the fraction of the fiber at $v$ belonging to $A$, and set

```math
p_c=\prod_{v\in B_c}(1-z_v),\qquad
\bar p=\frac1n\sum_c p_c,\qquad \gamma=e^{m-1}.
```

One slot above $c$ misses $A$ with probability $`p_c`$. The [single-request estimate of sb-sparse-batches](https://github.com/amcnamara/research-complexity/blob/3ee9cf69d2f3ffdce9d34ee802b524d5fd1e154f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sparse-batches/proof.md#a-distribution-whose-pairs-remain-cheap) applies with equal groups, giving

```math
\gamma f_0\bar p\le1 .
\qquad (3)
```

Here is a derivation to make explicit which randomness this uses. Independently select one row in each vertex fiber, and let $W$ be the set of vertices whose chosen row is in $A$. Let $`X=|W|/n`$ and let $Y$ be the fraction of centers whose ball avoids $W$. Then $`\mathbb E X=f_0`$ and $`\mathbb E Y=\bar p`$. For nonempty fixed $W$, distance to $W$ from a uniform cube vertex has mean $a$ and changes by at most one per bit. [Bounded differences](https://arxiv.org/pdf/1212.5796v1#page=2) on the distance and its negative gives

```math
XY\le\exp\left(-2(a^2+\max\{r-a,0\}^2)/d\right)\le e^{-r^2/d}=e^{-m}.
```

The last bound also holds for empty $W$. For any ball $B$ let $L$ indicate avoidance and $`L_v`$ indicate avoidance of $`B\setminus\{v\}`$. Since $`L\le L_v`$ and membership of $v$ in $W$ is independent of $`L_v`$,

```math
\mathbb E|W|\cdot\mathbb E L
\le\sum_v\mathbb E[\mathbf1\{v\in W\}L_v]
=\mathbb E[|W|L]+\Pr(|B\cap W|=1).
```

Only a unique hit can contribute on a ball that is hit. Average over centers and divide by $n$. Thus $`f_0\bar p\le e^{-m}+1/n\le e^{1-m}`$, since $`n\ge e^m`$ for $`m\ge2`$.

Now let $`I_j`$ indicate that actual lifted slot $j$ misses $A$. For any fixed collection $J$ of slots let $`b_c`$ count those above center $c$. In matching $cv$ these specified slots must avoid all $`Nz_v`$ forbidden rows. Their images are sampled without replacement. The probability is zero if too few rows remain, and otherwise it is

```math
\prod_{a=0}^{b_c-1}\frac{N(1-z_v)-a}{N-a}\le(1-z_v)^{b_c}.
```

Empty products are one. Independence of the different matchings gives

```math
\mathbb E\prod_{j\in J} I_j\le\prod_c p_c^{b_c}.
\qquad (4)
```

Let $`M(A)=\sum_j I_j`$. Expand the product on the left below over all subsets $J$. Every coefficient is nonnegative, so (4), arithmetic-geometric mean and (3) imply

```math
\begin{aligned}
\mathbb E(1+\gamma f_0)^{M(A)}
&=\mathbb E\prod_j(1+\gamma f_0 I_j)\\[0pt]
&\le\prod_c(1+\gamma f_0 p_c)^N
\le(1+\gamma f_0\bar p)^H\le2^H.
\end{aligned}
\qquad (5)
```

In particular the sum $P$ of these powers over all $`2^H`$ core supports has expectation at most $`4^H`$. This is one random variable for the whole lift, so the eventual supplier may adapt to the family.

## Eliminate repeated pairs

Let $C$ count undirected four-cycles of the lift. Every such cycle projects to a base four-cycle. Indeed, two slots sharing a row must project to different centers by the bijection condition. Likewise two rows in one slot have different projections. For a fixed base cycle, fix its starting center and orientation. From each of its $N$ copies, following the four matchings returns to that copy with probability $1/N$, since the last matching is independent and uniform. Each lifted cycle above it is counted once. Thus $`\mathbb E C\le\binom n2^2\le n^4`$.

Choose a lift with $`P/4^H+C/n^4\le2`$, possible by averaging. In particular

```math
P\le2\cdot4^H,\qquad C\le2n^4 .
\qquad (6)
```

For an edge $xy$ on a four-cycle, with $x$ a slot and $y$ a row, choose another edge $`x'y'`$ in the **same base matching**. Exclude candidates with an old walk of length one or three from $x$ to $`y'`$ or from $`x'`$ to $y$. At each of $x,y$ at most $`D+D^3`$ endpoints are reachable by such walks. Each endpoint excludes at most one matching edge. By (2) a candidate remains, and it differs from $xy$ since $xy$ itself was excluded.

Replace the two edges by $`xy'`$ and $`x'y`$. The matching remains a bijection. A four-cycle using just one new edge would require an excluded old three-step walk between its endpoints. A four-cycle using both would require both removed edges. Therefore the switch creates no four-cycle and destroys at least the chosen cycle. The same argument applies after every switch. At most $`2n^4`$ switches suffice, touching at most $`4n^4`$ slots. For **every** support its core miss count can increase by at most this many, even if the repairs depend on the entire lift.

## Fill every remainder

On $t$ fresh rows indexed by residues modulo $t$ take as slots all $t$ cyclic translates of the set

```math
\{a_i=i+D i^2:0\le i\lt D\}.
```

All marks lie in $`[0,D^3)`$. Positive differences are unique, since $`a_j-a_i`$ for $`j\gt i`$ determines $`j-i`$ by reduction modulo $D$, then $`j+i`$ by division using $`a_j-a_i=(j-i)(1+D(j+i))`$. As $`t\ge2D^3`$, all ordered nonzero differences remain distinct modulo $t$. Thus an ordered pair determines its two marks and its translate. Each row is in exactly $D$ translates, one per mark. This component has no four-cycle and no edges to the core.

Together the two components have $h$ vertices on each side, degree $D$ everywhere and no four-cycles. The $h$ slots therefore give $h$ distinct nonsingleton sets. Adjoin all $h$ singletons.

## Charge the full supplier budget

For any nonempty set $A$ of the $h$ rows, put $`f=|A|/h`$ and let $`A_0`$ be its core part. Write $`f_0=|A_0|/H`$. Since $`\gamma\le n`$, (2) implies $`\gamma t/h\le1`$, so

```math
\gamma f\le 1+\gamma f_0,\qquad
(\gamma f)^{M(A_0)}\le(1+\gamma f_0)^{M(A_0)}\le2\cdot4^H.
```

Here $M$ still counts misses **before** repair. The inequalities include $`A_0=\varnothing`$. Let $`M_*(A)`$ count final nonsingleton misses. With $`E=4n^4+t`$ we have $`M_*(A)\le M(A_0)+E`$. Take logs of the preceding power inequality and use $`M(A_0)\le h`$ and $`\ln(1/f)\ge0`$. This yields

```math
(\ln\gamma)M_*(A)
\le h\ln4+\ln2+h\ln(1/f)+E\ln\gamma .
\qquad (7)
```

Fix any supplier map. In the cell $F$ of words giving one private message, let $`A_i=\{u:\exists x\in F,\ x_u=i\}`$. The report length $Q$ must be at least the number of these supports hit by each allowed request. Indeed, vary the table bits on all hit indices, fixing the rest. Two distinct assignments differ at an index witnessed by some row of the request and some word in the cell. Use this same word with the two tables. The reader has identical side information and can choose that row, so the reports must distinguish the assignments.

Take a cell containing at least $`h!/2^h`$ permutation words on all $h$ rows. Each inverse permutation selects one row from every $`A_i`$, hence

```math
\prod_i |A_i|\ge h!/2^h,\qquad
\sum_i \ln(h/|A_i|)\le h(1+\ln2)
```

by $`h!\ge(h/e)^h`$. In particular each support is nonempty. Averaging the per-request constraint over the $h$ nonsingletons and summing (7) now gives

```math
h-Q_B\le\frac{1}{h}\sum_i M_*(A_i)
\le\frac{h(1+\ln8)+\ln2}{m-1}+4n^4+t=o(h).
\qquad (8)
```

The supplier's entire budget was counted once on the full permutation word. Sending the full table gives the other bound $`Q_B\le h`$.

## One common decoder for the pairs

The singletons imply $`Q_P\ge h/2`$. A largest supplier cell contains at least $`(h/2)^h`$ words and has at most $`Q_P`$ possible letters at each row by the support argument.

For the upper bound use the [partition code of sb-sparse-batches](https://github.com/amcnamara/research-complexity/blob/3ee9cf69d2f3ffdce9d34ee802b524d5fd1e154f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-sparse-batches/proof.md#restrict-the-pair-code) on all $h$ rows with a modified partition. Choose a uniformly random set of $`k=\lceil\log_2 m\rceil`$ distinct cube coordinates. Group core rows by the projection of their base vertex onto these coordinates and make the whole remainder one additional block. Each block has size at most $`\max\{H/2^k,t\}\le h/m`$. A core pair splits with probability at most $`2rk/d=2k/m`$, even after repairs. A remainder pair never splits.

For completeness draw a fresh independent partition per table index. Mark each block in that column independently with probability $`p=1/2+4(\ln h)/h`$, eventually below one. A row lists those indices for which its block was marked. The product of the lists is one candidate supplier box. Fix a word $x$. Given the partitions, force every mark required to cover $x$ and leave the others random. At most $h$ marks are forced. The original probability of covering $x$ and meeting the caps below is at least $`p^h`$ times the forced probability of meeting the caps under the original partition law.

For each permitted pair, including a singleton treated as a repeated row, its list union in this experiment is a sum of independent column indicators. In column $i$ its mean is at most $p$ plus the split probability and the probability that letter $i$ occurs in the first row's block. Summed over $i$ the last probabilities count the expected number of distinct letters in that block in one partition, since the partition laws agree. This is at most $h/m$. Bounded differences and a union bound over at most $`h^2`$ demands give simultaneous success probability at least $`1-h^{-2}`$ for the cap

```math
L=\left\lceil h\left(p+\frac{2k+1}{m}\right)+\sqrt{2h\ln h}\right\rceil .
```

Draw $`2^h`$ independent boxes and discard those violating a cap. The probability some word lacks a retained box is at most $`h^h\exp(-(2p)^h/2)\lt1`$ eventually, since $`(2p)^h\ge h^4`$ by $`\ln(1+u)\ge u/2`$ for $`0\le u\le1`$. Fix a successful collection. The supplier names the first covering box using $h$ private bits.

For $`b=\lceil\log_2(1+h\ln3)\rceil`$, take $`2^{L+b}`$ independent uniform binary tables. Some partial assignment on at most $L$ indices lacks a match with probability at most $`3^h\exp(-2^b)\lt1`$. Fix a list with no such failure. The observer reports the first table name matching $V$ on the requested list union. The reader can look up the selected entry using that name and its own side information, with no knowledge of the private box. Consequently

```math
\frac12\le\frac{Q_P}{h}\le\frac{L+b}{h}
\le\frac12+\frac{2k+1}{m}+O\left(\sqrt{\frac{\ln h}{h}}\right).
\qquad (9)
```

Equations (8) and (9) prove (1). All random choices are for existence only.
