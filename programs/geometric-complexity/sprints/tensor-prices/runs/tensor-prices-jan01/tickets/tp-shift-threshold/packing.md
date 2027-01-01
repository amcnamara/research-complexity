# Three addresses cost the cube root of the table size

**Author theorem.** Fix any Boolean table $`F(a,b,c)`$ on three alphabets of size at most $K$ each, $`K\ge1`$. Pad the alphabets to $`[K]=\{1,\ldots,K\}`$. Work on the rectangle of all accepting triples against all rejecting triples. Primes denote the column triple. Write $`D_A=[a\ne a']`$, and similarly for the other two letters. Put $`P=2^{K+1}`$ and $`\eta=4/P^2=4^{-K}`$. Then exact real nonnegative rank satisfies

```math
 r(D_A+D_B+D_C-\eta J)\le 7K. \qquad (1)
```

Here $J$ is all ones. The coefficients of the products depend on $F$. A label is paid once and the two factors can depend on the entire respective triple. The proof pays for selecting a scalar by the first two letters, then reading one prescribed sign of that scalar with the third letter. There is no approximation and the small positive shift is essential to this estimate.

## Store a column of signs in an odd integer

For each fixed $`(a,b)`$ set $`s_j=2F(a,b,j)-1`$ for $`1\le j\le K`$. Define $`d_j=2^{K+1-j}`$ and form the numbers in reverse order,

```math
 z_K=1,\qquad z_{j-1}=d_j+s_j z_j,\qquad Z(a,b)=z_0.
```

Descending induction gives $`1\le z_j\le d_j-1`$ for $`1\le j\le K`$ and $`1\le z_0\le P-1`$. Indeed $`d_K=2`$ and $`d_{j-1}=2d_j`$ for $`j\gt1`$. The forward fold $`z_j=|z_{j-1}-d_j|`$ therefore recovers the prescribed side of the fold with distance at least one. This works for **every** sign pattern. Use $`w_j`$ for the column sequence built from $`(a',b')`$. Put $`z=z_0`$ and $`w=w_0`$.

## Pay for the first two addresses

The hybrid $`h=Z(a,b')`$ serves only in the identity. The first two letters provide the reserve

```math
\begin{aligned}
 P^2(D_A+D_B)-(z-w)^2
 &=P^2 D_A-(h-w)^2\\[0pt]
 &\quad + B(w),\\[0pt]
 B(t)&=P^2D_B-(z-t)^2+(h-t)^2 .
\end{aligned}
```

The first line on the right is nonnegative because $`a=a'`$ implies $`h=w`$, and all numbers lie in $`[0,P]`$. It costs $K$ products by fixing $a$ with a row indicator and evaluating the price on the column. Now $B$ is affine in $t$. Both $`B(0)`$ and $`B(P)`$ are nonnegative, since $`b=b'`$ implies $`z=h`$ and otherwise $`(z-t)^2\le P^2`$ at the two endpoints. Write

```math
 B(w)=(1-w/P)B(0)+(w/P)B(P).
```

For each endpoint use one product per $`b'`$. The row uses the labeled value for $`b'`$ to evaluate $B$, and the column multiplies its label indicator by the corresponding weight. This costs $`2K`$ further products. In particular there is no charge of $`K^2`$ for the entries of $Z$ as labels. This model prices the number of products, with no bound on the number of coefficients in a factor.

## Charge the selected sign

Write $`U_j=(z_{j-1}-d_j)_+`$, $`V_j=(d_j-z_{j-1})_+`$ and use primes for the corresponding functions of the column. Folding subtracts a nonnegative sum of two products from the squared difference,

```math
 (z_{j-1}-w_{j-1})^2-(z_j-w_j)^2=4(U_j V'_j+V_j U'_j).
```

At the last level $`z_K=w_K=1`$. For $`I_j=[c=j]`$ and $`I'_j=[c'=j]`$, acceptance implies $`U_j\ge I_j`$ and rejection implies $`V'_j\ge I'_j`$. Hence

```math
 (z-w)^2-4[c=c']
 =4\sum_{j=1}^K \big((U_j-I_j)V'_j+I_j(V'_j-I'_j)+V_j U'_j\big).
```

This uses $`3K`$ products, including when the selected signs are at different positions. Add $`(P^2-4)D_C`$ at cost $K$ by row letter. The result is $`(z-w)^2+P^2D_C-4`$. Adding the first two addresses and dividing by $`P^2`$ proves (1). This argument uses the integer square fold of [Hrubeš, Lemma 6](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) with a specified sequence of sides.

## Balanced grouping of block counts

Split $`N=dm`$ bits into $d$ disjoint blocks of length $m$. Let $`x_i,y_i`$ denote their counts, $L$ the Hamming table across the cut of an arbitrary nonconstant Boolean function of the counts, and

```math
 T(x,y)=\sum_{i=1}^d(x_i-y_i)^2.
```

All statements about $T$ can be read on the grid or pulled back to words by evaluating each side's own counts. Use $`q=\lceil (m+1)^{1/3}\rceil`$, and write each count using three digits in base $q$, including leading zeros. Group by digit position across the $d$ blocks, so each of the three new addresses has at most $`K=q^d`$ values. Define the table on the attained triples and fill other entries arbitrarily. In particular for three blocks one may simply take the three original counts, with $`K=m+1`$.

For the three-digit grouping let $`E_{ij}`$ indicate different digits at position $j$ of block $i$ and $`D_j`$ indicate different whole addresses in that position. The identity

```math
 T-\tfrac{\eta}{3}J
 = \sum_i \left((x_i-y_i)^2-\tfrac13\sum_j E_{ij}\right)
 +\tfrac13\sum_j\left(\sum_i E_{ij}-D_j\right)
 +\tfrac13\left(\sum_jD_j-\eta J\right) \qquad (2)
```

has nonnegative terms. A nonzero integer difference pays at least one. An address changes only if some digit in that address changes. Price each first parenthesis by its $`m+1`$ row counts and each second parenthesis by its $K$ row addresses, then apply (1). Thus

```math
 r(T-\tfrac{\eta}{3}J)\le d(m+1)+10K. \qquad (3)
```

The [four products per bit](https://github.com/amcnamara/research-complexity/blob/63165f85b6ba1cce0b0cc1b1bcfebb22799901d0/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift-joint/joint.md#an-explicit-small-shift-certificate) give $`r(mL-T)\le4N`$. For a block with counts $i,k$ each mismatch of type $`(1,0)`$ contributes $`(m-i)+k`$, and type $`(0,1)`$ contributes $`i+(m-k)`$. Summing gives $m$ times the block distance minus $`(i-k)^2`$. Consequently

```math
 r(L-\tfrac{\eta}{3m}J)\le4N+d(m+1)+10K
 =O_d\big(N+(m+1)^{d/3}\big). \qquad (4)
```

This estimate is for each fixed number of blocks. Every smaller positive shift costs at most one extra product. In the three-block specialization directly use $`T-\sum_j D_j`$ at cost $`3(m+1)`$ and (1), so $`r(L-(4^{-m-1}/m)J)\le4N+10(m+1)`$. The square therefore costs at most this much per copy without restricting the allowed grouped factors.

**Bit specialization.** For a truth table on $n$ individual bits, split the bits into three groups of sizes differing by at most one and take $`K=2^{\lceil n/3\rceil}`$. The excess of each group's Hamming distance over its single disagreement indicator costs at most $K$ products by row word. Thus the worst minimum shifted rank for arbitrary $n$-bit predicates is at most $`10K`$. This consequence uses the very same one-copy price. It makes no claim that the factor descriptions can be evaluated by small circuits.
