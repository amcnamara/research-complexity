# Adding regular cases at degree n

Fix $`3\le K`$ and $`n\ge 2K+3`$. Let $`G_K(V)`$ be the [integer triangle sum](coherent.md) and $`E(V)=G_K(V)+\sum_i s_i(V)`$ its full list. This is one on all tournaments with a leading component of size at most $K$. We now enlarge that domain at the same degree.

Choose rational weights $`w_T`$ on triples of labels before seeing the tournament, and let $`\tau_T`$ be the sum of its two oriented triangle indicators. Each triple has two specified labels to delete, leaving $`A_T`$ of size $`n-2`$. Consider the **one** full list

```math
E(V)+\sum_T w_T\tau_T(1-E(A_T)). \qquad (11)
```

The claim is exact pointwise equality to one on the **union** of these domains.

1. The leading component has size at most $K$, with any number and sizes of cyclic components below it.
2. Every vertex has at least $`K+1`$ losses, and $`\sum_T w_T\tau_T=1`$.

In particular on odd $n$ a single list works both on the first domain and on **all** regular tournaments, with mass

```math
O\left(n+3^K\binom nK\right),
```

integer star coefficients one and triangle denominators dividing $`(n^2-1)/8`$. Its maximum degree is $n$. Thus at $`K\le (1/2-\epsilon)\log_2 n`$ for fixed $`0\lt\epsilon\lt1/2`$ it retains the promised saving in the leading exponent despite adding cases where [dense corrections alone](regular.md) need exponential mass.

## Evaluation and legal columns

On the first domain, let $H$ be the leading component. If $`H\cap A_T\ne\varnothing`$, this intersection still beats all other labels in $`A_T`$, so its full list gives one. Otherwise the two deleted labels contain all of $H$. One of them is a global winner, ruling out a cycle on $T$. Thus every correction vanishes individually.

On the second domain all stars and all terms of $`G_K`$ vanish, both on $V$ and on each $`A_T`$. Even after deleting two labels every remaining vertex loses at least $`K-1`$ times, while a triangle term requires one with at most $`K-2`$ losses. Equation (11) reduces to the supplied triple sum.

For literal accounting expand $`\tau_T`$ in **two different ways** within the same expression.

* In $`\tau_T`$ and in $`-\tau_T s_i(A_T)`$ use both oriented triangles positively before applying the external sign and weight. The local star is an ordinary multiplier. The degrees are three and $`3+(n-3)=n`$.
* For each triangle term $`cW`$ in $`G_K(A_T)`$ use $`-cW+c\sum_{i\in T}s_i(T)W`$ before applying $`w_T`$. This is valid because on a triple either there is exactly one winner or the triple cycles. The old triangle is retained, and the degrees are $`n-2`$ and $n$.

All edges internal to $T$ are disjoint from those internal to $`A_T`$, since those two sets share one label. No comparison outside an allowed multiplier is used. In particular there is no auxiliary variable representing $E$. The two extra degrees saved in the second expansion are essential to the charge.

Write $`B_m,C_m`$ for the triangle mass and support of the merged list (6) at size $m$. Let $u$ be the number of nonzero weights and $`W_1=\sum |w_T|`$. Then the full support and absolute coefficient mass after merging are bounded respectively by

```math
\begin{aligned}
n+C_n+u(2(n-1)+4C_{n-2}),\\[0pt]
n+B_n+W_1(2(n-1)+4B_{n-2}).
\end{aligned}
```

Indeed both cycle orientations for the bare part and for every local star have been paid, together with four copies per old triangle. These are upper bounds, allowing equality of columns even across different choices of deleted labels. For a common denominator $D$ on the supplied weights the merged coefficients have denominators dividing $D$, absolute values at most the mass bound, and numerators bounded by $D$ times that bound. One can output the expanded list and sort by its at most $n$ ordered pairs, summing the exact numerators. This costs polynomial time per occurrence in $n$ and the bit length of the weights using comparison sorting, since the logarithm of the number of occurrences is polynomial in $n$. No integer claim follows just from clearing $D$.

## Choosing weights

For a fixed label $v$, use every triple through $v$, deleting the other two labels. In a regular tournament on $`n=2r+1`$ labels the number of such cyclic triples is $`t=r(r+1)/2`$ by the [outdegree sum](regular.md). Take $`w_T=1/t`$. This gives the claimed bound since $`W_1=\binom{n-1}2/t\lt8`$. More generally the same calculation uses $`r=(h-1)/2`$ for an odd regular leading block of **specified** size $`h\ge2K+3`$ containing $v$, with any lower tournament. A cycle through $v$ cannot cross the cut. In that version $`W_1=O(n^2/h^2)`$. There is no assumption that the other members of this leading block are known.

Alternatively, if the new domain has a fixed positive total of $z$ cyclic triples and satisfies the loss bound, use all triples at weight $`1/z`$, with any deterministic deletion pair. This permits a label-independent test, including prescribed sums of cycle counts over ordered components. In particular, one may take a regular leading block of specified size and a transitive remainder without designating a member. These choices give separate lists for separate promises.

## Checks and failure outside the promise

[Literal replay](joint.py) expands the formula of degree $n$ and merges signed coefficients. For $`K=3`$ and a specified center in a nine-label regular block, the correction uses denominator ten. On nine labels the total triangle support is 8,456 and triangle mass $`4984/5`$ including the earlier terms. The replay checks 1,344 assignments on the first domain with three top labels in every placement, singleton winners and 500 labeled regular assignments. On twelve labels the same nine-label leading size gives triangle support 54,450 and mass 5,841. The code checks 25 regular leaders above a separate directed triangle.

Moving the specified center into a transitive tail below a regular nine-label leader defeats the twelve-label list. The minimum loss is still four and every tested triple through the specified vertex is transitive, so the full value is zero. Even an unrestricted choice of weights in (11) cannot cover all high-loss inputs for large $n$ at fixed $K$. Average any hypothetical valid weights over permutations on that domain. They become equal on every triple, so the total number of cycles would have to be constant. At odd $`n\ge2K+5`$ a regular tournament and the same tournament with one edge reversed both qualify. Their cycle counts differ by one because the number of transitive triples is the sum over vertices of the number of pairs of outneighbors. Thus the precise family (11) needs additional information to give a general repair.
