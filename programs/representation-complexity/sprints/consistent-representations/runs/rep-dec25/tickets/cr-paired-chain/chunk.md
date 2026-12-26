# Pairing paths by their first differing chunk

TIMING · `rep-dec25/cr-paired-chain` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate

Let $`k\ge1`$ and let the four real variables at site $i$ be $`x_{i,(a,0)}=u_{ia}`$ and $`x_{i,(a,1)}=v_{ia}`$ for $`a\in\{0,1\}`$. Use positive left and right boundary vectors $l,r$ and

```math
M=\begin{pmatrix}1&1\\1&2\end{pmatrix},
\qquad w(a)=l_{a_1} r_{a_k}\prod_{i=1}^{k-1} M_{a_i a_{i+1}} .
```

The required identity is

```math
\sum_j f_j(x)^2=P(x)=
\sum_{a\in\{0,1\}^k} w(a)\prod_i(u_{ia}^2+v_{ia}^2). \qquad (1)
```

**Upper bound.** There is a single real vector of multilinear amplitudes on a chronological binary tree satisfying (1) on every real tuple, with $`2^{O(\sqrt k)}`$ total edges including explicit self-products and the final sum. The construction works with any nonnegative link matrices, which can be different at each gap. It is not polynomial. The point here is to get this exponent with just linear binary labels and quadratic signs, for comparison with the lower test.

The exponent alone also follows from [successive cuts](../cr-free-range/edges.md) at `a97a9ffb9f41b6ef433508a7bf5a3e7cbe995780`. Fix the states at every $`\lceil\sqrt k\rceil`$-th site. In each remaining segment split by single bonds in halves **down to individual sites**. The [matrix rule](../cr-build/lift.md#construction) at `920affd4871ad26e48b977431fb8a757bc85bc3e` gives one plus log order at most a constant times the segment length, since it doubles at most once per level, starting with constant log order. Combine segments by matrix multiplication and concatenate over the fixed states. In using a bond split one can take the single label to be the state of the site immediately to the left, absorbing its interaction into the right piece. A literal square root table on many sites, which was available on Boolean inputs, would not in general be multilinear in the real variables.

## A signed construction with one label per word

A word $`z=((a_i,t_i))_{i=1}^k`$ chooses one variable per site. Split it into chunks of $b$ letters separated by a single pinned **letter**. In order, repeat $b$ unpinned positions then one pinned position, ending when the word runs out. Pad a final short chunk with zeros. Write $`z_1,\ldots,z_m`$ for the chunk vectors in $`\mathbb F_2^{2b}`$, excluding the pins. The label $`Hz`$ consists of the pinned letters and $`\sum_j z_j`$ over the binary field. It has at most $`2b+2\lfloor k/(b+1)\rfloor`$ bits.

For two chunks $`x=(a_i,t_i)`$ and $`y=(c_i,d_i)`$, use the following bilinear form and sign exponent in the binary field.

```math
A(x,y)=\sum_{i=1}^b (a_i c_i+t_i d_i+a_i d_i)
+\sum_{i=1}^{b-1} a_i c_{i+1},
\qquad Q(z)=\sum_{j\lt h} A(z_j,z_h).
```

The vector is

```math
f(x)=\sum_z (-1)^{Q(z)}\sqrt{w(a)}\, e_{Hz}\prod_i x_{i,(a_i,t_i)} . \qquad (2)
```

Here $`e_\lambda`$ denotes a coordinate vector. The sign construction uses the binary twisted multiplication idea of [Lenzhen, Morier-Genoud and Ovsienko, Sections 1 and 3](https://arxiv.org/pdf/1007.2337v2). The extra nearest-neighbor term in $A$ addresses whole runs of differences in this weighted chain.

## Cancellation for arbitrary input values

The diagonal in the squared norm of (2) is (1). Consider an ordered pair of different words with the same label. All pins agree. Let $j$ be the first differing chunk, let $d$ be its binary difference and write $`d_i=(s_i,t_i)`$. The differences in later chunks sum to $d$.

Within this chunk, select the first nonzero position. If its state difference $`s_i`$ is one, take the whole maximal consecutive run with state difference one containing this position. Otherwise take just this one position. Let $e$ agree with $d$ on the chosen component and vanish elsewhere. Exchange the two letters at each chosen position. This adds $e$ to both chunk vectors. The two updated labels still agree with each other. Their common value may change, which is allowed by the **final** norm condition.

The exchange is a fixed-point-free involution. Indeed the full difference and the selected component do not change. The product of the two monomials is unchanged. The product of the two weights is unchanged as well. Internal links exchange their factors, and any state-changing component has equal exterior states at its boundary, if present. A single coordinate-only exchange leaves every state unchanged. Positive boundary factors also preserve their product.

Only phase terms incident to chunk $j$ change. The earlier chunks agree, so the change in the sum of the two phase exponents is $`A(e,d)`$. For a chosen component of length $h$, the local part contributes $h$ since $`s^2+t^2+st=1`$ for every nonzero binary pair. The link part contributes $`h-1`$ by maximality of a state run. For a singleton with no change of state it contributes zero. Thus $`A(e,d)=1`$ and the two terms cancel. This proves (1) without an identity on arbitrary incoming vectors.

## Compiled cost

Process letters in chronological order. Keep the preceding state, the pins so far, the sum of completed chunks and the current incomplete chunk. The position in a chunk is fixed by the layer. When finishing a chunk $y$, add $`A(p,y)`$ to the phase by multiplying the transition by its sign, where $p$ is the preceding chunk sum. Then replace $p$ by $`p+y`$. Each letter choice multiplies the current amplitude by a linear leaf and the corresponding square root of a link or boundary factor. Sum histories reaching the same register state. At the end merge by the output label.

There are at most $`W=2^{1+4b+2\lfloor k/(b+1)\rfloor}`$ states per layer. The shared amplitude circuit has $`O(kW)`$ gates and edges, at most $W$ outputs and at most $`O(kW)`$ joint rank at any tree edge by expanding the gates on that scope. At one leaf the product of two linear forms has at most sixteen monomial terms. Use [compatible memoized multiplication](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d`, even separately for each output. This costs $`O(W(kW+1)^2)`$ edges including final links. Take $`b=\lceil\sqrt k\rceil`$. All choices of coefficients precede all evaluations.

**Control.** With all links positive of rank one, absorb the two factors into neighboring site weights. The polynomial is then a product of four-coordinate squared norms after positive scalar changes at the leaves. Multiply quaternions, projecting onto all four real outputs. This costs $`O(k)`$ amplitude edges on any binary tree and $`O(k^2)`$ compiled edges with the same conservative counting. Within (2) one can instead omit the pins and use single-letter chunks when the links factor, since even a single state exchange preserves the product of weights.

## Checks

[Lean](Chunk.lean) checks the nonzero-pair value, run parity, phase change given the later sum and a real cancellation identity. Its four axiom reports at trust zero use a subset of `propext`, `Classical.choice` and `Quot.sound`. [Python](chunk.py) expands the grouped squares using integer coefficient pairs in the basis $`1,\sqrt2`$. It checks 2,142,144 ordered mixed pairs for seven length and chunk choices through length seven. Removing the adjacency term breaks the identity at length five with chunk length two. It also checks 486 exact rational evaluations with both coordinates live at every site, for full-rank links and rank-one resets. The involution, the complete circuit construction and costs are hand arguments pending review.

```sh
python3 -B "$T/chunk.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Chunk.lean")
node graph/github_math.cjs "$T/chunk.md"
```
