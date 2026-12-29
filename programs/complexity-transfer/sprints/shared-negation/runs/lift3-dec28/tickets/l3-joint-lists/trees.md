# One forced tree defeats simultaneous corrected references

Use [the common choices](joint.md), [mixed tasks](banks.md) and [correction rule](references.md). Keep the same three lower premises. No new expansion or spanning-tree premise is needed.

**Claim.** For sufficiently small fixed $`\alpha,\beta,\gamma\gt0`$, consider any family of at most $`2^{\gamma P}`$ graphs $F$ on the physical vertices, each with

* at most $`\alpha P`$ separator vertices leaving components of size at most $`\alpha P`$, and
* arbitrary fixed default edge bits outside $F$, different for each design if desired.

Then **one** mixed product inside $`Z^\dagger`$ survives both the previous simultaneous primal tests and all the corrected references, even granting every valid relation (10). In any one trial the circuit may choose all bits on $F$ without restrictions and override any $`\beta P`$ further defaults after seeing the word. It may select a different trial on each raw word. This statement also applies to a catalogue indexed by short records and further short messages when the total number of distinct designs meets the bound. In particular this covers treewidth $`o(P)`$ at polynomially many fixed references, by [the separator argument](joint.md#model-and-quantified-test).

The failed implication concerns a **single coherent reference** whose stars each satisfy (10). We allow arbitrary power for testing that implication locally. The proof has no implication for the [different mixed readout](readout.md), which can ignore the forced tree.

## A part of the guest without bridges

The original subcubic guest has order $`n=\Theta(P)`$ and positive edge expansion $h$ by [the group rounding argument](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#two-disjoint-expanders-in-the-host) at `af686a76aa49bc666b7b97768c3ff778afc47d3c`. Decrease the constant fraction of used task vertices in [the two sets of tasks](banks.md#geometry) so it is at most $`\varepsilon n`$ with $`3\varepsilon\lt h/32`$ and $`\varepsilon\lt1/16`$. All three task counts still have order $`P/\ell`$. Delete just these vertices for the purpose of finding a tree.

Iteratively discard any nonempty subset of at most half the current order with current edge boundary less than $`\lambda=h/4`$ times its size. The union of the iterative discards never reaches $`n/4`$. At the first such time its size $t$ would be between $`n/4`$ and $`5n/8`$. Its original boundary is at most $`\lambda t+3\varepsilon n`$, since earlier discards cost only their then-current boundary. This is less than $`hn/4`$, contradicting expansion on the smaller shore. Thus a linear induced subgraph with expansion at least $`\lambda`$ remains.

Every bridge there cuts off at most $`1/\lambda`$ vertices on its small side. Delete the bridges, contract the resulting pieces and orient each edge of the quotient tree toward its large side. A sink piece $W$ has only small branches hanging from it, at most three per vertex. Hence $`|W|\ge (n-\varepsilon n-n/4)/(1+3/\lambda)`$. This connected piece has no bridges, since every nonbridge lies on a cycle of nonbridges. A cut inside $W$ extends to one of the previous graph by attaching every hanging branch to the side of its attachment. The smaller shore does not shrink and the boundary stays the same. Thus $W$ has expansion at least $`\lambda`$. Fix a constant $`c\gt0`$ with $`|W|\ge cP`$. Choose $`K=W`$, with a spanning tree still to be selected. This connected choice fits the construction directly. The earlier small size for $K$ was just a sufficient way to find unused connected vertices. No local projection budget depended on $`|K|`$.

## An elementary estimate for a random spanning tree

In a uniform spanning tree of $W$, the probability of agreeing with any prescribed pattern on any $j$ distinct edges is at most

```math
 (1-\xi)^{j/2}                                                    \qquad (11)
```

for some constant $`\xi\gt0`$. We give the details. The determinant identity is the classical transfer-impedance formula. See [Burton and Pemantle, Theorem 4.2](https://arxiv.org/pdf/math/0404048#page=16). Here the finite irregular graph version follows directly by ordinary real linear algebra.

Orient the edges, delete one row from the signed incidence matrix to give $C$, and put $`Q=(CC^{\mathsf T})^{-1/2}C`$. The rows are orthonormal. In the determinant expansion of $`Q\mathrm{diag}(z)Q^{\mathsf T}`$ by minors, a spanning tree contributes the same positive weight times its edge monomial and other sets contribute zero. Indeed a cycle gives dependent columns and a tree has reduced incidence determinant of absolute value one by leaf elimination. At $`z=1`$ the sum is one. Thus this determinant is the tree generating polynomial normalized to probabilities.

Write $`\Pi=Q^{\mathsf T}Q`$. Replacing $`z_e`$ by $`1+t_e`$ on a set $S$ gives $`\det(I+\mathrm{diag}(t_S)\Pi_{SS})`$ by the rectangular determinant identity. Comparing the coefficient of the full product and evaluating at all $`t_e=-1`$ respectively give

```math
 \Pr[S\subseteq T]=\det\Pi_{SS},\qquad
 \Pr[S\cap T=\varnothing]=\det(I-\Pi_{SS}).
```

Both matrices are positive semidefinite. Each determinant is bounded by the product of its diagonal entries by the Gram volume bound.

To bound these entries, $`\Pi`$ projects orthogonally to the row span of $C$. Hence $`\Pi_{ee}`$ is the maximum, over nonconstant functions $f$ on $W$, of

```math
 \frac{(f(u)-f(v))^2}{\sum_{xy\in E(W)}(f(x)-f(y))^2}
 \qquad(e=uv).
```

Indeed the gradients are exactly that row space and one projects the unit vector of $e$. The indicator of $u$ gives at least $`1/3`$. Deleting $e$ preserves expansion at least $`\lambda/2`$, since every nontrivial boundary had at least two edges. On the deleted graph let $`g\ge0`$ be supported on at most half the vertices. Integrating the boundaries of the superlevel sets of $`g^2`$ and applying Cauchy gives

```math
 \frac{\lambda}{2}\sum_x g(x)^2\ \le
 \sum_{xy}|g(x)^2-g(y)^2|
 \ \le\ \sqrt{6\sum_x g(x)^2}\sqrt{\sum_{xy}(g(x)-g(y))^2}.
```

Use the two nonnegative parts of $f$ centered at a median. Their energies sum to at most the energy of $f$ on the deleted graph, by considering edges crossing the median. The latter energy is therefore at least $`\lambda^2/24`$ times the sum of squared deviations from the median, hence at least $`\lambda^2(f(u)-f(v))^2/48`$. Adding back the edge gives $`\Pi_{ee}\le (1+\lambda^2/48)^{-1}`$. Choose $`\xi`$ no larger than either $`1/3`$ or $`1-(1+\lambda^2/48)^{-1}`$. At least half of the $j$ specified bits ask for the same value. Apply the corresponding determinant bound just to those positions, proving (11). No independence of edge indicators is assumed.

## A single choice against all defaults

For a fixed $F$ with its separator, group the components outside the separator into two sides on $W$, each of size at least $`|W|/4`$. This is possible if $`\alpha\lt c/8`$, by accumulating until reaching $`|W|/4`$. At least $`\lambda|W|/4-3\alpha P`$ edges of $W$ go between the two sides. None is in $F$. Take $`\alpha`$ sufficiently small that this is at least $`aP`$ for some fixed $`a\gt0`$.

By (11), for one design the probability of matching its defaults on these edges up to $`\lfloor\beta P\rfloor`$ changes is at most

```math
 \left(\sum_{i\le\beta P}\binom{P}{i}\right)(1-\xi)^{aP/2}.
```

We used that there are fewer than $P$ edges and enumerated changed patterns on the **same** set of edges. For $`\beta\lt1/2`$ the sum is at most $`2^{H_2(\beta)P}`$ by comparing with the binomial probability at parameter $`\beta`$, with $`H_2`$ the binary entropy. Choose $`\beta,\gamma`$ so $`H_2(\beta)+\gamma\lt -(a/2)\log_2(1-\xi)`$. Union bound selects one tree $T$ for the whole catalogue.

Put its indicator on $K$, fixing all incident stars as in [the original activation construction](joint.md#placement-on-the-original-host). For **each internal edge** $e$ of $W$, use the slope vector supported on just $e$. At every vertex outside $K$ use contribution zero, and inside use the dot product with its singleton star. This solves the homogeneous equations for every data, series and parallel completion. Thus (10) forces the reference bit on $e$ to equal the indicator of $T$, including on every unused chord. No design can meet this condition. Even after adding arbitrary ports away from $K$ the argument persists. If additions also touch $K$, it suffices that every internal $W$ incidence remain fixed to the same bit on its enabled stars. Without such a condition the particular dual vectors may be lost. The [primal joint witnesses](joint.md#extra-permissions-and-scope) still survive arbitrary additions.

The same choice of $K$ and tree can precede exposure of both sets of hard comparison words in (5). The positive trial is now sound for all $V$ and fails on every base positive. Thus adding this trial to the previous positive tests does not remove any of the comparison words. Both the upward and downward obligations in [the separate readout](readout.md) continue to have their stated upper bound. The limitation concerns the **reference interface**. It leaves arbitrary decisions and graphs computed from the raw ports with more possible values open.
