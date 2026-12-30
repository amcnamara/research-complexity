# From a bound on compatible prices to strict reversals

**Finite lemma.** Use a list of $`N`$ ternary records of length $`G\ge1`$, repetitions allowed. A binary string covers a record if it agrees with every strict entry. A tie permits either bit. Suppose each string covers at most $`L`$ records, counting occurrences. Write $`H=\max(0,\log_2(N/L))`$. For two independent uniform list entries $`X,Y`$ let $`S(X,Y)`$ count the positions strict and opposite on the pair. Then

```math
H\le G,\qquad
\mathbb E S(X,Y)\ge \frac{H^2}{2G},\qquad
\max S\ge G-2(G-H)-\sqrt{2G(G-H)\ln 2}.                  \qquad (1)
```

Thus $`H\ge cG`$ gives at least $`c^2G/4`$ strict reversals on a fraction at least $`c^2/4`$ of ordered pairs, by $`S\le G`$. Also $`H=G-o(G)`$ gives one pair reversing all but $`o(G)`$ positions. Nothing here assumes every pair is incompatible. The two conclusions can use different pairs.

## Mean

Let $`p_i,q_i`$ be the fractions strictly positive and negative at position $`i`$, and $`s_i=p_i+q_i`$. Sample a single binary string independently by position, choosing positive with probability $`p_i/s_i`$ when $`s_i\gt0`$ and fairly otherwise. Its expected number of covered records is at most $`L`$. The geometric mean of the individual coverage probabilities is therefore at most $`L/N`$. Taking negative logarithms in base two gives

```math
H\le\sum_i s_i h_2(p_i/s_i)
\le 2\sum_i\sqrt{p_iq_i}
\le\sqrt{2G\,\mathbb E S(X,Y)}.                        \qquad (2)
```

Here $`h_2`$ is binary entropy with the continuous endpoint values. A position with $`s_i=0`$ contributes zero. The last step uses Cauchy–Schwarz and $`\mathbb E S=2\sum_i p_iq_i`$ by independence of the two samples. Dependence among positions in a record is unrestricted. The first sum is at most $`G`$.

For the middle inequality put $`f(t)=\sqrt{1-t^2}-h_2((1+t)/2)`$ on $`[0,1]`$. It has $`f(0)=f(1)=f'(0)=0`$ and

```math
f''(t)=\frac{1}{(1-t^2)\ln 2}-\frac{1}{(1-t^2)^{3/2}}.
```

This changes sign once from positive to negative. The function first increases and then on the concave interval lies above the chord to its final zero. Symmetry proves the inequality for every probability. This is [Jayram and Arıkan, Lemma 3(a), pp. 5767–68](https://doi.org/10.1109/TIT.2017.2717598), who cite Lin, Theorem 8.

## Near total reversal

Let $`a=G-H`$. The average of $`2^{t(X)}`$ for the number $`t`$ of ties is at most $`2^G L/N`$, by counting all incidences with strings. If $`L\ge N`$, use the trivial $`2^G`$ bound instead. Hence $`\mathbb E t\le a`$.

Choose a uniform list entry, then fill its ties fairly and independently. The binary result $`Z`$ assigns mass at most $`L/N`$ to any string, so its Shannon entropy in bits is at least $`H`$. Couple $`Z`$ to a uniform string $`U`$ as follows. At step $`i`$ take a fresh uniform number on $`[0,1]`$, threshold it at the conditional probability $`b_i`$ of a one given the prefix of $`Z`$, and use the same number at threshold $`1/2`$ for $`U`$. By the chain rule $`\sum_i \mathbb E(1-h_2(b_i))\le a`$. Since $`1-h_2(b)\ge 2(b-1/2)^2/\ln 2`$ by the second derivative at and around the minimum, the expected Hamming distance obeys

```math
\mathbb E d(Z,U)=\sum_i\mathbb E |b_i-1/2|
\le\sqrt{Ga\ln 2/2}.
```

Use the same coupling conditioned on the complementary uniform string $`\bar U`$ to obtain $`Z'`$. Sample the original entries conditionally on their respective filled strings. Each marginal is uniform on the list. By the triangle inequality their expected number of strict oppositions is at least $`G-2\sqrt{Ga\ln 2/2}-2a`$, since any differing bits lost in passing back to records must touch a tie. This proves (1).

## What the grid supplies

Use the [per-branch part of the reflection proof](../thin-cells/reflection.md) at `df3a232fc30972bd48a45a6d5b9db920dc7afd55`. Let $`X`$ now denote $`N`$ distinct integer centers in $`[-R,R]^d`$ with $`d,R\ge1`$ integral. Suppose one deterministic acyclic graph of signed real affine gates and $`G`$ binary maxima has absolute error at most one for $`f`$ at the centers and every ordered reflection. Require, whenever $`p\ne q`$ in $`X`$,

```math
f(q)+f(2p-q)-2f(p)\gt 4.                              \qquad (3)
```

At each center record the **actual** signs of the slot differences. A compatible binary string gives a common affine substitution in topological order, exact at those centers including ties. Its $`G`$ affine slacks $`b_i`$ are weakly nonnegative there. If $`b_i(q)\le 2b_i(p)`$ throughout, the same substitution holds at $`2p-q`$, since its slacks equal $`2b_i(p)-b_i(q)`$. The affine output has zero second difference. This violates (3) even allowing the three errors. A single string therefore covers at most

```math
L=\binom{G+2d+1}{2d+1}\sum_{j=0}^{\min(d,G\ell)}\binom{G\ell}{j},
\qquad \ell=\left\lceil\log_2((d+1)^2 R)\right\rceil.   \qquad (4)
```

For clarity, (4) uses the bound **before** summing over strings. In the linked argument each tiny-slack retry either lowers augmented rank or divides the maximum lattice index of a row basis by $`(d+1)R`$. The index is monotone under restriction even across rank drops, giving at most $`2d+1`$ retries along a path. Their allocation across the $`G`$ slacks gives the binomial factor. The sum counts simultaneous dyadic bins for the remaining slacks by hyperplane regions in dimension $`d`$. Within one bin vector the forbidden ratio test holds, including simultaneous zeros. No slack bit length, margin or dimension of a sign cell enters. In particular for $`d=D=n(n+1)/2`$, $`R=n^{O(1)}`$ and $`G=O(D\log D)`$ we have $`\log_2 L=O(D\log\log(4n))`$ by the binomial bounds.

## Why pairwise incompatibility would be too strong

Even both ordered tests can leave two centers in one branch. For an optional matching edge of price $`u`$ and an independent optional edge of price $`v`$, the support is $`\max(0,u)+\max(0,v)`$. Take centers $`(-1,-7)`$ and $`(-7,-1)`$. At both the empty matching wins and both gates are strictly negative, but each reflection has value five. Add a disjoint edge priced zero at all tests to get the same two winning matchings at both centers. All computations are exact. Thus (3) rules out covering the three points by the same string and does not rule out covering the two centers. On the segment between centers even the target second difference vanishes.

The proof of (2) is the biased form of the random deletion argument for biclique covers, equivalently the subadditivity bound for graph entropy. Here the graph joins records with at least one strict opposition. Its independent sets are precisely the lists with a common compatible string, by deciding each bit separately. [Alon's complete-cover formulation, Proposition 1.2](https://web.math.princeton.edu/~nalon/PDFS/gp.pdf#page=2) and [Alon et al., Corollary 1](https://arxiv.org/pdf/2212.05133v4#page=2) work with separation of every pair. The finite application instead supplies (4) for the independence number. Randomness throughout these arguments is solely a counting device.
