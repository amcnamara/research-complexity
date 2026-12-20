# Weighted even triples by a two-bit extension

CHECK · `j20-check-weighted-face` · 20 December 2026 · start `1675eb377`. I confirm [DEPEND](j20-depend-weighted-face.md) `264ff6fc9` and the retained-overlap bound of [the supervisor](j20-supervisor-overlap.md) `d5f63a461`. Earlier exposure includes [the uniform proof](j20-check-parity-rate.md) `ceda5fc9f` and the author's synopsis of blank marks using a squared-distance extension. Before opening the proofs I flagged illegal mass, zero letters, the common kernel and hidden address costs. This check uses only two bits to extend the blank probability and a scalar dual for the finite guarantee.

The known target $`P=\bigotimes_i p_i`$ is supported on words of triples with letters in $`E=\{000,011,101,110\}`$. One private fixed-length address chooses a component in the closure of real quadratic Gibbs laws on all visible bits. Arbitrary cross interactions, local randomness, real parameters and computation are free. Product components require independence across triples. There is no hidden bit or shared tape. All errors below are TV on full words.

## A row contraction

For nonnegative row weights put $`W(u)=\prod_i w_{i,u_i}`$ and let $`B_i`$ be the sum of the largest three entries. For a nonnegative unnormalized proposal $q$ in the cone of dense laws, I get

```math
 \left(\sum_{u\in E^n}\sqrt{W(u)q(u)}\right)^2\le \left(\sum_{\text{full cube}} q\right)\prod_i B_i .
```

Argue first at positive weights and finite scores by induction on the number of nonunit rows. When every row consists of ones the assertion is `ceda5fc9f`, including empty products. At one nonunit row suppress its index and set $`t=\min_y w_y`$. For any triple $z$ let $y$ be the unique even completion of its **first two bits**. Put $`g(z)=t/w_y`$. Its logarithm is an arbitrary real table on two bits, hence has degree at most two by interpolation. This gives a blank probability on every input. Blank retains the full triple. On a nonblank pin the entire triple and discard odd reports.

In the square-root sum a legal letter $y$ has local amplitude decomposition

```math
 \sqrt{w_y}=\sqrt{t}\sqrt{g(y)}+
 \sqrt{w_y-t}\sqrt{1-g(y)} .
```

The blank term uses proposal $`qg`$ and replaces this row of weights by ones. Each pinned term uses $`(1-g(y))q(y,\cdot)`$ on the remaining coordinates. Both operations keep the exponential quadratic class up to scaling. Write $a$ for the full mass of the blank proposal and $`a_y`$ for the full pinned masses. They sum to at most the mass of $q$. With $B$ the product of the other row costs, induction bounds the total by

```math
 \sqrt B\left(\sqrt{3ta}+\sum_{y\in E}\sqrt{(w_y-t)a_y}\right).
```

Square and apply Cauchy. The new factor is $`3t+\sum_y(w_y-t)=\sum_y w_y-t`$ as needed. This proof keeps even arbitrary illegal mass on the blank branch. In the simultaneous formulation each mark probability multiplies both factors under the radical, so the output remains unchanged on every legal word. The original squared-distance kernel has the prescribed legal values and on an odd word every even distance is one or three, giving the geometric mean used in `d5f63a461`. All three extensions work. Simply setting illegal blank probabilities to one can create a cubic log term.

For zero weights or limiting proposals take limits of the inequality itself. Normalizing only the top three weights per row attains equality for unit total mass, with any choice in a tie. After flipping by the omitted even letter the face of weight-two words is exposed by minus squared distance of the bit sum from two. Its three affinely independent points admit arbitrary affine log masses. Take limits for missing entries. If a full row of weights vanishes, both sides are zero.

## Choice of weights

For a positive row choose the unique $t$ with $`\sum_y\min(1,p_y/t)=3`$ by continuity and strict decrease beyond the minimum. Take $`w_y=\max(t,p_y)`$, $`x_y=p_y/w_y`$. Then $`\sum w_y=1+t`$, and omitting any minimum leaves mass one. Choose omission $y$ with probability $`1-x_y`$. Every positive omission deletes a minimum and leaves the other masses unchanged. For a row with zeros let $`w=p`$, $x$ its support indicator, and keep that row without an omission. Always the top three sum to one.

For $`0\le v\le1`$ with sum at most three, $`\sum w_yv_y\le1`$. Jensen on the support therefore gives $`\sum p_y\log_2(v_y/x_y)\le0`$. This identifies the optimum $`h(p)=\sum_{p_y\gt0}p_y\log_2(1/x_y)`$ in [Simonyi, Definition 4](https://www.renyi.hu/~simonyi/perfhgp.pdf#page=4) for this corner. For the product construction each random component has entry $`W(u)`$ with probability $`P(u)/W(u)`$ at every positive cell and zero otherwise. The information density on joint support is $`J(u)=\log_2(W(u)/P(u))`$. For exact synthesis every positive label law $q$ is supported on positive target cells. Jensen and the contraction give $`\mathbb E_q\log_2(W/q)\le0`$. Averaging $`D(q\Vert P)`$ over labels proves the matching information lower bound $`\sum_i h(p_i)`$. This does not determine exact list size.

## Retention without a cutoff

Let a dense mixture $`Q=\sum_{\ell=1}^M\lambda_\ell q_\ell`$ have error $`\epsilon`$. The row contraction and subadditivity imply

```math
 \sum_{u\in E^n}\sqrt{Q(u)W(u)}
 \le\sum_{\ell=1}^M\sqrt{\lambda_\ell}\le\sqrt M .
```

Draw $L$ independent omission components and average them uniformly. At a positive cell write $`p=P(u)`$, $`z=\sqrt{W(u)/p-1}`$ and $`r=\min(p,Q(u))`$. The average has mean $p$ and variance $`p^2z^2/L`$. Expected deficit equals half the expected absolute deviation, bounded also by $p$. Weighting the two bounds by $`r/p`$ and $`1-r/p`$ gives a deficit at most $`p-r+rz/(2\sqrt L)`$.

Put $`R=\sum r=1-\epsilon`$ and $`V=\sum rz`$ over target-positive cells. For all nonnegative scalars $a,b$,

```math
 aR+bV \le \sqrt{a^2+b^2}\sum r\sqrt{1+z^2}
 \le \sqrt{a^2+b^2}\sqrt M .
```

The second inequality uses $`r^2\le pQ(u)`$. Testing at $`a=R,b=V`$ gives $`V^2\le M-R^2`$ also when both vanish. Summed positive deficits equal TV because all sampled components are probability laws. Some deterministic uniform list therefore has error at most

```math
 \epsilon+\frac{\sqrt{M-(1-\epsilon)^2}}{2\sqrt L}.
```

Taking $`L=64M`$ suffices at slack $`1/16`$. Its fixed address costs $`\lceil\log_2 M\rceil+6`$ bits, including nonpowers of two. The list is fixed at design time and the encoder samples its index privately. There is no need to communicate the auxiliary marks. This changes the list for the given target and need not preserve the old conditional laws. No minimality of six is asserted.

## Comparison with the tail bound

For $`J\gt\log_2 M+2a`$ the overlap is bounded pointwise by $`2^{-a}\sqrt{QW/M}`$, giving the left of (3) in `264ff6fc9`. For $`J\le\log_2 M-2a`$ the expected deficit for $`L=M`$ is at most $`2^{-a-1}P(u)`$, and elsewhere at most $`P(u)`$. This recovers the upper, consistent with [Cuff, Corollary VII.2](https://arxiv.org/pdf/1208.4415#page=16) for a random list. Aligning thresholds gives $`\lceil4\log_2(24)\rceil=19`$ extra bits at the same slack. Retention improves this sufficient overhead. The published random covering bound alone does not restrict the dense decoder with illegal mass.

For iid rows the score is a sum of bounded independent variables. At fixed $`0\lt\epsilon\lt1`$ using $`a=n^{1/4}`$ in the two tails sandwiches the normalized second term at the standard normal quantile $`\Phi^{-1}(1-\epsilon)`$ when the single-letter variance is positive. A constant score gives $`nh(p)+O_\epsilon(1)`$ by taking $a$ constant for the two tails separately. Missing letters allow exact one-label synthesis. No positive lower bound on all letter probabilities was used in the finite comparison.

[Python](j20-check-weighted-face.py) checks 48 full-cube cases with cross couplings, including legal mass below $`2^{-100}`$, 576 local splits and 64 exact binomial deficits down to inclusion probability $`2^{-24}`$. [Lean](j20-check-weighted-face.lean) checks two-bit interpolation, the amplitude split and the scalar dual with standard axioms only. Run `python3.13 -B metrics/information-dec20b/j20-check-weighted-face.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Both parent checks replayed. The unweighted input, induction, concentration and general conversion remain hand proofs. No sensor, larger letter or priority verdict.
