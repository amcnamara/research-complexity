# Paying for the unrestricted part on successive faces

## The coefficient hypothesis

Take the spanning-tree polytope $P$ on a root and $`n\ge16`$ other labels. Fix **any** polytope $H$ on the edge coordinates and put $X=P+H$. The order of choices is important. First make any paid change of representation, including a new choice of summand. Test the resulting positive system. There is no symmetry, prefix or size condition on $H$.

For every real price $w$ and every vertex $x$ of $X$ require one simultaneous numerical identity

```math
 h_X(w)-w\cdot x=\sum_{j\in J}a_j(w)z_j(x)+F(w,x),\qquad a_j(w),z_j(x),F(w,x)\ge0 .                                      \qquad (1)
```

The group $`G=\mathfrak S_n`$ fixes the root, acts on $J$ and satisfies $`a_{gj}(gw)=a_j(w)`$. **No** action on the columns is required. Each column has fixed values for all prices, including all ties. Extend to nonvertices, if needed, by one fixed convex decomposition per point. Other coordinates such as additional fixed labels may be present provided the indicated action and projections are available.

In a lift with $e$ unrestricted slots the remainder is $`F(w,x)=\sum_{\nu=1}^e c_\nu(w)t_\nu(x)`$ with nonnegative factors, without any transformation rule. Count $`b=|J|+e`$ original positive inequalities once. The lower bounds on $`|J|`$ below use only that the **total** remainder is nonnegative and has real matrix rank $r$. There are finitely many columns and $`r\le e`$ in the slot model. One can allow a signed rank decomposition of a nonnegative remainder. An unrestricted signed error with unknown sign is outside (1). In particular an arbitrary summand in the geometric identity is allowed, but one may not move its slack to the other side of (1) and assume the result still factors.

For an ordinary lift work in its affine hull. Linear programming duality expresses each pulled-back support slack by nonnegative multiples of the inequality slacks. Tightness removes the constant. This holds with unbounded fibers, since support is finite and attained. Choose one preimage per vertex throughout. The extra hypothesis is that the multipliers of the designated slots can be chosen equivariantly. Output invariance alone does not supply them. Neither the good slots nor the exceptional ones need be facets.

If $X$ is invariant and (1) is given on a finite invariant defining family of tight inequalities, including both signs for affine equations, it extends to all prices. Express the support slack at $w$ by a nonnegative combination of the defining slacks, again by duality. For any $gw$ transport the coefficients, averaging over the stabilizer to make them well defined. Apply **that same combination** to the good rows and the exceptional rows. Good equivariance is preserved, as are nonnegativity and the rank upper bound on the remainder. This uses invariance of the right sides. For noninvariant outputs we assume (1) on all prices, or at least on the families actually used in the proof. An arbitrary LP with a partially symmetric list of normals alone does not meet that hypothesis automatically.

## Main bound

Let $`r_\triangle`$ be the largest length of a square subtable of $F$ with positive diagonal and zeros strictly above the diagonal, allowing length zero. Thus $`r_\triangle\le r`$. Put $`p=r_\triangle+1`$ and $`s=\lfloor n/p\rfloor`$. Then

```math
 |J|\ \ge\ \left\lfloor\frac{s}{8}\right\rfloor\binom n2\qquad(s\ge16).  \qquad (2)
```

In particular $r=O(1)$ preserves a cubic lower bound and $`r=o(n/\log n)`$ forces $`b=\omega(n^2\log n)`$. The same statements use $`r_\triangle`$ in place of $r$. A counting-scale positive cost therefore needs an actual triangular subtable of order $`\Omega(n/\log n)`$ in its asymmetric contribution. A large rank or a large list of unused slots alone does not suffice.

The factor is $`\binom n2`$, **even though** the final test only uses $s$ labels. The proof uses the original group action for the price per orbit and a possibly much smaller group for the final test.

## 1. Find a restriction with no exceptional contribution

Choose $p$ disjoint groups of $s$ labels beforehand. Project onto the edges internal to a group. The simultaneous projection of $P$ is the product of the corresponding complete-graph forest polytopes. Indeed any tuple of forests extends to a tree using one edge to the root from each component, including unused isolated labels. Convexification gives the product. In particular, after any sequence of lexicographic exposures on earlier groups, the target projected on the next group is still its entire forest polytope. At every step the face of a sum is the sum of the two exposed faces, with the full maximizing sets on both sides. Thus the current projection of the positive face is a forest polytope plus an arbitrary polytope.

Start at the whole $X$ with primary price $u=0$. On entering a group let $`Z=F_X(u)`$ be the current face, $`\pi`$ the current group projection and $`Y=\pi Z`$. All earlier prices involve only spent groups. For each price $v$ in this group take a sufficiently small $`\epsilon_v\gt0`$ to expose inside $Z$ the maximizers of $v$ on $Y$ by

```math
 w_v=u+\epsilon_v\pi^\top v .
```

Every strict primary loser stays strict by finiteness of the vertices. Choose the **same** positive step for all prices in each orbit of the current label group, by taking a finite minimum. This works even if $H$ lacks all these symmetries. On every vertex $x$ of $Z$ the original slack at $`w_v`$ is precisely $`\epsilon_v(h_Y(v)-v\cdot\pi x)`$.

If there is any $v$ and vertex $x$ of $Z$ with $`F(w_v,x)\gt0`$, record this row and column and replace $u$ by $`w_v`$. Pass to the next group. Every subsequent column belongs to the new face, where the recorded row has zero slack and hence zero remainder by (1). Thus $p$ successes would give a triangular subtable of length $p$. In particular columns are never replaced retroactively. The rank argument for this step is `triangular` in [Exceptions.lean](Exceptions.lean).

Consequently some group has **zero** remainder on every current path row and face column. Dividing (1) by $`\epsilon_v`$ and choosing a fixed preimage of each projected vertex gives

```math
 h_Y(v)-v\cdot y=\sum_{j\in J}d_j(v)z_j(y),\qquad d_{gj}(gv)=d_j(v)
```

for the current subgroup, using precisely the original good slots. The equalities use that the subgroup fixes $u$ and the step size. The same proof works on any list of disjoint projections with the product property. The pivots are witnesses of lost rank, not paid extra copies of an inequality.

## 2. Repair the right sides without replicating the slots

Let $K$ be the current label group. Take the Minkowski average $`\bar Y=|K|^{-1}\sum_{g\in K}gY`$. The projected forest summand is invariant, hence is still a summand of $`\bar Y`$. Use the system

```math
 h_{\bar Y}(v)-v\cdot y=\sum_j d_j(v)z_j,\qquad z\ge0.                \qquad (3)
```

For $`y=|K|^{-1}\sum_g g y_g`$ with independently chosen $`y_g\in Y`$, take $`z=|K|^{-1}\sum_g g z(y_g)`$. The equations follow by applying the previous display at $`g^{-1}v`$ and averaging. Conversely nonnegativity implies all the support inequalities of $`\bar Y`$. One can keep just a finite invariant defining list with both signs of the affine equations. There is a genuine permutation action on the equations and coordinates of (3). Only one column per good slot is used in this auxiliary witness system.

This is a lower-bound inference. It does not furnish a small formulation for an unpriced residual or a representation of $H$. Averaging (1) **before** finding the zero remainder would generally require all the translates of the bad part. Free column choices are harmless here precisely because the averaged right sides use independent summands.

## 3. Spend the original pair multiplicity

We use [the cyclic matching argument](../tree-complement-prior/matchings.md) and [the small-support reduction](../tree-complement-prior/symmetry.md) at `69e3e4755566f687a0ae33787ba15346a7a86cd0`. The following gives the needed adaptations for a forest projection, to make the dependencies explicit.

If $`|J|\ge\binom n3`$, (2) already holds. Otherwise use [Kaibel, Pashkovich and Theis, v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15) ([journal](https://doi.org/10.1137/110839813)) on each original slot stabilizer with parameter three. The index is strictly below $`\binom n3`$ and $`3\lt n/4`$. Every slot is fixed by even permutations fixing some set of at most three labels pointwise. Two such sets also have the property on their intersection. Indeed the alternating groups on their complements generate that on the union, by the three-cycles through two common labels. Thus the smallest such set is unique and is transported by the action. Size three would already cost $`\binom n3`$ translates. Write $T$ for the number of slots with a specified two-element support. Then

```math
 |J|\ge T\binom n2.                                                  \qquad (4)
```

In the successful group take two blocks of $`k=2\lfloor s/4\rfloor`$ labels each. For each residue $t$ modulo $k$ read the sum $`y_t`$ on the matching $`M_t=\{(a,a+t):a\in\mathbb Z/k\mathbb Z\}`$ across the two blocks. Average a witness of (3) over simultaneous cyclic shift, preserving all those sums. There are exactly $T$ arrays of slots supported on cross pairs, besides the array of output edges. Transport a slot by separate even permutations in the two blocks. This is unambiguous since the stabilizer of a cross pair in that subgroup fixes both labels. The simultaneous shift is even on the union and acts the same way. All other slots and coordinates are fixed by all even permutations of at least one block. This includes slots supported partly outside the successful group.

Each shift-fixed array reads $`v_{b-a}`$ at $(a,b)$. The [signed change in step 2 of the parent](../tree-complement-prior/matchings.md#2-derive-all-permutations-of-cyclic-matchings) permutes its offsets arbitrarily in all these arrays together, leaving other entries fixed. To recall why, let $`D_{as}`$ be $(k-1)/k$ times the difference of the conditional and unconditional even averages in one block, conditioning on sending $s$ to $a$. It acts on vectors as $`(p_s-\bar p)(e_a-\mathbf1/k)`$ by double transitivity. Use primes on the other block. Add to the identity

```math
 \sum_{a,b}D_{a0}\left(D'_{b,\sigma(b-a)}-D'_{b,b-a}\right).
```

The product kills the one-block terms. On the cross arrays it adds the double centering of $`v_{\sigma(b-a)}-v_{b-a}`$, equal to that difference since row and column sums vanish. The full operator is an affine combination of group actions. All equations survive and the nonnegative coordinates have merely been permuted. Hence the matching image admits every offset permutation.

Take one lexicographic maximum in a fixed order of positions. It decreases strictly at every adjacent pair starting at $`1\le i\le k/2`$. Indeed the entries are weakly decreasing by symmetry. Equality would give a common maximum also for the adjacent swap. Permute the whole Minkowski decomposition of the matching image, placing $i-1$ even offsets first, with zero included if nonempty, and $1,-1$ next. Every decomposition of a simultaneous optimum optimizes both orders in each component. This is impossible on the forest summand. With $S$ the earlier matchings and $A,B$ the two tested ones, forest rank satisfies

```math
 r(S\cup A)+r(S\cup B)\gt r(S)+r(S\cup A\cup B).
```

For the empty prefix the union has a cycle. Otherwise parity separates at least two components on the blocks while adding either matching connects them via the zero matching. A lex optimum on forests saturates every matching prefix, by extending a maximal forest successively. A common optimizer would realize the four ranks by sums of coordinates, contradicting the inequality. This uses only positive lex priorities and allows fractional optimizers.

Finally, in **one** shift-fixed witness denote the $T$ slot values at position $i$ by $`z_i`$. For each strict adjacent pair with a nonempty tail some coordinate is positive at $i$ and zero everywhere after $i+1$. Otherwise take $`0\lt\delta\le1`$ so $`\delta z_i\le\sum_{j\gt i+1}z_j`$. Average the tail permutations, then add on each original offset vector $v$ the change

```math
 \delta(v_i-v_{i+1})\left(e_{i+1}-\frac{1}{k-i-1}\sum_{j\gt i+1}e_j\right).
```

This is the adjacent swap difference minus its average after moving position $i+1$ to the tail, scaled by $`\delta`$. It preserves the equations. Nonnegativity follows at $i+1$ by convexity and in the tail by the displayed domination. The output increases lexicographically, a contradiction. Using disjoint pairs starting at odd positions up to $k/2$ spends at least $`\lfloor s/8\rfloor`$ distinct coordinates. Equation (4) now gives (2).

## Conditional binary transfer

Suppose an invariant binary target on $n$ labels projects on disjoint label groups to a Cartesian product of the corresponding local targets. The same descent and averaging work if the projection commutes with the subgroup and earlier prices are fixed by later subgroups. In particular take the hull $`C_n`$ of all singles and pair products and project onto the singles and internal products of each group. The product property is exact since words concatenate. For $`C_n+H`$ with (1), the [supervisor's one-vacant-label test](../../reports/2026-12-30-073827-cyclic-correlation.md) at `e3c9943744eddfaa5173a2f32b5439d9a664d48d` gives, **conditional on that candidate**,

```math
 |J|\ge\left\lfloor\frac{s}{16}\right\rfloor\binom n2\qquad(s\ge16).    \qquad (5)
```

Indeed (3) has a $`C_s`$ summand. The cited test uses only the $T$ cross arrays, fixing all other coordinates or acting trivially in one block. Its face price uses no cross entry, so the same signed operation preserves that face. The test yields $`T\ge\lfloor s/16\rfloor`$, and (4) is still on the **original** labels. The transfer also applies to a binary image satisfying the same product and local test hypotheses. It is a statement about the supplied final numerical system. There is no claim that a small arbitrary lift can be turned into (1) at comparable cost, or that a binary image transfers the required row action automatically.
