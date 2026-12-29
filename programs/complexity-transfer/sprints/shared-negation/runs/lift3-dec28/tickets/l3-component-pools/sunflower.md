# The promise needed from matching

The closest source is Cavalar, Göös, Riazanov, Sofronova and Sokolov, [Monotone Circuit Complexity of Matching, v2](https://arxiv.org/pdf/2507.16105v2), Definition 1, the block construction in Section 2 and the distributions starting Section 3. Theorem 1 gives a stronger bound for matching. The important detail for [the physical obstruction](matching.md) is that the two distributions already have the required component structure. Here is the weaker estimate used here with its whole argument. It uses the same approximation method and blocking idea, with the elementary sunflower bound. There is no claim of a new matching lower bound.

Let $`d=\log_2 n`$. A positive binary circuit on the edges of the complete bipartite graph with $n$ vertices on each side must accept every perfect matching and reject the graph of all equal-color edges for every two-coloring with an odd number of ones. We prove size above $`2^{d^2/100}`$ eventually. Write $`D_1`$ for a uniform perfect matching and $`D_0`$ for independent fair vertex colors conditioned on odd parity, retaining exactly the equal-color edges.

## Compress small partial matchings

Use $`k=\lfloor d/16\rfloor`$, $`q=\lceil 2^k d^3\rceil`$. Approximate each gate by a disjunction of terms, each requiring the edges of one matching of at most $k$ edges. The empty family computes false and the empty term computes true. Keep at most

```math
                B=1+\sum_{j=1}^k j^{2j}(2j)!\,q^{2j}
                =2^{2k^2+O(k\log d)}
```

terms. When the bound is exceeded some $j$ has more than the corresponding summand many terms. Independently color vertices uniformly by $j$ auxiliary colors. The probability a given $j$-matching has one edge of each color with both ends that color is $`j!/j^{2j}`$. Fix a coloring retaining more than $`(2j)!\,q^{2j}`$ of these terms. Each retained matching is determined by its vertex set, by pairing the two vertices of each color.

These sets include $q$ petals with common pairwise intersection $K$. Indeed for distinct $s$-sets, more than $`s!(q-1)^s`$ suffice. If there are no $q$ disjoint sets, the union of a maximal disjoint family meets everything and has size at most $`s(q-1)`$. Taking a most frequent point and deleting it on the sets containing it proves the assertion by induction, starting at $`s=0`$ where the hypothesis is impossible.

Replace those $q$ terms by the edges matching pairs inside $K$ as one term. All those pairs are fixed by the auxiliary coloring. This only adds acceptances. Before conditioning on odd parity, expose the actual two colors on $K$. Whenever the new term holds, each petal independently has probability at least $`2^{-j}`$ of satisfying its remaining edge tests. Every such edge has an endpoint outside $K$ and the edges in a petal are disjoint. Different petals use disjoint remaining vertices. Thus under $`D_0`$ the probability of a new acceptance in one replacement is at most $`2\exp(-q2^{-k})`$, allowing the factor two for conditioning. The number of terms strictly decreases.

## Error on a shared DAG

Take disjunction by union and conjunction by pairing terms and taking the union of their edges. Drop nonmatchings, which are impossible under $`D_1`$, and drop terms with more than $k$ edges. A fixed such matching is present with probability at most $`(2/n)^{k+1}`$, by requiring any $`k+1`$ edges. Compress until there are at most $B$ terms. There are at most $`2B^2`$ initial terms and at most that many replacements at any gate. Inputs and constants are exact.

On $`D_1`$ charge a lost acceptance to some local deletion. On $`D_0`$ charge an added acceptance to some local compression. Indeed in the absence of all such events the appropriate one-sided inequality propagates gate by gate by monotonicity, so sharing needs no unfolding. For size at most $`2^{d^2/100}`$ the two error bounds are respectively

```math
 2^{d^2/100}\,2B^2(2/n)^{k+1}=o(1),\qquad
 2^{d^2/100}\,4B^2\exp(-d^3)=o(2^{-k}).
```

In the first exponent the leading coefficient is $`1/100+4/256-1/16\lt0`$. The final family must be nonempty by the first estimate. Yet any remaining term holds on $`D_0`$ with probability at least $`2^{-k}`$, since there is an unused vertex for parity. This contradicts the second estimate. With $`n=\lfloor P^{1/14}\rfloor`$ the exponent remains quadratic in $`\log_2 P`$. This argument is separate from every lower bound for general signed circuits.
