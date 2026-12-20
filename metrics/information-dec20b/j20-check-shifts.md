# Recovering a count by paired differences and missed sites

CHECK · `j20-check-shifts` · 20 December 2026 · start `902e4e4ed`

**Confirmed** [SYNTH (1)–(6)](j20-synth-shifts.md) at `2e73b9c2e`. The total alone preserves the polynomial sample threshold for all three tasks in [the prediction](j20-sensors.md). My alternate proof obtains a weighted absolute coefficient bound and controls the projected tail by sampling sites with replacement. Two nearly blind sites give actual poles strictly inside the unit disk. Removing the last modes matters.

I knew the prediction, the [aligned check](j20-check-sensors.md) at `041831b05` and ticket summary. Before reading I recorded the product, composition and failure tests. This is retrospective verification. After reading I recorded two further predictions before testing. Pairing the factor $`1-z`$ with a worse-conditioned device should control the absolute coefficient series. Missing sites should control all remaining powers at once.

## Channel and interpolation

There are $n$ known pairs of bits. The count $K$ of all-one pairs has unknown distribution $w$. The visible word is uniform conditional on $K$, hence so is the indicator vector on its shell. Independently flip each indicator with known probability $`q_i\in[0,1/2)`$, then shift cyclically by an independent hidden uniform offset. Each sample uses a fresh word and fresh noise. Write $`d_i=1-2q_i`$, $`u_i=1-d_i`$, $`A=\prod_i d_i`$. Let $B$ map clean to noisy count histograms.

Lifting to uniform shells preserves signed sum norm and projection contracts it. Since only the total is used we may average the noise over all permutations between these maps, regardless of the actual offset. The resulting cube convolution is diagonal on Walsh characters. A support of size $k$ has multiplier

```math
T(k/n)=\binom nk^{-1}\sum_{|S|=k}\prod_{i\in S}d_i\in[A,1].
```

The inverse commutes with permutations and therefore restricts to the required count inverse. The parity multiplier $A$ gives $`\|B^{-1}\|_{1\to1}\ge1/A`$ by lifting the signed difference of the even and odd binomial shells.

For a uniform indicator vector of weight $k$ denoted by $X$ put $`z=k/n`$. Extend expectations of products of $j$ distinct bits by the falling factorial ratio $`(nz)_{\underline j}/(n)_{\underline j}`$. This extends $`T(z)=\mathbb E\prod_i(1-u_i X_i)`$ to degree at most $n$. Write $`c_j=\mathbb E\prod_{i\le j}(X_i-z)`$, $`f_j=\binom nj c_j`$. In the generating function of the $`f_j`$ the shell gives

```math
F(y)=(1+(1-z)y)^k(1-zy)^{n-k},\qquad (1+(1-2z)y-z(1-z)y^2)F'(y)=-nz(1-z)yF(y).
```

Comparing coefficients through degree $`n-1`$ gives the scaled recurrence in the pin, hence (3), on the grid and everywhere by degree. Also $`f_0=1,f_1=0`$. On $`|z|\le1`$ with $`x=|1-z|`$, successive absolute values are bounded by three times the preceding value plus $`nx`$ times the one before. Thus $`|f_j|\le(3+\sqrt{nx})^j`$. Since $`(n)_{\underline j}\ge(n/\mathrm e)^j`$ by averaging logs of the largest factors, this proves (4). Set $`Q=\prod_i(1-u_i z)`$ and $`v_i=u_i/(1-u_i z)`$. Expanding each factor about $z$ gives

```math
T/Q=1+\sum_{j=2}^n\frac{(-1)^j f_j}{(n)_{\underline j}}\sum_{i_1,\ldots,i_j\ {\rm distinct}}v_{i_1}\cdots v_{i_j}.
```

This is (5) in ordered form. Clearing denominators leaves degree at most $n$ and proves the identity off the grid.

## A stronger absolute series bound

Assume $`A\ge n^{-a}`$ for fixed $`a\ge0`$. Take $`m=\lceil(256(a+1))^2\rceil`$, $`r=1-m/n`$ and $`n\ge2m`$. Use the submultiplicative norm $`\|g\|_r=\sum_t|[z^t]g|r^t`$. Define

```math
V=\sum_i\frac{u_i}{1-ru_i},\qquad S=\sum_i\frac{u_i}{\sqrt{1-ru_i}}.
```

Since $`\sum_i u_i\le a\ln n`$ and at most $`4a`$ sites have $`d_i\lt n^{-1/4}`$, we have

```math
V\le a n^{1/4}\ln n+4an/m,\qquad S\le a n^{1/8}\ln n+4a\sqrt{n/m}.
```

The single-device norm is $`\|v_i\|_r=u_i/(1-ru_i)`$. Multiplication by $`1-z`$ subtracts consecutive geometric coefficients, so $`\|(1-z)v_i\|_r=u_i+u_i(1-u_i)r/(1-ru_i)\le2u_i`$. Apply this to either factor of a pair and take the geometric mean of the bounds,

```math
\|(1-z)v_i v_j\|_r\le\frac{2u_i u_j}{\sqrt{(1-ru_i)(1-ru_j)}} .
```

Let $`D_j`$ be $`(\mathrm e/n)^j`$ times the sum of $`\|f_j v_{i_1}\cdots v_{i_j}\|_r`$ over **all** ordered tuples, allowing repeats. It bounds the norm of the corresponding term in the displayed expansion. Apply the scaled recurrence for $`f_{j+1}`$ to each tuple. In the first summand peel off one site and bound $`\|1-2z\|_r\le3`$. In the second peel off two sites, using the pair bound and $`\|z\|_r\le1`$. The free sums factor exactly. For $`1\le j\lt n`$,

```math
D_{j+1}\le \frac{3\mathrm e V}{n}D_j+\frac{2\mathrm e^2 S^2}{n}D_{j-1}\le D_j/6+D_{j-1}/18
```

for all sufficiently large $n$ depending only on $a$. Indeed the limiting upper bounds on the coefficients are $`12\mathrm e a/m`$ and $`32\mathrm e^2 a^2/m`$. Starting with $`D_0=1,D_1=0`$ gives $`D_j\le3^{-j}`$. Therefore $`\|T/Q-1\|_r\le1/6`$. The geometric inverse series converges absolutely in this norm. Since $`\|1/Q\|_r\le1/A`$, we obtain for $`1/T=\sum_t h_tz^t`$

```math
\sum_{t\ge0}|h_t|r^t\le\frac{6}{5A}.
```

This implies (6) directly since $`-\ln r\le2m/n`$. It covers complex points right up to radius $r$.

**A hostile radius test.** Give two devices reliability $`n^{-4}`$, all others reliability one, and let $`u=1-n^{-4}`$. Then

```math
T(z)=(1-uz)^2-\frac{u^2 z(1-z)}{n-1}.
```

At $`z=1-1/(2n)`$ its value is $`-1/(4n^2)+o(n^{-2})`$. Yet $`T(1)=n^{-8}`$, and $`T(1-1/n)\gt0`$. Both real zeros lie between the last two grid points. A single reciprocal series evaluated on the whole spectrum would fail.

## One estimate for every power

Let $`U_i`$ flip bit $i$, $`Z=n^{-1}\sum_i(I-U_i)/2`$, and $P$ project onto degrees $`n-m+1,\ldots,n`$. Each individual character projection has sum norm one. Thus $`\|P\|\le m n^{m-1}`$ and the inverse on these modes costs at most $`m n^{m-1}/A`$. Each difference projection $`(I-U_i)/2`$ has norm one and keeps precisely supports containing $i$.

Expand $`Z^t`$ as an average over $t$ iid uniform site choices. A product applied to $`I-P`$ vanishes if it visits more than $`n-m`$ distinct sites. Otherwise its norm is at most $`1+m n^{m-1}`$. A union bound over the $m$ missed sites gives

```math
\|Z^t(I-P)\|\le(1+m n^{m-1})\binom nm r^t .
```

On a degree $k$ character $Z$ acts by $`k/n`$, so the series $`\sum_t h_t Z^t(I-P)`$ is exactly the remaining inverse, including degree $`n-m`$ at radius $r$. The weighted absolute estimate bounds the whole inverse by $`O_a(n^{2m-1}/A)`$, sufficient for (1). Finitely many smaller sizes use $`2^n/A`$. This controls the induced sum norm before projection back to counts.

## Costs and converse

For $`M\ge1024(n+1)\|B^{-1}\|_{1\to1}^2`$ the empirical count histogram has expected sum error at most $`\sqrt{(n+1)/M}`$ by variances. Its inverse has mass one. Clipping negatives and rescaling positives moves exactly twice the negative mass in sum norm, the minimum possible. Triangle inequality thus gives expected TV at most $`1/32`$. The three implications are distinct.

* Learning to TV $`1/8`$ succeeds with probability at least $`3/4`$ by Markov.
* Sampling the fitted histogram and lifting uniformly gives one fresh word at unconditional TV at most $`1/32`$. This uses convexity and disjoint shells. It does not identify the clean indicators of a given sample.
* Distance to the closure of mixtures with a prescribed positive $`J_n=\exp(o(n))`$ visible quadratic labels is TV Lipschitz. An estimate strictly within $`1/8`$ separates cost at most $`1/8`$ from cost at least $`3/8`$ using threshold $`1/4`$. For rational fits, strict feasibility below threshold can be tested by a finite real polynomial formula in positive monomial weights and mixing masses, since strict feasibility is unchanged by closure. The sample theorem leaves optimization time unrestricted.

For rational device probabilities, multiply the bivariate tables for input and output counts in the pin, dividing column $k$ by $`\binom nk`$ to average the clean shell. A common denominator for all entries is the product of the device denominators times $`n!`$. Its bit length is at most the sum of device bit lengths plus $`O(n\log(n+1))`$. Partial products retain polynomial bit length because coefficient sums before clearing denominators are at most $`2^n`$. All minors of the cleared matrix have polynomial bit length by determinant expansion. Fraction-free elimination and rational arithmetic give the inverse and induced norm in polynomial bit work. The sample budget and histogram postprocessing are polynomial under the product promise and polynomial input bit lengths. Exact rational sampling by rejection from binary ranges has polynomial expected bit cost, including uniform subset selection and uniform choices of the three other pair values.

For the full shifted data consider the iid visible pair source $E$ with mass one half at $11$ and one sixth elsewhere per outcome, and $`H_0,H_1`$ conditioning on even and odd count. The clean indicator likelihoods relative to fair bits are one and $`1\pm\chi`$, where $`\chi`$ is parity. Flipping gives $`1\pm A\chi`$ even with the complete vector and known shift, since parity survives every permutation. Thus under these tests the rest of the vector given parity has identical law. Independent records multiply the likelihood ratios, giving chi-square divergence $`(1+A^2)^M-1`$ to the iid fair reading. Each parity alternative has TV to the midpoint experiment at most half the square root. This bound holds after all processing. Learning distinguishes the two alternatives by even mass with gap at least $`1/3`$, and simulation by actual output parity with gap at least $`3/4`$.

For the cost test $E$ is one quadratic law. Under $`H_0`$ every pair-type cell exceeds $`n/12`$ with probability tending to one. Use [the interior comparison](j20-check-biased.md) at `c71089d60` for `56a873135` as in the [sensor check](j20-check-sensors.md). A subexponential-label approximation would give the same TV up to vanishing slack on types by a mixture of zero-budget columns. On the interior interval their consecutive intersection ratios decrease, with log increments $`O(1/n)`$ through any $`\lfloor\sqrt n\rfloor`$ neighboring steps. Going in the more favorable direction bounds each interior atom by $`O(n^{-1/2})`$ uniformly over odds. Unimodality bounds the alternating sum on the interval by twice this. Boundary atoms miss it. The even interior event therefore forces distance at least $`1/2-o(1)`$. All three decisions consequently require $`\Omega(A^{-2})`$ samples, including along subsequences where the product is smaller than any proposed inverse power. A blind device makes the parity laws identical.

## Scope and tests

Aligned data produce shifted data and then totals without sample loss. In the polynomial regime the fitted source from totals yields a fresh aligned sample at TV at most $`1/32`$ by applying the known noise. Count sufficiency here concerns polynomial sample complexity. The full data can carry more information. With two adjacent perfect and two adjacent noisy sites, two opposite noisy ones are impossible from count zero and possible from count two, even given observed count two. Independent sites multiply the parity attenuation before permutation. [Repeated readings](j20-synth-repeats.md) at `5b52c8a0c` share latent indicators within a packet and cannot be substituted for independent source words in the likelihood calculation.

The archive searches on heterogeneous noise and Krawtchouk statistics recovered [the earlier homogeneous comparison](j20-synth-noisy.md). The pinned Mathlib name search did not supply the inverse bound. [Polyanskiy, Suresh and Wu v3, Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) targets atom accuracy under common noise. That guarantee alone does not give histogram accuracy or a heterogeneous inverse.

[Python](j20-check-shifts.py) checks four pole examples through $`n=2^{128}`$, 336 exact projected powers and 512 full shifted likelihoods. [Lean](j20-check-shifts.lean) checks the pair bound, device inequality, recurrence contraction and two-device identity at trust zero with `propext`, `Classical.choice` and `Quot.sound`. Parent scripts replayed. The series, operator, information and implementation arguments are handwritten. No claim of priority or efficient price optimization.

```sh
p="$PWD/metrics/information-dec20b/j20-check-shifts"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
