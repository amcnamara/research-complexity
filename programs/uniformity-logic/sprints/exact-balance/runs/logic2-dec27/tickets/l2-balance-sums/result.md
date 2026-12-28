# A long deadline isolates the original scheduled size

BALANCE · [Realization](../../../../../../OBLIGATIONS.md) · candidate for independent review

**On a complete slice of the original CLOCK layout, tolerance two changes no answer.** In fact, on that slice every qualifying graph already balances exactly. The cost is a large fixed linear factor in the length of the binary index. The formula, transition table, timer exponent and size map stay fixed.

## Criterion

Use [the actual encoding](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) and its [layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). Write $`f(v)=1^{|v|}0v`$. Take any valid machine description $e$, any binary input $x$ and any deadline exponent $`a\ge0`$. Define

```math
y=f(e)f(x)1^a,\qquad \mathrm{bin}(j)=1y,\qquad w(j)=(j+2)^d+2(j+2),\qquad n=2c\,w(j)^2.
```

Here $U(y)$ accepts if the indicated machine can accept within $2^a$ transitions, including the initial and deadline configurations. Let $`E=|e|`$, $`m=|x|`$ and $`L=|\mathrm{bin}(j)|`$. The fixed clock has $`d\ge2`$. Use $p=2d$ for the degree of the area polynomial, independently of the simulator's time-bound notation. Set $`C=(p+8)2^{p-1}`$ and take the least integer $B$ with $`2^B>4(C+p)`$. Compute

```math
t_0=2E+2m+3,\qquad t_{r+1}=2(pt_r+B)\quad(0\le r\lt10).
```

The sufficient condition is **$`L=t_0+a\ge t_{10}`$**. For such an input, with $S$ the set of areas $`w(i)^2`$ of actual accepted indices, the conclusion is

```math
w(j)^2\notin (2S\cup 3S).
```

Consequently

```math
\left(\exists \Gamma\text{ at }n:\ |2b-n|\le4\right)\iff \left(\exists \Gamma\text{ at }n:\ 2b=n\right)\iff U(y)=1 .
```

Sums allow repetition. Each existential quantifier asks for one simple undirected graph of maximum degree three. The same graph is used for all singleton choices in the original one-isolate sentence. The two displayed graph tests have identical witnesses under this condition.

## Why the three positions per summand suffice

Suppose a sum of two or three accepted areas equals the target area. By positivity and strict increase of $w$, every summand index $i$ is smaller than $j$. The proof uses just its valid two-frame syntax. This includes initial acceptances, arbitrary short deadlines and empty inner words. No lower bound on the running time of a summand is imposed.

Write $H=j+1$ and $h=i+1$. The area is $`F(h)=((h+1)^d+2(h+1))^2`$. Every index is read in $L$ columns with padding zeros on the left. For one summand with description length $e'$, input length $m'$ and deadline exponent $a'$, mark three positions, measured as numbers of columns already consumed,

```math
b_0=L-|\mathrm{bin}(i)|,\qquad b_1=b_0+2e'+2,\qquad b_2=b_1+2m'+1=L-a'.
```

They mark the start of the numeral, the end of the machine frame and the end of the input frame. There are at most nine marks over the entire sum. Some interval $`(t_r,t_{r+1}]`$ is empty. Put $t=t_r$ and $G=pt+B$. Thus $`2G\le L`$ and every mark is either at most $t$ or strictly larger than $2G$. A mark equal to $2G$ would obstruct this choice.

Put $`X=2^L`$, $`Q=2^{L-t}`$, $`S_0=2^{L-G}`$ and $`Z=2^{G-t}`$. Because $`t\ge t_0`$, the target's trailing $a$ ones ensure $`Q\mid H`$. Apply the following rule to **each** summand, using its own marks.

| Last mark at most $t$ | Rounded height $u$ | Reason |
|---|---|---|
| None | $0$ | $`h\le2^{L-b_0}\le S_0`$ |
| $b_0$ | $`2^{L-b_0}`$ | Complete the numeral with ones, then add one |
| $b_1$ | $`(P+1)2^{L-b_1}`$ | $P$ is the numerical value of the prefix through the machine frame. Complete the remainder with ones, then add one |
| $b_2$ | $h$ | The remaining bits already are ones |

Every $u$ is a multiple of $Q$ between zero and $X$. In the last row this uses $`a'=L-b_2`$, with no assumption that $a'$ equals the target deadline. In the two middle rows the first zero replaced is the length delimiter. Its column $z$, numbered from one on the left, satisfies

```math
2z=b_0+b_1+2\quad\text{or}\quad 2z=b_1+b_2+1 .
```

In either case the earlier mark is at most $t$ and the next mark is above $2G$. Hence $`z\ge G+1`$. Also $`2z\le t+L+2`$, so $`L-z\ge G-t`$ by $`2G\le L`$ and $`t\ge2`$. Replacing this zero and every later zero by one gives

```math
Z\le2^{L-z}\le u-h\lt 2^{L-z+1}\le S_0 .
```

Finally **no rounded height equals the target**. A dropped term is zero and an exact term is smaller by assumption. With $`b_0>0`$ even the largest possible completion gives $`u\le2^{L-1}\lt H`$. With no leading padding, completing the whole numeral would make $u-1$ all ones, which cannot encode either frame. Completing after the machine frame leaves its length delimiter and payload intact. A target equal to $u-1$ would parse exactly that first frame and have only ones left. It would lack the required second zero, even for an empty input.

These are all hypotheses of the [integer separation lemma](separation.md), with an absent third slot filled by zeros. The lemma forces an exact equality of the rounded leading powers. One positive power is excluded by the delimiter argument and two by Fermat's Last Theorem. For three, a proper rounding loses too much area, while three exact heights give too much area from the lower terms of $F$. This proves the claimed exclusion.

## Consequence for the same graph order

The [small-deficit law](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/squares.md) applies to the original one-isolate product compiler. At $`n=2cK`$ an excess and a one-vote deficit are impossible. A two-vote deficit is possible exactly for $`K\in2S\cup3S`$. Here $c$ is fixed and $`2\le c-2`$. Thus with $`K=w(j)^2`$ and the stated deadline, every graph within tolerance two has zero deficit. Exact balance is equivalent to $`K\in S`$ and hence to the specified acceptance by injectivity. The arithmetic proof is independent of graph parsing. The graph conclusion uses this structural law in addition to exact spectral correctness.

## Cost and completeness

Define the slice to contain precisely these positive orders from valid frames satisfying the criterion. It is recognizable in polynomial time on canonical binary orders. For a given order use monotonicity and binary search over $`1\le j\le n`$ to recover its unique possible index, check exact numerical equality, parse the fields and check the length inequality. This uses $`O(\log(n+1))`$ evaluations at fixed degree on $`O(\log(n+1))`$ bits, plus polynomial parsing time. No test of $U$ is needed to recognize the slice.

For any language in $`\mathrm{NE}`$ fix a normalized decider with description $e$ and all paths bounded by $`2^{K(m+1)}`$. On $x$ choose

```math
a=\max\{K(m+1),\,t_{10}-t_0\}.
```

All branches already halt within the smaller required budget $`2^{K(m+1)}`$, so increasing the allowance preserves both answers. Ten iterations of a fixed affine function give $`L=O(m+1)`$. This output uses the **same** map $`2c\,w(j)^2`$ at the resulting index for both tests. Fixed-degree binary arithmetic costs polynomial time with linear output length. There is one many-one query. Membership in $`\mathrm{NE}`$ follows from the slice test and guessing one adjacency table, checking degree and evaluating the fixed sentence at every singleton in time polynomial in the numerical order. Thus the binary tolerance-two language restricted to this slice is $`\mathrm{NE}`$-complete under the stated compiler premises.

This gives infinitely many isolated valid rejections, for instance a two-state dead start on the empty word with all sufficiently large deadlines. Whether other valid rejections acquire a two-vote witness at arbitrarily large indices **outside** this slice remains open here. The result supplies no unrestricted unary decision algorithm or class separation. [Checks and scope](evidence.md) include a modular obstruction and the all-times comparison.
