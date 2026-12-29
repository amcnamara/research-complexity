# Realizing selected words with exact full-triangle counts

This construction turns any two-output Boolean circuit on $n$ input bits into a printed labeller. Write $a$ for the number of words on which the first output (keep) is one and the second (answer) is one. Write $b$ for the number kept with answer zero. For a replication factor $`C=2^h`$ with integer $`h\ge0`$, the numbers of actual full triangles voting one and zero will be

```math
 V_1=2Ca+1,\qquad V_0=2Cb+2,\qquad
 T=2C(a+b)+3. \qquad (1)
```

Only kept words contribute variable faces. In particular the denominator is independent of the number of discarded words. The fixed part includes a full triangle of each vote in one isolated component. The construction also gives an exact printed cost.

## Board and sign

Use the [relative-boundary model](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#model-and-decision). The board has vertices on the integer grid in $`[0,2W]\times[0,H]`$, with $`W\ge4,H\ge6`$. Cells have corners $`A,B,C',D`$ counterclockwise starting at the southwest. Use triangles $`ABC',AC'D`$, choosing this same diagonal also at the optional flip. The exterior labels at $`(W-1,0),(W,0)`$ are $`0,1`$ in that order. Every other exterior label is $2$. An answer is any triangle with all three labels. Its address consists of a cell and a triangle index. The sign is positive for cyclic orders of $`012`$ and negative for the other three permutations. With $r$ equal to one on the right ($`x\ge W`$ for the cell), its vote is $`r\oplus[\text{negative}]`$.

Let $d$ be the right sum of signs. The signed test asks whether $`d\gt0`$. The two edges labelled $`01`$ and $`10`$ in a traversal contribute $`+1`$ and $`-1`$ respectively whenever present. The sum around each counterclockwise triangle equals its sign for a full triangle, zero otherwise. All interior edges cancel in the sum over a region. The whole board has sum one from the exterior. For the right half only the downward traversal of the seam contributes. Consequently, with $`L_\pm,R_\pm`$ counting full faces by half and sign,

```math
 R_+-R_-=d,\quad L_+-L_-=1-d,\quad
 V_1-V_0=(R_++L_-)-(R_-+L_+)=2d-1. \qquad (2)
```

These identities apply on arbitrary inputs in the model, with either diagonal setting.

## Placement

Set $`M=2^n C`$, $`S=36M`$, $`W=H=2S`$. Default to $2$ in the interior. Make exactly the following changes.

* Give $`(W+2,2),(W+3,3)`$ labels $`0,1`$. The shared diagonal of this cell joins these two points. Its two full faces on the right have label words $`021,012`$ in counterclockwise order. They give one vote each and their signs cancel. Every component edge through a $`01`$ or $`10`$ traversal at these two faces uses this diagonal. The addresses, labels and entire two-face component are independent of the circuit.
* For each slot $`0\le i\lt M`$, the word is $`i\bmod 2^n`$, written in $n$ bits. On discard leave the whole slot at $2$. On keep, if its answer is $z$, give $`(W,4i+2),(W,4i+3)`$ the respective labels $`z,1-z`$.

The only edges with both $0$ and $1$ are the exterior edge, the specified interior diagonal and the vertical pairs of kept words. In fact adjacent slots have two separating background rows, the first pair is at height two or higher, and the diagonal is at least two columns from the seam. The largest pair height $`4M-1`$ is below $S$. The exterior gives only the positive left triangle $`ABC'`$ in cell $`(W-1,0)`$ with labels $`012`$.

Each active vertical pair is shared by $`ABC'`$ on the left and $`AC'D`$ on the right with label words $`(2,z,1-z)`$ and $`(z,2,1-z)`$. For $`z=1`$ the left sign is negative and the right sign positive, so both vote one. For $`z=0`$ both signs reverse and both vote zero. Every full triangle needs an edge with $`0,1`$, so this accounts for the entire population. Each word appears $C$ times. Thus

```math
 L_+=Cb+1,\quad L_-=Ca,\quad R_+=Ca+1,\quad R_-=Cb+1,
 \qquad d=C(a-b).
```

This proves (1). Even if $`a=b`$ the answer is defined, with $`V_1-V_0=-1`$. When $`a\ne b`$ and $`C\ge2`$, the two sums $`d,1-d`$ are nonzero. The only occupied boxes of side $S$ have indices $`(1,0)`$ and $`(2,0)`$ from the bottom left. Both are charged in this case. Hence the construction even meets the [earlier box promises](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) with $`t=2`$ boxes per half in each dimension and radius zero. No box promise is required in the relative-boundary model.

## Printing the labeller

Use the [indexed gate format](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) for concreteness. Write $`\ell`$ for binary length, with $`\ell(0)=1`$. Inputs use $`p=\ell(2W)=n+h+8`$ bits for $x$ and $`q=\ell(H)=n+h+7`$ for $y$, least significant bit first. Hardwire two constant wires and use arbitrary two-input Boolean truth tables. A high output bit one means label $2$, otherwise return the low bit. Override the exterior as specified.

Copy the source list of $f$ gates once on bits $`2,\ldots,n+1`$ of $y$ for the word. Let its outputs be $`k,z`$. Define

```math
 \begin{aligned}
 E&=[x=W],\quad U=[(x,y)=(W+2,2)],\quad V=[(x,y)=(W+3,3)],\\[0pt]
 J&= E\land y_1\land [y\lt4M]\land k,\\[0pt]
 \mathrm{high}&=\neg(U\lor V\lor J),\qquad
 \mathrm{low}=(J\land (z\oplus y_0))\lor V .
 \end{aligned}
```

An equality to a constant takes one gate per bit, accumulating agreement from true. A strict comparison to a constant takes one gate per bit from low to high. Start false. At input bit $v$ and old flag $u$, use $`u\land\neg v`$ at a constant zero bit and $`u\lor\neg v`$ at a constant one. The highest difference decides. So $`E,U,V`$ cost $`3p+2q`$ gates together, the comparison costs $q$, and $J$ and the outputs take $`3+2+3`$ further gates. The construction prints $`g=f+3p+3q+8`$ gates. Replication uses address bits, with no list per copy.

With $i$ inputs, $g$ gates and two outputs put

```math
 w=\lceil\log_2(i+g+2)\rceil,\qquad
 B(i,g)=i+g+2+g(4+2w)+2w.
```

These are the index width and gate-list bits with unary input and gate counts, four truth-table bits per gate and two earlier-wire indices per gate. Use a unary length, zero and binary digits per dimension, then one diagonal bit. The printed board costs $`2\ell(W)+2\ell(H)+3+B(p+q,g)`$ bits, plus $`p+q+1`$ for a supplied triangle. The box version instead uses the header $`2(\ell(S)+\ell(2)+\ell(0))+3`$. Printing costs polynomial time in $`n+f+h+1`$ by substitution of wire indices and binary constants. Exponential replication is allowed when the bit length of the copy index is polynomial.

## Verification and comparison

The [diagonal example](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/flip.md#two-triangulations-on-the-same-vertices) provides the isolated component. The [strict-majority construction](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#from-a-circuit-to-two-occupied-boxes) uses active pairs for **every** word. Here a discard removes both triangles, and we account for the three fixed votes separately. Filling a discarded slot with equal numbers of votes for both sides would preserve its net contribution while changing the relative gap.

[Slots.lean](Slots.lean) proves that the traversal test is nonzero exactly on full words, the two adjacent votes per active slot, the totals from a list of outcomes and the nonzero charges for unequal counts. The four printed declarations use only `propext`, `Classical.choice` and `Quot.sound` or subsets thereof. The classification of all possible edges, listing of words and gate bounds are hand proofs.

[slots.py](slots.py) tests every ternary table (discard, kept zero, kept one) through two input bits with $`C=1,2,8`$. It builds and evaluates the stated gates, checks list lengths, tests addresses including padding and counts the full triangles on 279 boards. The three boards with $`n=0,C=2`$ have every address and cell inspected. For the others, gate tests use selected rows and columns and the face audit enumerates cells incident to the intended nonbackground vertices. These are finite controls. Independent review and priority are open.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin
python3 -B "$ticket/slots.py"
(cd lean && "$HOME/.elan/bin/lean" --threads=1 "../$ticket/Slots.lean")
```
