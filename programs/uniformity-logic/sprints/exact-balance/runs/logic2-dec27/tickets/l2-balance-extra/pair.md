# One more accepted square restores the complete language

**Theorem.** At $`B=(c-1)/2`$ and $`D_0=c-1+B`$, the unrestricted binary tolerance language of the [assigned sentence](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/result.md) is $`\mathrm{NE}`$-complete under polynomial-time many-one reductions of linear output length. In fact this holds throughout $`B+1\le D\le D_0`$ on the one family below. Its least tolerance is $B+1$ on acceptance and $c+B$ on rejection. The argument uses only the ledger and geometry of the previous layer. It does not require the analytic sum lemma.

Keep the same universal machine, counter, product alphabet, one-isolate sentence and tolerance units. Each query is an even integer $2N$ in canonical binary. A witness is one simple undirected graph of maximum degree three on those vertices. For the number $b$ of passing choices of singleton on those same edges, the test is $`|2b-2N|\le2D`$. The [counting identities](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md#counting-before-using-geometry) give $`b\le N`$.

## The order and its genuine extra area

Use $`u(t)=1^t0`$ and $`f(z)=u(|z|)z`$. Fix the [legal inner machine](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) with one state, one tape, three symbols and zero rows. Its initial state is its accepting halt. On empty input and with no deadline bits its word and area are

```math
e_*=u(1)u(1)u(3)u(0),\qquad \mathrm{bin}(j_*)=1f(e_*)f(\varepsilon),\qquad j_*=2095800,\qquad R=K_{j_*}.
```

Here $`W_i=1+L((i+2)^d+2i+3)`$ and $`K_i=W_i^2`$, where $d$ and $L$ come from the [unchanged rescaled clock](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/block.md). In particular the entire outer run still takes place for $`j_*`$. We have $`R\gt(2L+1)^2`$. All scheduled areas have residue one modulo $L$, including those of malformed inputs.

Let $`\mathrm{bin}(j)=1y=1f(e)f(z)1^a`$ satisfy the [seven-interval length condition](collision.md) with this $R$. It suffices for the syntax to have these two frames. Invalid descriptions reject. Set

```math
M=K_j+R,\qquad N=cM+B,\qquad n=2N.
```

The length condition ensures $`W_j\gt R`$. Indeed $`\ell\ge t_1\ge\beta+2`$, so $`j\ge2^{\ell-1}\gt R`$ and $`W_j\gt j`$. In particular $`M\gt63180`$, since the actual $`L\gt4c`$ with $`c\ge110683`$. Both $M$ and $M-1$ lie strictly between $`W_j^2`$ and $`W_j(W_j+1)`$.

## Exhausting the graph possibilities at the prescribed order

Use the [one-failure criterion](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md) at $`D_0`$. In the following notation $m$ counts checked cells, $q$ counts corners, $`z_0`$ counts isolates, $r$ counts uncovered nonisolated vertices, $`s=[z_0=1]`$ and $F$ counts missing eligible votes. In particular $`z_0\ge1`$ and

```math
2N+q=2cm+z_0+r,\qquad b+q+F=cm+s,\qquad b\ge N-D_0.
```

Either all cells pass, giving $F=0$ and $`q\ge1`$, or exactly one tail fails. Its cost is $c-1$ at a corner and $c$ elsewhere. In both cases $`q+F\ge1`$. Hence $`b\le cm`$, so $`cm\ge cM-c+1`$ and $`m\ge M`$. In particular the alternative $M-1$ misses by at least one vote before any square calculation. The size and vote equations also give $`q\le2D_0+1\lt L`$ and $`cm\le N+D_0=cM+2c-2`$. Only $M$ and $M+1$ remain.

* If every cell passes, the [extracted rectangles](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/squares.md) are genuine accepted squares. There are $q$ of them, so $`q\equiv m\pmod L`$. Since $`M\equiv2\pmod L`$, at $m=M+1$ this forces $q=3$. But $`z_0+r=2B+3-2c=2-c\lt1`$ there. At $m=M$ we get $q=2$ and a shortfall of $`B+2-s\ge B+1`$.
* With a silent tail, $`|N-cm|\le D_0-(c-1)=B`$ by the [silent-cell bound](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md#a-silent-cell). The upper choice costs distance $c-B=B+1$, so $m=M$. Now $`q+F\le c-1+s`$. At a failed corner this forces $q=1$ and $s=1$. The one rectangle must use all $M$ cells. The [sign count](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md#both-cut-families) allows areas $`w^2`$ and $w(w+1)$. Neither lies strictly between $`W_j^2`$ and $`W_j(W_j+1)`$. At a failed noncorner we need $q=0$ and $s=1$. Thus there is no genuine rectangle, and the [orbit missing cuts](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md#missing-cuts-give-only-bounded-exceptions) would have to use all $M$ cells despite its bound of 63,180.

The criterion used here covers skew joins, a wholly lost tail and the possible leftover graph. In particular it proves that a disjoint parsed neighbor would require more uncovered vertices than the allowance permits. It also rules out another completely good orbit with no corner. Dropping those facts would leave gaps in both silent cases.

We are left with two accepted indices $`i,i'`$ such that $`K_i+K_{i'}=K_j+R`$. Neither can exceed $j$, since $`W_{j+1}\ge W_j+1`$ and $`R\lt W_j`$. If both are smaller, [the extra-area argument](collision.md) gives a contradiction, even if one is much shorter than the other. Thus one is $j$, and the other must be $`j_*`$ by strict increase. This proves necessity, with no assumption about the running times of the competing inputs.

## Assembly, including the first false positive

At acceptance use one genuine square for $j$ and one for $`j_*`$. Their cell components have $2cM-2$ vertices in total since both corners have shortened tails. Use one voting isolate and a disjoint path on $2B+1=c$ vertices. The path has no hub and yields no eligible position. The isolate guard holds. The graph has exactly $`2cM-2+1+(2B+1)=2N`$ vertices, with $`b=cM-2+1=cM-1`$. Its shortfall is $B+1$. The lower bound above proves optimality.

For **every** positive index, replace just the first square with the [headless square](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/result.md#a-projected-walk-at-every-required-length) at that same side. Compile the new letters with the same port construction, retaining the cell sizes, second square, path and isolate. This gives a single graph with fixed edges for all its tests. Only the first square's corner loses its $c-1$ eligible votes, leaving $`b=cM-c`$. Its shortfall is $`c+B=D_0+1`$. This works even at $j=1$, the malformed empty outer word. On padded rejections no smaller tolerance is possible. Thus **the exact proposed embedding buys one new vote** beyond the [original middle shift](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md), and loses the distinction at the very next vote.

## Cost and scope

For any binary language in $`\mathrm{NE}`$, choose its normalized machine $e$ with every branch halting by $`2^{J(m+1)}`$ on words $z$ of length $m$. Set $`a=\max\{J(m+1),t_7-t_0\}`$. This changes only a legal input field of the fixed universal test. Since all branches already halt by the smaller required bound, the answer is unchanged. The [clock layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) supplies this simulation and its endpoint convention. Seven applications of a fixed affine function give $`\ell=O(m+1)`$.

Compute the single order $2N$ by fixed-degree binary arithmetic in polynomial time. Writing $`\lambda`$ for positive binary length, $`W_j\le L\,2^{(\ell+1)d+2}`$ by the formula for $`W_j`$. Since $`R\lt W_j`$ and $`B\lt c`$, $`n\lt 6cW_j^2`$. In particular

```math
\lambda(n)\le\lambda(6c)+2(\lambda(L)+(\ell+1)d+2).
```

All constants, including $R$, are fixed before input. No graph, witness generator, advice or extra query is supplied. Membership in $`\mathrm{NE}`$ follows by guessing one adjacency table and checking simplicity, degree and every singleton on those edges in time polynomial in $n$. The padded family is recognizable in binary polynomial time by binary search for $j$, exact integer comparison and checking both frames and the length bound. The restricted language can reject everything outside it. The same reduction proves completeness for **all even orders** because every output belongs to the family. Unary polynomial time for either language is equivalent to $`\mathrm E=\mathrm{NE}`$ by linear output length in one direction and binary conversion in the other.

[Counts.lean](Counts.lean) verifies the numerical alternatives, the rectangle gap and the assembly equalities. [Extra.lean](Extra.lean) verifies the pair exclusion from the framing data. The parser, geometry, actual graph assembly, syntax interpretation and complexity conclusions are hand deductions using the cited premises. No independent check of this new result is claimed.
