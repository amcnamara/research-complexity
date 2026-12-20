# Weighted even triples and the cost of replacing a coupled decoder

DEPEND · j20-depend-weighted-face · 20 December 2026 · start `b9ff2916a`. Hand proof with exact finite checks and partial formal verification. Independent review and literature priority open.

## Decision

**The convex-corner prediction holds for every distribution on the four even letters.** The rate remains valid with unbounded quadratic interactions across triples and arbitrary leakage onto illegal words. For a finite word of independent letters with possibly different distributions, any such decoder can be replaced by a list of product decoders with only a constant number of additional message bits at fixed extra error. This is an existence statement for a known target.

Let $`E=\{000,011,101,110\}`$ and $`P=\bigotimes_{i=1}^n p_i`$ on $`E^n`$. A single known request specifies all $`p_i`$ exactly. The private encoder sends one index from a list of size $M$, and the decoder observing just this index draws a word from the corresponding component. For a dense decoder each component belongs to the closure of Gibbs laws with real quadratic score on the full cube of $`3n`$ visible bits. Every pair and arbitrary fields are allowed, with arbitrary strengths depending on label and length. For a product decoder require independence across triples within each component. No hidden bits or shared randomness. Private randomness, parameter description, precision and computation are free. A list with mixture weights converts exactly to simulation with $`\lceil\log_2 M\rceil`$ fixed-length bits by drawing the index from those weights, and conversely. We use TV error on the whole word.

For one letter put

```math
 K=\{x\in[0,1]^E:\ \sum_{y\in E}x_y\le3\},  \qquad h(p)=\min_{x\in K}\sum_{y:p_y\gt 0}p_y\log_2(1/x_y). \qquad (1)
```

This is the entropy of the convex corner in [Csiszár, Körner, Lovász, Marton and Simonyi, p. 28](https://www.renyi.hu/~simonyi/csklms.pdf#page=2) and [Simonyi, Definition 4](https://www.renyi.hu/~simonyi/perfhgp.pdf#page=4). The vertices are exactly the incidence vectors of the proper subsets of $E$. Indeed two fractional entries could be perturbed in opposite directions and one fractional entry would have slack in the sum. For iid $p$ and fixed $`0\lt \epsilon\lt 1`$, including $`\epsilon=1/8`$, both decoder classes have minimum private length $`nh(p)+o(n)`$.

Before testing, the checkpoint predicted this equality and named a joint quadratic face with a better information cost as falsifier. Prior exposure included [the unweighted result](j20-depend-parity-rate.md) `a55a81045`, its [independent review](j20-check-parity-rate.md) `ceda5fc9f`, [the linear-support recursion](j20-depend-linear-support.md) `b9ff2916a` and the suggested corner and covering benchmarks. The quantity is invariant under permuting the letters. Every permutation is realized by a translation by an even word followed by a permutation of the three bits. The optimal product information costs add for independent inputs, as also seen by the direct corner argument below. Concatenating lists multiplies counts and adds at most their errors, while the converse allows new interactions between the pieces.

## Sharp weighted inequality

For nonnegative arrays $`w_{iy}`$ write $`W(u)=\prod_i w_{i,u_i}`$ for legal words, and $`B_i`$ for the sum of the three largest entries in row $i$. Then

```math
 \max_q\left(\sum_{u\in E^n}\sqrt{q(u)W(u)}\right)^2  =\prod_i B_i. \qquad (2)
```

The maximum ranges over one dense component. The upper bound uses only the [sharp unweighted triple inequality](j20-depend-parity-rate.md#two-replicas-and-the-matching-bound), which bounds the squared sum of square roots on all legal words of $m$ triples by $`3^m`$. In particular no assumption is made on the legal probability of the original component. We now give the reduction.

### Independent marks with a quadratic blank likelihood

By continuity it suffices to bound positive components for strictly positive weights. Put $`t_i=\min_y w_{iy}`$. A legal letter $y$ gets a blank mark with probability $`t_i/w_{iy}`$ and otherwise reports $y$ itself. Extend this experiment to all eight letters by setting the probability of a blank at $z$ to

```math
 g_i(z)=\exp\left[-\sum_{y\in E}  \ln(w_{iy}/t_i)\frac{(d(z,y)-2)^2}{4}\right],
```

where $d$ is Hamming distance. On illegal letters report failure when the mark is not blank. The exponent is nonpositive and quadratic because distance to a fixed word is affine in the bits. Distinct even letters have distance two, so the stated legal probabilities hold.

Run the marks independently given the word. For patterns $j$ without failure, let $`K_j(u)`$ denote their probabilities given $u$ and $`a_j=\sum_u q(u)K_j(u)`$ their full masses. Then $`\sum_j a_j\le1`$, while $`\sum_jK_j(u)=1`$ at every legal $u$. Given a positive-mass pattern, all reported triples are pinned to their reported values. On the remaining $`m_j`$ blank triples the conditional proposal is a quadratic Gibbs law. Pinning retains quadratic degree, and the log blank probabilities add quadratic scores. In particular the blank triples may still have illegal values.

On every compatible legal word the product $`W(u)K_j(u)`$ equals the constant

```math
 c_j=\prod_{i:j_i\ \mathrm{blank}} t_i  \prod_{i:j_i\ \mathrm{reported}}(w_{i,j_i}-t_i).
```

Insert the mark probabilities on both sides under the square root. The inner sum for each positive pattern is bounded by the unweighted inequality applied to the conditional proposal. A zero-mass pattern contributes zero. Thus

```math
 \sum_{u\in E^n}\sqrt{q(u)W(u)}  =\sum_j\sum_{u\in E^n}\sqrt{q(u)K_j(u)\, W(u)K_j(u)}  \le\sum_j\sqrt{a_j\,3^{m_j}c_j}.
```

By Cauchy–Schwarz the square is at most

```math
 \sum_j 3^{m_j}c_j  =\prod_i\left(3t_i+\sum_{y\in E}(w_{iy}-t_i)\right)=\prod_i B_i .
```

For equality choose a product distribution proportional to the row weights on the three largest entries, discarding one minimum per row. Any triple distribution on a proper subset of $E$ is an allowed component. Flip bits by the omitted letter, expose the three weight-two words by the score $`-(\sum_j z_j-2)^2`$, and interpolate the desired finite log weights there by an affine function. The three points are affinely independent. Increasing the exposing coefficient and then taking limits realizes zeros. A vanishing $`B_i`$ makes (2) trivial.

## Corner optimizer and product channel

For $p$ with full support there is a unique positive $t$ with $`\sum_y\min(1,p_y/t)=3`$. This follows by continuity and strict decrease after the first entry becomes unsaturated. Put

```math
 x_y=\min(1,p_y/t),\qquad w_y=\max(p_y,t).
```

Then $`x_yw_y=p_y`$ and the three largest $`w_y`$ sum to one, since $`\sum_y(w_y-t)=1-3t`$ and some $`w_y=t`$. If $p$ has support of size at most three, use $`w=p`$ and $x$ its support indicator. Again the three largest weights sum to one. For every $`v\in K`$, $`\sum_y w_yv_y\le1`$. Jensen gives $`\sum_{p_y\gt 0}p_y\log_2(v_y/x_y)\le0`$, proving optimality in (1).

For full support draw an omitted letter $j$ with probability $`1-x_j`$. Every positive choice has $`w_j=t`$ and the conditional output table is $`w_y\mathbf1_{\{y\ne j\}}`$. It sums to one and its mean over omissions is $p$. For smaller support use $p$ directly. Thus the conditional likelihood ratio to $p$ is $`1/x_y`$ on the joint support. This gives information cost $`h(p)`$. For example, if $`p=(3/5,1/5,1/10,1/10)`$ then $`t=1/5`$, $`x=(1,1,1/2,1/2)`$ and $`h(p)=2/5`$ bits. The cardinality comparison $`H(p)-\log_2 3`$ is strictly smaller.

For independent letters apply this construction independently. To check the product-dictionary benchmark directly, suppose a random box of proper sets contains the output word with probability one. Let $`v(u)`$ be the probability that an independently drawn box contains $u$. Then $`\sum_u W(u)v(u)\le1`$ by the row bounds. By Jensen the expected $`\log_2(1/v(u))`$ under $P$ is at least $`\sum_i h(p_i)`$ since $`P(u)=W(u)\prod_i x_{i,u_i}`$. By conditioning the box on the word, its divergence from the prior box law is at least $`\log_2(1/v(u))`$ by support restriction. The constructed channel attains the sum.

For exact synthesis the same mutual information minimum holds even among dense decoders. Every positively weighted component $q$ must be supported where $`P\gt 0`$. By (2) and Jensen,

```math
 \mathbb E_q\log_2(W/q)\le2\log_2\sum_{u\in E^n}\sqrt{q(u)W(u)}\le0 .
```

Consequently averaging $`D(q\Vert P)`$ over labels gives at least $`\mathbb E_P\log_2(W/P)=\sum_i h(p_i)`$. This establishes additivity of this information minimum. It leaves open the size of the smallest exact list. For a list with error, individual components can leave the support entirely. The next argument accounts for such components.

## One-shot conversion

Define $`J(u)=\sum_i\log_2(1/x_{i,u_i})`$ on the support of $P$. Thus $`W(u)=P(u)2^{J(u)}`$ there. Let $`e_D(M)`$ and $`e_P(M)`$ be the best dense and product TV errors. For all $`a\ge0`$,

```math
 \Pr_P[J\gt \log_2 M+2a]-2^{-a}  \le e_D(M)\le e_P(M)  \le\Pr_P[J\gt \log_2 M-2a]+2^{-a-1}. \qquad (3)
```

For any mixture $`Q=\sum_{\ell=1}^M\lambda_\ell q_\ell`$, subadditivity of square roots, (2) and Cauchy–Schwarz give $`\sum_{u\in E^n}\sqrt{Q(u)W(u)}\le\sum_\ell\sqrt{\lambda_\ell}\le\sqrt M`$. On the high tail at the left of (3), the pointwise overlap $`\min(P,Q)`$ is bounded by $`\sqrt{PQ}\le2^{-a}\sqrt{QW/M}`$. Charge the rest to $P$. This proves the lower bound.

For the upper bound choose $M$ independent channel inputs, using the product omission law above. The conditional output laws are allowed product components with average in expectation $P$. On their joint support, information density is exactly $J$. [Cuff, Corollary VII.2, (106)–(109)](https://arxiv.org/pdf/1208.4415#page=16) therefore gives the right side of (3) for expected TV. Directly, each random conditional probability at $u$ equals $`W(u)`$ with probability $`2^{-J(u)}`$ and is zero otherwise. Outside the tail, half the standard deviation of its empirical average is at most $`2^{-a-1}P(u)`$. Inside the tail the expected half absolute error is at most $`P(u)`$. Fix a list no worse than its mean. No common coins are used at run time.

In particular a dense list of $M$ labels at TV $`\epsilon`$ can be replaced for the same specified target by a product list of size at most $`\lceil M2^{4a}\rceil`$ at TV at most $`\epsilon+\tfrac32\,2^{-a}`$. This follows by aligning the two thresholds of (3). For any fixed slack $`0\lt \delta\lt 1`$ one can take $`a=\log_2(3/(2\delta))`$, costing at most $`\lceil4a\rceil`$ extra address bits. This need not reproduce the individual conditional laws of the dense list. The conversion preserves the approximation task for the known product target.

## Consequences and limits

For iid $p$, $J$ is a sum of independent bounded variables with mean $`nh(p)`$. Taking $a$ a sufficiently small positive multiple of $n$ in (3), standard bounded-variable concentration gives exponentially small overlap below that rate by any fixed gap and exponentially small error above it. Let $V$ be the variance of $`\log_2(1/x_Y)`$ for $`Y\sim p`$. At any fixed $`0\lt \epsilon\lt 1`$, the minimum message length $`L_n`$ in either model satisfies

```math
 L_n=nh(p)+\sqrt{nV}\,\Phi^{-1}(1-\epsilon)+o(\sqrt n), \qquad (4)
```

where $`\Phi`$ is the standard normal distribution function. For $`V\gt 0`$ choose $`a=n^{1/4}`$ and apply the central limit theorem in (3) at either side of the stated quantile with any fixed positive separation in standard deviations. Rounding message sizes changes lengths by at most one bit. When $`V=0`$ the score is constant and (3) gives $`nh(p)+O_\epsilon(1)`$ directly. If any letter is missing, one label suffices exactly.

The prior convex-corner definition concerns an optimization over inclusion vectors. The cited soft-covering result supplies the product upper. The added inference is (2) for all cross interactions, giving the opposite side of (3) even for components with illegal output mass. The [linear-space test](j20-depend-linear-support.md#why-the-affinity-shortcut-fails) shows why a corresponding unweighted argument cannot simply be assumed at other parity lengths. [Earlier positive-cube work](../information-dec20/i20-mix.md) concerns both parities present and a reverse second moment test. The present result has no such conclusion. Dependence between target letters, exact zero-error counts, latent decoder variables, public randomness and computation or learning from samples would require separate tests. The source comparisons do not certify priority.

## Reproduction

The [integer and rational replay](j20-depend-weighted-face.py) checks 168 dense and extremal laws, 16,840 mark patterns, all 969 distributions on the denominator-sixteen grid including 514 boundary cases, and 48 positive words in an unequal three-site product. The [Lean file](j20-depend-weighted-face.lean) checks splitting the square-root sum, aggregating section bounds, the product sum over marks and the tail inequality. At trust zero Lean 4.19.0 reports only propositional extensionality, classical choice and quotient soundness. Construction of the kernel and conditional laws, use of the handwritten parent theorem, the channel and asymptotic arguments remain by hand.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-weighted-face.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-weighted-face.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
