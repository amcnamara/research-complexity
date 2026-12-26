# Logarithmically many active layers for a codeword test

[Kevin Fathi, v1, ``51, 56 and 58, Theorem 136](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=116) uses two active weights and one copy of an arbitrary Boolean test on a permitted Reed–Solomon word. Here the same size comparison holds for any fixed multiple of logarithmically many active layers. This is an extension for that predicate, with no assertion of a wider embedding in the verifier of Lemma 118.

## Statement

Use Fathi's parameters $`n=64d`$ a power of two, $`d\ge 2`$, $`L=6\log_2 n`$, $`q=2^L`$ and $`k=n-d`$. Let $C$ consist of evaluations at $n$ distinct field elements of polynomials of degree below $k$ over $`\mathbb F_q`$. A permission input has $N=nq$ bits, one per position and letter. It permits a word if all $n$ corresponding bits are set. Use the same $dL$-bit map $Z$ on scaled words as in Fathi's (62), recalled below.

For fixed $`c\gt0`$ and $`0\le t\le\min(d,c\log_2 n)`$, define $`T_{f,t}`$ to be zero below weight $n$, one above weight $n+t$, and otherwise to test existence of a permitted codeword on which $f$ of the mapped value is one. This is total and monotone for arbitrary Boolean $f$. For some polynomial $`P_c`$ independent of $f$, ordinary size $S$ and monotone size $M$ satisfy

```math
S(f)-P_c(n)\le S(T_{f,t})\le M(T_{f,t})\le 2S(f)+P_c(n).
```

Use binary AND and OR with arbitrary sharing, charging unary NOTs in ordinary size. Inputs, constants and output wires can be absorbed into the additive polynomial. The conversion is polynomial-time given the parameters, conventional field representation and test circuit. For uniform versions take computable parameters and field data constructible in polynomial time as in `51. The upper bound works with **any** polynomial-size ordinary map in place of $Z$, adding twice its size. Only the lower comparison needs a section.

## Finding a set of unambiguous positions

First insist by a monotone guard that every position has at least one permission. In the active interval, at most $t$ positions then have more than one. We need a fixed family of $k$-subsets such that some member avoids all these positions, for every allowed input. The circuit never tests which positions are ambiguous.

Label positions by binary vectors of dimension $`m=\log_2 n`$. Set $`g=\max(1,\lceil2c\rceil)`$ and $`r=\lceil\log_2(64g)\rceil`$. For $`m\ge2r`$, any set of at most $t$ positions splits into at most $g$ groups of size at most $`m-r+1`$, since $`g(m-r+1)\ge cm`$. Each group lies in an affine subspace of codimension $r$ by extending its affine span. The union has at most $`gn/2^r\le d`$ positions. Enumerate all unions of up to $g$ such subspaces, enlarge each to $d$ positions by a fixed ordering and take complements. Each subspace can be specified by $r$ independent binary equations, so there are at most $`(1+(2n)^r)^g`$ choices. This is an explicit polynomial list for fixed $c$. At the finitely many smaller lengths take all $k$-subsets.

## Intersection before evaluation

For each listed set $U$, produce for every position $i$ a list of possible letters. At each position in $U$ use its permissions. At each other position, the interpolation formula is a fixed field-linear combination of the letters on $U$, since any $k$ evaluations determine a unique polynomial. Compute the set of possible values of this combination by processing the $k$ positions successively. Start from the singleton zero. To add a term with coefficient $a$, the wire for new value $z$ is

```math
\bigvee_{\lambda\in\mathbb F_q}
\left( [\lambda\text{ permitted here}]\land[\text{previous value }z-a\lambda\text{ possible}]\right).
```

Each symbol in brackets denotes an input or previously computed wire. All index arithmetic is fixed when wiring the circuit. One set costs $O(nkq^2)$ binary gates. These lists need not certify a common polynomial across coordinates.

For each position intersect its lists over all $U$ with the original permission set. Every permitted codeword survives all intersections. Some $U$ has singleton permissions throughout, so **every** intersection has size at most one. Reject if any is empty. Now the surviving singletons form one exact permitted tuple even if the original input was malformed. In fact this tuple is the codeword interpolated on any entirely unambiguous listed set. Such a set has singleton predictions for the **same** polynomial at every position. A final membership check is harmless but redundant.

For each binary bit of each letter OR the corresponding singleton indicators for value zero and for value one separately. These two wires supply exact signed literals whenever the guards pass on the active interval. Thus the code check, the scaling and $Z$, and one copy of the test $f$ can use the standard two-sign simulation of each ordinary gate. Conjoin acceptance with the guards and disjoin the threshold at $n+t+1$. The guard requiring all positions already rejects below weight $n$. Besides the two-sign circuits, $`O(N^2+(1+(2n)^r)^g nkq^2)`$ gates suffice for large lengths. This argument does not substitute a different copy of $f$ for every information set.

## Lower comparison

For completeness, the following is the section argument of [Fathi, Lemma 130, p. 113](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=113) specialized to the part used here. Write $`\alpha_i`$ for the distinct evaluation points. Scale a word by $`x_i=w_i c_i`$ with $`w_i=\prod_{u\ne i}(\alpha_i+\alpha_u)^{-1}`$. The scaled code is the kernel of the matrix with columns $`(1,\alpha_i,\ldots,\alpha_i^{d-1})`$. Indeed the leading coefficient in degree $n-1$ of the interpolation polynomial for the original polynomial times any monomial of degree below $d$ vanishes. The matrix has rank $d$ by Vandermonde. Split positions into equal halves $I,J$. For $`0\le j\lt d`$ the map is

```math
Z_j=\sum_{i\in I,\ u\in J}\frac{\alpha_i^j x_i x_u}{\alpha_i+\alpha_u}.
```

Fix a vector in the kernel supported on $2d$ positions $R$ of $I$, nonzero at each. The same interpolation argument on $R$ with the constant polynomial and weights taken only over $R$ gives one. Restrict the second half to its kernel. If a linear combination of the $Z_j$ vanished there, for a polynomial $P$ of degree below $d$ with those coefficients the rational function

```math
\sum_{i\in R}\frac{x_i P(\alpha_i)}{T+\alpha_i}
```

would agree at every second-half evaluation point with a polynomial of degree below $d$, by membership of the coefficient vector in the row space. Clearing denominators gives equality of polynomials of degree below $3d$ at $32d$ points. Evaluating this identity at each first-half pole forces $P$ to vanish at $2d$ points. Thus the map from the second-half kernel is onto. A linear right inverse with the fixed first half gives a polynomial-time affine section. Undo scaling and form the permission indicators for exactly that word. This input has weight $n$ and recovers $f$ from every $`T_{f,t}`$, giving the lower comparison.

## Limits

Each listed $k$-subset avoids only $`\binom d t`$ possible $t$-sets of ambiguous positions. Every such pattern occurs by adding one extra letter per chosen position to a codeword input. A family guaranteeing an entirely unambiguous information set therefore needs at least

```math
\binom n t\big/\binom d t\ \ge\ 64^t
```

members. This gives the logarithmic limit of **that guarantee** at polynomial list size. A different decoder might use several partially informative sets.

Here the active weights start at $n$ among $`N=n^7`$ inputs. To put the same test in the center, append $N-2n$ ignored bits and tie them high for the lower comparison. Weight $n$ then reaches half the new length. The upper circuit ignores them and works on every input. This proves a subclass result. Arbitrary middle-layer words have neither a permission format nor redundant interpolation coordinates. The [signed-call barrier](barrier.md) is consistent with this construction because it calls the **inner test**, exposed by the description, on a recovered word.
