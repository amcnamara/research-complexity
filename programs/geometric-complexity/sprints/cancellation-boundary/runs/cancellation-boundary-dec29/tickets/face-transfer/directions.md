# Exposed cut faces that avoid a list of directions

The [paired-row face](paths.md) lets us test a summand on many different faces of **one pair**. Here is a quantitative obstruction even with arbitrary variation of every pair coordinate. It applies when the summand has few edge directions, or when its support has a shallow signed computation. The other side may use **any** linear lift.

## Result

Let $P$ be the mixed hull of [the transfer](paths.md) for a clique on $n$ inputs, or $`C_n`$ itself. Fix any polytopes with $P+Q=R$. Count inequalities, with equations free. Start at $`N=n+1`$.

1. Choose a prime $t$ and an integer $`k\ge1`$ with $`t(k+1)\le N`$. If $Q$ has fewer than $`t^k`$ distinct unoriented edge directions, then
```math
\mathrm{xc}(R)\ \ge\ (3/2)^{t-1}.
```
   In particular polynomially many directions force exponential ordinary size in $n$. This covers every sum of polynomially many arbitrary segments, including projections and shared additions of that kind.
2. Suppose $`h_Q`$ is computed on **all real inputs** by an acyclic network of arbitrary real affine combinations and finite maxima. Use unrestricted reuse and signed coefficients. Let $d$ count the maximum number of maximum gates on an input-to-output path. Let $`B=\sum_g\binom{f_g}2`$ over physical maximum gates with $`f_g`$ input slots. Start with $`t_0=N`$. For each $`1\le i\le d`$ choose a prime $`t_i`$ and positive integer $`k_i`$ with
```math
t_i(k_i+1)\le t_{i-1},\qquad B\lt t_i^{k_i}.
```
   Then $`\mathrm{xc}(R)\ge(3/2)^{t_d-1}`$. It suffices to bound the support of the **restricted, projected** negative summand at the start. The original $Q$ hypothesis implies this with the same budgets.
3. If the network computes $`h_P`$ itself, no such sequence ending at $`t_d\ge2`$ exists. Thus for fixed positive $d$ the comparison budget is at least $`2^{\Omega_d(n^{1/d})}`$. For a polynomial budget the depth is $`\Omega(\log n)`$. The same depth requirement applies to $`h_Q`$ alone if $R$ has polynomial ordinary size. The input coordinate count of the mixed instance is polynomial in $n$. These claims count the inputs of a large maximum explicitly. They do not give a Boolean circuit lower bound.

These are nonuniform representation bounds for exact functions. They impose no uniform generation, integral weight, genericity or fan assumption on the network. The number of bits needed to find a restriction is separate from the inequality bounds.

## A family of disjoint direction spaces

First take the common faces and linear selector in [the transfer](paths.md#output-and-restriction-of-a-common-pair). Pass to the cut polytope $`U_N`$ of the complete graph on $N$ labels. Add reference label zero. Its incident cut coordinates are the singles $`x_i`$ and the others are $`x_i+x_j-2x_{ij}`$. This is linear with linear inverse on the ambient coordinates. It maps the binary generators onto the cuts since one can complement both sides of a cut. Thus $`U_N`$ is linearly isomorphic to $`C_{N-1}`$. Its affine hull is full by the weight-zero, one and two input test for correlation. At any stage deleting labels by coordinate projection gives the full cut polytope on the rest. Perform each operation on both summands and the sum. Linear projections preserve Minkowski addition and cannot increase ordinary lift size.

For one step delete down to $`t(k+1)`$ labels and name them $`(\ell,x)`$ for $`0\le\ell\le k`$ and $`x\in\mathbb Z/t`$. For every tuple of shifts $a$ with $`a_0=0`$ group labels by $`x+a_\ell`$. The face of cuts constant on each group is exposed by penalizing all internal crossings. It is a copy of $`U_t`$ by keeping the reference level. Its direction space $`D_a`$ consists of matrices with zero internal entries and one arbitrary value repeated on each cross-group pair. Use symmetric matrices with zero diagonal throughout. Full dimension downstairs gives equality of the direction spaces, though containment suffices for avoidance.

If $a,b$ differ at level $i$, a matrix in both spaces has equal rows on each block of both partitions. For any fixed column its level-zero row function $f$ satisfies

```math
f(z+a_i-b_i)=M_{(i,z-b_i),\cdot}=f(z)
```

where the middle entry uses that same column. A nonzero step generates the prime cyclic group. Thus all reference rows agree, and all rows agree with a reference row. The diagonal is zero, forcing the whole matrix to vanish. In particular

```math
D_a\cap D_b=\{0\}\quad(a\ne b).
```

Each nonzero vector can exclude at most one shift. Given a list of fewer than $`t^k`$ vectors, choose a shift with none in $`D_a`$. Within $`D_a^\perp`$ the exposing directions for this precise face contain a nonempty relatively open set. The internal penalty works strictly on all other cuts, and small perturbations in the orthogonal complement retain every equality and strict inequality. For each listed vector orthogonality cuts out a proper hyperplane there. Choose an exposing $u$ outside their finite union. This is a choice **after seeing the representation**, which is allowed in a lower bound on one representation required to work for every direction.

For rational data one can use small integer perturbations. In the orthogonal complement take the internal unit vectors and, in each cross block pair, differences to one reference coordinate. Let their number be $b$ and the list size $l$. In this basis a combination with coefficients $`1,z,\ldots,z^{b-1}`$ can be chosen transverse to every listed vector among integers $`0\le z\le l(b-1)`$, by counting roots. Add a multiple of the negative internal penalty with coefficient greater than the perturbation's absolute coefficient sum. Among $`l+1`$ consecutive such multipliers there is one retaining transversality. Take the internal penalty to mean the sum of internal crossings, with negative sign in the maximizing score. The normal needs $`O(b\log(2+bl))`$ bits per entry. Existence does not grant a cheap enumeration of unknown edges or a way to extract a network from an LP.

## Applying the same direction on both sides

**Edge directions.** Taking a face and then projecting cannot create more edge directions than one started with. The inverse image within a polytope of an exposed image edge is a face. Its edge graph is connected, and some edge must have nonconstant image because its vertices project onto both endpoints. Thus each projected edge direction comes from a noncollapsed edge. This argument applies through all previous face restrictions.

Take as list all remaining edge directions of the projected summand. Its maximizing face at $u$ is a point. Otherwise that face has an edge orthogonal to $u$. Hence the maximizing face of the sum is the selected cut face translated by a point. Its projection contains exactly a translate of $`U_t`$. Now apply [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). This proves assertion 1. A sum with additional segment directions costs at most one list entry per segment, since any edge of a Minkowski sum is a sum of parallel edges and points.

**Signed networks.** For a support function the one-sided directional derivative at $u$ in direction $v$ is

```math
\partial_u h_K(v)=\lim_{\lambda\downarrow0}
\frac{h_K(u+\lambda v)-h_K(u)}{\lambda}=h_{F_K(u)}(v).
```

For fixed $v$, among finitely many vertex forms only those maximizing at $u$ can win for all sufficiently small positive $`\lambda`$. There is no assumption of one step size for all $v$. A linear projection simply precomposes support with the transpose. This handles the initial mixed face restriction too.

Differentiate the entire network in topological order. Affine gates keep their linear combinations, dropping biases. At a maximum retain the maximum of the incoming derivatives **over all slots tied at the base point**. This follows by the same finite gap argument, inductively using exact one-sided local affine behavior on the ray. A gate with many consumers supplies the same derivative to all. The resulting computation has no larger maximum depth or comparison budget. At the origin this also removes all biases, since $`\partial_0 h_K=h_K`$.

Consider the first maximum gates with no maximum ancestor in the current homogeneous computation. Their inputs are linear forms, possibly with identical slopes. List every nonzero difference of two such slopes at the same gate. After the label deletion this list is formed in the **current** coordinates, ignoring any differences that became zero. Its length is at most $B$. Choose $u$ as above. At each first gate distinct slopes have distinct values. Tied slots with identical slopes have identical derivatives so the gate reduces to one linear form. All deeper tied maxima retain their full tied sets. Every path involving a maximum has lost at least its first maximum. No formula expansion or duplication of shared subcircuits is required. The linear forms may be kept as the same affine subgraph with zero biases and a choice of input wire at each eliminated gate.

For assertion 2 differentiate the support of the negative summand at this $u$. Restrict the positive lift to its own exposed face at exactly $u$. The equation $`F_{U+Q}(u)=F_U(u)+F_Q(u)`$ holds for each pair. Project all faces to level zero. This leaves the smaller complete cut polytope plus the new negative summand with a computation of depth down by at least one, and a positive lift no larger in inequality count. Repeat, rechoosing directions after every restriction. When the negative computation is linear its polytope is a singleton, giving assertion 2. If $d=0$ this applies immediately. Applied to the target alone, the same procedure would leave the support of $`U_{t_d}`$ linear. That is impossible for $`t_d\ge2`$, proving the finite obstruction in assertion 3.

## Reading the bounds

Use Bertrand's postulate at each step. With fixed $k$ and current size $M$ large enough, there is a prime between $`\lfloor M/(2(k+1))\rfloor`$ (exclusive) and twice that integer, hence greater than $`M/(2(k+1))`$. The selected group count times $`k+1`$ fits.

* If $`B\le N^c`$, choose fixed $`k\gt2c+2`$. Through $`\lfloor\log N/(2\log(2(k+1)))\rfloor`$ steps the remaining size is at least $`\sqrt N`$, so every comparison inequality holds. This gives the logarithmic lower bound if the positive lift is polynomial. For fixed depth and polynomial budget a constant fraction of the labels remain, giving exponential ordinary cost. One step gives the same exponential cost under the polynomial edge-direction hypothesis.
* For fixed positive $d$ take $`k=\lfloor N^{1/d}/8\rfloor`$ in every step for sufficiently large $N$. Then $`N/(2(k+1))^d\ge 2^d`$ and the prime choices are possible throughout. If $`B\lt2^k`$ the target-only collapse is impossible. This gives the stated fixed-depth bound. For a ReLU each gate contributes one comparison, and for explicit maxout inputs $B$ is at most the square of the total slot count.

## Controls and limits

* **Matching.** Two ports have polynomial positive-slack rectangle covers by [the counting argument](count.md). So does perfect matching itself. Neither can supply these complete cut faces of polynomially related size. Exponential ordinary extension complexity alone would not justify the iteration. The polynomial signed matching control in [Kolman, Koreček and Tiwary, Corollary 1.3](https://arxiv.org/pdf/2612.21167v1#page=4) is consistent with this argument. No use of that preprint is needed.
* **Shared additions.** The sum of two supports adds no maximum depth and adds at most their two comparison budgets. Thus arbitrary polynomially many added segments and even common polynomial-budget bounded-depth signed supports stay within the test. A different deep presentation of a shallow function does not defeat a bound premised on existence of a shallow presentation. There is no bound here on the depth required by an arbitrary cheap LP.
* **Many edges can be cheap.** In dimension $D$, take for each coordinate $j$ the pyramid with apex zero and base $`z_j=1`$, $`0\le z_i\le1`$ elsewhere. It has the description $`0\le z_j\le1`$ and $`0\le z_i\le z_j`$ for $`i\ne j`$. Every binary vector with entry one at $j$ is a base vertex joined to the apex by an edge. Their Minkowski sum has a lift with $`O(D^2)`$ inequalities and carries every nonzero binary vector as an edge direction. Indeed an exposing normal for an edge of one factor can be chosen generically in its perpendicular hyperplane so all other tied edges are parallel. This includes a direction in every displayed cut space. The first list test alone now fails. Each pyramid support is $`\max(0,w_j+\sum_{i\ne j}\max(0,w_i))`$, so two rounds suffice. A large edge count alone cannot price an arbitrary lift.
* **Scope.** A generic normal is used to break specific ties outside a known subspace. The proof gives no control over which sharper normal fan an arbitrary lift might have. No conclusion about the existence of unrestricted polynomial pairs, average-case approximation, or networks evaluated only on a finite input box follows. Extending the depth step to every low-inequality summand is the missing implication.

## Evidence and attribution

[Safran, COLT 2026, Theorem 1.1 and proof](https://arxiv.org/pdf/2601.01417#page=5) already uses a restriction that makes the first layer linear while retaining a smaller numerical maximum. [Hertrich and Loho, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) relate network complexity to virtual extension complexity. [Aboulker et al., Observation 5](https://arxiv.org/pdf/1806.00541v2#page=3) use graph contraction for face projections. Here the proposed additional ingredient is the large family of complete cut faces with pairwise disjoint direction spaces, applied also to just one side of a cancellation while the other has an unrestricted lift. Priority is open.

[Shifts.lean](Shifts.lean) checks disjointness and avoidance for a finite list of nonzero matrices under the prime assumption. Run the [Lean command](count.md#formal-boundary) with `Shifts.lean`. `#print axioms` reports `propext`, `Classical.choice` and `Quot.sound` for `separated` and `avoid`. Normal cones, derivatives, and the induction over polytopes are human proofs.

Run `python3 -B shifts.py` here. It checks partition joins, a list excluding eight of nine shifts, an extra direction exhausting that list, and a transverse normal on all 512 assignments. It checks 20736 signed derivative evaluations with sharing and 129 tied bases. The prime condition matters for these particular shifts. Modulo four, shifts zero and two on one additional level preserve the same nonzero cut by parity.
