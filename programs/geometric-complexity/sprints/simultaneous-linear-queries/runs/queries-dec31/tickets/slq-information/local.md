# Almost all cells can pass the same rank tests

**INFORMATION · obstruction to a method, not a bound on the optimum.** Both smaller lower targets in the [brief](../../../../SPRINT.md) remain open. Even at $`O(u\log^2 u)`$ probes, it is possible for proposed lists to pass all simultaneous rank tests on any region comprising a $`1-1/\ln u`$ fraction of the cells and still admit no single real dictionary. The rank predictions can be made **identical on overlaps**. The local dictionaries themselves may disagree there. That distinction matters for a conditioning argument.

## Statement

Put $`n=u^2`$, $`L=u^3`$, $`K=u^4`$, $`V=\mathbb R^{u\times u}`$, and let $Q$ be the nonzero queries in $`\{0,\ldots,K-1\}^u`$. Take $`E_a=\{az^\top:z\in\mathbb R^u\}`$, $`E_B=\sum_{a\in B} E_a`$. Use the empty list for zero. For large $u$, take

```math
  16/u\le\eta\le1/4,\qquad
  s=\lceil48u\ln(u)/\eta\rceil\le n/2.                                \qquad (7)
```

There are lists $`S_a\subseteq[L]`$ of size $s$ for all $`a\in Q`$ and an integer function $`r(X,U)`$ for cell subsets $X$ and subspaces $`U\subseteq V`$ with the following properties.

1. **Conditional dimensions.** The function is monotone and submodular on pairs, with join given by union and subspace sum, meet by intersection in both coordinates. It equals $`\dim U`$ at the empty sample and is at most $n$. For every $`X\subseteq S_a`$ it satisfies
```math
       r(X,0)=|X|,\qquad r(X,E_a)-r(X,0)=\min(u,s-|X|).                 \qquad (8)
```
   Thus the whole list recovers all outputs. Removing any one entry loses a dimension, and samples missing at least $u$ entries recover no direction.

2. **Local real witnesses.** Fix any region $`R\subseteq[L]`$ of at most $`(1-\eta)L`$ cells and any finite family of test subspaces $U$, for example zero and **all** $`E_B`$. One real dictionary $`D_1,\ldots,D_L`$ then gives
```math
        r(X,U)=\dim\left(U+\mathop{\mathrm{span}}\nolimits\{D_i:i\in X\}\right)   \qquad (9)
```
   for every $`X\subseteq R`$ and every test subspace at once. The same witness satisfies (9) for all $`|X|\ge2n`$, even outside $R$. In particular the dictionary answers every query whose list lies inside $R$, on that exact list, with no rescaling of the query spaces.

3. **Global failure.** No real dictionary answers as many as $`8 K^{\lfloor s/u\rfloor}`$ of the nonzero queries on their prescribed lists. This is a vanishing fraction. The assertion allows arbitrary real coefficients and exact cancellation. It does **not** forbid the dictionary from choosing different lists.

For $`\eta=1/\ln u`$, (7) is below both $`u^{3/2}`$ and $`u^2/\log u`$ asymptotically. One may even take $`\eta=\ln^2(u)/\sqrt u`$ and still have $`s=o(u^{3/2})`$.

Consequently, any argument using just the list incidences, query rank data, the decoding dependencies and inequalities valid on every such local real rank table cannot imply either lower target. For example, all joint rank inequalities on at most $`\lfloor(1-\eta)u/2\rfloor`$ arbitrary sampled cell sets and any finite collection of fixed target spaces hold. Union the cell sets of size below $2n$ for the region. Every join involving a larger set is already saturated. One can sum these inequalities across different regions with consistent numerical ranks. A proof using the actual coefficients on overlaps, or test subspaces defined from those coefficients, is outside this limitation.

## Lists with enough expansion

Write $`N(B)=\bigcup_{a\in B} S_a`$ and $`H=\lfloor\eta u^2/2\rfloor`$. Choose the lists independently, uniformly among the subsets of size $s. With probability tending to one, simultaneously for all $`B\subseteq Q`$ of size $`b\le H`$,

```math
\begin{aligned}
 |N(B)|&\ge 2ub,\\[0pt]
 |N(B)|&\gt (1-\eta/2)L &&\text{if }b\ge H/2,\\[0pt]
 |N(B)|&\ge s+ub &&\text{if } b\ge2.
\end{aligned}                                                        \qquad (10)
```

Here are the union bounds. At size $b$ there are at most $`u^{4ub}`$ choices of queries. For a fixed containing set of size $w$, all their lists fit with probability at most $`(w/L)^{sb}`$.

* For the first event, use $`w=2ub\le L/4`$ for positive $b$. There are at most $`L^{2ub}=u^{6ub}`$ such sets. The probability cost $`4^{-sb}`$ dominates both counts.
* For the second event, use $`w=\lfloor(1-\eta/2)L\rfloor`$. The excluded complement has size $`\lceil\eta L/2\rceil\le4ub`$ in this range, so there are at most $`u^{12ub}`$ possible sets. The probability is at most $`\exp(-\eta sb/2)\le u^{-24ub}`$ per choice.
* In the third event only $`2\le b\lt s/u`$ needs further work. Expose one of the lists. A union of size at most $`s+ub`$ fits in this list plus at most $ub$ additional indices. Choose a padding set of exactly $ub$ indices in at most $`u^{3ub}`$ ways. The other lists then fit with probability at most $`(2s/L)^{s(b-1)}\le u^{-s(b-1)}`$.

Each failure estimate sums to zero in the limit. We will impose the global failure property on the same random lists below.

## A single rank table

Define

```math
\begin{aligned}
 c_X(B)&=|X\cup N(B)|-u|B|,\\[0pt]
 r(X,U)&=\min\left(n,\ \min_{B\subseteq Q,\ |B|\le u}
              \{c_X(B)+\dim(U+E_B)\}\right).                          \qquad (11)
\end{aligned}
```

The first inequality of (10) gives $`c_X(B)\ge u|B|`$ through size $H$, so increasing the inner cap from $u$ to $H$ does not change the truncated answer. Also $`c_X(B)\ge |X|-u^2`$ at the smaller cap. This proves saturation for $`|X|\ge 2n`$. Monotonicity and $`r(\varnothing,U)=\dim U`$ follow directly.

For $`X\subseteq S_a`$, the empty group and $`\{a\}`$ give the two relevant costs. Every other singleton $`\{a'\}`$ adds at least $2u$ cells outside $`S_a`$ by (10) for the pair. Larger groups have $`c_X(B)\ge s`$. Using $`\dim E_a=u`$ gives (8).

Fix $R$ as in the statement. Choose $A$ minimizing $`c_R(A)`$ among groups of size at most $H$. In the upper half of this size range (10) gives $`c_R(A)\gt(1-\eta)L\ge |R|=c_R(\varnothing)`$. Thus $`|A|\lt H/2`$ and $`|A|+u\le H`$. For every $`X\subseteq R`$ and $`|B|\le u`$ we have

```math
  c_R(A\cup B)+c_X(A\cap B)\le c_R(A)+c_X(B).                        \qquad (12)
```

Indeed the first cell union on the left is the union of the two cell sets on the right. The other is contained in their intersection. The group-cardinality terms balance. By minimality of $A$ the first term on the left is at least $`c_R(A)`$, and $`E_{A\cap B}\subseteq E_B`$. So replacing $B$ by $`A\cap B`$ can only improve the objective. Conversely, groups inside $A$ larger than $u$ do not improve below $n$. We have proved that **for all subsamples and all target subspaces at once**, (11) is unchanged if one minimizes over all subsets of $A$ instead. For $`|X|\ge2n`$ the same replacement of domains preserves saturation, even without containment in $R$.

## Realization for the fixed region

Use an auxiliary coordinate space $`P=\mathbb R^L`$ with coordinate subspaces $`P_X`$. For each $`a\in A`$, fix a basis $`w_{aj}`$, $`1\le j\le u`$, of $`E_a`$. In $`V\oplus P`$ choose the $`u|A|`$ relation vectors

```math
  (w_{aj},v_{aj}),\qquad v_{aj}\in P_{S_a}
```

with independent free parameters in those coordinate subspaces. Write $Z$ for their span. For generic choices their joint rank modulo $`U\oplus P_X`$ is

```math
  \min_{B\subseteq A}
   \left(u|A|-u|B| + |N(B)\setminus X|
              +\dim(U+E_B)-\dim U\right).                           \qquad (13)
```

Here is a proof to specify exactly what genericity buys. For a finite family of sets of vectors $`F_i`$ indexed by $I$, the largest rank of one representative per nonempty set (assume all are nonempty) is
```math
   \min_{J\subseteq I}
   \left(|I|-|J|+\dim\mathop{\mathrm{span}}\nolimits
                     \bigcup_{i\in J} F_i\right).
```
This is the defect form of [Rado's independent representatives theorem](https://doi.org/10.1093/qmath/os-13.1.83). For completeness, the independent case follows by induction when every subfamily spans at least its size. If a nonempty proper subfamily is tight, choose independent representatives there and pass to the quotient by their span. The remaining inequalities follow by adjoining the tight family. If there is no such tight family, choose any nonzero representative of one set and quotient by its line. All nonempty remaining subfamilies had at least one dimension of slack. This includes the one-set base case by taking the remaining family empty. For a deficit of $k$ from full rank in the minimum, adjoin the same $k$ new independent directions as choices to every set in an enlarged space. Independent representatives there use at most $k$ new directions, giving the lower bound after extending the original partial choices arbitrarily. The matching upper bound is immediate by separating any subfamily from the rest.

Apply this to the images of the allowed affine sets of relation vectors in the quotient. The span for a subfamily includes both the projected fixed basis vectors and the projected free coordinate spaces separately, by taking differences and by choosing zero parameters. Once a query occurs, adding its other basis indices to the subfamily costs no new free coordinates and at most one target dimension per index. Thus the minimum is attained on whole queries, proving (13). A maximal nonvanishing minor for each test stays nonzero simultaneously for generic parameters, by taking a finite product of nonzero polynomials. Include the empty sample and zero subspace. By (10) this yields $`\dim Z=u|A|`$. The same test with $`U=V`$ gives full rank on projection to $P$, so $`Z\cap(V\oplus0)=0`$.

Pass to $`(V\oplus P)/Z`$. The copy of $V$ is intact. The joint rank of $U$ and the sample coordinates in this quotient equals (13) plus $`|X|+\dim U-\dim Z`$. This is exactly the inner minimum in (11) over subsets of $A$. To truncate at $n$, project the quotient linearly to $V$, acting identically on $V$ and freely on a complement. For any one test space, keep its intersection with $V$ and map the remaining independent directions modulo $V$ to fill as many new dimensions as possible. This attains the smaller of its dimension and $n$. Again a finite product of minors does this simultaneously for every sample and every prescribed test space. Take the images of the $L$ coordinate vectors as the readings. This proves (9).

Submodularity now follows as well. If one sample already has size at least $2n$, use saturation and monotonicity. Otherwise the two samples together occupy less than $4n$ cells, so they and their union and intersection admit one real witness. Include both subspaces, their sum and their intersection in the tests. The meet maps into the intersection of the two spans and the join maps onto their sum. Apply the dimension identity.

## Why no global dictionary works

Fix a real dictionary temporarily. Each subset of size $s covers at most $`K^{\lfloor s/u\rfloor}`$ grid queries by the [independent output and pivot count](conditioning.md). Since the random lists are identically distributed, summing success probabilities over all queries gives an expected number of successes at most this same bound $M$. The success indicators are independent across queries for a fixed dictionary. The probability of at least $`8M`$ successes is at most $`(e/8)^{8M}`$ by summing products over subsets of $`8M`$ queries and using $`(8M)!\ge(8M/e)^{8M}`$.

We must allow the dictionary to depend on all the chosen lists. Regard its entries as $`nL=u^5`$ real variables. For each query append a basis for its output space to the dictionary as columns. Take all square minors of all these matrices, including the minors from dictionary columns alone. Their vanishing pattern specifies the ranks needed to decide **every possible list** at every query. There are $`p\le\exp(O(u^2\ln u))`$ minors, since each uses at most $n$ columns out of $`L+u`$ and the query count is below $`u^{4u}`$. Their degrees are at most $n$.

Use the [Rónyai–Babai–Ganapathy zero-pattern argument](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=5). For each realized pattern take the product of the polynomials nonzero there. Evaluate these products on one witness per pattern, ordered by increasing support size. The matrix is triangular up to transposition, with nonzero diagonal, since a product survives only on supersets of its support. Thus the products are linearly independent. Even the crude bound by individual degrees gives at most $`(np+1)^{nL}=\exp(O(u^7\ln u))`$ patterns. This is a count of incidences, with no bit bound on the real entries.

Take one fixed representative per pattern **before** drawing the lists. Since $`M=K^{\lfloor s/u\rfloor}`$ grows faster than any fixed polynomial, the union of all the failure probabilities still tends to zero. The desired global obstruction and (10) therefore coexist. This completes the proof.

## What this rules out

The global inconsistency is real even though all local answers to (5) in [the conditioning test](conditioning.md) can be matched at once inside each region. The theorem concerns a specified access pattern. The zero-pattern union bound ranges over dictionaries, while the lists are sampled independently. A supplier can instead design all its lists from its dictionary. The [subquadratic construction](proof.md) does just that. Proving a lower bound on $`T(u)`$ by this route still requires excluding **every** such coordinated choice below the proposed threshold.

[Local.lean](Local.lean) proves (12) and the minimizer restriction for arbitrary finite lists, a cap, and any monotone additional cost. It does not assume representability. The expansion estimates, representative argument, projection, global contradiction and consequences are hand proofs. With the same environment as [the block checks](conditioning.md#verification), replace `Tables.lean` by `Local.lean`. The two reported theorems use `propext`, `Classical.choice` and `Quot.sound`. No independent review or priority claim.
