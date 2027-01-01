# Growing numbers of classes at counting cost

**OUTER · [faces](../../../../../../OBLIGATIONS.md).** The [symmetric contact control](symmetry.md) extends to a growing class count. For $`2\le M\le k=3r`$ there is one pair on that whole family, including the same open sets approaching the prices with possibly a new radius. For some absolute constant $C$ the two charges are bounded by

```math
 \mathrm{xc}(Q)=O(Md),\qquad
 b=O\big(M^2d+k(C\log k)^M\big),\qquad d=\binom k2 .                  \qquad (1)
```

Thus $`M=O(\sqrt{\log k})`$ permits $`O(D\log D)`$ total cost. The term $`(C\log k)^M`$ is then $`k^{o(1)}`$. The same bound (1) is polynomial for $`M=O(\log k/\log\log k)`$. This is an upper control only. Constants in the lift and the dilation are real and need no uniform bit bound.

In particular a single control at counting cost suffices at every pure anchor for perturbations by **any convex combination of up to** $`\lfloor(\log_2\log_2 k)/2\rfloor`$ **two-class symmetric prices**. The common refinement with the anchor has at most twice the product of the class counts. Each price can itself have an invariant full-support law, or be the center of a different word facet as in [edges](edges.md). Only the number of classes of the resulting array matters. Open winners elsewhere still enter the [local indicator question](anchor.md).

## 1. One candidate per new class

Use $`D_{ij},\Delta_{ij},\xi`$ of [symmetry, (2)](symmetry.md#2-simultaneous-readings-for-the-class-partition). For each label $`j\gt1`$ take

```math
                       u_j=\min_{i\lt j} D_{ij}.
```

Precisely the first label of each class other than the class of label one has $`u_j\gt0`$. Retain the largest $`M-1`$ of these values in decreasing order, padding by zeros among the entries. This costs $`O(kM)`$ alternatives after the minima. Indeed a list in decreasing order can accept the next entry by taking the maximum at each position and passing the minimum on, stopping at the last retained position. After any prefix these are its largest entries with zeros as needed.

If at least two classes occur, let $v$ be the least strictly positive entry. For any two distinct classes let $j$ be the later of their first members. The earlier representative gives $`u_j\le\Delta`$ for the true difference between those classes. Thus every positive $`D_{il}`$ is at least $`\xi v`$. For each retained value take the candidate unit $b$ equal to $`\xi`$ times that value. One of these units gives all the correct binary class comparisons of [symmetry, (4)](symmetry.md#2-simultaneous-readings-for-the-class-partition). We use the entire list without a discontinuous choice in the lift.

For completeness the distances themselves give another scale count. They satisfy the triangle inequality. In bounding $`\Delta_{ij}`$ via label $h$, the term with column $h$ is at most $`|w_{ih}-w_{ij}|+|w_{ij}-w_{jh}|`$, bounded by $`\Delta_{hj}+\Delta_{ih}`$. All other terms use the usual intermediate entry. Starting at $`R=\max D_{ij}`$, take the successive values

```math
            R'=\max_{i,j}\min\big(D_{ij},(\xi R/2-D_{ij})_+\big).
```

At each positive value choose a pair giving it. At a next positive value its true class distance is strictly below half the preceding true distance by (2) there. Such edges cannot form a cycle. Its longest side would exceed the sum of all others. There are at most $`M-1`$ positive values, and at the last one every positive $`D_{ij}`$ is at least $`\xi R/2`$. Either argument suffices.

## 2. Sharing the class readings and the corrections

For a given candidate use $`A_{ij}`$ from [symmetry, (4)](symmetry.md#2-simultaneous-readings-for-the-class-partition). Denote its first-member weights by $`z_j`$ and their cumulative sums by $`c_j`$. Use

```math
       x_i=\max_j\min(MA_{ij},M z_j,c_j),\qquad
       X_{ie}=(b-|x_i-eb|)_+ .
```

At a successful candidate $`x_i`$ is $b$ times the class number of $i$, since the first member of its own class realizes that value and all other terms vanish. The same terminal comparison as before now needs $`O(d+kM)`$ alternatives including its inputs per candidate. The common projected differences cost $`O(Md)`$ once and the whole lift costs $`O(Md)`$. All inputs still vanish at uniform.

For the leading correction charge let $`m_a`$ denote the true selected count in class $a$ and $`\ell_a`$ the assigned one. Put $`q_{aa}=q_a`$, $`q_{ab}=p_ap_b`$ for distinct classes, using the conditional readings of [symmetry, (5)](symmetry.md#3-a-small-factorization-with-a-controlled-size-error). By symmetry of this array, true minus formal equals

```math
 \sum_a (m_a-\ell_a)
     \left((f-1)p_a-\frac{q_{aa}}2+
                 \frac12\sum_b q_{ab}(m_b+\ell_b)\right).             \qquad (2)
```

For a fixed $a$, the **whole** parenthesis takes $`O(k+M)`$ signed products. For the true counts expand the sum as $`\sum_j q_{a,a_j}v_j`$, using the true class $`a_j`$ on the row. For assigned counts take one column function $`\ell_b`$ per slot. Expand the prefactor as

```math
       m_a-\ell_a=\sum_i v_i
          \left(1_{a_i=a}1_{e_i\ne a}-1_{a_i\ne a}1_{e_i=a}\right).
```

Each signed term is therefore supported on wrong assignments at a specific label. On a row with $`a_i=a`$, the slot charge for $`1_{e_i\ne a}`$ uses the **sum** of the terminal slack coordinates other than $a$. At the fixed vertex preimages this sum is the displayed indicator. Deduct the offset of [symmetry, section 5](symmetry.md#5-one-scale-independent-of-the-mixture) from each of the already present coefficients for those slots. There is no factor $M$ for enumerating the wrong values. The other indicator uses one slot. This gives $`O(Mk(k+M))`$ products per candidate for (2), hence $`O(M^2d)`$ total.

## 3. Remaining terms and limits

In [symmetry, (6)](symmetry.md#3-a-small-factorization-with-a-controlled-size-error), each class has boundedly many small-count choices or $`O(1+\log k)`$ large intervals. Each small factor and its difference quotient use boundedly many products by degree five. Their products, telescoping, the quadratic remainder and the three shifts cost at most $`(C_0\log k)^M`$ products with an absolute $`C_0`$, absorbing fixed powers of $M$ into an exponential. Expanding each size difference and charging offsets as above adds a factor $`O(k)`$ per candidate. Absorb also the number of candidates into the base $C$. The uniform perturbation costs $`O(d+\mathrm{xc}(Q))`$ extra. This proves (1) with all losing columns, every changing optimizer and ties as before.

This refinement shares the width across all permitted changes of partition. A class count of $k$ permits arbitrary mixtures, but (1) has no useful counting bound there. The rank, incidence and rate questions on general perturbations stay open. This is an author argument with the [same scope and comparisons](symmetry-checks.md).
