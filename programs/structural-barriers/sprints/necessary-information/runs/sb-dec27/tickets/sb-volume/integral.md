# At constant slack the local and fractional costs both fit

**Candidate theorem.** Use $k=3r$, $h=4r$, and let $c$ be a positive integer with $c=o(k)$. For every sufficiently large such $k$, there is a single list of sides of maximum size $k+c$ with all of the following properties.

* The number of sides and the number of symbol membership patterns are both $O(L/\ln L)$, where $L=\ln(k/c)$. One binary matrix of height $k+c$ realizes every table restriction on every side.
* A distribution on these sides includes **every** index with the same probability $\lambda=(k+(1+o(1))c)/h$. In particular every four indices are together in some side.
* With this same matrix and these sides, the product has a fractional cover of total weight $\lambda^{-k}$. For fixed $c$ this is within a factor $1+o(1)$ of the volume lower bound $(h/(k+c))^k$ even for unrestricted sides. Thus the entire fractional cost fits strictly within $M=2^{\lceil k\log_2(4/3)\rceil}$, including at $c=1$.

The first two assertions meet the [order of the incidence lower bound](geometry.md#how-many-different-sides-and-membership-patterns) even at width $k+1$. The third uses weights on potentially many more products than $M$. The assigned supplier requires an actual list of at most $M$ products.

## Exact integer symbol counts

Use the [signed block construction and notation](counts.md#tuning-the-two-weights), with a different choice of endpoint. Let $n$ be the least power of two at least $8L/\ln L$. Put

```math
\eta=n^{-1/4},\quad X=(1+2\eta)r/c,\quad m=\lfloor\log_n X\rfloor,\quad a=8\left\lfloor\frac18\sqrt{X/n^{m-1}}\right\rfloor.
```

Eventually $4\le m\le n/4+1$ and $\sqrt n-8\le a\le n$. Use the constant Walsh column for $u_2$ and alternating signs on consecutive groups of four for $u_3$. In the top part $x_0$ of the sign vector, the first $a$ entries sum to zero within each block of four, and the rest are one. Since $8$ divides $a$,

```math
1+u_1^\mathsf{T}x_0=a+1,\qquad 1+u_3^\mathsf{T}x_0=1.
```

This gives a way to fit a prescribed sum exactly. Retain the signed matrix $B$ and weights $p,q$ with common sum $S$ from that construction. Use the following **different** column sizes $g$ in each copy of the groups, parametrized by a vector $z$ of integers.

```math
g=\mathrm{diag}(x)\binom{c y_0+Uz}{z},\qquad B g=\binom{c\mathbf1_n}{(I_m-VU)z-cVy_0}.
```

Start with $z_m=c(a+1)$, and for $i=m-1,\ldots,1$ take

```math
z_i=nz_{i+1}-c(n+1)-\mathbf1_{i=2}na .
```

Then $Bg\le c\mathbf1$ with additional slack at least $na$ in bottom row two. Indeed $v_m^\mathsf{T} y_0=a$ and every other dot product has magnitude at most $n$. Let $R$ be the initial sum of $g$. We have

```math
R=c a^2 n^{m-1}(1+O(1/a)),\qquad S=a^2 n^{m-1}(1+O(1/a)).
```

For the first estimate, expanding the recurrence gives $z_i=c n^{m-i}(a+1+O(1))$ uniformly. The extra subtraction in row two costs at most $na/(c n^{m-2})\le1$ in this normalization as $m\ge4$. In the sum of $g$ the coefficient of $z_1$ is $a+1$. All subsequent coefficients have magnitude at most $n+1$ and their contributions total $O(c a n^{m-1})$. The constant term has magnitude at most $cn$. The estimate on $S$ is [the original signed estimate](counts.md#tuning-the-two-weights).

Since $1/a=O(n^{-1/2})=o(\eta)$, we have $R=(1+2\eta+o(\eta))r\ge r$. Divide $R-r=(a+1)d+e$ with $d\ge0$ and $0\le e\le a$. Decrease $z_1$ by $d$ and $z_3$ by $e$. The resulting sum is exactly $r$. This step can increase only bottom row two of $Bg$, by $ne\le na$, so the upper bound still holds.

Here $d=O(\eta c a n^{m-1})$ and $e\le a$. Consequently $z_i=(1+o(1))c a n^{m-i}$ uniformly also after the decrements, since $m\ge4$. Each top entry of $g$ is positive. Its first nonzero coefficient among the columns of $U$ is in position one or two and has the required sign. Later contributions and the additive term have smaller order. In fact **every entry of $g$ except the last is at least $(1-o(1))can$**.

## Width, common reader and weights

There are four copies of each group, now with a total of $4r$ symbols. By the [block expansion](counts.md#from-a-signed-matrix-to-sides), each copy of row $i$ omits $r-(Bg)_i$ symbols. Thus each side has size $k+(Bg)_i\le k+c$, with equality on the top rows. Sampling each row copy with probability $p_i/(4S)$ includes each symbol with probability

```math
\lambda=\frac34+\frac{1}{4S}=\frac{k+r/S}{h},\qquad r/S=(1-2\eta+o(\eta))c.
```

The formula uses $B^\mathsf{T}p=\mathbf1$. Changing the sizes leaves it valid. Since $4(1-\lambda)\lt1$, a union bound shows the four-index property.

To apply [the common matrix criterion](decoder.md#when-the-width-itself-pays-for-the-reader), ignore group coordinate $N=n+m$ in all four copies. Any two distinct expanded rows still have distinct omission patterns.

1. Each row of $B$ has a zero among its first $N-1$ coordinates, by the off-diagonal zeros in the identity blocks. An expanded row thus omits something in its own diagonal copy. The two rows from a single zero block differ on that block. This distinguishes different diagonal copies and different subrows of one row.
2. Within a diagonal copy, the number of omissions among the two copies of group $j$ is $1-B_{ij}$. Different rows of $B$ cannot agree in all but the last coordinate, since $Bq=\mathbf1$, $q_N\gt0$ and $B$ is invertible.

The difference therefore contains a whole group of size at least $(1-o(1))can$, growing faster than $4N$ since $a\to\infty$. With $w=k+c$ we have $`w-|E\cap F|\ge 3(4N)+2`$ for distinct sides eventually. One $w$-bit linear decoder covers all these sides, with **no information about the side sent to the reader**.

Take the product law on the $k$ axes and multiply each product probability by $\lambda^{-k}$. Each word gets total weight one. Volume bounds the weight of any fractional cover of this width below by $(h/(k+c))^k$. The ratio is at most

```math
\left(\frac{k+c}{k+r/S}\right)^k \le \exp(c-r/S)=\exp(o(c)).
```

For fixed $c$ the weight actually used is $(4/3)^k\exp(-c+o(1))$. Even after requiring one shared reader and integer symbol counts, there is asymptotically no loss at the fractional level. What remains is simultaneous **integral** coverage. A bounded integrality ratio for these lists, uniform also in the choice of fixed $c$, would answer the question positively by taking $c$ larger than its natural logarithm. The [independent sampling obstruction](batches.md) excludes the simplest way of obtaining such a list with appreciable probability.

## Checks

[integral.py](integral.py) uses the same signed matrices as [weights.py](weights.py) at $n=32,64,128$, two depths, three endpoints and $c=1,3$. It checks every remainder for each of two quotient values, totaling 2952 integer adjustments. It checks positive sizes, the new total, every width, distinctness after dropping the last coordinate and the simple sufficient separation bound for $a\ge16$. [Integral.lean](Integral.lean) proves the exact remainder and slack implication and the scalar side price. The asymptotic tuning and application of the common decoder are hand arguments.
