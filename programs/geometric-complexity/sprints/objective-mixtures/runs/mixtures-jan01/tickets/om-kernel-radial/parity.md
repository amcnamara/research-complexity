# Exact loss values for twice the binary colour budget

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author theorem.** For the auxiliary subset table used by [the centered transfer (31)](thresholds.md) let $`j=|A\cap W|`$, $`g(j)=(j-1)(j-2)/2`$ and $`R_m=\mathrm{rank}_+[g(j)]_{A,W\subseteq[m]}`$. Then

```math
            (3/2)^m\le R_m\le128(m+1)^4(3/2)^m .                       \qquad (42)
```

For all [actual mixtures, words and vertices of the given centered addition](radial.md#domain-and-premises), this implies

```math
                      D\le J\le n^{O(1)}(9/4)^r .                      \qquad (43)
```

Only (43) needs the stated V4 premise on that body's zero-function comparisons. Both transfers still use one common dilation, charging the original losing deficits. Equation (42) also closes the overhead to polynomial for the [singleton-dependent price](../../reports/2027-01-01-thresholds.md) independently of V4. The singleton lower bound does not transfer to $L$.

We use **one more product per binary colour** to pay the exact residual. This replaces the halving in [the pool argument](pools.md) at `c43927edd9bfb8ef6e71f0237a37a4a970a0f112` and [the supervisor's partition argument](../../reports/2027-01-01-partition.md) at `c6642b843`. The factor count here is for nonnegative **real** arithmetic. No improvement to the integer cost of the fully specified table is asserted.

## A single additional family of row factors

Use the binary labellings and column assignments of [sections 1 and 2 of the partition argument](../../reports/2027-01-01-partition.md#1-paying-for-one-block). For each draw we have one finite binary vector space $E$, labels $`v_i\in E`$ (zero outside the pool) and a row colour $`c(A)=\sum_{i\in A}v_i`$. Each assigned column $W$ has $`D_W=\mathrm{span}_{\mathbb F_2}\{v_i:i\notin W\}`$. The images of the labels in $W$ are distinct and nonzero modulo $`D_W`$. Charge $`|E|`$ products for the indicator

```math
                    h(A,W)=\mathbf1_{\{c(A)\in D_W\}} .
```

Indeed one row indicator per colour suffices. The sum of $`|E|`$ over all draws is at most $`64(m+1)^4(3/2)^m`$ by the random pool estimate there. To recall its accounting, in layer $q$ independent fair inclusion of positions captures $W$ with probability $`2^{-q}`$. For a pool of size $`u\ge q`$, take dimension $`u-q+\lceil\log_2(2(m+1)^2)\rceil`$. Uniform independent labels in the pool succeed given inclusion with probability at least one half by a union bound on zeros and coincidences modulo the outside span. Use $`4(m+1)2^q`$ draws. The expected sum of colour counts over all layers is at most $`16(m+1)^4(3/2)^m`$, since $`\mathbb E 2^u=(3/2)^m`$. The probability of missing a column is less than one quarter by the union bound over $`2^m`$ columns. Markov's inequality proves simultaneous coverage within four times the budget. Every column uses only one successful draw.

For each linear functional $`f:E\to\mathbb F_2`$ let $`s_f(A)`$ be the number of labels in $A$ with $`f(v_i)=1`$. This is row data for the draw, independent of $W$. Put

```math
           b(s)=2(s-1)^2-1-(-1)^s=2s(s-2)+2\mathbf1_{\{s\text{ odd}\}} .
```

This is zero for $`s=0,1,2`$ and positive for every larger integer. Give the row factor $`b(s_f(A))`$ the column coefficient

```math
     \mathbf1_{\{f\in T_W\}}/|T_W|,\qquad
        T_W=\{f\in E^*:f|_{D_W}=0\},
```

and zero on columns assigned elsewhere. These cost exactly one available slot per functional, hence at most $`|E|`$ further products. There is no multiplication by the number of distinct spaces $`T_W`$.

## The identity

On a fixed entry average over uniform $`f\in T_W`$. Only the $j$ hits can contribute to $`s=s_f(A)`$. Their bits are unbiased and pairwise independent. Indeed a nonzero vector in the quotient admits a linear functional taking value one on it. Adding such a functional pairs the two bit values. Two different nonzero vectors over the binary field are independent, so on them all four patterns have equal probability by the same translation argument. Consequently

```math
           \mathbb E s=j/2,\qquad
           \mathbb E s^2=j(j+1)/4,\qquad
           \mathbb E(-1)^s=h(A,W).
```

The last equality holds since the parity is $`f(c(A))`$. It vanishes identically as a bit if $`c(A)\in D_W`$, and is balanced otherwise. We obtain, including all intersections larger than two,

```math
       h(A,W)+\mathbb E b(s)
          = j(j+1)/2-2j+1
          = g(j).                                                     \qquad (44)
```

This proves the upper estimate in (42) with the stated coefficient. The lower estimate is the [disjoint-pair count](pools.md#a-bounded-partial-table-with-polynomial-overhead). Applying (31) at $`m=2r`$ proves (43). This proof never uses the auxiliary subsets as new price rows.

## Checks and comparison

[Parity.lean](Parity.lean) proves nonnegativity, the balancing implication, the two sums for orthogonal signs and the exact payment given the sign moments and parity average. Five declarations passed on Lean 4.19.0 at trust zero with warnings as errors and only `propext`, `Classical.choice` and `Quot.sound`. [parity.py](parity.py) checks 86,112 entries on 270 eligible columns for four fixed binary labellings, with 2,188,048 functional terms. There were 873 marked entries at three or more hits. The vector-space argument, existence and global rank assembly are by hand.

The [earlier comparison](pools.md#what-is-determined) gives coverage and the [partition report](../../reports/2027-01-01-partition.md) covers binary overlap and its prior work. I arrived at binary labels on the fixed pools while the random-pool proof was being published. The displayed bound uses that published proof directly. The new step here is averaging a nonnegative quadratic corrected by the parity sign to pay **all** the remaining entries. [Sergeev v1, definitions and Theorems 1–2](https://arxiv.org/pdf/2607.27014v1#page=2) treats a partial table. A further public title and topic check for unique-disjointness partition rank and monotone rank did not establish priority. Independent review is open.
