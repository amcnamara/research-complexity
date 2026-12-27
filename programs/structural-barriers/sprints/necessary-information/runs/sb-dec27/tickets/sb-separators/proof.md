# Large treewidth can coexist with a cheap second request

**Candidate counterexample for reuse.** For every $`h\ge2`$ put $`n=\lceil\log_2 h\rceil`$. Take the binary expansions of length $n$ of the numbers from $0$ through $h-1$. Join distinct words at Hamming distance at most $`r=\lceil 8\sqrt n\rceil`$. This public, connected graph $`G_h`$ satisfies

```math
\mathop{\mathrm{tw}}(G_h)+1\ge h/6,\qquad
\frac h2\le Q(G_h)\le \frac h2+O\left(\frac{h\log n}{\sqrt n}\right)
\quad(h\to\infty).
```

Connectivity follows by changing ones to zeros. Sublinear treewidth still suffices for sublinear excess on every graph. Its necessity in the [bounded-degree result](https://github.com/amcnamara/research-complexity/blob/7f5b5f22e3b90c30f0d1876357830d02d11e1701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-neighbors/result.md#relation-to-existing-decompositions) therefore depends on restricting the graph family.

## Exact model and the price of a union

A supplier sees any word $`x\in[h]^h`$ and privately sends the observer $h$ bits before the row addresses are known. The observer sees that message, a completely arbitrary binary table $`V\in\{0,1\}^h`$ and an ordered pair $`(u,v)`$ of equal rows or adjacent rows in either order. The reader gets only the observer's report, the pair and $`(x_u,x_v)`$. It may select either table entry after the report. All codes are public, deterministic and exact, with fixed lengths and free local computation. Minimize the report length $Q(G)$ over all such codes.

For each nonempty first-message cell $F$ write $`S_u=\{x_u:x\in F\}`$. For a legal pair the observer must distinguish all assignments on $`S_u\cup S_v`$. Given an index where two assignments differ, use one witnessing word from $F$ on both inputs and select the corresponding entry. Thus the largest union size $D$ over cells and legal pairs is a lower bound for that partition. Some cell has at least $`(h/2)^h`$ words and at most $`\prod_u|S_u|`$. Equal requests alone therefore force $`Q(G)\ge h/2`$.

A common decoder costs at most $`D+c_h`$ bits with $`c_h=\lceil\log_2(1+h\ln 3)\rceil`$. Draw $`2^{D+c_h}`$ independent uniform full tables. Each partial assignment on at most $D$ indices has miss probability at most $`\exp(-2^{c_h})`$. There are at most $`3^h`$ such assignments, so fix a list missing none. The observer names a table agreeing on the entire union. The reader uses its actual index in that table. This [decoder argument](https://github.com/amcnamara/research-complexity/blob/7f5b5f22e3b90c30f0d1876357830d02d11e1701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-neighbors/proof.md#reduction-to-unions) charges no cell identifier to the reader.

## A distribution on row partitions suffices

Allow $z=o(h)$ exceptional rows in a fixed set $Z$. On the other rows suppose a random partition has blocks of size at most $b$. For **each** edge outside $Z$ suppose the probability its ends are in different blocks is at most $`\eta`$. A block need not induce a connected graph. For all sufficiently large $h$ set

```math
\begin{aligned}
\gamma &= \frac{z\ln(h/z)+\ln(2(1+h\ln h))}{h-z},
& p &= 1/2+\gamma, \\[0pt]
t &= \sqrt{h\ln(2h)},
& M &= \lceil hp+b+h\eta+t\rceil .
\end{aligned}
```

Use zero for the first numerator term at $z=0$. Here $`\gamma=o(1)`$, so eventually $`p\le1`$ and $`z\le M`$. We claim

```math
Q(G)\le M+z+c_h.\qquad (1)
```

**One random box.** For each table index $i$ independently sample a fresh partition from the same law. Independently mark each of its blocks with probability $p$. Put $i$ on the list of every row in each marked block. For every exceptional row independently draw a uniform $z$-subset of the alphabet as its whole list. The box is the product of these lists. Call it good if every legal pair outside $Z$, including equal rows, has list union of size at most $M$. Then every pair in the **original** graph costs at most $`M+z`$ indices, since two exceptional rows need at most $`2z\le M+z`$.

**Test an arbitrary fixed word.** For each $i$ let $`W_i=\{w\notin Z:x_w=i\}`$. If $`a_i`$ blocks of its partition meet $`W_i`$, require those blocks to be marked. Also require $`|W_i|-a_i`$ independent auxiliary coins of bias $p$ to succeed. These extra coins only define a subevent for the proof. They never affect a list. Require every exceptional row to contain its letter too. The event $`E_x`$ implies coverage and has probability, even given all the partitions,

```math
P=p^{h-z}(z/h)^z.
```

The last factor is one when $z=0$. Indeed the exponent contributed at index $i$ is always $`|W_i|`$. Consequently, conditional on $`E_x`$, the partitions retain their original joint law, all required marks are present, and all other marks retain their independent biases given the partitions. The data for different indices outside $Z$ remain independent. Conditioning directly on coverage could favor partitions that group repeated occurrences together.

**Charge a pair.** Fix a legal $`(u,v)`$ outside $Z$. For one draw $`\pi`$ write $B$ for its block containing $u$ and $`x(B)`$ for the set of letters used there. Conditional on $`E_x`$ and on using $`\pi`$ at index $i$, let $`a(i,\pi)`$ be the probability that $i$ lies on at least one of these two lists. If $`v\in B`$ and $`i\notin x(B)`$, only one unforced mark matters and this probability is $p$. Otherwise bound it by one. Hence

```math
a(i,\pi)\le p+\mathbf{1}_{v\notin B}+\mathbf{1}_{i\in x(B)}.
```

The same partition law occurs in each marginal. Summing the expectations can therefore use a **single integration variable** $`\pi`$, even though the actual partitions are independent. For the union size $U$ this gives

```math
\mathbb E[U\mid E_x]
=\mathbb E_{\pi}\sum_{i=1}^h a(i,\pi)
\le hp+h\Pr_{\pi}(v\notin B)+\mathbb E_{\pi}|x(B)|
\le hp+h\eta+b .
\qquad (2)
```

Here $`|x(B)|\le |B|\le b`$ holds for every word. This calculation includes pairs split by some of the draws.

Under the conditioning, $U$ is a sum of $h$ independent indicators. Its probability of exceeding $M$ is at most $`\exp(-2t^2/h)=1/(4h^2)`$. Indeed the log moment generating function of a centered indicator and its first derivative vanish at zero, and its second derivative is a Bernoulli variance under exponential tilting, at most $1/4$. Integrate twice, sum over indices and apply exponential Markov at $`4t/h`$. A union bound over at most $`h^2`$ ordered pairs shows that a box is good and covers the fixed word with probability at least $`P/2`$.

**Fix one code for all inputs.** Draw $`2^h`$ independent boxes and discard all bad boxes. Since $`\ln(1+2\gamma)\ge\gamma`$ for $`0\le\gamma\le1/2`$,

```math
\ln(2^h P/2)
=(h-z)\ln(1+2\gamma)+z\ln 2-z\ln(h/z)-\ln 2
\ge\ln(1+h\ln h).
```

The chance of any word missing all retained boxes is at most $`h^h\exp(-2^h P/2)\le e^{-1}`$. Fix a successful family. The supplier sends the first covering box's number in $h$ bits. Each cell projects into the corresponding lists. Applying the common decoder proves (1). No coins, side information or exceptional inputs remain in the code.

## Apply the bound to the powered cube

Use $z=0$. Sample $`k=\lceil\log_2 n\rceil`$ different coordinates uniformly and partition by agreement on them. Even after truncation to $h$ vertices, every block has size at most $`b=2^{n-k}\le 2h/n`$. A particular edge differs in at most $r$ coordinates, each sampled with probability $k/n$. Thus $`\eta=kr/n`$ suffices. Equation (1) gives the claimed report bound since $`h\gamma=O(\ln h)`$. Each index can use a different set of coordinates. A single partition shared across the table would leave some edges split at every index.

**Large separators.** Suppose there is a partition into $A,B,S$ with no edge between $A$ and $B$, with $`|A|,|B|\le2h/3`$ and $`|S|\lt h/6`$. Both $A$ and $B$ have more than $h/6$ vertices. Each therefore has uniform measure greater than $1/12$ in the full cube of size $`2^n`$.

Let $f$ be Hamming distance to $A$ on the full cube. For independent uniform vertices $X,Y$,

```math
\mathop{\mathrm{Var}} f(X)
=\tfrac12\mathbb E[(f(X)-f(Y))^2]
\gt \frac{r^2}{144}\ge\frac{64n}{144}.
```

Use both orders with one vertex in $A$ and the other in $B$. Their values are zero and greater than $r$. But revealing the $n$ bits of $X$ successively gives a martingale of conditional expectations with increments of magnitude at most $1/2$. Given any prefix, the two next conditional means differ by at most one by matching suffixes, and the previous mean is their midpoint. The increments have conditional mean zero, so their cross terms vanish in expectation. This bounds the variance by $n/4$, a contradiction.

By [Böttcher, Pruessmann, Taraz and Würfl, v1, 16 October 2009, Definition 2 and Theorem 4](https://arxiv.org/pdf/0910.3014v1#page=3), every graph has separation number at most its treewidth plus one. Thus $`\mathop{\mathrm{tw}}(G_h)+1\ge h/6`$. For completeness, in a tree decomposition assign each vertex to a bag containing it. Move along the tree toward a branch holding more than half the assignments until there is none. Removing the current bag leaves vertices confined to individual branches by the connected bag condition, with no edges across branches. Each branch has at most half the vertices. Use a branch of size at least $h/3$ as one side if available. Otherwise combine branches until first reaching $h/3$ or exhausting them. Both sides have size at most $2h/3$.

## Which direction survives

For arbitrary graphs let $`w=\mathop{\mathrm{tw}}(G)+1=o(h)`$. Recursively remove a balanced bag from each remaining part of size $`m\gt T=\sqrt{hw}`$. Restricting the original decomposition to a part preserves the width bound. Charge each of its vertices $w/m$ for that split. Along any path the charges grow by a factor at least $3/2$, so their sum is at most $`3w/T`$. The removed set $Z$ has size at most $`3hw/T=o(h)`$. The remaining components form a deterministic partition with $`b\le T=o(h)`$ and $`\eta=0`$. Equation (1) gives $`Q=h/2+o(h)`$ without any degree assumption.

A star has treewidth one. Deleting its center gives $z=b=1$ and $`\eta=0`$. Even $`Q\le h/2+O(\log h)`$ follows here by the [fixed-size component cover](https://github.com/amcnamara/research-complexity/blob/7f5b5f22e3b90c30f0d1876357830d02d11e1701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-neighbors/proof.md#sufficiency-including-the-removed-edges). Deleting edges to leave a largest component of size $s$ requires exactly $h-s$ deletions. For the powered cube even vertex removal to reach sublinear components costs linearly many vertices, by grouping those components into two sides as above. The second request is cheap in both cases.
