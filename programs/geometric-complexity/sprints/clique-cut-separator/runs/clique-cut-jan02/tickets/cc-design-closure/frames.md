# A common deletion proof for overlapping groups

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [exact replay](frames.py) · [registered promise](../../../../MODEL.md)

A real projection gives one certificate that works at **every** reveal. A restricted inverse test recognizes such a certificate at polynomial cost. It accepts a two-hit example outside the [disjoint group test](../cc-design/correction.md#a-closed-family-including-both-opening-controls). Even the unrestricted projection family misses the genuine positive center of the [proper slice](../../reports/2027-01-02-proper.md).

## Parent implication

Write $s$ for the remaining size. A normalized state has nonnegative symmetric off-diagonal pairs $z$ with total $`\binom s2`$, diagonal zero and row sums $`(s-1)h_i`$. On a cut $S$ use $`F(S)=1-h(S)+z(E(S))`$. For $`s\ge3`$, reveal each positive $i$ with weight $`h_i/s`$. Suppose the size $s-1$ children have the same normalization, delete $i$, and obey

```math
 h^i_j=z_{ij}/h_i,\qquad t_{ijk}=h_i z^i_{jk}
        \quad\text{is symmetric in all indices}.                         \qquad (1)
```

Use zero for a missing branch and repeated indices in $t$. These are inclusion units. The ordered triple probability is $`t_{ijk}/[s(s-1)(s-2)]`$. A common law on $s$ positions is unnecessary for (1). A convex split per label is allowed if the child averages obey (1).

Reinsert $i$ as compulsory in its child, with singleton one and pairs $`h^i_j`$ to other labels. The average exactly recovers the parent. Singleton $j$ receives $`h_j/s`$ directly and $`(s-1)h_j/s`$ from the other branches. Pair $jk$ receives $`2z_{jk}/s`$ directly and the rest because $`\sum_i t_{ijk}=(s-2)z_{jk}`$ by symmetry and the degree equation. These identities hold also for zero rows. The reinserted loss equals the child's loss on a miss and the child's internal pair sum on a hit. Thus safety of all miss children suffices. At a parent tie **every** positive reinserted loss vanishes. More generally after reinserting several compulsory labels, if $c$ of them are hit and $D$ is the remaining cut, the loss is

```math
 g(c)+(c-1)h(D)+z(E(D)),\qquad g(c)=(c-1)(c-2)/2 .
```

For $`c\ge1`$ every summand is nonnegative. Reinserting previous labels commutes with averaging. At size two the pairs themselves give a probability law, so the loss is an average of $g$. In fact a tree with genuine leaves and exact averaged reinsertion has a genuine root, by reinserting into the laws and mixing backwards.

## The invariant

Take a real symmetric projection $P$ of rank $`m\ge s`$ on the labels, and put

```math
 h_i=\frac{s}{m}P_{ii},\qquad
 z_{ij}=\frac{s(s-1)}{m(m-1)}(P_{ii}P_{jj}-P_{ij}^2).
```

Positive semidefiniteness gives the entry signs. Trace $m$ and $`\sum_j P_{ij}^2=P_{ii}`$ give the required totals and degree equations. For any positive reveal put

```math
 P'=P-P_{\cdot i}P_{i\cdot}/P_{ii}.
```

The subtracted term projects onto one line of the image, so $`P'`$ is a projection of rank $m-1$ with row $i$ zero. At sizes $s-1,m-1$ its formula gives exactly (1). The diagonal gives the singleton equation. Expanding a three-by-three principal determinant along the pivot $`P_{ii}`$ yields

```math
 h_i z^i_{jk}=\frac{s(s-1)(s-2)}{m(m-1)(m-2)}
             \det P_{\{i,j,k\},\{i,j,k\}}.
```

The identity includes a zero pivot by its zero row. This proves closure simultaneously, with no enumeration of histories. The disjoint group rule uses rows $`\sqrt{p_i}\,e_{b(i)}`$ of an orthonormal column frame $V$, one basis coordinate per group $`b(i)`$, with $`P=VV^\top`$. The new invariant allows several coordinates per row.

## Recognition from the signed fields

The following is a **sufficient root test**. A child inherits the projection itself, with no sparsity requirement. At the root decode both unsigned fields on every edge, reject any negative difference and accept the all-zero array. Otherwise normalize as in the registered promise. For each integer $m$ from $s$ to $k$, compute

```math
 d_i=mh_i/s,\qquad q_{ij}=d_i d_j-\frac{m(m-1)}{s(s-1)}z_{ij}
 \quad(i\ne j).
```

Require $`0\le d_i\le1`$, $`q_{ij}\ge0`$ and $`\sum_{j\ne i}q_{ij}=d_i(1-d_i)`$. The trace is automatic. Seek a sign bit for each nonzero off-diagonal entry with square $`q_{ij}`$, shared by both orientations. The remaining projection equations are

```math
 (d_i+d_j-1)P_{ij}+\sum_{a\ne i,j}P_{ia}P_{aj}=0.
```

Limit each equation to at most three nonzero terms. Their squared magnitudes are rational and their signs are affine parities of the unknown bits. Ignore an empty equation and reject a singleton. Two terms must have equal squares and opposite signs. With three terms let $a$ be the largest square and $b,c$ the others. Require

```math
 a-b-c\gt0,\qquad (a-b-c)^2=4bc.
```

These say exactly $`\sqrt a=\sqrt b+\sqrt c`$. Require each smaller term to oppose the largest. All requirements together are linear equations over the two-element field. Accept if some rank passes with consistent signs. A consistent choice gives a real symmetric idempotent as required. No signs are guessed in a real lift. Different valid signs or ranks do not require different answers for the same array. One can choose the first passing rank and set free bits to zero. The old group test can be included by disjunction to cover dense within-group blocks.

Let $`w=dJ`$ be the unsigned width. For each rank use a common denominator for the diagonals, its square times a fixed integer factor for all $q$, and bounded powers of these for the magnitude tests. All numerators and denominators have $`O(w+\log k)`$ bits, including sums over labels. Scanning all terms and retaining three with their edge indices costs $`O(k^3(w+\log k)^2)`$ bounded fan-in gates per rank by schoolbook arithmetic, with another $`O(k^4(w+\log k)^2)`$ sufficient to write the dense parity rows by index comparisons. For $`O(k^2)`$ rows and columns, scan for a pivot per column, conditionally exchange it into the next available row and eliminate, testing for inconsistent rows. Even multiplexing each exchange by scanning every source for every destination uses $`O(k^8)`$ gates per rank. The all-rank bound $`O(k^9(w+\log k)^2)`$ covers decoding and the group disjunction. Generate these fixed loops and the [grid constants](../../../../controls.py) by integer operations in polynomial bit time, with polynomial output length including wire addresses. All branches are total using a dummy positive denominator for bypassed inputs. Use $2N$ input cube inequalities and equations for NOT and the final output. For each AND with inputs $x,y$ and output $v$ charge **four** inequalities, $`v\ge0`$, $`v\ge x+y-1`$, $`v\le x`$ and $`v\le y`$. The first is needed when both inputs are zero. Binary inputs force every wire. Coefficients are bounded integers. The projection and its real Schur updates prove the implication for this **restricted** positive set. No child arithmetic, auxiliary integral sign constraint or random sample is part of the lift. Failure to recognize a genuine array is the outstanding coverage problem.

## Adverse examples

Use three disjoint copies of the two columns

```math
 (1/\sqrt2,0,1/2,1/2)^\top,\qquad
 (0,1/\sqrt2,1/2,-1/2)^\top .
```

With $s=m=6$ pad the twelve labels by six zeros. Independently drawing from each column's squared entries collides within a block with probability $1/8$. The projection instead gives paired choices $12,34$ of probability $1/4$ each and the four others of probability $1/8$ each. Take the product across blocks. Cross-block pairs have probability $1/4$. Every nonzero label has singleton $1/2$. The old rule would require singleton groups since every such pair is positive, so it would make all pairs equal. Here the signs test has at most two terms per equation. Every whole block has two hits, including after each positive sequence of reveals missing that block. Repeating the construction over $b$ blocks gives $`4^b`$ different supports after one reveal in each block, since every other label in a hit block remains possible.

Condition the product separately on even and odd parity of inclusion of the three first labels. These fair independent bits remain pairwise uniform under either conditioning, and any two blocks retain their joint law. The two hidden laws therefore have identical input. They give the first-label triple probabilities zero and $1/4$. The common projection gives $1/8$. [Exact replay](frames.py) checks both laws, the root test, all 1,331 distinct positive prefixes as unordered sets using the block minors, and all 360 nonempty prefixes missing a specified block, summed over blocks.

The [strict two-block perturbation](../cc-design/correction.md) with singleton total $3/2$ in the first block and internal pair total $`1/2-\delta/8`$ has negative loss $`-\delta/8`$ for every $`\delta\gt0`$ in its range. No projection certificate can accept it. The same holds after the [positive fixed-singleton embedding](../../reports/2027-01-02-proper.md) at `608eaafd4d17b252226883710401d01e0c3711fc` by its equation (1), after clearing denominators within the grid.

There is a stronger coverage failure. Every allowed projection has $`z_{ij}\le h_i h_j`$ since $`m\ge s`$. In the embedding write $b=3r+2$ for the number of endpoint pairs. For two mates the singleton probabilities are $`1/(2b)`$ and the joint is $`1/(4b)`$, from the center's whole-pair type. None of these entries changes. Even the genuine center fails. This excludes **any** mixture of pairwise negatively correlated states holding these singletons fixed. Allowing the means to move, averaging $`z_{ij}\le h_i h_j`$ with weights proportional to the component's $`h_i`$ in the conditional ratio shows that some positive component must have $`h_j\ge1/2`$. The displacement cannot be uniformly small.

## Source boundary

Projection sampling, inclusion probabilities and negative correlations are established ingredients. See [Loonis and Mary, sections 2.1–2.2, equations (1)–(3) and Proposition 2.1](https://arxiv.org/pdf/1510.06618#page=3) and [Kulesza and Taskar, 2011, Algorithm 1 and the fixed-size construction](https://www.alexkulesza.com/pubs/kdpps_icml11.pdf#page=2). The scaled projection formula can equally be obtained by uniformly thinning a projection sample of rank $m$ to size $s$. [Urschel, Brunel, Moitra and Rigollet, 2017](https://proceedings.mlr.press/v70/urschel17a.html) recover signs via higher inclusion moments on cycles. Here there are only two observed orders and the sparse projection equations constrain the signs. The test, its bit cost and the overlap and coverage checks are the comparisons made here. No priority or independent review claim.
