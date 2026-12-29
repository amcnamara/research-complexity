# Moving one observation

Use [the rim convention](windows.md). Write $`(i,j,h)`$ for the bit testing label $h$ at displacement $`(i,j)`$, also set on the outside symbol. Below are two fixed masks at radius nine. Both are independent of the graph, the face and its selector.

```math
\begin{aligned}
S_{14}=\{\ &(-5,-9,2),(-3,-9,1),(1,-9,1),(9,-9,2),\\[0pt]
 &(9,-8,2),(9,4,2),(9,8,1),(8,9,1),(5,9,1),\\[0pt]
 &(-7,9,1),(-8,9,1),(-9,8,2),(-9,-2,2),(-9,-5,2)\ \},\\[0pt]
S_{16}=\{\ &(-5,-9,2),(-3,-9,1),(7,-9,2),(9,-9,2),\\[0pt]
 &(9,-8,2),(9,-6,1),(9,4,2),(9,8,1),(8,9,1),(5,9,1),\\[0pt]
 &(-5,9,2),(-7,9,1),(-8,9,1),(-9,7,2),(-9,-2,2),(-9,-5,2)\ \}.
\end{aligned}
```

In raw names both masks give constant width with zero repeats for every valid graph. The second works even after **every** whole-cube change $H$ fixing zero and the literal first bit with inverse rows of bounded size. Replace just $`(-5,-9,2)`$ by $`(9,0,2)`$ in either list. For the same [six-local paired family](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-trusted-face/window.md#the-fixed-family-and-the-whole-set-of-full-faces), each modified list forces $`\Omega(m)`$ distinct repeats at polynomial width. This holds after every $H$ of bounded forward and inverse row sizes. Maps, order and widths are chosen for the description before seeing the candidate. Explicit tables for both changes cost $`O_H(d\log(d+1))`$ bits with the subscript denoting fixed row caps.

There is also a comparison with whole labels omitted on a **contiguous arc**. Start with all 72 sites. Losing $`(9,j)`$ for $`-1\le j\le2`$ leaves $`S_{16}`$ intact. On a complete candidate shell these four sites are constant zero for each of the four type residues inside the tiling, by the 27 allowed tile words. Losing instead $`(i,-9)`$ for $`-8\le i\le-5`$ hides the paired positive face. For a bottom candidate the latter arc runs from the preceding column across the seam at $`i=-7`$ into the turn tile. Both masks supply **136 bits**. The same upper and lower results apply, including after bounded changes in both directions.

## Why sixteen bits tolerate changes of names

The fourteen-bit test uses [diagonal equality](windows.md#one-pass-in-raw-names). The sixteen-bit test only needs a constant number of address bits. Retain the type check, but use just

```math
X=A+16i+a,\quad Y=1+16j+b,\quad i\equiv j\pmod4,\quad
48N\le X\lt80N,\quad 0\le Y\lt40N.
```

These conditions need the low six bits and at most the top four bits on each axis, using the fixed residues of the constants. For $`N\ge2`$ every genuine full address meets them, and $`X+Y\le120N-2`$ leaves room for the shell even toward the hypotenuse. Handle the sole smaller dimension by a finite lookup. Bottom overflow is possible. If $`Y\lt9`$ then $Y$ is exactly $`1,8,0,8`$ in type order $`B,R,T,L`$. For each type, **every** local yes word has a selected zero bit at an offset strictly below the base in that case. Consequently no such actual word, with all those bits one, can hit the yes table. For $`Y\ge9`$ these residues imply $`j\ge0`$ and $`Y\ge16`$. At $`j=0`$ only type $T$ remains and the shell stays above the source tile’s bottom edge.

Extend the tile indices conceptually to all integers with no extra ordinary routes. The bottom entry at the source is represented by the single edge from index $-1$ to zero. Its horizontal part and its own start lie below the observed rows. Above the base the same labels therefore result even in windows containing the source or extending beyond the finite array. If $`i=j`$, the 1,298 patterns cover the window, and a middle tile beyond the array is empty.

If $`i\ne j`$, the two three-index intervals around $i$ and $j$ are disjoint and ordered. A row meets the window only to turn at a local column or to cross the whole window toward the other interval's far side. The same holds for incoming columns with reversed order. Choose a partial matching of local turns and independently through or absent for each unmatched row and column. These are exactly the two extra enumerations in [views.py](views.py) with `direction` equal to one or minus one. The dummy separation five gives the same signs on every tested side as any separation of at least four. No such middle tile is one-sided. The projection $`S_{16}`$ separates every local yes word from all of these no words as well as the diagonal no words. These comparisons and the bottom check are verified in [arcs.py](arcs.py).

Thus the scan may take the union of the inverse supports of the finitely many bits just used. Store this constant number of physical bits in one pass and evaluate the test once. All other slots may be scanned once in the same sequence. No exact equality of long coordinates is being assumed.

## The paired family alone

Use the [three regular pictures and exceptional origin](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-trusted-face/window.md#exact-shell-test). In a regular square, write $P_-$ and $P_+$ for the supports of the one-way words on the shell about the negative and positive sites respectively. At nine the **entire** supports are

```math
\begin{aligned}
P_- &= \{(9,7,2),(9,8,2),(9,9,2),(8,9,1)\},\\[0pt]
P_+ &= \{(-7,-9,2),(-6,-9,2),(-5,-9,2)\}.
\end{aligned}
```

At each radius two through nine the two supports are nonempty and disjoint. This is a computation on the one-way word, independent of the input length. For this family the complete raw criterion is to hit **both** supports. Thus the minimum is two bits on every one of these shells.

* If both are hit, require the correct address shape, compare the two data arrays and test one selected positive bit of the appropriate support. On a regular shape the address is inside the board. By the [spacing argument](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-trusted-face/hidden.md#which-products-are-forbidden) a positive bit forces the pair to be occupied. The only possible false positive left there is a two-cycle. Check for corrected constancy separately in each level in the same scan that compares the two arrays, reading them in corresponding pairs level by level. This tests the condition $C$ of [the local proposals](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads/pairs.md#local-proposals) at constant width. Reject if $C$ holds. The unique exceptional positive address is checked in parallel. Both sign templates use the same data slots. This proves the raw claim even if the observed bits by themselves fail to distinguish the cycle.
* If a support is missed, the entire selected word at that regular one-way site is zero. The [hidden-site proof](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-trusted-face/hidden.md#pay-once-for-each-necessary-correlation) applies bit by bit. On both single-shore families of yes inputs use the same zero extension. Guard all selected bits across the blocks at a cost bounded by their count times the inverse row cap. Failure of the decoded batch test implies an empty location with exactly those true bits, even on a mixture with unequal horizontal and vertical data. Hence every product of a replay record still decodes to the required batch condition. The cited bound (1) gives linear distinct repeats at polynomial width, since the selected count is constant. This uses actual no words and allows arbitrary answers on corrupted observations. Both exchanges and the second missing arc miss $P_+$.

This paired obstruction is sensitive to a **single** true absolute coordinate at any one retained site. Charge $`m+7`$ bits and an outside flag. On either regular shape the spacing guard absorbs the bounded offset, so the horizontal coordinate contains another copy of the horizontal data. Compare both primaries in the left incidence order and use that extra copy in the right incidence order, interleaved by batch. This checks equality, the two shore tests and both regular templates at constant width with zero repeats. A vertical copy works with roles interchanged. The separate origin test stays in parallel. The [copy calculation](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-trusted-face/copies.md#supplying-actual-coordinates) also gives an allowed involution of row size two in both directions. XOR each copied data slot with its corresponding primary slot, leaving all others unchanged. On hidden yes words the copies become constants. Undoing the XOR supplies true coordinates on the same block mixtures, so the lower bound returns. This last sensitivity is specific to the paired family.

The earlier hidden-site bound is used at the cited revision, with its product and asymptotic premises. The finite checks do not independently verify that bound.
