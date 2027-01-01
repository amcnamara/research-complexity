# A direct control forcing square-root motion or an incoming term

**PRICE · author check.** At the same six-term factorization of a complete marked-facet table, the exact change can be made two ways. Three old terms can rotate on support at square-root scale, or other old terms can turn on from zero on the difficult block. A test allowing only smaller motions of the three terms and negligible incoming diagonal mass fails.

## Actual masks and walls

Take the [direct model](../../../../../objective-mixtures/MODEL.md) with $r=2$, $k=6$, $d=15$. The pair simplex is the entire probability simplex on the coordinates, and the losses include each coordinate unit. Put $`T=\{1,2,3\}`$, $`\Delta=\mathrm{conv}\{e_i:i\in T\}`$ and

```math
                 P=[-1,0]^{15}+\Delta .
```

The open winners are $`Z=\{e_i:i\in T\}`$ by taking strictly positive prices and varying the largest of the first three coordinates. Additional points can win at ties and on the boundary.

The lower coordinate walls and $`\sum_{i\in T}y_i\ge-2`$ are exactly the marked facets. The others are $`\sum_{i\in I}y_i\le1`$ for nonempty $`I\subseteq T`$, and $`y_i\le0`$ outside $T$. Indeed the first three coordinates require simplex weights between $`\max(0,y_i)`$ and $`1+y_i`$. The sums bracket one exactly under these inequalities. A top face on $I$ leaves $`3-|I|`$ box coordinates free and $`|I|-1`$ simplex directions on the other coordinates. The negative sum exposes the full triangle and each lower coordinate exposes a square translate. The other twelve intervals supply their own facets. Unit losses mark every lower wall, and all losses are nonnegative. All marked slacks on $Z$ are strictly positive.

As a separate physical check, $`Q=[-1/2,0]^{15}+\Delta`$ has the same support on all mixtures and includes additional losing vertices. Each lower coordinate margin is at least $1/2$ and the lower sum margin at least $3/2$. Coordinate losses are at most three. Thus $`6Q-a_x\subseteq6P`$ for every word $x$. Each body has the box and simplex lift with 33 inequalities. Fixing preimages of all translated points and using supporting multipliers as in [facet shrink](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#from-a-shifted-matrix-to-every-physical-column) pays all paired words and vertices, with ties included. Neither this lift nor the following six terms are claimed minimal.

## Two routes from one limit

On the first three lower walls the slack on $Z$ is $A_0=J_3+I_3$. Use one term equal to one on the square of each cyclic edge $`(1,2),(2,3),(3,1)`$, zero elsewhere. On all remaining rows use three singleton-column terms carrying those slacks. These three terms vanish on the displayed block.

**Rotate.** For $`t\gt0`$ let $`c=1+t+t^2`$ and $`e=t^2/c`$. On each oriented edge replace its old left and right factors by $`(1+t,1)`$ and $`(1+t,1)/c`$. The off-diagonals are $`(1+t)/c=1-e`$, and at each diagonal the incoming and outgoing contributions sum to $`((1+t)^2+1)/c=2-e`$. This achieves every sufficiently small shift since $e$ increases continuously from zero. On the remaining rows just update the singleton terms to the shifted slacks. No entry outside an old support has to appear.

**Switch on.** Leave the right edge factors fixed and scale their left factors by $1-e$. The block is short by $eI_3$. Put this diagonal into the singleton terms by turning on their respective left coordinates, keeping their payments on the other rows exactly as above. All changes are affine in $e$. These are zero contributions emerging **on the block** even though the factors are already paid for elsewhere. One can alternatively add three genuinely new terms if charged.

## Why small motions alone fail

Let $L$ on this block be trace minus the sum off the diagonal. Then $`L(A_0)=0`$ and $`L(A_0-eJ_3)=3e`$. Write one edge term near its limit, ordered with the two edge coordinates first, as $`(a,b,c)^\top(x,y,z)`$. Even allowing the old zeros $c,z$ to turn positive,

```math
 L\big((a,b,c)^\top(x,y,z)\big)
   =(a-b)(x-y)+z(c-a-b)-c(x+y)\le(a-b)(x-y)
```

near the limit. For an arbitrary nonnegative contribution from outside these three terms, write $R$ for its block trace. Its contrast is at most $R$. Consequently some edge satisfies

```math
                 (a-b)(x-y)\ge e-R/3 .
```

With $R=o(e)$, some factor coordinate must move by order at least $`\sqrt e`$ from this prescribed limit. With both sides moving by $`o(\sqrt e)`$ on every edge one needs $`R\ge3e-o(e)`$. The two paths attain the contrasting endpoints. This obstruction is local to the chosen limit. Arbitrary refitting remains legal in the [simultaneous test](supports.md).

## Reproducible checks

[control.py](control.py) checks the 35 wall descriptions at the support values, 16 marks, all 8,960 word and wall translation inequalities and both six-term payments at 22 rational parameter values including zero. It also tests two **different** paths on the same body at 19 scales, with the same row sums, column sums and block trace of the decrease as the target. Their mean is exactly the target and both decrease every marked entry. In that check the cross blocks on the three edge squares are

```math
 \frac34\begin{pmatrix}1&1\\1&1\end{pmatrix}
 +g_i\begin{pmatrix}1&-1\\-1&1\end{pmatrix},
 \qquad
 (g_1,g_2,g_3)=-\tfrac14(1,1,1)\ \pm\ \tfrac18(1,-1,0).
```

Four equally weighted pairs of signs give the centred displacements with scales $t$ and $`t^2`$. The script also checks 1,554 signed correction cells from [the precision test](precision.md). [Cycle.lean](Cycle.lean) checks the numerator identities, the contrast inequality and the three-term averaging step. The facet enumeration argument, asymptotic interpretation and geometric conversion are by hand. This control complements the [general ceiling](probes.md) and supplies no new rate bound.
