# When a linear number of asymmetric slots still costs cubic size

Use [the fixed-column identity (1)](descent.md#the-coefficient-hypothesis) with $n$ moved labels and the full permutation group. It is enough here to include the indicated rows and their translates. As before let $r$ be the real rank of the nonnegative exceptional contribution $F$. If $`|J|\lt\binom n3`$, use the [two-label support reduction](descent.md#3-spend-the-original-pair-multiplicity) and let $T$ be the number of good slots per unordered support pair. The slots can distinguish the two orders on that pair.

Take integers $`d\ge2`$ and $`L\ge2`$ with $`4dL\le n`$. Use $L$ disjoint groups, each consisting of four sets $`A_i,B_i,C_i,D_i`$ of size $d$. Call $`A_i,B_i`$ the cores and $`C_i,D_i`$ the fillers. At stage $i$ the active cliques are

* $`A_j\cup B_j`$ for $`j\le i`$,
* $`A_j\cup C_j`$ and $`B_j\cup D_j`$ for $`j\gt i`$.

Thus stage $i$ merges the two cores in group $i$ and retires the fillers there. All active cliques everywhere have the **same** size. The stage prices $`w_i`$ on the three displays below are different. For the relevant display impose this additional condition on the extra summand $H$,

```math
 \bigcap_{i=1}^L F_H(w_i)\ne\varnothing .                            \qquad (6)
```

No simultaneous optimizer is required for the translates used as tests. No point of $H$ is required to be invariant. Only the specified stages must share an optimizer.

**Claim.** In all three cases,

```math
 r\ \ge\ (L-T)(d-1)^2,\qquad |J|\ \ge\ \left(L-\frac{r}{(d-1)^2}\right)\binom n2 .             \qquad (7)
```

The second conclusion also holds if $`|J|\ge\binom n3`$, since $`L\le n/8`$ and $`n\ge16`$. This charges one exceptional rank budget and one pair multiplicity, with no averaging assumption on columns.

## The three tests

**Tree plus $H$.** Price all edges inside active cliques at one, everything else at zero. Fix a tree inside each core. Attach each filler vertex by a leaf edge to its own core, $`C_j`$ to $`A_j`$ and $`D_j`$ to $`B_j`$. Join the cores of group $j$ by **one arbitrary edge** in $`A_j\times B_j`$. Connect the groups to the fixed root by one edge per group, and attach unused labels to the root. This is a tree simultaneously maximizing all stage prices. Indeed the restriction to every active clique is a spanning tree on it, attaining the sum of the clique rank bounds. In particular the choices of the joining edges vary independently inside the common exposed face. The edge sets need not be nested.

**Edge permutahedron plus $H$.** Take the permutahedron on all edges of the rooted complete graph, with consecutive levels starting at one. In addition to the active clique edges, price at one all edges incident to any **retired filler**. Other prices are zero. The sets of high edges are now nested. Losing an old clique edge would require losing one incident to a newly retired filler, and that edge is included by the retirement rule. All edges of $`A_i\times B_i`$ enter together at step $i$. Descending levels on the successive differences, in any internal order, give simultaneous maxima. In particular the levels on any two of these joining edges can be swapped, holding all other entries fixed.

**Binary display plus $H$.** This is a conditional transfer of the exceptional-rank charge. It requires the following prices and variations in the image. In the singles and pair products of $n$ bits use the price

```math
 -\sum_{K\ {\rm active}}\left(\sum_{a\in K}x_a-2\right)^2
```

after dropping constants and reducing squares of bits. Equivalently active singles have price three and active internal pairs have price $-2$. Choose one variable label in each core and one fixed label in each filler, with all other bits zero. Every active clique has exactly two selected labels, both before and after its merge. The joining products in $`A_i\times B_i`$ give any one unit entry there. These words are available in $`C_n`$. Extra products outside the tested cores need not stay fixed. The conclusion also applies to a binary display admitting these prices with the indicated permutation action, mixed differences and simultaneous maximizing words. Condition (6) is on the projected addition if a projection is used. The coefficient hypothesis still has to hold for the corresponding full sum.

## A stage must pay either a new orbit or a rank contribution

Let $x$ range over the indicated simultaneous optimizers of the tested summand plus **one fixed** point from (6). Nonvertex columns are interpreted as in (1). The common price slacks vanish. Every good term vanishes separately and the exceptional remainder is zero there.

For an orbit $o$ of pair-supported slots, the coefficient on active labels depends, at a fixed stage, only on whether the two labels are in the same active clique or apart. Indeed the row stabilizer acts transitively on placements of each kind, even on ordered pairs. To see constancy across slots over a pair, transport by a relabeling carrying one slot to the other, then move the entire transported clique pattern back to the stage pattern while fixing the destination labels individually. Parity of the latter move can be corrected by a transposition of unmarked vertices within an active clique, since the clique size is at least four. The corrected move fixes the destination slot. Retired fillers, the root and unused labels do not interfere with this argument. Write $`a_i(o)`$ for the apart value at stage $i$ on these patterns.

Discard a stage if some orbit has its **first positive apart value** there. At most $T$ stages are discarded because every such orbit contains a slot over each unordered label pair. For a remaining stage $i$, take distinct $`a,b\in A_i`$ and $`c,d'\in B_i`$. Define

```math
 v_{ab,cd'}=\mathbf e_{ac}+\mathbf e_{bd'}-\mathbf e_{ad'}-\mathbf e_{bc}.
```

There are at least $L$ active cliques. Relabel the stage pattern to put $a,c$ together and $b,d'$ together in another active clique. Apply the four choices of swapping $a,b$ and swapping $c,d'$ and sum with signs $+,-,-,+$. The mixed price difference is $`2v_{ab,cd'}`$ for both edge tests and $`-4v_{ab,cd'}`$ in the binary test. Terms involving fewer than two marked ends cancel, including all singletons.

For each good slot missing either transposed pair from its support the mixed coefficient vanishes. For an odd toggle one may compose with a swap of two labels away from the support inside a clique of its source pattern to obtain an even move fixing the support. Otherwise the slot is supported on one label of each marked pair. The only possible coefficients on the four rows are the together and apart values. If $`z_j(x)\gt0`$, the together value at $i$ is zero by tightness at the original stage. Were the apart value positive it would have been positive at some earlier stage, where those exact two labels were apart. Earlier tightness forbids this. Thus the good part of the mixed slack vanishes on **every** such column. This is the finite step `noMixed` in [Exceptions.lean](Exceptions.lean).

Support values of the relabeled prices can differ. Pass to **differences of columns** to cancel these constants. The same signed combination of the exceptional rows then returns a fixed nonzero multiple of $`v_{ab,cd'}\cdot(x-x')`$. No signed term has been set to zero by itself.

Fix references $`b\in A_i`$ and $`d'\in B_i`$ and vary $a,c$ away from them. For every $`u\in A_i`$ and $`v\in B_i`$, **including** the reference row and column, take the column difference producing the change $`\mathbf e_{uv}-\mathbf e_{bd'}`$ on the joining entries by changing just the joining edge, or the two chosen core labels in the binary case. On the permutahedron use a swap and rescale the difference by the nonzero level gap. These choices leave the joining entries of other groups unchanged. By combining differences one can thus also realize each contrast $`\mathbf e_{ac}-\mathbf e_{ad'}-\mathbf e_{bc}+\mathbf e_{bd'}`$ there. The $`(d-1)^2`$ readings are independent on the space of joining differences. Indeed the contrast vectors themselves are independent by their entries away from the reference row and column, and all lie in the zero-sum space spanned by joining differences. Their Gram matrix is invertible. Taking linear combinations of the column differences by its inverse isolates an identity matrix in every remaining group. The exceptional rank is therefore at least the sum of these dimensions, by `rankCost` in [Exceptions.lean](Exceptions.lean). Equation (4) gives the second part of (7).

## Rates and scope

For $`r\le Cn`$ take a fixed $`d\ge2`$ large enough that $`C/(d-1)^2\le1/(16d)`$ and $`L=\lfloor n/(4d)\rfloor`$. Under (6) for this choice, (7) implies $`|J|=\Omega_C(n^3)`$. In fact if (6) holds for every scale under consideration and $`|J|\lt\binom n3`$, then

```math
 T+1=\Omega\left(\min\{n,n^2/(r+1)\}\right).                         \qquad (8)
```

If $`T+1\le n/16`$ take $L=2(T+1)$ and $`d=\lfloor n/(4L)\rfloor\ge2`$. Then $`d-1\ge n/(12L)`$ and (7) gives $`r\ge n^2/(288L)`$. Otherwise the first alternative already holds up to a constant. For example $`r=o(n^2/\log n)`$ forces growth beyond $`n^2\log n`$ in this regime. With one specified test size use (7) directly.

**Where this can fail.** Take the first two distinct stage prices. In each display they are linearly independent. Choose a direction $v$ evaluating positively on one and negatively on the other. The segment $[0,v]$ as an added term has no common optimizer. Even the sum over all label translates of that segment still fails (6), since an optimizing decomposition would optimize its original segment too. Thus even symmetric additions can violate the hypothesis. The [all-price descent](descent.md) still works in this situation.

For the common-column argument it suffices to have the stated varying joining differences in the positive simultaneous face itself. Condition (6) supplies them cheaply in the proof. In the permutahedron case, pricing just these rows and their translates is sufficient, including for a sum with a noninvariant extra term satisfying (6). This directly tests one table. No simple lift, attainment by a unique vertex, or symmetry of an arbitrary replacement lift is used.

**Comparison.** [The two-clique test](../tree-complement-prior/symmetry.md#3-prefixes-with-two-four-vertex-cliques) at `69e3e4755566f687a0ae33787ba15346a7a86cd0` exposes one contrast in a separate ordering per stage. Here all groups are present at once, with the same active clique size before and after a merge. This both permits oriented slots and makes every contrast readable on a single common face. Charging ranks of unrelated columns in separate tables would not justify (7).
