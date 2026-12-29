# Many nested comparisons must cut inside a block

This lemma is for [a cost lower bound on a simulation](layers.md). The earlier [ordered array](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/grid.md) counted how far a schedule looked ahead, assuming fresh traversals. Here there is no schedule, no bound on the bits read and no hypothesis about making copies. We find many **different** prescribed comparisons that each have to compute a large function. The conclusion concerns a restricted choice of the new NOT inputs.

## Statement

Let $`N=2^n`$, $H=n+c$ with fixed integer $`c\ge0`$, and $`C=2^c`$. Take an integer array

```math
 W(p,r)\in[0,2^H),\qquad 0\le p\lt N,\quad 0\le r\lt M
```

strictly increasing in each argument. Think of $W$ as a binary word of length $H$ with leading zeros. Assume $M=O(N)$, $`nM/N\to\infty`$. Set

```math
 L=\left\lfloor\frac18\log_2(nM/N)\right\rfloor,\quad
 I=L\left\lfloor\frac{n}{4L}\right\rfloor,\quad
 \mathcal J=\{\lceil n/12\rceil,\ldots,\lfloor n/6\rfloor\}.
```

We work at sufficiently large $n$, so $L$ grows, $`L=O(\log n)`$ and all indices below are valid. A block of depth $a$ fixes the first $a$ high digits of $p$, with length $`N/2^a`$. For $`j\in\mathcal J`$, let $i(j)$ be the least multiple of $L$ at least $j+2L$. Its group starts after position $b(j)=i(j)-L$. Thus $`j+L\le b(j)`$ and $`i(j)\lt  j+3L`$.

There exist a row $`r_*`$, a reference word $`w_*`$ and $`\Omega_c(n)`$ different levels $`j\in\mathcal J`$ with the following properties.

* At each selected level there is a block of depth $i(j)-1$ with endpoints $`p^-_j,p^+_j`$. At the two endpoints the words agree with $`w_*`$ for the first $j-1$ bits and their $j$th bits are respectively zero and one.
* The larger containing blocks of depths $b(j)$ are strictly disjoint and ordered from left to right in increasing $j$.
* Both assertions about the words remain true simultaneously throughout the next $`S=\lfloor N^{1/3}\rfloor`$ rows, including $`r_*`$.

## Bill each aligned boundary to the horizontal variation

Write $`a_j=i(j)-1`$. For a fixed $j$, count all horizontal steps $`(x-1,r)\to(x,r)`$ at which the first different word bit is $j$ and $x$ is a multiple of $`N/2^{a_j}`$. Let this count be $`E_j`$. At such a step the codes cross the midpoint threshold of their common prefix of length $j-1$. There are at most $`2^{j+a_j}`$ choices of the threshold and $x$.

If the same threshold and $x$ occur at $d$ rows, every one of these horizontal jumps has size at least $d$. Indeed, the right entry at the first row exceeds the left entry at the last. At an intermediate row the two strict vertical stretches from these endpoints contribute at least the distance between the first and last rows, which is at least $d-1$. This gives $`d^2`$ total. A single horizontal step has only one first differing position. By Cauchy-Schwarz and telescoping along the rows,

```math
 \sum_{j\in\mathcal J}\frac{E_j^2}{2^{j+a_j}}\le CMN,\qquad
 \sum_{j\in\mathcal J}
 \left(\frac{E_j}{M2^j}\right)^2
 \le C\,2^{3L}N/M=o(n).
```

For the last estimate divide by $n$ and use $`2^{3L}\le(nM/N)^{3/8}`$. This argument allows the boundaries to be completely different at every row.

## Pick a path

Choose a uniform row and a uniform column $`p_*`$. Set $`w_*=W(p_*,r_*)`$. At each level look at the parent interval of columns with the first $j-1$ bits of $`w_*`$. Its two children, if present, are consecutive intervals in the row.

The following estimates give a positive constant fraction of suitable levels in expectation.

1. On each row the code has entropy $n$ bits. Conditional on any occupied parent, the next bit has the Bernoulli law given by the child proportions. By the entropy chain rule the sum over all $H$ levels of expected deficiencies from one bit is $c$. Equivalently the finite sum telescopes, since the entropy at a node of size $d$ is $`\log_2 d`$ minus the child-weighted average log size. Hence the expected number of levels with either child smaller than one quarter of its parent is at most $`c/(1-H_2(1/4))`$, with $`H_2`$ the binary entropy.
2. With a balanced parent the right child is chosen with probability at least $1/4$. Parents of length below $`N/(8\cdot 2^j)`$ together have probability at most $1/16$ at level $j$. Remove those events. Also remove points in the first $`N/(64\cdot 2^j)`$ columns of a right child, at cost at most $1/128$ per level for large $n$. These are integer lengths here.
3. The probability that the chosen parent splits at a counted aligned boundary is at most $`2C E_j/(M2^j)`$. Indeed any parent has at most $`2^{H-j+1}`$ distinct codes on a row. By the preceding square bound and Cauchy-Schwarz these losses sum to $o(n)$.

We can also require that, at **all** endpoints of blocks of depth $I$, the first $`\lfloor n/6\rfloor`$ bits stay unchanged for the indicated rows. There are at most $`2^{I+1}`$ endpoints, and the prefix changes fewer than $`2^{\lfloor n/6\rfloor}`$ times vertically per endpoint. Excluding rows within $S$ below any change, or too close to the last row, costs at most

```math
 \frac{S(1+2^{I+1+\lfloor n/6\rfloor})}{M}=o(1),
```

since $1/3+1/4+1/6=3/4$ and eventually $`M\ge N/n`$. Losing all levels on these exceptional choices still costs $o(n)$ in expectation. Some remaining choice has $`\Omega(n)`$ good levels.

## Separate the larger blocks

For a good level let $`x_j`$ be the first column of the right child. Both children have at least $`N/(32\cdot 2^j)`$ columns. The split lies **strictly inside** a block of depth $`a_j`$ by removal of the aligned events. Since $`a_j-j`$ tends to infinity, the two endpoints of that block lie inside the respective children. These are also endpoints of blocks of depth $I$, so the vertical stability applies.

Finally $`N/(64\cdot2^j)\le p_*-x_j\le CN/2^j`$. Thin the good levels greedily to gaps of at least $`\lceil\log_2(256C)\rceil`$, retaining $`\Omega_c(n)`$ levels. For successive retained levels $`j\lt k`$ we have $`x_k-x_j\ge N/(128\cdot2^j)`$. A containing block of depth $b(j)$ has length at most $`N/2^{j+L}`$ and the bound for $k$ is even smaller. They are disjoint and in the desired order once $L$ is large. This proves the lemma.
