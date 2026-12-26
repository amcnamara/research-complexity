# Nearly optimal independent witnesses can require new inputs

Fix any nonconstant total increasing $h$ on $m$ bits, with $`s=S_1(h)`$, $`M=S_0(h)`$, $`d=m+1`$. Use the [binary gate prices](rank.md#model-and-estimate) and the [independent objective](product.md). This construction separates what can be done by reweighting one support from what can be done by changing it. All tests may be redesigned without restriction.

## A total function with extra coordinates

Let $`L=2^k`$ be the smallest power of two at least $`2^{24}d^5(M+1)`$. Use $k$ pairs of raw tag bits. Valid tags are the $L$ strings with one high bit per pair. They supply both literals of a $k$-bit string. Put $A$ equal to the OR of the pairwise ANDs, and $B$ equal to the AND of the pairwise ORs. Use the total increasing target

```math
H(x,t)=A(t)\lor (B(t)\land h(x)). \qquad (5)
```

The new raw length $`n=m+2k`$ is at most $`52d`$ since $`M\le2(2^m-1)`$. Every tag coordinate matters. Fixing a valid tag recovers $h$. For $`j=0,1`$ the exact sizes satisfy $`S_j(h)\le S_j(H)\le S_j(h)+4k`$. Write $`a=S_1(H)+1`$. All prices here use this base charge, including for tests on $x$ alone unless stated otherwise.

Let $Y$ be the minimal winners of $h$ and $Z$ its maximal losers. Take a pair of independent distributions $`\mu,\nu`$ minimizing the maximum of $`g(p,q)/c(P)`$ for $h$ on $`Y,Z`$, with $`g(p,q)=2-(2-p)(1+q)`$. Write $J$ for that minimum. The best independent value $`J_H`$ for the whole target satisfies

```math
J/(1+4k/a)\le J_H\le J .
```

For the upper bound use the same fixed valid tag on both sides. Every test restricts to a no more expensive test. For the lower bound project any two marginals onto the old inputs, replacing invalid-tag winners and losers by arbitrary old winners and losers, respectively. In the extended test $`A\lor(B\land P)`$ those invalid inputs have exactly the right answers, so its score can only be higher than on the projection. Its gate overhead is at most $`4k`$. The [extremal reduction](product.md#a-common-pair-and-the-remaining-term) applies to the projected distributions.

## Splitting the tag set

There is a balanced sign table $`R(t)\in\{-1,1\}`$ on valid tags with the following properties. Denote its two classes by $`T_+,T_-`$. The sets

```math
\mathcal Y=Y\times T_+,\qquad \mathcal Z=Z\times T_- \qquad (6)
```

consist of minimal winners and maximal losers of $H$, respectively. Indeed deleting a tag bit from a valid tag forces a loss, and adding one forces a win. Choose a winner from $`\mu`$ with an independent uniform tag in $`T_+`$ and a loser from $`\nu`$ with an independent uniform tag in $`T_-`$. Make the two endpoints independent as well. Then

```math
\max_{P}\frac{g(p,q)}{a+S_0(P)}
\le (1+d^{-2})J
\le (1+d^{-2})(1+4k/a)J_H. \qquad (7)
```

Moreover **every** circuit of size at most $`2M+1`$, even with unrestricted NOTs, that accepts all of $`\mathcal Y`$ and rejects all of $`\mathcal Z`$ agrees on $`Y\cup Z`$ with $h$ after fixing any but at most $`L/d^2`$ valid tags. This last statement is simultaneous over circuits, with exceptional tags allowed to depend on the circuit.

### Proof of (7)

Pair the tags arbitrarily. Toss an independent fair sign per pair, giving its mate the opposite sign. Fix a positive circuit $P$ of size $G$. Let $`p_i,q_i`$ be its two acceptance rates at tag $i$ under $`\mu,\nu`$ on the old inputs. Set $`V_i=1+q_i`$, $`U_i=2-p_i`$ and $`w=J(a+G)`$. Since restricting a circuit at a tag preserves positivity and never costs more, we have $`U_i V_i\ge2-w`$. We need only handle $`w\lt1`$. In particular $`G\lt M`$ since $`J\ge1/(a+M)`$ by testing $h$.

Write bars for uniform means on all tags and subscripts $`+,-`$ on means for the two sign classes. Put $`\sigma^2=\overline{(V-\bar V)^2}`$. We use two simultaneous estimates,

```math
\overline{1/V}_+\ge\overline{1/V}-\lambda\sigma,\qquad
\bar V_-\ge\bar V-\lambda\sigma,\qquad
\lambda^2=128d(G+1)/L . \qquad (8)
```

For an array $f$, its selected mean differs from the full mean by a sum of independent signed pair differences divided by $L$. The sum of squared differences is at most $`2L`$ times the uniform variance of $f$, by centering the two entries at the full mean before subtracting. For $`f=1/V`$ the variance is at most $`\sigma^2`$ by the Lipschitz bound on $`[1,2]`$ and comparison to the constant $`1/\bar V`$. Hence failure probability is at most $`4\exp(-\lambda^2 L/4)`$ for the two estimates by [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830). At variance zero the estimates hold identically.

The correction from (8) is **quadratic** in $`\lambda`$. Indeed

```math
\bar V\cdot\overline{1/V}
=1+\overline{\frac{(V-\bar V)^2}{V\bar V}}
\ge 1+\sigma^2/4 .
```

Multiplying the selected means loses at most $`3\lambda\sigma`$, since $`\bar V_-\le2`$ and $`\overline{1/V}\le1`$. Thus

```math
\bar U_+\,\bar V_-
\ge (2-w)\,\overline{1/V}_+\,\bar V_-
\ge (2-w)(1+\sigma^2/4-3\lambda\sigma)
\ge (2-w)(1-9\lambda^2).
```

Independence gives score $`2-\bar U_+\,\bar V_-\le w+18\lambda^2`$. Since $`a+M\le130d(M+1)`$ and $`w\ge(G+1)/(a+M)`$, we have $`18\lambda^2\le w/d^2`$. This proves (7) on the simultaneous event. [Product.lean](Product.lean) verifies the mean reciprocal inequality and the loss calculation for real parameters.

### One table for all tests and all extensions

For $`G\le2M+1`$ there are at most

```math
(n+G+2)\left(3(n+G+2)^2\right)^G
\le\exp(20d(G+1))
```

descriptions by gate order. This counts unary NOT as well, allowing an ignored second port. Use $`n+G+2\le 2^{m+8}`$. The union of the failures of (8) therefore has probability less than one quarter, summing $`4e^{-12d(G+1)}`$.

Fix any circuit in that range. For each tag where its cofactor disagrees on $`Y\cup Z`$, at most one sign is possible if it is to be correct on (6). A missed winner forbids a plus and an accepted loser forbids a minus. More than $`L/d^2`$ bad tags touch more than $`L/(2d^2)`$ independent pairs. Thus the chance this circuit works despite so many bad tags is at most $`2^{-L/(2d^2)}`$. Even multiplied by $`(2M+2)\exp(40d(M+1))`$ this is less than one quarter. Fix a table satisfying both conclusions. The table only specifies the distributions and the promise. The circuit (5) has no access to it.

## Why no reweighting of the support works

Write $`L=I K`$ where $I$ is the largest power of two at most $a$, so $`a/2\lt I\le a`$. Regard a valid tag as a row of $I$ choices and a column in $`\{0,1\}^{\log_2 K}`$. There is a law of positive tests on the tag bits alone, each costing $`O(ad)`$ including the base charge, such that on **every** valid tag

```math
\mathbb E[2P(t)-1]=R(t)/\sqrt K . \qquad (9)
```

To see this, expand the sign table of each row in the Walsh characters of the column. With coefficients normalized as uniform expectations, Parseval gives sum of squares one. The sum of absolute coefficients is at most $`\sqrt K`$. Sample a signed character in that row with mass equal to the absolute coefficient divided by $`\sqrt K`$ and the coefficient's sign. Use a fair constant for the remaining mass. Choose functions for all rows before the input arrives. Positively compute each signed parity from dual rails by maintaining both signs, then use paired selector bits in a binary tree to choose the row. There are $`O(I(k+1))`$ gates. Apply the same $`A\lor(B\land P)`$ rule off valid tags. This is a direct, less size-sensitive version of the arbitrary-distribution approximation principle in [Kumar, Theorem 4 and Lemma 1](https://arxiv.org/pdf/2510.25165v2#page=4). Here the bias is exactly prescribed on each valid word.

Now take **any** winner and loser marginals for (5). Let $e$ be the sum of the winner mass on valid minus tags and the loser mass on valid plus tags. Each invalid tag is classified exactly. By (9) the mean unit score is at least $`(1-e)/\sqrt K`$. If every positive test has unit score at most $`C c(P)/M`$, then necessarily

```math
e\ge1-O\left(\frac{C a d\sqrt K}{M}\right)
 =1-O\left(C d^{7/2}\sqrt{\frac{a}{M}}\right)
 \quad(M\ge1). \qquad (10)
```

In particular, on the sequence below and for any polynomial $C$, the **sum** of the two total variation distances from the marginals of (7) must be at least $`1-o(1)`$. Recoupling the same marginals changes no unit score. Even arbitrary new weights on the two projected supports force $`e=0`$ and fail. Conditioning on the pivotal points of any fixed rewrite of size $`O(a)`$ also fails. By the [cofactor test](product.md#a-common-pair-and-the-remaining-term) the deleted mass is only $`O(aJ)`$, and the resulting independent witness is still good within a constant factor. The statements about conditioning are per rewrite.

## Matching costs on the promise

Use superscript $`\mathcal T`$ for prices restricted to (6), with the same $a$ and still allowing **all** positive functions of every raw input. The least positive separator there costs at least $M$ by the fixed-tag property and monotonicity. The old circuit for $h$ suffices. Hence

```math
\begin{aligned}
M/O(d^3)&\le D_2^{\mathcal T}\le M+a,\\[0pt]
\sqrt{aM}/O(d^{3/2})&\le D_1^{\mathcal T}\le O(d^{7/2}\sqrt{a(M+1)}).
\end{aligned} \qquad (11)
```

The first line uses (4). The second upper bound multiplies (9)'s law by $`\sqrt K`$. For the lower bound apply [the rank estimate (2)](rank.md#model-and-estimate) to a unit solution of price $D$ with rank zero, error at most $`D/a`$ and $`D\ge a`$. This gives $`M\le O(d^3 D^2/a)`$.

These estimates also test the dimension dependence. A list of $`O(dK)`$ independent draws from (9) preserves half the gap simultaneously by Hoeffding on the $L$ tags. Scale by twice the original mass to get a unit solution of price $`O(ad\sqrt K)`$ with row rank at most $`O(dK)`$. Conversely at **any** price within a polynomial in $d$ of the unit minimum, (2) forces $`1+\sqrt r+R\ge\sqrt{M/a}/\mathrm{poly}(d)`$. Thus for polynomial residual $R$ the square root of rank is sharp up to powers of length on these promises, allowing new weights, new tests and arbitrary sharing in a final exact separator. The same lower bound for $`D_2`$ up to length factors holds on just the projections of the witness support by (7), since $`J\le O(d^3/M)`$. The upper bound for $`D_1`$ persists under further restriction.

## What changes with the freedom to choose new inputs

For **each** $`\rho\ge1`$ the following estimates hold at the native base charge of each total function,

```math
D_\rho(h)\le D_\rho(H)\le
\left(1+\frac{8k}{s+1}\right)D_\rho(h).
\qquad (12)
```

Projection at a single valid tag proves the lower bound. Conversely lift every base test through (5). On valid tags the old tests work. Replacing a winner's answer by one or a loser's by zero only improves each comparison. The base charge rises by at most $`4k`$ and each circuit adds at most $`4k`$ gates. Dually any base joint witness, at **either** penalty, can use one fixed tag for both labels with no loss in its normalized score bound. If its base marginals are good at unit penalty this move spends exactly one unit of opposite-tag mass, matching (10). The ability to bypass the sign table leaves precisely the old unrestricted problem.

Even varying **all labels off (6)** cannot improve the lower half of (12). Let $F$ be any total increasing extension with $`S_1(F)\le2M+1`$. Apply the simultaneous counting conclusion to a minimum circuit for $F$. At some valid tag its cofactor agrees with $h$ on the extremal points, hence everywhere by monotonicity. Restriction gives $`S_1(F)\ge s`$ and $`D_\rho(F)\ge D_\rho(h)`$. If instead $`S_1(F)\gt2M+1`$, the base charge alone exceeds $`M+s+1\ge D_\rho(h)`$ since every feasible solution has mass at least one. The upper bound in (12) refers to the particular extension (5).

## A sequence on which the losses diverge

We use only the dense matching theorem for this example. [Cavalar, Göös, Riazanov, Sofronova and Sokolov, Theorem 1, v2 of 6 November 2025](https://arxiv.org/pdf/2507.16105v2#page=1), [STOC 2026](https://doi.org/10.1145/3798129.3800824), gives monotone size at least $`2^{N^{1/3-o(1)}}`$ for bipartite perfect matching with $N$ vertices per shore. Use also polynomial general size. These are external published inputs. No sparse-host lower bound or assumption about class separations enters this argument.

Here is the size-ratio form of [Fathi's interval argument, Theorem 30](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21), also discussed in the [previous log-size comparison](https://github.com/amcnamara/research-complexity/blob/2e4fc47244c31a63beb00f4dede938c26308bf22/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/price.md#how-much-can-the-last-not-save). Split the Hamming weights of the $`m_0=N^2`$ bits into halves recursively. Clip the function on each interval to zero below and one above. On a singleton layer, complementary literals are thresholds on the remaining bits. Both signs of the ordinary circuit can be computed positively there, then clipped, at polynomial price. At a split the parent is the upper child OR the lower child masked by the complement of the split threshold. Its one-NOT cost is at most the sum of the two positive sizes plus a fixed polynomial.

Add a common polynomial floor to the positive sizes, large enough to dominate all leaf and threshold costs. Follow a child of larger floored size down to a leaf. The product of parent-to-child ratios telescopes. With depth $`O(\log m_0)`$, some ratio exceeds $`\exp(m_0^{\Omega(1)})`$. The corresponding parent is nonconstant and its $`M/(s+1)`$ also exceeds $`\exp(m_0^{\Omega(1)})`$ by the one-NOT bound. This comparison needs no control of $s$ from above by a polynomial.

For a factor tending to one in (7), we can ensure $`s\ge m_0^3`$ at negligible relative cost. OR the chosen parent with a function on a disjoint $`2\lceil 6\log_2 m_0\rceil`$ paired bits, defined by an arbitrary Boolean table on valid words and extended by the validity rule of (5). There is such a table requiring more than $`m_0^3`$ general gates by the same gate count versus $`2^{m_0^6}`$ tables. Positive lookup costs $`O(m_0^6)`$. Fixing either input block to a loss recovers the other. This raises the one-NOT price by at most a polynomial and preserves the superpolynomial ratio. Use this bit as $h$ with $`m=m_0+O(\log m_0)`$. Now $`k=O(m)`$, $`a/M`$ is smaller than every inverse polynomial and (7) is within $`1+O(d^{-2})`$ of the optimal independent value.

The gap (11) is therefore superpolynomial for the restricted pairs. Its size does **not** determine whether (12) has a superpolynomial ratio between penalties on total functions.
