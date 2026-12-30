# Statements for separate verification

## Model

In $`D=n(n+1)/2`$ coordinates let $`C_n`$ be the hull of binary words $p$ recording singles and all pair products. Let $`Q,R`$ be nonempty real polytopes with $`C_n+Q=R`$. Let $`b\ge1`$ count the inequalities of a real lift of $R$ with free equations, affine output and possibly unbounded fibers. In the common-table formulation require

```math
 h_R(W)-W\cdot S=f_W Z(S)
```

on all real prices $W$ and all sums $S=p+v$ for $`v\in Q`$, with nonnegative factors of width $b$ and one column per distinct sum. Write $`F_X(a)`$ for the maximizing face and $`\ell_X(a,W)=h_X(W)-h_{F_X(a)}(W)`$. Split labels into $s$ outside and $f$ free. The outside coordinate set $B$ includes every outside pair. Write $U$ for the other $`q=D-s(s+1)/2`$ coordinates.

## 1. Simultaneous losses

Take positive $`g,t,r,L`$ with $`gt\le f`$, $`r+tL+\lceil\log_2 g\rceil\le s`$. Index $gt$ free bits by $`y_{ji}`$, $`1\le j\le g`$, $`1\le i\le t`$. Among outside bits take $r$ selectors $`S_\lambda`$, $t$ binary banks representing integers $`d_i`$ with $L$ bits each, and distinct group codes of length $`\lceil\log_2 g\rceil`$. Put $N=gr$, $P=Nt$. An array $A$ has $P$ independent uniform integer entries in $`[0,2^L-1]`$. Use the price $`z_A`$ for the crossing score

```math
 \sum_{j,i} y_{ji}\left(d_i-\sum_{\lambda=1}^r A_{j\lambda i} S_\lambda\right).
```

At cell $`e=(j,\lambda)`$ allow every primary $`a_e`$ supported on $B$ whose target winners have group code $j$, selector word the unit vector at $`\lambda`$ and bank values $`d_i=A_{j\lambda i}`$. Outside coordinates not so specified can be tied. A reset $w$ is arbitrary on $B$.

Let $m$ be the least positive integer with $`(3/2)^m\gt b+1`$. Put $`k_*=m(m+1)/2-1`$, $`\rho=1/(4 b^2 m^4 t^3)`$ and assume $`t\gt k_*`$. For every $`1\le h\le N`$, test the bound

```math
 \Pr_A\left[\exists\,w,E,(a_e)_{e\in E}:\ |E|=h,\ \sum_{e\in E}\ell_Q(a_e,w+z_A)\le\frac{\rho}{128b^3 P\,2^L}\right]\le 2^{2b-h(t-k_*)L}.
```

The pair and split are fixed before sampling. Every choice inside the probability may depend on the array.

## 2. Separated sums after a common addition

Let $d$ encode outside words by a linear functional on their singles with distinct integer values. Put $`Y=\pi_B R`$ and let $`b_Y`$ be a supplied real lift size of $Y$. For each outside primary put $`I_a=d(F_{C_s}(a))`$. Given any scale $`M\gt 2\max_{r\in R}\|r_U\|_\infty`$, test the existence of one common addition $H$ with lift size at most $`2b_Y+2q`$, with $`Q'=Q+H`$, $`R'=R+H`$ and $`\pi_B R'=3Y`$, satisfying all of the following.

* For all $`W=(w,z)`$ and $`\max I_a\lt\min I_{a'}`$, the sum of the two losses $`\ell_{Q'}(a,W)+\ell_{Q'}(a',W)`$ is at least $`2M\|z\|_1(\min I_{a'}-\max I_a)`$.
* Call $S$ separated if some decomposition $S=p+v$ has $`v\in F_{Q'}(a)`$ and $`\mathrm{dist}(d(p_B),I_a)\ge1`$. One full table for the new identity has width at most $`b+3b_Y+2q+1`$ with a single common set of at most $`3b_Y+2q+1`$ slots supporting every separated column.
* In that table take any real linear combination of column differences, each between separated sums with equal outside totals within that pair. Let $`\delta`$ be the corresponding combination of differences of the $U$ coordinates. The column combination uses only the same $2q$ slots and the sum norm of its coordinatewise product with the row at $W$ is $`\sum_i|z_i|\,|\delta_i|`$.

## 3. Negative averages

In the setting of Section 1 take one permitted primary $`a_{ev}`$ per cell and each possible vector $v$ of bank values there. Fix any target word $`p_{ev}`$ per primary. Let $`\pi`$ retain only crossings, $`\lambda=1/(N2^{tL})`$ and $`K=\lambda\sum_{e,v}\pi(p_{ev}+F_Q(a_{ev}))`$ with Minkowski addition. Test whether every polytope containing $K$ with lift size $`c\ge1`$ satisfying $`2c\lt N(t-k_*)L`$ exceeds its support at some $`z_A/2^L`$ by more than $`\lambda\rho/(128c^3P\,2^{2L})`$.
