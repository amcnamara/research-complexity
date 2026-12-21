# Sharp extrapolation of finite-rank laws and learning from noisy short records

RANK · `j20-rank-noisy-learning` · 20 December 2026 · start `724adcbeb`. Hand proof with partial Lean and finite checks. Independent verification and priority open.

## Results

**Extrapolation.** Let $`P,Q`$ be consistent word laws on the same finite alphabet, of finite ordinary Hankel ranks summing to at most $D$. Take the actual total variation distance on words of length $t$, denoted by $`\delta_t`$. Then
```math
 \delta_n\le (40 D n)^{D-1}\delta_{D-1}\qquad (n\ge1).
 \qquad (1)
```
The constant is independent of alphabet size. For equal rank limits $m$ with $`D=2m`$, the horizon exponent and required short length cannot in general be reduced. Mixtures of iid binary laws suffice for this sharpness. No stationarity, spectral gap, positive realization, parameter identifiability or lower bound on a positive word probability is needed. The rank is that of the matrix $`P(uv)`$ over **all** finite words, including empty words. Signed linear coordinates are permitted. The laws themselves are probabilities.

**Noisy records.** Fix $`d,q`$. Given independent restarts of one unknown homogeneous quantum instrument of dimension at most $d$, with any fixed initial density and $q$ letters, observe only the first $`2d^2`$ letters per restart with known independent uniform replacement at rate $`1/100`$. For any $`n\ge1`$, $`0\lt\varepsilon\lt1`$, there is an algorithm using
```math
 O_{d,q}(n^{4d^2-2}/\varepsilon^2)
 \quad\text{records and polynomial bit work in } n,1/\varepsilon .
 \qquad (2)
```
With probability at least $`2/3`$ it outputs a reusable rational simulator of the **clean** length-$`n`$ law within whole-word TV $`\varepsilon`$. A single fit works simultaneously for all shorter lengths by marginalization. The model is a physical rational instrument. It also has a classical implementation with paid register bits and a strict polynomial time option specified below. No extension of a sampled history or access to a hidden state is used. The algorithm fits output probabilities and need not recover the true device. Constants and polynomial degrees need not be efficient in $`d,q`$.

For classical homogeneous $m$-label models the corresponding record bound is $`O_{m,q}(n^{4m-2}/\varepsilon^2)`$ from length $`2m-1`$ and is sharp for fixed $m$ and binary letters under the specified noise. The matching lower bound for this subclass gives a lower bound with $`m=d`$ in the quantum model, leaving a gap to (2). This work does not assume that arbitrary finite Hankel rank supplies a quantum model of comparable dimension.

## A weighted basis for short observations

Write $`f=P-Q`$ as a function on words, $`A_u x(v)=x(uv)`$ and $`\ell x=x(e)`$ for the empty word $e$. The real span $V$ of the $`A_u f`$ has dimension $`b\le D`$ by subtraction. If $`f=0`$ the claim is trivial. Every element of $V$ is a consistent signed future function. Use the norm
```math
 \|x\|=\sup_{j\ge0}\sum_{|v|=j}|x(v)|,\qquad
 \sum_a\|A_a x\|=\|x\|.
 \qquad (3)
```
Indeed the sums increase weakly by consistency, with finite limit by writing $x$ as a finite combination of shifted differences of laws. The equality follows by taking the limit for each of the finitely many letters. No oracle for this norm is required by the learner.

Write $`x_0=f/\|f\|`$ and $`A_\sigma=\sum_a\sigma(a) A_a`$ for a sign assignment $`\sigma`$ on letters. All such maps are contractions. We construct unit vectors $`e_i`$ with spans $`E_i`$ of their first $i$ vectors, starting at $`E_0=\{0\}`$, $`e_1=x_0`$, $`w_1=1`$. For $`1\le k\lt b`$ take
```math
 w_{k+1}=\max_{1\le i\le k,\ \sigma}
    w_i\,\mathrm{dist}(A_\sigma e_i,E_k).
 \qquad (4)
```
Use the norm in (3) throughout. If the maximum were zero, $`E_k`$ would be invariant under each $`A_a`$ by taking differences of sign choices, contradicting the spanning definition of $V$. The weights are nonincreasing. For previous candidates the subspace only grew, and for the newest one the distance is at most one. With a maximizing pair $`i,\sigma`$ set $`z=w_i A_\sigma e_i`$, take a nearest $`y\in E_k`$, and set $`e_{k+1}=(z-y)/w_{k+1}`$. Nearest points exist in finite dimension. Then $`\mathrm{dist}(e_j,E_{j-1})=\|e_j\|=1`$ for every $j$.

If $`x=\sum_{j\le k} a_j e_j`$, then
```math
 |a_j|\le 2^{k-j}\mathrm{dist}(x,E_{j-1}).
 \qquad (5)
```
In fact $`|a_j|\le \mathrm{dist}(x,E_{j-1})+\sum_{l\gt j}|a_l|`$ by subtracting the higher terms. Descending induction proves (5).

**Short expansion.** Each $`w_j e_j`$ is a linear combination with sum of absolute coefficients at most $`5^{j-1}`$ of products of at most $`j-1`$ sign maps applied to $`x_0`$, including the empty product. The first case is immediate. In (4), for every $`j\le k`$,
```math
 \mathrm{dist}(z,E_{j-1})\le w_j,\qquad
 \mathrm{dist}(y,E_{j-1})\le 2w_j .
```
The first follows from the earlier pivot at $j$ when $`i\lt j`$, or contraction and monotonicity when $`i\ge j`$. The second uses $`\|y-z\|=w_{k+1}`$. Thus the coefficient of $`w_j e_j`$ in $y$ has magnitude at most $`2^{k-j+1}`$. Subtract $y$ from $z$, applying the inductive expansions. The cost is at most
```math
 5^{k-1}+\sum_{j=1}^k 2^{k-j+1}5^{j-1}
 \le 5^{k-1}(1+2/(1-2/5))\le5^k .
```
Appending the new sign map increases length by only one. In a product of $h$ sign maps the terminal functional sums length-$`h`$ values against signs. Prefix marginalization contracts TV. Hence
```math
 |\ell(w_j e_j)|\le 5^{j-1}\frac{2\delta_{D-1}}{\|f\|}.
 \qquad (6)
```

## Controlling all branches at long lengths

The cost of replacing the sign combination in (4) by a sum over letters is bounded by the dimension. On the quotient $`V/E_k`$ in its distance norm, choose $`b-k`$ vectors in the unit ball maximizing absolute determinant in fixed coordinates. Their dual coordinate functionals have norm at most one by replacing a column. Thus for any finite list $`z_a`$ in that quotient,
```math
 \sum_a\|z_a\|\le (b-k)\max_\sigma\left\|\sum_a\sigma(a)z_a\right\|.
 \qquad (7)
```
Indeed bound each norm by the sum of absolute coordinates and choose the maximizing signs separately for each coordinate. In particular, for $`i\le k\lt b`$, the sum of distances of $`A_a e_i`$ to $`E_k`$ is at most $`D w_{k+1}/w_i`$.

Put $`R_j(t)=\sum_{|u|=t}\mathrm{dist}(A_u x_0,E_j)`$. By (3), $`R_0(t)=1`$. For $`1\le k\lt b`$, $`R_k(0)=0`$ and
```math
 R_k(t+1)\le R_k(t)+D w_{k+1}
       \sum_{i=1}^k 2^{k-i+1} R_{i-1}(t)/w_i .
 \qquad (8)
```
For a node $`x=A_u x_0`$, take a nearest $`y\in E_k`$. The total cost of propagating $`x-y`$ to the children is exactly $`\|x-y\|`$ by (3). For the part $y$, each basis coefficient is bounded by $`2^{k-i+1}\mathrm{dist}(x,E_{i-1})`$ by (5) and $`\|x-y\|\le\mathrm{dist}(x,E_{i-1})`$. Apply (7) on each basis vector and sum over nodes. **Taking the nearest point in the variation norm** keeps the first coefficient in (8) equal to one. A fixed linear projection of larger norm at every step would lose this control.

For any fixed $`n\ge1`$, set $`H=4Dn`$. By induction on $k$, for all $`0\le t\le n`$,
```math
 R_k(t)\le w_{k+1}H^k \quad(0\le k\lt b).
 \qquad (9)
```
Divide (8) by $`w_{k+1}`$, sum at most $n$ increments and use $`\sum_{i=1}^k 2^{k-i+1}H^{i-1}\le4H^{k-1}`$ since $`H\ge4`$. This proves the induction step.

Finally expand each length-$`n`$ node in the full basis. By (5), (6) and (9),
```math
 \begin{aligned}
 2\delta_n
 &\le \|f\|\sum_{j=1}^b
       2^{b-j}\frac{R_{j-1}(n)}{w_j} |\ell(w_j e_j)|\\[0pt]
 &\le 2\delta_{D-1}\sum_{j=1}^b 2^{b-j}(5H)^{j-1}
 \le 2\delta_{D-1}(10H)^{b-1}.
 \end{aligned}
```
The last inequality follows by expanding $`(2+5H)^{b-1}`$. This proves (1). The small pivot weights occur on both sides of the estimate and cancel.

## Learning and deployment

Represent the unknown source on $d$ dimensions (pad smaller dimensions by an unused block). Use a density $`\rho`$ and Choi matrices $`J_a`$ for completely positive maps $`\Phi_a`$ with $`\sum_a\mathrm{Tr}_{\rm out} J_a=I_d`$. These are positive semidefinite Hermitian matrices, with $`\mathrm{Tr}\,\rho=1`$. The Choi convention is that the $`(i,j)`$ input block is $`\Phi_a(|i\rangle\langle j|)`$. This parametrization includes arbitrary mixed starts and any finite number of unobserved branches. The word probabilities are traces of chronological products of updates applied to the start. The real dimension of Hermitian matrices is $`d^2`$, so the rank of each law is at most $`d^2`$.

Take $`D=2d^2`$, record length $`L=D`$, number of possible records $`B=q^L`$ and noise channel $`W=(1-\tau)I+\tau U`$, with $U$ the uniform averaging matrix and $`\tau=1/100`$. Since $`U^2=U`$,
```math
 W^{-1}=(I-\tau U)/(1-\tau),\qquad
 \|(W^{-1})^{\otimes L}\|_{1\to1}\le 2^L .
```
For any competing instrument, if the TV distance of the two noisy record laws is $h$, the clean distance at length $`D-1`$ is at most $`2^L h`$ by inversion and marginalization. This does not require applying an inverse channel physically.

Set $`A=(40 D n)^{D-1}`$ and $`s=\varepsilon/(6 A 2^L)`$. Use at least $`\lceil 3 B^3/s^2\rceil`$ independent noisy records, taking exactly that many for (2). With probability at least $`2/3`$ the empirical table is within TV $s$ of the true one. Indeed each frequency has variance at most one quarter divided by the sample count. Take accuracy $`s/B`$ per cell and union bound. Fit by minimizing TV to the empirical table over a finite rational physical grid with noisy length-$`L`$ covering radius at most $s$. By the triangle inequality the selected noisy record law is within $`3s`$ of the truth. Consequently its **clean** length-$`n`$ law is within TV $`\varepsilon/2`$ by (1). A single success event controls all lengths up to $n$.

### A rational physical grid including singular instruments

Enumerate all Hermitian entries with real and imaginary parts multiples of $`1/M`$ in $`[-d,d]`$, keeping exactly those tuples satisfying the positive semidefinite and affine constraints. Principal minors suffice in this fixed dimension. Here is an explicit choice of mesh.

Mix each tuple with the full-rank tuple $`\rho_*=I_d/d`$, $`J_{a,*}=I_{d^2}/(qd)`$ using weight $`\gamma=2q^2 d^4/M\le1`$ on the latter. Round each free real and imaginary coordinate to the nearest multiple, respecting Hermitian symmetry. Recover the final diagonal entry of $`\rho`$ from its trace. In the Choi matrices reserve one output diagonal block in the last letter (fix both output indices to $d$, varying the input indices). Compute that block by subtracting all the other output diagonal blocks from $`I_d`$. These corrections are on the same grid. Each entry changes under rounding and correction by at most $`2qd/M`$ in modulus. The operator perturbation of each matrix is at most $`2qd^3/M`$ by its size. The smallest eigenvalue immediately before rounding is at least $`\gamma/(qd)=2qd^3/M`$, proving positivity. The trace constraints now imply every retained entry has modulus at most $d$.

The final maximum entry error relative to the original tuple is at most $`K/M`$, where $`K=2qd+4q^2 d^5`$, by bounding the mixing displacement by $`2d\gamma`$. A clean length-$`L`$ probability is a sum of at most $`d^{2L+1}`$ monomials in $`L+1`$ entries, by tracing over the final common index and summing two indices for each preceding matrix. Each product changes by at most $`(L+1)d^L K/M`$. Observation contracts TV. It suffices to take
```math
 M=\left\lceil\max\{2q^2d^4,\ B(L+1)d^{3L+1}K/s\}\right\rceil .
 \qquad (10)
```
Construction uses no access to the unknown tuple. The approximation argument proves that at least one enumerated point works. There are $`M^{O_{d,q}(1)}`$ candidates, and fixed-length record tables and empirical TV comparisons take polynomial bit work with rational arithmetic. Inputs may use a dyadic tolerance rounded down within a factor of two. Reading a longer input encoding costs its length in addition.

### Paid sampler

The selected rational tuple specifies a homogeneous simulator with $d$ quantum dimensions if physical implementation is allowed. The description uses $`O_{d,q}(\log(2n/\varepsilon))`$ bits. No rational Kraus factorization is promised. The following implementation uses a classical register alone.

After generating prefix $u$, retain the unnormalized matrix $`\Phi_u(\rho)`$ and obtain child masses by taking traces after the next updates. At time $j$ the entries have common denominator $`M^{j+1}`$ and modulus at most one by positivity and trace nonincrease. Exact arithmetic thus uses $`O_{d,q}((n+1)\log M)`$ register bits including workspace for the updates and counter. Sampling from child mass ratios by fresh fair bits is exact for the fitted law with polynomial expected work, even at rare prefixes. For example use rejection from a binary range less than twice the positive integer denominator of the choice.

For strict polynomial worst-case work, at each step round the conditional vector down to multiples of $`2^{-b_0}`$, then give the missing mass to a largest coordinate, where $`b_0=\lceil\log_2(2qn/\varepsilon)\rceil`$. Previously impossible branches remain impossible. The conditional TV change is at most $`q2^{-b_0}`$, so a first-mismatch coupling adds at most $`\varepsilon/2`$ over $n$ letters. Use the original exact prefix matrix for the chosen path, draw $`b_0`$ fresh bits per step, and charge this register too. Thus the total clean error is at most $`\varepsilon`$. The simulator can be reused with independent coins. The guarantee is for each generated word law, without a promise on an unlimited product of calls.

For $m$ classical labels, the rank bound is $m$ instead. Use $`D=2m`$, $`L=2m-1`$ and round each initial and joint emission-transition row on its probability simplex by the same down-and-reassign rule. With denominator $M$, the length-$`L`$ distance is at most $`(m+Lqm)/M`$ by coupling, so $`M=\lceil(m+Lqm)/s\rceil`$ suffices. The same argument gives the stated classical record bound, including the case $`m=1`$.

## Sharpness and statistical cost

Let $`m\ge1`$, $`h=2m-1`$, $`0\lt t\le1/h`$. Make two stationary laws by choosing $j$ from the even and odd indices respectively in $`\{0,\ldots,h\}`$, with probabilities $`\binom hj/2^{h-1}`$ on the chosen side. Given $j$, use iid binary letters with success probability $`jt`$. This is a persistent classical label, with $m$ choices on each side. Each rank is exactly $m$, since the minor on words of zeros of lengths zero through $`m-1`$ is a Vandermonde matrix times a positive diagonal times its transpose.

The signed difference of expectations of a function of the success bias is its alternating finite difference scaled by $`2^{1-h}`$. It vanishes on polynomials of degree below $h$. In particular **all** shorter laws agree. At length $h$ each word difference has absolute value $`2^{1-h}h!t^h`$, so $`\delta_h=h!t^h`$. At length $`n\ge2h`$, with $`hnt\le1/2`$, the all-zero word difference is
```math
 2^{1-h}(n)_h\int_{[0,t]^h}
 (1-z_1-\cdots-z_h)^{n-h}\, dz
 \ \ge\ 2^{-2h}(nt)^h,
 \qquad (11)
```
where $`(n)_h=n(n-1)\cdots(n-h+1)`$. Apply the fundamental theorem of calculus $h$ times. The integrand is at least $`1-nht\ge1/2`$ and $`(n)_h\ge(n/2)^h`$. Thus the exponent of $n$ in (1) is sharp, even with a fixed positive long-word separation by taking $t$ proportional to $`1/n`$.

For any fixed record length $`L\ge h`$ the noisy word coordinates on each component are polynomials in the bias of degree at most $L$, bounded away from zero by $`(1/200)^L`$. Their derivatives of order $h$ on $`[0,1]`$ are bounded by constants depending only on $`L,h`$. Hence by the same finite differences every noisy record cell changes by at most $`O_{L,h}(t^h)`$. The chi-squared divergence of one noisy record between the two laws is at most $`K_{L,h} t^{2h}`$ for a fixed finite constant. For $J$ independent records the divergence is at most $`\exp(J K_{L,h}t^{2h})-1`$ by multiplying the second moments of likelihood ratios. By Cauchy–Schwarz the TV is at most half the square root of this expression.

Choose $`t=(3\cdot 2^{2h}\varepsilon)^{1/h}/n`$, for $`\varepsilon`$ small enough depending only on $h$ that $`hnt\le1/2`$. By (11) the target TV is at least $`3\varepsilon`$. A learner successful within TV $`\varepsilon`$ with probability at least $`2/3`$ for both would distinguish the two training laws with success at least $`2/3`$ under equal priors, by classifying its output law by the nearer target. This test need not be efficient. The disjoint success sets require training TV at least $`1/3`$. Therefore
```math
 J=\Omega_{L,m}(n^{4m-2}/\varepsilon^2).
 \qquad (12)
```
The bound applies even when the output model size is unrestricted. For $`L\lt h`$ the two training laws coincide. For $`m=d`$ the examples embed into dimension $d$ by storing an orthogonal label. This proves the claimed distinction between classical sharpness and quantum coverage.

## Relation to earlier results

* [Kiefer et al., v1, Proposition 3.1, p. 5](https://arxiv.org/pdf/1302.2818v1#page=5) give the short nonzero witness for a weighted automaton. Applied to a difference, this gives the zero-error implication at length $`D-1`$. Our bound (1) controls amplification of **nonzero** discrepancy in total variation, without access to the matrices. The proof uses variation contraction and quotient distances in addition to span stabilization.
* [Juba, v1, Definition 2 and Theorem 3, pp. 2–4](https://arxiv.org/pdf/0910.3713v1#page=2) gives a polynomial sample bound for KL learning of quantum generators from examples at the target length. We fix the dimension and alphabet, allow general instruments, observe noisy fixed-length restarts, and seek the clean long law in TV. [Srinivasan, Gordon and Boots, v1, Sections 4–5](https://arxiv.org/pdf/1710.09016v1#page=8) develop iterative likelihood fitting for hidden quantum Markov models and give empirical evaluations. We pay for exhaustive rational search in constant dimension and do not assert practical efficiency.
* [Fanizza et al., v4, Definitions 2.1–2.2 and Theorems 2.7–2.8](https://arxiv.org/pdf/2312.07516v4#page=9) reconstruct more general quantum states in trace norm. These two theorems use translation invariance, reconstructibility and a lower bound on the relevant singular value. They permit a linear dependence on output length in local accuracy at fixed conditioning. Here only classical outputs are learned, while the prediction bound is uniform over singular values and initial states at the price of the power in (1). This comparison was suggested by the external review seat.
* [Belkin and Sinha, v1, equation (1) and Theorem 2.8](https://arxiv.org/pdf/1004.4864v1#page=7) already formulate joint perturbations to equivalent pairs and state polynomial sample and operation bounds for polynomial families. A finite categorical record encoded by distinct integers has polynomial moments in the physical parameters and is determined by these moments. Thus there is substantial **qualitative overlap**. The [SYNTH comparison](j20-synth-fiber-bound.md) `d1d7be20e` gives a direct semialgebraic stability route and identifies the scope of this prior argument. Moving two physical tuples to a pair with equal short laws gives equality of the long laws of the moved pair by exact equivalence. Changes in the original tuples then cost at most a constant times $n$ times their parameter displacement by telescoping the physical updates in trace norm. For this last estimate a Hermitian difference decomposes into its positive and negative parts, and the sum over all children of their output traces equals the incoming trace norm. A single update perturbation on a positive state is bounded linearly in its trace and the parameter displacement by fixed-dimensional norm equivalence on the compact domain. This explains why polynomial learning alone would be a weak distinction. Neither the proof of (1) nor (2) needs a parameter-distance estimate or quantifier elimination.
* [Rabani, Schulman and Swamy, v1, p. 2](https://arxiv.org/pdf/1212.1527v1#page=2) discuss the $`2m-1`$ snapshot threshold and failure of identification at $`2m-2`$ for mixtures. Moment matching and this threshold are established. The calculation here compares clean long-record prediction to noisy short-record TV, yielding (11)–(12). The [earlier exact compiler](j20-rank-description.md) `fcb1f7d60` [checked at](j20-check-description.md) `031d836d6` assumes a supplied rational law, stationarity and a gap. Its output is an exact all-length classical model of noisy observations. The present deployment has a prescribed accuracy and finite target length, learns from noisy observations, and targets the clean law.

**Exposure and limitations.** I had the exact short-word idea, semialgebraic suggestion and record model at assignment. The weighted pivot and distance recurrence were recorded before the finite tests. The lower examples use the classical finite-difference device. Local and primary searches included short-word equivalence, finite-horizon total variation, length generalization, mixture identification and hidden quantum model fitting. The proposed contribution is the quantitative alphabet-independent comparison, sharp ordinary-rank horizon power, and explicit paid simulation cost. Independent review and literature priority are open. No result about growing dimension, recovering physical parameters, or fitting an arbitrary signed realization efficiently follows from the physical grid.

## Reproduction and verification

Run `python3.13 -B metrics/information-dec20b/j20-rank-noisy-learning.py` with NumPy. [Python](j20-rank-noisy-learning.py) uses exact rational arithmetic to test 74 triangular steps with three pairs of Bernoulli mixtures at scales down to $`2^{-128}`$ in the alternating construction and two examples with noncommuting transitions. These tests use the ambient hidden-vector one-norm, which has the required summed contraction. They solve nearest-point problems by enumerating vertices of the absolute-value arrangement. An additional 36 exact comparisons test the moment cancellation, the long-word lower bound and the noisy chi-squared estimate. The 60 floating-point Choi controls start with singular complex matrices and test the affine correction and perturbation scale. They do not certify the complete learner.

[Lean](j20-rank-noisy-learning.lean) verifies the normalized triangular induction (8)–(9) for all horizons, the scalar pivot cost recurrence, the nearest-point doubling step and the scalar integrand estimate. Lean 4.19.0 with repository Mathlib, `--trust=0 -DwarningAsError=true` and `#print axioms` gives standard axioms for all four checks. The basis construction, connection of the recurrence to the word process, statistical lower bound, physical net and bit costs remain hand arguments.
