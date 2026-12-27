# Testing a sparse set of images

Use the [planting criterion](planting.md) with the accepted **attainable** images for a single seed forming a set $`A\subseteq\{0,1\}^L`$. Assume $`|A|\le K`$, where $`K\ge1`$ is an integer independent of the seed. Put $`k=\lceil\log_2 K\rceil`$. Empty sets admit the constant score one. All identifications and coefficients below can depend on the seed. No step inspects the input before the seed is chosen.

## An arbitrary sparse set

Fix a real tradeoff parameter $`T\ge2`$. For any function $`v:A\to[-1,1]`$ on a nonempty set there is an interpolating function $H$ on the full cube with these properties.

* $H$ is a real linear combination of signed adaptive output tests in $`[-1,1]`$, each reading at most $`h=\lceil T\ln K\rceil`$ positions, with total absolute coefficient at most $`C=(1+2L)^j`$ for $`j=\lfloor\log_T K\rfloor`$.
* The extension operator is linear in $v$ and takes the constant one on $A$ to the constant one everywhere.

Here is the recursion. A singleton needs just a constant. Otherwise let $s$ be the size of the current set and take its coordinatewise majority string $b$, with ties broken in advance. Put $`A_i=\{a\in A:a_i\ne b_i\}`$, using $A$ for the current set.

**Balanced split.** If some $`|A_i|\ge s/T`$, ask position $i$ and use the corresponding child extension, one for each side of the split. This step does not increase the larger coefficient budget of the two children. Indeed if each budget is at most $`C'`$, divide each expansion by $`C'`$ and realize it as an expectation of signed tests, padding unused probability with the zero test. Sample a test for each child, ask position $i$ and perform the selected test. Multiplying the resulting mixture by $`C'`$ suffices. These coins describe a convex combination in the analysis. They do not change the encoder.

**Imbalanced step.** Now every $`|A_i|\lt s/T`$. Let $`v_0=v(b)`$ if $`b\in A`$ and otherwise use the value at a fixed point of $A$. For nonempty $`A_i`$ recursively extend
```math
 u_i(a)=\frac{v(a)-v_0}{2\,\mathrm{dist}(a,b)}
```
on $`A_i`$, where distance counts differing positions. This has magnitude at most one. With $`U_i`$ the extensions, put
```math
 H(y)=v_0+2\sum_{i:A_i\ne\varnothing}\mathbf1[y_i\ne b_i]U_i(y).
```
At a point of $A$ other than $b$ the number of contributions cancels the distance. At $b$ every summand vanishes. If the child budgets are at most $`C'\ge1`$, the new budget is at most $`1+2LC'\le(1+2L)C'`$. Multiplying a test by the coordinate indicator requires at most one extra read.

All splits and basepoints depend only on the set. The extension is linear by induction, and a constant input has zero residuals at the imbalanced steps. Every descent shrinks the set size by a factor at most $`1-1/T\le\exp(-1/T)`$, so a branch has at most $h$ steps. Each imbalanced step shrinks the size by a factor at most $`1/T`$. There can be at most $j$ such steps on any branch. This proves the budgets. See [comparisons with partial identification](checks.md).

Write $`H_a`$ for the extension of the indicator of $a$ on $A$. Their sum is one **on the whole cube**. Define
```math
 S(y)=K\sum_{a\in A} H_a(y)^2\,\mathrm{dist}(y,a).
```
It vanishes on $A$. Outside $A$ all distances are at least one, and Cauchy–Schwarz gives $`K\sum_a H_a(y)^2\ge1`$. Expanding the squares and distances gives permissible parameters
```math
 q=2h+1,\qquad B=K^2 L(1+2L)^{2j}.
```
A product of signed tests is a signed test using at most the sum of the read counts. The [planting criterion](planting.md) now yields
```math
 M=m/8\ge256\lceil\log_2(8B)\rceil,\quad
 \varepsilon\le 1/(64B^2)
 \quad\Longrightarrow\quad d\gt\frac{m}{1024(2h+1)}.
```
For $`T=2`$ every step reduces the size to at most half, so one may tighten $h$ to $k$. This gives $`d=\Omega(m/(k+1))`$ once $`\log_2(1/\varepsilon)`$ exceeds a sufficiently large constant times $`(k+1)\log_2(2L)`$ and $`\log_2 B=o(m)`$.

**Tuning the error.** Suppose $`L=m^{1+o(1)}`$ and $k$ is polynomial in $w$. Write $`E=\log_2(1/\varepsilon)`$. Then
```math
 \log_2 B=O\left(k+w+\frac{kw}{\log_2 T}\right).
```
If $`E/(k+w)\to\infty`$ choose $`\log_2 T=\max(1,w/\sqrt{E/(k+w)})`$ for positive error. It is $`o(w)`$, and the last term is $`o(E)`$. Thus the finite conditions hold eventually, and $`d\ge m^{1-o(1)}`$. Zero error permits $`T=2`$ immediately. The condition is sufficient. It does not give a construction at larger error.

## When the polynomial miss rate suffices

Suppose for each seed there is a decision tree on the output positions of depth $a$ that identifies every attainable accepted image. A leaf carries its unique candidate if present. Complete the tree arbitrarily off that set. As a score, output one for a leaf with no candidate, otherwise count disagreements with the candidate. This tests membership exactly with $`q=a+1`$ and $`B=L`$. To see the latter, use one term per coordinate checking disagreement, with the first term also handling a missing candidate.

Hence at $`L=m^{1+o(1)}`$, $`\varepsilon=m^{-3}`$, for sufficiently large $w$ we have
```math
 (a+1)d\gt m/1024 .
```
This includes codes with a polynomial number of informative positions in $w$ and arbitrary redundant coordinates. It also covers affine codes of dimension polynomial in $w$. For the last assertion, pivot coordinates of a basis identify the codeword. More generally the same test works if any $a$ fixed positions distinguish all the possible accepted images, regardless of the decoding rule. An adaptive tree of depth at most $`K-1`$ always exists by splitting two remaining candidates at a differing coordinate.

The exact reverse construction has just $`O(w^2\log w)`$ changing positions. It consequently cannot gain a fixed exponent by allowing misses while retaining this property. Counting all small circuits does **not** give such identification. Even the empty support and the $L$ singleton supports belong to the exact slice for large $n$. The all-zero path in an identifying tree for these tables must inspect every position. This says nothing about how many of these tables a particular encoder actually attains.

## Comparison with isolating one point

On the [submask cube](https://github.com/amcnamara/research-complexity/blob/6c541067a98033c7425e02d6a9352ecb87347b35/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-reverse/result.md#the-isolated-point-and-the-collision-image) of dimension $`R=mw/2`$, every seed rejects the unique distinct list. Translate its output to zero. At most $`\lfloor\log_2(K+1)\rfloor`$ binary linear tests suffice to separate zero from the translated accepted images. Each nonempty set of nonzero differences can be cut to strictly less than half by keeping the kernel of a nonzero form, by averaging over forms. Multiply one plus each chosen form. After composition its binary degree is at most $`D_*=d\lfloor\log_2(K+1)\rfloor`$, since each output is a sum of disjoint path indicators of degree at most $d$.

This polynomial is nonzero at the distinct point. A nonzero polynomial of degree $u$ on the binary cube is nonzero on at least a fraction $`2^{-u}`$, since a top monomial survives every fixing of the other coordinates. All such points except the unique distinct one are misses. Averaging in the seed gives
```math
 2^{-D_*}\le 2^{-R}+(1-2^{-R})\varepsilon .
```
At $`\varepsilon=m^{-3}`$ this can demand only about $3w$ of the degree budget. Even at miss probability $`2^{-\mathrm{poly}(w)}`$ it gives at most a polynomial in $w$ lower bound on that budget. The several-plant argument gives an exponential improvement in that regime once the finite threshold above holds.
