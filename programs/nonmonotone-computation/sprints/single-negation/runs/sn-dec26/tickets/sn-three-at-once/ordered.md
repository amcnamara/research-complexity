# Two ordered positions suffice for a triple

Let $`N\ge4`$. Consider one increasing answer on the full cube, $`f(x)=H(x,\neg G(x))`$, with positive guard $G$ and continuation $H$, one shared NOT and $B$ joint binary AND and OR gates. Regard words as sets. Write $`A=H(\cdot,0)`$, $`D=H(\cdot,1)`$ and $h$ for the binary size of the continuation with the complemented output treated as a leaf. Thus $`h\le B`$. At a pivot $`A(x)=0,D(x)=1`$ we have $`f(x)=\neg G(x)`$. Comparable pivots have equal guard since both $f$ and $G$ are increasing.

For any raw triple $E$, in one draw use the image

```math
y=(x\setminus E)\cup\{i\in E:T_i(x)=0\}.
```

Every signal of the positive vector is computed on $x$ before the replacement. The zero indicators specify the test only. Use one law before the input or triple, unrestricted positive nonuniform DAGs, free constants, inputs, wires, depth and fan-out, and count all binary producers once per draw.

**Claim.** There is always a law on at most $`2N(N-1)`$ draws, each of joint binary size at most $`Nh`$, with

```math
\Pr[G(y)=G(x)]\ge\frac12+\frac{3}{N(N-1)}
\qquad (1)
```

at every pivot and every triple. Both the mean and maximum bounds hold. This exceeds $`1/2+1/N^2`$.

## A draw that always protects guard zero

Choose two distinct raw positions $`a,b`$ uniformly **in order**. With $`x+i=x\cup\{i\}`$ and $`x-i=x\setminus\{i\}`$, take

```math
T_a=A(x+a),\qquad T_b=A(x+a+b),\qquad
T_i=D(x-i)\quad(i\notin\{a,b\}).
\qquad (2)
```

The [earlier individual replies](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/transfer.md#from-independent-choices-to-balanced-choices) would use $`A(x+b)`$ as the second reply. Using the larger test at $b$ makes the possible insertions jointly safe. The order is in the frozen constants of the circuit. There is no second evaluation after changing any input.

At a pivot no position other than $a,b$ can be inserted, since an absent $i$ has $`D(x-i)=1`$. If $b$ is inserted then $`A(x+a+b)=0`$. The image lies below $`x+a+b`$, a pivot comparable with $x$. If only $a$ is inserted use $`x+a`$, also a pivot. If neither is inserted use $x$ itself. Hence when $`G(x)=0`$ the guard stays zero for every draw of (2). Deletions cannot spoil this conclusion. The argument works for any tested set.

## The additional successes at guard one

Outside the chosen pair, deleting a present $i$ requires $`D(x-i)=1`$, so $`x-i`$ is a comparable pivot. If this is the only deletion, any insertions leave the image above that pivot. Thus at $`G(x)=1`$ it suffices to ensure that every deletion is outside the pair and at most one occurs. A present $a$ is always retained. If both chosen bits are present then $`T_a=T_b=A(x)=0`$ and both are retained.

Let $`r=|x\cap E|`$. The following events suffice, with probabilities conditional on using (2).

| $r$ | Event | Probability |
|---|---|---|
| 3 | Both chosen positions belong to $E$. | $`6/(N(N-1))`$ |
| 2 | The first position is one of the two present tested bits. | $`2/N`$ |
| 1 | The second position is different from the sole present tested bit. | $`1-1/N`$ |
| 0 | Every choice. | $1$ |

For the second row, if $b$ is also tested and present, both chosen bits are retained. Otherwise only one other tested bit can be deleted, by an outside reply. The third row avoids the case where a present $b$ has an absent predecessor $a$ and $`A(x+a+b)`$ could authorize an unsafe deletion. No assumption about the untested coordinates was used. The minimum displayed probability is $`6/(N(N-1))`$ for $`N\ge4`$.

## Reverse the signs and mix

On the other half of the draws take

```math
T_a=D(x-a),\qquad T_b=D(x-a-b),\qquad
T_i=A(x+i)\quad(i\notin\{a,b\}).
\qquad (3)
```

To verify this precisely, dualize by $`P^*(v)=\neg P(\bar v)`$ for a positive function $P$, where the bar denotes complement on the raw positions. The dual answer $`\neg f(\bar v)`$ has cofactors $`D^*,A^*`$ in that order and guard $`G^*`$. Its pivots are complementary and the guard values are opposite. The signals in (2) for the dual at $`\bar x`$ are the complements of (3) at $x$. Therefore the two tested images are complementary, since the same raw triple is changed. The proof for (2) gives sure success in (3) at guard one, and at least $`6/(N(N-1))`$ success at guard zero.

Mixing equally proves (1). A draw uses at most one frozen copy of $H$ per position, even when the original continuation shares gates with the guard. Replacing the two input wires in the second copy by constants costs nothing. This gives at most $`Nh\le NB`$ binary gates per vector and zero NOTs. There are exactly $`2N(N-1)`$ equally likely list positions before merging identical vectors. All $N$ raw coordinates remain eligible for testing. There are no additional coordinates, projections or amplification in this construction.

[Replies.lean](Replies.lean) proves the common upper pivot, the low implication, the high implication under the stated sufficient event and complementing the image. It assumes increasing $A,G$ and increasing $`A\lor(D\land\neg G)`$ as used in each lemma. This last function equals $f$ since $`A\le D`$. The event counts, circuit pricing and identification of dual cofactors are hand arguments.
