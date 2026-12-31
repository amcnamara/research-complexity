# A common restriction on active columns before taking a section

**TRANSFER · author result.** There is a further constraint on the columns in [both proofs](transfer.md) that the dictionary forgets. It involves **two different exposures**. It does not charge their costs additively. Below, short lists meet even an exact test of their individual price cones, yet these same lists fail the joint constraint in both models. This also gives sharper ceilings than [the first digit example](ceiling.md).

## Updated ceilings

Use the supervisor's [fixed-count refinement](https://github.com/amcnamara/research-complexity/blob/6ae900fadaeeff9eb475295df56eeabbefd17285/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-rectangular.md#a-sharper-bound-by-holding-two-counts-fixed), an author construction following CONSTRUCT and TENSOR. Write $`f(u)=(\log\log u)^{3/2}/\log u`$ and $`B(n)=n^3(\log\log n)^{3/2}/\log^2 n`$ for large sizes, in base two.

* **Graph.** In $`G(n)\ge bT(u)`$, the right side is $`O(B(n))`$, using $`T(u)=O(u^2 f(u))`$ and $`b=\Theta(n/\log n)`$.
* **Positive lift and pair.** In $`V(n)\ge P_+(n)\ge bT(u)`$, the right side is also $`O(B(n))`$. Charging only the positive lift preserves the same $b$ steps and the same cap.

This still permits both smaller query thresholds. It gives no upper bound on either physical cost. The first [rate table](ceiling.md) remains valid with the improved ceiling.

Here is the particular property of the refinement needed for the example. There are $`s=O(u^2 f(u))`$ groups with at most $`\sqrt u`$ alternatives per group, and fixed linear forms $`r_i`$, such that

```math
          az^\top=\sum_{i=1}^s r_i(z)D_{i,h_i(a)}
          \qquad\text{for all }a,z.                                           \qquad (4)
```

Here $a$ runs over the stated grid, $z$ over real vectors and $`h_i(a)`$ selects one alternative per group. In particular $`r_i`$ is **independent of the selected address**. This property is stronger than merely asking for short lists.

To check this input, in the report take $`t=\lceil4\log u\rceil`$, $`d=\lceil\log(2t)\rceil`$, $`M=10d`$ and use the last construction, with both counts fixed. The single-factor degree is $`2+2(\mathbf1_{j'=1}-\mathbf1_{j=1})+\mathbf1_{k'=2}-\mathbf1_{k=2}`$. Both column words have exactly $`2d`$ ones and both digit words have $d$ twos. Summing degrees thus gives $`2M`$ even at mismatched indices. Evaluation at one selects precisely the intended coefficient. With $`R=2^{8d-1}`$, $`J=\binom{10d}{8d}2^{8d}`$, the effective area $`RJ=\Theta(5^M/\sqrt M)`$ follows from the binomial probability at the mean for parameter $`4/5`$. Use the report's binary spanning maps on the digit leg and the inverses on the other two legs. The term multiplying each stored reading is a fixed linear form in the local $z$ padded by zeros. All address dependence sits in the reading. The equality for every tile and every real input matrix gives (4) by testing individual coordinates.

Specifically, with $`H=tR\,2^M`$ replace the bundle size by $`g=\lfloor(\log u)/(2\log(2H+1))\rfloor`$. Now $`(2H+1)^g\le\sqrt u`$ and still $`g=\Theta(\log u/M)`$. The groups are tile/term pairs, so $`s=\lceil u/(gR)\rceil\lceil u/J\rceil5^M=O(u^2\sqrt M/g)`$, as claimed. This deduction uses the cited product and spanning construction. It is not an independent review of that report. The same thinning in [CONSTRUCT's original scheme](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md) gives (4) at the earlier rate, as does the [parallel TENSOR observation](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md) by collecting coefficients of the output test.

## A joint constraint for actual exposures

Fix a current representation, register and retained projection $P$. Take any two prices on this representation whose respective winning faces of $`C_m`$ both project onto $`C_{m-r}`$. The queries may differ. Use $L$ for the price map before any left inverse, namely $B$ in the graph and pullback on the positive lift's affine direction space in the lift proof. Define active columns as follows.

* For the graph orient a negative strict gap by $`-e_i`$ and a positive one by $`e_i-Ae_i`$. Both now take nonnegative multipliers. Exclude ties.
* For the lift use the outward normals of rows tight throughout the positive optimizer preimage, restricted to the affine direction space.

Choose a sublist $I$ of active columns at the first exposure and $J$ at the second. Denote columns by $`d_i`$, indexing the two orientations separately. If for strictly positive coefficients

```math
          \sum_{i\in I}\lambda_i d_i=\sum_{j\in J}\mu_j d_j ,
```

then

```math
      LP^\top v\in\mathrm{span}\{d_i:i\in I\cup J\}\space
          \quad\Longrightarrow\quad v=0.                                     \qquad (5)
```

The equality must hold before taking a left inverse, and both exposures use the **same** representation. There is no assumption about correspondence across redesigns.

**Lift proof.** Choose affine coordinates absorbing all offsets into row bounds. The common sum of covectors has two valid upper bounds obtained with the same positive coefficients on the corresponding row bounds. Each is attained at the respective maximizers, so they coincide. On the first whole optimizer preimage, every row in the second sum must then also be tight by nonnegative slacks. Thus the pulled price in (5) is constant there. Its projected face contains a translate of $`C_{m-r}`$ by retaining one fixed winning point of $Q$ and varying all winners of $`C_m`$. Full dimension forces $`v=0`$. No vertex in the extension is needed.

**Graph proof.** Each side has at most one orientation per gate. Each sum therefore equals $`g-A[g]_+`$ for the vector with the corresponding signed multipliers and zeros elsewhere. This map is injective by forward substitution. Thus both supports and orientations coincide. In particular their union is strict at the first price.

To see why its span excludes nonzero retained prices, write $`BP^\top v`$ as a linear combination of those columns. Change the sign of the coefficient of each $`-e_i`$ and use these adjusted coefficients as the entries of a vector $h$, zero elsewhere. In the gap derivative equations at the first price, the hinge derivative is $`h_i`$ at a positive strict gap, zero at a negative one and $`[h_i]_+`$ at a tie. The column equation says exactly that $h$ solves the triangular derivative system in direction $`P^\top v`$. Its negative solves the opposite system since all tied entries of $h$ vanish. Uniqueness gives opposite output derivatives, so $`h_{m-r}(v)+h_{m-r}(-v)=0`$. Again $`v=0`$. This step uses the whole child support, even when bypasses contribute to the scalar. Equality of pair sums need not identify ordered pairs.

## An adverse example with hidden coordinates

Build one dictionary independent of the query in a larger vector space, with native embedding $`Lw=(w,0)`$. It will have independent lists whose spans meet the native space **exactly** in the requested price span. Even their nonnegative cones give the intended prices on orthants. This strengthens the individual span test. It need not use the same list on different orthants.

Write $`w_a(\tau,z)`$ for the price of $`-\tau(a^\top x-U)^2+(a^\top x-U)z^\top y`$. Describe the dictionary as the columns of a single linear map of coefficient variables. Native coordinates give a price, hidden coordinates give the left side minus the right side of each equation below. Thus membership of a native price requires every equation to hold. All symbols defined by linear expressions are abbreviations, with no additional free directions.

1. Give one column to $`\lambda_0`$ and two per output to $`\lambda_{j,+},\lambda_{j,-}`$. Define $`\tau=\lambda_0+\sum_j(\lambda_{j,+}+\lambda_{j,-})`$ and $`z_j=\lambda_{j,+}-\lambda_{j,-}`$.
2. Give two columns to each bit position $`0\le l\lt t`$ of each input coordinate $p$, with variables $`\gamma_{pl0},\gamma_{pl1}`$. Require $`\gamma_{pl0}+\gamma_{pl1}=\tau`$ and define $`c_p=\sum_l2^l\gamma_{pl1}`$.
3. Use two copies of each group in (4), marked $Y$ for mixed prices and $X$ for square prices. For each copy $Z$, group $i$ and alternative $h$ use two columns with coefficients $`\alpha^Z_{ih,+},\alpha^Z_{ih,-}`$. Put $`b^Z_{ih}=K_0(\alpha^Z_{ih,+}-\alpha^Z_{ih,-})`$. For each group and copy require

```math
 \sum_h(\alpha^Z_{ih,+}+\alpha^Z_{ih,-})=\tau,\qquad\space
 \sum_h b^Y_{ih}=r_i(z),\qquad \sum_h b^X_{ih}=r_i(c).
```

Choose $`K_0`$ strictly above all $`|r_i(a)|`$ on the grid and $`|r_i(e_j)|`$ on the basis. This is a single finite constant. The native contribution of the linear map is the reduced price of

```math
 -\tau U^2+2U c^\top x-U z^\top y\space
 +\sum_{i,h}\big(b^Y_{ih}x^\top D_{ih}y-b^X_{ih}x^\top D_{ih}x\big).
```

For query $a$ and orthant $`\sigma\in\{-1,1\}^u`$ select the first column and one sign $`\sigma_j`$ per output, the actual bit at each input position, and **both** columns of alternative $`h_i(a)`$ in each copy. Set unchosen coefficients to zero. The equations force $`c=\tau a`$. Formula (4) on $z$ and $c$ gives exactly $`w_a(\tau,z)`$. Conversely for any $`\tau,z`$, the coefficients are forced and exist. Take $`\lambda_{j,\sigma_j}=\sigma_j z_j`$, $`\lambda_0=\tau-\sum_j\sigma_j z_j`$, all selected bits equal to $`\tau`$, and the two selected coefficients in each group equal to $`(\tau\pm r_i(z)/K_0)/2`$ or $`(\tau\pm r_i(c)/K_0)/2`$, respectively.

The pure register single at the low bit determines $`-\tau`$ and its pairs with $y$ determine $`-z`$. Hence no nonzero retained-only price lies in this span and all selected columns are independent, even when $`a=0`$. The nonnegative combinations with hidden coordinates zero are exactly these prices for $`\sigma_j z_j\ge0`$ and $`\|z\|_1\le\tau`$, by the first coefficients and the bound on $`K_0`$. All selected coefficients are strictly positive on the open patch with both inequalities strict. For $`\tau=1`$ this patch exposes precisely the desired projecting face and the entire orthant list works throughout. The boundary may have additional winners.

**Why neither model can realize these columns and lists.** For any two distinct queries, (4) requires some group $i$ to select different matrices. The two columns of a selected mixed alternative sum to the same vector for every address, since their difference terms cancel and only the sum equation remains. But subtracting the plus columns of the two alternatives gives the native price of $`K_0 x^\top(D_{ih}-D_{ih'})y`$, nonzero and purely retained. This contradicts (5). The contradiction persists under any common linear map sending native prices to the physical price embedding and selected columns to positively scaled active columns. No assertion is made about a different representation with the same cost or about sums that agree only after applying a section.

## Rechecking the cap along the path

Storage is at most $`1+2u+2ut+4s\sqrt u=o(u^{5/2})`$. The common list size per orthant is $`k=1+u+ut+4s=O(u^2 f(u))`$. Even the requirement that each step's dictionary fit the remaining number of positions does not by itself lift the ceiling. For the relaxation that retains only the individual tests and permits a fresh store, set

```math
        N_j=\lceil u^{5/2}\rceil+(b-j)k,\qquad 0\le j\le b .
```

Each store fits $`N_j`$ for large $u$, even using one position per alternative column. Each list costs $k$ and the next budget is exactly $`N_j-k`$ for $`j\lt b`$. The terminal budget dominates the counting scale. The starting budget is $`O(B(n))`$ and eventually $`2N_0\le u^3`$. Thus these numerical and individual price conditions alone admit the entire descending sequence. Equation (5) rules out interpreting these particular lists as a sequence of actual graph or lift exposures.

**Verification.** [Compatibility.lean](Compatibility.lean) checks tightness transfer for two pairs of inequalities under an equal sum of linear parts, and injectivity with arbitrary strictly causal corrections. Both axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The general positive sum argument, physical semantics, fixed-count input, example and rates are hand arguments. Replay with [the same command](transfer.md) adding `Compatibility` to the Lean loop. The next test is a lower bound for lists respecting common active-column constraints, or a construction keeping those constraints at the same cap. This evidence provides neither.
