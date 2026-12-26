# What a repair of the old prime example would buy

In [the earlier example](../ge-lift-acyclic/handoff.md) at `018a6d196205662a8ba51484f867a991abc176e5`, polynomially many signed unit rectangles already sum to $pJ$, with $J$ the all-ones matrix and $p$ a polynomially bounded prime. Suppose the same labels remain available, possibly with new ones added. If a polynomial partition over $`\mathbb F_p`$ now exists, then **a polynomial signed unit rectangle list for $J$ exists**. This closes off the old scalar strategy for a lower bound by total absolute rectangle weight. It does not turn that list into a directed endpoint protocol.

The statement holds for arbitrary finite two-party relations and even certain composite scalars. Products and powers of matrices in this note are entrywise. The intersection of rectangles is a rectangle, and a product inherits any one factor's valid label. Unlabelled factors used below will always be multiplied by a labelled factor before being used in an answer.

## Prime powers

Given $s$ rank-one terms over $`\mathbb F_p`$ summing to $J$, factor each into two vectors and lift the factors to residues in $`\{0,\ldots,p-1\}`$. Zero entries of a factor stay zero, so these lifts preserve support. Call their integer matrix sum $Y$ and put $E=J-Y$. Since $`p\mid E`$ entrywise,

```math
 2Y-Y^2=J-E^2\equiv J\pmod{p^2}.
```

In general $`J-E^e=Y\sum_{j=0}^{e-1}E^j`$ is correct modulo $`p^e`$. Expanding in the original $s$ terms gives at most $`(s+1)^e-1`$ labelled rank-one products. The constant term cancels. Zero terms modulo the prime power may be dropped, and shrinking supports never hurts. This works for any fixed exponent, with explicit dependence when the exponent grows. Compare [Li, Pires and Robere, Theorems 22–23](https://doi.org/10.4230/LIPIcs.ITCS.2024.74) on different target constants in modular proof degree. Here the target is one, and we charge terms on the actual communication domain.

## Dividing the unlabelled error

Pointwise divisibility alone does not let us divide the entries of a supplied rectangle list term by term. We use the small inner dimension to produce a different list. Write $E=UV$ over the integers with inner dimension $t=s+1$, entries bounded by $p$ in magnitude, using the constant term and signed lifted factors. Permute the columns of $U$ and corresponding rows of $V$ so that

```math
 U=(A\ B),\qquad V=\begin{pmatrix}V_1\\V_2\end{pmatrix},
```

where the columns of $A$ reduce to a basis of the column space of $U$ modulo $p$. Choose a matrix $C$ with entries from zero to $p-1$ expressing $B$ in this basis modulo $p$. Write $B=AC+pD$ over the integers. Since $A(V_1+CV_2)$ vanishes modulo $p$ and the reduced columns of $A$ are independent, $V_1+CV_2=pG$ for an integer matrix $G$. Consequently

```math
 T=E/p=AG+DV_2 .
```

The formula includes the empty basis and full basis cases. Both $D$ and $G$ have entries bounded in magnitude by $1+tp$. Thus $T$ has at most $t$ integral rank-one terms with both factors bounded by $1+tp$. The basis choices are public nonuniform data. This is an existence argument allowing arbitrary local computation of one party's functions. A uniform search for the basis from succinct specifications is not being charged as communication.

An integer vector with absolute values at most $H$ is the difference of the sums of at most $H$ positive threshold indicators and at most $H$ negative threshold indicators. Thus each rank-one term with such factors uses at most $`4H^2`$ signed unit rectangles inside its support. We have lists of at most

```math
 C_p=4t(1+tp)^2
```

units for each of $Y,E,T$, where only the list for $Y$ must carry labels. If $pJ$ has $S$ labelled signed units, the identity $`J=Y+(pJ)T`$ now uses at most $`(1+S)C_p`$ labelled signed units. This is the promised prime case.

## Several primes

Suppose a positive integer $b$ has a labelled list of $S$ signed unit rectangles for $bJ$. Necessarily $b\le S$. For every distinct prime divisor $p$ suppose we have a partition over $`\mathbb F_p`$ with $`s_p`$ terms. For the full power $`q=p^e`$ dividing $b$ use the construction above with $`t=s_p+1`$. Then

```math
 \frac bq J=\frac bq\,Y\sum_{j=0}^{e-1} E^j+(bJ)T^e .
```

The two lists together use at most $`(be+S)C_p^e`$ labelled units. Let $u_q$ be the inverse of $b/q$ modulo $q$ in $`[1,q-1]`$. Then $`\sum_q u_q(b/q)=1+hb`$ by coprimality of the distinct full powers, with $`0\le h\lt \omega(b)`$ for $`b\gt1`$, where $`\omega(b)`$ counts distinct prime divisors. Combine the lists using these multipliers and subtract $h$ copies of the original list. The total is at most

```math
 \omega(b)S+\sum_{q=p^e} q(be+S) C_p^e .
```

For $b=1$ use the original list. For polynomial $S$ and polynomially bounded $`\max_p s_p`$, bounded maximum exponents give polynomial signed unit count even with many distinct primes. Arbitrary exponents then still give at most $`\exp(O(\log^2 L))`$ units since $`e=O(\log L)`$.

This also identifies a distinction from [the new example](balances.md). There the list size and binary weight lengths are polynomial, while its absolute weight is exponential. In fact [the real bound (13)](rectangles.md), applied by scaling a purported list for $bJ$ by $1/b$, excludes polynomial signed unit lists for **any** nonzero integer scalar. This prevents invoking the extra small-scalar premise.
