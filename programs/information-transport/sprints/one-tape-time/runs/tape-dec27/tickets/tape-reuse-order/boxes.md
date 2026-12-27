# Exactly when the global record can certify quadratic motion

This is a companion to [the three-copy lower bound](order.md), revision `7537ff71260e96a50c3e106df94b4b73373e31ee`. It concerns the specific upper bound on the fraction of fast legal inputs obtained by multiplying **the record count** by **the largest admissible product mass**. The criterion does not characterize actual running time.

For each $`m`$, take **any** permutation of the middle copy. Work after the common header on the uniform distribution over the $`2^m`$ legal words. Write $`\sigma`$ for the sequence of $`n=3m`$ seed indices in the three copies, including repetitions. Make an undirected multigraph $`G_m`$ on the $`m`$ indices with one edge for every consecutive pair in $`\sigma`$, including across joins. Keep multiplicity. Loops never cross a cut.

**Criterion.** The following are equivalent, with constants independent of $`m`$ and each condition required for all sufficiently large $`m`$.

1. For fixed machine constants $`q\ge1`$ and $`g\ge2`$, the ordered version of the global record bound below is strictly below one at some movement threshold of at least $`b m^2`$, for a constant $`b\gt0`$. Parameters may depend on $`m`$.
2. For some $`\theta,\delta\gt0`$, every partition of the seed indices into groups of size at most $`\lfloor\theta m\rfloor/3`$ cuts at least $`\delta m`$ edges of $`G_m`$.
3. For some $`\rho,\epsilon\gt0`$, $`G_m`$ has an induced subgraph on at least $`\rho m`$ vertices in which each set of at most half the vertices has at least $`\epsilon`$ times its size in edges to the rest of the subgraph.

Moreover, in the first condition a possibly smaller positive $`b`$ gives a bound of $`2^{-\Omega(m)}`$ for **any** fixed $`q,g`$ in the stated ranges. The graph conditions require no efficient procedure to recognize these permutations. For the explicit five-port permutation, condition 2 follows directly from [the order inequality](order.md#a-cost-of-putting-the-copies-in-different-orders) with intact triples. Identity and reversal fail it by consecutive groups.

## The ordered bound

Use integer $`1\le h\le n`$, $`w\ge1`$, $`c\ge0`$, with $`s=\lfloor n/h\rfloor`$, $`r=c+s`$. Label the data positions with at most $`h`$ positions per label and at most $`r`$ changes along the whole word. A label can occur in arbitrarily many intervals subject to this total. Each label is allowed an arbitrary set of patterns on its positions, independently of the others. The resulting product must be contained in the legal data set.

Let $`D_{h,r}`$ be minus the base-two logarithm of the largest legal mass of such a product, maximizing also over labellings. Consecutive chunks of length at most $`h`$ need at most $`s`$ changes, so even a single prescribed word fits. The [global record and pasting argument](order.md#what-a-short-run-reveals) yields

```math
\Pr[M\le wc]\le U\,2^{-D_{h,r}},
\qquad
U=w(r+1)\binom{n+r}{r}(15q)^r(wg^w)^s .
\qquad (4)
```

Here $`M`$ is the additional work-head motion through the decision. Condition 1 uses exactly the right side of (4), with threshold $`wc`$. It deliberately relaxes the geometry of the path to capacity and a change count when bounding the mass.

**Exact mass.** For a given labelling, call a seed index split if its three occurrences have more than one label. A legal product fixes every split seed bit, since otherwise independent patterns can break equality. Conversely, fix these bits at zero and vary every intact triple freely as a unit inside its label. This gives a legal product of mass $`2^{-f}`$ for $`f`$ split indices. Thus $`D_{h,r}`$ equals the **minimum** number of split indices. It lies between zero and $`m`$.

For $`h\ge3`$ let $`L_h`$ be the minimum number of cut edges over seed partitions of group size at most $`\lfloor h/3\rfloor`$. Equivalently this is the least number of changes for labels of capacity $`h`$ that keep all triples intact. Therefore

```math
D_{h,r}=0\ \Longleftrightarrow\ L_h\le r,\qquad
L_h\le r+6D_{h,r}. \qquad (5)
```

For the second inequality start with a minimizing labelling of the positions. Give each split index a fresh label for its three occurrences, different from every other fresh label. This respects capacity and affects at most six consecutive pairs per repaired index. Intact indices keep their original groups. If $`h\lt3`$ then all triples split, and $`(15q)^s\gt 2^m`$ already.

## Comparing scales

**From 1 to 2.** Shrink $`b`$ to at most one. A strict bound in (4) requires $`\log_2 U\lt D_{h,r}\le m`$. Already $`\log_2 U\ge ws`$ and $`\log_2 U\ge r`$. As $`s\ge1`$ and $`wc\ge bm^2`$, both $`w`$ and $`c`$ are at least $`bm`$. Hence $`s\lt 1/b`$ and $`h\gt 3m/(1+1/b)\ge bm`$. For large $`m`$, apply (5) and monotonicity in the group capacity to obtain $`L_{\lfloor bm\rfloor}\ge L_h\gt r\ge bm`$. This gives condition 2.

**From 2 to 1.** Shrink $`\theta`$ to at most one. Set $`h=\lfloor\theta m\rfloor`$, $`w=\lfloor\alpha m\rfloor`$, $`c=\lfloor\beta m\rfloor`$. Now $`s\le6/\theta`$ for all sufficiently large $`m`$. By (5), $`D_{h,r}\ge(\delta m-r)/6`$. Use the same binomial estimate as for [the explicit family](order.md#choosing-the-two-linear-parameters) to obtain

```math
\limsup_{m\to\infty}\frac{\log_2 U + r/6}{m}
\le (6/\theta)\alpha\log_2 g+
\beta\log_2\!\left(15qe(1+3/\beta)\right)+\beta/6 .
```

Take $`\alpha,\beta\gt0`$ small enough that the right side is less than $`\delta/12`$. The bound in (4) is eventually at most $`2^{-\delta m/12}`$ with $`wc\ge(\alpha\beta/4)m^2`$.

## From partitions to expansion and back

**From 3 to 2.** Take $`\theta=\rho`$. Intersect each group with the induced subgraph. Every intersection has size at most half that subgraph. Sum its expansion over the groups. Each edge between groups inside the subgraph is counted twice, so at least $`\epsilon\rho m/2`$ edges of the full graph are cut.

**From 2 to 3.** Again take $`\theta\le1`$. Write $`h=\lfloor\theta m\rfloor`$, $`K=\lceil\log_2(6/\theta)\rceil`$ and $`\epsilon=\delta/(2K)`$. Start with one part. Whenever a part is larger than $`h/3`$, stop if its induced subgraph satisfies condition 3 with this $`\epsilon`$ and $`\rho=\theta/6`$. Such a part has more than $`\theta m/6`$ vertices for large $`m`$. Otherwise split off a nonempty set $`S`$ of at most half its vertices with fewer than $`\epsilon |S|`$ edges to the rest of the part.

Charge $`\epsilon`$ to each vertex of $`S`$. Its part size at least halves each time it is charged, so after $`K`$ charges its part has size at most $`\theta m/6\le h/3`$. Part sizes never increase. If this finite process terminates with only small parts, every cut edge was cut once, at total cost at most $`\epsilon K m=\delta m/2`$. This contradicts condition 2. Therefore a large expanding part must occur.

The connection between expansion, separators and layouts is classical. Compare [Böttcher, Pruessmann, Taraz and Würfl, Theorem 8](https://personal.lse.ac.uk/boettche/docs/BoPrTaWu_BandwidthExpansion.pdf#page=4), a sublinear equivalence for hereditary classes of bounded-degree graphs. Here the direct argument concerns a single sequence of multigraphs and a cost for these particular products. [Galil, Kannan and Szemerédi](https://doi.org/10.1016/0022-0000%2889%2990036-6) relate separation to machine simulation. Condition 1 is only a property of (4). In particular, its failure gives no implementation of a cheap ordering or a fast decision algorithm.

**Finite checks.** Run `python3 -B boxes.py` from this directory. Across every middle permutation for $`1\le m\le3`$, it enumerates $`127293`$ position partitions. After translating one accepted seed to zero by bit flips, the largest legal product for a partition consists of the legal words whose projections onto **each** part, padded with zeros elsewhere, are legal. Necessity follows by mixing with zero. Sufficiency follows by combining the disjoint projections, since equality is preserved under bitwise addition modulo two. The test checks that count against the split formula, then checks feasibility and (5) where applicable across $`424`$ feasible capacity and change budgets. The asymptotic equivalences above are hand proofs.
