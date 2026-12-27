# Exactly where a rate of convergence enters

Fix one nonnegative integer threshold $f$ computable in polynomial time on unary input with $`f(n)=o(\log(n+1))`$. Set $`U_\theta(0)`$ and $`W_\theta(n,0)`$ true at positive sizes. Call a total computable function $M$ on positive integers a rate if
```math
 n\ge M(r)\quad\Longrightarrow\quad r f(n)\le\log_2 n .
```
This is equivalent to a modulus for the stated little-oh limit, since $`\log_2 n`$ and $`\log_2(n+1)`$ are within a factor of two for $`n\ge2`$. All computability claims below may depend on the fixed threshold.

## Equivalence

The following are equivalent.

1. There exists a computable rate.
2. There exists a total computable $`N(\theta)`$ beyond which the exact answer is $`U_\theta(f(n))`$ for every sentence.
3. A computable threshold for **all yes** exists even just for the effective family of unbounded sentences $`\psi_r`$ in [the digit test](updates.md#one-good-selector-can-force-a-digit-of-any-fixed-width). That is, given $r$, one can compute a size after which every size qualifies for $`\psi_r`$.

For 1 to 2 use $`M(10q+6)`$ and the explicit bound on $`H_\theta(k)`$ from [the cutoff proof](cutoff.md#exact-size-and-effective-startup). The zero-count case is immediate. For 2 to 3, unboundedness gives every $U$ bit. For 3 to 1, any positive required count on a qualifying graph for $`\psi_r`$ forces
```math
 2^{r f(n)}\le n .
```
If the count is zero the inequality holds as well. Take the given threshold, increasing by one if necessary.

There is a related statement about running time. Use exactly the parent's direct branch that, at positive count with $`2k\le n\lt H_\theta(k)`$, exhausts the labelled graphs on that carrier if none succeeds. Charge at least one step per graph. On the remaining large sizes use the [computable table](cutoff.md#exact-size-and-effective-startup) for $U$. For this implementation, existence of a computable polynomial time bound from the sentence (including coefficients and degree) is equivalent to 1.

* With a rate, the enumeration branch can be bounded by finite simulation through the computed threshold. Charge the compilation of $U$, computing $f$ with its fixed polynomial, scanning the input, and the explicit size arithmetic. For example $H$ in binary has length $`O_\theta(k+1)`$ with effective constants, and one may reject $`2k\gt n`$ before computing it. The same conclusion applies to the parent's original fast branch and increasing fallback. Their iteration and table sizes are explicit, with the implicit fallback index now bounded by $`B_\theta`$.
* Conversely for this fixed $f$ take a constant $`n_0`$ past which $`2f(n)\le n`$, which exists by the promise. A fixed constant may be used in proving **existence** of a computable rate. For each $`\psi_r`$ compute a size beyond which the proposed polynomial is below $`2^{\binom n2}`$. For instance, majorize it by $`2^c(n+1)^d`$ with computable integers $c,d$ and take $`n\ge 2(c+d+2)`$, using $`\log_2(n+1)\le n`$. Above both cutoffs, a negative answer is impossible. Indeed all $U$ bits are true for $`\psi_r`$, so a negative instance has $`n\lt H_{\psi_r}(f(n))`$ and must exhaust all the graphs. This proves 3.

The running-time necessity applies specifically to literal exhaustive enumeration on the early branch. Other algorithms may avoid this cost. The issue is distinct from bounding the first impossible count, which the all-count decision resolves independently of $f$.

## A single polynomial-time example without a computable rate

Index deterministic machines on blank input by positive integers $e$, with effective binary descriptions. Use a standard encoding with polynomial-time decoding and polynomial overhead for a specified finite number of steps. Treat noncodes as machines that run forever and arrange that halting is first possible at step one. Let $`l=\lceil\log_2(n+1)\rceil`$. Normally set $`f(n)=\lceil\sqrt l\rceil`$. At a power of two $`n=2^m`$ with
```math
 m=2^e(2t+1),\qquad e,t\ge1 ,
```
test whether machine $e$ on blank input halts for the first time at step $t$. If so set
```math
 f(n)=\left\lceil\frac{m+1}{e}\right\rceil .
```
The representation of $m$ is unique when applicable. Both the index length and $t$ are bounded by $m$, and this test including construction of the finite simulation costs polynomial time on unary input. At most one exceptional size comes from any given $e$. For every fixed cutoff on $e$ there are only finitely many exceptions below it. Above it the ratio to $`m+1`$ is at most $`1/e+1/(m+1)`$. This proves the little-oh promise. Both candidate values tend to infinity on their respective ranges since $`e\le\log_2 m`$.

At any such halting exception,
```math
 e f(2^m)\ge m+1\gt\log_2(2^m).
```
A computable rate $M$ would therefore decide blank-input halting. At index $e$ inspect the finitely many possible exceptions below $M(e)$, or simulate through step $M(e)$ since $`t\lt 2^m`$. No first halt could escape that bound. This contradicts undecidability.

For this **fixed** threshold each $`\psi_r`$ still gives a cofinite unary language by the ordinary little-oh estimate, but there is no effective compilation of all of them to finite prefixes and constant tails. Even a compilation to arbitrary unary deterministic finite automata would give such a bound by following the unique orbit through its first repetition. The fixed rounded square root in the assignment has no such problem. Its explicit transition is given in [the main theorem](cutoff.md#exact-size-and-effective-startup).
