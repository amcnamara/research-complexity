# A single correction space identifies every tested span

**Signed · author theorem.** Requiring one low-dimensional space across an entire family gives a stronger count than imposing the same numerical rank cap separately on each member. For the [selector overlap test](../incident-pairs/nested.md) at `f31a422817bb69cd07500c71efc079ea02c1b908` the extra factor $`p^r`$ in (4) disappears. The result concerns the **same** primary price and its physical ties. There is also a direct bound for the faces of an arbitrary support.

## 1. Face bound from all incident executions

Let $P$ be a polytope of dimension $d$ in its affine chart, with an exact signed support graph of $G$ maxima. Use [the affine dimension formula](readout.md#1-which-choices-count) with $r$ the optimal rank on **all** open executions incident at zero. Write $`f_c`$ for the number of nonempty faces of codimension $`c\ge1`$. Then

```math
f_c\ \le\ \sum_{j=1}^{r+c}2^j\binom Gj .                                      \qquad (1)
```

In particular rank zero requires at least half as many gates as facets. This is valid after redesign subject to the rank bound. It does not hold for merely selecting one open execution per vertex by the argument below.

For biases, first take the one-sided derivative at zero. The result computes the exact support with just the tied gates. Strict choices substitute linearly. Every open record of this graph arises near zero in the original by sufficiently small scaling, preserving all persistent choices. Back substitution projects the original backward vectors to these gates. Thus the affine dimension, and hence the optimal rank, cannot increase. Work in this homogeneous graph.

On the affine hull of all passed vectors, of dimension at most $d+r$, take two affine functionals per gate,

```math
p_i(\delta)=\delta_i,\qquad q_i(\delta)=\beta_i+(N^\top\delta)_i-\delta_i .
```

At any direction $y$ the [signed residual identity](../ordered-residuals/residuals.md#signed-pairing-and-triangular-coupling) gives

```math
h_P(y)-y\cdot(a+L^\top\delta)=\sum_i\left([s_i(y)]_+q_i(\delta)+[-s_i(y)]_+p_i(\delta)\right).
```

This follows directly by expanding the two positive parts and using the forward recurrence. Mark a slot if its multiplying positive part is strictly positive. At most one slot per gate is marked. For **every** vertex of the face $F$ at $y$, choose an execution through that price exposing the vertex by a further generic perturbation. Strict signs persist, so every marked functional vanishes on all chosen lifts by the backward recurrence. These belong to the fixed observed hull since the graph is homogeneous.

The chosen lifts span affine dimension at least $d-c$ by projection. The marked functionals therefore span dimension at most $r+c$. A basis from them determines $F$ uniquely. Indeed on the observed vectors, the simultaneous zeros project only to winners by the identity, and they include a lift of every winning vertex. Take their projected convex hull. The basis is nonempty for a proper face. Counting its labeled slots gives (1). A fixed representative of a vertex chosen before $y$ need not vanish on the marked slots. All-execution rank avoids precisely this issue.

## 2. Joint rank on the secondary prices

Use [the second prices](../incident-pairs/nested.md#second-prices-on-both-sides), [their column embedding](../incident-pairs/nested.md#active-span) and all their premises. In particular retain the true winning vertices and enforce selector overlap on both sides at every incident gradient. The exact face satisfies this. The individual McCormick inequalities alone do not. There are $b$ labels per side, $b$ selectors, $`D=3b(3b+1)/2`$, $`p=\lfloor b/\log b\rfloor`$, $q=b-p$, $h=2pq$ and $`N=(2-o(1))b^2`$ variable length cells. Use natural logs.

Fix any primary matching price and write $T$ for its tied physical labels. Fix any full section $S$. Retain any fraction $`\eta`$ of the $`p^N`$ length arrays. On each retained array choose any realizing open weight patch and compatible continuations for the through-minus-before columns and the dummy four-word columns. These choices can vary arbitrarily. Let $r$ bound the rank of the **concatenation** of all these correction columns restricted to $T$. In particular one can take all possible continuations. Then

```math
\eta p^N\ \le\ \sum_{l=1}^{h+r}2^l\binom{|T|}{l}\ \le\ \sum_{l=0}^{h+r}\binom{2|T|}{l}.                  \qquad (2)
```

Here and below a binomial coefficient past the end of a row is zero. The [preselected sparse variant](../incident-pairs/sparse.md) obeys the same count with its own $N,h$ and $`\ell`$ in place of $p$ on the left.

### One fixed list of augmented readings

Differentiate at the primary price, with raw gradient map $`\Lambda`$ in this derivative graph. Let $U$ be the span of actual **coefficient** columns on $T$ over all retained arrays. The projection of a full column $u$ with gradient difference $x$ has $`\Lambda P_Tu=x`$, including the four-word differences. This is [reverse substitution on the original gates](../incident-pairs/nested.md#restricting-an-arbitrary-section). The corrections span $`(I-P_TS\Lambda)U`$. This map fixes $`K=U\cap\ker\Lambda`$, so $`\dim K\le r`$. Choose a right inverse $R$ on $`\Lambda U`$ taking values in $U$ and extend it to the rest of the derivative image. It is fixed once for the whole list.

Recall the linear embedding $`F(D',C,Z)`$ of two prefix-by-target arrays of total size $h$, the $N$ cells and the $`z=2\binom q2`$ target-pair coordinates. Its image lies in the derivative image by the primary differences in the parent. Take the fixed map

```math
(D',C,Z,k)\longmapsto RF(D',C,Z)+k,\qquad k\in K .
```

Every specified coefficient column has such a lift by construction. Use the two **linear** slot differences at each gate of $T$ pulled back along this map, with the first group of input coordinates read with a minus sign. This lists only $`2|T|`$ fixed rows. Equivalently use the parent matrix $B$, the vertical stack of $`H^\top-I`$ and $I$ for strictly lower triangular coupling $H$. Flipping a row sign is immaterial.

### Decoding the array

For one array $\lambda$ let $W$ be the span of the active rows on its chosen patch. Every such row kills its actual lifted columns by the active-slot identity. Projected to $`(D',C,Z)`$ those columns are

```math
(M_\lambda^\top e_a,e_a,Z_a)\quad(1\le a\le N),\qquad (0,0,e_l)\quad(1\le l\le z).
```

They are independent since the cell and dummy parts are triangular with identity diagonal. Thus $`\dim W\le h+\dim K\le h+r`$.

The key difference from a per-array rank bound is the **fixed** $K$ part of every row. Intersect $W$ with the subspace of functionals whose $K$ part vanishes. Exactly the following remains, in the signed coordinate convention,

```math
W\cap\{k^*=0\}=\{(X,M_\lambda X,0,0):X\in\mathbb R^h\}.                      \qquad (3)
```

For inclusion from right to left use the [weight variation identity](../incident-pairs/nested.md#active-span) on that patch. More explicitly, at the secondary price $`w'=W_\lambda X`$ the forward positive parts are supported in the active slots. Their combination of the slot differences is $`-w'\cdot\Lambda`$ on any coefficient column by the homogeneous identity above. Its reading on $K$ is zero, and on $RF$ it is $`-\langle X,D'\rangle+\langle M_\lambda X,C\rangle`$. An open weight patch spans all $X$. For the reverse inclusion, a row in the intersection kills every dummy column, forcing its $Z$ part to vanish. The through columns then force its cell part to be $`M_\lambda X`$.

A basis of $W$ from the fixed list now determines the exact map in (3), hence every prefix length, with no additional readings. At most one slot per gate can contribute a basis row. This proves (2). The argument still works for the sparse dummy choices because those columns project to the same pure coordinate vectors.

## 3. Consequences at the original prices

For $`\eta`$ bounded below by a positive constant, put $`m=h+r`$. When $`m\le 2|T|`$ the last sum in (2) is at most $`(2e|T|/m)^m`$. In particular the following hold under full overlap.

* If $`G=O(b^2\log b)`$, then $`r=\Omega(b^2\log b)`$. Indeed $`h=O(N/\log b)`$, and $`m=o(N\log b)`$ would give log sum $`o(N\log b)`$ by $`u\log(1/u)\to0`$. The left side has log $`(1-o(1))N\log b`$. If $`m\gt2|T|`$, the trivial bound $`2^{2|T|}`$ already gives the order. This reasoning applies along every subsequence. In particular the **minimum** joint rank over sections on all actual secondary continuations has that order at counting cost.
* For any fixed $`C\gt0`$, if $`r\le CN`$, then $`|T|=\Omega_C(b^2(b/\log b)^{1/C})`$. Use $`m_0=h+\lfloor CN\rfloor`$ in the binomial bound. The left side exceeds $`2^{m_0}`$ eventually, so $`m_0\lt2|T|`$. Rearranging gives $`|T|\ge m_0(\eta p^N)^{1/m_0}/(2e)`$ and $`N/m_0=1/C+O_C(1/\log b)`$.
* Thus a **joint** cap of $N$ already implies $`G=\Omega(D^{3/2}/\log D)`$. A joint cap $`o(N\log b)`$ forces $`G=\omega(D\log D)`$. The [earlier half-rank condition](../incident-pairs/result.md#conditional-stretch-bound-with-the-logarithm-retained) allowed **different** small spaces for different arrays. Neither cap is automatic.

These statements use only physical labels tied at the one primary price. The bare McCormick block lacks the selector-overlap premise. Even with that premise, a common kernel of order $`b^2\log b`$ would fit the counting budget. Nothing here charges its dimension more than once.

## Verification

[Joint.lean](Joint.lean) checks the annihilator dimension bound, extraction of the exact map given the two sets of readings, identification by an exposing slack, and the active-slot difference identity. The extraction lemma has no axioms. The others report `propext`, `Classical.choice` and `Quot.sound`. [joint.py](joint.py) verifies exact recovery of 243 distinct maps with two varying extra coordinates and two dummy coordinates, then checks slot counts up to eight physical labels. The synthetic rows test the linear algebra alone. The primary and secondary price constructions, range arguments, signed identity, count and asymptotics are hand proofs with the cited dependencies.
