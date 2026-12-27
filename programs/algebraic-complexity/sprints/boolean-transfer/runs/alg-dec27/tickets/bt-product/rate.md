# A quantitative upper bound with growing degree

The [first upper bound](upper.md) used a fixed number of groups. We can make it quantitative by sending sets of identifiers between groups. With the independent crossing premise below, the exact size bound for both read-once factors in the original question is

```math
 N^{O(k/\sqrt{\log(2+k)})}\qquad(2\le k\le N).
 \qquad (9)
```

In fact write $`M=N+s+2`$ for the universe size plus the total number of gates of two DAGs computing multilinear factors, plus two. Then (9) holds with base $M$. The read-once case follows by pruning, since then $M=O(N)$. All logarithms here are binary except in exponential tail estimates. The conclusion is nonuniform and concerns formal polynomials. There is no bound on the time to find the circuits. This proof does not assume EXT-UP or a convergence rate for an asymptotic exponent.

## The external identity

**EXT-CROSS · EXTERNAL-PREPRINT.** We use [Zhou, arXiv:2611.38525v3, Lemma 6.6, pp. 104–107](https://arxiv.org/pdf/2611.38525v3#page=105) over $`\mathbb F_2`$. For $`\lambda\ge1`$ and four indices of size $`2^\lambda`$, suppose that

```math
 {\bf1}_{x=v}{\bf1}_{y=u}=\sum_{\nu} A_\nu(x,y,u,v)
```

with at most $`(\lambda+1)^{O(1)}`$ pieces. Each nonzero piece has two simultaneous rank factorizations, of lengths $R$ across $`xy\mid uv`$ and $S$ across $`xu\mid yv`$, with

```math
 R,S\le 2^{2\lambda},\qquad
 \log(RS)\le 2\sqrt2\,\lambda+O(\log(\lambda+1)).
 \qquad (10)
```

The cited statement uses integral matrices, so reduction modulo two suffices. We need the **same piece** to have both factorizations. All constants in these bounds are absolute.

We follow the rectangular crossing recursion of Zhou, Theorem 6.7, and the routing of Theorem 6.5. Our use needs simultaneous control of order and width. For that reason we give the finite gate accounting directly. The argument uses the whole width in (10) and allows arbitrary preselected coefficients at field inputs.

## Finite complete-graph bound

For $r$ sites let $`F(r,\lambda)`$ be the binary logarithm of one plus exact circuit size for the state sum of the complete graph with $`2^\lambda`$ labels on every edge and independent vertex tables. There is an increasing sequence $`r_j`$ with $`\log r_j=\Theta(2^j)`$ on which

```math
 F(r_j,\lambda)\le e_j r_j^2\lambda,
 \quad e_j=O(2^{-j/2}),
 \quad \text{for every integer }\lambda\ge r_j^2.
 \qquad (11)
```

Choose a sufficiently large fixed integer $a$ and use

```math
 r_0=2^a,\qquad r=r_j,\qquad
 g=r\,2^{4j+a},\qquad r_{j+1}=g^2,\qquad
 \zeta=2^{-j-5},\qquad \rho=1/\sqrt2 .
```

Indeed $`\log r_{j+1}=2\log r_j+8j+2a`$ gives the asserted growth by summation after division by $`2^{j+1}`$. Brute force gives (11) at $j=0$ with an absolute constant. For the inductive step take $`\lambda\ge g^4`$, and put $`W=g^4\lambda`$, $P=W/g$. All hidden constants in the step are independent of $j,g,\lambda$.

**Orienting a branch.** Place the $`g^2`$ sites on a square of side $g$. Each edge whose endpoints differ in both coordinates is a diagonal of a unique rectangle. Pair it with the other diagonal. For each rectangle apply (10) to the four incidence indices in row-major order. Expand the sum, at logarithmic cost $`O(g^4\log(\lambda+1))=O(W/r)`$ for the number of branches. Within one branch one may group sites either by rows or by columns. In the row version each rectangle supplies a single rank label of size $R$ between two rows, with one local factor at each end. The column version uses $S$. Both contractions give precisely this branch.

Bundle the labels for each pair of rows, rounding the logarithm of their total dimension up once and excluding invalid codes by zero entries. The width per pair is at most $`g\lambda+2\binom g2\lambda=g^2\lambda`$. The same holds for columns. Each weighted degree is at most $P$. Let $U$ be the smaller of the two total degrees, counting every edge twice. By averaging, with $`\binom g2^2`$ rectangles,

```math
 \begin{aligned}
 U&\le 2g\binom g2\lambda+
       \binom g2^2\big(2\sqrt2\,\lambda+O(\log(\lambda+1))\big)+O(g^2)\\[0pt]
  &\le (\rho+O(1/g))W .
 \end{aligned}
 \qquad (12)
```

The last step uses $`\lambda\ge g^4`$. Retain the cheaper orientation. Each table of the new $g$ sites can be prepared by enumerating all of its boundary codes and all incidence labels of the $g$ original vertices it contains, checking the straight edges and multiplying the fixed local factors. The two lists each have at most $P$ bits. The number of factors per assignment is polynomial in $g$. Thus all these table gates cost $`2^{O(P)}`$ in total.

**Grouping.** Write $`w_{uv}`$ for the chosen widths, $`w_{vv}=0`$, and $`d_v=\sum_u w_{vu}`$. Assign each of the $g$ sites independently to a uniform group in $[r]$. There is a choice such that for every group $J$ and every $v$,

```math
 |J|\le(1+\zeta)g/r,\qquad
 \sum_{u\in J}d_u\le(U+\zeta gP)/r,\qquad
 \sum_{u\in J}w_{vu}\le (d_v+\zeta P)/r .
```

For a vector of $g$ weights in $[0,1]$, the moment generating function of the sum in one group is bounded by $`\exp((\exp(t)-1)\sum_i w_i/r)`$ for $t\ge0$, by convexity and independence. Taking $`t=\zeta/2`$ and using $`\exp(t)-1-t\le t^2`$, the probability of exceeding the mean by $`\zeta g/r`$ is at most $`\exp(-\zeta^2 g/(4r))`$. Apply this to ones, degrees divided by $P$, and each width row divided by $P/g$. A union bound works because $`(g+2)r\exp(-\zeta^2g/(4r))\lt1`$ for sufficiently large fixed $a$, uniformly in $j$ by the recurrence.

Between any two distinct groups $I,J$ the total width is at most

```math
 \frac{\sum_{v\in I}d_v+|I|\zeta P}{r}
 \le\frac{U+3\zeta W}{r^2}.
```

The boundary and internal labels incident to a single group have at most $O(W/r)$ bits, by the degree bound. Thus all group tables can be prepared by enumeration in $`2^{O(W/r)}`$ gates. Empty groups supply one.

Pad all quotient edges to the maximum of the largest resulting width and $`r^2`$, calling this integer $b$. Set entries with nonzero padding bits to zero. By (12),

```math
 r^2 b \le (\rho+O(\zeta))W ,
```

since $`1/g=O(\zeta)`$ and $`r^4/W=O(\zeta)`$. The induction applies at width $b$. Feed in the computed table entries as polynomials. Adding the costs of the preparations and contraction per branch, and summing over the branches, gives (11) with an absolute $C$ and

```math
 e_{j+1}=(\rho+C\zeta)e_j+C/r_j .
```

After division by $`\rho^{j+1}`$ the multiplicative errors have bounded product and the additive errors have finite sum. This proves (11).

## Matching via sorted subsets

Use the marked expansion (1) and the two ordered shapes of [the first argument](upper.md). The result there up to and including the description of path weights is independent of EXT-UP. For each $`1\le t\le k`$ the shapes have at most $4t$ nodes in total, degree at most three, and states of size $O(M)$. Use the largest $`r=r_j\le k^{1/5}`$, assuming $k$ is large enough. Thus $`\log r=\Theta(\log k)`$. Distribute the shape nodes cyclically among these groups **in advance**, with at most $`4\lceil k/r\rceil`$ nodes per group. Use the crossing state-pair wires of the first argument.

For the read-once case, let $`S_i`$ and $`T_i`$ be the two sets of leaf identifiers in group $i$ of a given state assignment. We have to check that their respective unions are equal. Each family is internally disjoint. Guess only the sizes $`c_{ij}`$ of $`S_i\cap T_j`$, with row and column sums equal to the prescribed leaf counts. For each ordered pair send a strictly increasing list of $`c_{ij}`$ identifiers from group $i$ to group $j$, using the same local list when $i=j$. At $i$ insist that the outgoing lists partition $`S_i`$, and that the incoming lists partition $`T_i`$. Include local lists among the summed internal indices.

For a valid matching the actual intersections, sorted, give one accepting choice of all lengths and all lists. Conversely each identifier in an outgoing list must occur in the receiving group's second set. Disjointness forces its destination and the incoming test requires full coverage. Thus the multiplicity is one even over the binary field. A count matrix has at most $`(k+1)^{r^2}`$ possibilities. The lists use $`O(\lceil k/r\rceil\log M)`$ bits per group, including incoming and outgoing.

**Variant for two DAGs.** Use the sorted identifier intervals from the last section of [the first proof](upper.md) with at most $`M^r`$ choices of endpoints. Treat the groups also as the destinations of these intervals. From each group route a sorted list for each tree to each interval, with two matrices of guessed lengths. Require that the lists partition the corresponding source leaves with their actual multiplicities. At an interval, check distinctness in each tree, equality between trees, prescribed cardinality, range and attainment of the upper endpoint. A duplicate in one tree must go to the same interval twice and fails. Valid sets force all endpoints, destinations, sizes and lists. The interval sizes are at most $`\lceil k/r\rceil`$, so the same bit bound holds. Empty intervals need no endpoint or test of attainment.

## Finishing the estimate

Each group now has weighted boundary degree at most $`P'=O(\lceil k/r\rceil\log M)`$ bits, including shape and matching wires. It can tabulate all its entries in $`2^{O(P')}`$ gates, by enumerating node states, boundary indices and local lists. Here take $P'$ to be a common upper bound of that order. Use the load routing from Zhou, Theorem 6.5. Bundle the bits between each unordered pair of groups. Split each bundle into $r$ nearly equal chunks. Route chunk $h$ through group $h$, directly if it is an endpoint. An intermediate group checks equality of the two copies. Each original label assignment determines the routed labels uniquely. On any host pair the width is bounded by $`2P'/r+2r`$ by summing over bundles incident to its two endpoints, allowing one rounding bit per chunk. A direct chunk is charged at its originating endpoint in this sum, with the two direct chunks charged one to each endpoint.

Pad the complete graph to common width

```math
 \lambda=\max\{r^2,\lceil 2P'/r\rceil+2r\}
          =O(k\log M/r^2).
```

Indeed $`r^5\le k`$. At the new tables use zeros for failed equality or padding tests and otherwise reuse the original table values. Even explicit tabulation costs $`2^{O(P')}`$ gates. By (11), the logarithmic cost of one contraction is at most $`O(k\log M/\sqrt{\log k})`$. The polynomial preparation, shapes, endpoints, length matrices and final summations add at most

```math
 O\left(\log M + k + r\log M+r^2\log(k+1)+k\log M/r\right)
```

to a logarithmic upper bound. This is absorbed since $`M\ge k`$ and $`\log r=\Theta(\log k)`$. For the bounded range of smaller $k$ enlarge the constant and use the cofactor estimate. This proves (9).
