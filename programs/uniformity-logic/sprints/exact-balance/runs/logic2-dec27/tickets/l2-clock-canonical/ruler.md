# One forced decoration on every cut square

CLOCK · Realization · [Lean](Ruler.lean) · [Finite tests](grid.py) · [Graph count](canonical.md)

**Replacement lemma.** On two commuting permutations use the original first-column and first-row flags $X$ and $Y$. There is a fixed finite walk rule with exactly one auxiliary filling of a cut square of every positive side, and no filling of a nonempty finite orbit with neither cut. It fits the original digit, pair and carry slots. It changes the vertical test. The [obstruction](obstruction.md) explains why simply preserving the original floor construction with extra tests would fail.

## Six directions

Use increasing column and row coordinates $`(i,j)`$ with first values one. A step takes its horizontal moves before its vertical moves, using the respective successors $h,v$ or their inverses. Its reverse retraces this walk. Forbid transmission if **any** unit move crosses a cut, meaning a forward move into $X$ horizontally or $Y$ vertically, or the reverse of such a move. A step across a cut has no effect even if it ends where it began. All tests are on fixed walks of length at most three and their prefixes.

Use three colors, ordered $`A=(1,0)`$, $`B=(0,1)`$, $`C=(1,1)`$, the nonzero binary vectors. A step ignores its own parity color $r$. The other two colors are active. On each directed line segment, erase the ignored color and require the remaining colors to alternate. The following signals specify the exact finite rule.

| Step | Ignored | Boundary input | Stored information |
| --- | --- | --- | --- |
| $`(1,0)`$ | $A$ | $C$ | Next active color |
| $`(0,1)`$ | $B$ | $C$ | Next active color |
| $`(1,1)`$ | $C$ | $B$ on $Y$, otherwise $A$ | Next active color |
| $`(1,-1)`$ | $C$ | Empty | Last active color |
| $`(2,1)`$ | $B$ | Empty | Last active color |
| $`(1,2)`$ | $A$ | Empty | Last active color |

In each direction take the input from the predecessor's output if connected by the step, and from the boundary column of the table otherwise. An ignored site copies input to output.

* In the first three directions an active site requires its own color as input and emits the other active color.
* In the last three an active site forbids its own color as input and emits its own color. Empty input is allowed. Copying the empty value through a wholly ignored segment leaves exactly one choice.

The color determines all signals except those copied in **one direction per group**. In the second group it suffices to store the output. This leaves $`3\cdot2\cdot3=18`$ records. Use zero-based indices in the indicated order, skipping the ignored color when indexing an active pair. For color index $s$ and copied first-group bit $e$, use digit $`1+2s+e`$. Fix the multiplier pair to $`(2,1)`$. Write the copied second-group value as first carry, using $`-1`$ for empty or the active index $0$ or $1$. The second carry equals the next first carry horizontally, or zero at the last column. This preserves the old horizontal pair and carry check. Reject every unused code, including on the last row. All products of the original alphabet remain in the enumeration for computing the cell size.

## Existence and uniqueness with cuts

Remove the largest common power of two from the coordinates. Set $`s=\min(\nu_2(i),\nu_2(j))`$, where $`\nu_2`$ is the exponent of two. Color the site by

```math
(i/2^s,\ j/2^s)\bmod 2 .
\qquad (1)
```

For a fixed step $`d=(a,b)`$ the determinant $`D=aj-bi`$ is constant along its line. If $D=0$, all sites are ignored because $d$ is primitive. Otherwise let $`k=\nu_2(|D|)`$. Necessarily $`s\le k`$. The site is active exactly at equality. Indeed after removing the common factor of two, a zero determinant modulo two means the two nonzero vectors coincide.

Thus active sites are precisely those where both coordinates are multiples of $`2^k`$. They occupy one residue class of line parameters modulo $`2^k`$. Solve the divisibility condition on a coordinate with odd step component. The determinant gives the other condition. Between successive active sites the normalized vector changes modulo two by the parity of $d$, interchanging the active colors. On a cut square the retained portion of any line is an interval, since every coordinate moves monotonically and all unit steps between two in-range endpoints stay in range.

On a horizontal line the first active column is $`2^{\nu_2(j)}`$ and its color is $C$. The vertical case is symmetric. On the forward diagonal from the corner every site is ignored. On one starting at the first row with $`i-j=l\gt0`$, the first active row is $`2^{\nu_2(l)}`$. The normalized first coordinate is even and the second odd, giving $B$. On a diagonal starting at the first column below the corner the answer is $A$. These statements about first active sites apply when the segment reaches them. Therefore (1) and propagation from the specified inputs give existence.

Process columns in increasing order and rows in increasing order within a column. Every predecessor in range is earlier, even for $`(1,-1)`$. The three first-group inputs admit at most one color. For any two proposed distinct colors there is a direction ignoring the third, and its input would have to equal both. With that color fixed, both copied values and all outputs are forced. The right carry is then fixed separately. This proves uniqueness, including all boundary and final fields. At side one the common corner uses color $C$, diagonal input $B$ and empty anti-diagonal output. Its full digit record is $`(6,2,1,-1,0)`$.

Already at side two the first cell has digit six and both carries equal to minus one, while the cell in the next row has digit two. The former vertical equation would require $`2\cdot6-2=0`$. This is a replacement in the same slots, outside the literal selection problem.

## Every uncut plane has no nonzero period

Lift an uncut orbit to $`\mathbb Z^2`$ by applying $`h^i v^j`$ to one point. Commutation makes every walk agree with its displacement, even on a quotient with identifications. The local signals imply the following condition in every listed direction. Two equal endpoints separated only by ignored sites must themselves be ignored. This includes adjacent endpoints. It suffices to work with this condition on colors.

**Local alignment.** In a two-by-two block each pair of positions is tested horizontally, vertically or on one of the two diagonals. Equal colors must equal the displacement modulo two. There is at least one equal pair. There cannot be a triple, since its three displacements have different parities. Two disjoint equal pairs would have the same displacement parity, hence the same color, again impossible.

The two singleton colors each specify the same offset $`o\in\mathbb F_2^2`$, given by position parity plus color. Indeed their sum is the repeated color, also the displacement parity between them. Away from $o$, the rule in this block is

```math
\mathrm{color}(z)=(z\bmod2)+o .
\qquad (2)
```

The repeated pair occupies $o$ and the position displaced from it by the repeated color. Only the site at $o$ is undetermined by (2). No other offset could work, since the three prescribed positions must have three different colors and so both singleton positions must be among them.

**Agreement.** Two horizontally adjacent blocks share a column. If that column has no $B$, it avoids $o$ and either site determines $o$. If exactly one $B$ occurs, that site is the prescribed $B$ opposite the free position, so again the offset is fixed. If both are $B$, each outside column consists of $A,C$. Disagreement would reverse their order. Then the two outside endpoints at displacement $`(2,1)`$ have the same color, either $A$ or $C$, impossible since that direction ignores $B$. The vertical argument exchanges the axes and $A,B$, using $`(1,2)`$. Thus a unique global offset works. The two longer directions prevent a change of offset across a repeated column or row.

**Descent.** Restrict the array to $`o+2\mathbb Z^2`$ and rescale by two. The same six endpoint conditions hold. In each tested direction every inserted intermediate site of a doubled step has the step's parity color by (2), so it is ignored. Any violation in the restriction would lift to one in the original. A period must preserve the unique offset, hence have both components even. Its half is a period of the restriction. Repeating would make each component divisible by every power of two. Both vanish.

A finite orbit would give at least a positive horizontal period, even on a single column or a skew quotient. This is impossible. The first three directions alone would be insufficient. On the torus of side three, coloring by the sum of the coordinates modulo three cycles through all colors on each of those directions, and their two-color subsequences alternate.

## Verification boundary

[Ruler.lean](Ruler.lean) uses `Std`. Its `Local` assumes one output and one enabling relation per direction. The output type allows a color or the empty value. An ignored site forwards the predecessor's signal. An active color must be enabled by the predecessor and disabled by its own output. Take equality with the active color in group one, inequality in group two. The file derives the endpoint condition, checks the block and overlap cases with kernel reduction, proves descent and excludes every nonzero integer period. [Boundary.lean](Boundary.lean) proves that at most one array of colors and six outputs obeys the finite square rules with the given seeds and exact predecessor coordinates. It uses induction on column and then row. The record packing, interpretation in the signal interface, existence by (1) and graph lift are hand arguments.

[grid.py](grid.py) tried all 18 records at each of 73,973 sites over 39 sides, including sides one through 33 and neighbors of 64 and 128. Each site had exactly one choice, and it matched (1). Across sides one through four the script also substituted each of the 192 original tuples at each site. Only the unchanged record passed the whole square at each of the 30 sites, in 5,760 trials. It also checked each coloring of each quotient given by horizontal period $w$, height $u$ and a horizontal twist in $`0,\ldots,w-1`$ on vertical return, with $`wu\le9`$. These presentations suffice by taking the order of the horizontal shift and the first positive vertical return to its subgroup. All 382,701 colorings on the 69 presentations failed cyclic alternation, including the thin cases. The cycle test also rejects a single active site when followed back to itself.
