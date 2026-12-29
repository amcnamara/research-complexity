# Two edges per comparison with private targets

## Domain and layout

Use the [mutual-edge convention](https://github.com/amcnamara/research-complexity/blob/770e175eee96b3d1590a328d79aeab4c86b5594f/programs/ppad/CONTROL.md). The two private inputs are the entire successor print $S$ and the entire predecessor print $P$ on $m$-bit vertices. Each row takes at most two arguments. Two arity bits, two one-based names of width $`\lceil\log_2(m+1)\rceil`$ and four table bits with unused fields zero give length

```math
              N=2m(6+2\lceil\log_2(m+1)\rceil).
```

An edge from $x$ to $y$ requires $S(x)=y$ and $P(y)=x$. An endpoint has just one of the incoming and outgoing incidences. Loops have both. The source satisfies $P(0)=0$, $`S(0)\ne0`$ and $P(S(0))=0$. On the unique promise exactly one other endpoint exists. Its first bit is required. All off-promise answers are free.

All logarithms are binary. For large $m$ take $p$ the largest power of four at most $`(\log m)/128`$, let $L=2p+2$ and take $n$ the largest multiple of $`2^p`$ satisfying

```math
                 26n+L+2^L+3\le m.
```

Then $`n=(1/26+o(1))m`$, $`p=\Theta(\log m)`$, $`p\le(\log n)/64`$ for large $n$ and $`np=\Theta(N)`$. The layout works also for smaller test dimensions $`p\ge1,n\ge2`$ with enough space.

The successor holder chooses four $`p\times n`$ bit arrays $D,X,Y,R$, with marker rows $`D_j`$, data rows $`X_j,Y_j`$ and guard rows $`R_j`$. Use $`D_0=0`$. The predecessor holder chooses a permutation $`\pi`$ of $`[n]`$, a cap $`0\le J\le p`$ and four maps $F,G,H,K$ on $n$-bit rows. Each output of each map is the XOR of a privately chosen pair of **distinct** input positions. Across outputs the same positions may be used arbitrarily often. Write $`(x\circ\pi)_i=x_{\pi(i)}`$.

The desired flags on passing into and out of comparison $j$ are

```math
 \begin{aligned}
 B_j &= [j\le J]\,[R_j=G(D_j)],\\[0pt]
 I_j &= B_j [D_{j-1}=F(D_j)]\,[Y_j=X_j\circ\pi],\\[0pt]
 O_j &= B_j [X_j=H(D_j)]\,[Y_j=K(D_j)].
 \end{aligned}
```

There will be exactly two initial edges followed by the potential edges with flags $`I_1,O_1,\ldots,I_p,O_p`$. The comparison rule combines [matching on entry](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/ordered.md) with [target choices from the marker](https://github.com/amcnamara/research-complexity/blob/1ff39cd1b007ccddcdf50550a81e758dd24023a6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-wide-feedback/prints.md). The latter must now work on both half steps.

## Forcing canonical states

Use the [clock and subset controls](https://github.com/amcnamara/research-complexity/blob/1ff39cd1b007ccddcdf50550a81e758dd24023a6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-wide-feedback/prints.md#the-public-part-of-both-maps) at length $L$. For clarity, the clock at time $t$ is the string of $t$ ones then $L-t$ zeros. The successor writes one, copies the first clock bit, then takes the AND of the two preceding clock bits at each later position. The predecessor shifts left and appends zero. Composing forces a tail to end in zero and every one past the first position to be preceded by one. Exactly the consecutive times $t,t+1$ with $`0\le t\lt L`$ are possible. A control bit for each subset of positive times records membership. The first physical bit is the subset of odd times at least three.

For a singleton time $i$ test consecutive clock bits for time $i-1$ in the successor and time $i+1$ in the predecessor, using the negation of the first bit for zero, the last bit for $L$ and constant zero for $L+1$. The empty subset is zero. For a larger subset OR the least singleton with the rest, both shifted down by one in the successor or up by one in the predecessor. Drop times beyond $L$, and use the zero-time test directly when shifting the first singleton to zero. Dependencies on other subsets decrease in cardinality. Thus both ends of every mutual edge have exactly the prescribed control values, even on disconnected components.

Use six $n$-bit banks in the order shown below. Upper-case bank labels refer to coordinates. A prime denotes the head.

| Time | $E$ | $A$ | $B$ | $U$ | $V$ | $W$ |
| --- | --- | --- | --- | --- | --- | --- |
| Zero and one | 0 | 0 | 0 | 0 | 0 | 0 |
| $`2j`$ for $`1\le j\le p`$ | $`D_{j-1}`$ | 0 | $`R_j`$ | 0 | 0 | 0 |
| $`2j+1`$ for $`1\le j\le p`$ | 0 | $`D_j`$ | 0 | $`R_j`$ | $`X_j`$ | $`Y_j`$ |
| $`2p+2`$ | $`D_p`$ | 0 | 0 | 0 | 0 | 0 |

For each bank bit $u$, the successor copies the subset mask of its times of value one shifted down by one. No bank uses time one. With $M$ denoting the corresponding **unshifted** mask bit, enforce $u=M$ at the tail by [three auxiliary bits](https://github.com/amcnamara/research-complexity/blob/1ff39cd1b007ccddcdf50550a81e758dd24023a6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-wide-feedback/Guard.lean) per bank bit,

```math
    (a',b',c')=(u\oplus M,0,b\land\neg c),
         \qquad (a,b,c)=(0,a',c').
```

The equation $`c=b\land\neg c`$ forces $c=b=0$ and then $u=M$. All six auxiliary values are zero, which works exactly when the equality holds. The predecessor proposes the six banks by

```math
       (E,A,B,U,V,W)=(F(A'),E',G(A'),G(E'),H(E'),K(E')).
```

Use $n+1$ further pairs of auxiliary bits, each with $`(b',c')=(0,b\land\neg c)`$ and $`(b,c)=(Q,c')`$. The required condition is $Q=0$ with all four auxiliary values zero. For the first $n$ pairs take $`Q=W'_i\oplus V'_{\pi(i)}`$. For the last take the clock bit at position $`2J+3`$ of the head, using a permanent zero pad when this is $L+1$. Hence heads later than $`2J+2`$ are forbidden. All remaining padding is constant zero. The six banks and their checks cost $`24n`$ coordinates, the extra pairs and pad cost $`2n+3`$. Every row has arity at most two. Only input names vary, with even the arities and tables public.

## Incidences on the entire cube

The controls and bank checks force canonical states on **both** sides of every mutual edge, with no free auxiliary coordinates. The predecessor maps zero to zero. For the two transitions into times one and two, both head marker banks vanish, and the predecessor returns zero payload. The first head differs from zero. On entry to time $`2j+1`$ the head marker in $A'$ enforces the previous marker and the guard, and the extra pairs check the permutation. On exit to $`2j+2`$ the marker in $E'$ copies back to $A$ and determines the guard and both data rows. The head permutation test is then vacuous. This proves exactly the displayed flags. [Edges.lean](Edges.lean) verifies the bank substitutions and the local rejection test.

Between consecutive flags the canonical state is an endpoint precisely when the flags differ. Append a final zero flag. The nonzero endpoints are the changes, and unique inputs have just a prefix of passing edges. In particular, after all earlier comparisons pass, a failed exit with all later flags zero forces the answer to be **the entry flag at that comparison**. Failure of both edges leaves the even time $`2j`$ and entry alone leaves the odd time $`2j+1`$. All passes up to the cap give an even endpoint. Every successor print occurs on a promise by taking $J=0$.

**Adverse test.** [prints.py](prints.py) uses two shared prefix rows and two possible marker continuations. With zero data targets, a successor with equal nonzero data at comparison three and both later flags disabled gives endpoint time seven under the identity. Swapping two positions that preserve the prefix but change this row gives time six on the very same successor. If the later guard and data targets are allowed to match, the first pair can instead have endpoints at seven, eight and ten. The answer on that mixed print cannot force any transcript distinction.
