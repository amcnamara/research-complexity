# Statements for separate verification

## Numerical question

Let $`p\ge8`$, $`q\ge1`$. Use columns $`T=(h,l,j)`$ for

```math
 1\le h\le\lfloor p/4\rfloor,\qquad
 \lceil 3p/4\rceil\le l\le p,\qquad 1\le j\le q .
```

Let $N$ count the columns. For a positive $p$ by $q$ matrix $X$ satisfying $`|X_{aj}-1|\lt1/(1000p)`$ and a number $`0\lt\delta\le1/4`$, take the base row $`A_T=\sum_{h\lt a\le l}X_{aj}`$ and rows $`A_T^d=\sum_{h\lt a\le l} X_{aj}(1+\delta d_{aj})`$. The directions $d$ are the two arrays with entries $`a/p`$ and $`(a/p)^2`$, together with the following binary arrays. Give the items distinct binary strings of length $`\lceil\log_2 q\rceil`$. For each binary string of the same length, use its dot product modulo two with the string of $j$ at every position $`(a,j)`$.

For any simultaneous real nonnegative factorization

```math
 A_T=\sum_{s=1}^b f_s z_s(T),\qquad
 A_T^d=\sum_{s=1}^b g_s^d z_s(T),
```

define

```math
 E_d(T)=\frac{\sum_s |g_s^d-(A_T^d/A_T)f_s|z_s(T)}{A_T}.
```

Is it necessary, for every $`0\lt\tau\le1/8`$, that

```math
 \max_d\Pr_T[E_d(T)\ge\delta\tau/32]\ \ge\space
 \frac1{32}\left(1-\frac{b(3+80p\tau)^2}{N}\right)
```

with uniform $T$? For integer $`1\le k\le p`$, is width $`O(pq+q(p/k)^2)`$ sufficient for $`E_d(T)\le9\delta k/p`$ everywhere?

## Application to an actual sum

Let $`C_n`$ be the hull of binary singles and all distinct unordered pair products, in dimension $`D=n(n+1)/2`$. Take real nonempty polytopes $`C_n+Q=R`$ and one nonnegative factorization of the support slacks of $R$ on all prices with one column per distinct sum of a word and a point of $Q$.

In bits $`(s,t,z)`$ first expose the two endpoints $`(1,0,0),(0,1,0)`$ and the whole base $s=t=0$ with $`-st-(s+t)\sum z_j`$. On the base restrict one block to one-hot selectors and another to prefixes of one fixed order. Choose a selector by further refinement. Keep $2p$ lengths called ordinary $l$ and reference $`d_h`$, each indexed by $`[p]`$. Keep $p$ free anchor bits and $q$ free items. All sizes including selector count are linear in $n$ and fit the base. Every prior restriction retains the endpoints and normalizes the winning score to zero.

Can exact quadratic refinements depending affinely on the weights be chosen so that at one shared optimizing translate the following four slacks divided by a common step are $`A_T,0,0,0`$, and $`A_T^d,0,0,0`$ respectively? Use ordinary length $l$ and reference $`d_h`$, each with anchor prefix $h$ and all items off except item $j$ set to one and then zero. The same translate must work at every column and price. Here the near-unit $X$ and sufficiently small positive $`\delta`$ may be chosen after the pair. Every refinement must retain the endpoints, and support slacks must be exact even at ties.

Given any supplied positive lift, can the sufficient numerical bound on this family be achieved on selected common optimizing translates by adding a common polytope costing $`O(D+q(p/k)^2)`$ further inequalities per side, with one preimage per distinct sum and all directions of the full identity retained? Equations are free and unbounded fibers allowed.
