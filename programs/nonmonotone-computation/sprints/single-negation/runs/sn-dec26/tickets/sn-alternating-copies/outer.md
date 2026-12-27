# Which other monotone compositions allow both restrictions?

This is a separate consequence of the [interval argument](interval.md). It covers the case where neither choice of endpoint is independent of the other.

Let $G$ be any increasing Boolean function of $k$ bits. Apply $G$ to $k$ independent copies of the same nonconstant increasing $f$. Supply the [proof system (1)](statement.md) for this output with arbitrary mixed tests and joint price $c$. Suppose $G$ is nonconstant and is neither AND nor OR on a subset of its coordinates. Then

```math
S_0(f)\le \max\{c+2^d,\ (2n+1)(2c+1)\}.
\qquad (8)
```

In particular this gives a fixed polynomial at logarithmic deficit for **three-input majority**. The sharper [bound (2)](statement.md) for the assigned array does not need the factor depending on $n$ in (8).

## Three groups of inputs

A minimal true set of $G$ is an inclusion-minimal set of one positions giving value one. If there were just one such set, $G$ would be an AND on that set. If every such set were a singleton, $G$ would be an OR. Thus there are two different minimal true sets $A,B$ with $`|A|\ge2`$. Pick $`i\in A\setminus B`$. Place the same word $x$ at every position outside $A$, the same $y$ on $`A\setminus\{i\}`$ and $z$ at $i$. This wire identification preserves the proof system, including the right inputs with the same identifications. Write $g$ for the resulting output and $P$ for the corresponding bank.

Fix any false $w$ and any true $u$ for $f$. Then for all $x,y,z$,

```math
g(w,u,z)=f(z),\qquad
g(x,u,0)=f(x),\qquad
g(w,y,1)=f(y).
\qquad (9)
```

For the first identity the two possible sets are $`A\setminus\{i\}`$ and $A$. For the second, the false case gives the same proper subset, and the true case contains $B$. For the last, the false case gives the singleton $`\{i\}`$, a proper subset of $A$, and the true case gives $A$.

This uses just the four outer values at the group patterns $`010,011,110,001`$ in the order $`0,1,1,0`$. A pure OR fails since $`011`$ is the union of two required zeros, $`010`$ and $`001`$. A pure AND fails since $`010`$ is the intersection of two required ones, $`011`$ and $`110`$.

## If both tests fail on the same pair

For every true $u$ and every false $w$ define

```math
L_u(x)=U(P(x,u,0)),\qquad H_w(y)=V^*(P(w,y,1)).
\qquad (10)
```

By [(4)](interval.md#restriction-and-the-two-tests) and (9), $`H_w\le f\le L_u`$ on the full cube. Each costs at most $`2c`$. Suppose some such pair has $`L_u(w)=1`$ and $`H_w(u)=0`$. The **same pair** supplies $`R=P(w,u,0)`$, $`T=P(w,u,1)`$. These images are ordered and by (4) have $`|R|\ge a+1`$, $`|T|\le a+d`$. For every $z$, the image $`P(w,u,z)`$ is between them and the answer is $`f(z)`$. The proof of (5)–(7) applies verbatim with this new $R$, giving the first cost in (8).

## If the failures never coincide

Keep a set $W$ of remaining false inputs and a set $D$ of remaining true ones, initially all of each sign. On every pair in $`W\times D`$ we have

```math
L_u(w)=0\quad\text{or}\quad H_w(u)=1.
\qquad (11)
```

When both sets are nonempty, either some $`u\in D`$ rejects at least half of $W$ by $`L_u`$, or some $`w\in W`$ accepts at least half of $D$ by $`H_w`$. Otherwise counting pairs by columns for the first predicate and by rows for the second covers strictly fewer than $`|W||D|`$ pairs.

* In the first case keep only words of $W$ with $`L_u=1`$ and keep all of $D$. Combine $`L_u`$ by AND with the solution on the remaining sets. Every removed zero stays zero and every true word passes the test.
* In the second case keep only words of $D$ with $`H_w=0`$ and keep all of $W$. Combine $`H_w`$ by OR with the remaining solution. Every removed one stays one and no false word passes the test.

On an empty side use the constant for the other side. Each step at least halves the nonnegative integer $`|W||D|`$, initially at most $`2^{2n}`$. Thus at most $`2n+1`$ steps suffice. Choose the tests and their order nonuniformly and wire them from the last step back to the first. Each step pays at most $`2c+1`$ positive binary gates, proving (8). The construction uses no test of membership in $W$ or $D$.

The exception for AND and OR describes exactly the limit of the four required values under grouping. It gives no lower bound for those outer functions. Having two separate systems for an AND and an OR would also leave a gap here. Their two endpoint words need not lie in the same ordered bank as the surviving copy.
