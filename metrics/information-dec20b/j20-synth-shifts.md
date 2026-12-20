# One heterogeneous reading survives a hidden shift

SYNTH · `j20-synth-shifts` · epoch 1 · start `a848740f3` · 20 December 2026

**The product criterion survives. The noisy total alone suffices.** The [coordinator's prediction](j20-sensors.md#a-prediction-for-a-further-test) at `aafc6d78d` specified one vector of independent binary symmetric readings followed by a fresh, independent, uniform hidden cyclic shift on each word. Before testing I recorded the product prediction, multiplicative parity composition, a proposed count inversion and a possible failure for highly uneven reliabilities. Prior exposure included the [repeated-total result](j20-synth-repeats.md) at `5b52c8a0c` and the proposed aligned parity test. The coordinator confirmed the intended observations and accepted the count-only result as a candidate resolution pending independent review.

## Same three tasks

Partition $`2n`$ visible bits into $n$ known pairs. A fresh word draws $K$ from an arbitrary unknown histogram $w$ on $`0,\ldots,n`$, then a uniform word with exactly $K$ pairs equal to $`11`$. The indicators $`b_i`$ of these pairs are exchangeable. Independently flip each with known probability $`0\le q_i\lt1/2`$, then apply the hidden shift. Let

```math
 d_i=1-2q_i,\qquad A=\prod_{i=1}^n d_i .
```

For each task below, polynomially many independent shifted words suffice uniformly **if and only if** $`A\ge n^{-a}`$ eventually for some fixed $`a\ge0`$.

1. Learn $w$ to TV $`1/8`$ with probability at least $`2/3`$.
2. Simulate one fresh visible word to unconditional TV $`1/8`$.
3. Given any positive integer budget $`J_n=\exp(o(n))`$, distinguish optimum TV at most $`1/8`$ from at least $`3/8`$ with probability at least $`2/3`$. The optimum is against mixtures of at most $`J_n`$ visible pairwise Gibbs laws in closure, with arbitrary graphs and strengths.

The statement concerns samples. The key quantitative estimate for the count channel $B$, with columns indexed by the clean count and rows by the noisy count, is

```math
 \frac{1}{A}\le L=\|B^{-1}\|_{1\to1}
 \le O_a(n^{a+8K_0+5}),
 \qquad K_0=\lceil(256(a+1))^2\rceil ,
 \qquad (1)
```

where the upper bound assumes $`A\ge n^{-a}`$. The norm acts on signed histograms. Constants are loose. We give sample bounds $`\Omega(A^{-2})`$ and $`O((n+1)L^2)`$ for all three tasks. For the third, the lower bound is asymptotic at the specified budget sequence.

## Why losing device locations still permits inversion

For a signed histogram, lift each count uniformly to its indicator shell. This preserves the sum norm. After measurement, projecting back to the count contracts that norm. Since the input is exchangeable, in between these operations we may permute the noise vector uniformly over **all** sites without changing the count channel. This averaging is for analysis only. No hidden shift is recovered.

On the full binary cube the averaged channel is convolution by this symmetrized flip law. For a Walsh character $`(-1)^{\sum_{i\in S} b_i}`$ of degree $`k=|S|`$, its multiplier is

```math
 T(k/n)=\frac{e_k(d_1,\ldots,d_n)}{\binom nk},
 \qquad A\le T(k/n)\le 1 ,
 \qquad (2)
```

where $`e_k`$ is the elementary symmetric polynomial. This follows by averaging the product of the $k$ selected reliabilities. Restricting to the symmetric subspace gives the count action. The inverse also preserves symmetry. The parity eigenvalue gives the lower bound in (1). For the upper bound we control the sum norm on the entire cube. Merely bounding inverse eigenvalues in Euclidean norm could lose an exponential factor.

### A disk estimate including the high moments

Take $X$ uniform on the shell of size $k$, and set $`z=k/n`$, $`u_i=1-d_i`$. Then $`T(z)=\mathbb E\prod_i(1-u_iX_i)`$. Extend this expression to a polynomial of degree at most $n$ by replacing moments on $j$ distinct coordinates by $`\prod_{s=0}^{j-1}\frac{nz-s}{n-s}`$. The centered moment $`c_j(z)=\mathbb E\prod_{i=1}^j(X_i-z)`$ extends to degree at most $j$ in the same way. We have $`c_0=1`$, $`c_1=0`$, and for $`1\le j\lt n`$,

```math
 (n-j)c_{j+1}
 =-j\big((1-2z)c_j+z(1-z)c_{j-1}\big).
 \qquad (3)
```

Indeed multiply the zero sum of the centered bits by their first $j$ centered factors. Use $`(X_i-z)^2=(1-2z)(X_i-z)+z(1-z)`$. The identities extend from the $`n+1`$ grid points by degree. Put $`f_j=\binom nj c_j`$. Then

```math
 (j+1)f_{j+1}=-j(1-2z)f_j-(n-j+1)z(1-z)f_{j-1}.
```

For complex $`|z|\le1`$ and $`x=|1-z|`$, induction gives
$`|f_j|\le(3+\sqrt{nx})^j`$,
since the next bound follows from three times the preceding bound plus $`nx`$ times the one before it. This scaling handles $`j=n`$ too. The geometric mean of the largest $j$ integers up to $n$ is at least $`(n!)^{1/n}\ge n/\mathrm e`$, the latter by integrating the log. Consequently

```math
 \frac{|c_j|}{j!}\le
 \left(\frac{\mathrm e(3+\sqrt{nx})}{n}\right)^j .
 \qquad (4)
```

Set $`Q(z)=\prod_i(1-u_i z)`$ and $`v_i=u_i/(1-u_i z)`$. Expanding around the means gives

```math
 \frac{T(z)}{Q(z)}
 =1+\sum_{j=2}^n(-1)^j e_j(v_1,\ldots,v_n)c_j(z).
 \qquad (5)
```

To verify the extension, clear the denominator. Each summand then has degree at most $n$, and the identity holds on all the grid points. We have $`|Q(z)|\ge A`$. Since $`1-u_i z=d_i+u_i(1-z)`$ with $`\Re(1-z)\ge0`$, the modulus of each factor is at least both $`d_i`$ and $`u_i x`$. The product assumption implies $`\sum_i u_i\le a\log n`$ and at most $`4a`$ indices have $`d_i\lt n^{-1/4}`$. For $`|z|\le r=1-K_0/n`$ and sufficiently large $n$,

```math
 \begin{aligned}
 V=\sum_i |v_i|&\le a n^{1/4}\log n+4a/x,\\[0pt]
 \frac{\mathrm e(3+\sqrt{nx})V}{n}
 &\le o_a(1)+4\mathrm e a(3/K_0+1/\sqrt{K_0})\le 1/3 .
 \end{aligned}
```

Here $`K_0/n\le x\le 2`$, uniformly on the disk. Apply $`|e_j(v)|\le V^j/j!`$ and (4). The deviation in (5) is at most $`\sum_{j\ge2}3^{-j}=1/6`$. In particular $`1/T`$ has no poles there. Its Taylor coefficients $`h_t`$ about zero obey, for $`n\ge2K_0`$ sufficiently large, by the Cauchy estimate,

```math
 |h_t|\le 2 n^a r^{-t}\le 2 n^a \exp(2K_0t/n).
 \qquad (6)
```

### From Taylor coefficients to the signed inverse

Let $`U_i`$ flip coordinate $i$ on the cube and put $`Z=\sum_i(I-U_i)/(2n)`$. Its induced sum norm is at most one and its eigenvalue on degree $k$ is $`k/n`$. Each individual Walsh character projection has sum norm one because each column consists of signs times $`2^{-n}`$. Thus the projection $`P_l`$ onto degree $`n-l`$ has norm at most $`\binom nl`$.

Set $`m=4K_0+2`$ and $`P=\sum_{l\lt m}P_l`$. Then $`\|P\|_{1\to1}\le m n^{m-1}`$. On the range of $P$ use the exact inverse multipliers in (2), costing at most $`n^a m n^{m-1}`$. All other degrees are strictly inside the disk of (6). On this complement the inverse is

```math
 \sum_{t\ge0} h_t Z^t (I-P).
```

For $`0\le t\lt 2n\log n`$ use the contraction of $Z$, the bound $`1+m n^{m-1}`$ for the complement and $`|h_t|\le2n^{a+4K_0}`$. For $`t\ge2n\log n`$ sum eigenprojections instead. In the induced sum norm,

```math
 \begin{aligned}
 \|Z^t(I-P)\|
 &\le \sum_{l=m}^n\binom nl (1-l/n)^t
 \le \sum_{l=m}^n \exp(-lt/(2n))
 \le 2\exp(-mt/(2n)),\\[0pt]
 \|h_t Z^t(I-P)\|
 &\le 4 n^a \exp(-t/n).
 \end{aligned}
```

The middle estimate uses $`n^l\le\exp(lt/(2n))`$. The tail sums to $`O(n^{a+1})`$. Combining the three bounds proves (1) for large $n$. For the finitely many smaller sizes at fixed $a$, the direct projection bound $`2^n n^a`$ suffices. This proof does not assume that the reciprocal power series converges at the top degree.

## Sample conversion and computation

Use the empirical histogram of the $M$ noisy totals. Its expected sum error is at most $`\sqrt{(n+1)/M}`$ by summing standard deviations and using Cauchy–Schwarz. Multiply by $`B^{-1}`$ and take a nearest histogram in sum norm. The expected TV error is at most $`L\sqrt{(n+1)/M}`$, since projection costs at most a factor of two in sum error. Taking $`M\ge 1024(n+1)L^2`$ gives expected error at most $`1/32`$. Markov's inequality proves the learning guarantee. For simulation, draw from the fitted histogram and use the known uniform conditional word law. Convexity gives unconditional TV at most $`1/32`$. The optimum distance to a fixed mixture class changes by at most the TV between histograms, by lifting and the triangle inequality. Testing the fitted distance at $`1/4`$ therefore suffices.

For rational inputs of polynomial bit length, all count probabilities can be formed in polynomial time. For clean count $k$, take the coefficient of $`s^k t^j`$ in

```math
 \prod_i\big(1-q_i+q_i t+s(q_i+(1-q_i)t)\big)
```

and divide by $`\binom nk`$ to obtain $`B_{jk}`$. Use multiplication of bivariate coefficient tables. A product of the input denominators and a binomial factor suffice in each column. Exact inversion and computing $L$ take polynomial bit time by elimination and determinant bounds. Clip negatives and renormalize the positive part for the projection, since the inverse preserves the sum. The conditional simulator selects a uniform subset and samples each complementary pair independently from the three allowed patterns. Exact rational sampling has polynomial expected bit cost in this regime. The representation decision permits unlimited computation. For example, positive pairwise laws have positive real multiplicative parameters for each linear and quadratic bit monomial and a finite partition sum. Infimizing TV over positive parameters already gives the closure distance. A strict threshold with slack can be tested by real polynomial inequalities after clearing denominators, with no efficiency claim.

For necessity let $E$ have independent pairs with masses $`1/2`$ on $`11`$ and $`1/6`$ on each other value. Let $`H_0,H_1`$ condition $E$ on even and odd $K$. Their indicator readings have densities relative to uniform

```math
 1+(-1)^{j+\sum_i y_i}A
 \quad\text{under } H_j,\qquad 1\quad\text{under }E.
```

Indeed a parity character multiplies by each $`d_i`$ under the independent flips, then survives every permutation. Thus the TV to the uniform experiment on $M$ independent words is bounded by
$`\tfrac12\sqrt{(1+A^2)^M-1}`$
by the second moment of the product likelihood ratio. The two parity experiments are within twice this by the triangle inequality. Learning separates them by estimated even mass, and a single fresh simulated word must have parity probability gap at least $`3/4`$. For the representation decision use $E$ against $`H_0`$. The former is one quadratic component. For the latter the [interior parity argument](j20-sensors.md#why-the-representation-decision-separates-these-same-inputs) uses [DEPEND (1)](j20-depend-biased.md) at `56a873135`, [checked](j20-check-biased.md) at `c71089d60`. All four frequencies exceed $`1/12`$ with probability tending to one. On that interval each interior column at zero boundary budget has unimodal intersection weights with maximum interior atom $`O(n^{-1/2})`$, by the adjacent ratio bound there. Its even mass inside is at most $`1/2+o(1)`$ by alternating summation. Boundary atoms miss the interval. The necessary approximation therefore costs at least $`1/2-o(1)`$ TV at any subexponential label budget. Using $E$ attains $`1/2`$. Each required distinction has constant probability gap, forcing $`M=\Omega(A^{-2})`$. A blind device would make all these experiments identical.

## Composition and limits

* The shift can be replaced by any permutation, even one selected from the observed vector, for the upper bound based on totals. The lower bound holds for any randomized postprocessing of the readings by data processing. Aligned readings generate shifted ones at no sample loss, and the latter give the count for free. In the polynomial regime, learning from totals and drawing a new word also simulates a **fresh** aligned reading after applying the known channels. This does not recover site identities for a given draw.
* Independent parallel devices multiply the parity factor. Independent successive flips on the same site with known routing multiply its reliability. Inserting permutations between stages also leaves parity unchanged, but the proof of (5) needs one independent product channel or a fixed equivalent one. Repeating readings of the **same** word need not fit that model. At fixed common noise the [repetition test](j20-synth-repeats.md) distinguishes logarithmic aligned repetitions from order $`n/\log n`$ anonymous repetitions for polynomial sample learning and gap testing.
* With identical reliabilities the inverse is the restriction of the product inverse of the bit channels. Each local inverse has induced sum norm $`1/d_i`$, so $`L=1/A`$ by parity. Equality can fail for totals. With six perfect sites and two of reliability $`1/2`$, the inverse column for noisy count zero has last entry $`-13077/38537477888`$ and sum norm $`4+13077/19268738944`$, strictly above four. This refutes an exact norm transfer, without implying a distinct optimal statistical rate.
* The shifted vector can convey information beyond the total. For reliabilities $`(1,1,1/2,1/2)`$ and clean count zero, two noisy ones must be adjacent on the cycle. Clean count two allows opposite ones too. Thus the conditional pattern given total two depends on the source.

## Sources and checks

[Diaconis, Graham and Morrison, Section 2, (2.1)–(2.2)](https://fanchung.ucsd.edu/ron/papers/90_02_hypercube_random_walk.pdf#page=6) give Fourier inversion by Hamming shells. This diagonalization alone leaves the inverse sum norm open. The disk and projection argument supplies the bound needed here. [Polyanskiy, Suresh and Wu v3, Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) addresses atom accuracy in noisy population recovery, a different target from whole-histogram inversion under heterogeneous devices. Priority is open.

[Python](j20-synth-shifts.py) checks 82 exact four-site shifted experiments, 81 small count inversions, the strict norm control and nine more homogeneous or uneven profiles through 32 sites, including one reliability $`n^{-7}`$. It checks (3)–(5) on all grid points and at two rational points outside the grid for these inversions and reconstructs every column by the Krawtchouk transform. [Lean](j20-synth-shifts.lean) checks the centered bit identity, factor division, scaling cancellation, recurrence majorant and summable exponent inequality at trust zero. The first three use `propext` and `Quot.sound`, the others also `Classical.choice`. The complex analytic, Fourier, statistical and representation steps are by hand. Independent verification remains open.

```sh
python3.13 -B metrics/information-dec20b/j20-synth-shifts.py
p="$PWD/metrics/information-dec20b/j20-synth-shifts.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
