# How much tolerance survives a fixed shift?

**Candidate for the realization question.** Keep the [rescaled universal sentence](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/result.md) unchanged. For total order $2N$ and $b$ singleton successes the test is $`|2b-2N|\le 2D`$ on **one** simple undirected graph of maximum degree three. The ledger rules out an excess. One unit of $D$ pays for one missing vote. Use the existing odd cell parameter $c$, clock exponent $d$, stretch $`L\gt4c`$ and positive indices $j$ with numeral $1y$. Put

```math
B=(c-1)/2,\quad D=c-1+x,\quad 0\le x\le c-1,\quad K_j=(1+L((j+2)^d+2j+3))^2 .
```

A fixed shifted schedule means $`N=cK_j+h`$ with the **same** $`0\le h\lt c`$ at every index. Acceptance means that the [inner universal test](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) accepts $y$, so a malformed word rejects. Let $S$ be the set of accepted areas $`K_i`$.

| Question | Finding |
|---|---|
| When does the previous positive-offset test first break? | At $D=c$ the shift $h=1$ already passes on **every** input. |
| Can a single other shift still read the input? | $h=B$ does so through $`D=(3c-5)/2`$. One more vote makes this shift always pass. Up to that endpoint the unrestricted binary problem stays $`\mathrm{NE}`$-complete. |
| Is there a surviving shift when $`x\ge B`$? | The finite congruence test below decides this for any fixed compiler constants. Each shift either reads every input exactly or passes all sufficiently large indices. For $`x\ge\lceil3c/4\rceil`$ **all** these shifts eventually pass. |
| Does losing a shift settle all even orders? | No. [The all-orders test](orders.md) gives infinitely many no instances even for $`B\le x\lt B+d`$. Under an additional congruence on the clock it does so throughout this layer. The exact graph criterion works at every order $`2N\ge4c`$. |

These are structural and decision statements about the given compiler. No clock or alphabet is changed. In particular the eventual yes statement over shifts is confined to their union. [Evidence and verification](evidence.md) separates theorem, dependencies, checks and open cases.

## Exact alternatives at a shifted order

Write $`K=K_j`$ and $p=c-h$. The [ledger](ledger.md) gives the following first two cases and the starting point for the third.

1. If $`h\le x`$, the silent corner on the headless square and a path on $2h$ surplus vertices suffice. At every rejecting index and $`0\le h\le B`$ the least possible tolerance is **exactly** $c-1+h$.
2. If $`x\lt h\lt c-x`$, the answer equals the encoded answer. The single shift $h=B$ is in this interval whenever $`x\lt B`$.
3. If $`h\gt x`$ and $`p\le x`$, acceptance suffices. The only other way to pass is the sum below. It has precisely $K+1$ checked cells and uses smaller accepted indices.

In case 3 choose an integer $s$ counting genuine squares and one rectangle of smaller side $w$ with area $`Q_a(w)=w^2+aw`$, where $`a\in\{0,1,2\}`$. Write $`\epsilon=0`$ for a corner failure and $`\epsilon=1`$ for a noncorner failure. Require an actual such rectangle by [the shape criterion](geometry.md), including its finite check at small sizes. The extra possibility is precisely

```math
K+1=Q_a(w)+\sum_{\ell=1}^{s}K_{i_\ell},\qquad K_{i_\ell}\in S,\qquad 2p\le s,\qquad s+\epsilon+[s=2p+1]\le x+p . \qquad (1)
```

Indeed a component missing a cut family would have area $`H\le63180`$ and no corner. All corners then come from true squares, say $u$ of them. The ledger gives $`3\le u\le x+p+1\le2c-1`$. But $`H+u\equiv K+1\equiv2\pmod L`$ is impossible because $`3\le H+u\lt L`$ by $`c\ge110683`$ and $`L\gt4c`$. For a damaged rectangle the number of corners is $s+1$, and $`R=s+1-2p`$ vertices remain after building the cells. At least one isolate is required, hence $`s\ge2p`$. Exactly $R=2$ forces the loss of the isolate vote as well. The minimum shortfall is therefore $`c-1-p+s+\epsilon+[s=2p+1]`$. These counts are achieved with the disjoint pieces, the required isolates and a path if needed, all at the supplied order. Since $`s\ge2`$ and the areas are positive with $`\min S\gt1`$, every summand index is strictly smaller than $j$.

## Finite test in the upper part of the layer

Use $`F,P,f_0,g,s_0`$ of [the sum lemma](supply.md). In particular $`K_i=F(i+2)\equiv f_0\pmod g`$ at every index, including rejections, and $`L\mid g\mid9L`$. In case 3, test for some $s,a,v$ satisfying

```math
a\in\{0,1,2\},\quad 2p\le s,\quad s+[a=2]+[s=2p+1]\le x+p,\quad s f_0+Q_a(v)\equiv f_0+1\pmod g . \qquad (2)
```

This is finite since $`s\le x+p`$ and $v$ ranges over residues. If there is **no** solution the shift detects the encoded bit at every index, by (1). If there is a solution with $`s\ge s_0`$, all sufficiently large indices pass. Indeed [the sum lemma](supply.md) supplies genuine immediate acceptances and arbitrarily large rectangles, for which the least available loss is $`\epsilon=[a=2]`$. Apply (1). All smaller exceptions remain governed by (1).

For $`x\ge B`$ these two conclusions exhaust case 3. If $`2p\ge s_0`$ this follows directly. If $`2p\lt s_0`$ the construction below **always** gives a solution with $`s_0+3\le s\le B`$. Since $`h\gt x`$ implies $`p\le x`$ in this range, a fixed shift reading every input exists precisely when some shift above $x$ fails (2). There are arbitrarily large malformed indices, so an eventual yes shift cannot do so. This decides the alternative from the fixed table constants without evaluating any unbounded collection of inputs. The issue for small $s$ in (1) can remain when $`x\lt B`$, where the middle shift already works.

A detecting shift yields a polynomial-time many-one reduction of linear binary output length. The fixed integer shift contributes at most one extra bit to the unshifted order length. As [in the ledger](ledger.md#decision-and-verification-scope), the restricted and unrestricted binary tests are then $`\mathrm{NE}`$-complete, and unary polynomial time is equivalent to $`\mathrm E=\mathrm{NE}`$. A shift with eventual yes instead has a binary polynomial-time restricted language by recognition of that shift and a finite list of exceptions. This last conclusion does not provide the list or a practical bound on its length.

## Why there is room for the required number of squares

Let $k$ be the even width of the existing reset counter. Set $`R_0=2^{k/2+1}`$ and $`\eta=2k+1`$, so $`L=R_0^2+\eta`$. In the [actual product count](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/block.md#counting-the-entire-alphabet) we have $`c=91+8GJ`$, with $`G=2304\cdot6\cdot 2^r A`$ and $`J\ge qA(k+8)`$. There are at least $d$ timer tapes, each with at least three symbols, so $`r\ge d`$ and $`A\ge3^d`$. Consequently

```math
B\ge55296\cdot18^d(k+8)\ge1000(s_0+\eta+1),\qquad s_0=2000d\,4^d .
```

The second bound holds at $d=2$, $k=32$, and persists since $`(18/4)^d/d`$ increases and the left side grows faster in $k$.

For a square rectangle take $`s=2+\eta t^2`$. Then $`1+(1-s)f_0\equiv (R_0t)^2\pmod L`$. A square with the required residue exists modulo $g$ too, with at most one restriction on $t$ modulo three.

* If $`L\equiv1\pmod3`$, take the square argument equal to one modulo nine and $`R_0t`$ modulo $L$. This works because $`9\mid f_0`$.
* If $`L\equiv2\pmod3`$, take $t$ divisible by three and the square argument zero modulo three, still $`R_0t`$ modulo $L$. Here $`f_0\equiv1\pmod3`$ and $`g\mid3L`$.
* If $`3\mid L`$, take $t$ prime to three. Adding a multiple of $L$ to $`R_0t`$ can adjust its square by any multiple of $L$ modulo $3L$, since $`2R_0t`$ is a unit modulo three. Again $`g\mid3L`$.

For a desired lower bound $`Z\ge3`$ start at the least positive $t$ giving $`s\ge Z`$, increasing $t$ by at most two to satisfy the indicated restriction. Then

```math
Z\le s\le Z+6\sqrt{\eta(Z-2)}+9\eta .
```

At $`Z=s_0+3`$ the upper bound is at most $B$ by the displayed budget. This proves the assertion for small $p$. At $Z=B+3$ it is at most $3B/2$. If $`x\ge\lceil3c/4\rceil`$ and $`h\gt x`$ then $`2p\lt B+1`$ and $`3B/2\lt x`$. Thus the second choice satisfies (2) with no penalty for two isolates. It works simultaneously for every remaining shift. Finiteness of the shifts makes the eventual bound uniform over their union.
