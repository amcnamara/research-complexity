# Sharpness when each comparison has a reference

Use [the full host and observation model](decoder.md). The [two chain arguments](../l3-interfaces/restriction.md#why-a-change-is-forced) at `8d4425deedf43343a0c29b6b954e6a9be75ac714` fix a current physical word $y$. On the cone $`x\le y`$ they test equality to its observation. On $`x\ge y`$ they test inequality. For an actual observation these tests cost at most $`2s+P+1`$ gates separately by aggregating selected outputs. In this note **relax** to just the following two conditions.

1. The label is a monotone map on all raw words. It determines all required answers. Its height counts actual changes on physical chains as before.
2. For each reference $y$ there are size-$`P^8`$ monotone tests in $x$ for these two cone comparisons.

The exact order of the minimum height in this relaxation is $`\Theta(P/\log P)`$ under the same three lower inputs as [the two chain arguments](../l3-interfaces/restriction.md#scales-and-premises). The upper bound even has one joint pair of circuits of size $`O(P^7)`$ when all ports of the **reference** in both signs are supplied as parameters. The varying input $x$ occurs positively only. This does not supply one observation as required by the question.

## Down and up at all references

Let $`f(x)=[\tau\in\langle A_x\rangle]`$ be the [binary column extension](../l3-interfaces/columns.md#the-forced-vector). A coherent row sums to the target. A covering family of edge tables gives a linear form taking one on the target and zero on all enabled columns. Thus $f$ is a monotone extension, correct on both full closures. Write $w$ for weight and put

```math
 d=\lfloor 4\log_2 P\rfloor,\qquad
 L(x)=2\lfloor w(x)/d\rfloor+f(x).
```

Take unary thresholds of $L$ as **mathematical** labels. The parity decoder works. Height is at most $`\lfloor P/d\rfloor+1`$, by the count of bin crossings and the single possible rise of $f$. To implement cone comparisons, use the weight table first. On a descending cone require at least the bottom weight of the reference bin. If $`f(y)=0`$ that suffices for equality. Otherwise AND this guard with the following monotone test.

Draw uniform solutions $z$ to $`Az=\tau`$ supported on the enabled columns of $y$. For $`x\le y`$ in that bin, a true $`f(x)`$ leaves a nonempty affine space after imposing at most $`d-1`$ extra coordinate zeroes. A draw has probability at least $`2^{-d}`$ of witnessing $`f(x)`$. Test for some drawn support contained in $x$, by an OR of ANDs. A false value never passes. This is [the earlier downward argument](../l3-cert/shift.md#what-a-hard-step-costs-in-weight) at `038ef2040fb81a9752f2a1f5005bf0b9f6d09a6c`. Compare [the rank version](../l3-product/product.md#hitting-the-positive-solution-sets).

On an ascending cone accept if at or above the **next** bin. In this bin the inequality test is false when $`f(y)=1`$. For $`f(y)=0`$ draw uniform linear forms $\ell$ taking one on $\tau$ and annihilating all columns enabled at $y$. These exist by linear separation. For any larger $x$ in this bin with $`f(x)=0`$, at most $`d-1`$ additional equations still leave a nonempty affine space. A draw witnesses this with probability at least $`2^{-d}`$. Test by AND over forms of the OR of all enabled ports whose columns the form maps to one. A true value of $f$ passes all clauses. Combine this test with the next-bin guard by OR.

In each direction one list of $`3P2^d`$ independent random seeds works **for every** $`(y,x)`$ at once, with positive probability. Indeed each relevant pair has miss probability at most $`\exp(-3P)`$, and even twice $`4^P`$ times that is less than one. Fix successful seeds. From the reference rails compute both solution parameterizations and consistency indicators by elimination. There are $`O(P)`$ variables and equations. Reducing an augmented matrix through the pivots and retaining the free coefficients uses $`O(P^3)`$ gates with both polarities. Unused free indices may be ignored in independent uniform seeds of a common $`O(P)`$ length. Each seed then takes $`O(P^2)`$ gates by multiplying out the affine map and evaluating the forms on all columns. The support test uses terms $`(\neg z_i\lor x_i)`$ in each AND, and the dual test uses $`\ell(A_i)\land x_i`$ in each OR. Cost is $`O(P^3 2^d)`$ jointly, including the weight thresholds and the choice of guards by the reference rails. With $y$ already fixed a separate circuit needs only $`O(P^2 2^d)`$ gates.

The lower bound for this relaxation uses just one comparison per step. In the descending test a current positive forces equality to reject every negative below. In the ascending test a current negative forces inequality to accept every positive above. If the label stayed fixed on all fresh inputs with the current sign, the comparison would separate that hard test. Thus the same iteration and scale in [the restriction](../l3-interfaces/restriction.md#scales-and-premises) give $`\Omega(P/\log P)`$ changes on each sign, substituting the bound on one comparator for its gate count. The proof even permits the compatible pins and sublinear positive and negative probe budgets of that restriction. The upper construction needs no probes and works on every restriction of the full promise.

## What the reference leaves unpaid

For common unary outputs of $L$ the odd thresholds are precisely

```math
 [w(x)\ge (j+1)d]\lor\big([w(x)\ge jd]\land f(x)\big).
```

Thus one needs the bin value on **all** words of a given interval, or at least a correct separator there with both guards. The two parameterized circuits supply the value when a suitable comparable reference is fixed and available in both signs. Their specialization to $`y=x`$ would require the missing negative input rails. Agreement at one reference imposes no test on incomparable inputs. Neither the gate count of a common vector nor an implementation of these thresholds without that reference follows. A proof of linear height must use more than the two comparison guarantees, even if those guarantees come with joint circuits in the indicated sense.

For an actual common vector one can keep exponentially many labels at one physical level for very little height. On $`n=\Theta(P)`$ free ports of the [one-row face](decoder.md#near-the-largest-possible-decoder-cost), set $`u=\lfloor n/2\rfloor`$, and let $a$ count enabled free ports among these $n$. Report

```math
 [a\ge u+1]\lor([a\ge u]\land x_i),\qquad 1\le i\le n .
```

This costs $`O(P^2)`$, has height two and has $`\binom nu`$ incomparable labels at rank one of $`[a\ge u]+[a\ge u+1]`$. On the face append the deciding row OR to get sufficiency there. The decoder then needs no NOT at all. Gating on the face and masking a previous report as in [the decoder construction](decoder.md) gives a full sufficient observation with at most four additional changes. In contrast [the indispensable unary example](decoder.md) needs nearly $`8\log_2 P`$ decoder NOTs even though its face has cheap width-three rank. A bound on physical height or the number of levels alone cannot price that decoder.

Finally, the reviewed [width-seven selector](../l3-review-windows/review.md#application-with-the-graph-fixed) has **linear** actual transcript height. On the connected quotient of the bounded vertex groups choose a matching of linearly many crossing edges, as in [the matching test](../l3-window/limit.md#a-counting-inequality) at `40cdfd0e51d172679391ac8538b1ddabe8a2018e`. The degree is bounded and the number of groups linear. Start at the all-zero row. At just one end of each matching edge add the tuple differing only on that edge, one edge at a time. All words stay positive, and the list dimension of the touched group rises from zero to one, since all internal incidences still match. The other groups do not change. Hence the selected quotient $`\lfloor R/7\rfloor`$ of total rank $R$ changes linearly many times. Binary search emits precisely its digits as NOT inputs. This checks the scale for an allowed implementation. Nothing about the relaxed upper bound shortens this actual transcript.
