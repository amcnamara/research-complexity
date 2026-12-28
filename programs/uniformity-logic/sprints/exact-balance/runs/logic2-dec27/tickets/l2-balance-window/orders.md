# The decision problem over all even orders

Keep [the same tolerance and constants](result.md) and take $`N=cM+h`$ with arbitrary quotient $M$ and $`0\le h\lt c`$. The actual graph test is [the piece criterion](geometry.md) for every $`N\ge2c`$. Smaller orders permit finite direct inspection. This note extracts consequences without inspecting individual accepted areas. Use the [fixed polynomial and common divisor](supply.md) $`F,P=2d,f_0,g`$ and threshold $`s_0`$ from that lemma. In particular $g$ here is a modulus.

## Two finite tests

For each fixed $h$ and residue of $M$ modulo $g$, consider triples $`(i,s,a)`$ with $`i\in\{0,1\}`$, $`0\le s\le4c`$ and $`a\in\{0,1,2\}`$. Put $`v=h-ci`$, $`R=2v+s+1`$. Require

```math
R\ge1,\qquad v+s+[a=2]+[R=2]\le x,\qquad M+i\equiv sf_0+w^2+aw\pmod g\text{ for some }w . \qquad (1)
```

The first two tests say that $s$ genuine squares and a large damaged rectangle of side difference $a$ fit at this order with $M+i$ cells. Indeed its missing tail costs $`c-1+[a=2]`$ and only $R=2$ costs the isolate vote. They are necessary even for small rectangles. The last test is the area residue.

* If (1) has a triple with $`s\ge s_0`$, **all sufficiently large orders in this progression pass**. Apply the [sum lemma](supply.md) to $M+i$ and then [assemble one graph](geometry.md#assembly-at-the-identical-order). Covering every progression this way gives eventual acceptance over all even orders.
* If (1) has **no triple with $`s\ge P`$**, the passing orders have relative density zero in this progression. In particular there are infinitely many no instances.

There can be a gap between the two tests. In progressions with a compatible count between $P$ and $`s_0-1`$ and no larger count, the exact criterion retains the sum of actual accepted areas. No implication of sufficiency for these counts is claimed.

### Why the second test works

In a range $`X\le M\lt2X`$, the number of possible accepted areas at most $2X+2$ is $`O(X^{1/(2P)}(1+\log X)^2)`$. The index length is at most $`(\log_2 X)/P+O(1)`$ by the leading term of $F$. For any fixed length $b$ of the index, a valid frame has $`b=2|e|+2|z|+r+3`$ for machine description $e$, input $z$ and deadline suffix length $r$. There are $`O(b^2)`$ choices of lengths, and at most $`2^{b/2}`$ choices of the two payloads. Sum over lengths. With $s$ genuine squares and one rectangle this gives at most

```math
O\left(X^{1/2+s/(2P)}(1+\log X)^{2s}\right)
```

targets, using only $`O(\sqrt X)`$ choices of the smaller side. This is $o(X)$ when $`s\lt P`$. The [ledger](ledger.md#a-silent-cell) forces $`m=M+i`$ in the damaged case and $`s\le4c`$. By assumption every possible damaged rectangle has such a small count.

We must also exclude positive density from **pure sums with arbitrarily many fixed terms**, including a bounded exceptional piece. This uses the two length prefixes, as in the earlier [frame argument](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/result.md). Here a limit argument suffices.

Normalize each $b$-bit index by $`2^b`$, giving a binary fraction. Every sequence with $b$ tending to infinity has a subsequence of one of three kinds.

1. The first length tends to infinity. The fraction tends to one because of the initial run of ones.
2. The first payload is fixed and the second length tends to infinity. After a fixed prefix the digits tend to all ones.
3. Both payloads are fixed. Only the final string of ones grows.

Thus the possible limits form a countable set. In the blocks $`X=2^{Pn}`$ for positive integers $n$, each normalized accepted area $`F(j+2)/X`$ bounded by $`2^P+1`$ has, along a subsequence, limit zero or $`L^2(2^k\alpha)^P`$ for some fixed integer $k$ and one of these fractions $`\alpha`$. Indeed the index length minus $n$ is bounded above, so it can tend to minus infinity or be fixed at $k$ on that subsequence.

For any bounded number of such summands the same subsequence selection puts all limits of their normalized sums in a countable set. Bounded additive changes vanish. The set of actual subsequential limits in a bounded closed interval is closed, hence compact and of measure zero. Cover it by finitely many intervals of arbitrarily small total length. Eventually every normalized sum in the interval lies in that cover, since otherwise compactness gives a missed subsequential limit. Counting points of spacing $1/X$ gives $o(X)$ possible integers on $`[X,2^P X]`$. Summing these geometric blocks gives density zero, also within any fixed progression of positive density.

This applies to the fully passing case since $`a\le2D+1`$ bounds its number of squares and $`|N-cm|\le D`$ bounds $m-M$. It also applies to the [missing-cut case](geometry.md#missing-cuts-give-only-bounded-exceptions) with extra area at most 63,180. This proves the second test without any restriction on which valid frames the inner machine actually accepts.

## Consequences

**After the middle shift fails.** Let $`x=B+y`$ where $`0\le y\lt d`$. Set $`h=B-y=c-x-1`$, which is nonnegative by the [actual budget](result.md#why-there-is-room-for-the-required-number-of-squares). Then $`c-h=x+1`$, so $i=1$ is impossible in (1). Indeed $`R\ge1`$ would require $`s\ge2(c-h)`$, making $`v+s\gt x`$. With $i=0$ we need $`s\le x-h=2y\lt P`$. Thus almost every quotient at this $h$ fails, even though every scheduled index at offset $B$ passes. For $`x\lt B`$ the middle shift itself supplies infinitely many failures.

**A permanent obstruction within this layer for some clock constants.** If $d$ is odd and $`L\equiv1\pmod3`$, then $`t^d+2t\equiv0\pmod3`$ for all integers $t$. Every $F(t)$ is zero modulo nine, hence $`9\mid g`$. At $h=0$ the upper option $i=1$ is impossible for $`x\lt c`$. The possible residues of $`w^2+aw`$ modulo nine for the three shapes together are $`\{0,1,2,3,4,6,7,8\}`$. Take $`M\equiv5\pmod9`$. Each such progression modulo $g$ fails the second test's required representation even with unrestricted $s$. Hence almost all its orders fail at every tolerance considered here, including $D=2c-2$.

**A sufficient condition at the top.** For the other clock constants $`g\mid3L`$, by the [common divisor calculation](supply.md#small-primes-and-the-common-divisor). In these cases every interval of $`J=4+\lceil6\sqrt g\rceil`$ consecutive counts $s$ supplies every residue $`T\equiv sf_0+w^2\pmod g`$. If $g=L$, start at the first count and round the least nonnegative remaining residue down to a square. Add the difference to the count, using $`f_0\equiv1\pmod L`$. If $g=3L$, then $`3\nmid f_0`$ under the current hypotheses. Choose one of the first three counts so that the remaining residue is divisible by three. Round that residue down to the square of a multiple of three. The difference is a multiple of three at most $`6\sqrt g`$. Adding it to the count works because $`3(f_0-1)\equiv0\pmod g`$.

Thus $`B\ge s_0+J+2`$ suffices for all sufficiently large even orders to pass at $`x=c-1=2B`$. For $`h\le B`$ take $i=0$ and counts from $`s_0`$ through $2B-h$. For $`h\gt B`$ put $p=c-h$ and take $i=1$ and counts from $`\max(s_0,2p+2)`$ through $2B+p$. Each interval contains at least $J$ counts and avoids the isolate penalty. Use $a=0$ in (1). One may substitute any certified smaller covering length for $J$.

The hypothesis on $B$ in this last bound is **additional**. The parent fixes the compiler by formulas in the finite implementation data. The inequality $`L\gt4c`$ alone does not certify this covering bound. Neither conditional conclusion selects new machine constants. The exact tests and the unconditional middle range apply to the parent as given.
