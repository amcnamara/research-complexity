# Two exact rank tests on the same lifted labels

**TENSOR · bit-square-rank · sharing.** The opposite fractional test can be expressed as a decomposition of the identity with separately chosen matrix coefficients for the different frequencies. This decomposition measures an actual block rank. The reached support test has a different fractional version in which **one** block weight must work at all frequencies. The two formulas below are exact on the lift. Passing between the lift and the requested labels costs at most a subexponential factor. Enlarging the Boolean cube to a ternary space has a separate, potentially exponential cost.

## Resources and products

Use [the selectable prints and admissible products](../bit-common-weight/reduction.md#prints-and-admissible-choices) and [the square mixtures](../bit-common-weight/stack.md#image-dimension-of-the-polar-map) at `1393efb46855919ac440e17f813c1d6d000bf558`. There are $r$ data bits, $`n=\Theta(r)`$ Boolean parameters, one literal each, vertex width $`m=\Theta(r)`$ and full print length $`N=2m(2\lceil\log_2 m\rceil+4)`$ at locality two. The selectable graph is fixed. At an edge of a binary tree on raw print bits link equally many opposite data sites by vertex-disjoint paths in some order. A path's enables and final test switch are tied together. Pin unused switches to zero, fix the masks and pin inactive data equal on the two sides. The bit on the remaining $k$ paths is equality of their two words. All crossed inputs are promised.

The square bank computes a shared ternary linear map $C$ of length $`M=O(n)`$ with $`O(n)`$ receiving wires, squares its outputs once with $M$ products and $`2M`$ product inputs, and mixes with $`s=\lceil n/(\log_2 n)^{1/3}\rceil`$ rows. Dense final mixing is free in the model and can use $`O(ns)`$ coefficients and operations. The construction in the parent uses a relative distance above $`3/5`$ and can additionally satisfy its simultaneous image bound (13). The transfer below applies with or without that bound. The observations are exact. Nonuniform choices are fixed, with no runtime randomness. Complete replies alone determine subsequent choices including the tree. In the adaptive version freeze the list on the all-zero input history. Only this history is needed unless explicitly stated. No hidden wire is exposed.

Work over $`F=\mathbb F_4`$ with $`\omega`$ a nontrivial cube root of unity. Write $`A=\mathbb F_3^s`$, $`q=|A|=3^s`$, allowing zero padding. On **any** nonempty set $X$ of reached diagonal words with $`K=|X|`$, let $`Q(x,y)`$ be the list of frozen trits minus their prescribed replies. We have $`Q(x,x)=0`$. Reaching the same history is equivalent to $`Q(x,y)=0`$, by induction on replies. With $`b\times b`$ blocks over $F$, always prescribe diagonal blocks $`I_b`$. Consider two choices of required zero blocks.

| Quantity | Cells required zero | Other off-diagonal cells |
|---|---|---|
| $`\alpha(X,Q)`$ | $`Q(x,y)\ne0`$ | free |
| $`\beta(X,Q)`$ | $`x\ne y`$ and $`Q(x,y)=0`$ | free |

Take the infimum of rank divided by $b$ over all positive block sizes and fillings. The ticket's $h$ is the **scalar** minimum for the first row. A binary scalar representing the bit must satisfy the second row, even if it can assign every unforced cell independently. By expanding both rank factorizations and tensoring the corresponding blocks cell by cell, the two matrices give identity blocks of joint size and zero everywhere else. Thus

```math
K\le\alpha\beta\le h\beta .
\qquad (1)
```

In particular a bound on $`K/\alpha`$ from below also constrains $`\beta`$. It need not lower-bound $`K/h`$.

## Eliminate the shifts without losing a factor

Use lifted labels $`(x,a)\in X\times A`$ and reached relation $`c=a+Q(x,y)`$ between $`(x,a),(y,c)`$. Write $`\widehat\alpha,\widehat\beta`$ for the two block minima there. For either choice $`\tau`$,

```math
\tau\le\widehat\tau\le q\tau .
\qquad (2)
```

Restrict to shift zero, or place the old filling separately on each constant shift with zeros between shifts. These comparisons also hold for scalar ranks.

Let $`P_\lambda(x,y)=\omega^{\lambda\cdot Q(x,y)}`$. In the formulas below $`\circ`$ multiplies an entire block by one scalar. There are two exact identities

```math
\begin{aligned}
\widehat\alpha&=\inf_{b,G}\frac1b\sum_{\lambda\in A}
               \mathrm{rank}_F(P_\lambda\circ G),
   && G(x,x)=I_b,\\[0pt]
\widehat\beta&=\inf_{b,(M_\lambda)}\frac1b\sum_{\lambda\in A}
               \mathrm{rank}_F M_\lambda,
   &&\sum_{\lambda\in A}P_\lambda\circ M_\lambda=I_{Kb}.
\end{aligned}
\qquad (3)
```

**Proof.** Simultaneous translation of the two shifts preserves both zero patterns. We may require the filling to be invariant under every such translation **at the fractional cost**. Indeed given a filling $L$ take the direct sum over $`t\in A`$ of the fillings translated by $t$. Within row block $`(x,a)`$ reindex sum coordinate $t$ by $`u=a+t`$, and within column block $`(y,c)`$ by $`v=c+t`$. The new entry on these internal coordinates is

```math
[v-u=c-a]L((x,u),(y,v)).
```

It depends on the shifts only through $`c-a`$. The new rank and block size have both been multiplied by $q$. Each diagonal block is still the identity. Averaging the entries of $L$ would have no corresponding rank guarantee.

An invariant matrix with block $`D_{c-a}(x,y)`$ has rank equal to the sum of the ranks of the matrices $`\sum_{d\in A}\omega^{\lambda\cdot d}D_d`$. Act on vectors $`\omega^{\lambda\cdot c}v(y)`$ and use character orthogonality over $F$. For the first zero pattern only $`D_{Q(x,y)}(x,y)`$ can be nonzero, giving $G$. For the second, use the invertible change of variables $`D_d=\sum_\lambda\omega^{\lambda\cdot d}M_\lambda`$. Here $q$ is one in $F$ and the Fourier blocks are the $`M_{-\lambda}`$. The entire constraint is evaluation at $`d=Q(x,y)`$, giving the identity in (3). This proves both directions. In particular, an identity decomposition gives an ordinary opposite block filling $`\sum_\lambda M_\lambda`$ on the original labels.

The first line for $`b=1`$ computes the earlier [common-weight sum](../bit-common-weight/reduction.md#a-block-description). Requiring invariance at block size one could raise the scalar minimum on the lift. The second line permits independent matrices but couples them by an equality on **all cells**. Choosing a separate inverse phase to minimize each individual rank in the first line would discard the constraint that makes either test valid.

## Exactly which label choices matter

Adding $`f(x)-f(y)`$ to $Q$ merely reindexes the shift at every vertex. Equivalently each phase is rescaled on rows and columns, and the matrices in the second line absorb the inverse rescalings. If

```math
Q(x,y)=u(x)+v(y)+B(x,y)
```

with $B$ bilinear, add $`v(x)-v(y)`$ and use the reached diagonal to get $`B(x,y-x)`$. Thus the lifted tests depend only on the mixed matrices and the chosen set. On disjoint physical parameter sets the mixed map for the squares is $`B_i(x,y)=2(C_Lx)^\top\mathrm{diag}(w_i)C_Ry`$ in linkage order. Any pins change only pure terms. Equality of the trits after a physical redesign preserves the tests.

* For the opposite test it suffices to check the **entire** reached diagonal set separately for each admissible product. The same filling restricts to every subset. By (2) and (3), a uniform $`2^{o(r)}`$ bound is equivalent to such a bound for the identity decomposition on the entire set with just the mixed map. The cost $`q=2^{o(r)}`$ is uniform even if the number of products is large.
* For the support test one must keep the maximum of $`|X|/h(X,Q)`$ over subsets. Both numerator and denominator can decrease on restriction. Conversely, a uniform near-full scalar rank on all subsets for the mixed map suffices, by (2) and lift reindexing. One low-rank support matrix on the entire set can be used directly for a **positive** conclusion if the ratio there suffices.
* There is a stronger convention under which the opposite test reduces exactly in exponential rate to full Boolean cubes. Fix one nonadaptive list and one tree for **all** histories. Allow all reached disjoint-linkage products over those histories. At fixed pins each word then belongs to a diagonal reply class. There are at most $q$ classes. Combine their lifted witnesses by direct sum, taking repetitions to equalize finite block sizes before passing to infima. Between classes every block may be zero. This costs at most a factor $q$ over the worst class in the mixed test on the full cube. Conversely restrict the full cube. With only the specified zero history, or with different trees after the replies, that covering argument is unavailable.

These reductions concern separate cut matrices. The factors are allowed to change completely between cuts. No bound on compatible scalar tensors follows from a cheap block filling.
