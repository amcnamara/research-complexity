# Which predicates pass the test?

Take the binary-linear tuple, indicator vectors and $L,D$ of [the width comparison](transport.md). Use real Walsh characters $`\chi_s(x)=(-1)^{s\cdot x}`$ with binary dot product. Let $S_i$ be the row space of $P_i$ over the binary field and put

```math
 S=\bigcup_i S_i,\qquad T=S+S,\qquad
 \lambda_s=\frac1L\sum_{i:s\in S_i}\frac1{|S_i|}.
```

In particular $`0\in S`$, $`|S|\le D`$, $`|T|\le 1+\binom{|S|}{2}`$. The norm criterion on a fixed list is exactly

```math
 \gamma_2(C)\lt1
 \quad\Longleftrightarrow\quad
 2f(x)-1=\mathrm{sign}\!\left(\sum_{s\in T}c_s\chi_s(x)\right)
 \ \text{for every word, with no zero score}. \qquad (6)
```

Indeed each indicator of one label value is a linear combination of characters on $S_i$ by character orthogonality. Conversely every character in $S_i$ is a function of that label, hence a linear combination of its indicators. Products of two coordinates therefore span exactly the characters on $T$ by addition of masks. This is also the space of real quadratic scores on the normalized one-hot vectors, so (6) follows by [strict separation](gram.md). Orthogonality on the full cube gives $`k=|T|`$ in [the precision estimate](rational.md).

**Allowing a new list.** For a family of predicates, some polynomial-size list of polynomial alphabet passes the test exactly when the predicates have polynomial threshold density in the Walsh basis. One direction follows from (6). For the other, give each used mask $s$ one two-bit label consisting of parity of the whole word and $s\cdot x$. This preserves every single-bit change. If a simultaneous collision bound of $`0\lt\alpha\lt1`$ is required with $1/\alpha$ polynomial, include enough copies of the [common list at error fraction half as large](https://github.com/amcnamara/research-complexity/blob/d452e91a20db1ccc7d93b80254c51e6e1f4f829f/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-universal/tree.md#label-lists-with-small-collision-fractions) that the added labels occupy at most an $\alpha/2$ fraction. This is polynomial and keeps the sign representation. Every unequal pair collides on at most an $\alpha$ fraction and every neighbor pair on none. This statement allows arbitrary lists. It does not require the augmented list itself to arise at the root of one balanced tree.

## Dictators and other parity cuts

Let the cut be by the nonzero mask $t$, with either orientation. Extend $\lambda$ by zero away from $S$. Sum once per unordered pair in the following formula, including pairs where only one coefficient is positive.

```math
 g=\sum_{\{s,s+t\}}|\lambda_s-\lambda_{s+t}|,
 \qquad
 1-g=2\sum_{\{s,s+t\}}\min(\lambda_s,\lambda_{s+t}). \qquad (7)
```

The full collision matrix is $`\sum_s\lambda_s\chi_s\chi_s^\top`$ since an average over $S_i$ detects equality of label $i$. Its weights sum to one. On opposite cosets the two terms of a pair have opposite outer products up to the weights. This gives the upper bound by using the square roots of absolute differences on both sides and absorbing the sign on one side. Distinct representatives restrict to orthogonal characters on each coset by summing a nontrivial character on the kernel of $t$. Therefore the same sum is the nuclear norm after weighting by the uniform distributions on the two sides, giving equality by [the dual formula](gram.md#equality-and-the-size-of-the-gap).

Thus strictness is equivalent to $`t\in T`$, with gap at least $`2/(L\max_i q_i)`$ when strict. With one single-bit label per coordinate the dictator has $`g=1-1/N`$. Parity on three distinct coordinates has $g=1$, even though the encoding is injective. Uniform distributions on its two sides have identical first and second indicator moments.

## Inner product defeats every polynomial list

Set $N=2m$ and $`f(a,b)=a\cdot b\bmod 2`$. For the sign $`h=(-1)^f`$, averaging first over $b$ leaves just $a=v$ in the coefficient at $(u,v)$. Thus

```math
 \widehat h(u,v)=2^{-m}(-1)^{u\cdot v}.
```

Suppose $p$ is a nonvanishing score supported on $T$ with sign $h$, flipping (6) if needed. Since $h$ is not a signed character, for every $s$ one has $`|\widehat p(s)|\lt\mathbb E|p|`$ under uniform measure. Hence

```math
 0\lt\mathbb E|p|=\mathbb E hp
 \lt 2^{-m}|T|\,\mathbb E|p|.
```

Consequently a successful list requires $`1+\binom D2\gt2^m`$. This is the spectral threshold-density argument of [Bruck, 1990, Theorem 5.1](https://paradise.caltech.edu/cns188/bruck90.pdf#page=7), retaining the strict triangle inequality. A weaker bound follows from [Forster, 2002, Theorem 2.2](https://www.sciencedirect.com/science/article/pii/S0022000002000193). On the split into $a,b$ each character has rank one, but the Hadamard sign matrix has sign rank at least $`2^{m/2}`$ by its spectral norm. No assumptions on the sizes of the real weights enter either bound.

For $`|T|\lt2^m`$ an explicit pair of moment witnesses is available. Define

```math
 w=h-\sum_{s\in T}\widehat h(s)\chi_s .
```

The subtracted sum has absolute value at most $`|T|2^{-m}\lt1`$. Hence $w$ has the sign of $h$ everywhere. It is orthogonal to every character in $T$, including the constant. Its positive and negative parts have equal nonzero mass and after separate normalization give distributions on the no and yes words with all quadratic feature moments identical. These probabilities are rational with $O(N)$ bits since $2^m w$ is integral, bounded in magnitude by $2^{m+1}$, on $2^N$ words. This works for each list, even one chosen after seeing the predicate. No universal choice of the distributions is assumed.

It follows that **every** polynomial list eventually gives $g=1$, including all polynomial lists of the common construction at fixed or inverse polynomial error. Yet [the explicit formula and reverse conversion](transport.md#an-inexpensive-nonlinear-control) give exact width at most $4(N-1)$ at unit shift and polynomial correction width at shift $`\epsilon/(LN)`$ for every list with no mixed tuple. The unrestricted exact minimum is in fact **linear**. For $m\ge2$ the ordinary rank of $M-\eta J$ is $N+1$ at every $0\lt\eta\le1$. Expand it as $(N/2-\eta)J$ minus one half the sum of the outer products of corresponding coordinate signs. The constant coefficient is nonzero. The constant and coordinate signs are independent on each side. The no words contain zero and every unit vector. For each coordinate the yes words contain a pair differing in just that coordinate, by setting a different matched pair of bits to one and all other bits initially to zero. Thus the two evaluation matrices have full column rank. Together with the formula this gives $`N+1\le R\le4(N-1)`$.

For this predicate a nonzero kernel always mixes answers. Translation by $(u,v)\ne0$ changes the answer by the nonconstant affine bit $`a\cdot v+b\cdot u+u\cdot v`$. Thus noninjective lists have no positive-shift correction at all. Those lists already fail the common collision promise.

## A strict gap can be exponentially small

Use single-bit labels on $`N=2n+1`$ signs $a_1,b_1,\ldots,a_n,b_n,z$, each sign being a one-coordinate character. Consider the odd comparison sign

```math
 h(a,b,z)=\mathrm{sign}\left(z+\sum_{i=1}^n 2^{n-i}(a_i-b_i)\right).
```

The first unequal pair decides, with ties broken by $z$. The score is linear so (6) holds. Here $T$ consists of masks of weight at most two. Against a quadratic separator $W$ of operator norm at most one obtaining separation $2d$ as in [equation (2)](gram.md), take half the difference of the score at a sign vector and at its global negation. The result is a linear score $`p=\sum_i(c_i a_i+d_i b_i)+e z`$ with $`|p|\le1`$ and $hp\ge d$. The margin follows because negation always exchanges sides.

On complete ties, averaging over the common signs gives $e\ge d$. When the first unequal pair is $(1,-1)$ at $i$, set all later pairs to $(-1,1)$ and $z=-1$, and average over earlier common signs. With $`w_i=c_i-d_i`$ this yields

```math
 w_i\ge d+e+\sum_{j\gt i} w_j\ge 2^{n-i+1}d .
```

Take all pairs $(1,-1)$ and $z=1$ to get $`1\ge e+\sum_i w_i\ge(2^{n+1}-1)d`$. Conversely the defining score is achievable with a diagonal separator assigning each of the two possible signs its signed coefficient divided by $2^{n-1}$, of operator norm at most one. The normalized one-hot quadratic then has margin at least $`1/(N2^{n-1})`$. Thus for $n\ge1$ equation (2) gives

```math
 \frac{1}{2(N2^{n-1})^2}\le 1-g\le\frac1{2^{n+1}-1}.
```

The exponential weight phenomenon for threshold gates is classical, see [Håstad, 1994](https://epubs.siam.org/doi/10.1137/S0895480192235878). Here the conclusion concerns the norm gap for this **fixed** polynomial label list. Its maximum collision fraction is $1-1/N$. No fixed small collision fraction is claimed in this example.
