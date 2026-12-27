# What the threshold bound changes

[Gate proof and checks](gates.md) · [Simultaneous decoding for SHIFT](decoder.md)

## The Boolean implication

For the full cut of a nonconstant Boolean function on $N$ bits use **ordinary** Hamming distance $H$, with yes rows and no columns. Write $R$ for the minimum nonnegative rank of $`H-\epsilon J`$ over $`0\lt\epsilon\le1`$. This is the transpose of the convention in [Hrubeš, 2020](https://doi.org/10.1007/s00037-020-00196-6).

* [Theorem 2.3, pp. 6–7](https://users.math.cas.cz/%7Ehrubes/PDFs/Epsilon.pdf#page=6) gives $`R=O(C(f)+N)`$ for ordinary Boolean circuit size and an existential exponential lower bound. Theorem 2.5 on p. 8 gives $`R-2N-1\le\mathrm{sep}(f)\le R`$. The size of the separating system counts inequalities, with arbitrary real auxiliary variables and free equations. [Proposition 3.1 and Lemmas 3.3–3.4](https://users.math.cas.cz/%7Ehrubes/PDFs/Epsilon.pdf#page=11) use the Boolean circuit to separator result credited to Valiant and Yannakakis, compactness after intersecting the cube, and nonnegative factorization. The monotone distance in Theorem 3.16 is different.
* [Hrubeš and Talebanfard, v1, p. 3, Remark 2](https://arxiv.org/pdf/2105.11996v1#page=3) explain the additive linear price for requiring a bounded polytope. Neither comparison permits imposing an exact hull or choosing a single large shift in a lower bound on $R$.
* For an arbitrary shared circuit of $G$ real threshold gates, [equation (1)](gates.md) gives $`R\le4(N+G)-2`$, with dyads for every shift through an explicit endpoint. The same predicate and full cut are used after optimizing the circuit. A superlinear lower bound for $R$ would force superlinear threshold gate count even at unrestricted depth, with an additive input cost. The missing step in the shift obligation is still such a lower bound for an explicit target. A small $R$ supplies no converse circuit construction here.

## One threshold

A single nonconstant linear threshold on the original cube is exactly strict separation of the two finite classes by an affine score. This is equivalent to disjoint convex hulls by hyperplane separation, and a tie can be removed by placing the cut in the open score gap. The accepting halfspace costs one inequality, so Theorem 2.5 already gives $`R\le2N+2`$. The converse from one inequality needs care. With free equations, zero inequalities describe the cube trace of an affine subspace. With one inequality the trace may also intersect that subspace with one halfspace. To see this, project the equations first and take an affine section of the solution space. If an auxiliary kernel direction changes the inequality, it can always be satisfied. Otherwise it descends to the affine section. For example $`x_1=x_2`$ needs no inequalities as a separator, although the two class hulls meet at their common midpoint on the two-bit cube. When the accepting inputs affinely span the entire space, one inequality for a nonconstant function does characterize a threshold.

For an explicit shift let the score be $`w\cdot x`$, let $a$ and $b$ be the actual zero maximum and one minimum and set $`U=\max_i |w_i|`$. A changing edge gives $`0\lt b-a\le U`$. Write

```math
 h(x,y)-\epsilon
 =\sum_i\big((1-w_i/U)x_i(1-y_i)+(1+w_i/U)(1-x_i)y_i\big)
 +\frac{w\cdot x-a-U\epsilon}{U}+\frac{a-w\cdot y}{U}.
```

All factors are nonnegative up to $`\epsilon=(b-a)/U`$. At least one oriented coefficient vanishes, so width $`2N+1`$ suffices with affine factors. Equal unit weights give the whole positive range. No fixed lower bound on the normalized gap of a supplied real description is required.

The $N$ term cannot generally be removed. For $`N\ge3`$, accept words of weight at least two. The accepting set contains all ones and its one-bit neighbors, the rejecting set zero and its neighbors. Each set affinely spans. Writing $`s_i(x)=(-1)^{x_i}`$, the matrix is

```math
 (N/2-\epsilon)J-\tfrac12\sum_i s_i(x)s_i(y).
```

Its ordinary rank is $`N+1`$ for every admissible shift, by full column rank of the augmented sign features on each side and the nonsingular diagonal between them.

A black-box substitution of a linear-size bounded fan-in Boolean circuit into Theorem 2.3 cannot explain even this general one-gate estimate. On $`2m`$ bits take the single test $`\sum_i a_i u_i\ge\sum_{j=0}^{m-1}2^j v_j`$ with $`0\le a_i\lt2^m`$ integral. Setting $u$ to a coordinate vector recovers each $`a_i`$ from the answers as $v$ varies. These $`2^{m^2}`$ functions outnumber circuits of size $`o(m^2/\log m)`$ over a fixed binary basis, since a size $s$ description takes $`O((s+1)\log(m+s))`$ bits. Each test uses at most $`2m`$ input wires.

## A direct separating system

The same cancellation gives an explicit LP certificate in the sense of Theorem 2.5. Retain [the gate notation](gates.md#budgets-along-the-circuit) with a gate output $o$. Let $`z=(x,p)`$ consist of the original variables and real gate coordinates. Extend $F$ linearly using the same weights and put $`c'=c+r`$. Use the box $`0\le z\le1`$, fix $`p_o=1`$ and add

```math
 v_i\ge0,\qquad v_i\ge F_i(z)-c'_i,\qquad
 \sum_i v_i\le T\sum_{\mathrm{input}\ i} x_i-c'\cdot z. \qquad (6)
```

There are at most $`4(N+G)+1`$ inequalities and one free equation. On a true trace each one bit has nonnegative adjusted score and each zero bit has nonpositive score. The output score on a rejecting trace is at most $-1$. Since $`z\cdot F(z)=T\sum_i x_i^2`$ with the sum over inputs, the positive parts give feasibility on every accepting trace.

For a rejecting input $y$ with true trace $u$, (6) gives

```math
 (z-u)\cdot(F(z)-c')\ge -T\sum_i x_i(1-x_i),
 \qquad (z-u)\cdot(F(u)-c')\le -1.
```

For the first inequality use $`u\cdot(F(z)-c')\le\sum_i v_i`$. For the second, every summand is nonpositive and the output pays one. Subtract and use (3), valid for real differences by bilinearity. Hence

```math
 1\le T\sum_i \big((x_i-y_i)^2+x_i(1-x_i)\big)=T h(x,y)
```

where the sums are over inputs and $h$ is the affine extension in $x$ for fixed Boolean $y$. In particular the projection cannot contain $y$. This is a simultaneous lift with one choice of gate and slack variables for every constraint at a given $x$.

The system can also force the whole trace above each Boolean input. Drop the output equation, pay one unit at **every gate** in (2), and use $`c'_i=c_i+r_i/2`$. The true trace is feasible as before. At any different extension of the same input the second scalar product is strictly negative because every gate now has strict margin. The first is nonnegative and their difference is zero. This contradiction forces the true gate coordinates. Both the inequality count and the variable count remain linear. For a circuit symmetry preserving coefficients and biases, take full local endpoints. The reverse budgets, the centers and the LP are equivariant under that symmetry. This observation needs no claim about a canonical way of choosing new weights from truth tables.

## What is already available

**Circuit to LP.** [Atserias, Dawar and Ochremiak, v1, §§2.3–3, Lemmas 1–4](https://arxiv.org/pdf/1901.07825v1#page=9), also checked against the [authors' copy](https://www.cs.upc.edu/%7Eatserias/papers/symmetric-lps/symmetric-lps.pdf#page=9), give symmetric LP lifts of polynomial size for symmetric circuits with unweighted cardinality thresholds. Their simultaneous gate extensions enforce the gate bits. They state a linear clause for the basis without thresholds. Their p. 7 LP description size multiplies the number of constraints by the augmented variable count and maximum bit cost. Equation (6) counts inequalities as in Hrubeš. Even with the new integer realization, writing its dense array can cost $`O((N+G)^2(d+1)(M+1)\log(M+2))`$ bits at maximum arity $M$. For the given unweighted gates one can retain the original integer coefficients and symmetry. No linear description-length claim follows.

**Circuit to circuit.** [Goldmann and Karpinski, SIAM J. Comput. 27 (1998), 230–246](https://doi.org/10.1137/S0097539794274519), [author copy, Theorem 10 and Corollary 12](https://theory.cs.uni-bonn.de/marek/publications/STCbMC.pdf#page=10), give depth two for one gate and depth $`d+1`$ for polynomial-size depth $d$ threshold circuits, even when $d$ grows. The output has polynomial size and polynomially bounded integer weights, with majority obtained using repeated wires. Their size on p. 3 counts wires. Explicit conversion in the corollary assumes integer weights bounded in magnitude by $`2^{\mathrm{poly}(N)}`$. Their Theorem 1 credits Muroga with the classical existence bound. [Håstad, author manuscript dated December 8, 2025, introduction and Theorem 3.14](https://people.kth.se/%7Ejohanh/effltf26.pdf) distinguishes existence with $`O(m\log m)`$ bits from efficient conversion of a given finite weight description. The plain determinant argument in [gates.md](gates.md#shift-depth-and-precision) suffices here.

A circuit simulation followed by ordinary Boolean arithmetic and Theorem 2.3 gives a polynomial upper bound in the polynomial regime. The simulation alone specifies no Hamming shift or linear gate-to-width cost. The direct proof retains the original depth in the shift accounting, creates no new circuit layer, and makes no claim of simulating general thresholds by majority gates at the same depth.

**Local overlap.** An earlier [shared address parity comparison](https://github.com/amcnamara/research-complexity/blob/ca060b22de154f34d81a46a9115e286b55bc6f77/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-rank-shared/shared.md#pulling-back-the-subtraction) at `ca060b22de154f34d81a46a9115e286b55bc6f77` already splits a vote threshold by both decisions, subtracts a margin on disagreements and pays $`6m+4`$ for $m$ votes. This overlaps the supervisor's starting idea. The signed generalization at a single gate is immediate. Complement negative parents, use their absolute weights on disagreements, and split on the same four rectangles. On differing outputs subtract the score gap and use two score slacks plus twice the weighted wrong-way bit disagreements. That approach pays per wire when summed over a circuit. Collecting the signed reverse contribution across all children before splitting gives the gate accounting in (1).

## Sparse signs and the two controls

For $s$ nonconstant Boolean characters let $`\chi_j(x)=(-1)^{p_j(x)}`$ with $`p_j`$ the parity of a subset of size $`m_j`$. Suppose $f$ is the sign, with a fixed tie convention, of a real affine combination of the characters. Replace a character by $`1-2p_j`$. The [digit construction](decoder.md#simultaneous-digit-extraction) computes each parity in $`k_j=\lfloor\log_2(2m_j)\rfloor`$ gates. One last threshold decides the sign. Thus

```math
 R\le4\left(N+1+\sum_j k_j\right)-2=O(N+s\log(2N)).
```

Here the depth is at most $`1+\max_j k_j`$, and the wire count at most $`s+\sum_j (k_j m_j+k_j(k_j-1)/2)`$. If the last threshold on parity bits has weights $`a_j`$ and positive score gap $\delta$, use unit digit gaps as in the decoder. Formula (2) works with

```math
 T=\max\left(1,\max_i\sum_{j:\,i\ \mathrm{in}\ p_j}
 \frac{|a_j|}{\delta}\prod_{b=1}^{k_j-1}(1+2^b)\right).
```

Indeed the low digit inherits multiplier $`|a_j|/\delta`$ and the input enters each digit once. This separates the price of the sign margin from the depth loss. A rational alternative is obtained by replacing the last threshold as in the gate proof.

[SHIFT’s Walsh support comparison](https://github.com/amcnamara/research-complexity/blob/e459047e74a13bddaf13e00ae3b7d0fdce484095/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-gram/cuts.md) at `e459047e74a13bddaf13e00ae3b7d0fdce484095` identifies the sparse sign class when the list can vary. The width bound above is a direct consequence for that class under unrestricted redesign. For a quadratic sign on one-hot features of binary-linear letters, a single letter indicator has a character expansion supported on its letter's row space of size at most $`q_i`$, by averaging the signed characters of that alphabet. The union before multiplication has size at most $D$ and includes the constant. Products add frequencies, so the quadratic has at most $`D^2`$ frequencies. One may also compute the $`\sum_i d_i`$ letter bits by the parity circuits, test all $D$ indicator patterns by conjunctions and each needed pair by AND, then apply one threshold. This yields $`R=O(N+(\sum_i d_i)\log(2N)+D^2)`$ at some shift. No shared norm certificate is needed for this implication.

For the separate mod-two inner-product control use [SHIFT's pinned binary formula argument](https://github.com/amcnamara/research-complexity/blob/419a3888fa77884fb79a5a0592cc85f4a5811c9e/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-gram/transport.md#an-inexpensive-nonlinear-control) at `419a3888fa77884fb79a5a0592cc85f4a5811c9e`. It already gives $`4(N-1)`$ terms at unit shift on $N$ input bits. A smaller shift costs at most one extra constant term. In (5) one may therefore start with $`r=4(N-1)`$ and $`\eta=1`$ for that predicate. The initial sign and inner-product tests asked whether a label obstruction survived unrestricted redesign. The circuit and transport implications explain why failure of a particular quadratic sign representation would not yield a lower bound for $R$. The [receiver's decision and both prices](decoder.md#attribution-and-use) concern arbitrary correction. This is not an independent review of the norm argument.

## Evidence and priority boundary

Comparison as of 27 December 2026 UTC. Searched the shared program and historical index, including semantic search with lexical fallback on stale collections, and the tracked Markdown and Lean records at `a35beea1cae04877042d743ed448e4cc46943202`. Search terms included threshold gates, simulation by majority, linear separation complexity, shifted Hamming, separator lifts and nonnegative rank. The partial academic snapshots included S2AG CS of November 10, arXiv through December 25 and July Crossref links. Citation searches from the Hrubeš DOI and arXiv 2105.11996 were supplemented with live searches and the primary texts linked above. Some live reverse-citation queries were rate limited. The proof uses none of the unverified recent lower-bound claims. I did not find the general linear threshold gate bound in these comparisons. Priority remains open.

**Decision.** Preserve (1) as a candidate for a separate check on unbounded signed fan-in and arbitrary reuse. The most useful adverse test is whether the same backward budget pays all reverse contributions at a reused parent while retaining a single nonnegative product on the full cut. The precision, LP and transport consequences are hand deductions except for the [stated Lean coverage](gates.md#checks-and-limits). A review of the gate statement would not by itself settle priority, the two reverse prices or the missing explicit lower bound.
