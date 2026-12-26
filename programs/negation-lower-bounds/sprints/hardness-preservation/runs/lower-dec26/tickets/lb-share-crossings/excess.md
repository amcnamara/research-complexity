# Where the antichain construction overcounts rejections

There is a common interval on which **every graph position at both pin values** fails. This uses only the graph pivotal profile and the length of chains of graph-dependent rows. It continues to hold with the actual padding in place.

Let $F$ be an increasing rejection rule on the active cube, ignoring the suffix, with the K3 graph pivotal counts. Graph labels may be used without symmetry. A tree word is active in this proof if its graph section takes both values. Suppose each increasing chain of tree words visits at most $d$ active words, $`1\le d\le\sqrt w`$. In particular the two versions of [the construction](halves.md) have $`d=1`$.

Let $q$ be the bias in [the persistence test](survival.md#1-probabilities-controlled-by-the-sparse-data) and $`D_q`$ the K3 disagreement probability there. Take $`n'=r+Q`$ for the active cube or $`n'=n`$ for the padded one. For **every** integer $v$ in
```math
n'q+100w^{2/3}\le v\le n'q+w/(jm) \qquad (22)
```
the rejection fraction for $F$ is at least $`cD_q\sqrt w/d`$, while that for K3 is at most $`C D_q`$. Both bounds apply without a pin and after either value of any graph pin, taking $v$ as the total number of zeros including any pinned zero. Here $c,C$ are positive absolute constants for the fixed parameters. In particular if $`d=o(\sqrt w)`$ all these comparisons are strict for large lengths. There are $`\Omega(w/(jm))`$ consecutive ranks in (22).

## Proof

The graph pivotal probabilities sum to at least $`c_1D_q w^{3/2}`$ by (16). At one fixed tree word the sum is at most
```math
\sqrt{Q/(4q(1-q))}=O(w^{3/2}).
```
Indeed differentiating in the graph bias gives the covariance of the output and the graph zero count divided by $`q(1-q)`$. Apply Cauchy–Schwarz and the variance bound for a bit. Inactive words contribute zero. Thus the tree word is active with probability at least $`c_2D_q`$ under product bias $q$.

Write the tree word as a uniformly random increasing maximal chain sampled at an independent $`\mathrm{Bin}(r,q)`$ rank. Outside the band of radius $`w^{2/3}`$ around $`rq`$ the binomial probability is $`\exp(-\Omega(w^{1/3}))=o(D_q)`$. Inside it each rank has mass at most $`C_1/\sqrt w`$ by the binomial mode estimate. A chain that visits the band at an active word contributes at most $`dC_1/\sqrt w`$ to the conditional probability of sampling such a visit. Hence a fraction at least $`c_3D_q\sqrt w/d`$ of chains have a visit.

Once a graph section takes both values, a later section can be nonconstant or identically rejecting. After $d$ more steps it must reject identically, since the active words form an interval on each chain. At **every** tree rank at least $`rq+2w^{2/3}`$, even the no-missing-edge endpoint therefore rejects on a fraction at least $`c_3D_q\sqrt w/d`$ of the tree layer.

At total rank $v$ in (22), also with one graph bit fixed, the tree count has a hypergeometric distribution. Its mean is at least $`r(v-1)/n'`$ and its variance is at most $`v=O(w)`$. Since $`r/n'\ge1/17`$ eventually, the mean exceeds $`rq+4w^{2/3}`$. Thus with probability tending to one it reaches the tree range just proved. Conditional on the tree count, its positions are uniform. This proves the lower bound.

For K3 put $`p=q+2w/(n'jm)`$. The rank on all unfixed positions at this bias reaches $v$ with probability tending to one, by the mean gap $`\Omega(w/(jm))`$ and variance $`O(w)`$. Uniform conditional rejection probabilities are nondecreasing in the rank, keeping the pin fixed if present. Product rejection probability is at most $`2a(p)=O(D_q)`$ because at least one branch must fail. Here $`p/q=1+O(1/(jm))`$, so integrating $`x a'(x)/a(x)=O(jm)`$ as in [section 1 of the persistence test](survival.md#1-probabilities-controlled-by-the-sparse-data) suffices. This proves the upper bound on every stated rank.

Finally $`Qq\gt.4w`$ eventually. Otherwise a graph pivot would require $`u-1`$ or more other zeros in the graph, an exponentially small probability incompatible with $`C'(q)=\Omega(w^{3/2})`$. Thus on the active cube all of (22) lies above $`\lfloor.501w\rfloor`$ and below $100w$ eventually. For the padded comparison the interval is centered using the larger length. No cancellation of signed discrepancies under padding can remove this example of simultaneous excess.

The pivotal counts are differences of raw pin counts. Meeting every one of those differences by a short chain of active rows forces a large collection of already constant rejections above the graph transition. Exact matching of the later raw counts needs a different organization of the graph-dependent tree words.
