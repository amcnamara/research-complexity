# What two negative normal cones must share in one lift

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author result for the [direct table](../../../../MODEL.md) · [earlier chamber test](orders.md).

Consider a negative lift of size $a$ and joint width $b$. Let $m$ be the largest power of two at most $r/8$, $`r=\lfloor n/12\rfloor`$. Put $`k_0=m^2`$. Consider the two sides separately, with $N=a$ or $N=b$.

**Result.** Use the same $m$ mixtures on both sides. One can keep only $`k_0-O(m\log(2b))`$ independent active rows at each mixture on the negative side and $`k_0`$ on the joint side. For each pair of mixtures measure a rank $`h_{ij}`$ on **only the physical rows retained at both**. The argument of that rank consists entirely of linear dependencies of lifted changes from the selected winning faces that are invisible to all the prices. Its precise definition follows. If $`\bar h`$ is its mean over distinct pairs, then

```math
 \begin{aligned}
 a\big(\bar h_-+m\log(2b)\big)&=\Omega(m^4),\\[0pt]
 b\big(\bar h_++m\big)&=\Omega(m^4).                                   \qquad (1)
 \end{aligned}
```

Use the first bound for $`\log(2b)\le c m`$ for a sufficiently small absolute $c\gt0$. There is no condition on $a$, no width assumption on a tree and no cap on changes of optimizer. The second bound needs no smallness condition. For example at $`a,b=O(D\log D)`$ both mean ranks must be $`\Omega(D/\log D)`$, for $`D=n(n+1)/2`$. This is a necessary condition at the counting scale. It does not rule out that scale.

For a negative description directly in the space of price readings, all these ranks vanish. This gives $`a=\Omega(n^3/\log(2b))`$ there. With the stronger [two-vertex rank input](../om-descent/descent.md) at `4aef676d788d393b28c8f868f1b17cd30f6bee69`, polynomial $b$ gives $`a(\bar h_-+m)=\Omega(m^4)`$, hence cubic direct size. That sharpening uses the cited author result and its premises separately. The main proof uses the [historical selection](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md#one-restriction-with-the-order-of-choices-explicit) at `a15027aa27475cf4b7aa00504922400ba2805579` as audited in [CHECK](../om-check/review.md#checking-the-original-parameters) at `35531806184558a5130288d753485d23354ad962`. The new consequence has no independent verdict.

## 1. Signed matches define disjoint spaces of changes

Use a pin equal to one, three banks $X,Z,Y$ each of $m$ bits, their complements, and zero fillers on the remaining labels. There are at least $r+2$ fillers. Use the words with $`(s,t)=(0,1)`$. Write $P$ for the cyclic shift on $m$ real coordinates with a sign reversal on wrap, so $`P^m=-I`$. For index $`j=0,\ldots,m-1`$, keep all words satisfying

```math
                  2Z-\mathbf1=P^j(2X-\mathbf1) .
```

Thus $X,Y$ are independent bits and every $Z$ position is a copy or a complement. Let $`\mathcal T_j`$ be the masks with one or two hits on **all** these words. Take a generic strictly positive average $`\lambda_j`$ on each such list. The exact exclusions for genericity are given below. The chosen cell of the negative normal fan can be arbitrarily small. The proof works in every relatively open region with fixed maximizing face there, by choosing the generic point inside it.

For a label pair representing a bit and its opposite, denote by $`d_i(A)`$ the difference between their two membership bits in the mask $A$. Use the common linear space $W$ of readings

```math
       A\longmapsto d_X(A)^\top U d_Y(A)+d_Z(A)^\top V d_Y(A)
                \quad (U,V\in\mathbb R^{m\times m}).
```

This identifies $W$ with a space of dimension $`2k_0`$ by testing positive labels in one pair of positions and padding. Let $`G_j`$ be the graph $`V=P^j U`$, of dimension $`k_0`$. Within $W$ the space of readings vanishing on $`\mathcal T_j`$ is exactly $`G_j`$.

Indeed the mixed four-word difference varying an $X$ position and a $Y$ position in the displayed word is precisely the reading of the corresponding matrix unit on the graph. In the target loss $`1-h+\binom h2`$, only the product of the two increments survives. This proves inclusion. Conversely take a mask with a $Z$ label, the $X$ literal opposite to that copy, and a positive $Y$ label. Pad with fillers. These three contribute one or two hits. Vanishing says $`V_{v l}=(P^j)_{v i}U_{i l}`$ at the signed match $`(v,i)`$, for every $Y$ position $l$.

Any two graphs meet just at zero. For $`0\lt d\lt m`$, write $`d=2^v t`$ with $t$ odd. A column fixed by $`P^d`$ would be fixed by $`(P^d)^{m/2^v}=P^{mt}=-I`$.

## 2. The directions available on each side

Write $L$ for the span of differences of column vectors on the side in question. On the negative side take the inequality slacks of one fixed preimage per negative vertex. More generally any nonnegative factorization of the negative deficits works. On the joint side use the column factors of the full table. The pairing with the row vector on $L$ is an affine function of the mixture because the support levels cancel on differences. Denote by $R$ the linear map sending a difference to this list of pure readings. Every list is quadratic in mask membership. Physical rows mean lift inequalities or factor indices as appropriate.

Write $`I_j`$ for the positive support of **any** corresponding row certificate at $`\lambda_j`$. For every subset $I$ of the $N$ rows, the condition that the price annihilate $`R(L_{I^c})`$ either holds throughout the simplex on $`\mathcal T_j`$ or cuts out at most a proper affine subspace. Here $`L_J`$ means vectors supported in $J$. Exclude the latter subspaces and proper tie hyperplanes for negative vertices. Only finitely many exclusions are involved even for arbitrary real factors. At the chosen mixture the condition holds for $`I=I_j`$. We get

```math
              R(L_{I_j^c})\cap W\subseteq G_j.                        \qquad (2)
```

Every column of value zero has all coordinates in $`I_j`$ zero by nonnegativity. Let $`M_j`$ be the span of differences of those zero columns. On the negative side they are the vertices of the maximizing face, with their chosen column vectors. On the joint side fix **one** such vertex and use just the matched displayed words at that vertex. This may be a different vertex at every mixture. Then $`M_j\subseteq L_{I_j^c}`$. On the joint side the four-word differences give $`G_j\subseteq R(M_j)`$ without error.

On the negative side we claim

```math
       \dim(G_j\cap R(M_j))\ge k_0-e,\qquad
       e=3u+1+4u\,2^{40}(s_0+1),\quad
       u=2m,\quad s_0=1+\lfloor\log_{3/2}b\rfloor .                  \qquad (3)
```

This applies to the entire face even if every subsequent test splits it.

### Why the ambient identification is exact

Use the [tied cube proof](../om-dense/slices.md#putting-the-cube-inside-one-negative-face) at `a4924be07c4d0befe6fe2b622407ff9c2311602f` with repeated copies as follows. Let $E_j$ be the space of quadratic readings vanishing on $`\mathcal T_j`$. Negative differences tied at the generic mixture vanish on every mask of that list. Thus $`G_j,R(M_j)\subseteq E_j`$.

Exchanging two fillers in a mask changes a quadratic by an affine function of the remaining $r-1$ positions. It vanishes for the pin plus fillers, then for the pin plus one nonpin nonfiller and fillers. The first choices equate all remaining filler coefficients by swaps, and the next equate each nonpin coefficient to them. A complementary pair with fillers gives a zero without the pin, so the exchange vanishes everywhere. Averaging over filler permutations now gives a quadratic in the nonfiller set $S$ since the number of included fillers is $`r-|S|`$. Write it as $`c-\sum_{i\in S}l_i+\sum_{\{i,h\}\subseteq S}B_{ih}`$, setting $`B_{ii}=l_i`$.

The pin alone and with any other position gives $`l_p=c`$ and $`B_{pi}=l_i`$. A complementary pair alone, with the pin and with a third position gives sum of singles $c$, internal pair zero, and sum of its two rows equal to the vector of singles. A copy and its original therefore have identical rows and singles by sharing an opposite, including at the diagonal. This determines all entries from the constant and the singles and pairs on $X,Y$. Restricting to any subset of those $u$ positive positions padded by fillers is injective on $E_j$. It is onto the quadratics there, since the displayed word losses restrict to $`g(|J\cap S'|)`$ for every word support $S'$ on the independent bits. Empty, singleton and doubleton words span by differences.

### The rank estimate

From $`\lambda_j`$ move a common small positive fraction toward each of these padded price masks. Outside vertices lose strictly throughout their hull for a sufficiently small step. The target entries on the chosen words and the winner differences are scaled by that same step. This is a full subset cube with the minimizing column still in the original list of winning vertices, and all their actual losses remain. Set $`u'=3\lfloor u/3\rfloor`$ and retain masks of size $u'/3$ on its first $u'$ coordinates. If the full difference space lacked more than $e$ dimensions, its pair coefficients here would have codimension at least $`4u'\,2^{40}(s_0+1)`$ since deleting everything but these pairs costs at most $`3u+1`$ dimensions.

Use the one-space selection with this codimension and $`t=s_0`$. Equivalently, take the convex hull of the quadratic coefficient lists for the negative losses relative to one fixed column and price it by minus evaluation. Edge differences have pair coefficients in the stated space. The selected tight tests and small positive perturbations then give a common maximizing point on an $`s_0`$-bit table, with a positive common scale. A fixed convex decomposition supplies a common winning column. The [rectangle count](orders.md#3-a-single-chamber-containing-every-subset-test-on-one-cube) contradicts $`b\lt(3/2)^{s_0}`$. This is the second selection of the cited audit. If the dimensional premise cannot hold, the bound is automatic. The isomorphism just proved transfers the codimension to $E_j$ and hence to $`G_j`$, giving (3).

Alternatively [DESCENT](../om-descent/descent.md#finite-alternative) applies directly on the perturbed full cube before retaining the size layer. The target has the common scale, differences are quadratic, every outside minimizer is excluded and all original tied columns and all mixtures of the perturbed rows are retained. Its rank bound omits one scalar, so add one to its deficit. For polynomial $b$ this gives $e=o(m)$. The use of that alternative is separate from (3).

## 3. Intersecting the actual row sets

Put $e=0$ on the joint side. Assume $`k_0\gt2e`$. For each chart $j$ choose **any** subspace $`T_j\subseteq M_j`$ mapped injectively by $R$ onto a subspace of $`G_j`$ of dimension at least $`k_0-e`$. Such choices exist by (3). Use any $t\ge2$ distinct charts, $`t\le m`$, and put

```math
    M=\sum_j T_j,\qquad K=M\cap\ker R,\qquad k=k_0-2e.
```

A vector in $K$ is a dependency between these lifted changes whose evaluations vanish on **all** mixtures. Extra unused directions of a supplied lift do not enter. The image $R(M)$ lies in $W$ and has dimension at least $`2k_0-2e`$ by any two distinct graphs. By (2), the coordinate projection of $M$ onto $`I_j`$ has rank at least $k$. Indeed its kernel maps into the $`k_0`$-dimensional graph. Keep any $k$ indices $`B_j\subseteq I_j`$ independent on $M$. For $i\ne j$ put

```math
        C_{ij}=B_i\cap B_j,\qquad h_{ij}=\dim\mathrm{pr}_{C_{ij}}K.
```

Both $`T_i,T_j`$ vanish on these coordinates. Their sum is direct and disjoint from $K$ by transversality of the graphs. The codimension of $`K+T_i+T_j`$ inside $M$ is at most $2e$ since $`\dim R(M)\le2k_0`$. Thus

```math
        |C_{ij}|=\dim\mathrm{pr}_{C_{ij}} M\le h_{ij}+2e .           \qquad (4)
```

In particular a shared row can contribute to that rank only via other charts. This is a charge on the overlap itself. It survives arbitrary choices of certificates and lifts of the stated graph subspaces. The row bases are chosen before the pairwise comparisons.

Count multiplicities $`d_l=\#\{j:l\in B_j\}`$ of the $N$ actual indices. Cauchy and (4) give

```math
         (tk)^2\le N\sum_l d_l^2
         \le N\left(tk+t(t-1)(\bar h+2e)\right).                    \qquad (5)
```

This proves (1) with $t=m$. With the smaller $t$ version one can discard arbitrary charts first and use dependencies from only those remaining. The same proof applies to any real lift by fixed feasible preimages and supporting multipliers, even with free equations, unbounded fibers, redundant factors and arbitrary signed changes of multipliers in their kernels. On the joint side one can use the actual factors without a lift. There is no projection of an arbitrary signed price into the mixture family.

## 4. Comparison and checks

* [DENSE](../om-dense/directions.md) at `839bf9d0ffee6cdb042a145ee883d67cd28ac92b` prices branchwidth on the full hidden space via signed partitions. Here only the rank on coincident selected indices enters, computed from a particular small span of winning changes. A bound on the dimension of the entire hidden space is sufficient. A tree of small hidden width may have large dimension. Neither comparison simply substitutes for the other.
* [SPLIT](../om-split/orders.md) at `cf47aff1990803018b363831c81ca6c15104c773` charges **differences** of supports. Here the same physical indices must occur together. [OUTER](../om-outer/orders.md) at `f3effb935e7cd1b30d4b230afdbd4c7a2c67639f` obtained the same direct fixed-frequency order count as Section 2 of [our first note](orders.md). I read it after submitting that note for delivery. The convergence is not a blind review.
* [Intersections.lean](Intersections.lean) checks transversality when a multiple of the difference exponent acts by negation, the common projection rank inequality from dimensions and disjointness, and the second-moment bound from the per-pair charges. All three axiom reports use only standard axioms at trust zero. Replay as for [Orders.lean](orders.md#4-verification) with `Intersections.lean` in its place. The signed shift reduction, reading identities, selection application, choices of spaces and geometric interpretation are hand proofs. Priority is open.

The unrestricted question turns on whether many independent hidden changes on common rows can coexist with **all** the other tests at low cost. A large rank on such rows alone does not give an additive cost.
