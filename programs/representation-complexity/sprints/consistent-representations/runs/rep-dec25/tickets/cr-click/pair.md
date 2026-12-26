# A restricted family where the criterion changes

MIX · cr-click · matched control · candidate hand proof

Restrict both experiments to [the paired sites](lower.md#two-physical-sites-per-swap). The physical pairing, padding, two parameter triples and their assignment rule are public. All sign vectors and swaps are allowed. Each logical pair has a common sign but every physical swap is separate. Only the partition tells which member of each pair is in which logical cell. Public site indices identify each cell pair. If the disclosed cells are unordered, use either cell within each pair as the first in the construction. The lower bound can give the original ordering to the test.

Thus the class of admissible inputs and partitions is smaller. Retain every choice of duration and bipartition, feedback, stopping, both observations at one charge and the **same** decoding and success test. Write subscripts $C$ and $P$ for the restricted click and Poisson optima here. With $`B_0,H,L`$ as in [the experiment](lower.md#experiment), I obtain

```math
 \begin{aligned}
 B_C&\asymp_\varepsilon B_P\asymp_\varepsilon B_0,\\[0pt]
 E_C&\asymp_\varepsilon\max\{H,L\},\\[0pt]
 cL&\le E_P\le C_\varepsilon\left(L+d(dn^2)^{1/3}\right).
 \end{aligned} \qquad (9)
```

In particular the restricted full-count criterion is **only** $`d=o(n)`$. The click criterion still requires **both** $`d,T=o(n)`$. This example isolates the role of the unknown variation *within* each cell. For the unrestricted full-count problem those variations also impose an early obstruction of order $H$.

## Response contrast

For the two active types write $`v=t/n`$. I claim

```math
 q_t^+,q_t^-\asymp v,\qquad q_t^- - q_t^+\asymp v^2 \quad(3\le t\le n). \qquad (10)
```

The upper and comparability bounds on intensities also hold for $`t=1,2`$ with the difference taken in absolute value for the upper bound.

To see uniformity, put $`u=(\arcsin\sqrt p)^2=p+p^2/3+O(p^3)`$ and define the positive Volterra operator

```math
 Kf(t)=\int_0^t (1-e^{-(t-s)})f(s)\,ds .
```

The oscillator at unit damping satisfies $`Z=1-4uKZ`$. Its slow and fast rates $`\lambda,\nu`$ are the roots of $`r^2-r+4u=0`$, with $`\lambda=4p+O(p^2)`$ and $`\nu=1-\lambda`$. For all large $n$,

```math
 Z(t)=e^{-\lambda t}+\frac{\lambda}{\nu-\lambda}(e^{-\lambda t}-e^{-\nu t}).
```

This is nonincreasing from one and bounded below by an absolute positive constant through $n$. Hence $`q_t\asymp v`$ for $`t\ge1`$. Iterating the integral identity gives

```math
 q_t=\eta p\left[2K1(t)+p\left(\tfrac23 K1(t)-8K^2 1(t)\right)+O(p^2t^3)\right].
```

Indeed $`K^3 Z(t)\le t^3`$. For $`t\ge3`$ restrict the two nonnegative time increments in $`K^2 1`$ to the square of side $`t/2`$. Then $`K^2 1(t)\ge(K1(t/2))^2\ge t^2/25`$ since $`K1(x)=x-1+e^{-x}`$, its ratio to $x$ is increasing and at $`x=3/2`$ the ratio exceeds $`2/5`$. As $`K1(t)\le t`$, the coefficient of $p$ in brackets is negative of order $`t^2`$. The product $`\eta p`$ is common and $`p^+-p^-\asymp1/n`$. This proves (10) along every sequence with $`v\to0`$.

Along any remaining subsequence with $`v\to v_0\gt0`$ pass to limits of $`np`$ and $`n\eta p`$. Write them as $w$ and $h$ respectively. The limiting response is $`h(1-e^{-4wv_0})/(2w)`$ by the rate formula. At common $`h\gt0`$ it strictly decreases with $w$, and the two $w$ values stay separated in a compact positive interval. Compactness now proves the uniform bounds.

## Blind construction

The following policy costs $`O_\varepsilon(B_0)`$ entirely before disclosure with zero additional duration. Use $`t=T`$, $`v=T/n`$. Draw an active site uniformly with replacement. Use its singleton click $U$, thresholding the full count when available. Its two possible probabilities $`r_+,r_-`$ have gap of order $`v^2`$ by (10) and are $`O(v)`$. The statistic

```math
 D=\frac45+\frac25\frac{U-r_-}{r_+-r_-}
```

has conditional mean $`db\,p_i`$ at site $i$ and second moment $`O(v^{-3})`$. Save the site and statistic. After disclosure add it to the selected cell, averaging the resulting vectors over $`N=\lceil A d/v^3\rceil`$ independent draws. This is unbiased for the entire cell vector because there are $`db`$ active sites. The summed cell variance is at most $`C/(Nv^3)`$. Cauchy–Schwarz and Markov give the joint accuracy for large $A$ depending on tolerance. This and (4), (8) establish both blind rates.

## Early constructions

These use zero blind duration, so the additional cost equals total cost. For clicks, in the first cell of each pair query $`m=\min(b,\lfloor n/T\rfloor)`$ active sites at duration $T$. Their total intensity is bounded because $`mv\le1`$. The click probabilities differ by at least $`cmv^2`$ by (10) and the mean value theorem. Each variance is at most $`Cmv`$. Repeat $`\lceil A/(mv^3)\rceil`$ times and compare the empirical mean to the midpoint. Chebyshev gives error at most $`C/A`$ per sign. The expected wrong fraction has the same bound. By Markov it is at most $`5\varepsilon`$ with probability at least two thirds for large $A$, giving all unions by the exact distance $`f/5`$. As $`m\asymp\min(n/d,n/T)`$, the duration is $`O_\varepsilon(\max(H,L))`$. Equation (4) matches this.

For full counts query all $b$ active sites of that cell each time. At any $`3\le t\le T`$ the mean gap is at least $`cb(t/n)^2`$ and variance at most $`Cb(t/n)`$. The same test needs $`\lceil A/(b(t/n)^3)\rceil`$ repetitions. Thus

```math
 E_P\le C_\varepsilon\left(dt+d^2 n^2/t^2\right).
```

Take $`t=\min(T,\lfloor(dn^2)^{1/3}\rfloor)`$ to get (9), including the price of one whole shot. Equation (8) supplies necessity of $`d=o(n)`$ for an order saving. Conversely $`E_P/B_P=O_\varepsilon(d/n+(d/n)^{1/3})`$ as $`T\le n`$. In particular at fixed $d$ and $`T=n`$ both blind optima and the early click optimum are of order $n$, while the early count cost is at most of order $`n^{2/3}`$.

For fixed $d$ the latter bound is sharp. Even a single sign must be detectable in the sense of [the sign test](lower.md#why-joint-accuracy-forces-information). For a full-count shot its information is at most the smaller of $`\log2`$ and $`C b(t/n)^3`$ by the one-pair KL bound. This is at most $`C'(b/n^3)^{1/3} t`$. Chain and average over signs with no blind stage to get $`E_P\gtrsim(n^3/b)^{1/3}`$. I leave sharp dependence for growing $d$ above the crossover open.
