# Cubic width unless the shared nonlinear dimension reaches counting order

**Author improvement to (33)–(38) at `c7d5d585d10e4189baa2d00594d1f628d359312c`.** The [short intersection argument](intersection.md) gave a loss of $`\ln L`$ for a cubic width consequence. Two disjoint sets of compensating cells and classical binary entropy convexity remove that loss. In the exact model and with **all permissions** of that argument, at every fixed column tuple $B$,

```math
                  \boxed{\quad \frac{r}{m^3}+\frac{H_B}{NL}
                                   =\Omega(1).\quad}                 \qquad (39)
```

Recall that $`H_B`$ measures the common row-function dimension of the combined raw groups modulo affine functions on the original signature fiber. It allows arbitrary cancellations within a group and linear mixing across groups. The statement holds separately on the other side. Thus if all active input readings at just one column are affine plus combinations of $o(NL)$ arbitrary row functions on its fiber, width is $`\Omega(m^3)=\Omega(D^{3/2})`$. The same follows if the bound holds only for the rows of the combined raw contributions there.

In fact for each fixed $`\epsilon\in(0,1)`$ there is $`\kappa_\epsilon\gt0`$ such that if $`\epsilon N`$ cells have $`b_i\le\kappa_\epsilon m`$, then $`H_B=\Omega_\epsilon(NL)`$. Taking $`\epsilon=1/2`$ gives (39), since $`\sum_i b_i\le r`$. The sharper leading constant in (33) still uses the stronger premise there. The counting-cost payment itself satisfies the small $`b_i`$ hypothesis irrespective of the decomposition. The conclusion on $`H_B`$ has the order of the **entire width** in that payment. Charging each new independent function another time would be invalid.

## A binary entropy estimate

Use natural logarithms, binary entropy $h$, entropy $`\mathcal E`$ and mutual information $`\mathcal I`$. For a random binary vector $Z$, fixed binary vector $v$, and independent Bernoulli bit $`X_x`$ of parameter $x$, write

```math
       d_x(Z,v)=\mathcal E(Z+v X_x)-\mathcal E(Z)
                  =\mathcal I(X_x; Z+v X_x) .
```

Binary vector additions here are modulo two. Adding independent noise to $Z$ decreases this quantity weakly by data processing. We also use

```math
        \frac{d_q(Z,v)}{h(q)}\le\frac{d_p(Z,v)}{h(p)}
                     \qquad(0\lt q\le p\le1/2).                     \qquad (40)
```

For $v=0$ this is immediate. Otherwise partition into pairs $`\{z,z+v\}`$. Addition by $`v X_x`$ leaves the pair unchanged. Conditional on any pair of positive probability with smaller conditional mass $s$, the entropy gain is $h(s+(1-2s)x)-h(s)$. As a function of $h(x)$ this is convex and zero at zero. Its secant slope from zero is therefore nondecreasing. Average with the fixed probabilities of the pairs.

The scalar convexity is classical, see [Cheng v2, Lemma 1, p. 2](https://arxiv.org/pdf/1409.1668v2#page=2), with the history of [Wyner and Ziv, 1973, Part I](https://doi.org/10.1109/TIT.1973.1055107). For completeness, with $c=1-2s$ and $z=1-2x$ the derivative with respect to $h(x)$ is

```math
                     c\,\frac{\mathrm{arctanh}(cz)}{\mathrm{arctanh}(z)} .
```

On $`0\lt z\lt1`$ this is the weighted average of $`c^{2j+2}`$ with weights proportional to $`z^{2j+1}/(2j+1)`$ for $`j\ge0`$. Increasing $z$ shifts weight toward the larger indices, so the average decreases weakly. Indeed the weight ratios for the larger $z$ form an increasing sequence, with nonpositive covariance with the decreasing sequence being averaged, by pairing two independent indices. This gives the required monotonicity in $x$, with endpoint values by continuity. The convexity itself is not a new claim.

## Three disjoint sets of cells

Take **any** $S$ of $`n\ge\alpha N`$ cells with $`\alpha\in(0,1)`$ fixed, and binary linear signature $H$ of rank $`a\le256(N/L)\ln L`$. As before $`N=m^2`$ and $`L=\Theta(\log m)`$. We prove that there exist zero-signature words $E,F$ supported in $S$ with

```math
 \begin{aligned}
        |E|+|F|&=O_\alpha(N/L),\\[0pt]
        |E\cap F|&\le512m,\\[0pt]
        \mathrm{rank}_{\mathbb F_2}(E\cap F)&\gt\alpha m/2^{20}.
 \end{aligned}                                                       \qquad (41)
```

Write $`k=\lfloor n/3\rfloor`$, $`p=2^{20}/(\alpha L)`$, $q=128m/k$, so eventually $`0\lt q\le p\le1/2`$. Choose disjoint sets $T,U,V$ of size $k$ uniformly in $S$. Conditional on the sets, take independent binary vectors $X,Y,Z$ with independent bits of parameter $q$ on $T$, $p$ on $U$, $p$ on $V$, respectively, zero elsewhere. Observe the pair

```math
                            W=(HX+HY,HX+HZ).
```

The sets can be chosen so that

```math
                \mathcal E(X\mid W)\ge 0.99 k h(q).                  \qquad (42)
```

To prove this, first use $p$ on all cells in a uniformly random ordering of $S$. Consider successive increments of the entropy of the signature of the bits in the prefix, averaging the entropy for fixed sets rather than mixing their laws. The expected increments are nonincreasing. Given a prefix and the next two cells, adding noise from the first can only reduce the information gain of the second, and the two are exchangeable. The sum of the increments is at most $`a\ln2`$. In particular for a random $U$ and a random cell $i$ outside it, with $`H_i`$ the signature column,

```math
                    \mathbb E\, d_p(HY,H_i)\le a\ln2/(k+1).
```

The same holds with $V,Z$. Sum over $`i\in T`$ and fix disjoint sets with the sum of both sets of gains at most $`2a\ln2`$. All subsequent entropies use these fixed sets.

The two observations are independent conditional on $X$. Subadditivity therefore gives $`\mathcal I(X;W)\le\mathcal I(X;HX+HY)+\mathcal I(X;HX+HZ)`$. In each term telescope the entropy increase from adding the bits of $X$ one at a time, keeping the old noise and all earlier added bits independent of the next bit. Dropping the earlier independent noise upper bounds each increment. By (40),

```math
 \mathcal I(X;W)
   \le\sum_{i\in T}(d_q(HY,H_i)+d_q(HZ,H_i))
   \le 2a\ln2\,\frac{h(q)}{h(p)}\lt0.01k h(q).
```

Indeed $`k\ge\alpha N/4`$ and $`k h(p)\ge 2^{18}(N/L)(\ln L-O_\alpha(1))`$. This proves (42). The two compensations have disjoint supports, while what they hide can be far sparser than either compensation.

## From conditional entropy to a small overlap

Put $`\mu=kq=128m`$, $`j=\lfloor\alpha m/2^{20}\rfloor`$. A typical triple has $`|X|\le2\mu`$, $`|Y|,|Z|\le2kp`$, and at most $`\mu/4`$ ones of $X$ in every union of $j$ rows and $j$ columns. Such a region occupies at most $`2jm/k\le1/16`$ of $T$. The atypical probability is $`\exp(-\Omega(m))`$, by the same binomial tails as in [the proof of (37)](intersection.md#a-second-difference-seen-only-on-the-first-one). In particular the regional union bound is $`4^m(\mathrm e/4)^{\mu/4}`$.

If at each value of $W$ all typical $X$ differed by binary rank at most $j$ from one typical reference there, the pivot record in that proof would bound the number of such $X$ by

```math
                  4^m\sum_{u\le\mu/4}\binom ku
                      \le 4^m(4\mathrm e/q)^{\mu/4}.
```

Record the row and column sets of a maximum invertible minor of the difference, then the ones of $X$ on their union. Those entries and the reference determine the difference by row and column interpolation. A typicality flag and the full $k$ bits on failures give

```math
      \mathcal E(X\mid W)
       \le\ln2+m\ln4+(\mu/4)\ln(4\mathrm e/q)+k\ln2\,\exp(-\Omega(m))
       \le (1/4+o(1))\mu\ln(1/q),
```

contrary to (42). Take two typical triples with the same $W$ and their $X$ difference of rank above $j$. Use primes for the second triple. Set

```math
               E=X+X'+Y+Y',\qquad F=X+X'+Z+Z'.
```

Both signatures vanish. Their support intersection is **precisely** the support of $X+X'$, since the three sets are disjoint. It has at most $`4\mu=512m`$ cells. Also $`|E|+|F|\le8\mu+8kp`$, as required. This proves (41).

## Apply the three actual changes

For the stronger assertion preceding (40), start with $`\epsilon N`$ cells with $`b_i\le\kappa_\epsilon m`$, rounding up. Until half have been frozen in [(35)](intersection.md#one-endpoint-and-three-differences), remove the at most $3a$ short-check cells as in that proof when choosing the test. Apply (41) on the remaining cells with $`\alpha=\epsilon/3`$, using the enlarged signature in the gate case. Then (36) gives

```math
         \alpha N/2^{20}
               \lt 512\kappa_\epsilon N+
                  O_\epsilon(N/L)\max_{i\in I} q_i(I)+o(N).
```

The last error uses the [short gate exposure bound (31)](residual.md) on all three differences, valid for any fixed constant in the weight cutoff. Take $`\kappa_\epsilon=\alpha/2^{31}`$. One cell has quotient dimension $`\Omega_\epsilon(L)`$ on this slice. Freeze it and iterate (35). This proves (39), separately on either side. Only the rank of a test at a single endpoint was used. The tests need neither large coefficients nor independence in the actual signed data.

A full assignment with $`H_B`$ of counting order at **every** endpoint is still possible as far as this argument goes. A different pattern of numerical supports can also remove the cell groups or the short-difference control on the exceptional positions. These are distinct gaps.
