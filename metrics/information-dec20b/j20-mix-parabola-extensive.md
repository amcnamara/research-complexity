# Exponential cost in visible length for one parabolic level

MIX · `j20-mix-parabola-extensive` · 21 December 2026 UTC · start `312e3a587`. Hand proof with exact finite tests and partial Lean. Independent verification and priority open.

## Decision

**Yes.** Write $`m\ge2`$, $`d=2m+1`$, $`N=m+5d=11m+5`$. All $N$ bits are visible and initially independent fair bits. Take an ordinary unsigned $m$-bit integer $X$ and five unsigned $d$-bit registers $`R_1,\ldots,R_5`$ on disjoint bits. The two affine measurements are $X$ and

```math
 Y=R_1+R_2+R_3+R_4+R_5-2^{d-2}.
```

Let $F$ be the single level $`Y=X^2`$ and $P$ the uniform law on $F$. For a mixture $Q$ of $M$ visible quadratic Gibbs laws with whole-word overlap $`\rho=1-\mathrm{TV}(P,Q)`$,

```math
 M\ \ge\ 2^{-17}\rho^2\left(\frac{1024}{867}\right)^{m/2}. \qquad (1)
```

The designer knows both measurements and the target. The generator draws one hidden label and samples one visible word under the chosen quadratic score. Allow arbitrary fields, all interactions between pairs of bits, strengths, weights and limits. Computation, precision and randomness are free. No register or carry bit is available outside the charged word. The bound includes components assigning probability outside the level. Hence at TV $`1/8`$ the log count is $`\Theta(N)`$, and a subexponential list has exponentially small overlap.

In the other direction $`2^m`$ labels suffice exactly in closure. Choose the input according to its actual marginal and impose its bits and the required register sum by negative squares of affine discrepancies. This gives the correct uniform conditional law and can use finite coefficients to any positive tolerance. The same rates hold at intermediate lengths by adding up to ten unused fair bits.

Every coefficient of $`X,Y`$ is an integer with $`O(N)`$ bits. The cross-coefficient matrix of $`Y-X^2`$ on any disjoint sets of coordinates has rank at most one by expansion of the square. [The earlier separated-digit construction `a12020c01`](j20-mix-parabolic-level.md) used a quadratic number of coordinates to display all pair signs. Here redundant addition uses linear space. The output measurement is the sum of five registers with an offset. The result leaves the ordinary single-register graph of squaring open.

## A leakage bound for an arbitrary support

For a nonempty set $F$ of binary words, define $`F_s=\{w:w,w\oplus s\in F\}`$ for every bit mask $s$. The mask splits coordinates into unchanged and changed parts. Suppose that on each nonempty $`F_s`$ there is a value $`J_s(w)`$ recoverable from **either** part of $w$ given $s$. Write $`f_s`$ for the largest fiber size of this value, zero for an empty section. Then for the uniform target on $F$,

```math
 \rho\le \sqrt{M}\left(\frac{\sum_s f_s}{|F|^2}\right)^{1/4}. \qquad (2)
```

This is the one-step Cauchy argument of [`28b3a8adf`, (A)](j20-check-linear-support.md#a-direct-power-inequality), used here with a nonlinear support. The fibers may be strict subsets of the products of their projections.

Indeed, draw two independent words from a positive component $q$. Given their difference mask $s$ of probability $`p_s`$, the first-word law $`q_s`$ has mass $`q(w)q(w\oplus s)/p_s`$. It is a product $`q_A q_B`$ over unchanged and changed coordinates. In sign notation each interaction across the mask cancels between the two scores. The normalization uses the entire cube.

For each value $j$ of $`J_s`$, let $`A_j,B_j`$ be the two projections of its fiber. The $`A_j`$ are disjoint, and the $`B_j`$ are disjoint as well. Cauchy–Schwarz inside each fiber and then across fibers gives

```math
 \sum_{w\in F_s}\sqrt{q_s(w)} \le\sqrt{f_s}\sum_j\sqrt{q_A(A_j)q_B(B_j)}\le\sqrt{f_s}.
```

Group ordered pairs in $F$ by mask and use Cauchy–Schwarz again,

```math
 \left(\sum_{w\in F}\sqrt{q(w)}\right)^2 =\sum_s\sqrt{p_s}\sum_{w\in F_s}\sqrt{q_s(w)} \le\sqrt{\sum_s f_s}.
```

The bound extends to limiting components by continuity. Bound the pointwise minimum by the geometric mean. For mixture weights $`\pi_i`$ use subadditivity of the square root and $`\sum_i\sqrt{\pi_i}\le\sqrt M`$ to obtain (2). Extra unconstrained bits multiply the sum of the fiber bounds by four per bit, two choices of mask times two choices of first bit. The denominator scales identically.

## The common value

Fix the mask $s$, with input portion $t$. For the first word write $`X=a+b`$, splitting the weighted input bits into unchanged and changed portions. For the second word $`X'=a+b'`$, where $`b'`$ is obtained by complementing the bits contributing to $b$. If $`t\ne0`$, uniqueness of binary notation gives $`b\ne b'`$. Legality of both words forces

```math
 Y-Y'=(b-b')(2a+b+b'). \qquad (3)
```

All unchanged register bits cancel from $`Y-Y'`$. Thus the changed portion alone determines $a$ from (3), including its entire string of unchanged input bits. The unchanged portion exhibits that string directly. Take $`J_s=a`$ in this case. For $`t=0`$ take a constant value.

At fixed $s$ and common value, the number of candidate first inputs is therefore at most $`2^{|t|}`$ if $`t\ne0`$, where $`|t|`$ counts changed input bits. It is at most $`2^m`$ if $`t=0`$. Summed over all input masks these bounds give $`3^m-1+2^m`$.

## Five registers and the size of a fiber

Fix one candidate first input, hence both inputs. Denote the required sums by $`u=X^2+2^{d-2}`$ and $`u'=(X')^2+2^{d-2}`$. Write $`c,e`$ for the unchanged and changed contributions to the first register sum, and $D$ for the sum of the positional weights of the changed register bits. Then

```math
 c+e=u,\qquad c+D-e=u'.
```

Both $c$ and $e$ are fixed. This separates the two sums as integers with all carries included.

Call a digit column homogeneous if all five register bits there change, or all five stay fixed. Let $h$ count such columns. In each column select one pivot bit on each nonempty side of the mask. There are $`2d-h`$ pivots. After all nonpivots are fixed, the required residual sum on each side has at most one assignment to its pivots since their positional weights are distinct powers of two. Thus there are at most $`2^{3d+h}`$ output completions.

Among the 32 masks for each column, two are homogeneous. Summing the bound over all register masks and then using the input count gives

```math
 \sum_s f_s\le (3^m-1+2^m)2^{3d}(30+2\cdot2)^d =(3^m-1+2^m)272^d. \qquad (4)
```

For the denominator, any input allows four registers to vary independently in $`[0,2^{d-4})`$. Their sum is below $`2^{d-2}`$ and the required total lies in $`[2^{d-2},3\cdot2^{d-2})`$. The fifth register can always complete it uniquely. Hence $`|F|\ge2^{m+4d-16}`$. Conversely the first four registers and the input determine the fifth, so the level has probability at most $`2^{-d}`$.

Combining these counts,

```math
 \frac{\sum_s f_s}{|F|^2} \le 2^{32}\frac{3^m-1+2^m}{4^m}\left(\frac{17}{16}\right)^d \le 2^{34}\left(\frac{867}{1024}\right)^m .
```

Here $`d=2m+1`$ and $`(3/4)(17/16)^2=867/1024\lt1`$. Apply (2) to prove (1).

## Scope and significance

[Hansen and Podolskii, Theorem 7](https://cs.au.dk/~arnsfelt/Papers/exactcircuits.pdf#page=4) permits a disjoint decomposition of a single affine threshold into exact affine tests, giving [polynomial mixture size for affine intervals](j20-mix-interval.md). [Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) prices exact model inclusion by supports. The construction above separates the parabolic case at fixed positive error for one particular law under the same unrestricted visible quadratic comparison. Its conditional products use the entire proposal, so a support count for exact components alone would be insufficient.

Neither the [growing real cut rank obstruction `05abac230`](j20-mix-minor.md) nor the [nonrare spectral band comparison](j20-mix-spectral-tail.md) applies. The depth-one comparison of [`b9ff2916a`](j20-depend-linear-support.md) with [`28b3a8adf`](j20-check-linear-support.md) supplies the split. The new calculation is the common value and its simultaneous fiber count for a linear number of register bits. Archive and primary searches for quadratic mixture bounds, parabolic sections and digit constraints found no direct resolution of this case. Priority is unresolved.

## Verification

[Python](j20-mix-parabola-extensive.py) counts the fibers independently by coefficients of bounded subset-sum polynomials. At $`m=2`$ it groups masks by the numbers of flips in each digit column, uses all 31,104 classes including input masks and checks the weighted count against all $`9{,}015^2=81{,}270{,}225`$ ordered legal pairs. The sum of the actual fiber maxima is $`78{,}963{,}605`$. This small instance does not certify an asymptotic rate. A smaller auxiliary case checks the grouping against direct word enumeration. The last arithmetic comparison is tested exactly at 1,023 lengths.

[Lean](j20-mix-parabola-extensive.lean) checks equality of the recovered input values in (3), uniqueness of the separated sums, the projected-class Cauchy bound given class estimates and the rational decay factor. The pinned toolchain with `--trust=0` reports only `propext`, `Classical.choice` and `Quot.sound`. The general counting, component factorization and mixture argument remain handwritten.
