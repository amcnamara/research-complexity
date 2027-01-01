# Why reducing only the intermediate width loses a logarithm

Consider [the square comparison (6)](prices.md#sharing-the-expensive-factor-through-the-count-differences) on an individual cut. Suppose $`L=A+S`$ where $`A\ge0`$ and $S$ is strictly positive. Write $`t=r(S)`$. We have

```math
 C_1(F)\le r(A)+t\,2^t . \qquad (8)
```

Indeed take a nonnegative factorization $`S(x,y)=\sum_{i=1}^t u_i(x)v_i(y)`$. Partition the rows by the nonempty set $B$ of positive coordinates of $u$. In one part put $`a_i=\min_x u_i(x)`$ for $`i\in B`$, with the minimum restricted to this part. Then $`G(y)=\sum_{i\in B} a_iv_i(y)`$ is strictly positive at every column. On this part, for $`0\lt e\le\min_yG(y)`$,

```math
 S(x,y)-e =\sum_{i\in B}(u_i(x)-a_i)v_i(y)+(G(y)-e).
```

Choose one positive $`e\le1`$ small enough for every nonempty part and extend each part by zero outside its rows. The cost is at most $`\sum_{B\ne\varnothing}(|B|+1)=t2^{t-1}+2^t-1\le t2^t`$. Add $A$ to obtain (8).

For $`d\gt3`$, on the [counted hard cuts](prices.md#the-obstruction-on-individual-cuts), $`C_1(F)=\Omega_d(M^{1/3})`$. If $`r(A)=o(M^{1/3})`$, the intermediate width must be $`\Omega_d(\log M)`$. In (6) the two lists combining $S$ and $`R=L-\delta J`$ pay for all ordered pairs of labels. Even if these lists start from optimal separate factorizations, each has length at least of order $`M^{1/3}\log M`$ in this regime. That accounts for the logarithm in (7) **within this proof**. A grouped square factor need not have any decomposition as a product of two one-copy factors. No lower bound on such general factors follows from (8).
