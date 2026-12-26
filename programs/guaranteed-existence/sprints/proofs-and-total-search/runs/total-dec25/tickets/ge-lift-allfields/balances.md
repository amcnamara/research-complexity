# A single integer identity for all fields

Use exact worst-case two-party communication. A labelled term is a rank-one matrix with a single answer valid **everywhere** on its nonzero support. A partition over a field $K$ is a sum of such terms equal to the all-ones matrix. Let $`\chi_K`$ minimize the number of terms. A scalar times a rectangle indicator is a special term. In a signed unit list each term is a rectangle indicator with weight $1$ or $-1$ and repetitions count. These conventions distinguish number of terms, coefficient bit length and total absolute weight.

We construct one total relation with a polynomial list of rectangles and binary integer weights summing to one. It works over **every field at every size**, including the field whose characteristic is selected after seeing the input length. The large weights are essential even if arbitrary real rank-one terms are allowed, as shown in the subsequent lower bound.

## The logical answer relation

For integers $`r\ge5`$ put

```math
 N=2^r,\qquad m=Nr,\qquad k=40r .
\qquad (1)
```

All logical bits are free. Use the disjoint union of the following answer lists on the product of the three blocks. A valid output is **any one** of the failed tests, specified by block and location. It does not include bit values.

**Local count test.** On a complete bipartite graph with one bit per edge, fix public orders at the sites. A site with incident bits $`e_1,\dots,e_a`$ has private prefix bits $`s_1,\dots,s_{a-1}`$ and boundary values $`s_0=0`$ and $`s_a`$ specified below. Each incidence gives one answer, legal exactly if

```math
 g_j=s_j-s_{j-1}-e_j\ne0 .
\qquad (2)
```

Thus all failures of a given test have the same name. In particular the value $-2$ is a failure even when considering partitions in characteristic two. Validity always uses the Boolean input and the integer rule. This is a prefix encoding as in [Braulov, Filmus and Smal, v1, §2.5](https://arxiv.org/pdf/2612.37676v1#page=7), with the boundary wired into the last update and all bad patterns at an update grouped together.

**Block I.** Take sets of sites $`X_0,\dots,X_m`$ in separate layers. At layer zero use $N+1$ sites, all active. At layer $m$ use $N$ sites, all active. At each intermediate layer take $2N$ sites, each with one activity bit. Write $`x_i`$ for the number active at layer $i$. This notation counts sites, including their activity bits only once no matter how often those bits are read.

For $`0\le i\lt m`$ make a new complete bipartite graph. On the left take $N$ always active sites and one copy of layer $i$. On the right take two copies of layer $i+1$. The copies use the very same activity bits. Graph edges and internal prefixes are fresh in each graph, even between copies. At every site set the terminal boundary to its activity, including the constant one at always active sites. Use (2) everywhere.

Sum (2)'s signed errors on the left minus the right of graph $i$. Internal prefixes telescope and edges cancel. The result and its combination across graphs are

```math
 b_i=N+x_i-2x_{i+1},\qquad
 \sum_{i=0}^{m-1}2^i b_i=(x_0-N)-2^m(x_m-N)=1 .
\qquad (3)
```

This is an integer identity on all assignments, even with any number of inconsistent prefixes. In particular the block is total. It is important that (3) needs no promise about which sites could be matched.

**Block II.** Take a separate complete bipartite graph on $N+1$ rows and $N$ columns. Use (2) with terminal one for rows and a separate free terminal bit per column. Passing would inject the rows into the columns. This block will supply a graph with one designated source and valid sinks.

**Block III.** Take one bit for every interval $`[i,j]\subseteq[1,N]`$. A singleton must be true. Each longer interval must be true if its two immediate subintervals, obtained by removing one endpoint, are both true. Give each interval one label for this implication, including the singleton units. One more label requires the full interval to be false. Passing the implications contradicts the last test. This block will supply a decreasing successor relation.

## Full binary communication inputs

Let $E$ be the aggregate edge count in blocks I and II, $V$ their aggregate number of sites, counting copies separately, and $P=N(N+1)/2$. If $B$ counts logical bits and $F$ labels, then

```math
\begin{aligned}
 E&\le 12mN^2+N(N+1),\\[0pt]
 B&=3E-V+2N(m-1)+N+P\le 40mN^2\le N^5,\\[0pt]
 F&=2E+P+1 .
\end{aligned}
\qquad (4)
```

Each graph contributes its edges plus $`2|E_i|-|V_i|`$ internal prefixes. Only the intermediate activity bits, free column ends and interval bits remain. The $m-2$ interior graphs each have $`12N^2`$ edges, so $`B,F=\Theta(mN^2)`$.

Alice receives $kB$ binary addresses. Bob receives $kB$ two-bit tables. All strings are allowed. Each logical bit is the parity of the selected entries of its own $k$ tables. The blocks of tables are independent coordinates. The public relation is now completely explicit. There are no masks to find and no input-dependent advice. Every logical word occurs. The length and costs are

```math
 L=3kB=\Theta(N^3r^2),\qquad
 \text{one bit read}\le 2k,\qquad
 \text{one answer test}\le6k .
\qquad (5)
```

Here a read sends the addresses followed by the replies, with both players learning the value. This uses the physical binary gadget of [the acyclic construction](../ge-lift-acyclic/extension.md) at `018a6d196205662a8ba51484f867a991abc176e5` with a growing number of reads per parity. Logical bits here use disjoint tables.

## Upper certificate

For each gate in (3) fix the address word for its at most $3k$ reads. On the Alice side test that word. On the Bob side separate the at most eight local value patterns using the table entries at those addresses. For each nonzero error use this rectangle with its gate label and weight $`\pm 2^i g_j`$, taking the sign of the side. Every term is valid on its full support. Every input receives exactly the value in (3). Other blocks are unrestricted in every rectangle.

Consequently one integral list works, with

```math
 \text{terms}\le 8F\,2^{3k},\qquad
 \max|\text{weight}|\le 2^m,\qquad
 \chi_K\le 8F\,2^{3k}\quad\text{for every }K .
\qquad (6)
```

This count is polynomial in $L$. Listing the addresses, local tests and signed binary weights takes polynomial time and bits, with at most $m+2$ bits per weight. This is a compact description of rectangles by their tests. An explicit table of all matrix entries would be exponentially larger. Mapping the integer coefficients to any field and deleting zeros proves the field assertion simultaneously. The same identity works over every modulus. In particular a failure of prime-power lifting cannot explain an endpoint lower bound here.
