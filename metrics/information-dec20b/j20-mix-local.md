# Small induced graphs can all give the opposite mixture verdict

MIX · `j20-mix` · Local extraction test after [`5f4153ee4`](j20-mix.md), checked at [`7d5e07303`](j20-check-corner.md), and [`eaf30e238`](j20-mix-reports.md). New hand argument, partial Lean checks. Independent review pending.

## Separation

Fix **any** constants $`A\gt0`$ and $`0\lt\beta\lt1`$. For all large $n$ there is an $n$-vertex graph $F$ with both of the following properties.

1. A supported unit Gram has $`\log\det(I+G)=O(n^\beta)`$. For **every** fixed finite block law $p$, even with arbitrary support, the product $`p^{\otimes n}`$ is exactly a mixture in closure with $`\log M=O_p(n^\beta)`$.
2. Every induced graph on $`m\le(\log n)^A`$ vertices has an independent set of at least $`\delta m`$ vertices, where $`\delta\gt0`$ depends only on $`A,\beta`$. On **each** such graph, for every fixed block law outside the one-block proper-factor closure, fixed global TV error $`\epsilon\lt1`$ requires

```math
 \log M\ge c_p\delta m+2\log(1-\epsilon),\qquad c_p\gt0 . \qquad (1)
```

The graph is common to the two statements. The quantifiers concern each fixed exponent, with the family allowed to depend on it. No uniform lower constant in $`A,\beta`$ is claimed.

Use the [same model](j20-mix.md#decision) with arbitrary factors on proper subsets inside blocks and on unions of proper subsets at adjacent pairs of blocks, one hidden label chosen before generating the word, no other hidden variables and free sampling randomness. All lower bounds allow arbitrary strengths and limits. Exact upper bounds in closure imply arbitrarily small whole-word TV with positive factors.

In fact (1) holds with $`m=n`$ for a restriction on the **used** edges in each label. It suffices that, after deleting at most half the vertices, the remaining connected components have size at most $`(\log n)^A`$, replacing $`\delta`$ by $`\delta/2`$. The deletion set and the used edges may vary with the label. This excludes all implementations by small groups even with a separate choice of hub vertices for each label. For the three-corner law the same local graphs have linear tied deficit against **all** exposing scores. Thus [the outstanding Gram implication](j20-mix.md#decision) cannot in general be proved by extracting favorable induced pieces of bounded or polylogarithmic size, even with an arbitrarily small fixed power bound on the global log cost. This does not refute the implication itself.

## Why independent sets suffice

The maximum one-block affinity $`a_p`$ with the proper-factor closure is strictly less than one by compactness and the hypothesis on $p$. Given an independent set $I$ in the used graph of a component, condition on all other vertices. The conditional law is a product of one-block proper-factor laws. Conditioning first on positive components and then taking limits in the final bound avoids any null conditionals. Multiplying the conditional affinities and summing against the exterior geometric mean bounds the full affinity by $`a_p^{|I|}`$. Square-root subadditivity and Cauchy–Schwarz in the weights then give overlap at most $`\sqrt M\,a_p^{\delta m}`$ when all label graphs have independent sets of the stated size. This proves (1) with $`c_p=-2\log a_p`$. After deletions take the union of the independent sets found in the remaining components.

On the uniform law on $`U=\{00,10,01\}`$ one can use $`a_p\le\sqrt{8/9}`$. For nonnegative square roots $`u,v`$ of the probabilities of one bit, Cauchy–Schwarz in the other bit gives squared affinity at most $`((u+v)^2+u^2)/3`$, at most $`8/9`$ since $`u^2+v^2=1`$. For a tied set inside $`U^m`$, fixing the exterior leaves at most two maximizing letters per independent vertex. Three would force a tie at $11$ by linearity. The cardinality is therefore at most $`3^m(2/3)^{\delta m}`$. Also every supported Gram on that subgraph has an identity principal submatrix of size at least $`\delta m`$, so its log determinant after adding identity is at least $`\delta m\log 2`$ by interlacing.

## A bound for maps to a finite graph

Let $P$ be a fixed undirected graph with a loop at every symbol. Write $q$ for its number of symbols and $w$ for its clique number, counting distinct symbols. Write $`\alpha(H)`$ for the independence number of a loopless graph $H$. For every $`\lambda\gt w`$ there exists $`\theta\in(0,1)`$ such that for every $m$-vertex graph $H$ with $`\alpha(H)\le\theta m`$,

```math
 \#\{f:V(H)\to V(P)\text{ sending edges to edges}\}\le\lambda^m. \qquad (2)
```

For one such map $f$, give each vertex $i$ the whole palette of $q$ possible symbols. Fix a large integer $D$. As long as some vertex $i$ has at least $D$ pairs $`(j,b)`$ where $j$ is a neighbor and $b$ is still in its palette but incompatible with $`f(i)`$, record $`i,f(i)`$ and remove every such possibility from the neighbors. All actual symbols stay possible. The same vertex never needs recording twice. There are at most $`qm/D`$ records. The **unordered** set of these records determines the final palettes by intersection.

Group vertices by their final palettes. Within each group the vertices with fewer than $D$ neighbors in that group induce maximum degree less than $D$. Their number is at most $`D\alpha(H)`$ by greedy coloring. Thus at most $`2^q D\theta m`$ vertices are exceptional. At every other vertex, its actual symbol must be compatible with **every** symbol in its own palette. Otherwise the at least $D$ neighbors with exactly that palette would still allow a deletion step. Such possible actual symbols form a clique, giving at most $w$ choices. The exceptional set is determined by the graph and the records. For $`0\lt z\lt1`$ the total count is bounded by

```math
 w^m(q/w)^{2^q D\theta m}\space
 \sum_{j\le qm/D}\binom{m}{j} q^j\space
 \le\left[w(q/w)^{2^q D\theta}z^{-q/D}(1+qz)\right]^m .
```

Taking first $z$ small, then $D$ large, then $`\theta`$ small proves (2).

## A sparse witness for low independence

For fixed $`\theta\in(0,1)`$ and $`\kappa\gt0`$ there is a constant $`\delta\gt0`$ such that every $m$-vertex graph with $`\alpha(H)\le\delta m`$ has a spanning subgraph $`H'`$ with

```math
 |E(H')|=O(m^{1+\kappa}),\qquad \alpha(H')\le\theta m. \qquad (3)
```

Choose a positive integer $k$ with $`k\kappa\ge2`$, and set $`\delta=\theta^k/4`$. Under **any** distribution on sets of size at least $`\theta m`$ some edge has both endpoints in the set with probability at least $`(\theta/2)m^{-\kappa}`$. Otherwise intersect $k$ independent draws. The expected size is at least $`m\theta^k`$ by convexity applied to the inclusion probabilities. The expected number of induced edges is at most $`m^2(\theta/2)^k m^{-k\kappa}\le\theta^k/2`$. Removing one endpoint per edge yields an independent set of expected size greater than $`\delta m`$, a contradiction.

Start with all sets of size at least $`\theta m`$. At each step take the uniform law on the remaining sets, retain such an edge and discard the sets containing it. Since there are at most $`2^m`$ initial sets and each step removes a fraction at least $`(\theta/2)m^{-\kappa}`$, after $`O(m^{1+\kappa})`$ steps none remain. The retained edges give (3).

## A fixed sign alphabet

We use the tensor sampling idea of [Alon and Szegedy, Theorem 1.1 and its proof](https://web.math.princeton.edu/~nalon/PDFS/orthog1.pdf#page=2), also used in [the bounded-clique example](../information-dec20/i20-synth-gram.md#bounded-cliques-beyond-the-partition-construction). Here the events to exclude are sparse witnesses of low independence over all small vertex subsets. For the fixed alphabet use the omitted intersection construction in [Babai and Frankl, Corollary 5.18](https://people.cs.uchicago.edu/~laci/babai-frankl-book2024.pdf#page=128). We include the needed weaker count.

For a large fixed prime $`p_{*}`$ let $`d=4p_{*}`$. For each $`(2p_{*}-1)`$-subset $S$ of $`[d-1]`$, use a vector in $`\{-1,1\}^d`$ equal to one on $S$ and minus one elsewhere. Let $P$ have these vectors as symbols, compatible precisely when nonorthogonal. There are $`q=\binom{d-1}{2p_{*}-1}`$ symbols. Two have inner product $`4(|S\cap T|-(p_{*}-1))`$. On a clique of distinct symbols the polynomials over the field with $`p_{*}`$ elements

```math
 f_S(X)=\prod_{h=0}^{p_{*}-2}\left(\sum_{j\in S}X_j-h\right)
```

have invertible diagonal evaluation matrix on the indicator vectors of the clique. Indeed the only possible off-diagonal intersection congruent to $`p_{*}-1`$ is the forbidden size $`p_{*}-1`$. Multilinearizing on the Boolean inputs gives

```math
 w\le\sum_{j=0}^{p_{*}-1}\binom{d-1}{j}\le 3^{d/4}(4/3)^d,\qquad q\ge 2^{d-1}/d.
```

The upper bound weights the binomial sum by powers of $`1/3`$. Thus $`q/w`$ grows exponentially in $d$. Fix $d$ so large that for $`c=d^{2/\beta}`$ we have $`cw\lt q`$, and choose $`w\lt\lambda\lt q/c`$. Fix $`\theta`$ by (2), then $`0\lt\kappa\lt1/A`$ and $`\delta`$ by (3).

## Sampling and counting

For each large $n$, put $`t=\lceil\log n/\log c\rceil`$. Sample independently with replacement $n$ uniform words of length $t$ over the symbols. Each vertex carries the tensor product of its symbols, a sign vector of dimension $`d^t`$. Connect distinct vertices precisely when their tensors are nonorthogonal. Equivalently their symbols are compatible at every coordinate. Loops in $P$ handle repeated symbols.

Suppose an induced graph on $`m\le(\log n)^A`$ vertices has independence number at most $`\delta m`$. By (3) some spanning graph on these vertices with at most $`C m^{1+\kappa}`$ edges and independence number at most $`\theta m`$ is present. For any particular such witness the probability is at most $`(\lambda/q)^{tm}`$ by (2) independently in each coordinate. The number of choices for the vertices is at most $`n^m`$, and the number of labeled sparse graphs is at most $`\exp(O(m^{1+\kappa}\log(2m)))`$ by listing their edges. Thus the probability of any failure is at most

```math
 \sum_{1\le m\le(\log n)^A}\space
 \exp\left(O(m^{1+\kappa}\log(2m))\right)(c\lambda/q)^{tm}=o(1).
```

Indeed $`m^\kappa\log(2m)=o(t)`$ uniformly in the sum, so the summands are at most $`\exp(-\gamma tm)`$ for some fixed $`\gamma\gt0`$ at large $n$.

Finally write $V$ for the matrix of tensor columns. Its normalized Gram $`G=V^\mathsf{T}V/d^t`$ has rank at most $`d^t\le d n^{\beta/2}`$ and trace $n$. Hence $`\log\det(I+G)\le d^t\log(1+n)=O(n^\beta)`$. For every proper indicator vector $a$ the report $Va$ has at most $`(2n+1)^{d^t}`$ values by integrality. It fixes $Ga$ and permits the [exact construction](j20-mix-reports.md#exact-synthesis) with finitely many reports for the fixed alphabet. The graph on any successful draw has both stated properties.

## Reopening the graph implication

The next test needs global arithmetic. Use a seed with $D$ independent rows after removing redundant coordinates from the **report**, keeping the full vectors for the orthogonality graph. One can instead use the 24 directions of [the earlier finite example](../information-dec20/i20-synth-gram.md#bounded-cliques-beyond-the-partition-construction) with $`D=4`$. Sample $`n=\lfloor D^t R_t\rfloor`$ words with $`R_t\to\infty`$ and $`R_t=o(t)`$. A rank bound still gives sublinear normalized Gram cost by concavity, but the direct integer range bound $`D^t\log(2n+1)`$ no longer gives sublinear cost. For the 24 directions take unnormalized integer tensor columns and divide each row of the Gram by its own positive diagonal for the [on-fiber identity](j20-mix-reports.md#exact-synthesis). This normalization preserves the kernel and the standard symmetric Gram can still expose the fibers.

A positive result would require a suitable representation or a different exposed set. For a negative result bound **all** corner scores in [the parent test](j20-mix.md#decision). The linear range obstruction at [equation (3) of the report test](j20-mix-reports.md#a-necessary-test-with-unrestricted-couplings) needs its exact conditional field hypothesis. An arbitrary score may violate that hypothesis even on a clique. Neither the slow redundancy test nor a negative answer for all scores follows from the local separation.

## Verification boundary

Run `python3.13 -B metrics/information-dec20b/j20-mix-local.py`. The [integer controls](j20-mix-local.py) check 214,669 ordered pairs of sign vectors at primes two and three. On all graphs of order four the controls test 192 intersection estimates and 8,520 palette deletions and reconstructions, including loops in the target graph. These are checks of the finite steps. No random sample is used to infer the asymptotics.

[Lean](j20-mix-local.lean) verifies the stopping inference for a repeated palette, the scalar contradiction after the two expectation bounds, and the corner affinity inequality after Cauchy–Schwarz. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `--trust=0 -DwarningAsError=true` reports only `propext`, `Classical.choice` and `Quot.sound`. The graph construction, expectation estimates, entropy conclusions and uniform union bound remain handwritten. No independent check or priority claim.
