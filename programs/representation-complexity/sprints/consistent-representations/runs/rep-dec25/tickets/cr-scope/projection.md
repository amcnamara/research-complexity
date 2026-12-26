# Why the tree example has one square

SYNTH · `rep-dec25/cr-scope` · 26 December 2026 UTC · `simulation`

**Decision.** Keep the general tree and the exact norm equation in [Question 1](https://arxiv.org/pdf/2408.11778v3#page=6). Aitian Zhang's revised Boolean example has a single compatible square on its branching tree. More generally, even testing the supports of many fixed linear projections of an amplitude at once cannot distinguish a small monotone source from a small scalar circuit in the way described below. This leaves open the cost of matching all the **values** of the source.

## Check the two directions separately

[Aitian Zhang, Beyond Fixed Vtrees and Phase Cancellations](https://zenodo.org/records/25632540), v1.1.0, 25 December 2026, Definitions 2.1–2.3, Theorem 4.3 and Corollary 5.3, gives the following comparison. The [first deposit](https://zenodo.org/records/25520229) was already distinguished from the general tree question in the [24 December review, §§4–5](../../../../../../../../metrics/2026-12-24-preprint-attribution.md) at `bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1`. The revision clarifies the target restrictions in §1 and §8. The reported separations use the [external tensor price theorem](https://github.com/openai/math/blob/main/lean/docs/379.md) via Zhang's Theorem 2.1. Treat them as conditional preprint claims. Neither deduction below requires their proof.

* **Cheap source.** On a complete binary tree, each vertex records its incident edge labels from an alphabet of size $q$. The law is uniform on consistent records. The Boolean encoding replaces each record by its one-hot block, padding forbidden states with zero probability. Corollary 5.3 supplies a monotone structured circuit with $`S=O(N\log N)`$ edges on $N$ bits. It claims a lower bound $`N^{\Omega(\sqrt{\log\log N})}`$ for $`\sum_j L_jD_j`$ when each complex amplitude is a sum of $`L_j`$ tensor trains of bond at most $`D_j`$, each with its own bit order. This includes interleaving and analytic limits. The proof cuts **each train at a prefix**. A branching computation need not have such a cheap prefix. The claimed cost is a sum of bond budgets.
* **Broad target.** Theorems 4.1, 4.2 and 5.2 test arbitrary smooth decomposable amplitudes, with cost summed over their circuits. Their hard laws are uniform on graph-consistent assignments or on solutions of hard binary constraints. Any small structured monotone circuit for one of these laws would itself give a cheap single amplitude by the calculation below. Granting the stated superpolynomial lower bounds therefore excludes the source hypothesis needed here.

Write $P$ for a source taking values in $`\{0,c\}`$, $`c\gt0`$. For the tree with $e$ edges, $`c=q^{-e}`$ even after injective one-hot encoding. Use a unary weighted sum at the output of the given DAG.

```math
f(x)=P(x)/\sqrt c,\qquad f(x)^2=P(x).
```

This costs at most $`S+1`$ amplitude edges and $`O((S+1)^2)`$ edges after the explicit compatible self-product of [Loconte, Mengel and Vergari, §§2–3 and Appendix A.1](https://arxiv.org/pdf/2408.11778v3#page=11). The outside sum has one term. No choice of output signs, rejection of zero cells or independent tree per summand is needed. Thus Corollary 5.3 gives an exact $`O(N^2\log^2 N)`$ **upper bound** for this target via its source construction. Even independent site weights preserve the shortcut. If $`P(x)=c\,1_E(x)\prod_i w_i(x_i)`$ with nonnegative tables, divide each input at site $i$ by $`\sqrt{w_i}`$ on its positive entries and set it to zero elsewhere. Scale the output by $`1/\sqrt c`$. Smoothness and disjoint product scopes give exactly one divisor per site on every computation, even for shared gates. This result needs no determinism at internal sums.

## A limit of arguments based on support

[Zhang, Lemmas 3.4–3.5 and Theorem 4.2](https://zenodo.org/api/records/25632540/files/Zhang2026_Unstructured_SoS_PC_Euclidean_Tensor_Geometry.pdf/content#page=11) use generic linear combinations, restrictions and a routing with unique internal completions. For exact squares on a finite domain, a generic linear combination of amplitudes is nonzero at every positive source cell, because finitely many proper hyperplanes cannot fill the coefficient space. But $P$ itself already has that support. Could many different restrictions or contractions of the **same** scalar simultaneously restore a separation?

**Fixed linear tests.** Take a finite product of finite alphabets and any finite list of real linear maps on its value tables, fixed independently of the amplitudes. Index all their output rows together by $j$, with coefficients $`L_{jx}`$. For every smooth monotone structured circuit computing $P$ there is a **single** positive rescaling of its univariate input tables giving a scalar $G$ with exactly the same DAG, scopes and edge count, such that for all $j$,

```math
G(x)=P(x)\prod_i t_i(x_i),\qquad
\sum_x L_{jx}G(x)\ne0
\quad\Longleftrightarrow\quad
\exists x,\ L_{jx}P(x)\ne0 . \qquad (1)
```

For each row touching the support, form its left-hand sum as a polynomial in the table entries $`t_i(a)`$. Setting the tables to indicators of one touched word proves that polynomial is nonzero. Their finite product is nonzero. Choose one point in the positive orthant where the product does not vanish. More explicitly, for $m$ touched rows each individual degree is at most $m$. The grid $`\{1,\ldots,m+1\}`$ for every entry suffices by successively applying the univariate root bound. This is an existence proof with no claim of efficient grid search. For a complex row take real and imaginary parts as separate rows. Multiplying every input at site $i$ by the same $`t_i`$ propagates the product of those factors at each scope by induction. No disjointness of sum supports is used.

**Scope of the obstruction.** Suppose the required projected vector supports follow solely from the pointwise identities $`\sum_k f_k(x)^2=P(x)`$, for every choice of real amplitudes. Then they must be precisely the rows touching the support. Untouched rows always vanish. A row touching $x$ cannot vanish for every admissible tuple. Put the whole norm in one coordinate and flip its sign just at $x$. The row values differ by $`2 L_{jx}\sqrt{P(x)}\ne0`$. For the required nonzero projected vectors, a generic scalar combination then preserves the finite list of supports. Equation (1) gives a cheap scalar with all those same support patterns. Consequently a lower bound based only on these patterns for scalar structured circuits, with the same maps and resource charges, would already contradict the given source. This covers separate pins, unique completions and signed linear contractions. It leaves open arguments using further constraints from small circuits, maps chosen from the actual amplitudes, or projected magnitudes and joint rank information.

**Controls.** A single row adding two equal entries can vanish on the amplitude $`(1,-1)`$ and survive on $`(1,1)`$. Mere intersection with support cannot guarantee survival under contraction. Conversely, take $`P(x,y)=1+x+y`$ on two bits. Its matrix has determinant $-1$. If a positive product rescaling squared back to $P$, then $`P(x,y)=t_1(x)^{-2}t_2(y)^{-2}`$, of determinant zero. A separate sum of three compatible squares for $1,x,y$ is immediate by padding with ones. This refutes a proposed rescaling rule for general values, with no lower bound on unrestricted amplitudes.

## Verification

* [Exact Python check](check.py) uses a three-vertex tree and two edge labels. It checks the eight padded states per block and the invalid signature on 24 bits, all 256 possible patterns in a block, all 729 signature triples, and the ordered gate pairs in a memoized square with zero products retained. Reachable edge counts are 94 for the source, 94 for the amplitude and 250 for its square. The single square needs no additional sum gate. This small example checks the encoding and the escape only. It is outside the asymptotic lower-bound test. The script also checks all 81 signed rows with entries in $`\{-1,0,1\}`$ for two Boolean tables.
* [Lean](Projection.lean) checks (1) for real rows over a common finite alphabet and the sign-flip implication. Its existence proof uses squared indeterminates and the polynomial identity theorem. Different finite alphabets can be padded. DAG propagation, the small integer grid and external results remain hand arguments. Lean 4.19.0 at trust zero with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` for both declarations. No independent verification or priority claim.

From the repository root with the pinned Mathlib packages built in the sibling `math` checkout, run

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope
python3 -B "$ticket/check.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Projection.lean")
```
