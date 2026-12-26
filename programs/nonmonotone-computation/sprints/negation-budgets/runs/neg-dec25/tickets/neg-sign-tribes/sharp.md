# Sharp worst-case loss for formulas with the read-once guard

**Candidate, unconditional.** For infinitely many $N$, a total increasing function on $N$ independent inputs has a polynomial-size binary formula with one NOT, directly on an OR of disjoint rows, each row an AND of two-bit ORs. Both the number of rows and the number of columns per row are $`\Theta(\sqrt N)`$. Every positive formula needs $`2^{\Omega(\sqrt N)}`$ leaves. Every positive binary DAG needs depth $`\Omega(\sqrt N)`$, with no size restriction.

The [mixed upper bound](mixed.md) matches the formula exponent on polynomial-size source formulas. For a formula target we may copy every row test separately into each mask. This multiplies two factors of $`2^{O(\sqrt N)}`$ and leaves the exponent order unchanged. For DAGs the lower bound concerns depth and path counts. It does **not** give superpolynomial size with unrestricted sharing.

The [first construction](formula.md) used a signed measure on colors. Here parity replaces the color collision. This allows just two groups per row. Encoding a whole table by shifted inner products replaces separate long tests for its individual bits.

## A bounded-degree parity system

Let $r$ be a large multiple of six. Use a connected multigraph on $r$ vertices with $`k=97r`$ labeled edges, degree at most 194, and the following property. For every vertex set $S$ between $`r/3`$ and $`2r/3`$ in size, its edge boundary $`\partial S`$ has at least $`4r`$ members.

For existence, add to a spanning cycle the $r$ edges of each of 96 independent uniform permutations, joining each vertex to its image. Keep loops and parallel edges, counting a loop twice in degrees and never in boundaries. Fix $`s=|S|`$ between $`r/3`$ and $`r/2`$ and put $`a=96s`$. If fewer than $`a/16`$ of the permutation slots from $S$ go outside, some specified $`15a/16`$ slots stay inside. For any fixed choice the probability is at most $`2^{-15a/16}`$ by sampling without replacement within each permutation. The union bound gives

```math
\binom{a}{a/16}2^{-15a/16}
\le (16e)^{a/16}2^{-15a/16}\le 2^{-a/2}.
```

This suffices even summed over all $`2^r`$ sets. Each permutation has as many crossings into $S$ as out. Thus the boundary size is at least $`2a/16\ge4r`$. Complementation covers the other sizes. The graphs can be selected nonuniformly.

Associate a bit $`z_e`$ to each edge and a charge $`b_v`$ to each vertex, one charge one and the rest zero. At vertex $v$ require the parity of the bits on $`J_v=\partial\{v\}`$ to equal $`b_v`$. Every bit string violates some requirement, by summing the equations modulo two.

## One NOT and two test inputs

The independent data positions are $`(v,a)`$ with $`a\in\{0,1\}^{J_v}`$. For each edge $e$ there is one row with two groups indexed by $`0,1`$. Each group consists of independent pairs of ports. A group is ready if every column has a present port. A full row has both groups ready. The guard $G$ means that some row is full.

An orientation of a row has exactly one port present per column. Its bits decode to a table $`y\in\{0,1\}^{k\times2}`$, as specified below. Call an item $`(v,a)`$ bad for $y$ if the bits $`(y_{e,a_e})_{e\in J_v}`$ violate the requirement at $v$. With $x$ the input word, including data and ports, define the positive branches by the following rules.

* $B$ requires, for every item $`(v,a)`$, that its data bit is present or that at least one group $`(e,a_e)`$ for $`e\in J_v`$ is ready.
* $A$ requires a full row with either a double column or a present data item bad for the table of that row. Implement the ordinary bad-item formula by pushing NOTs to the leaves and using the two ports for the two literals. This is positive on arbitrary inputs. A full row with a double accepts by the explicit double test regardless of the formula's extension there.

Use $`F=A\lor(B\land\neg G)`$. The ordered frozen branches are $A$ and $`A\lor B`$. At a true low word choose an unready group $`p_e`$ in every row. Then $B$ forces every item $`(v,p|_{J_v})`$ present. On a larger word with a full row, either a double suffices or its decoded table must give a violation on the string $`z_e=y_{e,p_e}`$. That item is still present, so $A$ accepts. This proves monotonicity across the guard. The other comparisons use positivity. Different full rows need not agree in this argument.

To test positive formulas take $`p\in\{0,1\}^k`$ and a tuple $W$ of orientations, with all rows decoding to the same table $y$.

1. Alice keeps only the orientation group $`1-p_e`$ in each row, leaving group $`p_e`$ empty. Denote her visible orientation bits by $`\pi_p W`$. She sets exactly the data items $`(v,p|_{J_v})`$. Her word is low and passes $B$.
2. Bob uses $W$ in full and sets exactly the items that are **not** bad for $y$. His word is high and fails $A$.

All of Alice's ports are present for Bob. Any input equal to one for Alice and zero for Bob therefore names a particular violated vertex on $`z_e=y_{e,p_e}`$. We call such pairs compatible. [Boundary.lean](Boundary.lean) verifies the full-cube argument and the input witnesses under the hypothesis that some forced item is bad for every choice of $`p,y`$. The parity sum proves this hypothesis.

## Encoding all table bits at once

Put $`L=2k`$ and $`h=6L`$. Each group has $`h+L`$ vector bits and $L$ extra bits. In one row denote the two vectors by $u,v$, and the bitwise XOR of the two extra strings by $b$. Decode bit $`0\le j\lt L`$ of the table as

```math
b_j\oplus\bigoplus_{i=0}^{h-1} u_i v_{i+j}. \qquad (1)
```

A uniform orientation decodes to a uniform table because of $b$. Choose a uniform table $y$, then choose the rows of $W$ independently conditional on decoding to $y$. Choose $p$ independently and uniformly. This sampling is only a lower bound test.

**Two-view bound.** Let $`f_p(\pi_p W)`$ and $`f_{p'}(\pi_{p'}W)`$ be arbitrary functions into $`[0,1]`$. For any $`p,p'`$, let $`a_{pp'}`$ be their product mean on fully uniform orientations without conditioning. Then

```math
\left|\mathbb E[f_p f_{p'}\mid y]-a_{pp'}\right|\le
k\,2^{L-h/2}=k\,2^{-2L}. \qquad (2)
```

Replace the row laws one at a time, fixing all other rows. In a single row the density for decoding to $y$ relative to uniform is the sum over the $`2^L`$ binary characters of the decoded table XOR $y$. Indeed the sum is $`2^L`$ on zero and vanishes elsewhere. Its constant term gives the old mean. A nonconstant character indexed by $`\eta\ne0`$ has absolute correlation at most $`2^{-h/2}`$ with the product.

If both functions omit the same group, the extra bits there cancel the character exactly. Otherwise the functions see opposite groups. Fix the extra bits in the unconditioned character average. The remaining sign, up to a constant, is

```math
(-1)^{\sum_{i=0}^{h-1}u_i\sum_{j=0}^{L-1}\eta_jv_{i+j}} .
```

The $h$ linear forms on $v$ are independent. In any nonempty sum of their rows the smallest selected shift plus the smallest nonzero index of $`\eta`$ has coefficient one. Thus for uniform $v$ their joint value is uniform on $h$ bits. Cauchy–Schwarz over $u$ bounds the squared correlation of the two one-side functions by the probability that two independent $v$ vectors have the same list of form values, namely $`2^{-h}`$. Summing the nonconstant contributions over the rows proves (2).

## Signed weights eliminate all short common tests

For an edge set $T$ let $`\chi_T(z)=(-1)^{\sum_{e\in T}z_e}`$. Write $`\theta_S=(-1)^{\sum_{v\in S} b_v}`$. Use the following density relative to the sampling above, with $`z=z(p,y)`$.

```math
D(z)=\sum_{S:\ |S|\lt r/2}\theta_S\chi_{\partial S}(z).
```

The string $z$ is uniform for each fixed $p$. Only the empty set in this sum has empty boundary by connectivity, so the signed mass is one. The density has absolute value at most $`2^r`$.

Let $`H_v=D[\,v\text{ violated}\,]`$. Multiplication by the indicator means multiplication by $`(1-\theta_{\{v\}}\chi_{J_v})/2`$. The second part of this factor sends the term for $S$ to minus one half the signed term for $`S\triangle\{v\}`$, since both boundaries and charge signs compose by symmetric difference. Thus contributions cancel whenever both sets are below the cutoff. Only terms with sets of size $`r/2-1`$ or $`r/2`$ can survive. Every such boundary has size at least $`4r`$. Consequently in the character expansion of $`H_v`$,

```math
\widehat H_v(T)=0\ \text{ for }|T|\lt4r,\qquad
\sum_T\widehat H_v(T)^2=\mathbb E_z H_v(z)^2\le 4^r. \qquad (3)
```

The square identity follows by orthogonality on uniform bits. No positivity of the density is assumed.

## From a rectangle to a depth bound

A rectangle is the product of an Alice predicate $`f_p(\pi_p W)`$ and a Bob predicate $`g(y,W)`$. Suppose every compatible pair in it violates vertex $v$. Its signed mass is

```math
\mathbb E_{y,W}\left[g(y,W)\,\mathbb E_p f_p(\pi_p W)H_v(z(p,y))\right].
```

The squared magnitude is at most the second moment of the inner average. Expand using independent $`p,p'`$. Conditional on $y$, use (2) to replace the product mean of the two Alice predicates by $`a_{pp'}`$. The total absolute error is at most $`4^r k\,2^{-2L}`$. For the main term, uniform independent table bits give

```math
\mathbb E_y H_v(z(p,y)) H_v(z(p',y))
=\sum_{T:\ p|_T=p'|_T}\widehat H_v(T)^2 .
```

Two characters pair only if they use identical table coordinates. All terms are nonnegative, so the factor $`0\le a_{pp'}\le1`$ can be dropped for an upper bound. Since the probability of agreement on $T$ is $`2^{-|T|}`$, (3) gives a bound on squared mass of

```math
4^r k\,2^{-2L}+\sum_T 2^{-|T|}\widehat H_v(T)^2
\le 4^r(k\,2^{-2L}+2^{-4r})\le 2^{1-2r}. \qquad (4)
```

In a positive formula Alice follows a true child at each OR and Bob a false child at each AND, breaking ties deterministically. The current gate stays true for her and false for him. Each path imposes separate conditions on the two parties, so the leaves partition the compatible pairs into rectangles restricted to the promise. A nonempty leaf must be a data input naming a violated vertex. The mass of the full domain is one. Equation (4) and the triangle inequality force at least $`2^{r-1/2}`$ leaves. The same lower bound holds for the absolute coefficient sum of any real linear combination of such rectangle indicators equal to one on compatible pairs.

There are $`4k(h+2L)`$ port bits and at most $`r\,2^{194}`$ data bits. Thus $`N=\Theta(k^2)`$. For the source, each decoder bit uses a balanced XOR of $`O(k)`$ terms and hence $`O(k^2)`$ binary formula gates by expanding XOR as in [the first construction](formula.md#source-cost). A violation uses at most 194 such bits and constant additional formula overhead in copies per bit. Recompute the entire test separately for each row and item. The upper branch costs $`O(k^4)`$, the lower branch $`O(k^2)`$ and the guard $`O(k^2)`$. These asymptotic constants are large and independent of $k$. The source has depth $`O(\log N)`$ with balanced operations, and its one NOT acts directly on $G$. All raw bits are independent and the guard reads each port once. No random choices enter the source after choosing the graph.

Finally a binary circuit of depth $d$ unfolds to at most $`2^d`$ leaves. Thus the positive depth is at least $`r-1/2`$. By the [path count](formula.md#rectangles-and-leaves), a polynomial-size positive DAG must have $`\Omega(\sqrt N/\log N)`$ gates of fan-out greater than one on some path. A shared gate can collect many histories. The signed partition estimate does not charge it just once. See [verification and comparisons](checks.md) for the separate DAG question.
