# Two reverse prices for arbitrary correction

**Receiving comparison for SHIFT.** Start with [SHIFT's transport, equation (1)](https://github.com/amcnamara/research-complexity/blob/419a3888fa77884fb79a5a0592cc85f4a5811c9e/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-gram/transport.md) at `419a3888fa77884fb79a5a0592cc85f4a5811c9e`. Take a nonconstant predicate on $N$ bits, the full accepting and rejecting sets and ordinary Hamming matrix $H$ on that cut. There are $L\ge1$ binary-linear letters $`P_i`$ with alphabets of sizes $`q_i=2^{d_i}`$. Write $P$ for their tuple, $`D=\sum_i q_i`$ and

```math
 K(x,y)=L^{-1}\sum_i[P_i x\ne P_i y].
```

The given product is $`H-\epsilon K`$ with $`0\lt\epsilon\le1`$. Adding a product for $`\epsilon(K-\delta J)`$ achieves final shift $`\epsilon\delta`$. Denote the exact real nonnegative ranks of $`K-\delta J`$ and $`H-\eta J`$ by $`A_\delta`$ and $`R_\eta`$ respectively, and their minima over positive admissible shifts by $A$ and $R$. If a tuple mixes answers, a zero of $K$ makes $A$ infinite. Hence assume all fibers respect the answer.

For each $`0\lt\eta\le1`$ start from any exact product of width $r$ for $`H-\eta J`$. No circuit for the predicate is required. Write

```math
 k=\lfloor\log_2(2L)\rfloor,\qquad
 S=\prod_{b=1}^{k-1}(1+2^b),\qquad T=NS.
```

| Reverse map | Additional terms beyond $r$ | Shift $\delta$ for $K$ |
|---|---|---|
| SHIFT (1) | $`N(D+4(L-1))`$ | $`\eta/(LN)`$ |
| Collect by letter | $`D+4N(L-1)`$ | $`\eta/(LN)`$ |
| Supervisor's simultaneous digits | $`4(D+Nk)`$ | $`\eta/(2LT)`$ |
| Center the letter scores | $`2D+4Nk`$ | $`\eta/(LT)`$ |

In particular

```math
 A\le R+\min\{D+4N(L-1),\ 2D+4Nk\}. \qquad (5)
```

The minimum in (5) is over **two distinct shift guarantees**. For bounded alphabets the latter overhead is $`O(L+N\log(2L))`$. It loses $`S=2^{O(\log^2(2L))}`$ relative to the first two shifts. For large $D$ the second row can be preferable on both counts. The first row's shift survives unchanged in the second. At $`L=1`$, $`S=1`$ and the second row needs only $D$ extra terms.

## Original shift

Use SHIFT's linear section of $P$ on its image, extended linearly to the ambient product by completing a basis. For tuple $a$ write the representative as

```math
 z(a)=p_1(a_1)\oplus\cdots\oplus p_L(a_L),
 \qquad p_i(a_i)\in\{0,1\}^N .
```

Each $`p_i`$ is the restriction of the extended section to just that coordinate. For $`a=Px`$ the representative remains in the fiber. Selecting the original product's rows and columns with repetition therefore gives $`h(z(a),z(a'))-\eta`$ at width $r$ for every pair of opposite answers. Here $h$ denotes distance on words.

For each letter the **sum** of its $N$ local slacks is

```math
 N[u\ne v]-h(p_i(u),p_i(v)).
```

This is a nonnegative matrix indexed only by two letters. Fix the row letter and put the entire corresponding row on the other side, costing $`q_i`$ terms. The individual coordinate slacks in SHIFT's construction are thereby paid together. Merge the $L$ words successively by coordinatewise XOR. The two incoming bit disagreements minus the outgoing one equal twice the product of the incoming disagreements. Fixing the two row bits costs four terms per merge and coordinate. Summing cancels all intermediate distances, leaving

```math
 LN K-h(z(a),z(a')).
```

Add the selected exact product and divide by $LN$. This proves the second row at the original shift.

## Simultaneous digit extraction

One-hot encode the letters as $D$ bits. For $`1\le j\le N`$ put $`m_j=\sum_i p_{ji}(a_i)`$, where $`p_{ji}`$ is coordinate $j$ of the letter map. This sum is a linear form in the indicators. From most significant bit down to zero compute

```math
 \ell_{jb}=m_j-\sum_{t\gt b}2^t u_{jt},\qquad
 u_{jb}=[\ell_{jb}\ge2^b]\qquad (0\le b\lt k).
```

On valid words $`0\le m_j\le L\lt 2^k`$. At step $b$ the score is the remainder after removing higher digits, hence $`u_{j0}=z_j(a)`$. Use endpoints $`2^b-1,2^b`$ even if the digit is constant on the image. The inequality on an empty class is vacuous. The $N$ parallel chains have depth $k$ and $Nk$ gates. The coefficients are integers of magnitude at most $L$, with at most $`NkD+Nk(k-1)/2`$ wires. The factor count charges a gate once independent of those wires.

Apply the [gate calculation](gates.md#cancellation-and-factors) with **one unit at each** low digit. In its notation, replace the single output indicator by $`r_{jb}=[b=0]`$. The cancellation (3) uses no assumption on that choice, and the subtracted amount in (4) becomes the sum of the output disagreements, exactly $`h(z(a),z(a'))`$. Output orientations may now vary on the cut, so reserve four terms for every gate. In order from low bits to high the multipliers in each chain are

```math
 \lambda_0=1,\qquad \lambda_b=2^b\sum_{t\lt b}\lambda_t\quad(b\ge1).
```

Each higher digit enters every lower digit once with weight $`-2^b`$. Thus $`\sum_b\lambda_b=S`$ by induction. Every indicator enters a subset of the digit gates with unit weight. Its outgoing budget is at most $T$. The one-hot Hamming distance equals $2LK$, so the ordinary input construction yields a product for $`2LTK-h(z(a),z(a'))`$ with at most $`4(D+Nk)`$ terms. Adding the selected product and dividing by $2LT$ gives the third row.

## Using the one-hot constraint

Keep all gate scores unchanged. At input letter $i$ and possible value $v$ use the adjusted score

```math
 F_{iv}(a)=\frac T2 [a_i=v]-
 \sum_{j,b}\lambda_b p_{ji}(v)(u_{jb}(a)-1/2).
```

At the actual letter value this score is maximal among the $`q_i`$ scores. Indeed any other value loses $`T/2`$ in the first term and can gain at most $`\sum_{j,b}\lambda_b/2=T/2`$ in the second, since the coefficients before scaling are bits. The constant centers disappear in differences, so (3) holds with input multiplier $`T/2`$. The input contribution of this whole letter is

```math
 \big(F_{i,a_i}(a)-F_{i,a'_i}(a)\big)
 +\big(F_{i,a'_i}(a')-F_{i,a_i}(a')\big).
```

Each bracket is nonnegative. Split the first by the column letter and the second by the row letter. This uses at most $`2q_i`$ products. Together with the $Nk$ gates the sum is $`LTK-h(z(a),z(a'))`$. Add the same restricted product and divide by $LT$. This proves the last row. The construction even works before restricting to opposite answers for the residual with the decoded distance subtracted.

All new entries before the final rescaling are integers or half-integers of magnitude $`O(LT)`$ for the digit maps. The new coefficients and rescaling take $`O(\log(2N)+\log^2(2L))`$ bits. The collected original map needs only $`O(\log(2NL))`$ bits. The initial exact real factors keep their own precision requirements. Any independent scaling by $\epsilon$ incurs its own cost.

## Attribution and use

SHIFT supplied the fiber transport and the original shift. The supervisor proposed the simultaneous extraction, the backward digit weights and the third row. Grouping the coordinate slacks at the original shift and centering the reverse letter scores give the second and fourth rows here. The supervisor also checked the centering. The recipient's prior was to compare the cost of arbitrary correction after decoding with the stricter moment criterion. SHIFT conditionally adopted the alternate price upon verification for **unrestricted correction only**, keeping the larger shift separately. Changing factors leaves the letter second moments unchanged. These inequalities give no strict norm gap when the moment hulls intersect.

The derivation checks the proposed price by hand, including normalization and constant decoded bits. The supervisor reported finite controls including a constant output. Those runs and the recipient's tests are separate from the [Lean calculation](Threshold.lean), which covers the finite signed sum and the single-unit identity. An independent review of (5) remains open. No verdict about the moment criterion is needed here.
