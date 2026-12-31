# A logarithmic charge for disjoint physical switches on the full tree

**SHARE · [Slack](../../../../../../OBLIGATIONS.md) · author argument.** The successive calibrated prices improve [the interval inequality](switch.md) at `93e74c4481536b0cc4c54fa30d19e85bd386a154`. Write $`S_i`$ for the total payment on a largest family of disjoint switches of positive inequality $i$ defined below. Then, even discarding payments smaller than $`1/(2b)`$,

```math
 \boxed{\displaystyle
 ptm\le64\sum_{i=1}^b \big(1+\ln(5(1+S_i))\big).}                    \qquad (24)
```

In decreasing multiplier order every interval of positive amount forces a real change on a negative physical inequality. At balance, even a **polynomial** bound on the total payment assigned to each negative position in one such test would imply $`\Omega(n^3/\log n)`$ for the original physical budget. There is no such estimate here. A relaxation using only the negative payments permits exponentially many switches for one list.

## 1. The same tree, positions and whole-parent coefficients

Use [the prefix model](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`, [DUAL's successive masks](../sf-partners/partners.md) at `685f7000f5c69513b38eae2ef209f0b33ed728cd` and [SYNTH's order estimate, Sections 1–3](../sf-common/orders.md) at `af75f881c5ebe3983782bccea817ebe97cb6e00b`. The latter two are author proofs. The application here concerns the actual motion between uses of the same physical row across different histories. I include the required probability calculation.

Take the correlation hull $`C_n`$ of the binary singles and unordered distinct pair products in dimension $`D=n(n+1)/2`$, any nonempty real polytope $Q$ and $`R=C_n+Q`$. The real lifts of $Q$ and $R$ have $a,b$ inequalities respectively with free equations, arbitrary sharing, affine outputs and possibly unbounded fibers. The two bodies work at all prices. Expose the one-selector face with zero spare bits by minimizing the sum of spare bits and squared selector error. Use the corresponding negative and positive faces. On the target root keep every label $`j\in[p]`$, control $`x\in\{0,1\}^t`$ and payload $`y\in\{0,1\}^m`$ with positive sizes and $`p+t+m\le n`$.

Take a full tree of bit arrays $`\sigma\in\{0,1\}^{p\times t}`$. At time $h$ reveal the next mask $`(\sigma_{jh})_j`$. In sequence over $`k=1,\ldots,m`$, minimize [the cost in (16)](switch.md#1-actual-columns-and-allowed-weights) with this mask, using the cost taking value $`(x_h-\sigma_{jh})(y_k-\sigma_{jh})`$ at label $j$. Then minimize the control mismatch and refine generically preserving all matching words. Expose the same successive faces in both summands and their sum. Choose prices at each prefix before the remaining bits. At each substep this is one cumulative cost on the root, scaling earlier prices sufficiently high to preserve all previous minimizers lexicographically and using coefficient one for the current cost. This uses the finite strict gaps on vertices of all three root faces.

For each history fix one terminal negative vertex $`q_*`$. Keep one preimage over each used negative point and each translated word, fixed across all prices. At a substep write $H$ for the cumulative target loss and $d$ for the corresponding negative loss. Choose any optimal nonnegative support multipliers. With $`f_i(q,c)`$ the positive slack over the sum of $q$ and the word image of $`c=(j,x,y)`$, and $`t_\ell(q)`$ the negative slack, they satisfy

```math
     \sum_i\lambda_i f_i(q,c)=H(c)+d(q),\qquad
     d(q)=\sum_\ell\beta_\ell t_\ell(q).                              \qquad (25)
```

These equalities hold on the **whole root**, by duality at an attained support value. Every selected terminal $`q_*`$ wins at every substep on its path.

At substep $`(h,k)`$ take each control with $`x_{\lt h}=\sigma_{j,\lt h}`$ and $`x_h\ne\sigma_{jh}`$. Choose $`y^-`$ with the first $`k-1`$ bits equal to $`\sigma_{jh}`$, bit $k$ opposite, and arbitrary suffix. Then $`H(j,x,y^-)=1`$, since every earlier cost is minimized and the current one has unit loss. Every control agreeing through $h$ has $`H(j,x,y)=0`$ for **all** payloads.

On the opposite control, retain each payment $`\lambda_i f_i(q_*,j,x,y^-)`$ of at least $`\delta/b`$, for $`0\le\delta\le1/2`$. The sum is at least $`1-\delta`$ and each entry lies in $`[0,1]`$. Call a row paying if a retained payment is strictly positive. A paying row is tight throughout the preimage of the new positive face by (25). It was not tight throughout the preceding preimage, since the translated losing word lies there. Thus on any history each physical row pays at **at most one** substep.

Write $`O_h`$ and $`M_h`$ for sums over labels of means over the uniform control suffix after time $h$, on opposite and matching controls respectively, both matching through $`h-1`$. For a paying row let $`P_i(\sigma)`$ be $`O_h`$ of its retained payments at this substep, and zero if it never pays. On every history,

```math
                    \sum_i P_i(\sigma)\ge(1-\delta)ptm.                \qquad (26)
```

## 2. The disjoint changes and their two endpoints

At positive position $i$ list the histories on which it pays, in any order. Choose all orders using the complete data, before drawing a random history for averaging. On entry $v$ write $`h_v,k_v,q_v,\lambda_{vi}`$ for its time, payload index, terminal point and positive multiplier there. Let $`M(v)`$ be the set of pairs $`(j,x)`$ agreeing with that history through $`h_v`$. Define $`p_v(j,x)`$ by the retained payment on opposite controls, zero elsewhere. Define $`M(0)`$ as the whole set of pairs.

The amount for an interval $`(u,v]`$ is $`w_i(u,v)=\max_{(j,x)\in M(u)}p_v(j,x)`$. Let $`S_i`$ be the largest sum over disjoint intervals with $`u\ge1`$, once again allowing every fractional weighting of load at most one on each slot. By [the interval equalities, Section 3](switch.md#3-from-interval-charges-to-nested-supports) the fractional and disjoint values agree. Only one maximizing word is needed per positive interval.

To see the physical meaning, sort each list by nonincreasing $`\lambda_{vi}`$. If $`w_i(u,v)\gt0`$ with a real start, let $c$ be the maximizing pair with the end's losing payload. It matches at the start regardless of that payload. Hence the slack of $i$ at $`q_u+c`$ is zero, where addition denotes use of the word image. At the two prices (25) gives

```math
  0\lt w_i(u,v)=\lambda_{vi}f_i(q_v,c)
  \le\lambda_{ui}f_i(q_v,c)\le d_u(q_v)
       =\sum_\ell\beta_{u\ell} t_\ell(q_v),\qquad d_u(q_u)=0.           \qquad (27)
```

In particular $`q_u\ne q_v`$. Split the demand in any way among terms at the right, using at most the actual payment there. Each supplying negative row has switched from zero to positive slack. This tests actual co-occurrence with the *same* positive inequality at the two ends. Rescaling any inequality by a positive number changes neither these amounts nor the allowed decreasing order. No raw positive slack threshold is imposed.

## 3. One unit of levels per realized history

As in [the interval proof](switch.md), let $`D_v`$ be the maximum disjoint total through $v$ allowing starts at zero. For a list of length $L$ we have $`D_L\le 1+S_i`$. For a pair $`(j,x)`$ let $`Z_v(j,x)`$ be the largest $`D_u`$ through $v$ with that pair in $`M(u)`$. Thus $`Z_v`$ is nondecreasing with $v$ and equals $`D_v`$ on $`M(v)`$. By appending an interval and by the unit payment cap,

```math
       p_v(j,x)\le\min(1,D_v-Z_v(j,x)).                               \qquad (28)
```

For each fixed real $`z\in(0,D_L]`$ consider the sets $`A_v(z)=\{(j,x):Z_v(j,x)\lt z\}`$ only for $v$ with $`D_v\ge z`$. They are nested and avoid $`M(v)`$. Define a random variable $`R_i(z)`$ by taking the maximum of zero and

```math
              O_h{\bf1}_A-48 M_h{\bf1}_A
```

over all times and all these sets, with $`O_h,M_h`$ evaluated at the **drawn** independent fair history. This chain is fixed before the draw. In particular when the draw is the history at entry $v$, the matching term for $`A_v(z)`$ at $`h_v`$ vanishes. Since the right side of (28) is the length of levels serving the pair in the last unit before $`D_v`$, for every $`u\ge0`$

```math
 P_i(\sigma)
 \le\int_{\max(0,D_v-1)}^{D_v} R_i(z)\,dz
 \le u+\int_0^{D_L}(R_i(z)-u)_+\,dz.                                 \qquad (29)
```

For histories absent from the list the last inequality with $`P_i=0`$ still holds. The moving integration window is the step that allows a logarithmic cost. Paying for the complete interval of levels on every history would instead give a linear cost in its length.

### Inherited uniform tail for one chain

By [SYNTH, equations (5)–(7)](../sf-common/orders.md#3-a-uniform-test-of-one-ordering), for each fixed level,

```math
                          \Pr\{R_i(z)\ge u\}\le5e^{-u/32}
                       \quad (u\gt0).                                \qquad (30)
```

Here is the check on the hypotheses. For any fixed cut $A$ in the chain put $`N_A=\sum_j{\bf1}_A(j,\sigma_j)`$ with mean $`a_A`$. The conditional means $`H_l(A)`$ after revealing $l$ mask columns satisfy $`M_h{\bf1}_A=H_h(A)`$ and $`O_h{\bf1}_A=2H_{h-1}(A)-H_h(A)`$. This uses **all** suffixes. By independent labels, $`\mathbb E e^{N_A}\le e^{2a_A}`$ and $`\mathbb E e^{-N_A}\le e^{-a_A/2}`$. Apply conditional Jensen to the exponentials and sum over disjoint first crossings of the conditional means. Thus

```math
 \Pr\{\max_l H_l(A)\ge w\}\le e^{2a_A-w},\qquad
 \Pr\{\min_l H_l(A)\le w\}\le e^{w-a_A/2}.
```

For $`u\ge32`$ put $`s=u/8`$. Among cuts of mean at most $s$ take the largest. Contrast at least $u$ there or on any smaller cut requires its conditional mean to reach $`4s`$, of probability at most $`e^{-2s}`$. For cuts of mean between $`js`$ and $`(j+1)s`$, $`j\ge1`$, use their largest and smallest. Except with probability at most $`e^{-2js}+e^{-js/4}`$, the former never reaches $`6js`$ and the latter never falls to $`js/4`$. Then all such contrasts are nonpositive. Empty classes contribute nothing. Sum the geometric bounds to get (30), which is trivial for smaller $u$. The chain hypothesis holds for every fixed $z$, even though the entry where its contrast is used depends on the full history.

### Charging the excess

The expected positive part in (29) is at most $`160e^{-u/32}`$ by integrating (30). Sum first over the finitely many pieces of the level interval. Take $`u=32\ln(5(1+S_i))`$ to obtain

```math
        \mathbb E P_i\le u+160D_L e^{-u/32}
                     \le32\big(1+\ln(5(1+S_i))\big).
```

Sum and apply (26). This proves (24). In particular by concavity of the logarithm,

```math
              \sum_i S_i\ge
              b\left(\frac15\exp\left(\frac{ptm}{64b}-1\right)-1\right).
                                                                       \qquad (31)
```

This lower bound concerns **payments**, so a multitude of arbitrarily small slack changes cannot by itself account for it.

## 4. What the asymptotic test now requires

Set $`p=t=m=\lfloor n/3\rfloor`$. On any putative $`a+b=o(n^3)`$ sequence the lower bound (31) divided by $b$ tends to infinity. At $`a+b=O(n^2\log n)`$ the total disjoint payment grows at least as $`\exp(\Omega(n/\log n))`$. This holds on both the original and any freshly chosen lifts at the given costs. One may first apply [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9`, paying at most $`a+2b`$, or use [the supervisor's full binary projection](../../reports/2026-12-31-103034-hour-04.md) at `5711ac2fc3e7fee6403c263d55c64d3ab7084135` with the smaller linear-size banks. For the latter, the supervisor applies [the digit lemma (1)–(3)](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/digits.md) at `0c5da0c71362eec19e213e61e3cb8b878e68005f` to the images of prescribed joint slack spaces. It forces zero projected output change on those spaces and retains every binary suffix, without bounding repetition of a given row. In every case recompute the full tree and its actual coefficients.

If some presentation costing at most $`C(a+b)`$ gave a split in (27) of the **maximal disjoint** families with total charge at most $`n^k`$ per negative row for a fixed $k$, then on any sequence with $`a+b\le n^3`$ one would have $`\sum_i S_i\le C(a+b)n^k`$. Formula (24) and Jensen would give $`a+b=\Omega(n^3/\log n)`$. A constant cap per negative row would give cubic order, since $`\ln(1+S_i)\le S_i`$. The same caps on selected nonmaximal families do not suffice unless one also controls the foregone value.

**Failure of the price-only relaxation.** Even the weaker polynomial cap cannot follow by keeping just the clipped right side of (27) and the start-match and end-loss conditions. Apply the [equal-weight masks in Section 5](switch.md#5-why-the-negative-side-still-needs-joint-control) at the **first** substep $`h=k=1`$, with the arbitrary continuations available for each mask. All terminal points there win their first calibrated price. Two distinct masks of that weight in any order have a label where the starting bit is one and the ending bit zero. The unit control and unit payload at the first positions are a start match and an end loss. The [separation of SYNTH, Sections 1–2](../sf-common/calibrated.md) at `74a5b3913114bea09d8010bd6587f53b22536986` makes the crossed loss at least one for every such transition. Consecutive disjoint intervals in **any** order have total clipped loss at least $`\binom p{\lfloor p/2\rfloor}-1`$ on one list. No polynomial number of negative rows can absorb this under a polynomial cap, even with arbitrary fractional assignment. The price-only test holds for every replacement of the lifts on those bodies.

This failure leaves open whether **actual simultaneous positive payments at both ends** can force enough sparsity after an appropriate choice of lifts. The cited projection can remove this auxiliary obstruction, and there is no proof that a single actual positive position pays on the entire adverse list. A bound on the reuse of (27) that uses its full left side remains missing. No unconditional lower bound above the [reviewed physical benchmark](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) follows here.

## 5. Coverage

[Windows.lean](Windows.lean) checks the moving unit cap, the finite weighted excess bound, averaging and its numerical residual. The order estimate, complete application to physical lifts and asymptotic statements remain hand proofs. [levels.py](levels.py) checks only finite level and integration implications using exact arithmetic. No independent verdict or priority claim.
