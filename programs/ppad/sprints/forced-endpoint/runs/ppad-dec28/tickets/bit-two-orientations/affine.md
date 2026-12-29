# Sparse polynomial certificates for one wrong answer

**UNIFORM · candidate for the [uniform obligation](../../../../../../OBLIGATIONS.md).** Consider a way of calibrating the [two remaining orientations](https://github.com/amcnamara/research-complexity/blob/717bff1404b2d3980f33efe1937b91c0ca1f3e57/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-pair-advice/calibration.md#what-constants-and-complements-determine). Print a predicate on one or more answers, possibly using the verifier and test implementations inside it. Rule out a proposed bit by expanding Boolean gate conditions in the actual witness variables. Look for sparse polynomials separating **every candidate with the proposed bit** from the valid witnesses. This note gives a size obstruction to that particular certificate. It permits unlimited preprocessing of the code and arbitrary choice of predicate. The obstruction holds even under an invertible affine change mixing the bits of all witnesses.

## Certificate and result

Let $W$ be a subset of the $n$-bit words. Use $t$ independent witness slots, with $`t\ge1`$. A predicate $C$ is an arbitrary Boolean function on their joint input. Repeated uses of the same witness within a predicate just read the same slot. A proposed bit $b$ fails precisely when the set $`D=\{x:C(x)=b\}`$ misses $`W^t`$.

A certificate is any finite list of multilinear polynomials in $`tn`$ Boolean variables, evaluated in one common affine coordinate system $`y=Ax+a`$ over the two-element field, with $A$ invertible. After computing those bits, take polynomial coefficients over any field. Each polynomial must vanish on all of $`W^t`$, and at every point of $D$ at least one polynomial must be nonzero. Count distinct square-free monomials in the union of their supports. Different certificates can choose their own coordinate systems. All circuit analysis, preprocessing, cancellations, reuse, and even verification of those semantic conditions are free. The size charge is on the certificate in witness coordinates. Auxiliary gate names must be pulled back to those coordinates. One may use any polynomials meeting the conditions, regardless of how they were obtained.

This rule is sound and complete with no size bound. A hit in $`D\cap W^t`$ is impossible for such a certificate. Conversely if they are disjoint, the indicator of $D$ has a multilinear representation by expanding its point indicators. Only an **unattained** bit can be refuted. In particular the rule respects every freedom on mixed queries.

**Proposition.** For $`n\ge256`$ there is an explicit polynomial-size exceptional set $`Z_n`$ containing zero. Write $`W_n=\{0,1\}^n\setminus Z_n`$. There is a deterministic polynomial-time bit procedure $B$ on arbitrary explicit predicate circuits and tuples with

```math
n\ge 64\lceil\log_2(8t)\rceil .
```

Every certificate for $`b=B(n,t,C)`$ has size at least

```math
\frac{2^{n/4}}{t\,|Z_n|}.\qquad (1)
```

The bound matters when the bit fails. Taking a predicate checking membership of the first slot in $`Z_n`$ gives a failure. The verification predicate itself is allowed. A small Boolean circuit computes that predicate. Thus (1) places a cost on the proposed expansion even where unrestricted inspection is easy.

The proof has three parts. The first concerns multilinear coefficients. The second supplies finite sets of ordinary bit strings. The third shows why a change of coordinates across a large joint input cannot remove the cost.

## 1. Support at a corner

For a function $f$ on a $k$-cube over a field, let $u(f)$ count nonzero values and $s(f)$ count nonzero multilinear coefficients in its ordinary variable basis. The representation is unique by recursively writing $`f(x,z)=f_0(x)+z(f_1(x)-f_0(x))`$. If $`f(0)\ne0`$, then

```math
u(f)s(f)\ge 2^k.\qquad (2)
```

At dimension zero the product is one. In the inductive step $`u(f)=u(f_0)+u(f_1)`$ and $`s(f)=s(f_0)+s(f_1-f_0)`$. If $`f_1(0)\ne0`$, apply induction to both halves, using $`s(f_i)\le s(f)`$. Otherwise apply it to $`f_0`$ and $`f_1-f_0`$, which both have nonzero corner value and at most $u(f)$ nonzero points. The two contributions in either case add to at least $`2^k`$. A monomial supported only at the all-ones point shows why the corner hypothesis is essential.

Fixing some input bits to one does not increase $s$. Hence for a point where $f$ is nonzero we may freeze **its one bits** and apply (2) on its zero bits. A bound on the density of nonzero points in that subcube is enough.

## 2. Explicit samples and the proposed bit

For $r$ bits and a positive error $`\epsilon`$, take a field of size $q$, a power of two at least $`\max(2,r/\epsilon)`$ and less than twice that number. Enumerate independent field elements $u,v$ uniformly and output the bits

```math
\big(\lambda(vu^i):0\le i\lt r\big)
```

for a fixed nonzero binary linear functional $`\lambda`$. Keep multiplicities. A nonempty parity has absolute sign mean at most $`\epsilon`$. Its polynomial in $u$ is nonzero of degree at most $`r-1`$. Off its roots, multiplication by the polynomial permutes $v$, making the parity balanced. This is [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3](https://johanhastad.se/almostindep.pdf#page=10), up to the choice of binary coordinates for the dual variable. Indeed the pairing obtained by applying $`\lambda`$ after multiplication is nondegenerate. The whole list takes polynomial time in $r$ and $`1/\epsilon`$ including [field setup](https://www.csc.kth.se/~johanh/almostindepadd.pdf#page=1). For example find an irreducible polynomial of degree $`\log_2 q`$ by ordering the monic candidates and testing all possible monic factors up to half that degree.

Use this distribution $X$ with $`r=n`$ and $`\epsilon=1/128`$. Take $`Z_n`$ to be its support, adjoining the first missing word if necessary to make the size odd. Zero already occurs with $`v=0`$. In particular $`|Z_n|\le (256n)^2+1`$, and $`W_n`$ has odd cardinality. The extra word need not be sampled.

For the other $`t-1`$ slots together, use an independent list $Y$ of $`n(t-1)`$ bits with error at most $`2^{-d}`$, where

```math
d=8\lceil\log_2(8t)\rceil\le n/8 .
```

For $t=1$ use the empty string. The reciprocal error is polynomial in $t$. The procedure $B$ takes the majority value of $`C(X,Y)`$ on the Cartesian product of the two lists, with a fixed tie rule. In particular $`\Pr[(X,Y)\in D]\ge1/2`$. Only the first slot must be exceptional on every sample. This feature lets the exceptional set stay small independently of the number of slots.

## 3. A subcube after arbitrary affine mixing

Fix the affine layout of the certificate. Write $`M=A^{-1}`$. For each original slot $i$ of $n$ bits let $`M_i`$ be the corresponding $n$ rows and $`A_i`$ the corresponding $n$ columns. Since $`M_i A_i=I_n`$, Cauchy–Binet over the two-element field supplies a set $`J_i`$ of $n$ transformed coordinates for which **both** $`M_i[:,J_i]`$ and $`A_i[J_i,:]`$ are invertible. The sets for different slots need not be disjoint. The first minor will control projection ranks. The second controls the distribution on those bits.

We claim that some sample in $D$ has at least $`n/4`$ zero bits within every $`J_i`$ in the transformed coordinates. For the first block, condition on $Y$. Every nonempty parity on $`J_1`$ still has absolute sign mean at most $`1/128`$, since the rows acting on $X$ are independent. For the sum $S$ of the $n$ individual signs, this gives

```math
\mathbb E[S^2]\le n+n(n-1)/128,\qquad\space
\Pr[|S|\ge n/2]\le 4/n+4/128 .
```

Fewer than $`n/4`$ zeros would imply this event. For any other $`J_i`$, condition on $X$. Every nonempty parity on it has absolute sign mean at most $`2^{-d}`$, since a nonempty combination already acts nontrivially on slot $i$ of the remaining variables. The probability that $d$ specified bits are all one is at most $`2^{-d}+2^{-d}`$, by expanding their joint indicator as a signed average of parity characters. If fewer than $`n/4`$ of the bits of $`J_i`$ are zero, a uniformly sampled $d$-subset is all ones with probability at least $`(5/8)^d`$, by sequential sampling without replacement and $`d\le n/8`$. Averaging, the probability of that few zeros is at most

```math
2(4/5)^d\le 2/(8t)^2 ,
```

since $`(4/5)^8\lt1/4`$. The union of all bad events therefore has probability at most $`4/n+4/128+2(t-1)/(8t)^2\lt1/2`$. This proves the claim, without any independence across the different $`J_i`$.

Fix this one sample and one polynomial of the certificate nonzero there. In the transformed layout freeze its one bits to one. On the remaining subcube the projection to original slot $i$ has rank at least $`n/4`$ because the free columns from $`J_i`$ are independent in $`M_i`$. A uniform point of the subcube thus projects uniformly to at least $`2^{n/4}`$ possible names in that slot. The fraction of points with at least one exceptional name is at most $`t|Z_n|2^{-n/4}`$. Everywhere else the polynomial vanishes by the certificate condition. It is nonzero at the corner with all free coordinates zero. Equation (2) gives (1) for that polynomial alone.

This argument counts one actual polynomial even if arbitrarily many certificate entries reuse its support. It depends on the common affine layout within a certificate. Independent layouts for every monomial would already allow arbitrary conjunctions of literals at unit price.
