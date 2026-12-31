# Making the selected cones agree on their intersections

**TRANSFER · adverse result.** [The equal-sum constraint (5)](compatibility.md) is necessary in both physical models. It excludes the first hidden-coordinate example. It **does not restore the quadratic charge**. We can keep the exact individual price cones and make the new lists obey a stronger rule. For any two selected lists, any equal nonnegative combinations on them have identical coefficients on every labeled column, extending coefficients by zeros. They need not be the particular combinations used to produce a price. This is a test in the enlarged space *before* any left inverse.

## Sharper input and both ceilings

Use [CONSTRUCT's refinement](https://github.com/amcnamara/research-complexity/blob/3cf4bfc94d1f8115d54a48a243898a3baff5ddbb/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md) of the [supervisor construction](https://github.com/amcnamara/research-complexity/blob/6ae900fadaeeff9eb475295df56eeabbefd17285/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-rectangular.md), building on the [CONSTRUCT](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md) and [TENSOR](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md) digit schemes. **Attribution update** to the [preceding comparison](compatibility.md). Keewoo Lee's [12 December 2026 preprint v2, Lemmas 5.1–5.2 and Section 5.3](https://arxiv.org/pdf/2612.07975v2#page=7) already uses both fixed counts, bounds the surviving product count and extracts binary maps with simultaneous spanning. The bilinear rank theorem alone does not specify the table addresses, storage or charged union. CONSTRUCT gives the needed direct derivation and reads the product count with these costs.

Take $`t=\lceil4\log_2 u\rceil`$, $`d=\lceil\log_2(2t)\rceil`$, $`m=10d`$ (a tensor weight here), $`M=m+2d`$, $`R=2^{m-1}`$ and $`J=\binom{M}{m}2^m`$. The fifth product forces a one at that column position in the report's indexing. Retaining columns with $m$ non-one symbols therefore needs only paths with at least $m$ choices among the other four products. For $`W_l=\binom{M}{l}4^l`$ the ratio $`W_{l+1}/W_l=4(M-l)/(l+1)\lt4/5`$ for $`l\ge m`$. Thus $`N=\sum_{l=m}^M W_l\le5 W_m=10RJ`$. Keep the two weight restrictions in the contraction and the same binary maps as in CONSTRUCT. With $`H=tR2^M`$ and $`g=\lfloor(\log_2 u)/(2\log_2(2H+1))\rfloor`$ we get (4) of [the previous note](compatibility.md), with

```math
 \#\text{alternatives per group}\le(2H+1)^g\le\sqrt u,\qquad\space
 s=\left\lceil\frac{u}{gR}\right\rceil\left\lceil\frac{u}{J}\right\rceil N\space
    =O\left(\frac{u^2\log\log u}{\log u}\right).
```

Indeed $`g=\Theta(\log u/\log\log u)`$ and both tile dimensions are polylogarithmic. Here and below estimates are for all sufficiently large sizes. The key extra feature is that the address vector consists of the values $`H_\lambda(C(X_r))`$ of CONSTRUCT's equation (6), linear in the binary digits $X_r$ because $`C(X_r)_{ki}=q_k^\top X_r p_i`$ with fixed maps. Padding adds only zeros. Encode the vector in $`[-H,H]^g`$ by taking its dot product with consecutive powers of $`2H+1`$. This is injective on those integer vectors by positional notation after a common shift. Hence every group $i$ has distinct numerical addresses $h$, and its chosen address $`h_i(a)`$ is a fixed real linear form $`A_i`$ in the full bit array of $a$.

For the graph, $`G(n)\ge bT(u)`$ has right side $`O(n^3\log\log n/\log^2 n)`$. Separately, for the positive lift and the fixed pair, $`V(n)\ge P_+(n)\ge bT(u)`$ has right side $`O(n^3\log\log n/\log^2 n)`$. This uses only the author construction and $`b=\Theta(n/\log n)`$. Neither estimate supplies a physical upper bound.

## Add the same checks to every list

Start with [the hidden coordinates and variables](compatibility.md#an-adverse-example-with-hidden-coordinates). In particular a list fixes an output orthant, one bit choice per input digit and a sign pair for the chosen address in each copy of each group. The columns are specified by one linear map on all coefficient variables. Add these coordinates and columns to that map *before* choosing any query.

1. In each input coordinate $p$, for each unordered pair of different bit positions $`l\lt j`$, add four columns with variables $`\rho_{plj,xy}`$, $`x,y\in\{0,1\}`$. Give them zero native part. Select just the column of the actual bit pair. Add three hidden coordinates recording left side minus right side in the equations

```math
  \sum_{x,y}\rho_{plj,xy}=\tau,\qquad\space
  \sum_{x,y}x\rho_{plj,xy}=\gamma_{pl1},\qquad\space
  \sum_{x,y}y\rho_{plj,xy}=\gamma_{pj1}.
```

2. For each group $i$ and copy $Z$ add one hidden coordinate recording the discrepancy of

```math
       \sum_h h(\alpha^Z_{ih,+}+\alpha^Z_{ih,-})=A_i((\gamma_{pl1})_{p,l}).
```

For the native price certificates every selected pair variable equals $`\tau`$. The bit-one masses are $`\tau`$ times the bit array, so the last equation holds by linearity of the address. Conversely the first new equation forces every selected pair variable, and all previous equations still apply. Hence each list is independent and has exactly the same intersection of its span and its cone with native prices as before. The native part of that span contains no nonzero purely retained price.

## Equal combinations with arbitrary hidden coordinates

Take two arbitrary nonnegative coefficient vectors on possibly different chosen lists. Suppose their images, **including** the hidden parts, are equal. No hidden coordinate is assumed zero.

* **Native entries.** The low register bit and its pairs with $x,y$ give equal $`\tau,c,z`$ on both sides. One sign at most is used for each output. Thus $`\lambda_{j,+},\lambda_{j,-}`$ are the positive and negative parts of $`z_j`$, and $`\lambda_0=\tau-\sum_j|z_j|`$. They agree as labeled coefficients.
* **Bit totals.** Fix $p$. Write $`x_l,y_l`$ for the respective query bits there. Equality of the original hidden bit coordinates gives equal total mass $`m_l`$ at each bit. The new pair-total coordinates give equal mass $`p_{lj}`$ at each pair. If $`x_l\ne y_l`$, equality of the corresponding marginal discrepancies gives $`(x_l-y_l)(p_{lj}-m_l)=0`$. Thus any two changed bits have equal masses, via their pair. For one changed bit the common-mass assertion is automatic.
* **Zero mass on changes.** Equality of $`c_p`$ gives $`\sum_l 2^l(x_l-y_l)m_l=0`$. If any bit changed, this is the common changed-bit mass times the difference of two distinct integers. Hence that mass vanishes. Every pair touching a changed bit has zero mass too. This proves agreement of all labeled bit and pair coefficients, including the case of identical words.
* **Table entries.** The original sum coordinates imply equal total masses at each group and copy. The new address coordinates now give equal address-weighted masses since all bit coefficients agree. Where the addresses differ, both totals must be zero, forcing the two nonnegative components to vanish on each side. Where they agree, the original difference equations and equal $c,z$ give equal signed differences as well. The two components therefore coincide individually.

This proves the stronger rule. The selected cones meet along exactly the cones generated by common labeled columns, which are faces by independence. In (5) strictly positive equal combinations must use the very same labels on both sides. The conclusion follows from the individual span test. The obstruction by equal pair sums in the first example has disappeared.

## Cost and boundary

The additional $`4u\binom{t}{2}`$ columns cost $`u\binom{t}{2}`$ selected positions. Total storage remains $`o(u^{5/2})`$, and the list size $`k=1+u+ut+4s+u\binom{t}{2}`$ is $`O(u^2\log\log u/\log u)`$. The same descending budgets $`\lceil u^{5/2}\rceil+(b-j)k`$ fit even after rechecking the cap on each step. These are abstract lists with a fresh store per step. They need not come from one triangular forward computation, or from feasible inequality bounds on a lift projecting to the required Minkowski sum. In particular the argument compares **two selected lists**. A positive combination of arbitrary columns outside any selected list is uncontrolled. One next test on the lift side is to compare those combinations against the same right-hand sides that certify all the selected lists.

[Addresses.lean](Addresses.lean) verifies equal mass from two changed bits, zero mass given the distinct weighted codes and native equality, and the last address test with nonnegative components. All three declarations use only `propext`, `Classical.choice` and `Quot.sound`. Add `Addresses` to the [Lean loop](transfer.md). The dictionary extension, occurrence of these hypotheses, intersection claim and costs are hand deductions. [addresses.py](addresses.py), run with `python3 -B "$d/addresses.py"`, checks 1,611 balanced cases of two unequal four-bit words with totals in $`\{0,1,2\}`$. All 1,400 passing the common-mass condition have zero mass on changed bits. A toy address table, without the asymptotic storage requirement, checks 1,024 strict certificates and separates the earlier collision at hidden coordinate 52 (zero-based). The code does not test arbitrary real cone intersections.
