# A sharp bound on matched cells at every dyadic threshold

DEPEND · `cr-dyadic` · `reuse` · candidate hand proof. This is the product step for a list bound on visible quadratic laws. The unweighted rearrangement is a case of [Huczynska, Rakhmonov and Yip, Theorem 1.5, (1.2)](https://arxiv.org/pdf/2609.07855v1#page=3).

## What can be ignored

Fix $`G=\mathbb F_2^m`$, $`1\le s\le m`$, $`p=2^s`$ and $`h=p/2`$. In a product the two factor labels add in $G$. For a target cell $c$, the contributing matches pair $i$ with $`c+i`$. The cross of matches $i$ and $j$ lands in $`c+i+j`$. Ignoring a set $T$ of at most $`p-2`$ other cells therefore excludes the differences

```math
 D=\{0\}\cup\{c+z:z\in T\},\qquad \ell=p-|D|=p-1-|T|\ge1.
```

The zero difference refers to the desired matches themselves. The [quarter proof](../cr-four-marks/quarter.md#multiplying-two-parts) at `7130a9f469c0eea16bf9a34d2cc3aff63afe410c` used three distinct differences from three matches. Distinctness fails at the next threshold. For $`p=8`$ one can take seven points in a subgroup of order eight. Their 21 unordered pairs use just seven nonzero differences. After excluding six, exactly three unordered pairs survive. Repeated differences matter because the test subtracts the **full** mass of the surviving cells.

## Counting with multiplicities

For $`U\subseteq G`$ of size $`k\le p`$, let $`E_D(U)`$ be the number of ordered pairs in $`U^2`$ with sum outside $D$. Then

```math
 E_D(U)\ \ge\ 2\ell\max(0,k-h). \qquad (1)
```

For $`k\le h`$ this is immediate. Otherwise the excluded pairs are counted by triples with $`x+y=z`$ in $`U\times U\times D`$. The cited theorem says this number is maximized by replacing each set by the initial segment of the same size in increasing binary order. The repeated set $U$ and the unequal size of $D$ are both allowed.

Here is a direct verification of that special case. For any nonzero $v$ split the group into pairs $`\{x,x+v\}`$ with $x$ zero in the most significant position where $v$ has a one. Those representatives form a hyperplane. In each of the three sets, simultaneously move every singleton intersection with a pair to its representative. Within a triple of cosets that admits a solution, the three representative elements sum to zero. If any intersection is empty the count stays zero. If one is full, every choice in the other two determines exactly one solution. If all are singletons the new count is one, at least the old count. Incompatible cosets have no solutions either way. Whenever some set misses a smaller number than one it contains, take $v$ to be their binary sum. The sum of the integer values over the sets strictly decreases. This terminates with all three sets initial.

The resulting sets lie in the subgroup of the first $p$ vectors. At least $`p-|D|=\ell`$ differences there remain available. For each such difference $d$ the two copies of the initial $k$-set, one translated by $d$, intersect in at least $`2k-p`$ points. Their intersection counts the ordered pairs producing $d$. Subtracting the maximal excluded count from $`k^2`$ proves (1).

## Unequal masses and fractional contributions

Let $`I\subseteq G`$ have at most $`p-1`$ members. Give each match $`i\in I`$ nonnegative masses $`a_i,b_i`$ and a contribution $`0\le w_i\le\min(L,a_i b_i)`$ for a common $`L\ge0`$. Define

```math
 F=\{(i,j)\in I^2:i+j\notin D\},\qquad
 C=\sum_{(i,j)\in F}a_i b_j .
```

Then

```math
 \sum_{i\in I}w_i\ \le\ h L+\frac{C}{2\ell}. \qquad (2)
```

For each unordered pair counted by $F$, both orders survive. Its two products sum to at least $`2\sqrt{a_i b_i a_j b_j}\ge 2\min(w_i,w_j)`$. Hence

```math
 \begin{aligned}
 C&\ge\sum_{(i,j)\in F}\min(w_i,w_j)
   =\int_0^L E_D(\{i:w_i\gt u\})\,du\\[0pt]
 &\ge 2\ell\int_0^L (|\{i:w_i\gt u\}|-h)\,du
   =2\ell\left(\sum_i w_i-h L\right).
 \end{aligned}
```

These integrals are finite sums of interval lengths. The level sets use **one fixed** $D$. Every ordered pair contributes its own mass even when several land in the same cell. In particular subtracting $`C/\ell`$ leaves at most $`hL`$.

The coefficient $h$ cannot be reduced. Take $I$ a subgroup of size $h$, $`D=I`$, $`c=0`$ and all masses and contributions equal to $`L=1`$. Then $`C=0`$ and the positive sum is $h$. This example is also a product of two weights each with one unit atom per cell of $I$. Each factor individually has capped test coefficient one, attained by ignoring the other $`h-1`$ occupied cells. Their product puts $h$ unit atoms in the desired cell and all other mass in the ignored cells. This sharpness concerns the abstract product estimate.
