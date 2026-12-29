# What does a supplied full triangle change?

Keep the [two-port, radius-zero promises](copies.md#the-signed-data), including sign agreement within each half. An input now includes the cell address and triangle index of **any** full triangle. It can be detached from the exterior.

## An exact classification

The supplied problem and the following joint promise reduce to each other by deterministic uniform polynomial-time many-one maps. The input to the joint promise consists of two printed descriptions.

1. A [common first bit graph](../../../../../../CONTROL.md) at locality $12$.
2. A Boolean circuit on $n$ bits with outputs activity and tag. Exactly one or two distinct words are active.

Every active word's tag and every nonzero graph endpoint's first bit must be **the same bit** $b$. Return $b$. There is no requirement to match an endpoint to a particular active word.

Equivalently, the promise problems reducible to the supplied grid are precisely those admitting **both** reductions separately, to common first bit and to the one-or-two active word decision with unanimous tags. Combine the two images on the same input, or project a joint instance. In particular a reduction from the unrestricted common bit to the supplied problem exists exactly if the common bit has such a one-or-two word representation. We do not assume either reduction follows from the other.

**From the supplied grid.** For the graph use [the copy construction](copies.md) unchanged. For the second circuit use an index into the perimeter of the supplied face's box, in fixed width without redundant encodings. Reject out-of-range indices. Activity tests the two vertex labels for a port. The tag is the box side XOR the outgoing indicator. Coverage and the cap force one or two active words. They vote alike by the sign argument. This costs two label evaluations and $O(a^2)$ other gates for coordinate width $a$.

**From the two descriptions.** Use the [refined layout](refinement.md) of the graph alone, with the same number of boxes but box side $`S=36\cdot2^n`$. The last box row is completely blank. Indeed the highest coarse routing row is at most $V$ for $V$ graph vertices, while the last coarse row is $2V+1$. Denote the right sum before the insertion by $d$. It is positive exactly for $b=1$.

Put $W=tS$ and $Y=(t-1)S$. Change just two boxes touching the seam in this blank row, using the following vertex labels.

* For each active index $i$ set $y=Y+4i+2$. Give $`(W,y),(W,y+1)`$ labels $`(z,1-z)`$ where $z$ is its tag.
* In the left box, at the cell with southwest corner $`(W-S/2,Y+S/2)`$, put $0$ at that corner and $1$ at the northeast corner. **Supply its lower triangle**, whose counterclockwise word is $021$ on both sides of the decision.

All other labels there are $2$. The height offsets range from $2$ through $`4\cdot2^n-1`$ and different slots have at least two intervening rows. No pair touches a box corner or the fixed cell. Thus the only new edges with labels $0,1$ are the specified vertical edges and the fixed diagonal. The latter produces an isolated pair of full triangles of opposite signs, with no effect on any box count. It is a fixed answer even with the whole component exposed. The surrounding vertices to Chebyshev distance $S/2-2$ from its southwest corner are independent of the active set and the bit.

At a vertical edge the left face is the lower triangle of cell $`(W-1,y)`$, with word $`(2,z,1-z)`$. The right face is the upper triangle of cell $`(W,y)`$, with word $`(z,2,1-z)`$. They have opposite signs. For $m$ active words put

```math
\delta=(2b-1)m,\qquad d'=d+\delta,\qquad 1-d'=1-d-\delta .
```

The two new boxes have charges $`-\delta,\delta`$ from left to right, and exactly $m$ ports each. They are both charged, including the box of the supplied pair. Each charge agrees with all previous nonzero charges of its half. Indeed if $d\gt0$, the right sum was positive and the left nonpositive. If $d\le0$, the right sum was nonpositive and the left positive. This proves both sign promises at radius zero and $`[d'\gt0]=b`$. The exterior remains the sole source of the total one. The extra arcs supply **zero** total, so the construction really uses the first graph.

### Cost of the large boxes

At arbitrary side $S$ the ordinary ports use offsets $S/2-1,S/2$. In the special inlet replace $35,36,17,18$ in [the corner prescription](refinement.md#the-corner-at-the-exterior-source) by $S-1,S,S/2-1,S/2$. Keep heights one and two on the east wall. The proof there only requires separation of the middle port from the corners.

For each through box, two known sides determine its two port starts in perimeter order. For the carried colour at a projected position use the value after the first crossing from its second endpoint through the start of the second crossing, and the other value elsewhere, cyclically. This uses constant many comparisons. The actual perimeter is unchanged. Division by $S$ uses a shift and division by $36$ with powers of two split off. In the extra row subtract $Y$, test the block and low two bits, and use the next $n$ bits as the word. Only one activity and tag circuit is needed. No list of the active indices is produced.

For graph width $w$, combined graph and tag circuit gate count $f$ after table expansion, put $r=w+n+f+1$. Constantly many address operations on $O(r)$ bits, including the box scale changes, require $O(r)$ binary gates here since all divisors and multipliers for the layout are fixed constants or shifts. The header, gate indices, data and supplied address occupy $`O(r\log(r+1))`$ bits. All steps have polynomial construction time in the joint printed length.

### Consequences for witnesses

For total languages the second requirement is equivalent to having polynomial-time polynomially bounded verifiers on each side with at most two accepting witnesses per input. Guess the active word and check the tag. Conversely, combine the two verifiers with a selector bit and canonical padding. Only the correct side has any accepting word. The independent graph requirement remains.

If the supplied box is promised to have a **specified** count of one or two, the auxiliary requirement becomes a unique active word with a tag. There is exactly one increasing tuple of the prescribed size containing only actual ports. In reverse use one copy of each active slot when the specified count is one, and two slots per active index when it is two, doubling $S$ if needed. This works also if the actual count of the supplied box is an extra input. For total languages the auxiliary requirement then becomes $`\mathrm{UP}\cap\mathrm{coUP}`$ by the same selector argument with unique witnesses.

## What is visible on the boundary?

The exterior labels alone never distinguish the decisions. Reading the **ordered seam labels** does suffice, since the right sum is the number of upward $10$ edges minus the number of upward $01$ edges there. A complete list of those crossings with directions gives the same sum. Positions suffice if one may evaluate the two endpoint labels of every listed edge. A bound on the number present gives no exhaustive list.

Even the positions of **every actual perimeter port in every box**, with no directions or underlying labels at those positions, can be identical for opposite decisions. Take $t=3$ and call the boxes immediately left and right of the seam $`L_j,R_j`$ in row $j$. Use the through boxes and inlet from [the refinement](refinement.md). Start by routing

```math
\text{exterior}\ \to L_0\to L_1\to R_1\to R_2\to L_2 .
```

The inlet has the special east wall abutting $`R_0`$. Outside the chain use blank boxes except for this matching wall. Use the same centered ports in both instances. In $`L_2`$ insert the fixed isolated diagonal pair from above, in the interior background. With the arrows displayed the sole charge is $+1$ in $`L_2`$ and $d=0$. Now reverse just the last crossing. Use background $2$ in the interior of $`R_2`$ so both entrances terminate, and keep the interior of $`L_2`$ unchanged. There are now two positive faces in $`R_2`$, and the terminal face in $`L_2`$ is negative. Thus $d=2$. Every box is still within the two-port cap, and every occupied box is charged. The fixed answer, its signed component, all interior labels of its box, and the lists of unoriented ports all agree between the two boards. The ordered seam labels differ. This is an information comparison, with no claim that the printed circuits are indistinguishable.

### Complete face addresses can dispense with signs

In contrast, an exhaustive list of **full triangle addresses** suffices without any labels. If a box has $k$ full triangles and charge $c$, its charge has the parity of $k$, and $`\lvert c\rvert\le2`$. Coverage excludes zero charge for $k\gt0$. Therefore

```math
\lvert c\rvert =
\begin{cases}
0 & k=0,\\[0pt]
1 & k\text{ odd},\\[0pt]
2 & k>0\text{ even}.
\end{cases}
```

Sum these values separately in the right and left halves. By sign agreement their difference equals $`\lvert d\rvert-\lvert 1-d\rvert=2[d\gt0]-1`$. Interior cancelling pairs can increase raw counts arbitrarily within the available area without changing this rule. One can group the addresses by box in polynomial time in the explicit list length, which can itself be exponential in the succinct input. One supplied address carries much less information.

[Encoding.lean](Encoding.lean) checks the mass, winner and insertion arithmetic. [boundaries.py](boundaries.py) checks 100 cases for the insertion with all one- and two-word choices at widths zero through three and both polarities. At sides $36,72,144$ it checks the two boards with identical port locations, and compares interval selection against the cyclic carry for every ordinary through pattern.
