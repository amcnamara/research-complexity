# Starting degree, a scalar polynomial and two-sided projections

**Quantitative extension.** Fix $`0\lt \delta\lt 1`$, put $`K=\lfloor\delta N\rfloor`$ and let $u$ be uniform on signs. There are constants $`a,\lambda,c\gt 0`$, $`W\ge a`$ and $`b_0`$ depending only on $`\delta`$ with the following properties. For every sufficiently large $N$ and every integer $`b_0\le b\le N/W`$ there is a set $E$ of size at most $`2^{K+O_\delta(b)}N^2`$ such that

* its uniform law gives mass in $`[(1-2^{-c b})2^{-j},(1+2^{-c b})2^{-j}]`$ to every pattern on $`j\le K`$ sites,
* for **each** integer $`ab\le d\le N`$ there is **one** real multilinear polynomial $`P_d`$ of degree at most $d$, strictly positive throughout the cube, with

```math
              \mathbb E_u P_d^2=1,\qquad
              \min_{x\in E} P_d(x)^2\ge 2^{\lambda d} .\qquad (1)
```

The same set suffices for the whole range. Thus even two-sided polynomially small relative error on all projections up to a linear order permits an exponential obstruction at every fixed linear degree. For fixed relative error the starting degree can be a constant.

The proof refines [the multiscale construction](support.md) at `7e59495f38cdb5880e4c004eee12364c4c988241`. In particular the scalar polynomial in (1) is chosen before any change of law. As a one-term sum of squares it can also be made homogeneous in the sense of [degrees.md](degrees.md) through $`N/2`$, with a factor $`(d+1)(2d+1)`$ loss. The homogeneous version may again use multiple squares.

## Upper comparison

Write $`\theta`$ for the excess of the upper projection cap over one. If a law $`\mu`$ obeys this cap through $K$, then for $`d\le K/4`$ and any degree at most $d$ polynomial,

```math
 \left|\mathbb E_\mu P^2-\mathbb E_uP^2\right|
       \le \sqrt\theta (6/\delta)^d \mathbb E_uP^2 .\qquad (2)
```

Indeed on each $K$-set the density has uniform mean one and second moment at most $`1+\theta`$. By Parseval, averaging over $K$-sets gives

```math
  \sum_{1\le |S|\le K}
    \frac{\binom K{|S|}}{\binom N{|S|}}(\mathbb E_\mu x_S)^2\le\theta .
```

For $`1\le |S|\le 2d`$ the coefficient is at least $`(\delta/2)^{2d}`$, by the successive factors and $`K-2d+1\ge\delta N/2`$. Apply Cauchy–Schwarz to the nonconstant coefficients of $`P^2`$, then use

```math
 \|P\|_{4,u}^2\le\sum_S3^{|S|}\widehat P(S)^2
                         \le3^d\mathbb E_u P^2 .\qquad (3)
```

For completeness the first inequality follows by induction on the number of signs. For $`P=A+x_NB`$ average its fourth power in $`x_N`$. This gives $`A^4+6A^2B^2+B^4`$. By Cauchy–Schwarz its mean is at most $`(\|A\|_4^2+3\|B\|_4^2)^2`$. Apply induction and start with constants.

Thus for small $`\theta`$, a fixed separation of squared norms from one needs degree at least of order $`\log(1/\theta)`$ when that logarithm is within a sufficiently small linear range. Conversely take $`b=\max(b_0,\lceil c^{-1}\log_2(1/\theta)\rceil)`$ in (1). The exponential separation begins by a constant times $`1+\log(1/\theta)`$ whenever $`b\le N/W`$. This matches the starting order for the **upper cap**. It also matches the order with a **two-sided** relative error bound. In that case the projected density differs pointwise from one by at most $`\theta`$, so the variance bound improves to $`\theta^2`$ and $`\sqrt\theta`$ in (2) can be replaced by $`\theta`$. No claim about the optimal constants is needed.

## Phase shifts and an upper bound on discarded mass

We change the block construction in two ways. Each list entry chooses independent phase shifts. Their average is exactly flat at every fixed word. We also use an upper bound for the density of discarded words that is a product of the same type, with smaller expected mass. This will preserve **lower** as well as upper projection bounds, including on prescriptions that fix many entire blocks.

Use $`\zeta=(1-\delta)/12`$ and list rate $`R=1-4\zeta`$ as in [support.md](support.md). Choose a positive trigonometric polynomial $`f=1+F\lt 2`$ with $F$ real odd, so $f$ has circle mean one. Choose a second positive trigonometric polynomial $h$ with

```math
      2^{(1-\zeta)/2}\sqrt f\le h\le2,\qquad
             \mathbb E_{\rm circle} h\le2^{-\zeta/4} .\qquad (4)
```

Indeed take the odd approximations to the sign of sine in the block proof with the constant rescaling tending to one. By bounded convergence the circle mean of $`\sqrt f`$ tends to $`1/\sqrt2`$. Fix one sufficiently close. To majorize $`\sqrt f`$, take the Taylor expansion of $`\sqrt2\sqrt{1-y}`$ in $`y=1-f/2`$. All coefficients after the constant are negative. The partial sums lie between $`\sqrt f`$ and $`\sqrt2`$ and converge uniformly because $`0\le y\le1-\min f/2\lt 1`$. Multiply a sufficiently good partial sum by $`2^{(1-\zeta)/2}`$. There is strict room in (4) since $`2^{-\zeta/2}\lt 2^{-\zeta/4}`$.

Use the uniform phase $`\phi`$ on the equally spaced points of a finite circle grid of size greater than the largest absolute frequency $`m_0`$ of either polynomial. For every $t$, averaging $`f(t+\phi)`$ or $`h(t+\phi)`$ over $`\phi`$ gives its exact circle mean by summing roots of unity. On a block of width $w$ and sum $s$, set $`t=T s/\sqrt w`$. Take a fixed fraction $`\ell\gt 0`$ of free coordinates so small that $`\delta/(1-\ell)\lt 1-8\zeta`$. Choose a small $`\xi\gt 0`$ with $`1+2\xi\le2^{\zeta/16}`$. Choose $T$ large then $W$ large. For every $`w\ge W`$, every phase and every prescription leaving at least $`\ell w`$ bits free, the conditional mean of either function is at most $`1+\xi`$. As in [support.md](support.md), a nonzero frequency $l$ contributes a factor at most $`e^{-\ell l^2 T^2/2}`$. Flipping one bit changes either log by at most $`H/\sqrt w`$ for a fixed $H$ by the positive minima and bounded derivatives.

Use block counts $`B_j=bL^j`$ through the last $`B_j\le N/W`$, widths $`w_j=\lfloor N/B_j\rfloor`$ and independent lists of $`M_j=\lceil 2^{R B_j}\rceil`$ independent phase vectors, one uniform phase per block. Write $`D_j`$ for the average of the products of the $f$ factors on these blocks, $`H_j`$ for the same average with $h$ in place of $f$, and $`D=\prod_j D_j`$. The two averages use the **same list**. Call a word bad at scale $j$ if every entry there has product of $f$ factors below $`2^{(1-\zeta)B_j}`$. Pointwise,

```math
      D\mathbf1_{\{\text{bad at scale }j\}}
                \le H_j\prod_{i\ne j} D_i .\qquad (5)
```

Indeed at a bad word the product for each entry is at most $`2^{(1-\zeta)B_j/2}`$ times its square root, so (4) applies. We will bound the right side of (5) on every prescription by testing one replacement in the product.

## A scalar polynomial dominating each product

On each block take a polynomial $`Q_\phi`$ in $`s/\sqrt w`$ majorizing $`f(Ts/\sqrt w+\phi)`$ everywhere and approximating it arbitrarily closely in uniform second norm. To construct one, let $`C_f`$ bound the sum of absolute Fourier coefficients of $f$. For an even integer $r$, take the Taylor polynomial of degree $`r-1`$ in $z$ at zero of $`f(Tz+\phi)`$ and **add** $`C_f(m_0T)^r z^r/r!`$. The real Taylor remainder bound gives the majorization and absolute error at most twice the added term. For $`z=s/\sqrt w`$ we have $`\mathbb E_u z^{2r}\le (2r)!/(2^r r!)\le(2r)^r`$ by counting even-multiplicity tuples via pairings. Thus the norm of the error is at most $`2C_f(m_0 T\sqrt{2r})^r/r!`$, tending to zero independently of $w$ and $`\phi`$. Reduce powers using $`x_i^2=1`$. This preserves values and degree at most $r$.

Since $`0\lt f\lt 2`$ with block expectation at most $`1+\xi`$ and phase expectation exactly one, we can choose $r$ large enough to ensure

```math
   \mathbb E_u Q_\phi^2\le 2^{1+\zeta/4},\qquad
   \mathbb E_u(\mathbb E_\phi Q_\phi)^2\le2^{\zeta/4}.
```

Increase $W$ to at least $r$. At scale $j$ with $`B=B_j`$, let $`P^{(j)}`$ be the average over list entries of the products of the $B$ corresponding polynomials on disjoint blocks. It has degree at most $`rB`$ and is strictly positive. In the squared norm, separate coincident and distinct list indices. Distinct indices are independent before sampling, even though a realized list can have repetitions. Thus

```math
 \mathbb E_{\rm lists}\|P^{(j)}\|_{2,u}^2
    \le M_j^{-1}2^{(1+\zeta/4)B}+2^{\zeta B/4}
    \le 2^{1+(4\zeta+\zeta/4)B}.
```

By Markov, except with probability at most $`2^{1-3\zeta B/4}`$, the squared norm is at most $`2^{5\zeta B}`$. Consequently on every word good at this scale,

```math
 P^{(j)}(x)\ge 2^{3\zeta B-1},\qquad
 \frac{P^{(j)}(x)^2}{\|P^{(j)}\|_{2,u}^2}\ge 2^{\zeta B-2} .\qquad (6)
```

## Concentration independent of the ambient length

The original union bound over $`3^N`$ prescriptions cannot start at constant $b$. We group prescriptions with close conditional means, simultaneously for every possible phase vector and every single replacement.

Use nested blocks. Each current block contains $L$ children at the next scale since $`\lfloor N/B\rfloor\ge L\lfloor N/(LB)\rfloor`$. Ignore leftover coordinates within the parent. At scale $j$ fix earlier lists. Put $`U=\prod_{i\lt j}D_i`$, possibly replacing one factor by $`H_i`$. Let $`G_\phi`$ be the product of the current $f$ factors at phase vector $`\phi`$, or of $h$ factors if the single replacement is at this scale. Write $`A_0`$ for the event of a prescription through $K$. A single list entry samples

```math
 Z_\phi(A_0)=
 \frac{\mathbb E_{u\mid A_0}[U G_\phi]}
      {\mathbb E_{u\mid A_0}[U]} ,
 \qquad
 0\le Z_\phi(A_0)\le2^{(1-7\zeta)B},\qquad B=B_j .\qquad (7)
```

Its phase expectation is one for a current $f$ product and at most $`2^{-\zeta B/4}`$ for a current $h$ product, by (4), pointwise averaging and independence. For the upper bound in (7), the log change of $U$ under one free flip is at most $`H/((\sqrt L-1)\sqrt{w_j})`$ since the positive averages preserve the ratio bounds. As in (5) of [support.md](support.md), on conditioning outside a current block the density proportional to $U$ on its free signs has uniform mean absolute distance from one at most
$`\sqrt{\exp(H^2/(2(\sqrt L-1)^2))-1}`$.
Choose $L$ large enough that this is at most $`\xi/2`$. Thus if at least $`\ell w_j`$ bits are free, the conditional mean of the block factor is at most $`1+2\xi`$, using its bound by two. At most
$`K/((1-\ell)w_j)\le \delta(1+1/W) B/(1-\ell)\le(1-8\zeta)B`$
blocks can fail this, by increasing $W$. Bound those by two and remove one nonnegative factor at a time inside the expectation. This proves (7) also in the presence of an earlier replacement.

The following finite record of $`A_0`$ determines both numerator and denominator for fixed lists and phases.

* For each block through this scale record the phase $`\exp(\mathrm i T s/\sqrt w)`$, where $s$ is the sum of its prescribed signs and $w$ its width.
* Group free coordinates by their chain of containing blocks. Each chain ends at its deepest block, so there are at most $`1+\sum_{\ell\le j}B_\ell\le1+2B`$ possible chains. For each chain $C$ and each choice of integers $`|l_D|\le m_0`$ for its blocks $D$, record the real number
  $`\cos(\sum_{D\in C} l_D T/\sqrt{w_D})^{n_C}`$,
  where $`n_C`$ counts free signs in that chain. Use value one when $`n_C=0`$.

Indeed expand the products of $f$ or $h$ in trigonometric frequencies, using frequency zero at absent blocks. Prescribed signs give the phase powers, with conjugation for negative powers. Each free sign averages its exponential to a cosine. All free signs are independent conditional on $`A_0`$, so the recorded powers give the full free contribution. Phase shifts only change complex factors of modulus one. Averaging over earlier lists is linear.

There are at most $`O(B)(2m_0+1)^{j+1}=B^{O_\delta(1)}`$ real parameters, counting complex components separately. For two realizable records within $`s_0`$ in each component, one term after expansion changes by at most $`O_{f,h}(B)s_0`$ by telescoping products of factors of modulus at most one. Let $`C_0`$ bound the sum of absolute Fourier coefficients of each polynomial. The total absolute coefficient sum is at most $`(1+C_0)^{2B}`$, also after taking the list averages. Both denominators are at least $`\min(1,\min f,\min h)^{2B}`$ and the numerators are at most $`2^{2B}`$. Thus the ratios in (7) change by at most $`2^{O_\delta(B)}s_0`$, uniformly in all signs, earlier lists and $N$.

Take $`t_B=2^{-\zeta B/2}`$. Partition the parameter cube into cells of mesh $`2^{-C' B}`$ for a fixed $`C'`$ large enough that each ratio changes by at most $`t_B/2`$ within one cell. Keep one actual prescription per occupied cell. The log number of representatives is at most $`B^{O_\delta(1)}`$. At each one the bounded-variable Bernstein estimate bounds the probability of failure of accuracy $`t_B/2`$ for the list mean by

```math
                   2\exp(-2^{2\zeta B}/16)
```

since $`M_j\ge2^{R B}`$ and the variance is at most the upper bound in (7) times the mean, hence at most $`2^{(1-7\zeta)B}`$. This is an additive estimate, also for the smaller mean. There are only $`j+2`$ choices for the replacement, including no change. The representative count is absorbed for large enough $`b_0`$. Uniform accuracy $`t_B`$ now holds for **every** prescription, except with a probability summable over $`B=b,bL,\ldots`$ tending to zero as $b$ increases, uniformly in $N$. We used representatives of prescriptions to retain the bound and exact phase averages in (7). Arbitrary rounded records need not have either property.

## Conditional trimming and a uniform set

Choose $`0\lt c\lt \zeta/32`$ and put $`t=2^{-c b}`$. Increase $W$ and $`b_0`$ if necessary so $`(2+6c)/W\lt (1-\delta)/2`$ and all the above choices hold. The simultaneous events (6) and concentration around the means in (7) have positive probability since the sums of failure probabilities are small for large $`b_0`$. Fix such lists. For every prescription $`A_0`$ through $K$, including the empty one, multiply the successive ratios with **no** change to get

```math
     \mathbb E_{u\mid A_0}D = 1+O\left(\sum_B t_B\right)=1+O(t^4).
```

For the product with just scale $j$ replaced, all ratios except the one at $j$ are still within $`t_{B_i}`$ of one. At $j$ the ratio is at most $`2^{-\zeta B_j/4}+t_{B_j}`$. Thus (5) gives

```math
 \mathbb E_{u\mid A_0}[D\mathbf1_{\{\text{bad at some scale}\}}]
      \le(1+O(t^4))\sum_j (2^{-\zeta B_j/4}+t_{B_j})=O(t^4).
```

Discard failed words and normalize. Dividing by the total retained mass, all projection ratios of the resulting law are in $`[1-t^2,1+t^2]`$ by increasing $`b_0`$. Its maximum atom is at most $`q=2^{-N+2N/W+1}`$ since $`\sum_jB_j\le2N/W`$. Every retained word satisfies (6) at every scale. For $`rb\le d\le N`$ choose the largest scale with $`rB\le d`$. Then $`B\ge d/(WL)`$ by comparison with the next scale or $`N/W`$ at the end. Taking $`P^{(j)}`$ normalized in uniform second norm proves (1) with $`a=r`$ and $`\lambda=\zeta/(2WL)`$, using $`b_0\ge4/\zeta`$.

Finally sample $`n=\lceil 2^K N^2 t^{-4}\rceil`$ independent words from the chosen law. With probability tending to one all nonempty pattern counts at lengths $`j\le K`$ are at most $`(1+t/2)n2^{-j}`$, and at least $`(1-t/2)n2^{-j}`$. Indeed binomial comparison at the extremal permitted probabilities and Chernoff give error $`2\exp(-\Omega(t^2 n2^{-j}))`$ per pattern. Use $`t^2\le t/4`$. To ensure distinct words, delete later repetitions. In particular for the lower bounds we must control repetitions **inside each pattern**.

For a fixed pattern, flag a draw when it repeats an earlier word of this pattern, stopping the flags if the previous pattern count exceeds $`2n2^{-j}`$. Conditional on the past the flag probability is at most $`2n2^{-j}q`$. Now $`nq=o(t^2)`$ uniformly over the allowed $b$ by the choice of $W$. The flags are dominated by independent Bernoulli trials of probability $`(t/8)2^{-j}`$, by coupling each next flag using an independent uniform number and its conditional probability. Chernoff gives at most $`(t/4)n2^{-j}`$ flags simultaneously on every pattern, including the empty one, with probability tending to one. The stopping rule is never activated on the count event above. There are therefore at least $`(1-t/4)n`$ distinct words. The uniform law on these words satisfies the claimed bounds, since $`(1+t/2)/(1-t/4)\le1+t`$ for $`t\le1`$. Every count is still at least $`(1-3t/4)n2^{-j}`$. Deletion preserves (1). This concludes the proof.

The projection error is relative to the uniform probability of the particular atom. The upper proof assumed no symmetry of the row law. Nesting is a choice in constructing an example. The signed comparison in [transport.md](transport.md) uses its own version of the support with a condition on pairs of rows.

## Combining two-sided projections with the signed obstruction

At the small constants of [transport.md](transport.md), one can impose a two-sided relative error $`N^{-a_0}`$ on the uniform projections while retaining its actual signed rectangle conclusions, for **any fixed** $`a_0\gt 0`$. This gives one support with both properties, potentially increasing constants in the polynomial signed bound. The construction for the signed argument needs winners on prefixes and separation of pair products. Here are the changes from `e0dd0d2a50ffd83ee5681f9682abaf00e8201d11`, with the small fixed admissible rates chosen anew.

Use the four quarters, $`R=L^{-3/2}`$ and the scale ratio $L$ of the signed construction. Choose $f$ as above and a fixed positive trigonometric majorant $v$ of $`\sqrt f`$ so that
$`v\le\sqrt2`$, $`\mathbb E_{\rm circle} v\le2^{-7/16}`$ and $`\mathbb E_{\rm circle} v^2\le2^{1/32}`$. These follow from the same Taylor approximation and $`\mathbb E_{\rm circle} f=1`$. In the replacement use $`h=2^{3/8} v`$, so $`\max h\lt 2`$ and $`\mathbb E_{\rm circle} h\le2^{-1/16}`$. Choose the phase grid and $`T=\sqrt{16\ln L}`$ as above and in the signed proof respectively. For fixed $`f,h`$ the trigonometric error with at least half a block free is $`O_{f,h}(L^{-4})`$, and the log-change numerator is $`O_{f,h}(\sqrt{\ln L})`$. Consequently the same choice of sufficiently large $L$ handles either factor in the earlier tilt comparison. Include $`v^2`$ in the frequency estimates for the unconditional block mean. Use the polynomial majorant construction for $v$ instead of $f$. On each block and phase, normalize the positive polynomial to uniform squared norm one. Before normalization its squared norm is at most $`2^{1/8}`$ for sufficiently large $L$, degree $r$ and width $W$, by uniform second norm approximation. Therefore the resulting scalar $`q_\phi`$ satisfies

```math
               \min(2,q_\phi^2)\ge 2^{-1/8} f(Ts/\sqrt w+\phi).
```

Choose $`r,W`$ and then $`\beta,\eta_0,\delta_0`$ meeting all size conditions in the signed proof. Start with $`B_0=\lceil A\log_2N\rceil`$, taking $A$ sufficiently large. At scale $j$ require one index whose product of the $f$ factors on **each** prefix of length $`t\ge t_0=\lceil C_1\log_2N\rceil`$ is at least $`2^{3t/4}`$, with $`A\gt C_1`$. When a word fails this requirement, each entry has at least one failing prefix. Thus at that word $`D_j`$ is at most the sum over $`t_0\le t\le B_j`$ of the list averages with the **first** $t$ factors replaced by $h$ and all others unchanged. This follows entry by entry from the square-root comparison (5). At each such replacement the mean at the replacement scale is at most $`2^{-t/16}`$, and all other conditional means over the new list are one.

Apply the concentration proof above to no change and every single prefix replacement. Here the bound in (7) is $`2^{R B_j/2}`$ by the four-quarter tilt calculation in the signed proof, valid for all mixed products as each factor has the same estimates. Since $`B_0`$ is logarithmic we can use all $`3^N`$ prescriptions directly, with $`O(N)`$ replacement choices. For accuracy $`N^{-a_0-5}`$ the failure bound per test is $`2\exp(-\Omega(N^{-2a_0-10}2^{R B_j/2}))`$. Choose $`C_1/16\gt a_0+5`$ and $`AR/2\gt 2a_0+12`$. The total relative mass discarded in any prescribed pattern is $`O(N^{-a_0-3})`$ by summing the replacement bounds. The remaining normalized law has both relative errors $`o(N^{-a_0})`$. Sample $`\lceil2^K N^{2a_0+6}\rceil`$ words. Two-sided Chernoff and the same two-index and four-index exclusion apply, since $`\log_2 m=K+O_{a_0}(\log N)`$ for this new sample size $m$.

For the winning index the product of clipped squares now gives at least $`2^{5t/8}`$ at every long prefix. For shorter prefixes the positive floor of $`2^{-1/8}f`$ gives an inverse polynomial. This proves the prefix condition (4) in [transport.md](transport.md), including its clipped version, with $`Q_\phi=q_\phi^2`$. The tensor proof there works with a scalar per index. All it uses is the prefix condition, disjoint variables within and across adjacent scales, unit squared norm for one block, constant degree and the separation and size of the final sample. Thus (2), (3) as a sufficient condition, and (13) there apply with the new size. In addition, at each scale the scalar average over indices of the **products of the positive polynomials** $`q_\phi`$ has uniform second norm at most one by the triangle inequality. The winning summand gives value at least $`2^{B_j/4}/M_j`$ everywhere on the support. This again gives (1) from a sufficiently large multiple of $`\log_2 N`$ onwards. The signed comparison still makes no claim for unrestricted weights depending on the whole mask.

### Verification

[Trim.lean](Trim.lean) checks the local product replacement, conditional mass inequality from one replacement per possible failure, passage of a squared witness to any law and the fourth-power expansion. [phases.py](phases.py) checks a rational model on 5184 list-pattern pairs including all full fixings, the averaged marginal Parseval identity on 35 projections and eight second and fourth moment comparisons. It uses small example constants. Neither check formalizes the uniform record bound, concentration argument or asymptotic theorem.
