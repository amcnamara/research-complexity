# Charging the routing tables to the input

Fix any positive integer $a$. We give an explicit family with **fixed supports** of $`O_a(\log L)`$ physical bits per answer predicate. For the full product of binary inputs of total length $L$, the worst-case exact costs satisfy

```math
 \mathrm{PPAD}^{cc}=\Theta_a\!\left(L^{a/(a+1)}(\log L)^{1/(a+1)}\right),
 \qquad \mathrm{PPA}^{cc}=\mathrm{SoML}^{cc}=\Theta_a(\log L),
 \qquad \sup_{K\ \text{field}}\chi_K\le L^{O_a(1)} .
\qquad (1)
```

This is one uniform family for each fixed $a$. No good design needs to be found when describing or evaluating this relation. Every routing bit is a charged input bit. The lower bound restricts some of these bits, while **all** choices are permitted in the upper bounds.

## A small table construction

Use the [logical relation and notation](../ge-lift-sparse/compression.md) at `65a6042a454007e52b70f0a897d02b78c4a2b5ce`. Thus $`r\ge5`$, $`N=2^r`$, $m=Nr$, $k=40r$, $D=N/4$ and $`B\le N^5`$ logical positions. There are $`F=\Theta(mN^2)`$ logical failures, each a predicate of at most three logical bits. The new map specifies the $k$ binary addresses and two $k$-bit table words for each position.

We use the prefix recursion of [Christiani, Pagh and Thorup, v1, §3, equation (2) and Theorem 1](https://arxiv.org/pdf/1506.03676v1#page=9) ([conference version](https://doi.org/10.1145/2746539.2746620)). Here is a direct existence proof with constants, to separate the old combinatorial ingredient from its use in communication. Set

```math
 c=10a,\quad b=\lceil r/(2a)\rceil,\quad U=2^b,\quad
 d=16c,\quad h=r+b+3,\quad H=2^h=8NU .
\qquad (2)
```

Write each position number starting at zero as $c$ digits in $[U]$, using zero-based indices throughout. There is room because $`bc\ge5r`$. The following maps on prefixes return $d$ coordinates, each an $h$-bit value.

* The first map $`G_1:[U]\to[H]^d`$ is a table. For $`2\le i\le c`$, store a table $`R_{i,j}:[H]\times[U]\to[H]^d`$ for each $`0\le j\lt d`$. Define

```math
 G_i(xz)=\bigoplus_{j=0}^{d-1}R_{i,j}(G_{i-1}(x)_j,z)
 \qquad (x\in[U]^{i-1},\ z\in[U]).
\qquad (3)
```

* Say a map is good if in every nonempty set of at most $N$ distinct arguments some argument has a coordinate value occurring just once **in its coordinate**. The pair of the coordinate number and its value is the neighbor. This is the unique-neighbor condition in the cited theorem.

For a map on at most $`U^c`$ arguments, suppose the images of any $t\le N$ distinct arguments are independent uniform tuples. If a set of size $t$ has no unique neighbor, its total neighborhood has size at most $`dt/2`$. Fixing a containing set of that size in $`[d]\times[H]`$, the probability that the $t$ tuples land in it is at most $`(t/(2H))^{dt}`$ by arithmetic-geometric mean over the $d$ slices. Thus for this $t$ the failure probability is bounded by

```math
 U^{ct}\binom{dH}{dt/2}\left(\frac{t}{2H}\right)^{dt}
 \le \left[U^c\left(\frac{et}{2H}\right)^{d/2}\right]^t
 \le \left[U^c\left(\frac{e}{16U}\right)^{8c}\right]^t .
\qquad (4)
```

Summing the geometric series gives less than one even for $U=2$. This applies to an independent first table. Once a good $`G_{i-1}`$ is fixed, the pairs $`(G_{i-1}(x)_j,z)`$ indexed by $j$ retain the uniqueness property. Indeed, restrict any set to one nonempty last-digit class, use uniqueness on its distinct prefixes, then the last digit prevents any other class from using that cell. Consequently independent uniform entries of the fresh tables in (3) give independent uniform outputs on each fixed set of at most $N$ arguments. Peel off an argument with a private cell. Conditional on all other cells, its XOR is uniform and the remaining arguments do not read that cell. Induction on the set size proves the assertion. By (4) one can therefore fix a good next map. Repeating proves existence of a good final map. There is no need for every argument in the original set to have a private cell simultaneously.

## A uniform product with a hard restriction

Alice owns all the tables in (3), including $`G_1`$. Give her one final data array and Bob two final data arrays. Each has shape $`[d]\times[H]`$, with $k$ bits per cell. On position $x$ the value of an array $V$ is

```math
 V[x]=\bigoplus_{j=0}^{d-1}V(j,G_c(x)_j).
\qquad (5)
```

Use the three values as the address word and the two table words. For each address bit take the corresponding bit from the indicated Bob word, and XOR those $k$ selections for the logical bit. Alice's routing decisions can determine which bits of Bob are read. In particular the physical relation need not give Bob the routing tables for free.

The total bit count and maximum number of bit probes for one logical value are

```math
\begin{aligned}
 L&=Udh+(c-1)d^2HUh+3dHk=\Theta_a(N^{1+1/a}r),\\[0pt]
 p&=dh+(c-1)d^2h+3dk=O_a(r).
\end{aligned}
\qquad (6)
```

Use a fixed order of probes and read both Bob arrays. At each step the requested position is determined by the public position number and bits already read. Thus a deterministic public transcript can use one bit per probe by having the owner announce that bit. There is no separate transmission of cell names. All string pairs define logical words, even if every routing table is constant.

Fix **only** Alice's routing tables to any good choice in the lower bound. The remaining physical product consists of three arbitrary arrays on separate coordinates. Uniform on this product, each set of at most $N$ positions has the original joint distribution of three independent words at each position, by the same private-cell argument for (5). Each array projects linearly onto its tested words and every fiber has equal size. Hence the two sides project separately, as required in the [control's spectral estimate (8)](../ge-lift-sparse/compression.md). Only Alice holds routing tables. Once fixed, Bob's data coordinates are independent of Alice's data coordinates.

This application of the table construction uses **unique neighbors** to obtain independent full words. One unique neighbor by itself would give only a single surviving coordinate in the overlapping parity argument of [the earlier masks](../ge-lift-sparse/masks.md). Replacing those masks by the graph of (3) while reading only one bit per neighbor would lose the required decay.

## What the physical answer names include

For each logical label $C$ use the binary decision tree that probes its at most three positions in a fixed order by (3)–(5). Constant positions need no probes. A physical label is $C$ together with a **complete consistent transcript** ending in failure. Repeated probes must agree. Each such label is legal precisely on the subcube fixing the bits at its recorded addresses to their recorded values. Indeed replaying the transcript determines all addresses before the next bit. In particular validity of a named answer can be checked nonadaptively on a fixed set of at most $`3p=O_a(\log L)`$ input bits. A name never needs to contain a list of bit addresses.

The failure trees have at most $`2^{3p}`$ leaves each, and can be generated, checked and indexed in deterministic polynomial time for fixed $a$. There are no empty or inconsistent leaves in the answer list. Each logical failure on any input has exactly one legal refinement there. This refinement changes the answer set and is used in **all** comparisons. No extra labels authorize reporting a bad routing table. The all-field upper bound, fixed-label graph simulation, endpoint lower bound and padding are established in [the ledger](ledger.md).
