# Exponential cost with a fixed alphabet

The [explicit example](source.md) lets the alphabet grow. A nonuniform choice with a fixed alphabet gives a stronger bound in terms of the full input length. Along a sequence of lengths $N$ there are one-NOT sources with

```math
 s+b+R+S_0(f)+1=O(N\log^4 N)
```

for which, on **every** redesigned producer of the exact one cofactor, exact support-only realization requires either $`2^{\Omega(N)}`$ gates or $`2^{\Omega(N)}`$ rectangles at one node. Even allowing tags, polynomial gates and covers require different decisions for proofs of $`2^{\Omega(N)}`$ distinct identical supports. The large constant alphabet is used only for a clean parameter margin.

## Two properties of the pure words

Take $t$ prime, $`n=16t`$, $`k=8t`$, $`\ell=256`$, $`q=2^\ell`$, $`N=nq+2`$. A symbol consists of $`\ell`$ bits. The new code has $`q^k`$ words. Require the following two properties.

1. Agreement outside any set of at most $`6t`$ positions forces equality.
2. Every prescription on $`j\le6t`$ positions has exactly $`q^{k-j}`$ extensions.

Put $`d=k\ell`$. Use the binary linear space of pairs $`(x,Tx)`$ for $`x\in\mathbb F_2^d`$, grouping consecutive bits into symbols. Here $T$ is a binary Toeplitz matrix with independent fair bits on its $`2d-1`$ diagonals. For each fixed nonzero $x$, the vector $Tx$ is uniform. Indeed, with $`T_{ij}=a_{i-j}`$ and $`j_0`$ the least index with $`x_{j_0}=1`$, row $i$ uses the fresh bit $`a_{i-j_0}`$ plus bits of smaller indices. In increasing row order each successive output is fair conditional on the earlier outputs. The same holds for the transpose by symmetry of the law.

The orthogonal complement consists of $`(T^{\mathsf T}y,y)`$. For either space, a fixed nonzero vector lies in the space with probability at most $`2^{-d}=q^{-8t}`$. There are at most $`2^{16t}q^{6t}`$ vectors supported on at most $`6t`$ symbols. The union bound for the two spaces is at most $`2^{1+16t}q^{-2t}\lt1`$. Fix a matrix avoiding all those nonzero vectors. In the code itself their absence proves property 1 by taking differences. In the orthogonal complement their absence proves property 2. A nonsurjective projection would admit a nonzero binary linear functional vanishing on its image, giving just such a vector in the complement. A surjective linear map has equal fiber sizes. This argument establishes existence at each parameter. It gives no uniform choice of the matrix.

## The original price

Keep the [source and selector rule](source.md#the-source-and-the-supplied-language) with this new pure membership test $P$. The same truth table calculation and one-rectangle covers apply. Dense matrix-vector multiplication and the pair recurrence already give polynomial cost. Here are details for the stronger upper bound.

**Membership.** Obtain both rails for each symbol bit by ORs of the corresponding raw labels as before. Check that the second block equals $T$ times the first. This product occurs among the coefficients of a binary polynomial product. Use coefficient $`a_{r-d+1}`$ at index $r$ in the first polynomial for $`0\le r\le2d-2`$, and the $d$ bits of $x$ in the second starting at zero. Coefficient $`i+d-1`$ of the product is output bit $i$, using zero-based indices.

For completeness the following additive evaluation and interpolation bound suffices. Take a binary extension field with $`2^e`$ elements, the smallest such power at least $`3d`$. The product has degree less than this field size. Use a flag of binary subspaces $`U_j`$ of dimension $j$ up to the full field. Their monic vanishing polynomials $`P_j(X)`$ are additive with at most $`j+1`$ terms. Indeed $`P_0(X)=X`$ and for $`v\in U_{j+1}\setminus U_j`$,

```math
 P_{j+1}(X)=P_j(X)\big(P_j(X)+P_j(v)\big)
 =P_j(X)^2+P_j(v)P_j(X).
```

The exponents remain powers of two. At a coset of size $`2^{j+1}`$, split into two cosets of $`U_j`$. Their vanishing polynomials are $`P_j(X)+c_0`$ and $`P_j(X)+c_1`$ for distinct constants. For evaluation, compute the two remainders by sparse long division and recurse. For interpolation, given remainders $`R_0,R_1`$ each of degree below $`2^j`$, combine them as

```math
 R_0+(P_j+c_0)(R_1-R_0)/(c_1-c_0).
```

In characteristic two $`c_0-c_1=c_1-c_0`$, so this has the required remainders and degree below $`2^{j+1}`$. At singleton leaves use point values. Each node costs $`O((j+2)2^j)`$ field operations in either direction. Evaluate both inputs, multiply pointwise and interpolate in $`O(2^e e^2)`$ operations. Field arithmetic on $e$ bits takes $`O(e^2)`$ Boolean gates per operation by school multiplication and reduction by a fixed polynomial. Every divisor in interpolation is a fixed nonzero constant. This gives $`O(d\log^4 d)`$ gates. The Boolean circuit can be run on both rails using only positive gates with constant overhead, since accuracy is needed just on pure words.

**Color choice.** At each position test whether an even pair is available, an odd pair is available, or either is available. Enumerating pairs costs $`O(nq^2)`$, linear in $N$ for fixed $q$. Sort the three binary lists separately by positive comparators to obtain all three collections of thresholds. Denote the counts by $E,O,U$ respectively. A feasible odd choice exists exactly when

```math
 U\ge t,\qquad
 \exists j\in\{1,3,5,\ldots\},\ j\le t,\quad O\ge j,\quad E\ge t-j.
```

Necessity follows by counting. For sufficiency, choose the $j$ odd positions from odd-only positions first. If these run out, at least $`U-j\ge t-j`$ positions available for even choices remain. If they suffice, all $E$ even positions remain. This prices even the case where both colors are available at some positions. Sorting costs $`O(n\log^2 n)`$ binary gates by [Batcher's sorting networks](https://doi.org/10.1145/1468075.1468121), using AND and OR for each comparator. Equivalently, recursively sort the two halves in opposite orders, then merge by comparing opposite halves and recursing. For a cyclic interval of ones the two halves after comparison are cyclic intervals, with the lower half empty or the upper half full. This follows by projecting the interval and its complement modulo the half length. Thus the merge uses logarithmic levels. Pad by zeros to a power of two.

## A finite lower estimate

Use $g,r,h$ as in [the support count](overlap.md), now with $`M=3^{16t+1}g`$. In selecting the proof occurrence descend past weights greater than $`6t`$ as before. A child has between $`3t`$ and $`6t`$ positions. In a pure splice the outside determines the codeword by property 1. The count of row extensions uses property 2. The remainder of the proof of (1) in the support count is finite and needs no growth of $q$. In particular for $`m=2t-1`$ it uses the exact pair and parity bounds before their asymptotic simplifications.

Suppose $`g\le2^t`$. Then $`M\le2^{33t+2}`$, and

```math
 \frac{q^{2t}}{2^{2m+1}M^2}\ge 2^{442t-3},\qquad
 q^t(1+\sqrt q)^t\le2^{385t}.
```

Consequently $`2r q^t+2^{t+1}h\ge2^{442t-4}`$. With support-only acceptance, $h=0$ and $`r\ge2^{186t-5}`$. Even with arbitrary acceptance, if $`r\le2^t`$ then $`h\ge2^{441t-6}`$. Since $`t=(N-2)/(16q)`$ and $q$ is fixed, these are exponential bounds in the raw input length. All quantities refer to one and the same source and representation in each comparison.
