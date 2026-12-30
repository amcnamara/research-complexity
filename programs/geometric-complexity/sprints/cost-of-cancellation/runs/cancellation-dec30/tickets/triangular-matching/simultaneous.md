# Many intervals shrink on the same price

**Candidate for [signed](../../../../../../OBLIGATIONS.md).** Let $P$ be complete perfect matching on even $N$ labels. Take a single exact homogeneous graph with $G$ physical comparisons in [the scalar model](faces.md), including a graph obtained from any of the strict one-moving-facet presentations. For absolute constants $c,C\gt0$ and all sufficiently large $N$, outside a fraction $`\exp(-c\sqrt N)`$ of the matchings $M$ there is a nonempty open set of prices uniquely exposing $M$ such that **every** compatible resolution satisfies

```math
\#\{i:\lambda_i\lt0\}\ \ge\ C\,\frac{\sqrt N}{\log(G+2)}. \qquad (13)
```

Here and below assume $`\log(G+2)\le c\sqrt N`$, reducing $c$ as needed. In particular (13) applies at every polynomial budget. The set of indices may change with the resolution. In triangular coordinates these are distinct widths decreasing at the same synchronized pair of maximizing suffixes. No path is charged separately. The logarithms in the proof are natural.

More generally take **any** vector $d$ representing $M$ in (2), with $`\lambda=c_{\rm out}+A^{\mathsf T}d`$ where $`c_{\rm out}`$ denotes the output row. Require $`d_i=\lambda_i`$ at positive preactivations and $`d_i=0`$ at negative ones. At ties impose no constraint. Then at least the right side of (13) many indices have $`\min(d_i,\lambda_i-d_i)\lt0`$. This covers arbitrary optimal lift differences giving the right projected point and their convex mixtures. The two tests agree for synchronized masks because $`d_i=s_i\lambda_i`$. Take the open set inside a full-dimensional comparison cell so **every** compatible mask represents $M$, including all fractional choices at gates persistently tied there.

## The rank test for a dense row set

Fix an odd constant $k=1001$. Choose an odd integer $m$ within two of $`\sqrt N`$, and let

```math
t=\frac{m+1}{2}(k-3)+3,\qquad n_0=3m(k-3)+2k.
```

Throughout a sequence of restrictions there will be $`N/2\le n\le N`$ free labels with $n$ even. Take $N$ large enough that $`n_0\le N/2`$. For perfect matchings on these $n$ labels use all $t$-sets $U$ as rows. Their slack is $`S(U,M)=(|\delta(U)\cap M|-1)/2`$ for internal-edge prices, as in [(9)](penalty.md). Here $`\delta(U)`$ is the cut. Write $`\mu_j`$ for the uniform law of pairs with $j$ crossing edges. Row and column marginals are each uniform by symmetry.

**Claim.** There is an absolute $`\gamma\gt0`$ such that, if $`\log(G+2)\le\gamma\sqrt N`$, a submatrix on at least $3/4$ of the rows and a column family $\mathcal A$ with nonnegative rank at most $2G$ must have column density $`\rho\le \exp(-\gamma\sqrt N)`$.

We use [Rothvoß, v4, Lemma 7 and the definitions on pages 7–8](https://arxiv.org/pdf/1311.2369v4#page=7) ([journal](https://doi.org/10.1145/3127497)). For every rectangle $R$ avoiding all one-crossing entries,

```math
\mu_3(R)\le(400/k^2)\mu_k(R)+2^{-\delta_0 m} \qquad (14)
```

for a constant $`\delta_0\gt0`$. The cited lemma uses $`n_0`$ vertices. For general $n$ restrict to a uniform $`n_0`$-subset, extend its matchings by a uniform fixed perfect matching outside and keep the rows wholly inside. Restricted rectangles still avoid one crossing. For each $j$ the resulting law averaged over the restriction is permutation invariant and supported on a single orbit of pairs with $j$ crossings, hence exactly $`\mu_j`$. This proves (14) in the required sizes.

Put $E$ equal to the row set. Extend all factors by zeros off $`E\times\mathcal A`$. Each nonnegative rank-one summand vanishes on one-crossing entries and is bounded by $t/2$ since it is dominated by slack. It is a positive combination of rectangle indicators avoiding such entries with total weight at most $t/2$. Indeed decompose each of its two vectors into upper level sets with weights given by consecutive increments. Apply (14) and sum, obtaining

```math
\mu_3(E\times\mathcal A)\le\frac{400}{k^2}\frac{k-1}{2}\rho+Gt\,2^{-\delta_0 m}\lt\frac{\rho}{5}+Gt\,2^{-\delta_0 m} \qquad(\rho\gt0). \qquad (15)
```

To compare with the row density we need a lower bound on the left side. Uniform row and column marginals alone would not give it.

### Sampling a few edges of a conditioned perfect matching

Assume $`\rho\gt0`$. Draw a uniform member of $\mathcal A$ and order its edges uniformly. At position $i$ let $`d_i^*`$ be the expected relative entropy of the conditional next-edge law from the uniform law on pairs of remaining vertices, averaging over earlier edges. By the chain rule

```math
\sum_i d_i^*=\log(1/\rho).
```

Indeed the ordered lists have constant likelihood ratio $`1/\rho`$ on the conditioned support against the unconditional law. We show $`d_i^*\le128\log(1/\rho)/n`$ for $`i\le n/64`$.

Condition on the history before position $i$, with $s$ vertices left. Let $X,Y$ be the next two edges, with common marginal $p$ by exchangeability. Write $u$ for uniform on $`\binom s2`$ edges. At every vertex the sum of incident probabilities is $2/s$, since every remaining matching covers the vertex and the ordering is uniform. Thus $`p_e\le2/s`$. With $D_{\rm KL}$ denoting relative entropy, set

```math
A=D_{\rm KL}(p\Vert u),\qquad f(p)=1-4/s+\sum_e p_e^2,\qquad f(u)=\binom{s-2}2/\binom s2.
```

Under $`p\otimes p`$ the probability of disjointness is $f(p)$ by the incident sums, correcting for a repeated edge. Under the true law it is one. Consequently mutual information $`I(X;Y)\ge-\log f(p)`$ by restricting relative entropy to that event. The conditional next-edge entropy cost after seeing $X$ is, on average at this history,

```math
\log\binom{s-2}2-H(Y\mid X)=A+I(X;Y)+\log f(u)\ge A-\log(f(p)/f(u)).
```

For $`s\ge8`$, $`f(u)\ge1/2`$. Moreover $`A\ge(s/4)\sum_e(p_e-u_e)^2`$ by the second derivative of $`x\log x`$ on $`(0,2/s]`$ and continuity at zero. Hence

```math
\log(f(p)/f(u))\le 2\sum_e(p_e-u_e)^2\le8A/s,\qquad d_{i+1}^*\ge (1-8/s)d_i^*. \qquad (16)
```

For the next $`\lfloor n/64\rfloor`$ steps after any $`i\le n/64`$ every such $s$ is at least $n/2$. The product of the factors is at least $`1-16/64`$. Sum these costs including position $i$ to prove the asserted bound.

To sample the row given the matching at three crossings, take the two endpoints of each of the first $`(t-3)/2`$ edges and one independent uniform endpoint of each of the next three. This law is uniform on the required rows. The row event $E$ thus depends only on $`h=(t+3)/2\le n/64`$ initial edges and independent coins. The relative entropy cost of these edges is at most $`128h\log(1/\rho)/n`$. The two event probabilities differ by at most the square root of half that bound, by grouping outcomes into the event and its complement and using the second derivative $`1/(x(1-x))\ge4`$ of the binary relative entropy in its first argument. If $`\rho\ge\exp(-\gamma\sqrt N)`$ for sufficiently small $\gamma$, the difference is at most $1/4$. This gives $`\mu_3(E\times\mathcal A)\ge\rho/2`$. It contradicts (15) for large $N$ after reducing $\gamma$ so that $`2\gamma\lt\delta_0\log 2`$. This proves the claim.

## A chain that records distinct comparisons

Start at price zero, with all labels free. At each stage a price $w$ exposes exactly the face consisting of a fixed set of disjoint edges and arbitrary perfect matchings on the remaining labels. Preselect a candidate index set $Z$ for all negative legs in a final witness. The experiment itself does **not** use $Z$.

For each free $t$-set $U$ perturb the price to $`w+\epsilon\mathbf1_{E(U)}`$ for sufficiently small $`\epsilon\gt0`$ common to this finite list. Preserve the current strict comparisons and exclude all formerly losing vertices. Call a row *quiet* for $Z$ if every comparison in $Z$ currently tied stays tied at that perturbation. Consider all free matchings that together with the fixed edges have some witness $d$ obeying the current strict signs, with both coefficients nonnegative outside $Z$. This is a column family fixed across all rows. **On the quiet rows the slack of this family has nonnegative rank at most $2G$.** In [(3)](faces.md#resolutions-and-a-signed-identity) use one such witness per column. Negative entries at strict indices multiply zeros, and at the other indices of $Z$ both row factors vanish. Clip the negative entries to zero and divide the row factors by $\epsilon$. All remaining factors are nonnegative. The slack obtained is exactly that of the free matching problem because all columns maximize the old price.

Now choose a uniform free $t$-set $U$ and take its perturbation. Pair all but a uniformly chosen label of $U$ uniformly within $U$. Match the remaining label to a uniform label outside $U$ among those free. Expose these fixed edges by one further small positive perturbation on them, preserving every strict comparison so far. The preceding support is attained by exactly the matchings with one crossing. A completion using all specified edges exists and maximizes this second perturbation. Thus the new face has precisely those edges fixed, with all perfect matchings allowed on the $`n-t-1`$ remaining labels. An unquiet row made some **new** index of $Z$ strict, and it stays strict through all subsequent choices. A single index can do this at most once.

Take $`T=\lfloor N/(2(t+1))\rfloor=\Theta(\sqrt N)`$ stages, then complete the remaining matching uniformly. At each prefix the final completion on the free labels is uniform by symmetry of the remaining random choices. The sizes of the small perturbations can depend on the graph and the past. They do not affect this law. Finally expose the chosen vertex by a further small price on its edges, and pass into a full-dimensional open comparison cell while preserving that winner and every previously strict comparison.

For any fixed $Z$ of size at most $r$, a witness at the end with negative legs confined to $Z$ would satisfy the sign requirements of **every** prefix.

* If the quiet fraction reaches $3/4$ at a prefix, the rank claim bounds the conditional probability of such a final column by $`\exp(-\gamma\sqrt N)`$. The union over prefixes costs at most $T$.
* A path with smaller quiet fraction at all prefixes and at most $r$ unquiet steps has probability at most $`2^r(7/8)^T`$. Indeed, discount each unquiet step by $1/2$ and discard paths reaching the density threshold. The conditional expected multiplier at a retained prefix is at most $`3/4+(1/2)(1/4)=7/8`$. Every surviving path has at most $r$ unquiet steps by persistence.

There are at most $`(G+1)^r`$ choices of $Z$ of size at most $r$ by padding a sorted list. Choose $`r=\lfloor C\sqrt N/\log(G+2)\rfloor`$. For sufficiently small absolute $C$ the total failure probability

```math
(G+1)^r\big(T\exp(-\gamma\sqrt N)+2^r(7/8)^T\big)
```

is at most $`\exp(-c\sqrt N)`$. The final matching is uniform. Each successful path ends in a cell working for **all** witnesses there, so at most this fraction of vertices lack any such cell. This proves (13).

## Scope and adverse cases

The experiment proves existence for the fixed graph. It does not furnish random advice to a circuit. With finitely many graphs one can run the same experiment, choosing perturbations small enough for all. Use a common terminal refinement and sum their failure bounds. Polynomial lists therefore have a common open set for almost every vertex. For biased graphs of bounded absolute error on the full space apply the claim to their homogeneous limits. Along an interior ray all original strict limiting signs eventually hold. The same backward recurrence then gives (13) for every actual mask. There is no dimension-independent finite radius.

A step that makes an index strict need not make its final coefficient negative. The proof uses the fixed *candidate set* of all negative indices and rules out small sets. The conclusion need not locate one common set negative under every resolution. Counting hits as final negative gates, requiring all the final negative gates to be strict, or using separate column choices on different rows would invalidate the argument. The weaker qualitative conclusion that some negative coefficient must occur follows already from the ordinary extension gap and [partial padding](../uniform-cost/sensitivities.md). The new test counts distinct simultaneous contractions after arbitrary sharing.

## Checks

[Exposure.lean](Exposure.lean) proves the scalar relative entropy estimate by the mean value theorem and the one-step algebra of (16) for finite arrays. It assumes the normalization, edge bounds, uniform reference and the lower bound from the entropy chain rule and disjointness. Both printed declarations use `propext`, `Classical.choice` and `Quot.sound`. Use [the Lean command](ancestors.md#limits) with `Exposure.lean`. [exposure.py](exposure.py) compares exact integer powers for the entropy step on eight conditioned families on ten labels, and enumerates 10,080 two-step paths on eight labels. Each of the 105 terminal matchings occurs 96 times. It checks the prescribed winner restrictions and strict sign persistence on sample linear comparisons. Run `python3 -B exposure.py` in this directory. The distributional reduction, graph claims, rectangle application and asymptotics are hand arguments. The rectangle lemma is an external theorem.
