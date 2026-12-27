# A sufficient graph estimate with an elementary crossing identity

**Formal upper bound, candidate.** There is an absolute $`\beta\gt0`$ such that in the [output-degree model](transfer.md) the exact gate count for the canonical representative satisfies

```math
 C(L(f))\le M^{O(1+D/(\log(2+D))^\beta)} .
 \qquad (9)
```

All logs are binary. The following derivation uses no unproved tensor upper bound as a premise. It gives a smaller log saving than [CONTEXT's finite argument](../bt-product/rate.md) with Zhou's integral crossing lemma. This is a comparison proof, open to separate review.

**Lineage.** The rectangular recursion and grouping by type follow [Claude, Section 4 and Appendix A](https://github.com/anthropics/formal-math/blob/16a5ce41304fcdaea4e0be7c132e1c361dc26da5/eth/paper.pdf), [Zhou v3, Theorems 6.5 and 6.7](https://arxiv.org/pdf/2611.38525v3#page=107) and the finite accounting of CONTEXT. The scaled identity in the cited Section 4, equation (31), has a factor of two. We use an unscaled split already present in [Bulgaru v4, Section 2 and proof of Theorem 1.4](https://hexagonmath.org/pdf/2612.00814v4). That manuscript studies the sum of geometric means of ranks. We only need the elementary upper estimate proved below. Nothing here uses optimality, a lower bound, or a border assertion.

## Four labels suffice

For $q=4$ labels let $`S=[x=v][y=u]`$, $`A=[x=y][u=v]`$, $B=S-A$. Use the two matrix cuts $`xy\mid uv`$ and $`xu\mid yv`$. The lengths of exact rank factorizations can be taken to be

```math
 \begin{array}{c|cc}
  & xy\mid uv & xu\mid yv\\[0pt]
  A&1&16\\[0pt]
  B&16&6
 \end{array}
```

The first entry is immediate, and $16$ works for any such matrix by expanding in rows. In the second cut $B$ is swap minus identity. On equal pairs it vanishes. On $(a,b),(b,a)$ for $`a\ne b`$ the block has rows $(-1,1)$ and $(1,-1)$. These are six disjoint rank-one blocks also in characteristic two. [Crossing.lean](Crossing.lean) checks the identity over that field. To compare conventions with Bulgaru, take matrix row $(x,u)$ and column $(v,y)$. Then $S$ is identity and $A$ is flip. Partial transposition of the second matrix coordinate gives the other cut up to ordering. The flip and its residual suffice even in characteristic two, where that preprint reports a sharper three-term price $`6+2\sqrt{15}`$.

Write $`\theta=4+4\sqrt6\lt16`$, $`\rho=(\log\theta)/4\lt1`$. A crossing of $`\lambda=2t+e`$ bits, $`e\in\{0,1\}`$, is $t$ independent copies with one additional bit crossing if $e=1$. In the expansion of $`(A+B)^{\otimes t}`$, group by the number $h$ of copies of $B$. For the **same** resulting piece the two lengths are bounded by

```math
 R_h\le 4^e\binom th 16^h,\qquad
 S_h\le 4^e\binom th 16^{t-h}6^h .
```

Indeed tensor products multiply lengths and adding matrices concatenates the factorizations. The last bit has lengths at most four in both cuts. Either length can always be capped separately at $`2^{2\lambda}`$ by the row expansion. Thus there are $t+1$ pieces, each with

```math
 \sqrt{R_h S_h}\le 4^e\binom th 4^{t-h}(4\sqrt6)^h
       \le 4^e\theta^t,\qquad
 \log(R_hS_h)\le 4\rho\lambda+4 .
 \qquad (10)
```

The inequalities concern integer lengths and use no division in the field. A zero piece can be omitted. This weaker analogue of [Zhou, Lemma 6.6](https://arxiv.org/pdf/2611.38525v3#page=105) will suffice.

## A simultaneous bound in order and width

Let $`F(r,\lambda)`$ be the logarithm of one plus the minimum number of gates for the state sum on $`K_r`$ with independent vertex entries and one common $`\lambda`$-bit label per edge. The state sum is the sum over all edge assignments of the product of the selected entries, one per vertex. It is a polynomial in the table variables. We prove for a sufficiently large fixed $`r_0`$, $`r_{j+1}=r_j^{16}`$ and $`\rho'=(1+\rho)/2`$ that

```math
 F(r_j,\lambda)\le e_j r_j^2\lambda,\qquad
 e_j=O((\rho')^j)=O((\log r_j)^{-\alpha}),\qquad
 \alpha=-\log(\rho')/4\gt0,\qquad \lambda\ge r_j^2.
 \qquad (11)
```

Enumeration starts the induction with a constant $`e_0`$. Put $`r=r_j`$, $`g=r^8`$, and consider order $`g^2=r_{j+1}`$ at $`\lambda\ge g^4`$. Put $`W=g^4\lambda`$.

**Crossings.** Arrange the sites in a square of side $g$. Every pair of diagonal edges on a rectangle is exactly one crossing between the four local incidence labels. All edges off the rows and columns occur this way once. Expand (10) separately on each rectangle, in row-major vertex order. The log of the number of branches is $`O(g^4\log(\lambda+1))=O(W/r)`$, since $`\lambda\ge g^4`$. Fix a branch. Use either the row factorizations everywhere or the column factorizations everywhere. In the row version the two halves of each factorization are local to two rows and share one new rank index. The column version gives the same polynomial for this branch.

Between any two rows bundle the $g$ vertical labels and the $`\binom g2`$ rank indices into one label. Round up the log of the product of dimensions once, setting invalid entries to zero. The width is at most $`g\lambda+2\lambda\binom g2=g^2\lambda`$. The same holds for columns. For each orientation sum the weighted degrees, counting both ends of an edge. Averaging the two sums and choosing the smaller gives, by (10),

```math
 U\le 2g\binom g2\lambda + \binom g2^2(4\rho\lambda+4)+O(g^2)
   \le (\rho+O(1/g)) W .
 \qquad (12)
```

Here the first term counts straight intergroup labels. In the chosen orientation a group has $g$ original sites, hence at most $W/g$ bits of original incidences and at most $W/g$ bits of boundary codes. For each boundary code sum over original incidences, enforce straight-edge consistency and multiply the selected entries and local rank factors. There are polynomially many factors per summand. Thus $`2^{O(W/g)}`$ gates suffice for **all** these group tables. Rank factors at given indices are field constants. The tables can be substituted as polynomials.

**Balancing by a second moment.** Let $`w_{ij}=w_{ji}\le W/g^2`$ be the bundled widths on the $g$ groups, with zero diagonal. Assign their vertices independently to $r$ classes with equal probabilities. For distinct classes $a,b$ let

```math
 Z_{ab}=\sum_{i\ne j}w_{ij}[\chi(i)=a][\chi(j)=b].
```

Each crossing edge of the two classes is counted once, and $`\mathbb E Z_{ab}=U/r^2`$. Indicators from disjoint ordered pairs are independent. There are at most $`4g^3`$ ordered pairs of ordered pairs sharing a vertex. Bounding each covariance in absolute value by one gives $`\mathrm{Var}(Z_{ab})\le4W^2/g`$. Fix $`\delta=(\rho'-\rho)/3`$. The chance that any $`Z_{ab}`$ exceeds $`(U+\delta W)/r^2`$ is at most $`4r^6/(\delta^2 g)`$ by Chebyshev and a union bound. The chance any class contains more than $`2g/r`$ vertices is at most $`r^2/g`$ by the same argument with variance at most $g/r$. Their sum is below one for sufficiently large $`r_0`$. Use any successful partition for this branch. The resulting circuit is deterministic and independent of the values of its input entries.

**Induction.** A class has at most $`2W/r`$ bits of incident labels including internal edges, by its vertex count and the degree bound. Sum over internal labels for each boundary assignment. Empty classes give one. This takes $`2^{O(W/r)}`$ gates altogether. Pad every pair to common width $`b=\max\{r^2,\max_{a\ne b}Z_{ab}\}`$, enforcing zero padding. By (12),

```math
 r^2b\le \max\{r^4,U+\delta W\}\le \rho' W
```

after increasing $`r_0`$ if needed. Even listing all padded tables explicitly costs $`2^{O(W/r)}`$ since $`rb\le W/r`$. Apply (11) at order $r$ and width $b$. Its premise holds even for a branch with no crossing indices. Adding preparation and contraction gates and summing over the branches gives the induction with

```math
 e_{j+1}=\rho' e_j+C/r_j
```

for an absolute $C$. The series of $`1/(r_j(\rho')^{j+1})`$ converges, so division by $`(\rho')^{j+1}`$ proves (11). This is a finite bound. No convergence rate for any asymptotic tensor exponent was used.


## Routing the read-once case

For completeness we apply (11) via [CONTEXT's two read-once expansions and matching rule](../bt-product/upper.md). The slowly growing choice of group count below permits their original enumeration of destinations. It suffices because [the slot construction](transfer.md#one-pair-of-read-once-formulas) already handles arbitrary source DAGs.

Let $A,B$ be read-once on $N$ variables with smaller degree $k$, pruned to linear size as in [the cost argument](transfer.md#cost-and-quantifiers). For a set $T$ of distinct indices let $`D_T`$ differentiate once in each of those variables. The following formal identity over $`\mathbb F_2`$ holds by checking monomial pairs. A common variable contributes $`x_i^2+(x_i+x_i^2)=x_i`$ after summing its two choices.

```math
 L(AB)=\sum_{t=0}^k\sum_{|T|=t}(D_T A)(D_T B)
                      \prod_{i\in T}(x_i+x_i^2).
 \qquad (13)
```

The $t=0$ term is immediate. For $`t\ge1`$ mark the unique leaves of each tree for $T$ if they exist. A branch with marks in both children contributes zero at addition and splits at a product. A branch with marks on just one side passes to that side with weight one at addition or the unmarked sibling at a product. Suppress all such paths, including the initial path. The two ordered shapes have $t$ leaves each. Enumerate at most $`16^t`$ pairs of shapes. A node state specifies its original vertex. Require multiplication branches, variable leaves, and descent of each child from the corresponding port. Give each edge the product of its suppressed weights starting at the prescribed port and ending just before the child state. Include the initial path from the root and the factors in (13) on the first tree's leaves. Prepare all path polynomials in $`O(N^3)`$ gates. Each embedding has distinct leaf names in each tree by disjointness at the first branching ancestor. Conversely a chosen set of leaves forces every branching ancestor and every path. This includes a single leaf.

Take $`r=r_j`$ largest with $`r\le2^{\sqrt{\log k}}`$ for sufficiently large $k$, so $`\log r=\Theta(\sqrt{\log k})`$ and $`r^4\le k`$. Distribute internal vertices of each shape and the first list of leaves cyclically among the $r$ groups. Enumerate at most $`r^t`$ assignments of the second list to groups with the same leaf counts. At each group require equality of its two sets of leaf identifiers. The global distinctness within each tree forces the assignment uniquely in any valid match. This charges no permutation factor.

There are at most $`4\lceil k/r\rceil`$ vertices per group, of degree at most three. Represent each intergroup edge by the ordered pair of endpoint states on $`O(\log N)`$ bits. At each group enumerate its vertex states and boundary labels. Check the endpoints, local matching and internal descents, and charge a crossing path weight at its parent using both states. Sum the valid local products at each boundary assignment. This gives tables of total preparation cost $`2^{O(P)}`$, with $`P=O((k/r)\log N)`$ a common upper bound on the incident bits per group. Each legal global assignment extends uniquely to the labels. Invalid codes have weight zero.

To use (11), bundle all bits between each unordered pair first. Split that bundle into $r$ chunks differing in length by at most one. Route chunk $h$ via vertex $h$, directly if it is an endpoint. An intermediate table checks equality of the two copies. For a host edge $ab$, count one chunk via $b$ from each bundle incident to $a$, and one via $a$ from each bundle incident to $b$. This counts the two direct chunks of the $ab$ bundle separately and all routed chunks once. Hence its width is at most $`2P/r+2r`$. Pad with required zeros to

```math
 \lambda=\max\{r^2,\lceil 2P/r\rceil+2r\}=O(k\log N/r^2).
```

Every old assignment again extends uniquely, and all tables fit in $`2^{O(P+r^3)}`$ gates, including padding. This is the two-step routing of Zhou's Theorem 6.5 applied directly to independent indeterminates.

Equation (11) now costs at most $`O(k\log N/(\log k)^{\alpha/2})`$ in logarithmic size. The extra logarithmic cost for all preparations and summations is at most

```math
 O\big(\log N + k + k\log r + (k/r)\log N + r^3\big).
```

This is absorbed because $`N\ge k`$ and $`0\lt\alpha\lt1`$. Bounded $k$ uses the cofactor formula (8) of [the reduction](transfer.md). We obtain the read-once estimate with $`\beta=\alpha/2`$. Since the reduction enlarges the parameter by at most a constant factor and the base only polynomially, the same estimate gives (9).

**Scope.** This weaker saving suffices for the qualitative question. The sharper power $1/2$ on the logarithm in the [separate quantitative bound](../bt-product/rate.md) still uses the stronger simultaneous rank estimate and more efficient grouping there. Exact arithmetic circuits permit all the table substitutions above. A scalar evaluation procedure, a rank bound just for each piece's preferred cut, or a degeneration without an exact realization would not justify those steps.

## Verification

[Crossing.lean](Crossing.lean) verifies all four-label coefficients in characteristic two and the strict numerical saving. The identity uses `propext` and the numerical inequality has no axiom dependencies. [crossing.py](crossing.py) builds both binary flattenings of every grouped piece for widths one through four. It checks recombination coefficient by coefficient and verifies both rank bounds. At width three the pairs of ranks are $(4,64)$ and $(64,24)$, including the leftover bit. At width four they are $(1,256)$, $(30,120)$ and $(256,36)$. It also checks the load count on $648$ examples, including direct chunks on two vertices and zero demands. The induction, balancing and gate counts are mathematical arguments outside these finite checks.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree
python3 -B "$d/crossing.py"
"$HOME/.elan/bin/lean" +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true "$d/Crossing.lean"
```
