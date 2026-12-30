# Moving the mixed prices off all winning fibers at once

**BRIDGE · author candidate for [signed](../../../../../../OBLIGATIONS.md).** Take [the sprint experiment](../../../../SPRINT.md), with $`p,m\ge1`$, $`n=p+2m`$, $`D=n(n+1)/2`$, $`d=m^2`$. Keep a single acyclic graph, deterministic real affine operations of either sign, arbitrary depth, free wires and one charge per physical binary maximum. Everything constructed below is homogeneous. The searches and checks are recorded in [evidence](evidence.md).

## 1. Decision and scope

The mixed-face conditions alone do **not** transfer the [outer inequality lower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) to the number of distinct signed comparisons contributing on the mixed directions. The comparison concerns the proposed order even independently of the status of that lower bound.

1. In the displayed price space there is one graph with $`O(n^{2.372})`$ maxima giving a **lower estimate** of $`h_P`$ everywhere. It agrees exactly on open neighborhoods of **every** test and every positive scaling, including all adjacent competitions and ties. It also agrees on open sets exposing each binary word separately. No supplied graph is used. At $`p=m`$ this cost is $`O(D^{1.186})`$, little-oh of $`D^{5/4}/\sqrt{\log D}`$. The estimate need not be convex globally.
2. Given **any** exact graph of cost $G$ for $`h_{C_n}`$ on all real prices, there is an all-price exact graph costing $`G+O(n^{2.372})`$. The same holds for $`h_P`$. At every sufficiently near whole-face reference, **all** gaps inside the supplied graph have zero slopes along every mixed test direction (3) below. Thus for arbitrary fixed earlier atom executions, even chosen after redesign, at most $`O(n^{2.372})`$ physical columns survive the nonzero mixed slope test, over the **union** of these references. One full copy remains charged. The construction works in ambient dimension $D$ even with nonzero prices inside the banks.
3. For either construction there are open sets giving one execution per word fixed before the tests such that at every such common reference at most $`d+1+4pm`$ columns have both nonzero switched coefficient somewhere and nonzero mixed slope. Just $`d+1`$ shared gates carry the full rank $d$ modulo affine functions **on every label**, after signed summation. They can all incur nonzero payments on winners of every label at once. Section 5 gives the coefficients, before multiplication by the common slopes.

The size estimates use the published matrix multiplication exponent as specified in §3. None of these statements bounds $G$ from above in terms of $n$. An unrestricted lower bound can charge work elsewhere or use properties of the entire support, including convexity away from the tests. The projected graph alone supplies no body $K$ or Minkowski identity.

## 2. One certificate for all the labels

Use $`a_j`$ on selectors, $`t_{ij}`$ on selector pairs, $`b_j^X,b_j^Y`$ on selector-bank pairs, and $Z$ on mixed products. Include all bank singles and any within-bank prices in the remaining vector $l$. Write $`[z]_+=\max(z,0)`$. At scale $k$ the test has selector pairs $`-2k`$, $`l=Z=0`$, $`b_j^{B_j}=k(2q_j-1)`$, the opposite vector zero and $`a_j=k(1-\sum_i q_{ji})`$. Its score is $`k(1-L)`$.

From the actual input take $k$ to be the maximum absolute selector-bank price. Define

```math
\begin{aligned}
 e_j &= \left|a_j-k+\sum_{B,i}[(b_j^B)_i]_+\right|\space
 +\min_{B\in\{X,Y\}}\left(\sum_i\left|\left|(b_j^B)_i\right|-k\right|+\|b_j^{\bar B}\|_1\right),\\[0pt]
 E &= \max\left(\max_j e_j,\ \max_{i\lt j}|t_{ij}+2k|,\ \|l\|_1+\|Z\|_1\right),\\[0pt]
 P_0 &= k-16E,\qquad U=[P_0]_+,\qquad\space
 R_{ab}=[Z_{ab}+U]_+-[Z_{ab}-U]_+-U .
\end{aligned}\qquad (1)
```

An empty pair maximum contributes zero. The bar indicates the opposite bank. This costs $`O(D)`$ comparisons and $R$ is the entrywise clipping to $`[-U,U]`$.

For $`P_0\gt 0`$ each label has a unique side attaining the minimum. All its prices have absolute value at least $`k-E`$, the opposite prices at most $E$. Let $`q_j`$ record the positive signs on that side. Make two $`p\times m`$ bit matrices $`Q^X,Q^Y`$ with row $`q_j`$ on the chosen side and zero on the other. Apply the simultaneous change

```math
 Z'=Z-R,\qquad (b^Y)'=b^Y+Q^X R,\qquad (b^X)'=b^X+Q^Y R^\top .       \qquad (2)
```

All other fields are unchanged. For $`P_0\le0`$ use the identity. Section 3 realizes this rule continuously, including at $`U=0`$.

**Why all optima survive.** Compare to the encoded test at scale $k$ when $`P_0\gt 0`$. At each label the total deviation of the two private vectors is at most the minimum term in $`e_j`$. The error in the selector price is at most $`e_j`$ by the Lipschitz inequality for positive parts. More precisely, for a binary word the **combined** error of that selector and its two private vectors is at most $`e_j`$. After extracting the first term's signed residual, each remaining bit $u$ pays the difference of $`z u-[z]_+`$ between actual and ideal entries, a function with slopes in $`[-1,1]`$.

The mixed remainder has sum norm at most $`\|Z\|_1`$, and corrections to one label cost at most $`\|R\|_1\le E`$. With $r$ active selectors, for either input the score differs from ideal by at most $`(1+2r+r(r-1)/2)E`$. Every intended word has score at least $`k-3E`$. A wrong one-selector word scores at most $`3E`$. For $`r=0`$ or $`r\ge2`$ the ideal upper bound $`k(1-(r-1)^2)`$ suffices, since $`1+2r+r(r-1)/2+3\le9(r-1)^2`$. Thus only intended words can win. Their scores are unchanged individually by (2) since the fixed bank is $`q_j`$. This proves equality of support values **and of winning sets**, including ties and their convex hulls. No inexact rounding of an optimum occurs.

The open region $`P_0\gt \|Z\|_\infty`$ contains every positive test ray. Here $`R=Z`$. In projected coordinates (2) leaves independent free bits in each mode. All $p$ modes can tie, and the argument allows independent small changes to all offsets, private vectors and dense mixed prices. For example add arbitrary small mixed prices and compensate as in (3). Then independently move every free private price and each offset by arbitrarily small amounts, giving $p$ simultaneously close scores with arbitrary free choices. The scores can all remain exactly equal by adjusting the offsets. There is no gap to a required next mode.

**First test.** With $`p=2,m=1`$ and the prescribed $`X=0,Y=1`$ choices the mixed entries are $`0,0,0,1`$. The reading $`XY-s_2 X`$ is zero on each of them and hence on the full convex hull. Falsifying $`XY`$ on the first selector's $`(0,1)`$ gives one, although $`L=0`$. The open equality above tests both signs of this reading. More generally equality in a neighborhood identifies the whole face by directional derivatives, since the one-sided derivative of a finite maximum is the support of its maximizing points.

## 3. Paying for two matrix products with binary maxima

Compute the flag for private entry $z$ as $`[4z-2k]_+-[4z-2k-U]_+`$. Where $`P_0\gt 0`$, it is $U$ exactly on positive fixed entries, zero elsewhere. Where $`P_0\le0`$ all flags and all of $R$ vanish. In particular **no fractional row** can contaminate a different row. Selecting valid labels independently would lose this property.

Here is the exact cost argument for a bit matrix coded at level $U$ times a real matrix bounded entrywise by $U$. Pad to order $`b^h`$ with $`h=\lceil\log_b n\rceil`$. Fix any order $`b\ge2`$ with an exact real bilinear rank $`r_0`$ decomposition and $`\log_b r_0\lt 2.372`$. Such a fixed choice follows from Alman et al., [SODA 2025](https://doi.org/10.1137/1.9781611978322.63), [v2 §1 and §§3.1–3.4](https://arxiv.org/pdf/2404.16349v2#page=11), using $`\omega\lt 2.371339`$ and the asymptotic rank characterization over the reals. This is the only external quantitative premise. More generally the argument works for any exponent strictly above the real matrix multiplication exponent.

Take the tensor power of the fixed decomposition. Each of $`r_0^h`$ leaves uses one linear combination of bits times a linear combination $v$ of real entries. If the first factors at base order use $s$ distinct coefficients, every nonzero coefficient on the bit side of a leaf is a product of $h$ of them. Group by multiplicities. There are at most $`(h+1)^s`$ groups, even for irrational base constants. Each group needs only its unweighted count $N$ of set bits times $v$, followed by free scaling. The coded count $`NU`$ is a free sum. No decomposition height or rational bit bound is needed.

Start with $`z=NU`$ and descend through binary weights $w$ from the largest power of two at most $`b^{2h}`$ to one. The flag $`f=[z-(w-1)U]_+-[z-wU]_+`$ equals $U$ precisely when the remaining count is at least $w$ for positive $U$. Subtract $`wf`$ and continue. Choose $`L_0`$ strictly above the sum norm of the coefficients giving $v$. With $`c=L_0(2f-U)`$ the read $`[v+c]_+-[c]_+`$ is respectively $v$ or zero on set and unset bits. Sum with weights $w$. The whole evaluation is zero when $`U=0`$, without division. Including recombination, each product uses at most $`4r_0^h(h+1)^s(1+\lfloor 2h\log_2 b\rfloor)`$ maxima. Fixed polylogarithms fit in the strict exponent slack.

Finally, for **each** scalar correction $v$ produced by (2), use a separate pair of physical hinges giving $`[v+M P_0]_+-[M P_0]_+`$ with $`M=m+1`$. Since $`|v|\le mU`$, both bits are strictly on for $`P_0\gt 0`$ and strictly off for $`P_0\lt 0`$. This last mask is redundant for values and useful for signed coefficients. It costs $`4pm`$ maxima. With (1), flags and clipping, this proves the asserted total overhead.

## 4. Two ways to finish the graph

**Global.** Send the transformed price to one unmodified supplied graph. Section 2 proves the all-price result. For uniform bounded absolute error on all real inputs, first scale each input by a positive factor and divide the output by that factor. Letting the factor tend to infinity removes biases gate by gate and leaves exact support with the same count. All branch statements in this case concern that homogeneous graph.

**Projected control.** Instead use the following $`O(D)`$ inner graph on displayed prices after transformation. Suppress primes. Write $`\lambda_i`$ for all single prices, $`w_{ik}`$ for retained pair prices and $`\ell_i(u)=[\lambda_i]_+-\lambda_i u`$. Return the maximum of

```math
\begin{aligned}
 B &= \max_j\left(a_j+\sum_{B'\in\{X,Y\},i}[\lambda_{B'_i}+(b_j^{B'})_i]_+\right)-2\|Z\|_1,\\[0pt]
 F &= \sum_i[\lambda_i]_+\space
   +\sum_{ik}\min_{u,v\in\{0,1\}}\big(\ell_i(u)+\ell_k(v)+w_{ik}uv\big).
\end{aligned}
```

For $B$ take the best one-selector word at zero mixed prices and lose at most $`\|Z\|_1`$ on restoring them. For $F$ upper-bound each minimum by the cost at the signs of the singles, where both losses vanish. Thus both are lower estimates. In the open region of §2 the transformed mixed price is zero and $B$ is exact. When every absolute single strictly exceeds the sum of absolute pair prices, $F$ is exact. Each pair's minimum uses the sign choices, and any different word loses more on singles than it can gain. These prices satisfy $`P_0\lt0`$ by the bank singles. This supplies exposing neighborhoods for **all** words.

A convex lower estimate agreeing there would equal support everywhere by the supporting hyperplanes on those neighborhoods. With two selectors and one bit per bank, take all singles zero and only $`Z=1`$. Then (2) is inactive, $`B=-2`$, $`F=0`$ and true support is one. Thus the cheap graph does fail global convexity.

## 5. The actual switched coefficients

Use the [common-price argument, §§1–2](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-183002-common-price.md) at `827691fd793cdbde2a5b3d68d71a8fad996d5f1d`. Choose one generic execution per word in advance. At a test choose **one** generic reference near its center, within the space of prices constant on the entire face, still exposing exactly that face. Use coherent neighboring branches at ties. The space contains the price vectors given in score notation by

```math
 A_{ab}=X_aY_b-\sum_{j:B_j=X}q_{ja}s_jY_b-\sum_{j:B_j=Y}q_{jb}s_jX_a .       \qquad (3)
```

Write the graph in hinge form $`g=Ww_{\rm in}+Nh`$, $`h=[g]_+`$, with $N$ strictly lower triangular. Let $o$ be the final hinge weights in addition to any direct path. For atom $c$ use its bits $u$ and compute **net** loads $`a=o+N^\top\mathrm{diag}(u)a`$ first. For reference bits $t$, gap slopes $`S_i(t)`$ and $`A=\sum z_{ab} A_{ab}`$ the identity is

```math
 c\cdot A=\sum_{i:g_i\ne0} F_i(c)\,S_i(t)A,\qquad F_i(c)=(u_i-t_i)a_i .       \qquad (4)
```

Indeed the hinge derivative difference satisfies $`r=\mathrm{diag}(u-t)S(t)A+\mathrm{diag}(u)Nr`$. Multiply by the adjoints. The reference output derivative on any coherent refinement is zero on (3). Avoid kernels of all formal gap forms nonzero on the whole-face price space, a finite exclusion there, so tied gaps have zero slope on (3). Homogeneity gives the analogous scalar cancellation at the reference price for every winner.

**Every earlier execution.** Throughout an open neighborhood of the reference the decoded sides and words are fixed, $`R=Z`$ and (2) is linear. The derivative of the entire transformed price on $A$ is zero. Each private correction cancels the corresponding private part of (3). Hence every inner gap, even on a coherent neighboring branch, has zero slope there. This proves statement 2 for arbitrary earlier probes, including dense competing probes on these neighborhoods. The conclusion concerns slopes on (3). Other scalar payments may remain.

**Explicit executions.** For each word with only selector $j$ on and bank contents $`x,y`$, take generic strong singles as in §4 with all mixed prices strictly negative. Now $`P_0\lt0`$, both mask hinges are off and the derivative arriving at the transformed input is exactly the word. This holds for either inner graph. Write $`h_0`$ for the reference slope of $`P_0`$ along $A$, $`V_{li}`$ for a correction to a private field, $`\dot V_{li}`$ for its reference slope and $`c_{li}`$ for the corresponding selector-bank product. The table gives all possibly contributing columns of (4).

| Physical gap | Probe load $`a_i`$ | Probe bit | Reference bit | Net coefficient $`F_i`$ | Reference slope |
|---|---|---|---|---|---|
| $`Z_{ab}+U`$ | $`-x_a y_b`$ | 0 | 1 | $`x_a y_b`$ | $`z_{ab}+h_0`$ |
| $`P_0`$ giving $U$ | $`\sum_{ab}x_a y_b`$ | 0 | 1 | $`-\sum_{ab}x_a y_b`$ | $`h_0`$ |
| $`V_{li}+M P_0`$ | $`c_{li}`$ | 0 | 1 | $`-c_{li}`$ | $`\dot V_{li}+M h_0`$ |
| $`M P_0`$ in that mask | $`-c_{li}`$ | 0 | 1 | $`c_{li}`$ | $`M h_0`$ |

Both mask bits being off cuts all paths into both products and flag computations. The clip load is $`-x_a y_b`$ through $`Z'=Z-R`$. Both clip bits are off at the probe, so the bypass $`-U`$ gives the indicated total load on $U$. The other clip gap $`Z_{ab}-U`$ is also off at the reference. No load reaches the calculation of $`P_0`$ through the inactive scale or mask hinges at the probe.

Summing the first two rows gives $`\sum x_a y_b z_{ab}`$ on every label. Subtracting the private corrections via the last two gives exactly (3). The feature matrix in the table before applying slopes has rank at most $`d+2pm`$, since the scale column is a sum and each mask pair is opposite. After summation the product part has rank $d$ modulo affine functions, by one mixed binary difference per pair of bit positions. The private terms are affine on each label.

At the reference price itself the same table, with $`z=Z`$, $`h_0=P_0`$ and $`\dot V=V`$, sums to zero on every winner. Even the inner terms sum to zero there since the transformed price preserves winners. For $`q_j`$ all ones with both orientations represented, every label has the all-ones bank pair among its winners. All $`d+1`$ clip and scale gates in the table have nonzero payments there at once. On (3) the derivative of $k$ is zero since it is attained on fixed fields, and each coordinate of the derivative of $E$ is integral by (1) on a coherent branch. Thus a coordinate unit cannot be canceled by the derivative of $U$. One may ensure nonzero scale derivative too by adding a small positive multiple of every (3). Then $`\|Z\|_1`$ grows on this ray, $k$ stays fixed and $E$ grows linearly from zero. The strict positivity of this directional slope persists on sufficiently nearby generic face prices by finiteness of the linear pieces active at that point.

**Boundary of the obstruction.** The zero mixed slopes of the supplied copy leave its entire cost to be explained. Even an all-price representation can hide this cost from the proposed count. For adversarial earlier executions statement 2 still applies without assuming the table of statement 3. A stronger test could charge the work needed to form the changes of private scores or force a cost where several private rows are ambiguous and the joint certificate switches off. The unrestricted counting bound remains unchanged.
