# One prime and a linear number of inputs

The [first proof](lift.md) uses one prime threshold per possible size of the old support. Here a single prime suffices. The colors encode the entire old support. This also quantifies the effect of letting different proofs of a minimal support give different answers.

Use any prime $`t\ge\max(n,3)`$, where $n$ counts the old inputs. The construction has $`n+16tq`$ native inputs with $`q=2^{256}`$. In the bounds of the first proof replace $E$ by

```math
 E_t=t\log^4(t+2).
```

One can take $`t=O(n+1)`$ by the same prime estimate. Thus $`E_t=O((n+1)\log^4(n+2))`$. The new circuit and covers remain nonuniform, exact on all inputs and positive except for the one source negation. The same $P$ as before now uses the [fixed code](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/fixed.md#two-properties-of-the-pure-words) at length parameter $t$, hence $`16t`$ positions, $`q^{8t}`$ pure codewords and both code properties up to $`6t`$ positions.

## A color with many bits

Identify the symbols with the field of $q$ elements in a fixed binary basis. Fix a nonzero binary linear functional $`\ell`$ on this field. Take a binary Toeplitz matrix $D$ of height $n$ and width $`256\cdot16t`$. For a vector $v$ of $`16t`$ field elements put

```math
 C(v)=\left(\sum_i\ell(v_i), Dv\right)\in\mathbb F_2^{1+n}.
```

Identify the last $n$ bits with a subset of the data labels. Choose $D$ so that **every** nonzero binary linear combination of the outputs acts by a nonzero functional on at least $`16t-t/4`$ symbol blocks. In particular this holds for the first output, which acts nontrivially on every block.

To see existence, draw independent fair diagonal bits. For any nonzero combination of the last $n$ outputs, the vector of coefficients is uniform on all input bits by the fresh diagonal argument applied to the transpose. Adding the fixed first functional preserves this. For a given combination the probability of at least $`\lceil t/4\rceil`$ zero blocks is at most $`2^{16t}q^{-t/4}`$ by a union bound. Even multiplied by $`2^{n+1}`$ this is below one. Fix such a matrix in the circuit. When $n=0$ just use the first functional.

For a bank $y$, at a position containing exactly two symbols $a,b$ put $`v_i=ab`$ using field multiplication. Put zero at all other positions. Write $`(\sigma,U)=C(v)`$. Use this new positive bonus in place of (2) of [the lift](lift.md).

```math
 W(x,y)=[|y|\gt17t]\ \lor\space
 \big([|y|=17t]\land[\sigma=1]\land[U\subseteq x]\big).
```

Here $`|y|`$ counts **raw bits**. The test is increasing on the full cube. On equal bank weight a comparable bank must be identical, and increasing $x$ preserves containment. On a pure word $W$ vanishes. Hence (4), (5) and both the original producer construction and the restriction back to a codeword apply unchanged.

**Gate charge.** Sort all bank bits by positive comparators. At weight $`17t`$ their sorted values are known and their complements can be hardwired. Reverse each comparator with inputs $a,b$ and outputs $`u=a\lor b`$, $`v=a\land b`$ using

```math
 \bar a=\bar u\lor(b\land\bar v),\qquad
 \bar b=\bar u\lor(a\land\bar v).
```

This supplies both rails of every input on that level. See [the earlier reversal](https://github.com/amcnamara/research-complexity/blob/ed7a621cf464679bcccc2da3aae79fa97da82eea/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-nullity/nullity.md#extending-by-one-rank) and [Valiant's slice bound](https://doi.org/10.1137/0215037). Compute $C$ with both rails and test containment by a conjunction of $`\bar U_i\lor x_i`$. AND the level computation with $`[|y|\ge17t]`$ and OR with $`[|y|\ge17t+1]`$. This eliminates any dependence on incorrect rails away from the level.

Sorting and reversal cost $`O(t\log^2(t+2))`$ gates at fixed $q$. The local field products cost a constant per position by a fixed truth table. For $D$ extend the rectangular Toeplitz matrix to a square of the larger dimension by filling unused diagonals and pad the input by zero if needed. Use [the same binary polynomial multiplication bound](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/fixed.md#the-original-price) as for $P$, with cost $`O(E_t)`$ including all ancestors. The construction pays for both matrices. No NOT is used by the bonus.

## A common square for all colors

Consider any proposed positive producer at guard-zero agreement and any exact language. Allow branch tags for the moment. Let $g$ count gates, $r$ the largest one-hole cover count, and $`\rho`$ the proportion of codewords on which the restricted producer differs from $f$ somewhere. Suppose $`g\le2^t`$ and $`\rho\ge2^{-t}`$.

Use the [error selection and grouping](extract.md#the-errors-choose-the-proofs), now descending past $`6t`$ positions and cutting at a child of weight between $`3t`$ and $`6t`$. In particular the old support $T$ stays the same throughout the group and satisfies $`B(T)=1`$ and $`f(T)=0`$. With $`d=2t-1`$ the loss factor is now

```math
 M=\rho^{-1} g\,3^{16t}4^n\le2^{30t}.
```

The overlapping positions number at least $`3t-\log_q M\gt2t`$. Taking $d$ of them and fixing the rest as in the first proof leaves at least $`q^d/M`$ distinct strings. Since $`M\le q^t/2^{d+1}`$, steps 1–3 of the [distance count](extract.md#finite-rectangle-estimate) supply a square indexed on both sides by a family $`Z\subseteq\mathbb F_q^t`$. In this square the number of ordered pairs differing everywhere is at least

```math
 H_*=q^{2t}/(2^{2d+1}M^2)\ge2^{448t}.
```

For each such ordered pair $a,b$ the only nonzero contributions to its color can occur at these $t$ coordinates and are computed from $`a_i b_i`$. We claim that for **every** specified color, at least $`2^{447t-2}`$ everywhere-different pairs have that color.

Fix a nonzero output character, meaning a sign $`(-1)^{u\cdot C(v)}`$ with $`u\ne0`$. On the selected coordinates this extends to a sign matrix on **all** pairs by using field products even at equal symbols. Only its entries on pairs differing everywhere will be counted. At an active coordinate the matrix is $`((-1)^{\lambda(ab)})_{a,b}`$ with nonzero binary functional $`\lambda`$. Its rows are orthogonal because multiplication by any nonzero difference permutes the field and $`\lambda`$ is balanced. The norm is $`\sqrt q`$. On an inactive coordinate the all-ones matrix has norm $q$. At least $`3t/4`$ coordinates are active by construction, regardless of the square selected by the cut.

For inclusion-exclusion fix a set of equality coordinates. On each assignment there, the missing signs are constant, and the remaining matrix has norm the product of its coordinate norms. Restricting both sides to the corresponding strings in $Z$ costs at most this product times the size of the part, by Cauchy–Schwarz. Sum the sizes to get $`|Z|`$ and then sum over equality sets. For $k$ active coordinates the absolute character sum on the required pairs is at most

```math
 |Z|(1+\sqrt q)^k(1+q)^{t-k}
 \le 2^{256t+129k+257(t-k)}
 \le 2^{417t}.
```

The indicator of a specified color $w$ is the average of $`(-1)^{u\cdot(C(v)+w)}`$ over all $u$. This follows by pairing terms that differ on a mismatching bit. The zero character contributes at least $`H_*/2^{n+1}`$ after averaging. The others together cost at most $`2^{417t}`$. Subtraction proves the claim since $`n\le t`$.

## What the language must pay

A splice in this square has bank weight at most $`17t`$, with equality exactly when the strings differ everywhere. The old answer stays false even under deletions. Hence every accepted entry differs everywhere and has $`\sigma=1`$. A rectangle of accepted entries has area at most $`q^t`$ by the first character's norm $`q^{t/2}`$ on the full product, since that character is active everywhere and constant negative on the rectangle.

Consider just the entries of color $`(1,T)`$. Their supports are minimal true inputs. Indeed $P$ accepts by occupancy and collision, $`B(T)=1`$, and $W$ holds. Removing a bank bit loses the weight test, while deleting any old label loses containment. Thus every such support has an accepted proof. Only this one color needs this conclusion.

Let $`h_T`$ count distinct minimal true supports with old part $T$ and bank weight $`17t`$ admitting both proof answers. Each rejected entry of this color charges one of these conflicts. A fixed support determines the unordered pairs in the square, so it is charged at most $`2^t`$ times by [the direction count](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/overlap.md). Consequently

```math
 r q^t + 2^t h_T\ \ge\ 2^{447t-2}. \qquad (11)
```

For support-only rules $`h_T=0`$, so $`r\ge2^{191t-2}`$. Even with arbitrary tags, $`r\le2^t`$ forces $`h_T\ge2^{446t-3}`$ for one fixed old support. These conflicts concern only guard-high minimal positives since $`B(T)=1`$ and $`f(T)=0`$ imply $`G(T)=1`$.

In particular with $`g,r\le 2^t`$ and support consistency on those minimal supports alone, fewer than a $`2^{-t}`$ fraction of codeword restrictions give a wrong answer anywhere. Pinning one good restriction proves $`S_0(f)\le g`$. The large-price case of [the extraction](extract.md#price-of-the-extracted-decision) gives $`S_0(f)\le\max(g,r)`$ in general. This strengthens the length and cost bounds while using the same original hypothesis.
