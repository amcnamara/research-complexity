# A common nonnegative factorization for tilted squared distances

This supplies the scalar step of [the finite price test](grid.md). Rows are scalars $u=a/b$ with $`|a|\le b\le B`$ and $a,b$ integers, $`b\gt0`$. Columns have centers $v=p/q$ in the same set and an arbitrary real tilt $`|\xi|\le1`$. Fix $`r=\lfloor\log_2 B\rfloor+1`$ for $`B\ge1`$. There exists $`L_0`$ with $`\log_2 L_0=O(r^3)`$ such that for **every** $`L\ge L_0`$ the table

```math
 L(u-v)^2-\xi(u-v)                                                     \qquad (1)
```

has a nonnegative factorization with at most $`2(r+1)^2+1`$ products. The row factors are independent of $`v,\xi,L`$. In particular the ordinary squared-distance matrix on all these rationals has nonnegative rank $`O(\log^2(2B))`$. It is enough to use a logarithmic number of products for a common denominator, as detailed below.

## Homogeneous reflections

Represent $u$ by $(a,b)$ and divide all row entries at the end by $`b^2`$ with the **original** denominator. Use the following deterministic sequence of folds. Each has a reflection $R$ and a quadratic test $`\ell`$ satisfying $`\ell(Rz)=-\ell(z)`$. Keep the vector $z$ when $`\ell(z)\ge0`$ and otherwise take $Rz$.

1. Take $R(a,b)=(-a,b)$ and $`\ell(a,b)=2ab`$. This puts the first entry in the nonnegative half-line.
2. In one round, for $`c=2^r,2^{r-1},\ldots,2,1`$ use $R(a,b)=(cb-a,b)$ and $`\ell(a,b)=b(cb-2a)`$. Then use $R(a,b)=(b,a)$ with $`\ell(a,b)=a^2-b^2`$.
3. Perform $r$ rounds. There are $`1+r(r+2)=(r+1)^2`$ folds altogether.

If $`b\gt0`$, at the start of a round both entries are nonnegative integers at most $B$, hence $`0\le a/b\le2^r`$. A shear reflection in the round folds the interval $[0,c]$ of ratios to $[0,c/2]$. Therefore before exchange $`0\le a\le b/2`$, and the next denominator is at most half the previous one. The next numerator is the old denominator. Once $b=0$, further tests keep the vector unchanged, even at a tie. Since $`B\lt2^r`$, the final vector has the form $`(a_*,0)`$.

## Paying two products per fold

Start on each column with the homogeneous quadratic form

```math
 Q(a,b)=L(a-vb)^2-\xi(a-vb)b .
```

At each fold write the current form as $`Aa^2+Cab+Eb^2`$. Then $`Q(Rz)-Q(z)=k\ell(z)`$ with $k=-C$ in the first fold, $k=cA+C$ for a shear and $k=E-A$ for exchange. Take $Q'$ equal to $Q$ when $`k\ge0`$ and $`Q\circ R`$ otherwise. With $z'$ the folded vector, the identity

```math
 Q(z)=Q'(z')+[-k]_+[\ell(z)]_+ + [k]_+[-\ell(z)]_+,\qquad [t]_+=\max(t,0),                      \qquad (2)
```

is exact for both signs and all ties. The row update is independent of the column update. Iterate, then use one last product of $`a_*^2`$ with the final form at $(1,0)$. The algebra of (2) and the reflection differences is in [Grid.lean](Grid.lean).

To verify that last coefficient, let $`H_*=\prod(1+c)`$ over **all** the shear steps with multiplicity. Each reflection is an invertible integer map. A subproduct in either order sends $(1,0)$ to a nonzero integer pair $(A',B')$ of maximum absolute coordinate at most $`H_*`$. The last coefficient is the starting $Q$ evaluated at such a pair. Either $A'-vB'=0$, or $`|A'-vB'|\ge1/B`$. Consequently $`L_0=BH_*+1`$ suffices. Its logarithm is $`O(r^3)`$ by the schedule. The argument accommodates a zero final coefficient and does not assume that every reverse choice is a tested ray. The division by the original $`b^2`$ recovers (1). Equivalent presentations of a rational give identical row entries by homogeneity.

**Common denominator.** If all rows and centers are multiples of $1/N$ in $[-1,1]$, start instead with $(a,N)$, $`|a|\le N`$, and let $`r=\lfloor\log_2 N\rfloor+1`$. Use the sign fold followed by the shears $R(a,b)=(cb/N-a,b)$ for $`c=2^r,\ldots,2,1`$ in descending powers of two, with the corresponding real coefficient $c/N$ in the test. The first entry is an integer in $[0,1/2]$ at the end, hence zero. The last product uses the form at $(0,1)$. All reverse subproducts there give $(j/N,1)$ for an integer $j$. Thus $`L\gt N`$ suffices and $2(r+2)+1$ products work.

## Prior comparison

[Hrubeš, Theorem 1 and Corollary 2](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=3) ([2012 article](https://doi.org/10.1016/j.ipl.2012.02.009)) gives the logarithmic upper bound for squared distances on consecutive integers and its integer range consequence. [Bogomolov et al., v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) give the corresponding polygon construction. The [previous fold calculation](../broken-symmetry/addition.md#a-common-lift-and-all-row-coefficients) at `99aafda93981300a3951a9304f5c920f38526d2a` places the prices on the other side of the factorization. In the common denominator case one can also transpose that polygon factorization, using a normal in the cone of the prescribed center.

[Kaibel and Pashkovich, v1, Remark 2](https://arxiv.org/pdf/1011.3597v1#page=5) ([conference](https://doi.org/10.1007/978-3-642-20807-2_23)) charge two inequalities per reflection relation. Here the reflection on quadratic coordinates has just one changing direction. The extra point for varying denominators is the fixed sequence arriving at a **single ray**, together with a quantitative bound on all the reverse images for the tilted columns. Clearing all denominators first can have a much larger cost. [Shitov, v1](https://arxiv.org/pdf/1607.08097v1#page=1) studies algebraically independent points. No polylogarithmic assertion for arbitrary real locations is used here.
