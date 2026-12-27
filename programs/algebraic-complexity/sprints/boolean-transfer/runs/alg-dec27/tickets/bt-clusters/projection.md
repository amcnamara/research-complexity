# Extracting the permanent from a cut coefficient

Use the [edge tables and bit-pair model](clusters.md#setting). On every injection, a particular accessible table $F$ agrees with the same edge function $f$. Suppose

```math
T\subseteq E,\qquad t=|T|\ge2,\qquad
\beta=\mathbb E_x f(x)\prod_{e\in T}x_e\ne0.
\qquad (5)
```

By [the cluster bound](clusters.md), for fixed omitted fraction $\eta$ we may take $`T=\delta(A)`$ of size $`t\ge h\lceil\eta n/2\rceil`$. Only (5) is needed here. The selected coefficient may have other coefficients of the same or higher degree beside it. There is no prescribed prefix and no lower bound on $`|\beta|`$.

**Two conclusions.** If on collisions the table depends only on the addressed data at that raw tuple, there is a **single projection** to the permanent of order $`k=\Theta(\sqrt t)`$. If instead it is invariant under permutations of the unused data at that tuple, a **linear combination of polynomially many projections** suffices. The [single-substitution limitation](affine.md) explains the distinction. The reductions here are nonuniform.

## Isolating the coefficient

Use $`z_p=(-1)^{u_p}`$ for the sign of a data bit. For each fixed raw tuple the substitution $`(X_p^0,X_p^1)=(1/2,-1/2)`$ at a data position takes its signed average. The pair $`(1/2,1/2)`$ takes its ordinary average. For selector bits, the two entries are the weights for the two values of that bit. This evaluates the formal table polynomial by summing over assignments with the product of all these weights.

Apply the [two-array construction at 3f7ec9ae4](https://github.com/amcnamara/research-complexity/blob/3f7ec9ae45efba0ecd3d847642ac9259301a8140/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-tiny/projection.md#two-copies-of-an-array). Take the largest power of two $k$ with $`2k^2\le t`$. In the redundant case fix to zero the raw coordinates outside a basis of decoder columns. The remaining bits bijectively label the pool. In either case reserve an array of $`2k^2`$ locations using one flag and two indices of $`\log_2 k`$ free bits each. Other coordinates are fixed. All bit restrictions use indicator pairs and all free bits weights one and one unless a weight is specified.

* Use $k$ row roles, each choosing a left location in its own row.
* Use $`k^2`$ cell roles. The role for $`(i,j)`$ selects its own left or right location with flag weights $`(1,W_{ij})`$.
* Use $`k-1`$ labeled filler roles per column, each choosing a right location in its own column.

All these roles are in $T$. Pin the others in $T$ to distinct locations outside the array. Let $S$ consist of the array and these extra pins, so $`|S|=t`$. **Pin every role outside $T$ to a distinct location outside $S$, and average its data bit.** There are $`M=N-(m-t)\ge2t`$ data positions left. Every allowed tuple maps $T$ into $S$.

On any injective allowed tuple the image of $T$ is precisely $S$. The Fourier coefficient of the remaining data table at $S$ is exactly $\beta$. Indeed, the pins give independent uniform signs to all $`m-t`$ other roles and those in $T$ are a permutation of the signs in $S$. Averaging the other roles eliminates all edge coefficients meeting them. On the remaining $M$ positions the only degree $t$ coefficient that can survive is at $S$. Independence from the role-to-location bijection makes its value common.

On a collision, let $`D\subsetneq S`$ be the image of $T$. If, given raw words, $F$ depends only on addressed signs, then after the above averages it depends only on signs in $D$. The coefficient at $S$ is zero. Hence one can simply take signed averages on $S$ and ordinary averages everywhere else. This admits no leakage from a tuple where a role outside $T$ might also have touched $S$, since those pins are disjoint.

## Unused-data symmetry

If the value on collisions may also depend symmetrically on unused data, apply the following functional to the remaining table $g$. This is the [earlier paired filter, equation (5)](https://github.com/amcnamara/research-complexity/blob/3f7ec9ae45efba0ecd3d847642ac9259301a8140/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-tiny/projection.md#injections-and-symmetry-of-the-unused-data).

```math
L_S(g)=\sum_{|Q|=t}
\frac{(-1)^{|Q\setminus S|}}{\binom{M-t}{|Q\setminus S|}}\,\widehat g(Q).
\qquad (6)
```

At an injection this still gives $\beta$. At a collision the coefficients in (6) depend only on $`Q\cap D`$. All outside pins were averaged separately, so permutations of the other unused positions commute with taking that average. Equivalently it suffices to require just this condition on the remaining coefficients, as in the earlier equation (4). In terms of the original table, these are the coefficients indexed by $Q$ avoiding the pins, with no pinned position included.

For cancellation, choose a uniform injection $\pi$ from $S$ into its complement among the $M$ positions. Take the inner product with $`\prod_{p\in S}(z_p-z_{\pi(p)})`$ and average over $\pi$. This gives (6) because the partners of any $j$ replaced positions form a uniform $j$-subset of the complement. For every pairing there is a pair avoiding $D$. Swapping the choice within that pair reverses the sign and preserves intersection with $D$. This kills the collision. In particular, no symmetry between different raw tuples is assumed.

To evaluate (6), substitute $`((1+u)/2,(1-u)/2)`$ on $S$ and $`((1+v)/2,(1-v)/2)`$ on its remaining complement. This generates the Fourier sums by size of intersection with $S$ and size outside it. Apply the weighted coefficient extraction for $`u^{t-j}v^j`$ by grid interpolation using $`(t+1)(M-t+1)`$ evaluations. Bidegrees are at most $`(t,M-t)`$ regardless of intermediate degree. The raw weights are unchanged between evaluations.

## The matrix polynomial and cost

Only bijections contribute after either test. To fill all left positions, exactly those cell roles displaced by the row roles must switch to the right. The filler count leaves exactly one such displacement per column. Thus the switch positions give a permutation. Every permutation occurs with $`((k-1)!)^k`$ choices of the fillers. The result is

```math
\beta\,((k-1)!)^k\mathrm{per}_k(W).
\qquad (7)
```

The scalar is invertible over the reals. In the single projection its reciprocal can be absorbed by scaling the two constants at one never addressed data position, since each monomial uses exactly one of them. The only indeterminates substituted are the individual flag entries $W_{ij}$.

Let $s$ be the total binary arithmetic size of the accessible DAG with sharing. One selected output costs at most $s$, with no expansion into parse trees and no factor for the number of outputs. The resulting arithmetic circuit over $\mathbb R$ uses $`O(s+1)`$ binary operations in the first case and $`O((t+1)(M-t+1)(s+1))`$ in the second. With arbitrary fan-in, binary size is linear in the wires after discarding unused nodes. For a nonnegative circuit with $g$ operation gates it is also $`O((g+K+1)^2)`$. Each active gate on a path to the chosen output has a fixed bit scope, by extending each of its monomials with the same monomial choices along that path. A product cannot repeat a nonempty scope. Combine constants, parallel weighted summands and unary forms on the same bit before binarizing, as in [the gate accounting](https://github.com/amcnamara/research-complexity/blob/a9d72b53e57aee7d5900ce9d4f34eee2c1955c91/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-dense/dag.md#gate-scopes-and-size). The same bound applies for syntactically scoped signed circuits. For arbitrary signed representations use binary gates or wires. A separately supplied circuit to expose an output must be included in the cost.

For fixed omitted fraction, $`k=\Theta_\eta(\sqrt m)=\Theta_\eta(K^{1/4})`$. **Conditional size consequence.** With [OpenAI, 24 November 2026, Theorem 1.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/intro.tex#L22-L51) as an external premise, either collision convention gives

```math
\exp\!\left(\Omega_\eta\!\left(\frac{(\log K)^2}{(\log\log K)^2}\right)\right)
```

as a lower bound for gates and for wires of the whole nonnegative DAG. Polynomial interpolation overhead and quadratic binarization preserve this scale. The [formal exact corollary](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Computability/VPVNP/Separation.lean#L31-L38) alone gives eventual superpolynomial size. The threshold does not depend on the positive shift. Only the scalar normalization does.

## How much address independence is needed?

It suffices that one large coefficient be constant and nonzero over the allowed injection tuples in the construction. Here is a uniform relaxation. Fix a common partition of the roles into $q$ groups. Allow the injection tables to depend arbitrarily on the **unordered image set within each group**. Before finding (5), assign each group a fixed, disjoint location set of its size, containing a binary subcube of the largest power-of-two size that fits. Separate prefixes for the groups are possible for fixed $q$ and large $m$ since $`N\ge2m^2`$. Choose the canonical raw encoding described above.

Apply the cluster argument on these fixed images. Some group contains $`t'\ge t/q`$ roles of the resulting $T$. Use the largest array with $`2k^2\le t'`$ inside that group's subcube and fill all other image locations by pins in their respective groups. For roles of $T$ outside the array take **signed** averages at their distinct pins. For roles outside $T$ take ordinary averages. Use as $S$ the array together with all signed pins. Every allowed injection preserves every group image, so (5) remains common. This proves the same order for constant $q$, including one global unordered image set.

If arbitrary dependence on the raw tuple is admitted, the per-output conclusion fails under the external size premise. Split the certificate by **all** raw tuples. On an injection use the singleton version of (4) from the [ordered partition proof](clusters.md#exact-degree-via-ordered-partitions), gated by its fixed raw tuple. The selected edge positions are distinct, so each of these outputs has a polynomial nonnegative circuit by expanding the bounded-degree vertex condition, pinning it in the prefix and combining pairs of parity indicators on the remaining bits. On a colliding tuple, one can simply split by the signs on all its distinct locations and use a weighted cylinder for each such assignment. These collision-only outputs are allowed, and one may assign each to any violated extended vertex if support is required there too. Each output depends only on addressed data for fixed words.

This construction has up to $`2^{m\ell}(n+2^m)`$ outputs. Its total cost is large. It refutes the inference to a single hard output, without giving a small total certificate. The shore proof still works on every injection separately, but a summand so obtained could be zero at every other raw tuple. In particular its coefficients need not persist over the bijections in (7).
