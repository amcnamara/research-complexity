# One exact factorization across branching histories

**JOINT · author obstruction under the slack obligation.** The [one-path calculation](path.md) at `60067bfc060b26f3dc9fa486c4ef8b1640997756` allowed every sibling along one path. Now allow **a different subcube of masks at each stage** and departures from those subcubes at any $k$ stages. One common list of factors suffices for all these rows together, with all endpoints, words and orders. Padding by $`n^9`$ leaves the joined rank exactly unchanged.

Write $s$ for the maximum number of freely variable bits per subcube. With the [sprint parameters](../../../../SPRINT.md), the old negative width $a$, and any one of the four boxes of $`N=O(n^2)`$ segments in [the table](path.md#1-quantifiers-and-the-added-inequalities), the resulting joined rank satisfies

```math
 r_+\ \le\ a+O\big((1+k)n^2+tsn\big).                              \qquad (4)
```

For example, take $`k=\lfloor\log_2 n\rfloor`$ and $`s=\lfloor\log_2^2 n\rfloor`$ for large $n$. Even with all $`2^{st}`$ histories inside subcubes of this size, **all** choices of the exceptional stages and **every** mask there, the extra rank is $`O(n^2\log n)`$. One may reserve one departure for arbitrary siblings. The subcubes may be chosen after the addition. The same factors serve this entire sample once the subcubes are fixed. No restriction is placed on the **column** histories. At $`k=t`$ the estimate for the full tree is only $`a+O(n^3/\log n)`$. Thus the evidence rules out one family of rank tests and leaves the unrestricted decision open.

## 1. Set up the reserves

Use the notation of [the previous proof](path.md), including $`K=2d+2U+1`$, and enlarge the segment length to $`M\ge 3t(dK+G_0)`$, where $`G_0=2(d+U+1)^2`$. This changes no inequality count. The statements concern all finite row lists of cumulative prices with successive multipliers at least one, including the sufficiently large multipliers for successive minima. Each row visits stages $`1,\ldots,p`$. Its masks are $`A_h`$, its positive quadratic coefficients $`c_h`$, and the distinguished box weights $`W_{hi}`$ are as in (1) there. Put $`k_h=Kc_h`$ and $`R_h=dk_h+G_0c_h`$. For every visited $h$ and index $i$,

```math
 W_{hi}\ \ge\ tR_h,\qquad
 D_h=\sum_i W_{hi}[A_{hi}\ne B_{hi}].
```

Here $`B_h`$ denotes the endpoint mask at stage $h$. Keep the old negative loss on both blocks and all other segment terms exactly as before. This costs $`a+2(N-td)`$. Pay the negative block's $`\sum_h D_h`$ in $`2td`$ terms. It remains to factor the word losses plus this same box sum on the positive block. We handle endpoints first, then apply fixed convex combinations. All row coefficients below are zero for an unvisited stage.

**Preserve one common word position for every payload step.** On every row use the *actual endpoint mask* $`B_h`$ to evaluate the elementary word readings, one factor for each $`(h,j)`$ and one for each closing step. Their row coefficients are $`\lambda_{hj}`$ and $`\mu_h`$. Write $`H_h(C)`$ for the stage loss at an arbitrary decoded mask $C$ on the column word. These positions pay $`H_h(B_h)`$. Whenever we use another mask below, we set aside $`G_0c_h`$ and pay

```math
 G_0 c_h+H_h(C)-H_h(B_h).                                          \qquad (5)
```

This uses at most $`m+1`$ products per specified stage and decoder. Each column reads the difference of two elementary gaps plus $`G_0/2`$ for a payload step or $`G_0`$ for the closing square. These are nonnegative since $`|A\cdot x-u_h|\le d+U`$ for any mask. If the decoder is already $`B_h`$ we can simply omit both the charge and (5).

At each $h$ fix a set $`I_h`$ of fixed indices, with complement of size at most $s$, and a fixed pattern $`P_h`$ there. Denote departures from the subcube by the bits

```math
 a_h=[A_h|_{I_h}\ne P_h],\qquad b_h=[B_h|_{I_h}\ne P_h].
```

Assume $`\sum_{h\le p}a_h\le k`$. Allocate the later exceptional stages an amount $`L_h[a_h\ne b_h]`$ from the current stage, where

```math
 L_h=\sum_{h\lt j\le p}a_j R_j,\qquad
 L_h+R_h\le W_{hi}.
```

The useful feature is that $`L_h`$ is a row function. Regrouping these allocations by destination gives

```math
 \sum_{h\le p} L_h[a_h\ne b_h]
 =\sum_{h\le p} a_h R_h E_h,\qquad E_h=\sum_{g\lt h}[a_g\ne b_g].       \qquad (6)
```

We will pay, per stage, the word loss and

```math
 D_h-L_h[a_h\ne b_h]+a_h R_h E_h.                                \qquad (7)
```

## 2. Paying a stage inside the subcube

Suppose $`a_h=0`$. The column mask $C$ equals $`B_h`$ with its fixed bits replaced by $`P_h`$. Use (5) if $`b_h=1`$ to change the word loss to $C$. Apply the [quadratic correction (2)](path.md#the-column-chooses-just-one-mask) with $`A=A_h`$. Counting the reserve for (5) separately, these give the correct word loss and $`k_h|J|`$ for $`J=\{i:A_{hi}\ne C_i\}`$. Only free bits can belong to $J$. For clarity the correction per differing bit with $`v_i=(A_{hi}-C_i)x_i`$ is

```math
 c_h(d+v_i A_h\cdot x)+c_h(d+v_i C\cdot x)
       +2c_h(U-v_i u_h)+(c_h+v_i z_h).
```

Use a separate group of factors for each stage in this case. There are at most $`2s`$ oriented difference tests per group. The first term splits into at most $`2d`$ products by conditioning on a row bit at each index. The second and third are individual products and the last costs at most $`m+1`$. Including (5) costs $`O(t(m+1+s(d+m)))`$ altogether.

For each free mismatch pay $`W_{hi}-k_h`$ with the ordinary two orientations. For the fixed bits the column knows every mismatch. At its first such mismatch use row coefficient $`W_{hi}-L_h-G_0 c_h`$, at subsequent ones $`W_{hi}`$. The first exists precisely when $`b_h=1`$. These $`O(td)`$ additional factors give (7) exactly, including the stated correction.

## 3. Paying an exceptional stage

Suppose $`a_h=1`$. Let $`\alpha=\sum_{g\lt h}a_g`$ and $`\beta=\sum_{g\lt h}b_g`$. The row uses slot $`\alpha+1\le k`$. The column supplies in each slot $`r'`$ the mask at its $`r'`$-th departure, using zero if absent. Write $C$ for the mask supplied in the row's slot. This requires no knowledge of $h$ on the column side of the data-pair products.

Use (5) unless $`b_h=1`$ and $`\alpha=\beta`$. Apply the same correction with all $d$ coordinates allowed in $J$. For **each slot** take one copy of the previous proof's correction list. In this copy any row has at most one relevant $h$. Each data-pair factor's left side therefore knows the row mask, coefficient and stage for this slot. Its right side knows only the slot mask and word. The register and difference readings in (5) that need the stage are explicitly indexed by it. The cost of these lists is

```math
 k\big(t(m+1)+2d(2d+t+m+2)\big).
```

The price paid above the desired word loss is $`k_h|J|`$, plus $`G_0 c_h`$ when using (5). To pay the rest of (7), let $`e=[\alpha\ne\beta]`$. We first put aside $`R_h e`$ from its last term. The nonnegative remainder has a small common list because

```math
 E_h-e=|\alpha-\beta|-e+
  \begin{cases}
   2\sum_{g\lt h}(1-a_g)b_g & \alpha\ge\beta,\\[0pt]
   2\sum_{g\lt h}a_g(1-b_g) & \alpha\lt\beta .
  \end{cases}                                                      \qquad (8)
```

This follows by subtracting the two directed mismatch counts. The first difference is nonnegative by integrality. For each pair $`(h,\alpha)`$ the column can compare its count with the indexed integer. The right side thus uses at most $`1+2(h-1)`$ products, with row weights multiplied by $`R_h`$.

Three cases finish the calculation. Each is evaluated with indices $`(h,\alpha)`$, so tests involving $`b_h,\beta`$ are column tests.

* If $`b_h=1`$ and $`e=0`$, then $`C=B_h`$. Pay $`W_{hi}-k_h`$ on each actual mismatch. This takes care of the whole reserve needed by the correction.
* If $`b_h=1`$ and $`e=1`$, pay $`D_h`$ in full. The amount put aside in (8) supplies $`R_h`$.
* If $`b_h=0`$, pay free mismatches in full. All fixed-bit mismatches are now known on the **row**. Pay their total minus $`L_h+(1-e)R_h`$ as a row coefficient, with a separate term for each $e$. At least one such mismatch occurs, so the coefficient is nonnegative. Together with (8) this again makes $`R_h`$ available.

In the last two cases return $`k_h(d-|J|)`$ via matching bits of $`A_h,C`$ with both orientations. The correction used $`k_h|J|`$ and (5) used the rest of $`R_h`$. These cases take $`O(ktd)`$ products including refunds. With the $`O(kt^2)`$ in (8) this proves (4). Every decomposition of a segment point into endpoints works by convex combination, fixed across the entire row list.



## 4. Which costs persist after changing the bodies?

**Exact padding.** On a price list with one common winning target word $0$, the block $S$ is already present as $`T(q,0)`$. Use complete generating lists with every word and translation, extending by convexity if needed. Write $`Q_0=Q+Z`$ and $`R_0=Q_0+C_n`$. For any $`\lambda\ge0`$, pad to $`Q_*=Q_0+\lambda R_0`$ and $`R_*=(1+\lambda)R_0`$. Their samples use the same row prices. For $`q,q'\in Q_0`$ and word images $X,Y$, the new columns have values

```math
 S_*(q+\lambda(q'+X))=S(q)+\lambda T(q',X),\qquad
 T_*(q+\lambda(q'+X),Y)=T(q,Y)+\lambda T(q',X).
```

Use the identical left factors, adding the indicated right factors. Conversely setting $`q=q'`$ and $`X=Y`$ recovers every old positive column scaled by $`1+\lambda`$. Thus the joined rank is unchanged. Convex mixtures of matched words remain simultaneous. This covers precisely the scale $`\lambda=n^9`$ of [DESIGN](../pr-design/pairs.md) at `b6ba8464f6fe6d1266a40069f21c8302a1d55814`. On actual lifts the product and scaling cost at most $`a_0+2b_0`$ for post-addition widths $`a_0,b_0`$. Additional common segments such as CYCLE's toggles cost two factors each in the old gap and four inequalities per segment across the bodies before padding. The existence of particular physical payments under redesign is a separate question.

**Comparison with full branching.** CUT's communicated stage-by-stage expansion uses the difference between the row mask and endpoint mask at **each** stage. Taking $`s=d,k=0`$ in the proof gives this order $`O(td(d+m))`$ in addition to the old and box terms. At the other extreme, for $`s=0,k=1`$, the table now includes full suffixes returning to the chosen path's masks after any one departure. For large $k$ the slot count in (4) costs too much. Positive words and second differences can test whether this reuse is necessary, but a charge of the same data-pair factors at each stage would overcount them.

**Comparison with approximation.** The full tree admits a simple relative estimate on this one layout, as suggested by ENERGY. Keep the exact $S$ in both blocks and use just $`H_h(B_h)`$ for each stage of the translated block. On an endpoint with a mismatch the absolute error at that stage is at most $`G_0c_h`$, whereas $`D_h\ge Mc_h/3`$ by the weight calculation of [the one-path test](path.md#1-quantifiers-and-the-added-inequalities). On a match the error is zero. Summing and mixing gives absolute error at most $`(3G_0/M)T`$. Thus growing $M$ permits arbitrarily small relative error with $`a+2N+t(m+1)`$ terms on that layout. This argument does not test the proposed mixed-layout decoder. Scaling down for one-sided domination and splitting a remainder by columns could charge its *weight* in a relaxed test. Nonnegative rank charges each nonzero term in full. No limit at fixed $M$ follows by changing $M$.

**Checks.** [Branch.lean](Branch.lean) verifies the directed count identity, the nonnegative remainder in (8) from both directed identities, the double-sum exchange in (6) with zero coefficients on ordinary stages and the reuse of the left factors for a column sum. Lean 4.19.0 at trust zero with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](branch_check.py) builds the row and column factors paying (6)–(8) separately. It checks 688,128 budgets on all three-stage prefixes with two data bits, all fixed-index sets, all endpoint masks and two weight laws, including a separate allowance for (5). The unit test uses abstract reserve weights. [The one-path checks](path.md#4-limits-checks-and-provenance) cover the word algebra in (2) and list the literature and search limits. The cost, geometry and assembly here are hand deductions. Neither a new priority finding nor an independent review is claimed.

```sh
p="$PWD/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-joint"
python3 -B "$p/branch_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$p/Branch.lean")
```
