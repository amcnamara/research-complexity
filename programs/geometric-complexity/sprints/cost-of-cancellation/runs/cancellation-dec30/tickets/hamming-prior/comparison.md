# Signed Hamming distance and the cost of a common factorization

**PRIOR · 30 December 2026.** The [assigned comparison, (1) and (3)](../../reports/2026-12-30-075327-hamming.md) is pinned at `ff6899888e36814958d2dd2fe5b50cc579904cb4`. I found a published implication of the **upper half of (3)**, uniform lower bounds for prescribed Hamming cuts, and a sharper group input. I did not find the full width comparison (1) or a superquadratic bound for its signed matrix in the sources examined. This is a priority comparison. Independent verification of the report remains separate.

| Consequence for the signed test | Where the argument stops |
|---|---|
| [Binary codes](codes.md) give $`s,k\gt 4.08m^2`$ eventually at $`t=p=q=m`$, uniformly down to arbitrarily small positive parameters. | Still order $`D`$ for $`D=(t+p+q)(t+p+q+1)/2`$. |
| [Separator counting](completions.md) forces nearly $`m^2/2`$ deletions per typical tuple from the report's random masks to reach any actual row supports. | Purposefully chosen supports can avoid the random obstruction. |
| [Parity cuts](parity.md) limit the weighted rank test there on separate supports to $`4q\max(t,p)`$. The self-scaled test below has limiting value at most $`2tp`$. | Common restrictions or numerical identities across many slots can cost more. |

## Which part of the perturbation is prior?

Let $`b=tp`$. Rows are $`(A,X)`$, columns $`(B,Y)`$, with $`A,B`$ binary $`t\times p`$ tuples and $`X,Y`$ independent signs of shapes $`p\times q,t\times q`$. On the $`2^{b+pq}\times 2^{b+tq}`$ table write

```math
 H=d_H(A,B),\qquad N=\langle(A-B)X,Y\rangle,\qquad
 K_\rho=H+\rho N,\qquad
 k=\min_{0\lt\rho\le1/q}\mathrm{rank}_+(K_\rho).
```

All widths are exact over the reals. The minimum also describes the right limit because any smaller positive parameter is obtained by stochastic averaging over row signs. A single witness at a parameter bounded away from zero is unnecessary. At $`0\lt\rho\lt1/q`$ the support is just $`A\ne B`$ and has a $`2b`$ rectangle cover.

[Hrubeš, *On ε-sensitive monotone computations*, 2020](https://doi.org/10.1007/s00037-020-00196-6), [Observations 3.7–3.8, Lemma 3.9 and Theorem 3.10](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=14), is the closest general result.

* For the full binary distance matrix the ordinary rank is $`b+1`$ and the nonnegative rank is between $`b+\Omega(\log b)`$ and $`2b`$. Duplicating rows and columns changes neither. For arbitrary real $N$ supported on $H$ the right limit exists and is at least $`\mathrm{rank}_+ H`$. Theorem 3.10(i) bounds it above by $`2^{\mathrm{rank}_+ H}(\mathrm{rank}\,N+2)`$. Here $`\mathrm{rank}\,N=q(t+p)`$. Part (ii) assumes a positive base, precluded by the diagonal blocks.
* More usefully, (3) asks for a **single** factorization $`d_H=f_A^\top g_B`$ together with real maps $`V_B^\top U_A:X\mapsto(A-B)X`$, each of the $s$ rows of the maps supported where its corresponding factor is positive. For each slot restrict to its positive rectangle including all signs. The base there is positive rank one. The direction there is the product of the two signed readings, hence of rank at most one. Lemma 3.9 applied after division by $`\rho`$ gives width at most two per rectangle for every sufficiently small positive $`\rho`$. Extend by zero. Finitely many thresholds have a common positive minimum. **This proves $`k\le2s`$ from that lemma**, including arbitrary zero rows or empty rectangles by dropping them.
* The converse needs information absent from the support inclusion of Theorem 3.10. For factors $`F_{A,X},G_{B,Y}`$ take their sign means $`f_A,g_B`$ and their first moments $`U_A=\mathbb E_X[F_{A,X}X^\top]`$, $`V_B=\rho^{-1}\mathbb E_Y[G_{B,Y}Y^\top]`$, with signs vectorized. Orthogonality of individual signs recovers the prescribed coefficient array. Nonnegativity forces zero first moments wherever a mean vanishes. This is the report's extra step for $`s\le k`$.

In fact retaining the two mixed identities $`V_B^\top f_A=0`$ and $`U_A^\top g_B=0`$ for every pair makes the minimum width in (3) **exactly** $k$. The same moments give both identities. Conversely $`f_A+eU_A X`$ and $`g_B+eV_B Y`$ are nonnegative for sufficiently small common $`e\gt0`$ by finite support containment. Their product is $`K_{e^2}`$ by the two identities. This observation concerns the minimum over positive parameters.

## One required rectangle versus all signed slots

Take a Boolean cut $`R=f^{-1}(1), C=f^{-1}(0)`$ with both sides nonempty and let $`M=d_H[R,C]`$. [Hrubeš, Theorems 2.3 and 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=13) use this matrix up to transposition. With $`r=\min_{\epsilon\gt0}\mathrm{rank}_+(M-\epsilon J)`$ with nonnegative residual, they give $`r-2b-1\le\mathrm{sep}(f)\le r`$, $`r=O(C(f)+b)`$ for Boolean circuit size $`C(f)`$, and $`r=2^{\Omega(b)}`$ for some nonexplicit cuts. Thus some cuts are hard at **every** admissible positive subtraction. [Lemma 3.12 and Proposition 3.13](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=18) identify strict rank with admitting one everywhere positive summand and put it within one of $r$.

Consequently, forcing even one Hamming factor to be positive throughout that rectangle costs at least $`r-1`$ slots. This depends on the prescribed rectangle. In (3) its two sides can leave a gap. The [common linear system](completions.md#one-linear-system-for-all-positions) separates each pair of partial sides without assigning arbitrary missing inputs to the negative class.

Here is a quantitative comparison with simultaneous subtractions. Range over all signed decompositions of the coefficient map into $h$ slots. Let $`R_j,C_j`$ be the tuples with nonzero row and column readings in slot $j$ and require $`R_j\cap C_j=\varnothing`$. Put $`P=\sum_j\mathbf1_{R_j}\mathbf1_{C_j}^\top`$ on the unduplicated tuples. Then

```math
 s\ \le\ \min_{h,U,V}\left(h+\min_{\epsilon\gt0}
      \mathrm{rank}_+(d_H-\epsilon P)\right)\ \le\ 3s.                 \qquad (9)
```

Indeed any residual factorization can be supplemented with the $h$ subtracted rectangles carrying the signed maps. Conversely start with a width $s$ witness. In each slot take $`u=e\mathbf1_{R_j}\le f_j`$, $`v=e\mathbf1_{C_j}\le g_j`$ for a common sufficiently small $e$. The identity $`fg^\top-uv^\top=(f-u)g^\top+u(g-v)^\top`$ leaves at most two nonnegative terms per slot with $`\epsilon=e^2`$. [Lean checks the scalar identity](Completions.lean). The [earlier affine-word argument](https://github.com/amcnamara/research-complexity/blob/4d94636c023e267f8c3f582a5a15621a51f85395/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/transfer.md) already treats a square matrix minus several parity disagreements. Here the two sides can be partial, and the signed product prescribes which lists are eligible. A bound on a single difficult list cannot be substituted for the minimum in (9).

**Overlap within the run.** The [joint output comparison, (7)–(8)](../hamming-width/completion.md#three-costs) at `23f6e54445072be68fcdf78f60c0bae16dd5532b` already completes both sides at width at most $`s+2tp`$ and prices one vector of admissible Boolean outputs by an extension or a common shifted distance. Equation (9) only needs the actual partial rectangles and has a direct termwise proof. [Avis, Bremner, Tiwary and Watanabe, v5, Definitions 1–2](https://arxiv.org/pdf/1408.0807v5#page=4) impose uniqueness and integrality on the extended point at each binary input. Uniqueness of specified output bits alone allows more freedom in the auxiliary fiber.

## The original comparison with translations

[Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) give $`\mathrm{vxc}(P)\le4\,\mathrm{nnc}(P)`$ for exact support computation. The report uses its own physical gate transfer to bound $k$ by $`6(G+1)+4tp`$ for $G$ binary maxima with bounded error on all real prices. Separately it gives $`k\le3B+4tp`$ for $B$ inequalities on the positive side after arbitrary redesign, with no charge required on the negative side. The coded lower bound alone leaves both implications below the sprint objective.

[Black, Hertrich, Kober and Loho, v1, §1.1.2 and Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=3) charge the sum of both extension complexities over $`P+Q=R`$. Their explicit separation is exponential versus $`O(n^8)`$ for an odd-component graph polytope. [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) put the least size between a fixed inner and outer polyhedron within one of the slack rank. In (1) the optimizer and the summand can change with the design. The prices must share **one** representation across every translated column. The positive cost alone is tested.

Specifically the [finite menu](../../reports/2026-12-30-073827-paired-probes.md) precedes both terms. For weights in $`[l,u]^{p\times q}`$ with $`0\lt l\lt u`$ and penalty $`P\gt pqu`$, (1) compares its width $`r_F`$, full width $r$ and box width $`r_\Box`$ by

```math
 r_F\le r\le r_\Box\le k+pq+2+4tp,\qquad k\le 3r_F+4tp.
```

The missing operation in the fixed-slack results is the use of common optimizers on opposite probes **and a transposed third copy** of the old deficit. The two endpoint charges per orientation absorb heights without separately pricing the negative lift. In reverse, the report chooses $`L\ge1+u/(\rho ql)`$ and one decomposition of each visible sum for all prices. This allows arbitrary growth of the box length, with no encoding-length bound. The implication for shared physical maxima uses the separate [triangular transfer](../check-triangular/review.md). No inference back to a small signed graph follows from a small table. I found no primary source performing these conversions with these quantifiers.

## The subgroup step is already available

[Kaibel, Pashkovich and Theis, v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15) gives at most $h$ labels for a subgroup of $`S_m`$ of index at most $`\binom mh`$, $`1\le h\lt m/4`$. The subgroup contains every even permutation fixing the selected labels pointwise. Their application concerns section coordinates. [Pashkovich, v3, Lemma 4 and Theorems 5–6](https://arxiv.org/pdf/0912.3446v3#page=6) uses a coordinate-symmetric section under one label action with $`m\ge9`$ and fewer than $`\binom m2`$ coordinates.

There is a direct sharper citation here. [Dawar and Wilsenach, ITCS 2022, Theorem 15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol215-itcs2022/LIPIcs.ITCS.2022.52/LIPIcs.ITCS.2022.52.pdf#page=12), [v3, Theorem 4.10](https://arxiv.org/pdf/2107.10986v3#page=14), quote Dixon and Mortimer, Theorem 5.2B. In $`A_m`$ with $`m\gt8`$, index strictly below $`\binom mh`$ and $`1\le h\le m/4`$ give **fewer than** $h$ labels. Apply this to the even row and even column stabilizers of each distinct Boolean membership function with $`h=3`$. Each separate orbit has size at most the number of slots. This already supplies two labels per side in the report's range $`m\ge13`$. Corollary 17 of the conference paper also treats two alternating actions for rigid circuits with subexponential orbits.

The report uses a relabeling-invariant **multiset of predicates on permutations**. It still needs canonical supports, the product orbit count when both sides are used, reduction to the test $`\pi(i)=j`$ at fixed parity, and a bound on actual edits to a fixed comparison family via the cycle count of the relative permutation. The cited subgroup statements do not give that probability estimate. Nor does invariance of the distance force an invariant multiset in an arbitrary witness. Compare the [earlier cyclic argument](../../reports/2026-12-30-073827-cyclic-correlation.md) and [tree complement symmetry](../tree-complement-prior/symmetry.md).

**Next decision.** For a gain beyond $`D\log D`$, test whether a *single* width budget can simultaneously realize the signed maps and the residual in (9) for some shift, allowing both the list and the shift to depend on size. Individual separation tests and freely chosen masks omit that requirement. The [shift and certificate comparison](limits.md) and [search record](coverage.md) delimit the priority claim.
