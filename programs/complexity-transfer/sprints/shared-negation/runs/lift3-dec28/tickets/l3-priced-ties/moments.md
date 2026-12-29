# Joint sign and nullity on separated masks

**GUARD · reuse · candidate.** Use [the exact mask problem (1)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. Put $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$, $`M=16P`$, $`N=2M`$, $`h=g`$, $`16\le g\le\ell`$ integral and growing, $`m=M+2g`$. All vector spaces are binary. In this proof only, sample the $`m\times(N+1)`$ augmented matrix $`[B\mid t]`$ with independent uniform entries. We will fix a single admissible realization before any law-dependent choice of tests.

For a mask $T$ of the ordinary positions write $`n_T=|T|-\mathrm{rank}(B_T)`$, and $`T^+`$ for the extension of this column set by the mark. Then $`n_{T^+}=n_T+[t\in\mathrm{span}(B_T)]`$. Use at any fixed mask either event of membership or nonmembership with nullity in a prescribed subset of $`[g,7g]`$. Write $`I_T`$ for the event indicator and $`p_T`$ for its mean over the matrix. The events can differ at different masks.

**Claim.** Take $u$ fixed masks in the weight interval $`[M,M+g)`$, satisfying $`|T_i\setminus T_j|\ge a`$ for all ordered pairs $`i\ne j`$. This allows a choice $a$ of our own if $`u=1`$, say at most $M$. For a sufficiently large absolute constant $C$, if

```math
                 a\ge C u^2(g^2+\log_2 M),
```

then

```math
        \left|\mathbb E\prod_{i=1}^u(I_{T_i}-p_{T_i})\right|
                      \le 2^{-\Omega(a/u^2)} .                       \qquad (2)
```

The estimate allows every coordinate of a mask to be shared with some other mask. In particular in a multidimensional box of masks, no corner need have a private column.

## Counting joint moments

Write $`G(n,l)`$ for the number of $l$-dimensional subspaces of an $n$-space, zero outside $`0\le l\le n`$. For each mask choose just one of $`S_i=T_i,T_i^+`$. These sets have sizes at most $m$, and separation at least $a$ still holds. An individual moment is

```math
          \mathbb E G(n_{S_i},l)=G(|S_i|,l)\,2^{-ml}
                             \le 4\cdot2^{-l^2}.
```

Indeed any given subspace must be killed by $m$ independent random rows. Counting ordered bases gives the last inequality since $`\prod_{j=1}^l(1-2^{-j})\ge1/4`$.

For nonnegative orders $`l_i`$ let $`D=\sum_i l_i`$. Compare the product moment for one matrix to its value with independent matrices across masks. The excess is nonnegative and at most

```math
     2^{-a+D^2+D}
       \ \ge\space
       \mathbb E\prod_i G(n_{S_i},l_i)
                  -\prod_i \mathbb E G(n_{S_i},l_i) .             \qquad (3)
```

To see this, sum over ordered lists of basis vectors for the chosen subspaces, dividing by the respective counts of bases. Each vector is embedded by zeros outside its mask. A list of global rank $r$ contributes $`2^{-mr}`$ for one matrix, versus $`2^{-mD}`$ independently. Only $`r\lt D`$ matters. We may drop the basis denominators for an upper bound on its contribution.

Choose positions of a global basis in at most $`2^D`$ ways and all expressions of the other rows in at most $`2^{D^2}`$ ways. At least one dependent vector from some group $i$ has to use a chosen vector belonging to another group $j$, by independence **within** each group. Fix such a pair from the expressions. Before imposing relations, assign each chosen vector freely on its own mask. This gives at most $`2^{mr}`$ choices. On every position of $`S_j\setminus S_i`$ the indicated combination has to vanish, determining that bit of the vector from $j$ after fixing all other chosen vectors. These constraints cost a factor at most $`2^{-a}`$. All other conditions only decrease the count. Multiplication by $`2^{-mr}`$ proves (3). This estimate also permits every $`l_i=0`$.

## Recovering an indicator at small cost

For $`0\le j\le K`$ the truncated subspace inversion is

```math
 F_j(n)=\sum_{l=j}^{K}(-1)^{l-j}
      2^{\binom{l-j}{2}}G(l,j)G(n,l).
```

At $`n\le K`$ it equals $`[n=j]`$. Indeed count nested subspaces to replace $`G(l,j)G(n,l)`$ by $`G(n,j)G(n-j,l-j)`$ for $`n\ge j`$, then expand $`\prod_{r=0}^{n-j-1}(1-2^r z)`$ at $`z=1`$. The coefficient of $`z^b`$ in that product is $`(-1)^b 2^{\binom b2}G(n-j,b)`$ by multiplying one factor at a time, using the subspace recurrence $`G(n+1,b)=G(n,b)+2^{n+1-b}G(n,b-1)`$. The recurrence follows by separating subspaces in a fixed hyperplane and those meeting it in dimension $`b-1`$.

The coefficient at order $l$ in $`F_j`$ is bounded in absolute value by $`4\cdot2^{\binom l2-\binom j2}`$. Hence in any sum of the $`F_j`$ with multipliers in $`[-1,1]`$, it is at most $`16\cdot2^{\binom l2}`$. For $`n\gt K`$ the ratio of consecutive absolute majorants, lower order over higher, is

```math
       2^{1-l}\frac{G(n,l-1)}{G(n,l)}
           =2^{1-l}\frac{2^l-1}{2^{n-l+1}-1}\le 2/3 .
```

Thus $`64\cdot2^{\binom K2}G(n,K)`$ bounds the error of this substitution at every $n$, since the desired linear combination of indicators vanishes above $K$.

Crucially the two overlapping nullities need **no joint moment within a mask**. For membership with nullity $j$ use

```math
             [n_T\le j]-[n_{T^+}\le j] .
```

For nonmembership with nullity $j$ subtract this from $`[n_T=j]`$. For a set of allowed nullities, sum these identities. Each single-nullity indicator in either list now has a multiplier of absolute value at most $`7g+1`$.

## Product error and separation

Take $`K=\lfloor\sqrt a/(16u)\rfloor`$, so $`K\ge7g`$ with the stated choice of $C$. Let $`f_i=I_{T_i}-p_{T_i}`$, and $`F_i`$ its approximation by the above substitutions. With $`C_1`$ an absolute constant,

```math
 \begin{aligned}
   |F_i-f_i|&\le W_i=C_1(g+1)2^{\binom K2}
                       (G(n_{T_i},K)+G(n_{T_i^+},K)),\\[0pt]
   \mathbb E W_i&\le 2^{-K^2/3}.
 \end{aligned}                                                     \qquad (4)
```

Each of $`F_i`$ and $`1+W_i`$ has absolute coefficient sum at most $`2^{K^2}`$ for large $K$. This includes the centering constant. Apply (3) to either product after expansion. Its mean differs from the independent mean by at most

```math
           2^{-a+(uK)^2+uK+uK^2}\le 2^{-a/2}.
```

Also $`|\prod F_i-\prod f_i|\le\prod(1+W_i)-1`$ by expanding in the errors and using $`|f_i|\le1`$. With independent matrices the mean of the right side is at most $`(1+2^{-K^2/3})^u-1`$. With one matrix add at most $`2^{-a/2}`$. The independent centered product has mean zero. Combining the errors gives (2), since $`K^2`$ is at least a sufficiently large multiple of $`\log_2 M`$ and $`u\le\sqrt M`$ in the application. This comparison is over the random matrix. A separate step is needed for a post-law choice of queries on **one fixed** matrix.
