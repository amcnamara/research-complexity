# When a large residual really can be used at linear cost

Keep [the entire decision, graph and promise](interval.md), with $h$ the larger of the two NOT counts and $u=s-k$ binary gates in the residual. Here are three ways to reduce the charge on the **physical** circuit. Each suffices for linear dependence on $s$ under its stated condition. All allow every binary gate to lie on a path between NOTs. None assumes class separation, hardness or uniqueness of internal wires.

## Weight the cuts by the actual gates

Use the [last NOT ancestor](price.md#gate-dependencies) $i(g)$ of each of the $q$ binary gates lying between NOTs. Let $`q_i`$ count them by this index. For $`q\gt0`$ set $`p_i=q_i/q`$ and
$`\mathcal H=\sum_{i:p_i\gt0}p_i\log_2(1/p_i)`$. We can use

```math
 h+4\ \text{NOTs and total size at most}\space
 u+(8+2\mathcal H)q+O(P^{7/2}) .
```

The product with $q$ is taken as zero if $q=0$, when the [first bound](price.md) suffices. Thus bounded entropy suffices even when all the large producers have arbitrary dependence on earlier NOT outputs and feed every later one. The weaker requirement $`q\mathcal H=O(s)+o(P^8)`$ also suffices. At $`s=o(P^8)`$ it is enough that $`q\mathcal H=o(P^8)`$.

Choose integers $`d_i`$ for $`1\le i\le h`$ by

```math
 d_i=1+\min\{\lceil\log_2 h\rceil,\lceil\log_2(1/p_i)\rceil\},
 \qquad v_i=1+\min_{t\ge i}(d_t+t-i),
```

using infinity at zero mass. Then $`\sum_i2^{-d_i}\le1`$ by bounding the maximum of the two weights by their sum before halving. Also $`\sum_i2^{-v_i}\le1`$ by summing $`2^{-d_t}2^{i-t-1}`$ over $`i\le t`$. The indices $`i+v_i`$ are nondecreasing. In the [score](interval.md#separate-the-scales-of-the-cuts) replace the coefficient of $`\lfloor x/2^{h-i}\rfloor`$ by $`\lfloor 2^{h-i-v_i}\rfloor`$. The same two bounds hold since the added weights sum to at most one. The score stays below $2N$ and truncating at $a$ costs less than $`2^{h-a+1}`$.

Keep $`W_0=3N-1`$, the midpoint, error formula and width recurrence. Change the schedule to

```math
 \begin{aligned}
 H&=h+4, &j_i&=\min(H,i+v_i+4),\\[0pt]
 a_j&=\min(\{h\}\cup\{i:j\le i-d_i\}),&
 b_j&=\#\{i:j_i\le j\}.
 \end{aligned}
```

At every search round $`b_j\le a_j`$. In the scaled error sum, a round truncated at $`i\lt h`$ costs less than $`4N2^{j-i}`$. Summing first over $`0\le j\le i-d_i`$ costs at most $`8N2^{-d_i}`$. Hence $`2^j W_j\lt11N`$ and $`W_H=0`$. At any permanent recovery before $H$ we have $`W_j\lt (11/16)2^{h-i-v_i}`$, less than the jump. Final recovery uses width zero.

A temporary gate with last dependency $i$ can occur only for $`i-d_i\lt j\lt i+v_i+4`$. Indeed before then the truncation has not passed $i$, and afterwards that layer is permanent. Hence its count is at most $`d_i+v_i+3\le 2d_i+4`$. On positive mass $`d_i\le 2+\log_2(1/p_i)`$, giving the claimed total.

The [literal price](price.md#slack) applies unchanged with the new $`H,a_j,b_j,j_i`$ substituted throughout $Q,E$. The exact condition is $`P^8-s\ge Q+B+E+2-k`$. Only the schedule, jump sizes and pretabulated thresholds change. In particular an unbounded number of layers can use most of the gates if their masses decay geometrically.

## Protect a specified layer without copying any of it

Here a stronger charge is possible for the first adverse test. Select any constant number $t$ of distinct interior cut positions $`1\le i\lt h`$. Divide the $h$-digit words $p$ and $R$ at exactly these positions. Apply the [first interval construction](interval.md) to corresponding segments of length $a$, each with $a+3$ NOTs. The previously reconstructed residual wires stay permanent. After each segment recover and retain the prefix flags of the rank. This is possible because for fixed preceding rank prefix $z$, current segment $r$ and $b$ bits left over,

```math
 [r\ge j]=[R\ge (z2^a+j)2^b]\qquad(0\le j\le 2^a).
```

Select the right-hand threshold by the earlier flags, using constants beyond the actual rank. There is no complementary data input. For $j$ outside the displayed range use constants. This works on the last partially populated segment too. Concatenating prefix and digit flags costs one AND per extended flag. At the end retain the $m$ relevant flags. No new NOT is needed.

For a literal layout let $`z_0`$ be the number of bits preceding a segment. Pay $`(2^a+1)(2\cdot 2^{z_0}-1)+2^{z_0+a}`$ gates to prepare these thresholds by AND and OR and concatenate its flags. Use the [overhead](price.md#flags-and-lookups) $E$ with $h=a$ and $`m=2^a`$ for that segment. Charge the original $u$ once, and count $Q$ separately within each segment. Only binary gates with both $i(g)$ and $f(g)$ inside the **same** segment contribute to these local sums, with positions renumbered from one there. A gate whose last dependency is the final digit of a segment can be built once before entering the next. The signed slack is $`P^8`$ minus $B+u+2$ and all the just listed charges. The NOT count is $h+3(t+1)$. Empty lists of splits need no preparation.

In particular a huge layer feeding every later NOT costs its original size once when its last dependency is protected. If every between-NOT gate except $`o(P^8/\log(h+2))`$ crosses one of these boundaries, the total size is $`s+o(P^8)`$. This includes the case with all binary gates between NOTs, all in a single layer. It handles the shared-producer test even if that producer has no simpler implementation. Literal saturation of the original size still requires checking the extra terms. The price does not assume the protected producer can be deleted.

## Only one orientation of a changing input

There is also a way to keep **every** stage of a serial producer without the logarithmic penalty, under a different condition. Partition some binary gates into disjoint acyclic blocks, topologically ordered after contraction, each having $`u_b`$ gates, $`c_b`$ distinct inputs that can change across replays besides the permanent raw gates, and $`r_b`$ output wires used externally. Count NOT outputs as changing. Any original signals with no NOT ancestor may be computed once. Do not count those gates in a block.

Precompute a block on each setting of its $`c_b`$ changing wires, with all raw wires left live. These $`2^{c_b}u_b`$ gates can be shared forever. For a vector $y$ of actual changing wires read each output $f$ by

```math
 \bigvee_{z\in\{0,1\}^{c_b}}
 \left(f(x,z)\land\bigwedge_{i:z_i=1}y_i\right).
```

It is exact on **every** setting by monotonicity in $y$ and the term $z=y$. No negative of any changing wire is needed. An output costs $`c_b2^{c_b-1}+2^{c_b}-1`$ gates for $`c_b\ge1`$, starting each product from the precomputed wire, and costs zero if $`c_b=0`$. This formula can be used even on tentative passes that supply incoherent prefixes.

Apply the [literal price](price.md) to the rewritten network with the precomputations in the permanent count. Equivalently, let $U'$ be its binary count after replacing each $`u_b`$ by the tabulation and the $`r_b`$ readouts just priced. Recompute $Q'$ by its actual directed paths. The slack is $`P^8-B-U'-Q'-E-2`$. With bounded $`c_b`$ the precomputed cost is $O(s)$. If the sum of $`r_b`$ and the uncovered between-NOT count is $`O(s/\log(h+2))+o(P^8/\log(h+2))`$, then $`Q'=O(s)+o(P^8)`$ and total size is $`O(s)+o(P^8)`$. This allows arbitrarily many equally expensive stages, including ones that use earlier computations through a constant number of shared wires. In the particular case of a single changing input one may use the two endpoints and just $`f(x,0)\lor(y_1\land f(x,1))`$ for two gates per output.

**Remaining case.** Many equally large adjacent layers can have many independent changing inputs, and splitting at every such boundary would spend too many NOTs. The [grid test](grid.md) charges a particular way of replaying those layers. It does not require the sign to preserve their inputs or their answers.

Run `python3 -B programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/adapt.py` from the root. [The test](adapt.py) passed 273,328 scalar searches, 4,096 segmented searches and 2,122 checks of the positive-only readout. It includes every nonzero layer profile over three masses through five cuts, single expensive layers at every position through selected widths up to 64 and all families of generators of monotone functions on at most three bits. The tests of the extensions use the scalar arithmetic. The general extensions and circuit costs are hand proofs.
