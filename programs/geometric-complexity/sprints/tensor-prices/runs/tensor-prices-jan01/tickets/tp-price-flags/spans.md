# The same winners admit a polynomial change without the common multiplier

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · restricted author upper bound.** In [the common multiplier test](multiplier.md) at `bc381aaec` we can choose the open winners so that **all marked rows against these very winners** admit one polynomial-size change on the prescribed support lists. The lower bound for a common multiplier holds for every such choice. One upper construction covers all block choices and arbitrary positive mixing weights. The equal-weight subfamily already forces the joint lower bound. The price here is for the entire selected list, with no charge waived for the other facets or for physical losing columns. Coverage of all open winners of the body is still missing.

I prove a more general statement about the linear spans of mask **indicator vectors**, not their pair arrays. Let $`\mathcal U`$ be a family of mask-generated subspaces of $`\mathbb R^k`$, closed under taking spans of any subset of the masks in the space. Suppose given a Boolean circuit of polynomial size which on the rational orthogonal projector onto each such space lists all size-$`r`$ masks in that space. Unused entries may be flagged absent. Only the behavior on those projectors is prescribed. Fix also an arbitrary polynomial list $`\mathcal B`$ of masks whose **pair** arrays span pair space. Such a list exists by the [triangle calculation](../tp-check-contacts/review.md#how-one-vertex-sees-a-full-triangle).

One polynomial-size decrease pays the open winners described below, across all $`U\in\mathcal U`$. Their genuine exposures cover in closure **every** law supported in any such $U$ and include full-dimensional sets in the cone obtained by adding $`\mathcal B`$. No lower bound on a nonzero mixture coefficient is needed. The procedure uses the packed inputs without advice about a particular winner, its rank or its mixing law.

## Using linear witnesses on the two lists

Here is a useful variant of [the circuit payment](wires.md) on the same body $H$ with $p$ branch slots. At each initial block allow a test given by a polyhedron with explicit binary input coordinates. Count all its inequalities, allowing free equations. At binary inputs with a lift it must exclude every forbidden terminal reading on a successful marked copy. At each designated winner choose one strict genuine exposure and one successful copy there. Every active prefix of that copy must have a lift. Behavior at other inputs is unrestricted.

Partition the winners by that choice of copy and the last positive round, giving polynomially many classes. Use the actual gap and flow lists $`x,y`$ of the circuit proof, with the same maximal zero-branch choices. For a single class form a polyhedron $T$ on vectors $u$ with $p$ coordinates and auxiliary variables.

* Require $`0\le u\le1`$. On each bit pair in the designated copy through the last positive round require the two $u$ coordinates to dominate $`(1-e,e)`$ with $`0\le e\le1`$. Use the same $e$ in every occurrence of that bit in the tests.
* At every later bit pair of that copy require both coordinates of $u$ to be one. Impose all the stated prefix tests through the designated length.

Each $`1-y`$ in this class belongs to $T$. For every marked $x$, no $`u\in T`$ lies below $`1-x`$. Indeed any interior digit produces an impossible pair of zeros. Otherwise this copy at the marked row is successful, and cannot have a live bit beyond the designated length. Through the last **marked** positive round the upper bounds force the exact binary digits. Thus one of the imposed tests excludes this point, even if the later $e$ are fractional. The inactive suffix test and every shorter prefix are both important.

For each marked row choose a separating normal $`\ell=\ell(x)\ge0`$ giving $`\ell^\top(u-(1-x))\ge1`$ throughout $T$. This follows by separating $`1-x`$ from the upward closure, a closed polyhedron. Evaluate at $`1-y`$. By attained linear duality the resulting excess $`\ell^\top(x-y)-1`$ has nonnegative rank at most the lift size of $T$ plus one. Fix one preimage at each $`1-y`$, multiply its inequality slacks by row multipliers and add the nonnegative optimum minus one. Thus

```math
      \sum_i\ell_i x_i(1-y_i)-1
          =\ell^\top(x-y)-1+\sum_i\ell_i(1-x_i)y_i
```

is a nonnegative excess of rank at most that size plus $`p+1`$ in nonnegative products. The signed products on the left cost at most one dimension per slot for this class and obey the actual supports. Add the costs over the partition, extending products by zero off their class. Each pair is paid exactly once. This is the complement form of [the separation proof](../tp-price-shrink/supports.md#relation-to-monotone-separation) at the actual slots.

Consequently polynomially many inequalities in each test give a polynomial $`\lambda`$ on the restricted list. [Centered displacement](../tp-price-shrink/supports.md#price-at-a-prescribed-lift) and the [inner body argument](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#from-a-shifted-matrix-to-every-physical-column) pay $`2p+\lambda`$ in total, including the outer lift and exact physical factors. All unmarked rows keep their original slacks. Support equality extends by continuity to closures of the designated exposures, retaining ties. Every word and every vertex, including extra vertices and strict losers, is still charged at these prices. No averaging of different decreases is used.

## Which exposures are covered

Write $`v_I`$ for the indicator of a mask and $`e_I`$ for its pair array. Let $`M(Y)`$ be the symmetric matrix with off-diagonal entries $Y$ and diagonal entries the incident sums divided by $`r-1`$. Thus $`M(e_I)=v_I v_I^\top`$. For each nonzero $`U\in\mathcal U`$ consider the genuine cone generated by the $`e_I`$ for $`v_I\in U`$ together with those for $`I\in\mathcal B`$. In the relative price slice of mass one take every generic strict exposure in this cone satisfying

```math
        h^\top M(Y)h\gt 2^{k^2} z^\top M(Y)z                         \qquad (1)
```

for all integer $`h,z`$ with maximum norm at most $`k!`$ such that $z$ annihilates $U$ and $h$ does not. Include every vertex winning at one of those exposures. The family (1) defines the region for the proof only. Its size is not a circuit cost.

Any genuine law supported on the masks of $U$ that span it with positive weight satisfies (1) strictly. Hence sufficiently small perturbations toward the interior of the basis cone preserve (1). This gives open sets of strict exposures arbitrarily close to that law. If the support spans a smaller space, use that space. The scale can depend on every positive weight and the fan.

For **any** nonzero active initial reading at such an exposure use its unnormalized integer pair vector $`Y'`$. It belongs to the displayed cone and satisfies (1) weakly, by [the sign property](wires.md#from-bits-to-an-increasing-circuit). Indeed this cone has full dimension by the choice of $`\mathcal B`$. Its facets admit integral normals of one-norm at most $`d!`$ by cofactors on $`d-1`$ independent zero-one generators. Each comparison (1) becomes integral after multiplication by $`r-1`$, with one-norm at most $`2^{k^2+O(k\log k)}`$, below $`H_0=d!2^{k(d-1)}`$ eventually. We use $`d=\binom k2`$, $`k=3r`$ and handle bounded exceptions by fixed finite tables.

## Recovering enough masks at each initial block

I claim that polynomially many rational candidates computed from $`Y'`$ suffice to include a projector that works. Write $`M=M(Y')`$. Use a conic expression of $`Y'`$ on linearly independent generators of the displayed cone, with positive coefficients and at most $d$ generators. Existence follows by eliminating linear dependencies. Coefficients are at least $`1/d!`$ by Cramer's rule since $`Y'`$ is integral, and sum to the mass, at most $`d2^{dJ}`$ by the [grid](../tp-escape-residual/grid.md#statement). This expression will never be an input.

Let $E$ be the sum of the coefficients on masks **outside** $U$. All such masks are in $`\mathcal B`$. If $`E=0`$, the range of $M$ is exactly the span of the masks with positive coefficients, by the sum of squares formula. Include the exact orthogonal projector onto that range among the candidates. It is covered by the closure hypothesis.

Suppose $`E\gt0`$. In the sum $`M=M_0+M_1`$ of the inside and outside terms, $`\|M_1\|\le kE`$ in operator norm. Choose $z$ annihilating $U$ but nonzero on a largest outside term, integral with maximum norm at most $`k!`$. Such a vector exists by taking a basis of binary generators of $U$ and a nonsingular minor after adjoining this outside vector, then using cofactors. Hence $`z^\top Mz\ge E/d`$ and

```math
                  h^\top M h\ge 2^{k^2}E/d                           \qquad (2)
```

for every allowed $h$. Inside terms of coefficients at least $`2^{k^2/2} E`$ must therefore span $U$. Otherwise the same minor argument gives an allowed $h$ vanishing on their span. All remaining terms together then contribute at most $`(d\,2^{k^2/2}+1)E(k\,k!)^2`$, contradicting (2).

Take a basis among these large terms and let $X$ be its binary column matrix. The least eigenvalue of $`X^\top X`$ is at least $`(k^2)^{-k}`$ since the determinant is a positive integer and every eigenvalue is at most the trace, at most $`k^2`$. Thus on $U$ the least eigenvalue of $`M_0`$ is at least $`2^{k^2/3}E`$ eventually. Include the following candidates, using powers of two $s$ from $`2^{-\lceil\log_2(d!)\rceil}`$ through $`2^{dJ+2k^2}`$,

```math
                         M(M+sI)^{-1}.                               \qquad (3)
```

There is such an $s$ between $`2^{k^2/6}E`$ and twice that value. For this $s$ the operator norm distance of (3) to the projector onto $U$ is at most

```math
                   kE/s+s/(2^{k^2/3}E)\lt 2^{-k^2/8}.                 \qquad (4)
```

For the first term use $`I-s(M+sI)^{-1}`$, the difference-of-inverses identity and positivity. For the second diagonalize $`M_0`$ on $U$ and its kernel.

Round each entry of (3) to a rational of denominator at most $`k^{2k}`$ within $`2^{-k^2/8}`$, dropping candidates with a failed entry. One can use $`2^{-\lfloor k^2/8\rfloor}`$ throughout. Such a rational, when present, is unique for large $k$ by the distance between distinct fractions. It can be found by ordinary continued fractions, since the error is below half the reciprocal squared denominator. The desired projector $`X(X^\top X)^{-1}X^\top`$ meets this denominator bound by the same determinant estimate. Thus the rounded list includes it. The number of scales and all bit lengths in these operations are polynomial. Gaussian elimination using minors suffices also for the exact range candidate. Ignore singular inverse requests. Soundness below needs no accuracy or conditioning promise at a marked input.

At each prefix form the union of $`\mathcal B`$ and the lists produced by the circuit on these candidates, discarding malformed masks. Test whether $`Y'`$ is a nonnegative combination of the listed pair arrays, accepting zero. This is one allowed linear witness. Use gate constraints for the Boolean list construction, exact at binary inputs. Weights are nonnegative and bounded by $`d2^{dJ}`$. A product of a weight $w$ with an output bit $b$ is imposed by the four inequalities

```math
        0\le v\le d2^{dJ} b,\qquad
                   0\le w-v\le d2^{dJ}(1-b).
```

Use pair-indicator bits and require weight zero on absent entries by the same type of bound. The equality to the packed vector is linear in the bit fields. The test has polynomial size. Every required prefix has a witness by the preceding argument. Every lifted binary input is genuine regardless of the candidate list. This proves the claimed price.


## Two classes of short lists

**The block laws.** Use arbitrary disjoint nonempty groups of the same size $`m\lt r`$ and a common filler of size $`r-m`$, disjoint from them. Each mask consists of this filler and one group. In their span a nonempty size-$`r`$ mask has one binary coefficient per group, read off any label in the group. The common filler value is their sum, so exactly one is one. The same describes all smaller mask spans. The mask list is obtained from the projector by grouping equal nonzero rows. Indeed two coordinate functions agree on the span exactly when their projector rows agree. With at least two groups, one class represents the filler and the other classes the distinct group coordinates. Try each pair of classes and each individual class and verify size and membership. This includes the one-group case as well. Thus the theorem applies to the mixtures of [the lower bound](multiplier.md#actual-lists-and-their-packed-readings) with arbitrary weights.

For each direction there choose a strict exposure as above sufficiently near it that all vertices winning there also win at the direction. This is possible by the finitely many strict slacks outside its maximizing face. The lower test applies to those very vertices. The polynomial price uses all marked rows against them. In fact on just the **marked sublist** $`Z_X`$ of that test there is a polynomial price even for arbitrary choices of winners at the equal-weight block directions. Here is a direct check.

Every nonzero normalized successful prefix at those winners differs from $`Y_A`$ in maximum norm by at most $`2^{-5k}`$ by the same sign argument there with this finer threshold. Recover the indices $`A_i`$ by thresholding each pair of a block label and a fixed filler at $`1/(2q)`$, with $q$ the block count. Verify the recovered sizes and the coordinate box of radius $`2^{-5k}`$ around the computed $`Y_A`$. The Boolean test costs polynomial size. A marked terminal $`Z_X`$ cannot belong to any such box. Its normalized reading at $X$ is below $`-2^{-3k}`$, since $`L_X\le 2^k`$. The whole box has loss at least $`-O(k^2 2^{-5k})`$ by nonnegativity at its center. Accept zero as well. Use [the circuit argument](wires.md) on the two sublists. This last test relies on the selected marked gaps and makes no claim for smaller gaps or for physical payments off this restriction.

**Independent coordinate products.** Let $`v_1,\ldots,v_b`$ be binary mask indicators. Require linear independence of the $`b+\binom b2`$ vectors

```math
               v_i,\qquad v_i\odot v_j\quad (i\lt j),                \qquad (5)
```

where $`\odot`$ is coordinatewise product. For their span $U$, taking the diagonal is injective on symmetric matrices with range in $U$. In matrix coordinates $`X S X^\top`$ for the basis $X$ the diagonal gives exactly (5), with off-diagonal coefficients doubled. Every $`u\in U`$ therefore determines a unique such matrix $`D(u)`$ with diagonal $u$, by linearity and the known solutions $`D(v_i)=v_i v_i^\top`$. For a binary $u$ this must be $`uu^\top`$. Comparing the basis coefficients shows every nonzero binary vector in $U$ is one of the $`v_i`$. The hypothesis passes to subfamilies.

The projector alone suffices. Obtain a rational basis from its columns and use the diagonal equations to compute the linear map $D$. For each label $j$, the operation $`u\mapsto D(u)e_j^\circ`$, where $`e_j^\circ`$ denotes a coordinate unit vector, acts on the hidden basis by multiplying each basis vector by its bit at $j$. Intersect the current subspaces with the kernels of this operation and of its difference from the identity, retaining the nonzero parts separately. Start with $U$. At each step these are precisely the spans of the classes with a given initial bit pattern, so there are at most $k$ parts. After all labels their patterns give the required list. All operations are rational with polynomial bit cost. For instance recompute each subspace by the original linear equations and the current bit pattern, avoiding recursive growth of coefficients. On malformed inputs bound the list length and ignore failures.

[Kueng and Tropp, Definition 2.3 and Theorem II](https://arxiv.org/pdf/1907.13603#page=5) study recovery for positive semidefinite binary component decompositions under Schur independence. Here (5) is the explicit condition used, with no extra constant vector required. The diagonal argument is given above because the resource is a Boolean list from the **projector** including in very small scales. The main transfer is from that list on each exact space to a shared price on nearby open winners of the actual flags lift.

For an example outside the [single-label deletion condition](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-peel.md#the-support-condition) at `af28ad3b0`, let $`b=\lfloor\sqrt r\rfloor`$ be large and take one label for every unordered pair of indices in $`[b]`$ and one for every cyclic triple of consecutive indices. Require $`3\nmid b`$. Put a label in mask $i$ exactly when its indexing set contains $i$. Pad every mask by the same $`r-(b-1)-3`$ new labels. There is room within $`3r`$. Every label test with a nonempty class passes at least two masks. Two masks differ by more than one exchange since even their incident pair labels differ in $`b-2`$ positions on either side. Thus deletion cannot begin.

In any linear dependence in (5) write $`a_i`$ for the individual coefficients and $`a_{ij}`$ for the pair coefficients. The pair labels give $`a_{ij}=-a_i-a_j`$, so every cyclic triple gives $`a_i+a_{i+1}+a_{i+2}=0`$. Subtract successive equations and use $`3\nmid b`$ to make all coefficients equal, hence zero. This example has moment rank $b$ at every strictly positive base law and allows the stated open extensions. It requires neither private labels nor a logarithmic rank assumption.

The general obstruction to this particular list strategy is visible at $`U=\mathbb R^k`$. Listing all its masks costs $`\binom kr`$ entries. The polynomial result here is restricted to the two classes above or another family satisfying the same list hypothesis. It is separate from the [unrestricted fourth-root construction](centers.md) and yields no upper bound on $`V(C_n)`$.
