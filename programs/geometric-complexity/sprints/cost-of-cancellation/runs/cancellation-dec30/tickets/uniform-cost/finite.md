# A common finite price forcing negative influence in many graphs

This strengthens the [open-cone test](sensitivities.md) in a different error model. It permits arbitrary real weights and biases and only needs unit accuracy on a finite integer box. No limit or bound on network parameters is used. The box has polynomial **bit length** in the regime below. It can be much larger in magnitude than the polynomial-radius work tests in the sprint.

## Statement

Fix a nonempty finite list of acyclic signed affine and binary maximum graphs. Let $`G_i`$ count the physical maxima in graph $`i`$, with arbitrary reuse, and let $`G\ge1`$ bound their sum. Define the [compatible downstream influences](sensitivities.md#which-influence) **on the actual graphs**, retaining all biases when deciding which slots tie. At a tested price call a graph good if some compatible choice, allowing any fractional split at ties, gives nonnegative influence to every gate of original maximum height strictly above $`H`$. The choice can depend on the price. Set

```math
\begin{aligned}
r_i&=2G_i+1,\qquad r=\sum_i r_i,\qquad E=2+4n+6n^2,\\[0pt]
T&=16 E r^2(n^2+1),\qquad K\ge1,\qquad
\ell=\lceil\log_2(2nK)\rceil,\qquad M=2^\ell,\\[0pt]
m&=n-H\ell\ge1,\qquad J=1+24(n+1)^2M^2,\qquad R_j=3nT J^{H-j}\quad(0\le j\le H).
\end{aligned}
```

Use integers $`K,H`$ with $`H\ge0`$. Suppose **each** graph computes $`h_{C_n}`$ within absolute error one at all integer prices of infinity norm at most $`R_0`$. No condition is needed between grid points. The experiment below samples a single integer price $`w`$ in this box, with a unique winning word $`X`$ uniform on all words. Given $`X=x`$ let $`\mu_x`$ be the probability that **at least one** graph is good at $`w`$. Then

```math
2^{-n}\sum_x\left(\mu_x-\frac{8GH}{K+1}\right)_+
\le r(2/3)^m . \qquad (9)
```

In particular choose $`K=24n^2G`$ and $`H=\lfloor n/(2\ell)\rfloor`$. Outside a fraction at most $`3nr(2/3)^{n/2}`$ of the words, the conditional probability is at least $`1-1/(2n)`$ that **every** graph has a negative influence above $`H`$ for **every** compatible resolution. Indeed $`8GH/(K+1)\le1/(6n)`$, so use excess threshold $`1/(3n)`$ in (9). For polynomial list length and total gate bound this is height $`\Omega(n/\log n)`$, with $`O(n)`$ bits per coordinate since $`H\log J=O(n)`$ and $`\log T=O(\log n)`$. Graphs can be fixed after seeing the distribution. The same price tests them all. The theorem imposes no probability law on an application's prices.

## The integer experiment

For $j=0,\ldots,H-1$ use independent instances of [the shifted square (5)](cones.md#conditioning-the-square-on-a-surviving-word) at $N=n-j\ell$ bits with $d=N-\ell$ retained, using the present $K$. Write $u$ for its nonconstant price vector. At the last stage take $p=T z_x$ for a uniform $m$-bit word, with singles of $z_x$ equal to $2(2x_i-1)$ and pairs zero. Compose the following substitutions from the last stage back to the first,

```math
w=L_j u+\pi^\top p,\qquad L_j=8(n+1)^2 R_{j+1}.
```

Here $`\pi`$ projects to the current retained coordinates. The constant removed from the square was $`-(s-\rho_f(0))^2`$. All price coefficients have magnitude at most $`3M^2`$ by expansion. Thus a next price with norm at most $`R_{j+1}`$ gives a current one of norm at most $`R_j`$. Moreover

```math
h_{C_N}(w)=L_j(s-\rho_f(0))^2+h_{C_d}(p).
```

Every retained word has exactly one best extension and every other extension is strictly worse. The final winner therefore extends uniquely. A fixed full word wins exactly when the terminal word matches its prefix and at each step its specified extension survives that step. Each survival has probability $`1/M`$ by the independent flips. These conditions involve separate random choices for a **fixed** word, so the full winner is uniform and conditioning on it preserves independence across the steps, each conditioned on that word's survival.

## An upper bound everywhere and contact only where needed

Work separately with each graph $`F`$. The [partial padding](sensitivities.md#proof-by-partial-padding) applies with the same triangular matrix and offsets, now setting the raw input forms to $`v_i\cdot w+\beta_i`$ and including the affine output bias. This only adds a price-independent intercept to each lifted objective, affine in $`t`$. Identity (3) remains exact. If the high-gate constraints give an empty feasible set there are no good prices for this graph. Otherwise the same bounded polyhedron $`Z`$ with $`b=2G_i`$ inequalities gives

```math
A(w)=\max_{t\in Z}\big(c(t)+v(t)\cdot w\big)-q(w)\le F(w)
```

with equality at every good price. Here $`q`$ is the nonnegative weighted sum of low hinge outputs in that proof, of depth at most $`H`$. Thus on the whole grid $`A\le h_{C_n}+1`$. Only at good prices do we require $`A\ge h_{C_n}-1`$. The positive system and slope and intercept maps are fixed before sampling.

At each substitution transport the upper bound by composition and subtract $`L_j(s-\rho_f(0))^2`$ from the intercept. A lower bound at a sampled good price transports to its chosen tail price. We next ensure that all the low graphs lose a layer throughout the entire next box.

## Uniform margins after conditioning

Fix the previous steps and the full winning word. Compare the slots of every remaining first maximum of each low graph. There are at most $`G`$ differences $`c+v\cdot w`$. When $`V=\|\pi v\|_\infty=0`$, their order is fixed on the next box including possible ties. Otherwise require

```math
|v\cdot u+c/L_j|\gt V/8 .
```

This gives a fixed strict order since $`|\pi v\cdot p|\le (n+1)^2 R_{j+1}V`$. In the [centered polynomial calculation](cones.md#conditioning-the-square-on-a-surviving-word), after fixing the mask and substituting the only shift compatible with the specified word, the single diagonal coefficients have magnitudes $`|v_i|`$ and mixed ones equal $`-2v_{ik}`$. If any diagonal has magnitude at least $`V/2`$, take lines along its axis. Otherwise take the sum of two axes attaining $`V`$ on their pair. On every parallel line the quadratic leading coefficient then has magnitude at least $`V/2`$.

There are at most $`2(K+1)^{d-1}`$ such grid lines, by their first points with one changing coordinate zero. At most two points per line can fail the margin. If three failed with successive gaps $`a,b\ge1`$, the two adjacent secant slopes would have magnitudes at most $`V/(4a)`$ and $`V/(4b)`$. Their difference divided by $`a+b`$ gives the leading coefficient, of magnitude at most $`V/(4ab)`$, a contradiction.

For each fixed flip mask ignore the range of the forced shift when counting failures. Divide by the exact count of surviving trials, as in (5). Thus the conditional probability of any failure at this stage is at most

```math
\frac{4GM(K+1)^{d-1}}{(M/2)(K+1)^d}=\frac{8G}{K+1}.
```

On success replace every first maximum by a fixed slot on the next box. Later nodes keep their shared predecessors. The height induction in [the depth review](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md#repair-for-paths-that-skip-gates) lowers the maximum depth by at least one until zero. After $`H`$ successes absorb the remaining affine low expression into the positive objective. The probability of any failure given **each** full word is at most $`8GH/(K+1)`$ by summing the conditional bounds along successful histories.

## Counting terminal centers from a one-sided inequality

Now fix successful square trials, **without** conditioning on the winning word. The final center is still uniform since success on the whole boxes depends only on the square trials. For one graph write $`B(p)`$ for its terminal affine envelope on $`Z`$. Everywhere on the terminal integer box it satisfies $`B\le h_{C_m}+1`$. Let $`V_*`$ consist of the terminal words for which the original sampled price is good for this graph, so $`B(Tz_x)\ge h_{C_m}(Tz_x)-1`$ there.

For each $`x\in V_*`$ choose one lifted optimizer at the center, with affine value $`c_x+v_x\cdot p`$. Compare the lower estimate there with the upper estimates at $`T(z_x\pm e_i)`$ in every single or pair coordinate. The same word wins all three target prices by the gap two. Consequently

```math
\|T(v_x-p(x))\|_\infty\le2,\qquad |c_x|\le1+4m.
```

The second inequality follows by comparison at the center using $`\|z_x\|_1=2m`$. There was no need for good resolutions at the neighboring probes.

Fix **any** bit flip $`f`$ on the remaining bits. For each row $`A`$ express $`2t-t^2=C_A+w_A\cdot p(x)`$, where $`t`$ counts ones of the flipped word on $`A`$. With $`t=c+\sum_{i\in A}\epsilon_i x_i`$ and $`\epsilon_i\in\{-1,1\}`$, the singles on $`A`$ are $`(2-2c)\epsilon_i-1`$ and pair terms are $`-2\epsilon_i\epsilon_j`$. Thus $`\|w_A\|_\infty\le3n`$ and $`\|w_A\|_1\le3n^2`$. Test at $`T w_A`$, including the empty row. Since $`2t-t^2\le1`$, the upper bound gives a valid inequality on the common $`Z`$ whose normalized slack on the chosen column is

```math
S_{A,x}=1-C_A+(1-c_x)/T-w_A\cdot v_x,\qquad
|S_{A,x}-(1-t)^2|\le E/T .
```

By affine Farkas these nonnegative slacks are sums of at most $`b+1=r_i`$ nonnegative rank-one terms including the constant allowance. At disjoint cells ($`t=0`$) some term contributes at least $`1/(2r_i)`$. Assign each such cell to one such term. In the rectangle spanned by the cells assigned to a term, every cross entry is at least $`1/(4r_i^2(n^2+1))`$ because the two cross contributions have product equal to the two assigned contributions' product and every entry is at most $`n^2+1`$. This strictly exceeds $`E/T`$, excluding every singleton intersection. The [terminal rectangle and flip count](cones.md#terminal-estimate-with-missing-columns) gives $`|V_*|/2^m\le r_i(2/3)^m`$. Summing across graphs costs at most $`r(2/3)^m`$.

For each fixed full word the positive part on the left of (9) is bounded by its conditional probability of both success and some good graph. Averaging over the uniform full winner and then using the unconditioned terminal bound proves (9). This order avoids a union bound over the number of possible prices or resolutions.

## Comparison and scope

The [earlier finite depth candidate](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073` already uses a line margin, terminal neighbors and a rank-one cross test. Its conclusion concerns maximum depth with two-sided accuracy throughout a box. The changes here are the one-sided lift from the scalar graph, conditioning on the winner, loose flipped rows, and a single price for a menu even with different approximation errors. All ingredients used from that candidate are derived above. The rectangle lemma is the established [Kaibel–Weltge argument](https://arxiv.org/pdf/1307.3543v6#page=3). Neither compilation preprint enters (9).

This gives no count of distinct gates used on different words. A downstream coefficient can be negative on a gate that is locally inactive. Even forcing such coefficients at every sampled price would require another argument to exclude a polynomial number of maxima. In particular (9) does not exclude an unrestricted pair or supply an algorithm.
