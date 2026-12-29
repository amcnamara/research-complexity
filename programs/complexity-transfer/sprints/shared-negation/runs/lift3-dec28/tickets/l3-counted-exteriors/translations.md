# A coupling by integer translations

**GUARD · reuse · candidate.** The proof of [the square-root estimate](scale.md) paid a factor exponential in the number of cells while using the largest movement of any coordinate. Here is a way to avoid that loss. Its purpose is to reach a **linear** number of cells in the width. All convolutions in this argument are comparisons of probability laws. No randomness or smoothed input is available to a circuit.

Fix a common raw pattern on $`|A|\le cM/8`$ coordinates as in [the joint comparison](joint.md). For either weight and sign write $\lambda$ for the conditional distribution of the remaining counts and $\sigma$ for the corresponding uniform slice distribution. Use $`2\le s\le 2\log_2 M`$ cells of comparable sizes

```math
            M/(3s)\le r_j\le 6M/s,\qquad \sum_j r_j=N-|A|.
```

Both counts have total $k$ on this remaining set. Use the sum-$`k`$ integer lattice with maximum distance. Let $`b_*\le b\le \log_2 M`$ be integral, for an absolute, sufficiently large $`b_*`$. We will show, uniformly for every set $B$ of feasible vectors,

```math
              \lambda(B)\le \sigma(B^{4b+1})+M^{-\Omega(b)}.        \qquad (31)
```

Superscripts denote closed neighborhoods. In particular the exponent can exceed any prescribed constant by taking $`b_*`$ large enough. The estimate also holds trivially for a single cell. We use just three properties of [the laws](slices.md).

1. The means of each multilinear monomial of degree at most $`cM/2`$ on the remaining bits agree within $`2^{-M/60}`$.
2. Both laws have mass $`\exp(-\Omega(M^{1/3}))`$ or less outside vectors within $`M^{2/3}`$ of the uniform coordinate means. Call the latter vectors typical. This is the uniform slice tail estimate times the density bound $`2^{O(g^2)}`$.
3. Within distance $`M^{1/6}`$ of the same typical vector, any two integer vectors of the correct sum have uniform probabilities within a factor two, and are feasible. Indeed all capacities and their mean fills and slacks are $`\Omega(M/s)`$. Each unit transfer changes the product of binomial coefficients by a factor $`1+O(sM^{-1/3})`$ by cancellation of the common odds, and $`O(s M^{1/6})`$ transfers suffice.

## Frequencies that the two laws already share

Use period $`Q=8M`$ and representatives $`[-Q/2,Q/2)`$. Write frequencies as angles $`\theta_j=2\pi l_j/Q`$ with these representatives for $`l_j`$. For some fixed $`\tau,\gamma\gt0`$, if fewer than $`\gamma s`$ coordinates have $`|\theta_j|\gt\tau`$, then

```math
     \left|\mathbb E_\lambda e^{i\sum_j\theta_j X_j}
                -\mathbb E_\sigma e^{i\sum_j\theta_j X_j}\right|
                    \le 2^{-\Omega(M)} .                          \qquad (32)
```

Indeed $`\sum_j r_j|\theta_j|\le (2\tau+6\pi\gamma)M`$. Take the coefficient at most $`c/100`$ where $`c=2^{-16}`$. Truncate the exponential Taylor series after degree $`\lfloor cM/2\rfloor`$. The remainder is exponentially small by the factorial bound, and the sum of absolute coefficients in the original bits after reducing powers is at most $`\exp(cM/100)`$. Property 1 proves (32). This argument includes a few wholly arbitrary frequencies in the same comparison.

## Compact noise and its high frequencies

Let $p$ be the probability on this circle of integers given by the sum of $`2b`$ independent fair bits minus $b$. It has support in $`[-b,b]`$, $`p(0)\ge1/(2b+1)`$ and Fourier transform $`\cos^{2b}(\theta/2)`$. Write it as $`p=p_0+h`$ with signed real kernels such that

* $`\widehat p_0`$ vanishes outside $`|\theta|\le\tau`$, $`\sum h=0`$, and both transforms have modulus at most one.
* With $`U=\lfloor M^{1/8}\rfloor`$, some fixed $`a\gt0`$ and $b$ sufficiently large,

```math
  \sum_z (1+|z|)\frac{|h(z)|}{p(0)}\le e^{-ab},\qquad
  \sum_{|z|\gt U}\frac{|h(z)|}{p(0)}\le M^{-\Omega(b)}.              \qquad (33)
```

For the construction take an even cutoff $\chi$ between zero and one, zero through $`\tau/2`$ and one at and beyond $\tau$. Convolve the periodic indicator of $`|\theta|\ge3\tau/4`$ with $`b+2`$ copies of the uniform density on $`[-\tau/(4(b+2)),\tau/(4(b+2))]`$. This gives such a cutoff with derivative of order $`j\le b`$ at most $`(C b)^j`$ in absolute value. For each derivative take the difference of two translates divided by the interval length, using a fresh interval factor and leaving at least two undifferentiated. Sample $`\chi\widehat p`$ on the frequency grid to define $`\widehat h`$. Its absolute value is at most $`\cos^{2b}(\tau/4)`$. Its continuous periodic extension has derivative of order $b$ at most $`(C' b)^b`$ by the product rule since the derivatives of the probability transform have bounds $`b^j`$.

The inverse discrete Fourier average gives the same small supremum bound on $`|h(z)|`$. Taking $b$ cyclic differences on the grid instead multiplies the inverse coefficient in modulus by $`|1-e^{2\pi i z/Q}|^b`$, and differences have size at most $`(2\pi C' b/Q)^b`$ by iterating the integral of the derivative. Thus for $`z\ne0`$ we also have $`|h(z)|\le (C'' b/|z|)^b`$. Sum the first bound up to a sufficiently large fixed multiple of $b$ and the second thereafter. This gives both estimates (33), also when $b$ is a large constant.

## Returning to the prescribed total

For a vector $z$ of representatives define

```math
 R_i(l)=\left\lfloor\frac{l+i}{s}\right\rfloor,\quad 0\le i\lt s,
 \qquad \Pi_k(z)=z-R\left(\sum_i z_i-k\right).
```

The entries of $`R(l)`$ sum to $l$, also for negative $l$, and $`R(l+s)=R(l)+\mathbf 1`$. After adding a compact noise vector $u$ to a starting count $x$ the result is $`x+u-R(\sum u_i)`$, with movement at most $`2b`$. Here and below ordinary addition agrees with the cyclic one for shifts of size at most $`U+b`$. Use $X,Y$ for the images of $\lambda,\sigma$ under this independent product noise followed by $\Pi_k$. The images are measures on the full sum-$`k`$ lattice, without imposing capacities.

Expand $`p^{\otimes s}`$ by $`p_0+h`$. Terms using $h$ on fewer than $`\gamma s`$ cells have combined output discrepancy of total absolute mass $`2^{-\Omega(M)}`$ by (32). Indeed before projection every Fourier coefficient of each difference is either zero or bounded by (32). There are $`Q^s 2^s=2^{o(M)}`$ frequency and term choices. Projection cannot increase the sum of absolute masses. In the remaining terms expand every other factor $`p_0=p-h`$. We obtain terms

```math
     c_J \bigotimes_{i\in J} h\ \bigotimes_{i\notin J}p,
          \qquad |J|\ge\gamma s,\qquad |c_J|\le2^{|J|}.          \qquad (34)
```

Here tensor factors occupy their original coordinates. For fixed $J$ and vector $v$ on $J$ extended by zeros, let

```math
                  w_{Jv}=|c_J|\prod_{i\in J}\frac{|h(v_i)|}{p(0)}.
```

By (33) for a fixed $`a'\gt0`$, enlarging $`b_*`$ as needed,

```math
 \sum_{J,v} w_{Jv}(1+\|v\|_\infty)
       \le e^{-a'bs},\qquad
 \sum_{J,v:\ \|v\|_\infty\gt U} w_{Jv}\le M^{-\Omega(b)}.            \qquad (35)
```

For the first bound use $`1+\|v\|_\infty\le\prod_{i\in J}(1+|v_i|)`$, and sum at most $`2^s`$ terms bounded by $`(2e^{-ab})^{\gamma s}`$. For the second, designate one large coordinate, using the second bound of (33) there and the first on all others. The remaining factor is at most $`2s(1+2e^{-ab})^{s-1}`$, absorbed because $`s=O(\log M)`$ with a fixed constant. In the application $`s\le 2\log_2 M`$ can be imposed by reducing the constant on the number of cells.

We record two estimates with the **same** nonnegative translation weights $E$ on the sum-zero lattice, with support of radius $`O(U)`$ and total mass $`\epsilon\le1/16`$. For convolution write $`(E*Z)(y)=\sum_t E(t)Z(y-t)`$. There is a nonnegative error $e$ with total mass at most $`M^{-\Omega(b)}`$ such that

```math
                 X\le Y+ E*(X+Y)+e .                              \qquad (36)
```

Also, for any nonempty $B$ of feasible counts, let $`C=B^{2b}`$ and $`W=B^{2b+1}\setminus C`$ in the full sum lattice. Then

```math
          X(C)-Y(C)\le (E*(X+Y))(W)+M^{-\Omega(b)}.               \qquad (37)
```

To prove both, write $u$ for the compact shifts outside $J$, zero on $J$. Let $`y_0=\Pi_k(x+u)`$. For either starting law the measure of $`y_0`$ with those outside draws is at most $`p(0)^{-|J|}`$ times the corresponding compact image $X$ or $Y$, by keeping the term in which all the shifts on $J$ were zero. This accounts for the full denominator in $`w_{Jv}`$ **once**. Discarding $`\|v\|_\infty\gt U`$ costs the stated total error by (35). Otherwise

```math
       \Pi_k(x+u+v)-y_0
             =v-R(l+\sum_i v_i)+R(l),\qquad l=\sum_i u_i.
```

This displacement $t$ has sum zero, size at most $`2\|v\|_\infty+1`$, and depends only on $v$ and the residue of $l$ modulo $s$. For (36) add weight $`w_{Jv}`$ at each of these at most $s$ possible translations and take absolute values term by term.

For (37) use cancellation. For fixed $J,x,u$ subtract the indicator of $`y_0\in C`$ in every summand testing $`\Pi_k(x+u+v)\in C`$, **before** dropping the long shifts. Its total contribution vanishes because $`\sum h=0`$ and $J$ is nonempty. For each remaining displacement take one fixed path of unit transfers from zero to $t$ between its coordinate endpoints. Its length is at most $`s(2\|v\|_\infty+1)`$. Whenever the two indicators differ, the translate of this path by $`y_0`$ visits $W$, since distance to $B$ changes by at most one at a step. Add weight $`w_{Jv}`$ at every path offset for each residue. This pays all such terms by the compact image bound on $`y_0`$. The sum of both lists of weights is at most $`O(s^2)e^{-a'bs}`$ by (35), giving the required $E$. In particular high-frequency errors are paid only at an actual change in the set indicator.

## Closing the comparison

Put $`Z=X+Y`$. By (36), $`Z\le 2Y+E*Z+e`$. Substitute this bound successively in $`E*Z`$. For $`J_0=\lceil(\log_2 M)^2\rceil`$ the result is bounded by

```math
              2\sum_{j=1}^{J_0} E^{*j}*Y+e',
                 \qquad \|e'\|_1\le M^{-\Omega(b)}.
```

Indeed the tail has mass at most $`2\epsilon^{J_0+1}`$ and the errors cost at most $`\|e\|_1/(1-\epsilon)`$. The left side itself has negligible mass farther than $`O(U+b)`$ from all typical vectors by property 2 and the supports. At points $y$ within that distance all translates of $Y$ occurring in the sum are at most $`2Y(y)`$. Each uses the same mixture of translations of $\sigma$, all within $`O(J_0 U+b)\lt M^{1/6}`$ of a common typical point. Apply property 3. Thus the total contribution on $W$ is at most $`4\epsilon Y(W)/(1-\epsilon)+M^{-\Omega(b)}`$. Combining (37) with the compact support gives

```math
   \lambda(B)\le X(C)\le Y(C)+Y(W)+M^{-\Omega(b)}
          \le \sigma(B^{4b+1})+M^{-\Omega(b)}.
```

This is (31). The reserve now consists of a single layer of the **smoothed** uniform law. Terms with many small movements need no separate volume bound. The [finite matching argument](joint.md#charging-the-outer-ring) gives the claimed coupling of the original unsmoothed counts.
