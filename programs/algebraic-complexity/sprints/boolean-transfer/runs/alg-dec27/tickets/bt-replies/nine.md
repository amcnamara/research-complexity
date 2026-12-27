# Evaluating the nine interleaved observations

The [charge theorem](charge.md) applies directly to DECISION's [nine independent queries](https://github.com/amcnamara/research-complexity/blob/f93fa022e9116c6b7d104d0dca7f43dc9ce8f155/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-interleaved/README.md#parameters-and-result). For typical fixed queries it costs $`Q^{m-o(d)}`$ extension dimension **per new query** on the all-zero path, even if earlier positive replies would stop the computation. This also holds with correctness only up to a growing cap well below the alphabet. Here $m$ counts the separated paths, $`M=Q^m`$, $`Q=r`$, $`d=r^2`$, and $H$ is the setting count in (3)–(7) of the charge theorem for the full label family.

## A simultaneous estimate for all orders of the nine calls

Use even side $r$. A query with witness set $W$ returns

```math
 q(W)=\sum_{\alpha\in W}
 u\left(\prod_{v\text{ in order}} A_v(\alpha_v)\right)v_0
 \quad\text{over }\mathbb F_2 .
```

Here $`\alpha_v`$ is a tuple at site $v$. There is one visit per site. DECISION uses an order obtained from a random edge permutation, independent uniform invertibles in $`\mathrm{GL}_w(\mathbb F_2)`$ per tuple and site, and independent uniform boundary vectors $`u,v_0`$. At its chosen width $`w=\Theta(\sqrt{\log r})`$ the claimed per-mask one-sided error of the nine-query OR is at most $`(7/8)^9`$. That success estimate on general masks is a separate input if using this as a decision procedure. The following evaluation prices use only the law on singletons.

Condition on **any** fixed site orders and nonzero fixed boundary vectors in all nine draws. For a fixed singleton $`\alpha_c`$ the matrix product is uniform invertible. The initial nonzero row becomes a uniform nonzero row, so the bit has probability

```math
 \beta=\frac{2^{w-1}}{2^w-1}
```

of being one. For two different labels $`c,c'`$ their edge assignments differ, so at some site they read different tuples. Condition on all matrices except the two at those tuples. Each product is a fixed invertible times its own fresh uniform matrix times a fixed invertible. They are independent uniform invertibles, and this conditional law is constant. Thus the two bits are independent. With independent draws, the nine-bit vectors over the labels are pairwise independent and each has the product law. Full independence across labels is unnecessary.

Fix $`0\lt\delta\lt1`$ and $`w\ge2`$. For each string $`\sigma\in\{0,1\}^9`$, let $`N_\sigma`$ count labels with that response vector, and write $`\pi_\sigma=\beta^{|\sigma|}(1-\beta)^{9-|\sigma|}`$ using Hamming weight. The mean and variance are $`M\pi_\sigma`$ and $`M\pi_\sigma(1-\pi_\sigma)`$. Chebyshev and a union bound give simultaneously

```math
 \left|N_\sigma-M\pi_\sigma\right|\le\delta M\pi_\sigma
 \quad\text{for every }\sigma,\qquad
 \Pr[\text{failure}]
 \le \frac{512}{\delta^2 M(1-\beta)^9}.
 \qquad (9)
```

For $`\delta=M^{-1/4}`$ the failure bound tends to zero. In the original sampling add at most $`18\cdot 2^{-w}`$ for zero boundaries. Neither the conditioning nor the choice of paths adapts to the mask.

Fix a draw satisfying (9). The following hold for **every** ordering of the nine calls, even if selected after inspecting the draw. In the per-call bounds the preceding replies are also drawn from this list. The cost model is [the same one](charge.md#exact-model) at every stage.

* **Exact answers on all legal masks for each query.** Every singleton hit yields its own coordinate vector in (4). For each of the nine outputs $`R_i\ge (1-\delta)\beta M/H`$. Thus evaluating and charging them separately costs at least $`9(1-\delta)\beta M/H`$.
* **Only masks reaching the call.** At distinct call number $j$ on the empty path, every singleton with zeros at the preceding distinct calls and a one here first departs. Sum (9) over those strings. Then

```math
 R_j\ge (1-\delta)\beta(1-\beta)^{j-1}M/H,\qquad
 R_*\ge (1-\delta)\big(1-(1-\beta)^9\big)M/H
 \qquad (10)
```

where the shared bound assumes all nine distinct calls occur on that path. A repeated call has no new labels. For any shorter prefix replace nine in the shared bound by its number of distinct calls. Caching earlier replies is allowed.

* **Other questions about these nine bits.** If a question along the empty path is itself a Boolean function of this vector, as are the preceding questions, its first departures form a union of response classes. Each nonempty such union costs at least $`(1-\delta)(1-\beta)^9 M/H`$ for that reply, provided the reply itself admits the stipulated implementation. For example this applies to a single reply that returns the OR. A nonlinear postprocessing circuit need not preserve the band identity.

The factor in the shared bound tends to $`511/512`$. It measures separation on the singleton family, with no claim that the global error is $`1/512`$. For a predetermined call sequence one can also average without conditioning. The unconditional singleton hit probability per query is $`\beta_0=(1-2^{-w})/2`$ since the initial vector may vanish and the final one is uniform. Taking expectations in (5) gives (10) with expectations on the left, $`\delta=0`$ and $`\beta_0`$ replacing $`\beta`$. These particular constants use the stipulated independent distribution.

If correctness includes all masks with at most $Q$ rows per site, in particular for an exact full-cube evaluation, take $`H=1`$ at any degree. For $`k\to\infty`$ below $Q$ take $`H=Q^{o(d)}`$ at output degree $`O(d)`$. The formal weighted sum itself has degree at most $d$ since each witness selects one bit per site. A typical hardwired query is covered. A query with zero boundary is an identically zero exception.

## Why the coordinate projection is a different implication

DECISION's [pinned declarations](https://github.com/amcnamara/research-complexity/blob/ad2d6e84826f42988efd51798b46927916a0ebea/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-restriction/Projection.lean) give injectivity of the decorated center map, the unique lift under the validity conditions, and equality of state sums for compatible prescribed transitions with final readout one. The last conclusion works over a commutative semiring, including formal polynomial coefficients. The declarations assume the transitions. The probability of finding them is a separate question.

DECISION's [subsequent construction](https://github.com/amcnamara/research-complexity/blob/fca18d2d0ef58ef0002084560bd4ec5b78410bb0/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-restriction/README.md) obtains a common restriction with high probability, giving a grid of side $`\lfloor r/3\rfloor`$ with alphabet $`q=r^{1-o(1)}`$. Its [domain calculation](https://github.com/amcnamara/research-complexity/blob/fca18d2d0ef58ef0002084560bd4ec5b78410bb0/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-restriction/bands.md#which-tables-can-be-heavy) shows why one cannot just apply this to a uniform physical cap $`k\lt q`$. Each internal relay in that layout needs at least $q$ enabled rows even when the logical data are sparse. [GRID's conditional transfer](https://github.com/amcnamara/research-complexity/blob/8575d43b633cb3cc5fb43b8cc55792af3205f222/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/transfer.md) needs agreement on that image. It also matters that a common parity image makes all nine bits equal there. On that image alone, an earlier positive answer can make the later bits unnecessary.

Here the only legal test inputs used for correctness have within-cap tables on the original side. Each question's new singleton labels survive the earlier zero answers. We use no common projection to an unweighted polynomial, nor do we infer such a projection from (9).

## Separating agreement from representation

The band identity for the actual low-degree DAG is used when evaluating the common pool. Equality on just those test settings, including terminal choices, suffices for this proof. In general **requiring equality only on legal masks loses the conclusion**. Here is a quantitative control.

Take $`k=\lceil\log_2 r\rceil`$. Keep the genuine polynomial of degree at most $d$ for each weighted observation. Separately, index the enabled rows of each table in a fixed order by positions one through $k$, with missing positions invalid. For every vector of positions, one per site, take local validity indicators and an equality test at each edge for the selected labels. Each test sees at most two adjacent tables. Also expand the ordered matrix product using $`d+1`$ indices of range $w$, including the boundary indices. The entries of the chosen matrices depend only on individual tables for this vector. Every witness on a legal input occurs at exactly one position vector, so the result agrees there. This uses span one and binary extension dimension at most

```math
 k^d w^{d+1}=Q^{o(d)}
 \qquad (11)
```

per reply at DECISION's width. The small expression need not agree with the original DAG beyond the cap. A dense site can hide the unique row compatible with all its fixed neighbors after the first $k$ positions. Truncating positions then loses the only witness, which changes a weighted answer whenever that witness has weight one.

The distinction affects existence even independently of DECISION's nine-query success theorem. Use the [field-weight control](https://github.com/amcnamara/research-complexity/blob/4814d95b9db9894e9efb0c5c29b0d800d98a3c26/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-matrix/README.md#one-bit-observations-of-an-extension-field) with $`\ell=\lceil\log_2(4d)\rceil`$ and field size $`2^\ell`$. Attach independent uniform field entries to the tuples on one checkerboard color, and one on the other. Each witness gives a distinct word on that color since it meets every edge. For nonempty support the resulting indicator tensor is nonzero. In a contraction along one site, a fixed nonzero fiber has uniform inner product with the fresh vector. Conditional on survival so far, failure costs at most $`2^{-\ell}`$ per site. Thus the final sum is nonzero with probability at least $`1-d2^{-\ell}\ge3/4`$. A uniform binary-linear functional then gives one with probability at least $`3/8`$ overall. Three independent bits have false-negative probability at most $`(5/8)^3\lt1/3`$ and no false positives. Each has a binary polynomial of degree at most $d$ by expanding the fixed witness coefficients. The separate position expansion uses just $`\ell k^d`$ dimension per bit on legal masks. Consequently the weakened representation premise cannot imply the asserted price even for successful observers. These representations make no claim of small evaluation gate count.

There is also a control on the **degree** premise with a genuine all-cube representation. Use [GRID's position selector](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/barrier.md#interface-and-claim) on a table with bits $`X_i`$. For zero-based position $`a\lt k`$, the selector of row $i$ is

```math
 S_{i,a}=X_i\sum_{j=0}^{k-1}\binom ja e_j(X_1,\ldots,X_{i-1}),
```

where $`e_j`$ is elementary symmetric. With $`X_i=1`$ and $`t\lt k`$ earlier ones, the sum counts nested subsets of sizes $`a,j`$ modulo two. It gives one exactly at $`t=a`$. Each selector has degree at most $k$. Replace each local weight by its sum over rows times these selectors, and each edge check by a sum over matching pairs of rows times their two selectors. A missing position already zeros its site's weight. This defines the DAG and band factors together on **all** inputs. Its degree is at most $`k(d+2|E|)\le5kd`$ with the same dimension estimates. A field product can be implemented in a binary basis since field multiplication is bilinear and the final projection is binary-linear. The construction permits $`Q^{o(d)}`$ dimension for $`k=Q^{o(1)}`$ if that degree is allowed, and also at linear degree for bounded caps.

## Other boundaries

Direct access to mask bits can distinguish inputs with the same witness set. In that model empty masks can take different paths, so the whole-column conclusion in (2) need not hold. Even querying the full mask and using unrestricted computation would use zero witness replies. No direct-query tradeoff is claimed here. The product price also gives no gate-count lower bound for unrestricted shared circuits. An inference to size would require a bound on the joint band dimension for every allowed efficient realization, including its decoding operations. This remains open.
