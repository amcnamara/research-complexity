# Connectivity alone can make both anchored tests easy

Take a simple bounded-degree graph $F$ and replace every edge by a three-edge path with two new private vertices. Let $G$ be the resulting block, $n$ its order and $M$ the number of paths. Use the binary experiment, odd charge and anchor parameter $p$ of [the two identities](sparse.md). The base belongs to the joint domain. Even an arbitrary product of restrictions or parameterizations is allowed.

Write $`c(s)`$ for the number of connected components of the graph of slope-one edges on **all** vertices, including isolated vertices. Suppose $`c(s)\le q+1`$ for every table used, with integer $`0\le q\le n-1`$. In OR this includes the Bob base. Both orientations admit a deterministic tree of depth

```math
 p+O_D\left(\log_2(2n)+q\log_2(2n/q)\right),                  \qquad (3)
```

with the second term inside the parentheses zero at $q=0$. Thus for connected masks and any fixed idle defect the depth is logarithmic. Even $`q=o(n)`$ and $`p=o(n)`$ prohibit a linear-depth replacement. The bounds concern true output depth, so changing the matrix or probability measure used to test the same product cannot restore a linear lower bound.

## Which blocks this permits

For example choose $F$ from any simple cubic expanding sequence with a common positive expansion constant $h$ and no bridges. Such a sequence follows also from the [regular graph existence argument](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/hosts.md#one-family-with-three-simultaneous-properties) at degree three. A bridge would cut off at most $1/h$ vertices and their cubic degree sum would force a cycle there, contradicting growing girth. One may instead use degree four. Subdivision preserves simplicity, absence of bridges and the maximum degree bound. In particular the usual removal of bridge branches need not shrink this example at all.

To check expansion, consider a cut with $k$ crossing edges in $G$. On the side with fewer original vertices let their count be $a$. Distinct separated old edges cost at least one crossing each, so $`ha\le k`$. At most $Da$ paths meet those original vertices, adding at most $2Da$ internal vertices on that side. Every other path contributing an internal vertex there crosses at least twice. That side has order at most $`(1+2D)a+k`$. This proves a fixed positive expansion bound. With cubic $F$ the new order is four times its old order. An infinite sequence suffices to test a proposed uniform replacement over all expanding blocks. This changes neither the comparison host nor any of its port counts.

## Local mask property

A path with two or more zero slopes has an isolated nonempty interval of internal vertices in the support graph, between consecutive missing edges. These components are private to the respective paths, and at least one other component contains an original vertex. Thus at most $q$ paths violate the rule that **at least two of the three slopes are one**.

After the $p$ bits Bob sends the subset of exceptional paths of the active table and its three slopes on each. The base table in OR is public. Enumerating subsets of size at most $q$ costs at most

```math
 \left\lceil\log_2\sum_{j=0}^{\min(q,M)} {M\choose j}\right\rceil
 =O\big(1+q\log_2(2n/q)\big).
```

For $`1\le q\le M`$, weight the binomial sum by powers of $q/M$ to bound it by $`(\mathrm e M/q)^q`$. For larger $q$ a bit per path suffices. The cost of the three-bit patterns also fits (3). On an ordinary path any two permitted patterns have some common one. On an exceptional path with the disclosed pattern there is only one possibility.

## OR, Bob joint

In (1) both parties know the exceptional paths of the public base. Alice sends her bits on the at most $2q$ paths exceptional in either table. Bob absorbs the complete edge terms there into his odd vector. On every remaining path the two masks agree somewhere. Hence the graph of the still unknown products joins **no two original vertices**. Each component has at most $1+2D$ vertices, or just internal vertices of one path. Bob selects an odd component, requests the at most $O(D)$ edge bits there by name, and announces an actual defect. This proves (3) even if the two tables delete entirely different edges.

## AND, Alice joint

Alice knows $`u=x+a`$ and the vector $`d^0`$ of (2). In this orientation even if the idle vector is dense, only the cost of describing it matters. On a path try every allowed three-bit slope pattern and form the product word $`(u_1s_1,u_2s_2,u_3s_3)`$. A word passes the two internal vertices exactly when its adjacent XORs are the two internal bits of $`d^0`$.

Two passing words must be equal or complementary, since their difference is constant along the path. They agree in at least one position by the local mask property, so they are equal. On a disclosed path uniqueness holds directly. This reasoning works for **arbitrary internal bits**, including a sole idle defect at an interior site. [Anchor.lean](Anchor.lean) checks the two identities, agreement and uniqueness for the three-bit case.

If some path has no passing word, Alice names it. Exchanging its bits finds an internal defect. Otherwise Alice uses the unique passing product word on each path. The resulting vector of defects is odd and vanishes at all internal vertices. She names a defective original vertex and the parties reveal all factors on the incident paths. If any internal vertex there is actually defective it is a valid answer. Otherwise every guessed word used at the vertex is exact and the announced original vertex is defective. This costs $`O_D(\log_2(2n))`$ bits including any final answer. No selection is assumed possible using only one predetermined permissible defect.

## What a different family of masks must change

The connectedness hypothesis is stronger than needed. Fix publicly, on each path, **any** family of patterns containing no complementary pair. It may even be chosen for this base. If each active mask is outside these families on at most $q$ paths, and so is the Bob base in OR, the same proof gives (3). Every two family members agree somewhere. Any agreements, including at zeros, suffice.

There is also a purely counting obstruction to retaining exact injectivity in the middle-shore proof. On a graph with $n$ vertices the linear map taking a shore to its cut masked by $s$ has kernel consisting of unions of the $`c(s)`$ components. There are only $`2^{n-c(s)}`$ possible images. At $`k=\lfloor(n-1)/2\rfloor`$ there are $`{n-1\choose k}\ge 2^{n-1}/n`$ shores of size $k$ avoiding a given answer. If each frequency arises from at most $L$ such shores, then

```math
 c(s)\le 1+\log_2 n+\log_2 L.                               \qquad (4)
```

Consequently even allowing **subexponential** worst multiplicity in place of injectivity gives sublinear depth on these anchored products for $p=o(n)$ if the bound holds for all the masks used, including the Bob base in OR. A test with many collisions on some masks and another way to absorb them is outside this conclusion. Counting in (4) uses the physical shores of $G$. Passing first to a suppressed graph and then choosing masks on its edges can produce many disconnected components on $G$. The result does not test such a construction.
