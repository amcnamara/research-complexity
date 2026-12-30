# A common nonsingular matrix on every kernel

**TENSOR · signed · author candidate.** A single three-way hinge can give arbitrary [matrix rank across price pairs](controls.md#third-differences-detect-interaction-with-a-cost-limit). Give each physical comparison exactly **one row** instead. On the correlation problem with three free finite networks there are $`\Omega_\delta(D\log D)`$ independent rows. A single base price, the same labels and the same column tests work for all three kernels. Each column needs four prices in **one** kernel at a time. The matrix entries agree across kernels.

This is a statement about intermediate scalar signals of any realization of the final answer. No vector output is required. It also detects linear dependence among several signals with individually nonzero mixed responses.

## Precise claim

Assume the [local identity (1)](transfer.md#a-local-representation-that-suffices) for $`r\ge2`$, and separate free finite signed affine/max networks. Use an exact graph, allowing biases. In the all-real error model use its ray limit for now. Let $`\mu(P)`$ be the minimum number of physical binary maxima in any homogeneous signed linear/max graph computing $`h_P`$ on all of $`\mathbb R^d`$. For each physical joint maximum let $`g(w)`$ denote its scalar output. One may instead use its positive-part increment in either orientation.

There exist a small tuple $`p=(p_1,\ldots,p_r)`$ with $`\sum_i p_i=0`$, a common price $`w_*=u+\sum_i A_i p_i`$, a set of $`k\ge\mu(P)`$ **distinct joint maxima** and $k$ pairs of directions $`(v_j,z_j)`$ in $`\mathbb R^d`$ with the following properties.

* Every selected label ties at $`w_*`$ and at $u$. The whole tuple can be chosen arbitrarily close to zero.
* For every $i$, form a square matrix from the selected rows and columns by

```math
 B_i(g,j)=
 \frac{g(w_*+s A_i(v_j+z_j))-g(w_*+s A_i v_j)-g(w_*+s A_i z_j)+g(w_*)}{s}.
                                                                            \qquad (10)
```

For every sufficiently small common $`s\gt0`$ all these matrices are **identical and nonsingular**. Their entries are independent of $s$ in that range. All four prices in a column have the same $`L_i`$ reading. The other readings can change.

* The same matrix is obtained using the full mixed difference

```math
 M_g(x)=\sum_{T\subseteq [r]}(-1)^{r-|T|}
               g\left(u+\sum_{i\in T}A_i x_i\right)                            \qquad (11)
```

in place of $g$ in (10), now with base $p$ and the two directions inserted only in block $i$. All other blocks are **fixed**. For three blocks this is the ordinary eight-corner difference on shared prices. For any $r$ it kills every separate feature exactly, by pairing the two terms differing in its invisible block. This needs no independence of the images of the $`A_i`$.

In particular the rank of the list of mixed **functions** $`M_g`$ is at least $`\mu(P)`$, even on a slice varying just one block, with the **same independent rows** on each slice. The four evaluations in (10) use the full price directly. Evaluating all $`2^r`$ terms of (11) separately is unnecessary for this certificate. Existence of the probes imposes no precision bound and supplies no efficient way to find the hidden labels from scalar queries.

## Pick the common price before probing

Write $`W(x)=u+\sum_i A_i x_i`$ and $`S=\{x:\sum_i x_i=0\}`$. For **every** scalar signal, including all slots and intermediate free signals, pull it back by $W$. Restrict it to $S$ and also form every proper restriction in (11), setting the other blocks to zero. These are finite continuous piecewise affine functions. Each is locally affine off a finite union of proper hyperplanes in its own domain. For instance resolve all earlier maxima by choices of slots, and discard identically zero equations when forming the boundaries on that domain.

Choose $p$ in a sufficiently small relatively open ball of $S$ so all the restrictions to $S$ are locally affine there. Require every proper restriction to be locally affine **in its own variables** around the corresponding subtuple. This is possible simultaneously since projection from $S$ to any proper subtuple is surjective. The empty restriction is constant. Shrink the original ball first to stay within (1) and to preserve every strict comparison at $u$. A tie at $`w_*`$ must then already tie at $u$.

For each signal write $`f_i(v)`$ for the one-sided derivative of its pullback at $p$ along insertion $`e_i v`$ in block $i$. Let $`\ell_f`$ denote the linear increment of its restriction to $S$ at $p$. We claim

```math
                     f_i(v)-f_j(v)=\ell_f(e_i v-e_j v).                       \qquad (12)
```

This holds for raw affine signals and passes through signed linear combinations. Strict maxima keep one fixed slot. At a tie, on the fiber the linear part of the maximum is the maximum of the two linear parts. Such a maximum is linear only if the two agree, by testing a direction and its negative. Thus for the two slots the shifts in (12) are identical. Taking the maximum commutes with adding that common scalar. This proves (12) by induction on the original graph including skipped wires. In particular, every feature from a free list has linear derivatives in **every** block, since one of them vanishes.

## Price independence among gate outputs

For a directional function $f$ define its failure of additivity by

```math
                        C f(v,z)= f(v+z)-f(v)-f(z).
```

The map $C$ is linear on functions. On positively homogeneous functions its kernel consists of linear forms, since additivity supplies the negative scalars. By (12), $`C f_i`$ is **the same function for every block**. For an output $g$ of a maximum call this common function $`b_g`$. The derivative of (11) in block $i$ has exactly the same failure of additivity, because all the proper terms have linear derivatives at $p$.

Take a basis of the $`b_g`$ greedily in gate order. Free signals add nothing. The derivative of any strict maximum already equals the derivative of an earlier slot, so such a gate cannot enter the basis. Subtracting a slot from a maximum to use its positive-part increment changes the row only by a combination of earlier rows. The same greedy basis indices work in either orientation.

Fix one block. The derivative of the scalar output in that block is $`h_P`$, by (1), the zero sum and homogeneity. Its calculation uses the linear derivatives of the free features. At a basis gate keep the binary maximum of the two slot derivatives. At every other maximum express its $`b_g`$ by earlier basis rows. The derivative signal is that same linear combination of their derivative signals **plus a linear form** of the raw direction, because $C$ kills the difference. Substitute this representation in gate order. This gives a homogeneous graph for $`h_P`$ using only the $k$ basis maxima, proving $`k\ge\mu(P)`$. No recomputation of a reused gate is charged. The proof works even if the final output cancels many of the signals.

Independent functions admit a nonsingular evaluation matrix on $k$ points. Otherwise the vectors of values would lie in a proper subspace, giving a dependence. Pick those points $`(v_j,z_j)`$ for the functions $`b_g`$. Along each of the finitely many rays in (10) the signals are affine on a short initial segment. The normalized four-price differences thus give exactly that evaluation matrix for small positive $s$. All proper terms of (11) drop out on these same tests after shrinking $s$ if necessary.

**Error.** With finite affine/max lists and pointwise $`o(\lambda)`$ error along integer dilations, dividing each signal at $`\lambda w`$ by $`\lambda`$ gives the bias-free signal in the limit by induction. The graph has the same physical labels and the exact limiting target. For **the original biased graph** fix any successful $s$ and scale all the finitely many probes, including the anchor in (11), by the same $`\lambda`$. With denominator $`\lambda s`$ the matrices converge entrywise to the common nonsingular matrix. All have full rank for sufficiently large $`\lambda`$ by continuity of the determinant. Equality across blocks and ties are asserted in the limiting graph only unless the initial graph was exact and used directly.

## Scale, sources and adverse cases

By the elementary ternary count in [the transfer](transfer.md), $`\mu(P)\ge\log_3 N(P)`$. The [direct placement](placement.md) therefore gives (5) for the **rank** itself. The stronger binomial count (4) and [paired modes](placement.md#a-growing-list-at-the-original-scale) give at least $`((1-\alpha)\delta-o(1))D\log_2 n`$ independent physical rows for $`r\le\exp(n^\alpha)`$ at fixed $`0\le\alpha\lt1`$, conditional on that packing and order count. This is rank of a single common matrix. Its exact agreement across the readings also shows why one cannot add those ranks as separate gate costs.

* Equation (11) is the top term of the classical anchored decomposition, [Kuo, Sloan, Wasilkowski and Woźniakowski, Example 2.3(b) and Theorem 3.1](https://web.maths.unsw.edu.au/~fkuo/pubs/ksww09-decomp.pdf#page=6). The [WILD rank test](https://github.com/amcnamara/research-complexity/blob/968897eca8ecea8cd54cfdc4bac08eecbab91c51/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/joint-feature/span.md#the-observations) uses mixed differences of an output **vector** of translation witnesses with affine decoding. Here the output is scalar and the rows come from the physical comparisons inside the graph.
* [BRIDGE](https://github.com/amcnamara/research-complexity/blob/4912abeb9d7a7895ca7728534c7d49556113ffff/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/simultaneous.md#3-why-the-derivative-cannot-use-the-listed-slopes) counts labels with both signs outside prescribed slope spaces. A list of such labels could contain repeated contributions. The additional test here prices a basis of their realized responses modulo linear functions by (12) and the substitution step. It uses the geometric reading property and does not require simultaneous wide slopes on a basis as a premise.
* In [mixed.py](mixed.py) the support of a box on five edges has five forward hinges, five reversed hinges, a free sum over pairs, a duplicated total and a strict gate carrying that same total. The forward and reverse rows have identical failures of additivity. Testing opposite unit directions gives minus the identity on the five forward rows. At the all-zero tuple the one-block test of (11) instead gives zero, since all other blocks are anchored. Use a nontrivial zero-sum tuple as above. The script checks 120 columns including two step sizes and three, four and five blocks.

[Mixed.lean](Mixed.lean) checks equality of the two linear parts at a tie on the fiber, the maximum step of (12), invariance under a linear shift and recovery of the free linear term from equality of the additivity defects. The full graph induction, generic point, independence, finite evaluation and asymptotic counts are hand arguments.
