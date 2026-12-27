# Restricting one-sided witnesses at a majority boundary

Take any number of disjoint blocks of odd size $M$. Independently in each block, put a uniform random permutation of $`(M-1)/2`$ ones, $`(M-1)/2`$ zeros and a single free variable. Use a different variable per block. Unweighted majority in that block becomes exactly its variable.

## A restriction bound in either direction

For an increasing Boolean function $Q$ let $`C_b(Q)`$ be the worst minimum number of coordinates fixing the output over inputs of value $b$. The empty maximum is zero. Let $D$ be the minimum worst-case decision tree depth of the restricted function. For **either** choice of $b$, if $`C_b(Q)\le w`$, then

```math
\Pr[D\ge h]\le\left(\frac{4w}{M+1}\right)^h
\qquad (h\ge1).
\qquad (1)
```

The choices of $b$ need not be shared by different functions on the same blocks. The bound is independent of formula size and of the number of blocks. It permits $Q$ to depend on all blocks.

**Proof.** Reveal the complete endpoint obtained by putting $b$ at every free variable. Conditional on this endpoint, the position of each free variable is independently uniform among the $`(M+1)/2`$ positions carrying $b$ in its block. Prove the bound uniformly over such endpoints, with any other blocks already fixed to arbitrary constants. The depth-zero tail bound is one.

If the endpoint value is different from $b$, the whole restriction is constant by monotonicity. Otherwise, choose one certificate of size at most $w$ at this endpoint before seeing any of the remaining free positions. Discard its already fixed coordinates. If no free position hits the certificate, the restriction is again constant.

If $`D\ge h+1`$, some certificate coordinate is hit, and for every such hit one of the two children obtained by querying its block has depth at least $h$. Otherwise querying that block first would give depth at most $h$. For one proposed hit, expose just its block. Its probability is at most $`2/(M+1)`$. In either child the block is fixed and all other unrevealed positions retain their conditional laws. Restriction cannot increase $`C_b`$. Thus the joint probability of that hit and at least one deep child is at most

```math
\frac{2}{M+1}\cdot2\left(\frac{4w}{M+1}\right)^h .
```

Sum over the certificate. This proves (1). No conditioning on the existence of some hit or on the depth is used. When $b=0$ and $b=1$ we reveal different endpoints for the analysis of the **same** random restriction.

## Simultaneous cost

Suppose there are $L$ increasing functions with $`\min(C_0,C_1)\le w\le M/32`$ individually. They may even have no supplied small representations. Fix any integer $`h\ge1`$ with $`8^h\ge4L`$. There is one restriction on which

```math
D_j\lt h\quad\text{for all }j,\qquad
\sum_j 2^{D_j}\le(7/3)L .
\qquad (2)
```

Indeed the failure probability of the first condition is at most $`L8^{-h}\le1/4`$ by (1). Each expectation in the second condition is at most $`1+\sum_{i\ge1}2^{i-1}8^{-i}=7/6`$. Use Markov's inequality, with the empty case immediate.

At a query to bit $x$ use $`Q_0\lor(x\land Q_1)`$ for the two child functions. This is exact because the restricted function is increasing. Consequently all these functions can now be supplied by **positive** circuits with fewer than $5L$ binary gates in total for $`L\gt0`$, even building them separately. Also both certificate sizes are now at most $h$ for every function by following a tree path. No circuit from before the restriction was expanded into a tree and then counted for free. It is the new small trees in (2) that we pay for.

## Which witnesses suffice

For two sets of inputs $Y,Z$, define the **witness width** on $Y$ to be the maximum over $`y\in Y`$ of the fewest one positions of $y$ whose set is contained in no $`z\in Z`$. Define the width on $Z$ dually, choosing zero positions of each $z$ that are not all zero on any $y$. Use infinity if there is no witness, and zero for an empty maximum.

If the width on $Y$ is at most $w$, OR one positive term per $y$ made from its witness. If the width on $Z$ is at most $w$, AND one positive clause per $z$ made from its witness. Either construction gives an increasing $Q$ equal to one on $Y$ and zero on $Z$, with the corresponding certificate bound on the **entire** cube. The empty term is true and the empty clause false. Conversely any such $Q$ with one short certificate bound supplies these witnesses, by retaining only the ones of a one-certificate or zeros of a zero-certificate using monotonicity.

Thus (2) applies even to arbitrarily expensive semantic separators of these promised pairs. The key cost issue is to use the new restricted separators only where their agreement suffices. The [outer argument](pullback.md) gives the needed use of totality.
