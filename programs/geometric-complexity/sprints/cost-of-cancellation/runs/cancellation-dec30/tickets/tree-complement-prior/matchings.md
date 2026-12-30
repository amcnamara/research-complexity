# A symmetric positive lift stays cubic after arbitrary changes of pair

Let $P$ denote the spanning-tree polytope of $`K_N`$, $`R=\Pi_m`$ the permutahedron on its $`m=\binom N2`$ edges with consecutive levels starting at one, and $`Q`$ the [unit complement](paths.md). Thus $`P+Q=R`$. Fix a root and put $`n=N-1\ge16`$. Say a real lift is symmetric if every permutation of the other $n$ vertices has an affine automorphism of the lift inducing that relabeling on outputs. Count inequalities, with free equations and possibly unbounded fibers.

**Candidate.** Let $H$ be any polytope in the edge coordinates. Every symmetric lift of $`X=U+H`$ needs at least the following number of inequalities.

| Summand $U$ | Lower bound |
|---|---|
| $P$ | $`\lfloor n/8\rfloor\binom n2`$ |
| Either $R$ or $Q$ | $`(\lfloor n/4\rfloor-1)\binom n2`$ |

In particular the first line applies to the positive term of **every** identity $`P+Q'=R'`$ with a symmetric positive lift. It makes no demand on a lift of $`Q'`$. The second line removes the common prefix assumption of the [two-clique proof](symmetry.md). Both conclusions concern symmetry of the lift. Invariance of the output alone would allow the cheap [sorting lift](prior.md) of $R$.

[Pokutta, v2, Theorem 1.1](https://arxiv.org/pdf/2606.17017v2#page=2) gives the stronger $`\binom N3`$ bound under full vertex symmetry for $P$ itself. [Pashkovich, v3, Theorem 7](https://arxiv.org/pdf/0912.3446v3#page=9) and [Braun and Pokutta, Corollary 6.5](https://arxiv.org/pdf/1206.6318v1#page=15) treat the ordinary permutahedron with symmetry on items. The issue here is that the added polytope can destroy simultaneous optimizers and the given group permutes vertices instead of the items being sorted. We derive another permutation action from small size.

## 1. Reduce to slacks with at most two labels

Suppose the number $b$ of inequalities falls below the claimed bound, so $`b\lt\binom n3`$. Apply [the bounded facet reduction and small-index argument](symmetry.md#1-from-a-lift-to-row-coefficients), using [Kaibel, Pashkovich and Theis, v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15). Use a finite description of $X$ by tight support inequalities, including both signs for affine hull equations, and close those rows under relabeling. The reduction there works verbatim with each row direction $w$ in place of $`\mathbf1_S`$. In particular the following is another lift of exactly $X$.

```math
 h_X(w)-w\cdot x=\sum_{j\in J}u_j(w)z_j\quad\text{for every listed }w,\qquad z\ge0 .
```

Here $`|J|\le b`$, all coefficients $`u_j(w)`$ are nonnegative and $`u_{gj}(gw)=u_j(w)`$. Every point of $X$ has one witness $z$ for all rows from its original preimage. Conversely the equations imply every listed inequality. This system has an honest permutation action on $`(x,z)`$ even if the original automorphisms were unrelated.

Each slot $`j\in J`$ has a unique smallest support of size at most two. Even permutations fixing the support pointwise fix the slot. Any relabeling sends that support to the support of the relabeled slot. Let $T$ be the number of slots with support exactly a **given** unordered pair. This number is constant across pairs, so $`b\ge T\binom n2`$.

## 2. Derive all permutations of cyclic matchings

Set $`k=2\lfloor n/4\rfloor`$. Choose two disjoint blocks of $k$ nonroot vertices, labeling each by $`\mathbb Z/k\mathbb Z`$. For each residue $t$ take the perfect matching

```math
 M_t=\{(a,a+t):a\in\mathbb Z/k\mathbb Z\}
```

between the two blocks. Write $`y_t=x(M_t)`$ and let $Y$ be the image of $X$ in these $k$ coordinates. Every $`y\in Y`$ has a lifted witness fixed under simultaneous cyclic shift of the two blocks, by averaging. That shift preserves each $`M_t`$.

Use independent even permutations within each block. The slots supported on a pair across the blocks form $T$ copies of the natural $`k\times k`$ array. Indeed pick one slot above a fixed cross pair and transport it to all other cross pairs. The result is independent of the chosen transport since its ambiguity is even and fixes the initial pair pointwise. The same holds for the simultaneous shift, which is even on the union of the two blocks. Every other slot is fixed by all even permutations of at least one block. For the output $x$, there is one cross array with the same action and the other entries have the same one-block invariance.

In a shift-fixed witness each cross array has entries $`B_{ab}=v_{b-a}`$ for some vector $v$. The output vector is $`y=kv`$ for its own array. We claim that **any** permutation $`\sigma`$ of the residues can replace every array by $`B'_{ab}=v_{\sigma(b-a)}`$, leaving every other coordinate unchanged, with the result still feasible. The same permutation must act on all arrays.

Here are explicit linear combinations proving the claim. In the first block let $`D_{as}`$ be $`(k-1)/k`$ times the difference between the average of all even permutations sending $s$ to $a$ and the unrestricted even average. Its coefficients sum to zero. On one natural vector $p$ this acts by

```math
 D_{as}p=(p_s-\bar p)c_a,\qquad
 c_a=\mathbf e_a-\mathbf1/k,\qquad \bar p=\sum_i p_i/k .
```

Indeed the other labels go uniformly to the other positions by double transitivity. Use $`D'_{bt}`$ in the second block. Products of the two operators annihilate all noncross coordinates. On a cross array $`D_{as}D'_{bt}`$ gives $`c_ac_b^\top`$ times the entry at $`(s,t)`$ after subtracting its row and column means and adding the grand mean.

Starting with the identity transformation, add the operator

```math
 \sum_{a,b}D_{a0}\big(D'_{b,\sigma(b-a)}-D'_{b,b-a}\big).
```

This is an affine combination of group actions overall, so all equations hold. The change in a shift-fixed array is $`\sum_{a,b}\Delta_{ab}c_ac_b^\top`$, with $`\Delta_{ab}=v_{\sigma(b-a)}-v_{b-a}`$, since the row and column means are constant. Every row and column of $`\Delta`$ sums to zero. Thus the change is exactly $`\Delta`$. Although the combination has signs, **all** constrained coordinates have merely been permuted. Nonnegativity holds. This proves the claim and in particular full permutation invariance of $Y$. It used no such assumption on the projected summands.

## 3. Force strict adjacent values

Choose one lexicographic maximum $y$ of $Y$ in an arbitrary prescribed order of the $k$ coordinates, now indexed by positions $`1,\ldots,k`$. It also maximizes a strictly decreasing positive price, for example successive powers of a sufficiently small positive number, by finiteness of the vertex set. Invariance forces $`y_i\ge y_{i+1}`$. Equality would make $y$ optimal for the price with those two entries swapped as well.

Write $`\pi`$ for the matching projection. For every permutation of coordinates we have a decomposition of $Y$ as the sum of the correspondingly permuted $`\pi U`$ and $`\pi H`$. This follows by applying the permutation to the whole identity. If $y$ optimizes both prices, **each** component in **any one** decomposition of the point must optimize both. We can choose a different permutation of the identity for each adjacent test. No shared decomposition across tests is needed.

* For $R$, the two adjacent matching sums at the first price differ by $`k^2`$. Each matching receives $k$ consecutive levels since all untested edges have price zero. Swapping prices reverses the strict comparison. For $Q$ add any winning tree and use $`P+Q=R`$. Subtracting the tree changes the difference by at most $k$. Thus for either summand $`y_i\gt y_{i+1}`$ at every position $`i\lt k`$.
* For $P$ take $`1\le i\le k/2`$. Place $`i-1`$ even residues first, including zero if this prefix is nonempty. Use $`1,-1`$ for the tested pair. Let $S$ be the union of the earlier matchings, $`A=M_1`$, $`B=M_{-1}`$, and $r$ the forest rank. Then

```math
 r(S\cup A)+r(S\cup B)\gt r(S)+r(S\cup A\cup B).
```

For the empty prefix the two perfect matchings form cycles. Otherwise parity prevents connectivity across the two parities in the blocks, while $`M_0`$ with either tested matching connects all $`2k`$ vertices. Other vertices are isolated throughout. By greedy prefix saturation, a point optimizing both prices would realize all four ranks by its sums on these four edge sets. Additivity of coordinates contradicts the strict inequality. This proves $`y_i\gt y_{i+1}`$ throughout the stated range. The argument allows every optimizer, including fractional ones.

## 4. Spend a different slot for each disjoint pair of positions

Use one shift-fixed witness of that lexicographic maximum. At position $i$ let $`z_i\in\mathbb R^T_{\ge0}`$ contain the values there in all cross slack arrays, one value per array. The other slack entries stay fixed through all permutations in step 2.

For each strict adjacent pair $`i,i+1`$ with a nonempty tail, there must be a coordinate of $`z_i`$ positive there and zero **everywhere after** $`i+1`$. Suppose otherwise. Put $`r_0=k-i-1`$. Average all permutations of the tail, fixing the first $`i+1`$ positions. For any array with position values $v$ add

```math
 \epsilon(v_i-v_{i+1})\left(\mathbf e_{i+1}
 -\frac{1}{r_0}\sum_{\ell\gt i+1}\mathbf e_\ell\right).
```

This respects the affine equations simultaneously. Take the difference of the original witness swapped at $`i,i+1`$ and the original witness. Subtract the average of the same difference with $`i+1`$ further swapped with a tail position. Scale by $`\epsilon`$. This gives exactly the displayed change and zero elsewhere outside the arrays.

Choose $`0\lt\epsilon\le1`$ so $`\epsilon z_i\le\sum_{\ell\gt i+1}z_\ell`$ componentwise, possible by the supposition and finiteness. Position $`i+1`$ becomes a convex combination in each slack. The averaged tail has enough mass to remain nonnegative. No earlier output changes and $`y_{i+1}`$ increases strictly. This contradicts lexicographic maximality.

Taking disjoint position pairs starting at odd positions gives different witnessing slots, since each earlier slot vanishes on every later pair. For $P$ one may take $`\lfloor k/4\rfloor=\lfloor n/8\rfloor`$ pairs. For $R$ and $Q$ one may take $`k/2-1=\lfloor n/4\rfloor-1`$. Multiplying by $`\binom n2`$ proves both bounds.

## Scope and checks

The permitted redesign $`R'=P,\ Q'=\{0\}`$ with all rooted orientations costs $`2Nm`$ inequalities symmetrically. The first line therefore gives the order of the **minimum symmetric positive cost**. The second line covers all common additions to the fixed pair when the tested lift is symmetric, including the [segment sum that destroys prefix optimization](symmetry.md#boundary-and-checks). Neither line forces symmetry, restricts an asymmetric circuit, or gives a lower bound for a redesigned negative term alone.

[Exact replay](matchings.py) checks the conditional operators by enumerating the even groups on $`4,6,8`$ labels, then $410$ tests on basis vectors using all permutations for four classes and all transpositions for six and eight classes. It checks the strict rank inequality by component counts for $`2{,}245`$ prefixes over $`k=4,6,8,10,12,16,24`$, including empty prefixes and all even classes. [Lean 4.19.0](Matchings.lean) proves the centering identity in `TreeMatchings.center` and the finite choice of a step and slot count in `spend` and `count` assuming the stated obstruction to moving mass and tail domination of later donors. All three list `propext`, `Classical.choice` and `Quot.sound`. The reduction, actions, rank test, preservation of feasibility and lexicographic application require human review. Priority and independent verification remain open.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/tree-complement-prior
python3 -B "$d/matchings.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/Matchings.lean")
```
