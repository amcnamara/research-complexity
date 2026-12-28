# Tolerance at the original scheduled order

BALANCE · [Realization](../../../../../../OBLIGATIONS.md) · candidate for independent review

**Every sufficiently large scheduled order admits deficit $c-1$. On a linearly padded complete slice, every witness within three votes is exact.** The first assertion includes rejections. The second extends the previous two-vote bound. Whether the first assertion is sharp as a uniform threshold remains open. Both proofs use the original machine, cell size, local tests and order.

## What changes at a given order

Use the [fixed universal clock](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) with its [layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). Write $`\mathrm{bin}(j)=1y`$ for a positive index, $U(y)$ for the universal acceptance bit, and put

```math
w(j)=(j+2)^d+2(j+2),\qquad K=w(j)^2,\qquad n=2cK,\qquad S=\{w(i)^2:\mathrm{bin}(i)=1z,\ U(z)=1\}.
```

The fixed exponent satisfies $`d\ge2`$. With $s$ letters in the product alphabet the [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) takes $`c=3+8(s+11)`$. For its sentence let $b$ count successful singleton choices on **one** simple undirected graph with maximum degree at most three on those $n$ vertices. All choices see the same edges. The shortfall is $`\delta=n/2-b`$. Tolerance $h$ means $`|2b-n|\le2h`$. Write $rS$ for sums of exactly $r$ members, allowing repetition.

By the [small-deficit law](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/squares.md), excess and shortfall one are impossible. Exact balance is possible precisely on acceptance. At $`2\le\delta\le c-2`$ there is a graph with that shortfall exactly when $`K\in\delta S\cup(\delta+1)S`$. These are structural premises about the original compiler on arbitrary graphs.

By [periodicity and the corner test](schedule.md), for every $`j\ge 2^q`$, with $q$ the number of outer control states, one can **attain** $`\delta=c-1`$. Consecutive blocks of immediately accepted indices cover the residues of every fixed period. The polynomial time map then covers every required time residue. A projected accepting walk supplies the row instructions on a blank square without heads. Only initialization fails at the corner, and one isolate votes. This sharpens the [general even-order bound](https://github.com/amcnamara/research-complexity/blob/d7797b5d7c0f32a83450ee869a32e83fdced2ed0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-original/result.md) of $`8c+2cP^2-1`$ for a control cycle length $P$ when the order is scheduled. It needs no special guess loop.

For a rejecting index in this range, put $`r_*=\min\{r\ge2:K\in rS\}`$, taking the empty minimum as infinity. The **least** tolerance has the exact expression

```math
h_{\min}(j)=\min\{c-1,\ \max\{2,r_*-1\}\}.
```

Indeed the first possible small deficit for a sum of length $r$ is $`\max\{2,r-1\}`$ when that number is at most $c-2$. The corner gives the remaining bound. For an accepting index the minimum is zero. In particular proving a gap right below $c-1$ at a rejection requires excluding all lengths from two through $c-1$.

## A complete slice protected through three votes

Take the [two-precision conditions](four.md#target) on a valid frame. The [arithmetic proof](four.md) excludes sums of two through four areas even if the competing frames need only be syntactically valid. It treats the case where small terms disappear in the leading powers. For three survivors and one discarded term, parity identifies the unique survivor of least valuation. A second rounding forces a comparison between two changes of powers. Their binary scales would require a divisibility relation ruled out by the target description.

The [earlier criterion](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/result.md) used just a long deadline to exclude two and three summands. Here the wrapper, the machine description and the even deadline are extra restrictions. On this slice, since $`3\le c-2`$, the small-deficit law gives

```math
\{\Gamma\text{ at }n: |2b(\Gamma)-n|\le6\}=\{\Gamma\text{ at }n: 2b(\Gamma)=n\}.
```

These sets are nonempty precisely for $U(y)=1$. Thus large rejections on the slice have minimum tolerance between four and $c-1$ inclusive. There are infinitely many, for example by applying the following reduction to a decider that always rejects.

## Obtaining the required fields

Use $`u(v)=1^v0`$ and $`f(z)=u(|z|)z`$. For any binary language in $`\mathrm{NE}`$, fix a normalized inner decider that reads

```math
x=01f(z)0^\ell,\qquad \ell\ge1,
```

checks this syntax and runs the source decider on $z$. It rejects malformed inputs. Its code is independent of $\ell$ and its time on every branch is at most $`2^{J(m+1)}`$ for a fixed integer $`J\ge1`$ and $`m=|x|`$. This uses the ordinary machine normalization of CLOCK. Only the **input** of the existing universal test is being chosen.

Use the constants $`p=2d`$ and $B$ of [the arithmetic proof](four.md#target). Choose an even inner state count $Q$ by adding an unused state before the accepting halt and adjusting its references if needed. Take a fixed tape count $k_0$. We can enlarge the declared alphabet size $r$ with unused symbols without changing any row. In the notation

```math
e=\alpha u(r)\beta,\qquad \alpha=u(Q)u(k_0),\qquad h=|\alpha|,\qquad b_0=|\beta|,\qquad E=h+r+1+b_0
```

both outside strings stay fixed. With $`\mathrm{val}`$ denoting binary value, the target machine prefix plus one equals $`C_e=2^{2E+2}-2^{E+1}+\mathrm{val}(e)+1`$. Hence

```math
C_e\equiv 2+\mathrm{val}(\beta)-2^{b_0+1}+\left(\mathrm{val}(\alpha)+1-2^{h+1}\right)2^{r+1+b_0}\pmod 3 .
```

Since $`\mathrm{val}(\alpha)=2^h-2^{k_0+1}-2`$, the coefficient in parentheses is $`-2^h-2^{k_0+1}-1\equiv-1\pmod3`$ by parity of $Q$. Consecutive choices of $r$ give distinct residues. Choose one with $`3\nmid C_e`$. Increasing that choice by two preserves this property and increases $2E+1$ by four. Since $`2p-1\ge7`$, at most one of these latter two lengths violates $`2p-1\nmid 2E+1`$. Thus four consecutive alphabet sizes starting at or above both the original size and $4p$ suffice. They also ensure $`2^{E+1}\ge16p`$.

Let $`D=2E+2`$ and $`T(s)=2(ps+B)`$ as in the precision calculation. Choose a constant $`\ell\ge1`$ large enough that even the empty word $z$ gives $`m\ge T^{[7]}(D)`$. For $`N=D+2m+1`$ choose the least positive even integer $a$ satisfying

```math
a\ge\max\{J(m+1),T^{[13]}(N)-N\}.
```

Use $`\mathrm{bin}(j)=1f(e)f(x)1^a`$. This word meets all the conditions and the allowance covers every branch. The new description and padding have no effect on the answer on $z$.

## Price and comparison

Here $`m=2|z|+3+\ell`$. The seven and thirteen iterates are of a fixed affine map. The constants can be very large, but $`L=N+a=O(|z|+1)`$ and $`\log_2 n=pL+O(1)`$. There is one polynomial-time many-one query of linear binary length at **exactly** $`2c\,w(j)^2`$. No change of order or extra witness is used.

Define the slice by the numerical and syntactic conditions in [the target specification](four.md#target), without testing acceptance. Given a binary order one can recover the only possible index by monotonicity and binary search up to $n$, check exact equality, parse the fields and verify these conditions in polynomial time in the bit length. The language of qualifying orders on the slice belongs to $`\mathrm{NE}`$ by guessing an adjacency table, checking the graph and evaluating the fixed sentence for every marking in polynomial time in the numerical order. Thus this restricted binary language is $`\mathrm{NE}`$-complete. This does not give a unary algorithm or separate complexity classes.

For each fixed tolerance from zero through three this also gives the same binary hardness for the unrestricted language, since the reductions always land on the slice. Its unary version is in polynomial time exactly if $`\mathrm{E}=\mathrm{NE}`$. Indeed a unary polynomial bound gives deterministic single exponential time in the binary length, preserved by the linear output bound. Conversely the graph test on binary orders belongs to $`\mathrm{NE}`$ even without the slice test. At tolerance $c-1$, the language **restricted to scheduled orders** can be decided in polynomial time in binary by recognizing the schedule and handling finitely many exceptions.

For the easy all-sides square control, a single square always suffices at the scheduled orders. At $`j\equiv-2\pmod5`$ the side is divisible by five. Writing $`v=w(j)/5`$ gives the two-square witness $`(3v)^2+(4v)^2=w(j)^2`$ as well, hence also a two-vote deficit by the same counting law in that control. Availability of the sides is essential. The [actual frames](four.md) forbid such a sum on the slice.

[Evidence and remaining premise](evidence.md) specifies what is missing for tolerance $c-2$, the sources and the verification boundary.
