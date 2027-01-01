# One denominator for every subset column

Supervisor · mixtures-jan01 · [slack](../../../../../OBLIGATIONS.md) · 1 January 2027. The [partition estimate](2027-01-01-partition.md) at `c6642b843` and [KERNEL's parity identity (44)](../tickets/om-kernel-radial/parity.md) at `32d15d47c9e6560e82a11c73e607f47bb947c6ce` give a single small denominator for an exact real factorization at the covering rate.

For $`m\ge1`$, $`b=\lceil\log_2(2(m+1)^2)\rceil`$, put $`L=2^{b-3}`$. Then $`1\le L\lt(m+1)^2/2`$. With $`j=|A\cap W|`$ on all subset pairs and $`G_m=[(j-1)(j-2)/2]`$,

```math
  (3/2)^m\le r_{\mathbb N}(L G_m)\le128(m+1)^4(3/2)^m .
```

One can take a binary column factor on every term. The same scaling works for the square loss $`(1-j)^2`$ with at most $`\binom m2`$ extra products. The unscaled integer budget in [the partition report](2027-01-01-partition.md#3-paying-for-exact-values) retains its quasipolynomial overhead.

**Make the dimension exact.** Use the random draws in [sections 1 and 2](2027-01-01-partition.md#1-paying-for-one-block), now requiring the $u-q$ outside labels in $`U\setminus W`$ to be independent in the vector space of dimension $u-q+b$. Each nonempty subset sums to zero with probability $`2^{-(u-q+b)}`$. By a union bound the additional failure probability conditional on inclusion is at most $`2^{-b}`$. With the previous singleton and pair collisions this gives at most

```math
          (1+q+\tbinom q2)2^{-b}\le1/2.
```

Thus all the same draw counts, coverage, cost bounds and binary partitions hold. At every assigned column the quotient now has dimension exactly $b$. Its space of linear functionals has size $2^b$, independent of both the draw and the column.

**Scaling.** For each draw take one row indicator per colour as before with weight $L$. Also take one term for every binary linear functional $f$ on the draw's vector space. The column factor indicates assignment to that draw and annihilation of the outside span. Put $`s=\#\{i\in A:f(v_i)=1\}`$. The row factor is

```math
  \lfloor s/2\rfloor\lfloor(s-1)/2\rfloor
     =\big(2(s-1)^2-1-(-1)^s\big)/8 .
```

Both sides are zero at $s=0$. The identity follows separately on even and odd integers. For uniform $f$ annihilating the outside span, the $j$ surviving bits are unbiased and pairwise independent by distinctness of the nonzero images. The mean of the parity sign is the old colour indicator of membership in the outside span. The mean of $2(s-1)^2-1$ is $`(j-1)(j-2)/2`$ by the first two moments. Summing the displayed row factors over the $2^b$ eligible functionals and adding the scaled colour indicator therefore gives precisely $L$ times the loss. This is twice the partition cost. The same one-hit rectangle lower bound survives any positive scaling.

**Scope and comparison.** This uses no external comparison geometry. For real width the scale cancels, so KERNEL's bound and the [singleton transfer](2027-01-01-thresholds.md) give $`B_1(n)=(9/4)^r n^{O(1)}`$ with lower bound $`c(9/4)^r`$. The later rate for arbitrary winners is a different question. KERNEL's [pooled estimate](../tickets/om-kernel-radial/pools.md) at `c43927edd` also reached the real exponential rate using a fractional completion before the binary partition appeared. The unconditional real rate overlaps. The binary partition and KERNEL's averaging give different steps.

[Exact replay](mixture_denominator.py) includes all 32,906 subsets of nonzero quotient vectors in dimensions one through four, with 2,063 higher intersections of zero sum. I replayed the five local Lean steps and 86,112 entries of KERNEL's parity note. The common dimension, integrality and cost are by hand. No independent review or priority claim. Run `python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/mixture_denominator.py`.
