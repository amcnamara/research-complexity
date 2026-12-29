# Two incompatible values at the empty lists

Here is a necessary condition on any sublinear Boolean completion. On a single, explicit middle slice it must **fail to extend** to a Boolean function of sublinear real degree. In fact just asking for Boolean values on the two coordinate faces outside the slice already costs linear degree.

## Precise claim

Set $`n=\lfloor m/2\rfloor`$ and $`n\ge2`$. Take the [independent names at locality two](https://github.com/amcnamara/research-complexity/blob/d9e8c96b346244a2c02eeb9e41f99de25ce0ff90/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-degree/matching.md). A row specifies a set $X$ of red sinks from $n$ names and a set $Y$ of blue nonzero sources from $`n-1`$ names. The known source zero is separate. All rows

```math
|X|=|Y|+1 \qquad (1)
```

are realizable. Complementing the source variables gives weight $n$ in $`2n-1`$ bits. We can also use red sources with the **same** red sinks or blue sinks with the **same** blue sources. These last two families force answers one and zero respectively on all balanced rows.

Let $F$ have real degree at most $d$ in all labelled endpoint indicators and give those forced answers. Let $`G(X,Y)`$ be any real polynomial of degree at most $d$ agreeing with $F$ on (1). If both $`G(X,\varnothing)`$ and $`G(\varnothing,Y)`$ always take values in $`\{0,1\}`$, then

```math
4d+1\gt n-1.
```

In particular this holds for **every** Boolean extension of the answers on (1), taking $d$ to bound both degrees. The two face conditions are additional hypotheses. Real graphs never have both lists empty in these coordinates.

## What the pure rows force

Suppose $`4d+1\le n-1`$. Constants already fail, so $`d\ge1`$. Work with multilinear representatives. There exist polynomials $H,J$ of degree at most $`d-1`$ with

```math
\begin{aligned}
1-G(X,\varnothing)&=(|X|-1)H(X),\\[0pt]
G(\varnothing,Y)&=(|Y|+1)J(Y).
\end{aligned} \qquad (2)
```

For fixed nonempty $X$, average $G$ over blue source sets of size $`|X|-1`$. Average $F$ on the red family with the same $X$ over **red** sources of that size. The second average is one. In either average each term using $`h\ge1`$ sources acquires the factor

```math
\frac{\prod_{i=0}^{h-1}(|X|-1-i)}
     {\prod_{i=0}^{h-1}(n-1-i)}.
```

The terms with no sources in the red evaluation of $F$ equal those of the restriction of $F$ to (1) with source indicators set to zero. To compare with $G$, average that restriction over the blue sources as well. This last average equals the average of $G$ by (1). Subtracting the two averages of $F$ cancels their source-free parts. Adding back the difference between the average of $G$ and its source-free part retains the same factor. Thus the first identity in (2) holds with degree at most $d$ on every nonempty $X$. It holds also at the empty set since a nonzero function supported there has degree $n$. For the second identity fix $Y$ and average over $`|Y|+1`$ red sinks, then over that many blue sinks with forced answer zero. All terms involving sinks acquire a factor $`|Y|+1`$. This works for every $Y$. The comparisons use no symmetry assumption on coefficients.

## A Boolean function cannot vanish on a central layer alone

On $N$ bits write $t$ for the weight, $`L=t-k`$. For $`d\le k\le N-d`$ and $`2d\lt\max(k,N-k)`$, a Boolean polynomial $P$ of degree at most $d$ vanishing on weight $k$ vanishes everywhere.

Two facts about the cube suffice.

1. A nonzero function supported on layer $k$ has degree at least $`\max(k,N-k)`$. At a point in its support, fix the ones and vary the zeros, or fix the zeros and vary the ones. Both restrictions are nonzero point masses.
2. A degree at most $j$ function vanishing on the layer is $L$ times a function of degree at most $`j-1`$ for $`1\le j\le\min(k,N-k)`$. Multiplication by $L$ is injective there by fact 1. Its image fills the kernel because restriction to the layer has rank at least $`\binom Nj`$. Indeed, the size-$j$ monomials are independent on the layer. In a vanishing combination compare two points obtained by adding either of two distinct indices to the same $`(k-1)`$-set avoiding both. Induct on $j$ on the $`N-2`$ remaining bits, starting with constants. Thus coefficients of sets differing by a swap coincide. All coefficients are equal and their common value times $`\binom kj`$ is zero. This proves the rank claim over the reals.

Now any degree at most $`j\le d`$ polynomial $g$ supported where $P$ is one must be zero. For $`j=0`$ this follows from the zero layer. Otherwise write $`g=Lh`$ by fact 2. Off the layer $`h(1-P)=0`$. By fact 1 this holds everywhere since the product has degree at most $`2d`$. Hence $h$ is supported where $P$ is one, and induction applies. Take $`g=P`$. [Rigidity.lean](Rigidity.lean) checks this descent given the two facts, the constant case and the degree bound for the product.

## Moving from a boundary to a central layer

Let $`N\ge4d+1`$, $`a\in\{-1,1\}`$ and suppose on the entire cube

```math
P=(t-a)H,\qquad P\in\{0,1\},\qquad \deg H\le d-1.
```

The function $`H(1-P)`$ vanishes away from weight $a$. It is zero everywhere by fact 1 when $`a=1`$, and directly when $`a=-1`$. In particular $H$ is zero at the possible singularity.

Choose the smallest power of two $`p\gt d`$, so $`p\le2d`$. At weights below $d$, each value of $H$ is zero or a reciprocal of a nonzero integer of absolute value at most $d$. All such values belong to $`D^{-1}\mathbb Z`$ for $`D=\mathop{\mathrm{lcm}}(1,\ldots,d)`$. By inclusion-exclusion every multilinear coefficient of $H$ belongs to that lattice, since only weights below $d$ enter. So does every evaluation. But $`p\nmid D`$, and at weight $`k=p+a`$ the only possible values are zero and $`1/p`$. Thus $P$ vanishes on the whole layer. The bounds $`d\le k\le2d+1`$ and $`N\ge4d+1`$ meet both hypotheses of the preceding result. Consequently $`P=0`$.

Apply this argument to both lines of (2). The first gives $`G(\varnothing,\varnothing)=1`$ and the second gives $`G(\varnothing,\varnothing)=0`$. This proves the claim.

## Exact scope

A Boolean solution of sublinear degree would therefore supply middle slices with Boolean functions whose every Boolean cube extension costs linear degree. This would give a negative answer to the linear extension threshold suggested in [Filmus, 2023, concluding questions](https://arxiv.org/pdf/2203.04760v2#page=15). Conversely an extension theorem with degree $`O(d)`$ in this regime would settle the linear lower bound. The junta theorem in that paper permits a number of relevant coordinates depending on $d$ and does not supply this conclusion here.

In particular it is impossible to let the answers on (1) depend only on $X$ at sublinear degree. In that case averaging $G$ over the $Y$ choices yields a degree at most $d$ polynomial on the whole $X$ cube, Boolean on every nonempty input. Its Boolean defect has degree at most $`2d\lt n`$ and is supported at the empty set, so it is zero. This would give a Boolean cube extension independent of $Y$. The case of dependence only on $Y$ follows directly by averaging over $X$. This reasoning also covers invariance under permutations of just one of the two lists.

In contrast, the singleton condition alone allows a sublinear example. The Boolean not-all-equal function on three bits is the sum of the bits minus the sum of the three pair products. On a complete ternary tree of height $h$ it has degree at most $`2^h`$ on $`3^h`$ leaves, is zero at the empty set, and is one at every singleton. It cannot satisfy the two formal boundary requirements above at arbitrarily large heights.
