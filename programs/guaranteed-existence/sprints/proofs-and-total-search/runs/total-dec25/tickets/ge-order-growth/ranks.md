# Signed weights on ordered ranks

This is the interpolation step for the [ordering lower bound](growth.md). It is a statement about finite arrays over the rationals. Negative entries are essential.

## Target

Let $d\ge1$, $`m=2^d`$ and $`J=\{0,\ldots,m-1\}`$. At level $t$ use the parameters

```math
b_t=2^{d-t},\qquad D_t=b_t-1,\qquad 0\le t\le d .
```

There exist integer arrays $`w_t`$ on increasing $t$-tuples of distinct ranks in $J$ with the following properties.

* $`w_0(\varnothing)=1`$. At positive levels $`w_t`$ is supported on tuples with first rank at least $`b_t`$. In particular rank zero is excluded.
* For each increasing $(t-1)$-tuple $S$ at level $t-1$, each of its $t$ gaps $I$ in **all** of $J$, and each polynomial $f$ of degree at most $`D_t`$,

```math
\sum_{x\in I}f(x)w_t(S\cup\{x\})
= w_{t-1}(S)\sum_{x\in I} f(x).
\qquad (1)
```

Here insertion keeps sorted order. The extreme gaps extend to the endpoints of $J$. Empty gaps contribute zero.

* The magnitude of every entry is at most $`(2m)^{2m}`$.

## Completion on a strict order

Fix a consecutive interval $A\subseteq J$, dimension $k\ge1$, and degree $D\ge0$. Arrays below are extended by zero to tuples that are not strictly increasing. Write $`L_i(f)`$ for contraction in coordinate $i$, summing that coordinate against $f$ on $A$, then omitting it. Suppose data $`g_i(f)`$ on the remaining coordinates are prescribed, linear in polynomials of degree at most $D$. Two conditions suffice for a simultaneous solution $`L_i(f)H=g_i(f)`$.

1. **Line condition.** For each fixed tuple of the other coordinates, the functional $`g_i`$ is a linear combination of evaluations at allowed ranks in $A$ for coordinate $i$. In particular it is zero on a line with no allowed rank.
2. **Double contractions.** For any two distinct coordinates $i,j$ and polynomials $f,q$ in the degree range, contracting $`g_i(f)`$ in the surviving original coordinate $j$ against $q$ gives the same array as contracting $`g_j(q)`$ in the surviving original coordinate $i$ against $f$.

These are necessary by summing the same line or rectangle. For sufficiency fill each slice of fixed last coordinate $y$ to meet the first $k-1$ sets of conditions, recursively on the interval of members of $A$ strictly below $y$. The line condition guarantees zero data outside this smaller interval, so the two conditions pass to the slice. Use zero for an empty slice, or start with the zero array for $k=1$. Call the assembled array $`H_0`$.

Write $`R(f)=g_k(f)-L_k(f)H_0`$. By double contraction and the already filled margins, $R(f)$ has zero contractions of degrees through $D$ in **every** earlier coordinate. On each retained tuple $u$ the functional $R(f)(u)$ is still realizable on the suffix of allowable last ranks. We require one interpolation rule shared across all retained tuples to keep the zero contractions.

Take $B$ to be the largest $`\min(D+1,|A|)`$ members of $A$. For $y\in B$ let

```math
\ell_y(x)=\prod_{v\in B\setminus\{y\}}\frac{x-v}{y-v}.
```

Add $`R(\ell_y)(u)`$ at $(u,y)$ for every $y\in B$, zero elsewhere. To verify this operation, fix $u$. If the allowable suffix contains $B$ and $B$ has $D+1$ members, ordinary polynomial interpolation gives the requested moments. Otherwise the allowable suffix lies inside $B$, by nesting of terminal intervals. In that case each evaluation in a representing combination is itself at a node, so the cardinal polynomials reproduce its coefficient and give zero at every disallowed node. This includes the case of a short interval $A$. The correction therefore has allowed support and precisely the missing moments. Since its slices are the same contractions $`R(\ell_y)`$ on the entire retained domain, all previously filled margins stay fixed. This proves completion.

**Magnitude.** Suppose each target value is bounded in absolute value by $`m K\max_{x\in J}|f(x)|`$. A cardinal polynomial on these integer nodes has magnitude at most $`m^D`$ on $J$. If the slices have entries of magnitude at most $T$, the correction has magnitude at most $`m^{D+1}(K+T)`$. Starting at zero, $k$ steps thus bound the final entry magnitudes by

```math
K\big((1+m^{D+1})^k-1\big).
\qquad (2)
```

## Building the levels

Assume the previous arrays have been built. Apply completion at $k=t$, $`D=D_t`$ on $`A=\{b_t,\ldots,m-1\}`$, with each target the right side of (1) for the corresponding gap in $J$. A retained tuple containing any rank below $`b_t`$ already gives zero on both sides. On a nonzero target line, every retained rank is at least $`b_{t-1}=2b_t`$. Thus all gaps except the first are untouched. Even the first contains at least $`b_t=D+1`$ allowed ranks, including for the empty tuple since $`m\ge 2b_t`$. Every desired evaluation, even at an omitted node, is a linear combination of evaluations there. This proves the line condition.

For double contractions fix the $t-2$ retained ranks, denoted by $S$. When summing a surviving coordinate against a target, extend its summation to all of its gap in $J$. The extra terms below $`b_t`$ vanish by the support of $`w_{t-1}`$. When the two missing coordinates fall in distinct gaps, the sum over one gap has no effect on the other. Apply (1) at the preceding level to see that either contraction order gives $`w_{t-2}(S)`$ times the product of the two unweighted polynomial sums.

For the same gap $I$, let $x$ be the earlier missing rank and $y$ the later. Contracting the earlier target gives

```math
\sum_{y\in I} w_{t-1}(S\cup\{y\})q(y)
\sum_{x\in I,\ x\lt y} f(x).
```

The factor multiplying the weight is a polynomial in $y$ of degree at most $`2D+1=D_{t-1}`$. Indeed discrete summation raises degree at most one, as seen on the binomial polynomial basis by Pascal's identity. The other order gives the analogous suffix sum of $q$ times $f$. By (1) at the preceding level both expressions equal

```math
w_{t-2}(S)\sum_{x,y\in I,\ x\lt y} f(x)q(y).
```

There is no double contraction at level one. The induction proves (1) and the support claim.

Since the cardinal polynomial on consecutive integer nodes takes integer values at integers, the constructed arrays are integral. In detail, for nodes $a,\ldots,b$ its expression is $`\binom{x-a}{y-a}\binom{b-x}{b-y}`$ as a polynomial, including generalized binomial coefficients at negative integers. The target values used by the recursion are integer sums of those evaluations times previous entries.

Apply (2) with $K$ the previous maximum absolute entry. Accumulating over levels, the bound is

```math
\prod_{t=1}^d(1+m^{b_t})^t
\le (2m)^{\sum_{t=1}^d t b_t}
\le (2m)^{2m},
```

using $`\sum_{t\ge1}t/2^t=2`$.

## Exact tests

[Rank replay](ranks.py) fills the terminal nodes recursively, using integer cardinal interpolation and skipping zero entries. It separately verifies (1) on every retained tuple, every gap including empty ones, and all monomials in the stated degree ranges. Run `python3 -B` on the file. At depth five it checks 225,960 equations over all levels, including 179,800 at the last level. The smallest nontrivial depth illustrates why a signed law matters. For $d=2$, rank weights at the first level are $0,0,6,-2$. At level two, pairs 12, 13 and 23 have weights $12,-12,6$ respectively. The zero first-level mass at rank one need not force all its second-level refinements to have zero mass.
