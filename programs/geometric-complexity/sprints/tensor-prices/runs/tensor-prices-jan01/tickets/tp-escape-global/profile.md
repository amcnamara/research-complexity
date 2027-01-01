# How collective soundness escapes the uniform-layer test

ESCAPE · [slack](../../../../../../OBLIGATIONS.md). Use the [charged interval rules](../tp-escape-plane/limits.md#rules-and-statement) at `66f3a57a3075df36c7b4fb34349ea95e4537115b` with collective soundness as in this assignment. Feasibility of all the tests at zero allowance for one nonnegative grid array must imply every word sign. Different tests have separate moment variables. A cover has to admit the intended required array only through the allowed tolerance. Below it admits it exactly. Each cover contains the full interval and may impose additional tests.

**Result on the previous adverse row.** One fixed cover suffices for every required array with the core and singleton readings of [that uniform layer](../tp-escape-plane/limits.md#one-required-input-forces-a-large-optional-set). It has polynomially many intervals and largest expanded list at most

```math
                    \exp(O(r^{1/6}\log r)).                           \qquad (1)
```

The earlier $`\exp(\Omega(r^{1/3}\log r))`$ local lower bound on that very row thus fails under collective soundness. Below I first prove a general statement about which labels a potentially negative word can use. It is independent of the pair law on the required input. The cost of choosing a cover across different rows is separate.

## What one additional scalar test can impose

Use $`k=3r`$, mass $`\mu`$, incident readings $`p_i`$, and nonnegative pair readings $`y_{ij}`$ scaled by $M$ as in [the grid upper proof](../tp-escape-plane/plane.md#incidence-and-first-adverse-tests). Thus $`\sum_i p_i=r\mu`$. At positive mass let $`v_i=p_i/\mu`$. Zero mass means the zero array and all signs hold. All nonzero required arrays have $`0\le v_i\le1`$. Use $v$ for the required profile and $u$ for the profile being tested by its cover, normalizing each by its own mass.

For any set $A$ of labels and integer $`1\le s\le k`$, use $`U=\varnothing,D=A`$ and only the constant square base, also for the cap. The exact test at positive mass is equivalent to

```math
                         u(A)=\sum_{i\in A}u_i\le s .                 \qquad (2)
```

Necessity follows by summing the demands and using $`L(z)\le sL(1)`$ and $`L(1)\le\mu`$. For sufficiency take constant moment $`\mu`$, the actual singleton demands on $A$, and all other moments zero. This meets the pair upper bounds and box bounds by the grid scaling. In particular a lower bound $`u(A)\ge1`$ costs just (2) on the complement with cap $`r-1`$. These tests need not certify any word on their own. Every test used below is chosen before receiving $u$.

Additionally take $`U=\varnothing,D=[k],s=k`$ with all ordinary monomials through degree $t$ as square bases, and through degree $`t-1`$ next to the cap. The actual mask weights in the scaled array give feasible moments at every required input. On any feasible input, a set $W$ with negative loss in mode $`(0,1)`$ must satisfy

```math
                       1\lt u(W)\lt2.                               \qquad (3)
```

Indeed $`F_W\ge\mu-\sum_{i\in W}p_i`$. For the other end, write $`x=\sum_{i\in W}X_i`$. We have $`L(x)\ge\mu u(W)`$ and $`0\le L(1)\le\mu`$. The tested squares give $`L(1)L(x^2)\ge L(x)^2`$. If $`u(W)\ge2`$, necessarily $`L(1)\gt0`$, and

```math
 2 F_W \ge L(x^2)-3L(x)+2L(1)
       \ge \frac{(L(x)-L(1))(L(x)-2L(1))}{L(1)}\ge0 .
```

This uses the singleton **lower** and pair **upper** requirements. No equality of the two profiles is assumed. The other word modes are safe by nonnegativity.

Moreover if a chosen integer $`h\ge3`$ bounds the cardinality of every set satisfying (3), taking $`t=\max(8,\lceil4\sqrt h\rceil)+2`$ suffices. Apply the [capped hit identity](../tp-escape-plane/hit.md) on $W$ alone with cap $h$. Its localizing form is automatic on $`x=x_W`$. For a base $b$ of degree at most $`t-1`$,

```math
       (h-x)b^2=(h-|W|)b^2+\sum_{i\in W}((1-X_i)b)^2 .
```

Thus $`L((x-1)(x-2))\ge0`$ and $`F_W\ge0`$. The monomial count is $`k^{O(\sqrt h)}`$. This is the only large list in the construction.

## A bound on how many labels from one group can occur

Take a group $B$ of size $N$ with $`\theta\le v_i\le2\theta`$ there, $`0\lt\theta\le1`$. If $`N\ge128/\theta^2`$, polynomially many tests (2) force **every** set satisfying (3) to use at most $`40/\theta`$ of these labels. The exponent in the polynomial is absolute.

For $`\theta\ge1/16`$, impose $`u(T)\ge1`$ on every 16-subset of $B$. Two disjoint ones would give at least two in (3). Otherwise, impose $`u(B)\le\lceil v(B)\rceil`$. For each 16-subset $T$ of $B$ use the other $`n=N-16`$ positions with mean $`p=v(B\setminus T)/n`$. Order their deviations from $p$ so every partial sum has magnitude at most $`\theta`$. Whenever the current sum is positive use a nonpositive deviation, and conversely, possible since the total vanishes. Each step has magnitude at most $`\theta`$. Consequently each cyclic window has sum within $`2\theta`$ of its length times $p$, including wrapping windows.

Use all $n$ windows $A$ of length

```math
                  d=\left\lceil\frac{1-14\theta}{p}\right\rceil .
```

We have $`1\le d\le 1/\theta+1\lt n`$. Since $`v(T)\ge16\theta`$ and $`v(A)\ge dp-2\theta`$, impose $`u(T\cup A)\ge1`$ for each window. Every outside position occurs exactly $d$ times. Averaging gives

```math
 \begin{aligned}
 1 &\le u(T)+\frac{d}{n}u(B\setminus T)\\[0pt]
   &\le u(T)+dp+\frac{d}{n}(v(T)+1)\\[0pt]
   &\le u(T)+1-12\theta+\theta .
 \end{aligned}
```

Here $`dp\le1-14\theta+p`$, $`v(T)\le32\theta\le2`$, $`d\le2/\theta`$ and $`n\ge 64/\theta^2`$. In particular $`u(T)\ge\theta`$. Splitting a subset of $B$ into disjoint 16-subsets with fewer than 16 leftovers proves the claimed bound for $`\theta\lt1/16`$ as well. There are at most $`1+N\binom N{16}`$ tests with one listed monomial each. The constant 40 can be used in both regimes by retaining the stronger $`11\theta`$ estimate or using $`32/\theta+15\le40/\theta`$ for the small regime.

## Uniform layer, with and without divisibility

Put $`l=\lfloor r^{2/3}\rfloor`$, $`N=2r+l`$. On a fixed core of size $`r-l`$ the profile is one. The $N$ remaining labels have profile $`\theta=l/N`$. Use the singleton lower tests on the core. This forces every putative negative word to contain at most one core label. The remaining group has $`N\theta^2=l^2/N\to\infty`$. Hence it needs only the polynomial list just proved, and the short-word bound applies with $`h=1+\lceil40N/l\rceil`$. This proves (1) without a divisibility condition. All masks giving these readings pass the same cover in every encoding. For finitely many small sizes one can use the full interval with all monomials.

In the divisible case $`m=N/l`$ there is a simpler alternative. Partition the outsiders into $l$ blocks of size $m$, and impose cap one on them. Their sums are exactly one because the core is fixed by the singleton upper and lower tests and the total is $r$. Also impose cap one on all blocks obtainable by swapping a single position across two blocks. Both exchanged positions must have the same value since the two original blocks are tight. This forces all outside readings to equal $`1/m`$ when $`l\ge2`$.

## Scope of the obstruction

The same argument covers unequal profiles within the stated groups. For dyadic classes above a threshold $`\rho`$, all groups of size at least $`128/\theta^2`$ together contribute $`O(1/\rho)`$ labels to a putative negative word, by the geometric sum. The smaller classes above that threshold contain at most $`O(1/\rho^2)`$ labels altogether. No such cardinality estimate follows here for the labels below $`\rho`$.

For a fixed core and the uniform profile this is just one cover. Allowing all cores by direct listing can already cost $`\binom{3r}{r-l}`$. For other profiles the choice of groups and cyclic orders can also change. No upper bound on the unrestricted joint price is inferred from these per-cover counts. A common forbidden completion for the old lower argument must change the adverse profile or overcome the full-interval square bound, even if it defeats one large interval in isolation.
