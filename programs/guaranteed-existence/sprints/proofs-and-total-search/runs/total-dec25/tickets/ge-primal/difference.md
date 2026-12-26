# Recurse on the insertion difference itself

**Stronger candidate.** For $`L=\log_2 n`$, a static signed unit identity of degree $n$ for the same ordering instance has support and absolute mass

```math
2^{(L^2+L)/2+O(1)}.
```

This improves the [first construction](proof.md) by a factor $`\Theta(n^{\log_2(3/2)})`$. The [independent review](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` covers the first construction and estimates its logarithm to bounded additive error. Its test changing the pivot order motivated looking for additional cancellations. The result here uses a different recursion and has not received that review.

## Derivation

Use the same notation for stars, blocks and $F$ as in the first construction. Define the signed change $`D(S,x)=F(S+x)-F(S)`$. The size parameter for $D$ **includes** the new vertex. For any two nonempty disjoint blocks the shared correction (2) reads

```math
F(B\cup R)=F(R)+\sum_{i\in B} B_i D(R,i)
                      +\sum_{j\in R}R_j F(B+j). \qquad (6)
```

To compute $`D(A\cup R,x)`$, put $`B=A+x`$ and subtract (6) with $A$ from (6) with $B$. The entire bare copy on $R$ cancels. Each old star in $A$ gains a comparison against $x$, whose difference from one is the negative opposite literal. Thus

```math
\begin{aligned}
D(A\cup R,x)={}&s_x(B) D(R,x)\\[0pt]
 &-\sum_{i\in A}s_i(A)x_{xi}D(R,i)\\[0pt]
 &+\sum_{j\in R}R_j D(A+j,x). \qquad (7)
\end{aligned}
```

All comparisons between the blocks are unrestricted. The last sum includes exactly the residual change in the terms where the local winner is in $R$. There is no division or new variable. Equations (6) and (7) alternately expand ordinary deficits and differences, with the important simplification that (7) needs only differences as children.

For $n$ total labels split into $`a=\lceil n/2\rceil`$ in $B$ and $`b=\lfloor n/2\rfloor`$ in $R$. In (7) keep $x$ in $B$. Use these rules from four labels onward. On two labels $F$ is zero. On three labels both $F$ and $D$ are the two oriented triangles, since the old pair has a winner. This proves both identities by induction, including cases where inserting a winner makes the change negative. For example, inserting above a cyclic triple gives $`-1`$. Append all $n$ full stars once to the expansion of $F$.

## Distinctness, signs and charges

Every $D$ term is connected, touches all its vertices and has exactly $n$ edges with just one undirected cycle, a directed triangle. In the first sum or term of (7) the child on $R$ plus one vertex acquires a tree on $B$ attached at that vertex. In the last sum it acquires a star on $R$ attached at $j$. Added and old edge sets are disjoint. There can be no second cycle.

The last group in (7) is distinguished by having at least two triangle vertices in $B$. Its internal $R$ edges identify $j$. In the middle group the star of $i$ on $A$ identifies $i$ when $A$ has at least two vertices, and the edge $`x\to i`$ is the only internal $B$ edge out of $x$. The first term has all $`|A|`$ such edges. If $A$ is a singleton the guards coincide. After stripping that common edge the first child touches $x$ and omits $i$, while the second touches $i$ and omits $x$. In all cases the child is uniquely recovered.

For (6) the bare group lacks internal edges of $B$. The other two groups have them and are distinguished by the triangle side as above. In those groups the internal star on the multiplier side recovers its root. The stars for the final identity have no triangle. Thus merged coefficients are still signed units. The degree of an $F$ column is at most $n$ by the same attachment count, with equality in the $D$ groups.

Let $`U_n`$ count the terms in (7), $`H_n`$ those in (6) excluding final stars. Start with $`H_2=0`$ and $`H_3=U_3=2`$. For $`n\ge4`$,

```math
\begin{aligned}
U_n &= a U_{b+1} + b U_{a+1},\\[0pt]
H_n &= H_b + a U_{b+1} + b H_{a+1}.
\end{aligned}
```

To count positive and negative occurrences replace each scalar by a pair, all bases positive, and replace $`aU_{b+1}`$ **only in the first line** by $`U_{b+1}+(a-1)\,\mathrm{swap}(U_{b+1})`$, with swap exchanging components. Add $`(n,0)`$ to the final pair for $H$. The term count equals the binary coefficient count and the unary cost. Each signed column needs $`O(n\log n)`$ bits to list its ordered pairs and specify the violation. Direct expansion with logarithmic-bit labels takes $`O((n+H_n)n\log n)`$ bit operations with ordinary array access, since each internal call has at least two productive children and the attachments cost at most a full list per child.

## Comparison

First $`U_n\le H_n`$ from three labels onward by subtracting the two recurrences. For $`k\ge7`$, $`U_{k+1}\le2U_k`$. Check seven directly. For $`k=2m`$ use $`U_k=2mU_{m+1}`$ and $`U_{k+1}=(m+1)U_{m+1}+mU_{m+2}`$. For $`k=2m+1`$ compare that latter expression with $`U_{k+1}=2(m+1)U_{m+2}`$. Both inequalities follow from $`U_{m+2}\le(3-1/m)U_{m+1}`$ for $`m\ge4`$. This holds directly for $`m=4,5`$ and by the inductive doubling bound thereafter.

Consequently $`U_{b+1}\le2H_b+2(b-1)`$ with equality up to $`b=4`$ and strict inequality for $`b\ge5`$ (check $`b=2,\ldots,6`$ directly). The right side is the first construction's insertion charge with $H$ in place of $T$. Induction gives $`H_n\le T_n`$ with strict improvement for $`n\ge10`$. Hence the strict comparison to [Appendix C](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) from six labels is preserved.

For the asymptotic count apply the path estimate of the [review](../ge-check-two/review.md) to the two recurrences jointly. At any call of size $m$ at least six the sum of child multiplicities is $m$ or $`m+1`$. Every child has size between $`m/2-1/2`$ and $`m/2+3/2`$. Bound the count above and below by following a largest or smallest **count** child and multiplying by that sum. Stop below six, where both possible counts on three to five labels are bounded away from zero and infinity. At depth $h$ the size differs from $`z_h=n/2^h`$ by between $`-1`$ and $`3`$, by iterating the rounding errors. Each internal $`z_h\ge3`$, and the last lies between $`3/2`$ and $`6`$. The factor logarithm is $`L-h+O(1/z_h)`$, whose error sums to a constant. Both paths therefore give, for $`d=L+O(1)`$,

```math
\log_2 H_n=dL-\frac{d(d-1)}2+O(1)=\frac{L^2+L}{2}+O(1).
```

Adding the stars changes this by a bounded amount. The first recurrence instead has multiplicity sum $`3m/2+O(1)`$ plus a quadratic additive term absorbed by a bounded increase in multiplicity as shown in the review. This accounts for the factor in the opening comparison.

## Replay

Run `python3 -B difference.py` with [verify.py](verify.py) alongside it. The [test](difference.py) expands the direct construction and a second control using $`F(S+x)=F(S)+D(S,x)`$. It checks the two pointwise identities on all tournaments through seven labels and merges and checks signs, degree and triangle counts through eighteen. The control uses a separate ordering of the children, with the inserted label last. The following counts include stars.

| Labels | Positive | Negative | Mass | First construction | Appendix C |
|---|---|---|---|---|---|
| 6 | 50 | 6 | 56 | 56 | 58 |
| 10 | 392 | 130 | 522 | 542 | 1,014 |
| 12 | 932 | 318 | 1,250 | 1,322 | 4,084 |
| 16 | 3,464 | 1,696 | 5,160 | 5,800 | 65,520 |
| 18 | 5,942 | 3,322 | 9,264 | 10,992 | 262,126 |

The review's changed-pivot test already gives $`1{,}298`$ at twelve, also above $`1{,}250`$. Neither construction beats the [reported six-label real optimum](https://arxiv.org/pdf/2205.03577v1#page=15) of $`52`$. The [block limits](limits.md) still apply to (6). In the repeated restriction test the change on inserting a loser is zero and the change on inserting a winner is the negative old $F$, **as functions**. This alone does not establish a bound on how often each individual projected column can survive.
