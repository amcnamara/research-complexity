# The cost of updating two derivatives across one wall

**Author proof for [signed](../../../../../../OBLIGATIONS.md).** This tests [(19) in the opening result](../ir-eliminate/result.md#a-second-rule-when-signs-conflict) at `e1919659d1befee4672c0a21efc15b8715b75c21`. All computations are finite and acyclic. Linear operations, raw skips, signs, depth, real coefficients and sharing are unrestricted. Charge each physical binary maximum once. Dividing the computation on a positive multiple of the input by that multiple and taking its limit at infinity deletes all biases and any bounded absolute error on the whole space. We use the resulting homogeneous exact model.

## A supplied parent and its three derivatives

Write $`p_j(x)`$ for the singles and distinct unordered products of a binary word and $`h_j`$ for the maximum of $`w\cdot p_j(x)`$ over words at all real prices $w$. Take $m=n+3$, $`2\le r\le n`$, and put

```math
 N=2^n,\qquad L=2^r,\qquad B=N/L,\qquad d=L-2.
```

Split the labels into $n$ retained bits and three bits $z$. Use the face consisting of the convex hull of all words with at most one bit of $z$ on. Its relatively open normal cone consists precisely of prices supported on the three pairs within $z$, all strictly negative. Indeed the empty word, singletons and allowed pairs all tie. Each forbidden pair alone must lose. Conversely these conditions suffice. Drop the three bits and all incident pairs. This one coordinate map $P$ takes the face onto the whole child polytope. In every derivative use $`P^\top u`$ for the **same arbitrary** child price $u$.

Let $t$ be the first pair price within $z$ minus the second, in a fixed order. For each fixed assignment of $z$, divide the retained words into $B$ blocks according to their first $n-r$ bits, called the tag. Within each block the payload consists of a bit and a tail of $r-1$ bits. Use the actual full word scores. The two empty-tail scores are $`a,b`$ in bit order. Denote the other scores by $`s_1,\ldots,s_d`$. Order the nonempty tails by decreasing size, resolving ties arbitrarily, and for each tail take bit zero then bit one. Use this same order throughout. The construction and price counts below work for any order. The [scalar lower bound](span.md) uses the specified order for simultaneous tests in different blocks.

Write $`[x]_+=\max(x,0)`$ and $v=b-a$. Compute $`T=[t]_+`$ once in the entire circuit. Use $`T-t=[-t]_+`$ for free. Within each block start at a movable score and run one chain of binary maxima. Close it with two more positive parts.

```math
\begin{aligned}
 p&=a+[t+v]_+-T,\quad R_0=p,\quad R_i=\max(R_{i-1},s_i),\\[0pt]
 U&=[b-R_d-T]_+,\qquad W=[a-R_d-(T-t)]_+,\\[0pt]
 H&=R_d+U+W=\max(a,b,s_1,\ldots,s_d). \qquad (20)
\end{aligned}
```

For $`t\ge0`$, the start lies between $b$ and $`\max(a,b)`$, so $U=0$ and $W$ restores $a$ if needed. For $`t\le0`$, the start lies between $a$ and $`\max(a,b)`$, so $W=0$ and $U$ restores $b$ if needed. This proves (20) on every price, including the entire wall. [Wall.lean](Wall.lean) proves the real identity after subtracting $a$ and taking the maximum of the remaining scores relative to $a$.

Within a fixed $z$ use the binary tree of tag prefixes to combine the $B$ answers. Finally take a running maximum of the eight answers, first the four assignments with at most one bit on, then the other four. This gives $`h_m`$ globally. All eight assignments compete on the original price space. For example each individual word can win uniquely by singleton prices.

At any center in the cone, scores within each fixed $z$ coincide. All running maxima within payloads and tags are tied. Among the final seven gates only the last four are strict. The two relatively open regions $`t\lt0`$ and $`t\gt0`$ are actual adjacent ternary cells there. On both, $T$ and the $8B$ start hinges are strict and reverse signs. For $`t\lt0`$ precisely $W$ is strict among the two closers in each block. For $`t\gt0`$ precisely $U$ is strict. At $t=0$ both are tied.

Denote the strict sets on either side by $`I_-,I_+`$ and at the wall by $`I_0`$. Counting the one shared control, $d+3$ gates per block, tag trees and final chain gives

```math
\begin{aligned}
 M&=1+8\big(B(d+3)+B-1\big)+7=8N+16B,\\[0pt]
 |I_0|&=4,\qquad |I_-|=|I_+|=16B+5,\qquad |I_-\cup I_+|=24B+5. \qquad (21)
\end{aligned}
```

From here on the score letters refer to the retained word scores at $u$. They are the same for each assignment of $z$. Write

```math
 A_i=\max(a,s_1,\ldots,s_i),\quad
 B_i=\max(b,s_1,\ldots,s_i),\quad
 C_i=\max(a,b,s_1,\ldots,s_i),\qquad 0\le i\le d.
```

In particular $`A_0=a,B_0=b`$ and $`C_d`$ is the child block maximum. The following are derivatives of the actual shared wires, with the start at index zero included.

| Center | $`R_i`$ | $U$ | $W$ | $H$ |
|---|---|---|---|---|
| $`t\lt0`$ | $`A_i`$ | $`C_d-A_d`$ | $0$ | $`C_d`$ |
| $`t\gt0`$ | $`B_i`$ | $0$ | $`C_d-B_d`$ | $`C_d`$ |
| $t=0$ | $`C_i`$ | $0$ | $0$ | $`C_d`$ |

Indeed the perturbation has zero $t$ coordinate. At a strict gate pass the winning derivative and at a tie take their maximum. At the wall the start is already the larger of the two anchor derivatives. This proves equality on the whole price space, including all further ties. Even a wall direction with an arbitrary additional normal component leaves the winning block maxima unchanged by (20), up to the score shifts of the fixed assignments. Our span tests use exactly $`P^\top u`$.

All tag trees now agree as functions. All four winning assignments give the same scalar $`h_n(u)`$, with the other four discarded by the strict substitutions. Keep just one complete tree. On either side its block needs $d$ prefix steps and one closer. At the wall it needs the start and $d$ prefix steps. Each costs

```math
                      B(d+1)+B-1=N-1.                              \qquad (22)
```

Thus one legal child already saves $`M-(N-1)`$. In particular the example does **not** block (2) on this supplied parent. The question is whether the **additional** $B$ exclusive strict gates in the same retained tree can now pay for any further saving by combining the derivatives. Charging all $8B$ after throwing away seven trees would double count.

## An exact price for simultaneous changes

Take the vector space of scalar functions of $u$ modulo raw linear forms. All dimensions below are over the reals. One new binary maximum increases the dimension of the readings available by at most one. This holds under arbitrary signed mixing, unlimited use of old readings and complete redesign.

The functions $`A_i,B_i`$ for $`1\le i\le d`$, $`C_i`$ for $`0\le i\le d`$ in each block, and the internal tag-tree maxima are independent in this quotient. See the [pair tests](span.md#independence). In particular the two open cells together have dimension

```math
               B(2d+1)+(B-1)=2N-2B-1.                              \qquad (23)
```

All their readings are in this span. Conversely the starts, prefix increments, block output and tree recover all the displayed functions except $`C_i`$ for $`i\lt d`$, which only the wall needs. Each single side has dimension $N-1$.

Consequently, with one side available, the minimum **additional** cost of providing the changes of all readings is exactly

```math
                         N-2B=Bd.                                   \qquad (24)
```

The lower bound follows by adding the changes back to recover both sides, or directly by (23) modulo the first side. For equality compute just the other $d$ prefix maxima in each block. Use the existing $`C_d`$ to recover the second closer by subtraction and reuse all tag answers. Thus the exact cost already credits the scalar reconvergence of every block and every later branch. It exceeds $B$ even for $r=2$. Computing both sides from scratch costs exactly (23). Adding all wall readings costs another $Bd$ since $`C_0,\ldots,C_{d-1}`$ take exactly $d$ more maxima per block.

For [(19)](../ir-eliminate/result.md#a-second-rule-when-signs-conflict) itself take any signed weights $`\lambda,\mu`$ on the two sides with $`\lambda+\mu=1`$ and $`\lambda\mu\ne0`$. Even if only the retained tree's **mixed** readings are requested, their dimension per block is $d+2$. Up to raw forms and invertible linear changes these readings are

```math
 \lambda A_i+\mu B_i\quad(1\le i\le d),\qquad
 C_d-A_d,\qquad C_d-B_d.
```

The terms with $`i\lt d`$ are independent by their own coefficients. In a relation the coefficient $c$ at $i=d$ would force the last two coefficients to be $`c\lambda,c\mu`$. Their sum is $c$, which must vanish by the $`C_d`$ coefficient. The tree adds $B-1$ dimensions. The mixed graph therefore needs at least $N+B-1$ maxima, regardless of the order or the auxiliary algorithm. A weight zero just gives one side.

This vector price alone cannot constrain a redesign that discards the internal answers. [The scalar proof](span.md) handles precisely that objection for the entire joint span, including the wall. The unrestricted optimum remains open.
