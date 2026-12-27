# If a selector may choose guesses after seeing the catalogue

In this variant a selector may look at the whole catalogue $Y$ and choose a separate string of at most $b$ binary guesses for each word. The cost of **finding** those guesses is unrestricted. The machine sees just its own guesses, drawn at actual steps, and the same parameters as in the [private experiment](paths.md). Keep all steps, correct replay and both reference rules. Require closure only on these selected histories. All branches still accept. The result differs from both independent sampling and choosing a universal path for each word.

In the [sparse regime](necessity.md), for any fixed power saving on time, the necessary number of bits is

```math
\Omega(\min\{h,\log N\}).
```

A fixed table achieves $`O(\min\{h,\log N\})`$ in $`O(N(1+h)(1+\log N)^3)`$ steps. In particular the order matches for $`1\le h\le N^{1-\epsilon}`$ with fixed $`0\lt\epsilon\lt1`$ and a sufficiently small fixed power saving. For $`h=0`$ no guesses are needed.

## Lower bound

Write $`R=2^b`$. If $`R\le G`$, apply the [simultaneous record argument](necessity.md) to all $R$ strings. In the resulting catalogue **any** repeat allows an absent hybrid. Thus $`R\ge M`$ in this case and always $`R\ge\min\{M,G+1\}`$. This proves the claim since $`G=\Omega(N^{\delta/2}/\sqrt{1+\log N})`$ for $`T\le N^{2-\delta}`$. Shorter streams are padded only for the analysis. The control bound is fixed.

## Upper bound by selecting distinct records

Giving $h$ guesses per word works immediately by assigning distinct raw labels as in the [scan proof](paths.md). To use only $`O(\log N)`$ even for large $h$, allow each word a short list of possible records indexed by a field element. The **list size** is polynomial in $N$, although the records themselves have $`O((1+h)(1+\log N))`$ bits. Only the index is guessed.

Use [Guruswami, Umans and Vadhan, JACM 2009, §3.1, equation (1) and Theorem 3.3](https://salil.seas.harvard.edu/sites/g/files/omnuum4266/files/salil/files/acm2009.pdf#page=10). In their notation take power parameter two, dimension $h$ for the list of evaluations and message polynomial length $n$ below. Their expansion factor $`q-(n-1)h`$ up to sets of size $`2^h`$ suffices as soon as it is at least one. I include the special case argument to make clear what is assumed of the selector and which computations must be implemented on tape.

Let $`p=\lceil\log_2(N+1)\rceil`$. Take the least $`n=3^t\ge N`$ and the least $`d=2\cdot3^j\ge 2p+2`$. Use the [explicit field](paths.md) $K$ of size $`q=2^d`$ with generator $a$ given by the class of $Z$ in its polynomial presentation. Here “generator” refers to generating the field over the binary field. We have $`q\gt h(n-1)`$ since $`n\lt3N`$ and $`h\le N`$. The polynomial

```math
E(U)=U^n-a
```

is irreducible over $K$. A root $v$ has order $`3^{j+1+t}`$ because $`v^n=a`$ has order $`3^{j+1}`$. By the order computation in the field construction, the order of two modulo $`3^{j+1+t}`$ is $`dn`$. The orbit under raising to $q$ hence has size $n$. All those elements must be roots of the minimal polynomial over $K$. Write $`L=K[U]/(E)`$ and use $v$ for the class of $U$.

Identify the input with $`f(U)=\sum_{j'=0}^{N-1}x_{j'}U^{j'}`$. Its value $`f(v)`$ distinguishes all words since the degree is below $n$. The $d$ guessed bits specify $`y\in K`$. Define

```math
f_i(U)= f(U)^{2^i}\bmod E(U),\qquad
C(y,x)=(y,f_0(y),\ldots,f_{h-1}(y)).
```

Here each remainder has degree below $n$ and is evaluated **after** reduction. Keep the whole original input and the guessed bits. If the chosen records are distinct on the supply, the [two scan implications](paths.md) force every legal assembly to be a supplied history.

**Why distinct selection is possible.** Consider any $k$ of the catalogue words, $`1\le k\le M\le2^h`$. If their union of records has fewer than $k$ elements, evaluate the following $`q^k`$ tests on that union, one per $`c\in K^k`$. For $`0\le l\lt k`$ let $`I_l`$ be the set of positions of ones in its binary expansion, starting at zero. Ignore the first record coordinate $y$. Use the test

```math
Q_c(z_0,\ldots,z_{h-1})=\sum_{l=0}^{k-1}c_l\prod_{i\in I_l}z_i .
```

Two different vectors $c$ and $`c'`$ give the same answers throughout the union by counting. For every word in the set the polynomial $`(Q_c-Q_{c'})(f_0(U),\ldots,f_{h-1}(U))`$ has degree at most $`h(n-1)\lt q`$ and vanishes at every field element of $K$. So it vanishes identically. Evaluate at $v$. The chosen monomials become successive powers of $`f(v)`$. Hence

```math
\sum_{l=0}^{k-1}(c_l-c'_l)W^l
```

is a nonzero polynomial over $L$ of degree below $k$ with $k$ distinct roots. This contradiction gives Hall's condition on every subcollection. Choose distinct representatives, then give the selector's chosen $y$ for each word. Only this existence argument uses the other catalogue words. Use the raw branch when $`h\le d`$.

## Evaluating just the chosen record on one tape

The expansion theorem concerns a graph. Here it matters how a single transition table computes an edge. In characteristic two, raising a sum to $`2^i`$ acts on each summand. A monomial stays a monomial after reduction by $E$. On reading bit $`x_r`$ start with $`(\lambda,e)=(x_r,r)`$. In successive segments for $`i=0,\ldots,h-1`$ add $`\lambda y^e`$ to the segment's accumulator, with $`y^0=1`$ even for zero. Pass the next pair to the next segment by the rule

```math
(\lambda,e)\longmapsto
\begin{cases}
(\lambda^2,2e)&2e\lt n,\\[0pt]
(a\lambda^2,2e-n)&2e\ge n.
\end{cases}
```

The pair represents the polynomial $`\lambda U^e`$ with $`0\le e\lt n`$. At $v$ the new value is the square of the old one. The representative is unique under this degree constraint. Summing such representatives over the input therefore gives exactly $`f_i`$ in segment $i$. No polynomial of length $n$ needs to move along the work tape for each new power.

Set up the header, delimiters and tracks as in [the binary implementation](paths.md). Draw and store all $d$ digits at the left before advancing the input. Lay out $h$ contiguous segments, each with a copy of $y$ and $n$, its accumulator, fields for the carried pair and a constant number of temporary registers of width $`O(d)`$. Count the current input index at the left of this movable interval. Mark segment ends, first and last. The layout including one copy per segment takes at most $`O((hd)^2)`$ steps by repeated whole passes. All lengths are obtained by counters, shifts and tripling as in the private construction.

At each real input position the left end of the interval is aligned with its destination on the **stationary** copy track. Copy the bit, initialize the pair and advance the real input once. With the input then paused, visit the segments in order. Exponentiation at one segment uses $`O(d)`$ rounds of squaring and conditional multiplication over $K$, one per padded exponent digit. Each multiplication takes $`O(d^2)`$ steps as before. Updating the pair and transferring its digits to the adjacent segment use at most another $`O(d^2)`$ steps by local sweeps. This time includes zero terms and both cases of the reduction. Return left, increment the index and shift the moving tracks by one using a buffered symbol. Only fixed-width passes are used. Neither timings nor positions depend on bit values.

Return the interval to the left after the last update, then perform the measured scans on the marker, with each digit of the full record as a tag. The total time, including fetching these digits and returning between scans, is

```math
O\big((hd)^2+Nhd^3+(h+1)d(N+hd)\big)
=O\big(N(1+h)(1+\log N)^3\big).
```

Here $`h\le N`$ and the raw alternative handles small $h$. The [physical scan argument](paths.md) applies without change. The selector may coordinate the guesses per catalogue. Random independent guesses give no such coordination.
