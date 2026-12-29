# The half-radius construction

This uses the ordered binary literal projection of [the parent](../bit-unbalanced-lists/verify.md) at `8020155ca5ca998af272fd492cabc8151c5e5a0e`. A genuine use is a named argument of a row in a vertex map, even if repeated or ignored. The two maps together may name a coordinate at most three times. The old print bits themselves may be used arbitrarily often. Width is unrestricted and fully charged.

**Claim.** Fix either direction in advance. That direction can make $O(m)$ genuine reads on every print. All nonzero target endpoints, sources and sinks alike, have the first bit of a valid old answer and at most $`\lfloor(m-1)/2\rfloor`$ errors on the $m$ designated coordinates. This meets the requested $`\lfloor m/2\rfloor`$ budget. Every old answer also has such a target representative. The claim holds even with detached old components and both old colours. The matching here is by label. A separate construction can also preserve orientation.

## Length-dependent choice tables

For an old answer of length $`m\ge1`$, keep its first bit and replace its last $l=m-1$ bits by all zero if their weight is at most $l/2$, all one otherwise. The distance is $`\min(w,l-w)`$ for weight $w$. The four groups in order are

| Group | First bit | Tail bit | Times |
|---|---|---|---|
| 0 | 0 | 0 | 1 and 2 |
| 1 | 1 | 0 | 3 and 4 |
| 2 | 1 | 1 | 5 and 6 |
| 3 | 0 | 1 | 7 and 8 |

For each $L$-bit word $j$ in the old print format let $A(j)$ be the set of groups represented by its nonzero old endpoints. All valid inputs have a nonempty set by the source path. Totalize the tables by taking $`\{0\}`$ for malformed or source-invalid strings. Let $`d=\min A(j)`$. Prescribe these retained transitions, indexed by their **tail time** $t$.

```math
        t\lt 2d+1\quad\text{or}\quad
        t=2i+1\ \text{for some }i\in A(j),\ i\gt d .                      \qquad (3)
```

For $`1\le s\le7`$ take $`H_s(j)=0`$ for retention, one for removal. This defines a fixed family of constants for [the device](device.md) at $K=8$. In particular $`H_s(j)`$ never depends on which $D$ is being projected. To specify the constants for the parent two-edge domain, the unique old answer is $S(S(0))$. The extension to general source-valid prints uses the definition of the endpoint set on the **index** $j$. One can tabulate the set by the two local mutuality equalities on each of the $`2^m`$ words. These are finite length-dependent tables, with no efficiency assumption relative to $L$. Even this full tabulation is polynomial in the output length since $`m\le L`$. Only the address slots of (2) take literals of the actual input $D$.

## Fixed readable coordinates

Use $R=m+6$ copies per clock layer. The first physical bit $c$ is an additional coordinate with rows

```math
          F_c(x)=x_{2,1}\mathbin{\oplus}x_{6,1},\qquad
          G_c(y)=y_{4,1}\mathbin{\oplus}y_{8,1}.                     \qquad (4)
```

At time $t$ its prescribed value is $`[t\ge3]\mathbin{\oplus}[t\ge7]`$. Indeed on each step from $t$ to $t+1$ the forward row gives this value at $t+1$, and the backward row gives it at $t$. At zero both the prescribed value and the backward row vanish. The remaining $m-1$ label coordinates are copies $`6,\ldots,m+4`$ of layer five, read in order. They all equal $`[t\ge5]`$. Place them immediately after $c$ by a fixed choice of physical positions. The rows just added read only distinct layer copies numbered 1, which have spare use in the device. No extra row is needed to expose the tail.

## Exactly which words are endpoints

On print $D$ the edge set is exactly (3) with $j=D$. The source path stops at $`w_{2d+1}`$. All later present groups have a detached edge $`w_{2i+1}\to w_{2i+2}`$, with the **same** representative on both ends. Between these edges there is no connecting step. All earlier groups occur only internally on the source path. The unused words are isolated, including every noncanonical assignment to the clock copies, scratch space, latches, markers or padding. In particular the answer set has $`|A(D)|`$ sinks and $`|A(D)|-1`$ nonzero sources. These counts include the last possible step at time seven.

Each such endpoint has a label from a present group, and every present group has a sink. The rounding inequality gives the claim in both directions. A mixed print remains mixed. On the parent's two-edge inputs there is just the initial path and isolates, with a unique nonzero answer. No special treatment of the promised colour by the printer is needed.

## Price on the same print

Let $`B=2^L`$. Before the tests the two lists use $7R+23$ names forward and $7R+15$ backward. These include $7R+6$ and $7R$ for the clock, 15 and 13 for the markers, and two each for (4). Seven tests add $7(B+1)$ names in the large list and 14 in the other. Write $`r_F,r_G`$ for the resulting totals.

| Fixed small direction | $`r_F`$ | $`r_G`$ | Forward copies of each old print bit | Backward copies |
|---|---|---|---|---|
| Forward | $7R+37$ | $7R+22+7B$ | $7$ | $7B$ |
| Backward | $7R+30+7B$ | $7R+29$ | $7B$ | $7$ |

In both layouts $`r_F+r_G=14R+59+7B`$. The joint cap is three per target coordinate. These are simultaneous counts on **every** print. They include the named input of an identically zero bank row. Fix one layout for a whole family. It is unnecessary to switch according to the answer.

For example take $P$ the smallest positive multiple of $B$ at least $8R+16$. Put $M=P+14B$. The seven markers placed in bank slots are single coordinates. The remaining nonbank positions fit below $P$, including the prescribed first $m$ bits. Fill slack with zeros. The two ordered lists use $`4M\lceil\log_2(M+1)\rceil+12M`$ bits plus framing. Thus $`M=\Theta(2^L+m)`$ and the printed length for the full old format is $`\Theta(L2^L)`$. The small list still has $M$ output rows. There is no polynomial-width conclusion.

[Labels.lean](Labels.lean) verifies the integer rounding bound, the agreement of both times of a group, the nonzero source and sink conditions for (3), and representation of precisely the present groups by sinks. The physical realization uses the separate device proof.
