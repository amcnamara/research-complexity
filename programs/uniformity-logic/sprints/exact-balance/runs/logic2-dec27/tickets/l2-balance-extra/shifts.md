# What if the remainder changes too?

At the [proposed remainder](pair.md) the very next vote lets every input through. Here is a finite test for **all** remainders with the same extra accepted area. This extension uses the parent's [mixed-sums lemma](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/supply.md). The main completeness proof in [pair.md](pair.md) is independent of that lemma.

## Test for a detecting remainder

Let $`c=2B+1`$ and $`D=c-1+x`$ with $`B\le x\lt c`$. Compare two families on the same padded inputs. Use $t=1$ for the original and $t=2$ for the one with the extra area $R$. Write

```math
M_t=K_j+(t-1)R,\qquad N=cM_t+h,\quad 0\le h\lt c,\quad p=c-h .
```

In this note $p$ counts the half-order units to the next cell multiple. Use $`f_0=(1-L)^2`$ and $`g=\gcd_{z\in\mathbb Z}((1+L(z^d+2z-1))^2-f_0)`$ as in the parent. Every $`K_j`$ and $R$ have residue $`f_0`$ modulo $g$. For a given remainder, use these two rules.

1. If $`h+t\lt x+2`$, every index passes. With $t=1$ this is the parent's headless square. For $t=2$ use that square plus the genuine extra square. At positive $h$ use one isolate and a path on $2h+1$ vertices, giving shortfall $c+h$. At $h=0$ use two nonvoting isolates, giving $`c+1\le D`$.
2. Otherwise call it a **hit** if for some nonnegative integers $s,a,w$ one has

```math
a\le2,\qquad 2p\le s,\qquad s+[a=2]+[s=2p+1]\le x+p,\qquad sf_0+w^2+aw\equiv tf_0+1\pmod g . \qquad (1)
```

A hit implies that all sufficiently large indices pass. With no hit the answer equals the encoded acceptance bit on **every** input satisfying the padding in [collision.md](collision.md). Thus a remainder still reading the bit gives the same unrestricted binary completeness conclusion. Testing (1) uses only finite constants. Bound $`s\le x+p`$, take $w$ modulo $g$, and use polynomial values through degree $2d$ to compute $g$ by finite differences.

### Why the test is exact on the two families

For $t=1$ this is [the previous criterion](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/result.md#finite-test-in-the-upper-part-of-the-layer). Consider $t=2$ with $`h\ge x`$. Genuine acceptance suffices by using both true squares, one isolate and a path on $2h+1$ vertices, giving shortfall $`h+1\le c\le D`$.

If all checked cells pass, the [count bound](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md#counting-before-using-geometry) gives $`|N-cm|\le D`$ and fewer than $L$ corners. This excludes $`m\le M_2-1`$ since $`c+h\gt D`$, and excludes $`m\ge M_2+3`$. Residue modulo $L$ forces two, three or four corners at the remaining counts.

* At $`m=M_2`$, the [pair exclusion](collision.md) forces the desired acceptance as in [the main proof](pair.md).
* At $`m=M_2+1`$, the unused vertex count is $3-2p$, possible only for $p=1$. This case always has a hit, proved below independently of any three-term collision.
* At $`m=M_2+2`$, the unused count is $`4+2h-4c\lt1`$.

With a silent cell, $`|N-cm|\le x`$. At $`m=M_2`$ this requires $h=x$ and the exact silent alternatives in [pair.md](pair.md) still apply since the missing-vote allowance after paying $h$ is exactly $c-1$. Neither the bare damaged rectangle nor the bounded orbit is possible.

At $`m=M_2+1`$, one needs $`p\le x`$ and at least $2p+1$ corners. A damaged orbit without both cut families has area $`1\le H\le63180`$ and no corner. The genuine squares would then supply all $q$ corners, so $`H+q\equiv3\pmod L`$. But $`4\le H+q\le63180+x+p+1\lt L`$ by the ledger and the actual cell budget. Thus the damage is in one rectangle. With $s$ genuine squares, $`s+1-2p`$ vertices are left. This must be positive, and exactly two force the loss of the isolate vote. The damaged tail costs at least $`c-1+[a=2]`$ for side difference $a$. Consequently (1) is necessary for this alternative.

Conversely if (1) holds with $`s\ge s_0=2000d\,4^d`$, apply the [sum lemma](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/supply.md) to $`M_t+1`$. It supplies $s$ true areas and one arbitrarily large rectangle of the required shape for every sufficiently large index. By the [shape constructions](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md#realizing-the-large-shapes) the displayed minimum loss is attained. Add one isolate if one vertex remains, two if two remain, and otherwise one isolate and a path on the rest. The shortfall is exactly $`c-1-p+s+[a=2]+[s=2p+1]`$ at order $2N$. These witnesses use no information about the target bit. For $`2p\ge s_0`$ every hit already has the required count. The next calculation covers all $`2p\lt s_0`$, including $p=1$.

### A common ceiling on both families

Use the actual counter width $k$ and $`\eta=2k+1`$, so $`L=(2^{k/2+1})^2+\eta`$ and $`B\ge1000(s_0+\eta+1)`$ by the [parent budget](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/result.md#why-there-is-room-for-the-required-number-of-squares). For either $t$ choose

```math
s=t+1+\eta r^2,\qquad Z=\max\{s_0+3,2p+2\}.
```

For $a=0$ the congruence in (1) then asks for a square with residue $`1-(1+\eta r^2)f_0`$ modulo $g$, independent of $t$. This is exactly the parent's square construction. Modulo $L$ take the argument $`2^{k/2+1}r`$. For $`L\equiv1\pmod3`$ take it also equal to one modulo nine. For $`L\equiv2\pmod3`$ take $r$ and the argument divisible by three. When $`3\mid L`$ take $r$ prime to three and adjust the argument by a multiple of $L$ to lift the square modulo $3L$. These work because $`g\mid9L`$, with $`g\mid3L`$ in the latter two cases.

Starting with the least positive $r$ for $`s\ge Z`$ costs at most two more increments to meet the restriction. Hence

```math
Z\le s\le Z+6\sqrt{\eta(Z-t-1)}+9\eta .
```

If $`Z=s_0+3`$ this is at most $`B\le x+p`$, so the small-count issue disappears. In general let

```math
Y=\lceil3\sqrt{\eta c}\rceil+5\eta+2 .
```

The budget gives $`Y\le B`$ using $`c\le3B`$ and $`1000(\eta+1)\le B`$. For $`x\ge B+Y`$ and any remainder in rule 2, $`p\le c-x\le B+1-Y`$. When $Z=2p+2$ we have $`Z-t-1\le c`$ and

```math
x+p-Z=x-p-2\ge2Y-3\ge6\sqrt{\eta c}+9\eta .
```

The chosen $s$ is again admissible, with no two-isolate penalty. This proves that **both families at all their remainders eventually pass** for $`x\ge B+Y`$. The conclusion is uniform over this finite set of remainders. It says nothing about arbitrary even orders outside their union.

## Exactly one vote later

At $`x=h=B+1`$ for $t=2$ we have $p=B$. Only $s=c-1$ works in (1). Indeed $s=c$ would leave two spare vertices and exceed the budget by at least one. All three shapes are affordable at $s=c-1$. Thus the test at the next higher remainder consists solely of

```math
w^2+aw\equiv1+(3-c)f_0\pmod g,\qquad a\in\{0,1,2\} .
```

If none of these residues is attained, this new remainder preserves completeness for one more vote. If one is attained, that remainder passes every sufficiently large input. The parent specifies $c,L$ by formulas using the finite implementation data. The test does not select alternative constants. At the **original** remainder $B$ the next vote always suffices by [direct construction](pair.md#assembly-including-the-first-false-positive).

## Comparing the best remainders

Let $`C_t(x)`$ assert that every remainder in family $t$ passes all sufficiently large indices. Equivalently, all remainders in rule 2 have hits. For $`B+2\le x\lt c`$,

```math
C_1(x-1)\ \Longrightarrow\ C_2(x)\ \Longrightarrow\ C_1(x).
```

For the first implication take $`h\ge x`$ and use a hit in family one at $x-1$ with the same $p$. Increase $s$ by one to keep the area congruence. If the new count is $2p+1$, the penalty is covered because $`x-p\ge3`$. Otherwise the extra vote covers the extra summand. For the second implication take $`h\gt x`$ in family one and use family two at $h-1$ with $p+1$. Reduce its count by one, again retaining the congruence. The new count is at least $2p+1$, and the same margin covers the penalty if it is exactly $2p+1$.

Thus if all original shifts have become eventually positive by some $`x\ge B+1`$, adding this one constant area cannot preserve a detecting remainder beyond that $x$. In the boundary case $x=B$ the two higher levels require separate care. [Shifts.lean](Shifts.lean) verifies both implications for the finite hit tests and the special count for $x=h=B+1$. Their interpretation as eventual decisions uses the sum lemma. No part of this comparison bounds reductions using a different order family.
