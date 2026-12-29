# A polynomial-width face with superpolynomial literal mass

[Main comparison](result.md) · [Fixed error](error.md) · [Checks](evidence.md)

For integers $`r,d\ge1`$, take independent words $`x_j\in\{0,1\}^d`$ for $`0\le j\lt r`$. Write $`p(a)`$ for the parity of the address $a$. On the entire cube consider

```math
 F(x)=\prod_{j=0}^{r-1}p(x_j).
```

The graph below prints the data bits once each. Exactly one other endpoint exists at every setting, and its colour is $F$. The minima on this face are as follows. The same exact values hold if an offset is free.

| Price | Exact minimum |
|---|---|
| Literal products modulo two | $`d^r`$ |
| Absolute real or integer literal mass | $`2^{(d-1)r}`$ |
| Absolute real mass of affine indicators | $1$ |

After any restriction leaving the function nonconstant, choose a block with a free bit and complete it to even parity. This gives a constant zero face at cost at most $d$. Conversely, fixing all other blocks to odd addresses leaves parity on $d$ bits. Thus the largest minimum additional certificate size over restrictions is exactly $d$, and there is no restriction to parity or complemented parity on more than $d$ free coordinates.

## Unary records

Use the [cyclic clock](https://github.com/amcnamara/research-complexity/blob/135468ef792083e013aca77b1e9478cd22faf3a1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/partition.md) with a separate aligned array of live and dead names for each position. Compare the [more general unary name choices](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md#common-construction). The only varying cells here are the low bits of independent predecessor names.

Set $`D=2^d`$, $`b=\lceil(r+2)/D\rceil`$ and $`m=(b+r)D-1`$. Use coordinate one for colour $c$, coordinates $`2,\ldots,r+1`$ for the clock word $t$, and coordinate $`(b+j)D+a`$ for $`w_{j,a}`$, with addresses indexed from zero. Remaining coordinates are padding, set to zero by both maps. In the three active blocks,

```math
 \begin{aligned}
 S(c,t,w)&=\big(t_0,\mathbf1,(p(a)t_{j-1})_{j,a}\big),\\[0pt]
 P(c,t,w)&=\big(0,(w_{j,x_j})_j,\mathbf0\big).
 \end{aligned}
```

Indices on $t$ are cyclic. The address $a$ in each successor row is fixed, so its parity chooses a fixed copy or a fixed zero. The predecessor uses a copy with ordinary one-based binary name $`(b+j)D+x_j`$. Each low bit is one raw variable. No parity of a **variable** address is printed. With $`w_{\rm rec}=\lceil\log_2(m+1)\rceil+3`$ the print has $`2mw_{\rm rec}`$ bits, including the entire fixed arrays. The varying cells form an actual face of the printed cube.

Write $`u=(0,\mathbf1,\mathbf0)`$, suppressing padding. Then $`P(0)=P(u)=0`$ and $`S(0)=u\ne0`$. Every tail of a mutual edge has $`c=0`$, zero array and padding, and

```math
 t_j=p(x_j)t_{j-1}.
```

Conversely these conditions suffice. One even address forces the clock to zero around the cycle. Otherwise exactly the two constant clock words work. Thus either there is just the edge from zero to $u$, a blue sink, or there is also the edge from $u$ to $`S(u)`$, a red sink. This exhausts the graph except for isolates. No extraneous source, sink or loop occurs. [BlockCycle.lean](BlockCycle.lean) proves this for an arbitrary fixed Boolean address test on a nonempty clock, ignoring the forced-zero padding.

## The exact parity list size

Distribute the product of the $r$ parity sums modulo two. Choosing one input bit per block gives $`d^r`$ terms.

For the converse, independently in each block take an arbitrary edge of its $d$-cube, by choosing one free bit and fixing the other bits. Sum the target modulo two on the product of these edges. The result is one because exactly one corner has all parities odd. Thus some product in any exact parity list has odd sum there. A constant cannot help.

For a single literal product, let $k$ be the number of fixed bits it requires in one block. Its restriction to an edge in that block has odd sum only when the free bit is among these $k$ and the other required bits match. For $`k=0`$ there are no such edges. Otherwise the fraction of them is

```math
 \frac{k\,2^{d-k}}{d\,2^{d-1}}=\frac{k}{d\,2^{k-1}}\le\frac1d.
```

A product must have odd sum in **every** block to have odd sum on the product face. Thus it covers at most a $`d^{-r}`$ fraction of tests. Covering all tests requires $`d^r`$ products, even with both polarities, all widths and a free constant. The proof directly counts these products, without assuming that a minimum tensor decomposition always behaves multiplicatively. [Edges.lean](Edges.lean) checks this bound using both orientations of each edge.

## Literal and affine prices on the same settings

Give the point $x$ weight $`(-1)^{r+\sum_{j,k} x_{j,k}}`$. The total is zero. Every positive-dimensional cube has weight zero by flipping one free bit, and every singleton has absolute weight one. Each accepting point has positive weight, and there are $`2^{(d-1)r}`$ of them. Pairing with any literal sum therefore forces at least this much absolute mass, even with a free offset. Summing the accepting singletons attains the lower bound.

For the [affine dictionary](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/face.md#models), one term may impose any joint system of affine equations over the binary field. All $r$ parity equations equal to one are a **single** such system on printed bits. Its indicator is $F$. At pointwise error $`0\le\eta\le1/2`$, the paid optimum is $`1-\eta`$ and the free-offset optimum is $`1-2\eta`$. Evaluate at an accepting point for the first lower bound, and subtract a rejecting point for the second. The representations $`(1-\eta)F`$ and $`\eta+(1-2\eta)F`$ attain them. At zero error this one term already pairs with the entire literal lower bound. This is exactly why the literal test cannot price the affine basis.

## Growth

At $`d=2`$ the block test requires opposite bits in every pair. Complementing one bit per pair gives word equality. Both literal prices are $`2^r`$ despite a constant-width monochromatic face after every restriction. For a fixed larger $d$ both are still polynomial in one another.

For the growing separation, take $`r\ge2`$ and $`d=r\lfloor\log_2 r\rfloor`$. Then

```math
 s=d^r,\qquad 2^d\le r^r\le s,\qquad
 m=O(r2^d+r),\qquad N=O(m\log(m+1)).
```

In particular the printed length is polynomial in $s$. Here $`d=\Theta(\log s)`$ and $`r=\Theta(\log s/\log\log s)`$. Hence $`\log_2 L=(d-1)r=\Theta((\log s)^2/\log\log s)`$. Although this exceeds every constant multiple of $`\log s`$, it is sublinear in $s$. There is a Boolean circuit of size $`O(rd)`$ using the exposed input bits.
