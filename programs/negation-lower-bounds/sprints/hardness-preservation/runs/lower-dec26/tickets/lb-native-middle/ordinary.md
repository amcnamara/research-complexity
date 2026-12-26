# Zero middle increase and ordinary native size

There is an exact decision about trying to remove the extra unit in [the selector experiment](switch.md) **for unrestricted mixtures**. Use the established logical permanent lower bound as in [the source size calculation](unit.md#sharpness-with-just-two-projections). The following two assertions are equivalent.

1. Native HALF-CLIQUE has nonuniform polynomial-size ordinary Boolean circuits at all sufficiently large orders.
2. For some fixed $`A\gt0,J\ge1,\beta\gt0`$, every sufficiently large four-law experiment of the question, at price $`\lfloor N^A\rfloor`$ and tolerance $`N^{-J}`$, satisfies
```math
\mathbb E|P_2|-\mathbb E|Q_1|\ge\beta . \qquad (15)
```

Statement 2 is still equivalent if required only when all four laws are on single weights and both forward gains are equal. These statements concern **the middle increment alone**. No conclusion about ordinary size follows from the logarithmic lower bound on the sum of three increments in [the main equivalence](gain.md) by this argument.

From 1 use [the signed distinction inequality (12)](unit.md#testing-a-signed-distinction-through-positive-gates), with $F$ computing the native predicate and $A$ large enough. Already $`J=1`$ gives (15) for any fixed $`\beta\lt1/4`$ eventually. We prove the other direction by showing how an equal-weight middle comparison on an independent native board can occur **between** two individually hard matching comparisons, while preserving the two middle laws exactly in designated coordinates.

## Two inputs for the construction

Fix the proposed exponents $`A,J`$ of 2. Start with an auxiliary graph $C$ of order $t$ and set $`p=\lceil t/2\rceil`$, $`n=\binom t2`$. Use the cubic matching host on $`m=180t^2+9t`$ flags constructed from the full bipartite board of side $t$ as in [the source size calculation](unit.md#sharpness-with-just-two-projections). Write $`h=m/3`$ and $g$ for its matching bit. Put
```math
v=8(m+t^2+2),\qquad k=v/2,\qquad N=\binom v2,\qquad s=\lfloor N^A\rfloor,\qquad\epsilon=N^{-J}.
```
These choices make $s$ and $`1/\epsilon`$ polynomial in $t$. The same argument as for (14) gives, for all sufficiently large $t$, laws $`Y,Z`$ for $g$ of respective weights $a$ and $`a+d`$, $`d\ge0`$, with $`\Delta_s(Y,Z)\le\epsilon`$. Here use just the original hard pair, raising the tested price to at least $`2m^2`$ to ensure the order of weights. The fixed repair construction is unnecessary.

Suppose 1 fails. There are arbitrarily large such $t$ at which we also have laws $`C_0,C_1`$ on respectively native **no, yes** graphs at order $t$, of one common weight, with
```math
\Delta_s(C_0,C_1)\le\epsilon . \qquad (16)
```
Otherwise [the finite voting argument (11)](gain.md#recovering-positive-separators) applied in this direction at each weight gives a positive circuit accepting every no and rejecting every yes at that weight. Its size is polynomial in $t$ at one fixed degree. Use an ordinary weight selector to choose the appropriate output and complement it. All $`n+1`$ circuits and the selector together have polynomial size and compute native HALF-CLIQUE. This contradicts failure of 1. No hardness at an arbitrarily specified length has been inferred. The matching pair exists at **all** large orders used for this comparison.

## The native graph

Build a positive edge substitution realizing the following function on two matching blocks and the auxiliary graph $C$. The required function is
```math
g(x_1)\lor\big(\mathrm{HC}_t(C)\land g(x_2)\big). \qquad (17)
```
Each matching block uses a selector and $m$ compatible leaves as in [the wire control](wires.md), without its fillers. Its clique cap is $`h+1`$, attained precisely on a passing input.

* On side one join the first matching block completely to a clique of $p$ new vertices.
* On side two join the second matching block completely to a graph of $p$ independent parts, with one vertex per original vertex of $C$ in each part. Between different parts put zero for equal names. For unequal names use the corresponding edge of $C$. This is the [standard multicolored clique construction](https://simons.berkeley.edu/sites/default/files/docs/3668/marx-simons2.pdf#page=11). Its cap is $p$, attained precisely by a transversal naming a $p$-clique. Each old edge appears exactly $`p(p-1)`$ times, once for each choice of distinct parts for its two fixed endpoints.
* Forbid every pair between the sides. Put $`b=k-h-1-p`$ shared fillers completely joined to this graph and each other, and isolate the remaining vertices. For large $t$ we have $`b\ge0`$ and use
```math
b+2(m+1)+p+pt=k+2m+1+pt-h\le v .
```

The clique cap inside either side is $`h+1+p`$. Even an auxiliary graph with clique number much larger than $p$ cannot compensate for a failing second matching. This proves (17) on the whole cube. The weight at order $v$ is
```math
C_*+|x_1|+|x_2|+p(p-1)|C| ,
```
where $`C_*`$ is the common number of high pins. All of $N$ counts toward the price, including the repetitions. This construction uses two exclusive sides as in [the earlier native mixture reduction](https://github.com/amcnamara/research-complexity/blob/76168a44600add8e849682ac3cbf6d656ceaf0ae/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/mixing.md#two-exclusive-parts-of-the-graph). Here each forward component must itself be hard.

## Keeping the two middle laws

Draw the two matching pairs and the auxiliary pair independently, using independent words within each pair. Read each row through (17).

| Position | $`x_1`$ | $C$ | $`x_2`$ |
|---|---|---|---|
| $`P_1`$ | $`Y_1`$ | $`C_0`$ | $`Y_2`$ |
| $`Q_1`$ | $`Z_1`$ | $`C_0`$ | $`Y_2`$ |
| $`P_2`$ | $`Z_1`$ | $`C_1`$ | $`Y_2`$ |
| $`Q_2`$ | $`Z_1`$ | $`C_1`$ | $`Z_2`$ |

In the first forward pair condition on $`(C_0,Y_2)`$. The second branch is disabled on the entire first cube. In the second forward pair condition on $`(Z_1,C_1)`$. The first branch fails and the second computes $g$ on the entire second cube. The common-index hypotheses and the componentwise gap follow by substitution and independence. In the middle freeze $`(Z_1,Y_2)`$. Any native test of price $s$ pulls back to one on the auxiliary graph at the same price, so (16) applies. Every auxiliary edge also has a representative wire, so the middle gap in this labelling equals its auxiliary gap. The two forward increments are $d$ each and the middle increment is **zero**.

This contradicts 2. Conversely the directed middle comparison at zero weight increment would, by (12), constrain every affordable ordinary distinction on those shared laws. This equivalence supplies no unconditional lower bound against ordinary circuits. It does not produce an isolated matching pair with $`d=o(\log N)`$.
