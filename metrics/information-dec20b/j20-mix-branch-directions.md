# Reducing absolute tree laws to a two-dimensional root observation

MIX · `j20-mix-branch` · 20 December 2026 · after [the tree controls](j20-mix-branch-controls.md) at `ab59cfc61`. A criterion for the **score arity route**. There is only a forward implication to general RBM width.

## Two uniform assertions

A real binary tree contracts leaf vectors by real bilinear maps on a perfect binary tree with $`n=2^h`$ leaves. All dimensions are at most $D$ and may be padded. There is no restriction on magnitudes. Leaf letters have arbitrary finite alphabets. A function of arity at most $a$ is a finite sum of arbitrary real tables each using at most $a$ specified positions. Count the positions, without any price on the table sizes, number of summands or coefficients yet. The functions can use the full model specification. The following two assertions are equivalent, each uniform at every fixed $D$ and every fixed $`\eta\in(0,1)`$.

* **Law.** For a nonzero scalar output table $f$, the law proportional to $`|f|`$ is approximated in total variation within $`\eta`$ by a normalized exponential of a score of arity $`o(n)`$.
* **Bit.** For a two-coordinate output $`v=(a,b)`$, draw the word with probability proportional to $`|a(x)|+|b(x)|`$, assuming the sum over words is positive. Approximate

```math
 p(x)=\frac{|a(x)|}{|a(x)|+|b(x)|}
```

to additive error at most $`\eta`$ except with probability at most $`\eta`$, by a real function of arity $`o(n)`$. This is one scalar approximation in probability. There is no range restriction on failures and no requirement where both coordinates vanish.

Under these assertions the desired single RBM bound for binary leaves follows by a compactness argument below. In particular, it suffices to solve the bit approximation **without ever fitting the input distribution of that bit**. Conversely, a uniform failure of the bit approximation obstructs the law assertion.

## From a law to a bit

Adjoin the bit $z$ by doubling the leaf count. The left tree outputs $`(a,b)`$ and the right tree outputs the basis vector selected by one leaf $z$, with every other leaf having singleton alphabet. Contract by the dot product. The normalized absolute law has the specified marginal and conditional probability $p$ of $`z=0`$.

Let $g$ approximate this law by its normalized exponential $Q$ at TV $`\delta`$. For the target joint law $P$,

```math
 \mathbb E_{P_X}|p(X)-Q(0\mid X)|\le 2\delta .\qquad (1)
```

Indeed replacing the marginal of $Q$ by $`P_X`$ costs at most $`\delta`$ by marginalization. The score difference $`g(x,0)-g(x,1)`$ has arity $`o(n)`$ and its logistic sigmoid gives $`Q(0\mid x)`$. Composing with a polynomial on a fixed interval preserves the arity order, but the score difference need not be bounded.

To avoid that issue apply the argument to a rotated pair. Write $`w=v/\|v\|_2`$ wherever nonzero. For a rotation by angle $`\theta`$ let $`a_\theta,b_\theta`$ be the rotated coordinates. Use the two rotations $`\theta`$ and $`\theta+\pi/4`$. The respective absolute-sum word laws have density ratios to the original between $`1/2`$ and $2$ since $`\|v\|_2\le |a_\theta|+|b_\theta|\le\sqrt2\|v\|_2`$. For any fixed nonzero vector, uniform $`\theta`$ makes the probability of either rotated coordinate below $`u\|v\|_2`$ in magnitude at most $4u$ for $`0\lt u\lt1/2`$. Average over the **original** word law. Fix one angle for which the exceptional mass for either rotation is at most $8u$.

On the complement the two true probabilities belong to $`[u/2,1-u/2]`$. By (1), Markov and the density ratio bound, both fitted probabilities are within any fixed $`\xi\lt u/4`$ except on original mass at most $`8\delta/\xi`$. There the two fitted logits lie in a fixed compact interval. From a probability $t$ one gets the squared fraction of the first rotated coordinate by

```math
 r(t)=t^2/(t^2+(1-t)^2).
```

For a vector at angle $`\varphi`$, the two true squared fractions give $`\cos(2\varphi+2\theta)`$ and $`-\sin(2\varphi+2\theta)`$ by doubling and subtracting one. Invert the rotation to obtain $`\cos(2\varphi)`$ and hence $p$ by taking the square roots of the squared fractions and normalizing. For inconsistent inputs clip the recovered cosine to $`[-1,1]`$ first. This continuous function of the two logits and angle is uniformly continuous on the stated compact sets. Choose $u$ for the exceptional mass, then $`\xi`$ for the desired accuracy and $`\delta`$ for the remaining exceptional mass. Approximate this continuous postprocessing to within the remaining accuracy by a fixed-degree polynomial, uniformly also over the angles. Its arity is $`o(n)`$ by additivity of arity under multiplication. This proves the bit assertion, including at $`a=0`$ or $`b=0`$ separately.

## From a bit to all directions

Fix a vector output $v$ in dimension at most $D$ and use the word law proportional to $`\|v\|_2`$. The bit assertion implies entrywise approximation in probability at any fixed tolerance of the rank-one orthogonal projector

```math
 \Pi(v)=vv^\top/\|v\|_2^2 .\qquad (2)
```

Use the finite list of linear functionals $`\ell_i`$ comprising the coordinates and sums of two distinct coordinates. We will approximate all $`r_i(v)=|\ell_i(v)|^2/\|v\|_2^2`$. A bit involving only a pair of coordinates may have a vanishingly small weight under the norm law precisely where its fitted output can be unbounded. To use a common good event, choose a random vector $l$ uniform in the Euclidean unit ball. For any fixed nonzero $v$, the chance of $`|l^\top v|\le u\|v\|_2`$ is at most $`C_D u`$ by the volume of a slab. Fix $l$ with this bound on exceptional norm mass by averaging. Use each bit test with components $`\ell_i(v),l^\top v`$. Outside the slab every required test now has density at least $`u/3`$ times the norm law. With arbitrarily small further exception, all its fitted values are accurate simultaneously. There each true bit probability is at most $`\sqrt2/(\sqrt2+u)`$, so the fitted values also stay in a compact interval below one. From a true bit probability $`t_i`$ recover $`(t_i/(1-t_i))^2`$ and divide by the sum of these quantities over the coordinate functionals. The exact denominator is at least one. Using a lower cutoff of $`1/2`$ keeps the postprocessing continuous on a compact box, even for perturbed data. This recovers $`r_i`$ to any fixed accuracy on success by uniform continuity. Polarization now gives (2) and polynomial approximation of the compact postprocessing yields arity $`o(n)`$. All bit tests here are applied to the same underlying tree with changed terminal linear maps. All assertions also hold with a uniformly equivalent weighting norm by a change in the exceptional mass budget.

## From directions back to a law

Scale $`\sum_x|f(x)|=1`$. Fix a large power of two $K$ and cut into $K$ equal subtrees. For block $j$ consider the subspace $`U_j`$ of tables on its words spanned by the slices of $f$ with the rest fixed. Its dimension $`d_j`$ lies between one and $D$. Every element of this span is a linear readout of the original subtree output.

Choose a basis $`u_{j1},\ldots,u_{jd_j}`$ maximizing absolute determinant inside the unit ball of the sum norm on $`U_j`$. Each element has norm one and each dual coordinate functional has norm one by column replacement. Extend the latter to all tables on block $j$ with the same norm by Hahn–Banach. In coordinates it is a linear combination of point evaluations with every coefficient in $`[-1,1]`$. The projections onto $`U_j`$ obtained this way on distinct modes commute, and each fixes $f$. Expanding their product therefore writes

```math
 f(x)=B(v_1(x_1),\ldots,v_K(x_K)),\qquad v_j=(u_{j1},\ldots,u_{jd_j})^\top,
```

where $B$ is a multilinear form with coefficients of magnitude at most one. Indeed each coefficient is the tensor product of the extended functionals applied to $f$, whose absolute sum is one. This choice controls cancellations. Using the actual block marginals as reference could instead produce arbitrarily large density ratios, even for two blocks of a common biased bit.

Use independent block references $`\mu_j=\|v_j\|_1/d_j`$ and let $`\mu=\prod_j\mu_j`$. Zeros on any block force $`f=0`$. On the reference support the density $`F=|f|/\mu`$ lies in $`[0,D^K]`$. It is a continuous function of the $K$ projectors in (2) and of the coefficients of $B$. Indeed $`F^2`$ is obtained by contracting two copies of $B$ against

```math
 \frac{v_j v_j^\top}{\mu_j^2} =\frac{d_j^2\,\Pi(v_j)}        {(\sum_i \sqrt{\Pi(v_j)_{ii}})^2}
```

in each block. The denominator is at least one. For an extension to inputs near these projectors, clip negative scalar radicands at zero and lower bound denominators by $`1/2`$. All operations are uniformly continuous on a fixed bounded box for each fixed $`K,D`$.

Fix a small $`\delta\gt0`$ in terms of $`\eta`$. Approximate the projectors by (2) under each $`\mu_j`$ and take the union bound. Let $`L\ge 1+\log(D^K+1)`$ and approximate the continuous function

```math
 \sqrt{L-\log\max(\delta,\min(D^K,F))}
```

on the box of projectors by a polynomial in their entries and the bounded coefficients, using the continuous extension. Evaluate it at the approximated projectors to obtain $H$. Use the score $`G=L-H^2`$. At fixed $K$ the tolerances can be chosen so that with probability at least $`1-\delta e^{-L}`$ under $`\mu`$, this score is within $`\delta`$ of the clipped log on the true projectors. Everywhere $`e^G\le e^L`$. Consequently

```math
 \mathbb E_\mu |e^G-F|\le \delta +(e^\delta-1)(1+\delta)+ (e^L+D^K)\delta e^{-L}.
```

Normalize the score after adding the reference logs. This costs in TV at most the displayed absolute error. Extend all tables finitely and use sufficiently large negative penalties on excluded words of each block. Choose $`\delta`$ to retain slack. The reference terms and penalties use at most $`n/K`$ positions per summand. All polynomial terms use $`o(n)`$ positions at fixed $K$ by additivity under products, since degree and number of projectors are bounded at fixed accuracy. This gives a limsup arity fraction at most $`1/K`$ for every fixed power of two $K$, proving the law assertion.

## Paying for an RBM

Here the alphabets in the uniform assertions matter. At a fresh fixed $K$, use the same product reference and normalized block vectors $`v_j/\mu_j`$. Each has sum norm $`d_j`$. Quantize to a fixed mesh in this sphere. With $`K,D`$ fixed, the change of $F$ is uniformly arbitrarily small by multilinearity. The upper tree on the resulting types still has bond at most $D$. To see this, the map from each original subtree output to $`v_j`$ is a surjection on its span. The kernel consists precisely of directions annihilated against every choice of the other outputs, by the slice definition. Thus the upper tree realizes $B$ using any linear right inverse into that span, absorbed into the leaf tables of types. Equivalently the coefficient array of $B$ is obtained by applying one linear map per block to the leaf modes of the upper tree.

At the type level multiply by the pushforward product probabilities. The resulting absolute density times these probabilities, once normalized, is a law of the same tree form on $K$ letters. Its unnormalized mass is close to one. Apply the law assertion there, subtract the log product probabilities on their support by unary terms and account for the total mass by a constant as in [the compact fitting argument](j20-mix-quantum-output.md#compact-fitting-with-zero-conditional-mass). At each fixed $K$ this gives a bounded score of arity $`\max(1,a_D(K,\tau))`$, with $`a_D`$ the worst law arity at prescribed fixed TV $`\tau`$. Indeed the signed arrays are bounded, all tree edge ranks are at most $D$ and the latter condition is closed by minors. It suffices for tree representation since every parent's slice span embeds in the tensor product of the two child slice spans by the commuting projections above. The score bound follows by a finite subcover after allowing strict error slack. The value of $`\tau`$ can be fixed as a small fraction of the final tolerance independently of $K$.

Concretely, for target TV $`\epsilon`$ take initial quantization error at most $`\epsilon/10`$ pointwise and $`\tau=\epsilon/50`$. The unnormalized type mass lies in $`[1-\epsilon/10,1+\epsilon/10]`$. The score fit to the quantized density under its product reference costs at most $`4\tau(1+\epsilon/10)`$ in integrated absolute error allowing slack. Pull the type score back to block words, extend types arbitrarily at excluded words, and mix each $`\mu_j`$ with a fixed small uniform fraction. Given score upper bound $`L_0`$, this costs at most $`2K\lambda e^{L_0}`$ in unnormalized error for mixture weight $`\lambda`$. Make it at most $`\epsilon/10`$. Normalizing then costs less than $`\epsilon`$ in TV. Each reference log now has magnitude at most $`(n/K)\log 2+\log(1/\lambda)`$.

The bounded type score decomposes into at most $`2^K`$ tables on its arity scopes by anchored differences, with bounds depending only on the fixed dimensions and tolerance. [The local binary compilation](j20-mix-quantum-output.md#charging-a-single-binary-rbm) splits all tables and reference logs into bounded copies and realizes them in one hidden layer with zero visible biases. For fixed $K$, the limsup of log hidden width divided by $n$ is at most

```math
 (\log 2)\max(1,a_D(K,\tau))/K .
```

Send $K$ to infinity after the length limit. The interactions are $`O(n)`$ and biases $`O(n^2)`$. Using half the desired TV budget before rounding as in that compilation gives total description length $`\exp(o(n))`$. The argument uses no efficient-design hypothesis. It gives no converse for RBMs, whose individual units can read every visible bit.


## Why raw accuracy under a block product can miss nearly all the relevant words

Here is a positive fixed-bond family with two well-conditioned root coordinates and a continuous range of possible directions as the length grows. It defeats a direct replacement of the charged law by any product over many disjoint blocks. Its bit readout and its RBM approximation are both easy.

On the perfect vertex tree of height $h$ of [the parity control](j20-mix-branch-controls.md#a-robust-gap-even-for-signed-linear-tables), take independent fair vertex bits $`x_v`$ and, for each nonroot vertex, set

```math
 z_v=x_v\mathbin{\oplus}x_{\mathrm{parent}(v)}\mathbin{\oplus}N_v , \qquad \Pr(N_v=1)=\nu=1/16 .
```

Use independent noises and fill all three padding bits by independent fair bits. Write $P$ for this full-support law on $`n=2^{h+2}`$ bits. In a fixed enumeration of the $`V=2^{h+1}-1`$ vertices use the angle

```math
 \theta(x)=\pi/6+(\pi/2)x_1+(\pi/6)\sum_{i=2}^V 2^{1-i}x_i .
```

The two root entries are $`a=P(1+\cos\theta)/2`$ and $`b=P(1-\cos\theta)/2`$. They sum to $P$, and each is bounded below by $`(1-\sqrt3/2)P/2`$. The bit probability has $`2^V`$ different values, with opposite halves of the range separated by at least $`1/2`$ according to $`x_1`$. It is approximated pointwise at fixed accuracy using only a bounded number of initial vertex bits. Its charged law is **exactly $P$**.

These are fixed-bond tree outputs. In the inorder recursion replace the validity flag by a scalar weight. Multiply child weights and the two appropriate likelihoods $`1-\nu`$ or $`\nu`$ for the connecting edges, retaining the finite pair labels. This is bilinear on the weighted basis labels. Include the constant factors for fair bits. Angle addition is bilinear on sine and cosine pairs, and the constant term one can also be propagated. Taking the tensor product of these calculations gives the two outputs. The log law of $P$ uses only three-bit tables and constants. To fit the joint law of the word and the root bit at fixed TV, replace the angle tail by zero after a fixed cutoff and add the bounded local conditional log table. Hence polynomial RBM width suffices by local compilation. There is no RBM lower bound here.

### Every product partition

Partition the bits arbitrarily. Let $L$ be the number of blocks containing at least one vertex bit, so $`L\ge V/s`$ if blocks have size at most $s$. For **every** distribution $R$ independent over the blocks,

```math
 \sum_w\sqrt{P(w)R(w)} \le \left(\frac{\sqrt{1-\nu}+\sqrt\nu}{\sqrt2}\right)^{(L-1)/10} .\qquad (3)
```

The graph on the $L$ blocks induced by vertex adjacencies is connected, giving at least $`L-1`$ tree edges between different blocks. A random bipartition of blocks crosses half in expectation. Fix such a cut and greedily take a matching of at least $`(L-1)/10`$ crossing edges, since each selected edge conflicts with at most four others in a tree of maximum degree three.

On each matched edge one side sees its vertex and the parity, the other the opposite vertex. Take the XOR of the former two on their side and the plain vertex on the other. For $t$ edges this extracts $t$ independent pairs of uniform bits with disagreement probability $`\nu`$ under $P$. Under $R$ the vectors on the two sides are independent, without any within-side restrictions. Grouping outcomes increases affinity by Cauchy–Schwarz. The square root of the extracted probability table taken entrywise is the tensor power of

```math
 \frac1{\sqrt2} \begin{pmatrix}\sqrt{1-\nu}&\sqrt\nu\\[0pt]\sqrt\nu&\sqrt{1-\nu}\end{pmatrix}.
```

Its operator norm times the two unit norms of the square-root marginal vectors bounds affinity, proving (3). The extracted binary symmetric pair comparison holds in either orientation of the parity. A mixture of $M$ such block products, even with different partitions all meeting the same lower bound on $L$, costs at most an additional factor $`\sqrt M`$ by subadditivity of square root and Cauchy–Schwarz.

Let the right side of (3) be $`e^{-t_0}`$. On $`E=\{P\ge e^{t_0}R\}`$ one has

```math
 R(E)\le e^{-t_0},\qquad P(E^c)\le e^{-t_0/2}.
```

The second estimate follows by bounding $P$ on $`E^c`$ by $`e^{t_0/2}\sqrt{PR}`$. In particular, every positive reference has $`\mathbb E_R(P/R)^2\ge e^{t_0}(1-e^{-t_0/2})`$. Interchanging the two readout entries just on $E$ has exponentially small failure probability under $R$, yet changes the conditional bit probability by at least $`1/2`$ on charged mass at least $`1-e^{-t_0/2}`$. This last comparison is a test of error criteria. It imposes no representability condition on the interchanged table. The argument counts rare words under the law that pays for the prediction. Setting $`\nu=0`$ gives the corresponding support-zero control by the same inequalities.

### Signed linear layouts even at positive noise

The lower bound in [the deterministic control](j20-mix-branch-controls.md) persists at polynomial scale. For any bit order take the cut and matching there with $`t\ge\lceil h/2\rceil`$. The extracted labels of the two sides are again $t$ independent uniform noisy pairs. In particular each row label has target mass $`2^{-t}`$. Given row label $i$, the opposite label lies in the Hamming ball of radius $`\lfloor t/8\rfloor`$ around $i$ except with probability $`\beta_t\to0`$ by the law of large numbers.

Suppose $Q$ is a signed table of total absolute sum one with $`|Q|`$ within TV $`1/32`$ of $P$. For every row label group, call the matching column ball its inside. The target excess of inside over outside mass is at least $`(1-2\beta_t)2^{-t}`$ per row group. In $`|Q|`$ there can be at most $`2^t/(16(1-2\beta_t))`$ groups with nonpositive excess for large $t$, by summing the absolute errors. At least half the groups remain. Greedily choose centers among them at pairwise Hamming distance greater than $`2\lfloor t/8\rfloor`$. Their number is at least

```math
 \frac{2^{t-1}}{\sum_{j\le t/4}\binom tj} \ge 2^{t(1-H_2(1/4))-1},
```

where $`H_2`$ is binary entropy in bits. This last estimate follows by summing binomial probabilities at success probability $`1/4`$. The selected column balls are disjoint. Each row group gives an actual signed row with more absolute mass inside its ball than outside. These rows are linearly independent by the disjoint-block triangle argument. Thus the real prefix rank required for every order is at least $`n^{(1-H_2(1/4))/2-o(1)}`$ even at positive noise. Aggregating signed rows before taking absolute values would not justify this inference.

## Decision and verification

The law and bit assertions above stand or fall together. Neither is proved unconditionally here. The independent-block probability estimate in [`ff70349da`](j20-mix-quantum-output-products.md) was followed in [`d1dac116e`](j20-mix-quantum-output.md) by a rank reduction or an integrated density bound for the relevant long intervals. Equation (3) rules out assuming a uniform such density bound for a growing number of independent tree blocks in general. The gluing at fixed $K$ in this note still works, but its hypotheses require approximation of the root observation **under the prescribed local norm law**. Reopen on a proof of that approximation, a lower bound against the same conditional arity test, or a direct RBM method bypassing arity. The full unrestricted RBM decision remains open. Primary exact comparators and their different costs are listed in [the companion control](j20-mix-branch-controls.md#comparator).

[Python](j20-mix-branch-directions.py) checks the two-rotation inversion for 1,368 integer inputs, including coordinate zeros, and the 64 joint label masses for all four parity assignments on a two-edge matching across 8,192 unpadded positive words. Against a uniform product the likelihood threshold $`2^{t/8}`$ at $`t=512`$ leaves target mass below $`10^{-25}`$ outside the high-ratio set and reference mass below $`10^{-44}`$ inside it. All comparisons use integers or fractions before printing. [Lean](j20-mix-branch-directions.lean) checks the per-word inequality giving (1) and the small-affinity charge on $`E^c`$ using the square roots of the two probability masses. Both pass pinned `--trust=0` with `propext`, `Classical.choice` and `Quot.sound`. The approximation, tree representation and matching arguments remain hand proofs. Independent review and priority are open.
