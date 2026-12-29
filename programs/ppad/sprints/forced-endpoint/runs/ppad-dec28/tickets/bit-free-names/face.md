# Free names and two tests on individual prints

**BARRIER · uniform · candidate.** Fix the [padded locality-three format](../bit-dense-control/density.md#measure) at `c0a9c8eb85f81d324927fd94c2f9cb32b14ff05e` and the [mutual-edge promise](../../../../../../CONTROL.md) at `63340d947d06dfd1431412b5d22b70798451631e`. Consider a face of $r$ free printed bits in arity-fixed rows of either map, with **every assignment valid and promised**. The free bits may mix names and truth entries. Give them the product uniform law. The printed order is fixed. No independent copy of any free bit is supplied.

A face is robust if every real table within root mean square error $1/3$ of the answer has width at least $`2^{r/960}-1`$. Width is the minimum over subcubic trees with one leaf per free bit of the maximum real flattening rank over edge cuts. A table with bounded cut ranks is also realizable on that tree with those bond dimensions. Root the tree at an edge and take the column space on each subtree against its complement. Every parent column belongs to the product of its two child spaces by contracting against each child annihilator, or just by expanding in extended child bases. Express the parent basis in these product bases and the table at the root.

**Claim.** There is an absolute $`\lambda\gt0`$ such that on every robust face with $`r/\log m\to\infty`$, for all sufficiently large sizes, at least a fraction $`\lambda`$ of the prints pass one of the following tests. Neither test needs the mask of free positions. All logarithms are binary.

* **Returns.** Write $`A_i,B_i`$ for the names in successor and predecessor rows $i$. Count the indices $i$ such that $`i\in B_i`$ or $`i\in A_j`$ for some $`j\in B_i`$. Call this count $F$. The test is $`F\ge ar`$.
* **Possible edges.** For a subset $H$ of the $2m$ individual rows, let $`Z_H`$ count ordered vertex pairs $u,v$ satisfying $S(u)=v$ and $P(v)=u$ except for the equations in $H$. Keep loops. The test is $`Z_H\ge 2^{r/2048}`$ for some $`|H|\le r/4096`$.

For definiteness take

```math
b=4096,\qquad \delta=2^{-16},\qquad
a=\frac{\delta}{4b\,4^b},\qquad \lambda=\frac a{200}.
```

These constants give an asymptotic result. Testing efficiency is irrelevant. We prove the contrapositive by constructing one approximating real table and one tree.

## Light rows and moving returns

Let $H$ be exactly the rows with more than $b$ free bits. Call them heavy and the others light. We have $`|H|\le r/(b+1)`$. Denote assignments on the heavy and light bits by $x$ and $y$ respectively, and the answer by $f(x,y)$.

Suppose the union of the tests has mass below $`\lambda`$. Except for a fraction at most $1/200$ of $x$, the conditional probability over $y$ that $`F\ge ar`$ is at most $a$, by Markov. Fix such a good $x$. Restrict the count to indices whose successor row has at least one free light bit, so its maximum is at most $r$. Its conditional expectation is at most $2ar$.

Let $I$ be the union of the indices counted in this restricted count over **all** $y$. A possible return has a witness involving at most two rows, namely the predecessor row and possibly one successor row. Even if that witness changes on other inputs, the two chosen settings alone suffice. Heavy settings are fixed and each other row needs at most $b$ pins. Thus each index in $I$ contributes probability at least $`4^{-b}`$. This proves

```math
|I|\le 2ar4^b,\qquad b|I|\le \delta r/2 .
```

This is where complete validity matters. There is no rejection or reweighting of assignments after testing that the named arguments are distinct. Pin the successor rows in $I$ by branching on all their remaining bits. On every resulting cell, as on all later cells, unpinned bits are still independent and fair. This follows because the branches below always fix a specific list of raw bits to specific values. We keep the different cells separate even when the same decision is reached.

### A partition at fixed heavy values

Each cell starts at the known source. Keep a word $u$ known to be on the source path throughout the current cell. Put $v=S(u)$. A determined mutual step can advance $u$ without spending pins. There are only finitely many such steps because the source has no incoming edge and every word has indegree at most one. The final sink is a genuine endpoint and the promise gives its colour as the answer. If $v$ is fixed and the test $P(v)=u$ always fails, use the colour of $u$.

For an undetermined case, use one round of the following split.

1. If $v$ is fixed and $P(v)=u$ can fail, expose a predecessor row with a possible failure. At most $b$ pins suffice. On at least a fraction $`2^{-b}`$ of the cell the answer is now the colour of $u$. Other branches keep $u$.
2. Otherwise $v$ varies. Choose a nonconstant coordinate $`v_i`$. It comes from a light successor row outside $I$. Throughout this cell the bit $`P_i(S(v))`$ can be exposed without reading that row. First pin $`P_i`$. For its at most three names $j$, pin $`S_j`$. For the at most nine names $k$ needed there pin $`S_k`$ to get $`v_k`$ at $u$. None of those $j,k$ can be $i$ by the definition of $I$. Thus the at most $13b$ pins leave $`v_i`$ nonconstant, since $u$ is fixed and the entire selected row has been avoided. Now expose that row too. With conditional probability at least $`2^{-b}`$ we have $`P_i(S(v))\ne v_i`$. On these branches $v$ cannot continue. The final sink is $u$ if $P(v)=u$ fails and $v$ otherwise. All other branches keep $u$.

On a branch reduced to the final choice, each predicate $`P_j(v)=u_j`$ is decided by at most $4b$ pins. Pin the predecessor row, then the at most three addressed successor rows. If the conjunction is unresolved, pick a row where failure is possible and make these splits. The failing branch of the row test has mass at least $`2^{-4b}`$ relative to the cell, even with adaptive addresses. A true conjunction needs at most $b$ more pins to read the colour of $v$.

Allow $`6\cdot2^b`$ main rounds, and separately $`6\cdot2^{4b}`$ rounds for a final choice. Put arbitrary labels on the unresolved remainders. In each stage the remaining mass drops geometrically. Branches entering the final choice are disjoint, so the total fraction potentially wrong is at most $`2e^{-6}\lt1/100`$. Depth in raw bits is at most

```math
b|I|+84b\,2^b+24b\,2^{4b}+b\ \le\ d=\lfloor\delta r\rfloor
```

for sufficiently large $r$. This is an existence argument for subcubes, with no running time bound on identifying the fixed portions of a path.

## Recombining the heavy and light variables

Let $L$ be orthogonal projection in the $y$ variables onto the Walsh characters $`\chi_J(y)=(-1)^{\sum_{i\in J}y_i}`$ of degree at most $d$. Apply it separately for each $x$. Each partition of depth $d$ above represents a polynomial of degree at most $d$ by summing the products of literals for its one leaves. Use zero on the exceptional $x$. With all squared norms averaged over the relevant uniform cube,

```math
\|f-Lf\|_2^2\le 1/100+1/200,\qquad
D=\dim L\le \sum_{j=0}^d {r\choose j}\le 2^{h_2(\delta)r}\le 2^{18r/65536}.
```

Here $`h_2`$ denotes binary entropy. The binomial bound follows by weighting with bias $`\delta`$, and $`h_2(\delta)\le\delta\log_2(e/\delta)`$.

For fixed $y$ the value of $`Z_H`$ is independent of $x$, since its equations omit whole rows. Call $y$ bad if $`Z_H\ge2^{r/2048}`$. The fraction of such $y$ is below $`\lambda`$. Let $g$ be $f$ with all bad columns set to zero.

**Each column of $g$ has a short sum over whole heavy rows.** On a good column take all $`Z_H`$ pairs. Give pair $u,v$ the coefficient $`v_1-u_1`$ and multiply by the indicators of the missing equations, one factor per heavy row. With $u,v$ fixed every such factor depends on just the printed bits of its own row. The sum is the signed red divergence, hence $f$ by [the endpoint identity](../../../../../../CONTROL.md#signed-identity). This uses the promise on the entire column. Cycles and isolated vertices need no special treatment. At any cut respecting whole heavy rows the column has rank at most $`2^{r/2048}`$.

The light partition for one $x$ may be unrelated to the partition for another. We need a **single** table with small rank on one tree. Draw $M=100D$ independent uniform light assignments $`y_1,\ldots,y_M`$, shared for all $x$. Set

```math
K(y,z)=\sum_{|J|\le d}\chi_J(y)\chi_J(z),\qquad
T(x,y)=\frac1M\sum_{i=1}^M g(x,y_i)K(y,y_i).
```

For each $x$, each estimated coefficient has mean the corresponding coefficient of $g$ and variance at most $1/M$, since the individual observations lie in $`[-1,1]`$. Orthogonality and averaging over $x$ give

```math
\mathbb E\|f-T\|_2^2
=\|f-Lf\|_2^2+\|L(f-g)\|_2^2+\mathbb E\|Lg-T\|_2^2
\le 1/100+1/200+\lambda+D/M\lt 1/9 .
```

The random error has mean zero. No independence between different $x$ or between different characters is needed. Fix one successful sample list.

Join a light subtree to a heavy subtree and group each heavy row together. Omit empty sides. A cut within the light subtree has rank at most $D$ by collecting the characters, each a product across the cut. A cut splitting a heavy row has one side entirely inside that row, hence rank at most $`2^{3\lceil\log_2(m+1)\rceil+8}`$. Every other cut has rank at most $`M2^{r/2048}`$ by the column sums, since it keeps all light variables together. Each bound is strictly below $`2^{r/960}-1`$ eventually, as $`18/65536+1/2048\lt1/960`$ and $`r/\log m\to\infty`$. This proves the claim.

The proof allows free names on **both** maps. For truth entries only, the [earlier partition](../bit-dense-control/robust.md) could expose just one fresh successor entry. With moving names a selected row may depend on many bits, and in general no single feedback index has to be common to the face.

## A check on sharing the samples

[Sample.lean](Sample.lean) proves a deterministic version of the sample bound for arbitrary finite real arrays. Apply it to the vector $`z_y`$ with entries $`g(x,y)\chi_J(y)`$ indexed by **all** pairs $x,J$ at once. If there are $p$ heavy assignments then $`\|z_y\|^2\le pD`$ in unnormalized Euclidean norm. Write $`\mu`$ for the mean vector. Starting at $u=0$, some column satisfies $`\langle u-\mu,z_y-\mu\rangle\le0`$ by averaging. Adding $`z_y-\mu`$ to $u$ raises its squared norm by at most $pD$ by expansion. After $M$ additions, dividing by $`p M^2`$ gives the same average squared coefficient error $D/M$. The Fourier and rank interpretations are by hand.

For comparison [Linial, Mansour and Nisan, 1993, Section 4.1](https://www.asc.ohio-state.edu/statistics/dmsl/Linial_1993.pdf#page=10) estimate low-degree coefficients from examples in their learning argument. Here the theorem sought is existential and the sampled items are entire restricted columns. We pay for the cut ranks of those columns. The low-degree premise comes from the return test above.

## A return that changes index

For a small adverse case let $m=4$ with one-based names. Use $`S(u)=(1,0,0,u_j)`$ with $j=2$ or $3$, changing just the low name bit. Set $`P_1=P_4=0`$ and $`P_2(v)=P_3(v)=v_4\land\neg v_1`$. Every named input here is essential in its table. The only mutual tail is zero since $P(S(u))=0$ for every word, and $P(0)=0$. Both prints are promised. The set of returns is exactly $`\{j\}`$ since the only nonempty successor list belongs to row four. Intersecting the two sets would miss a return present on each print. This example tests that operation, with a constant answer.
