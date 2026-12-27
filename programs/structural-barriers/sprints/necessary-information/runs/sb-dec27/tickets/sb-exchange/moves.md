# An unbounded number of labels can be necessary for a repair

**Candidate theorem.** Fix any positive integer $r$. There exist fixed $p=t$ and $b=1$ such that, for every even $h=2k\ge14$, some width-minimizing supplier partition costs $k+1$ common bits. **No sequence of width-preserving changes, each replacing at most $r$ label boxes, can lower that price.** A change may alter all coordinates of its chosen boxes and use arbitrary new subsets. Yet a single operation involving just two index positions of one coordinate, acting across sufficiently many labels, lowers the cost to $Q=K=k$.

The bound on $r$ here is independent of $p$. The result does not preclude an exchange using a number of labels depending on $p$. It gives a reason to distinguish locality in the number of labels from locality in the number of columns. The proof uses cube tilings of Lagarias and Shor and the [parent switch](../sb-residues/faces.md#why-a-single-optimal-vertex-can-mislead). The threshold $h\ge14$ leaves room for the chosen finite family of cuts.

## How much of a tiling must change?

Since $2^t k^t=h^t$, every width-$k$ cover with this budget is a partition into products with all sides of size $k$. The same holds for the original supplier cells, since otherwise enlarging them would lose volume or introduce overlap. Two boxes must have complementary sides in some coordinate. Indeed, disjoint products have disjoint sides somewhere, and those sides are half the alphabet.

In each axis identify each half with its complement to obtain an unordered cut. The **signature** of a box is its tuple of cuts, without the orientations. Within one signature the distance between two boxes is the number of opposite orientations. Suppose boxes of equal signature in a given tiling have pairwise distance at least $D\ge2$.

**Claim.** Any change to a genuinely different tiling must replace at least $D+2$ boxes, even after freely renaming labels.

Cancel all unchanged boxes. Use a Boolean variable for each axis and cut that occurs on either side of the change. A box now fixes a bit at its cut in each axis, with the bit recording its chosen half. Each of the two complete tilings still partitions this larger Boolean cube. The disjointness witness is preserved, and the volume fraction of each box is $2^{-t}$. Cancelling common boxes therefore leaves equal unions on this cube. This argument allows new cuts unrelated to the old ones, even when the original alphabet does not realize independent choices of its cuts.

Fix a new box in the uncancelled part. Intersect the old partition with this box. Each nonempty intersection is a Boolean subcube. It fixes one additional bit for each axis where the old and new cuts differ. The other axes have identical oriented sides. The number of extra fixed bits is positive, since an identical box would have been cancelled.

Take a piece with the maximum number $m$ of extra fixed bits. Restrict to the cube on just those $m$ bits by fixing all others to values from that piece. The chosen piece becomes a singleton. The restricted pieces partition $2^m$ points. All nonsingleton pieces have even size, so another singleton exists. Its original piece fixed at least the selected $m$ bits and hence exactly those bits by maximality. The two old boxes therefore have the same signature. They differ on at least $D$ bits of the selected cube, so $m\ge D$. This is the parity observation underlying [Filmus et al., v4, Lemma 2.12](https://arxiv.org/pdf/2212.14685v4#page=5). The existence of a pair in one signature also follows from [Kisielewicz, v5, equation (2.5)](https://arxiv.org/pdf/1304.1639v5#page=10).

The $m$ neighbors of the first singleton lie in distinct pieces, since a subcube containing two such neighbors would contain the center. Neither singleton counts as one of those pieces, since the second is at distance at least two. This proves the claim. The first nontrivial step in any sequence has to satisfy it.

## The auxiliary coordinates

For every integer $j\ge2$ take

```math
d=8j^2+24j+10,\qquad D=2j+1 .
```

Use [Lagarias and Shor, 1994, Theorem 6.1](https://link.springer.com/content/pdf/10.1007/BF02574014.pdf#page=26), also in the [authors' version](https://math.mit.edu/~shor/papers/cube-tilings.pdf#page=32). Their unit-cube tiling in dimension $d$ has centers on the quarter lattice, is periodic modulo two in each axis, and has no pair sharing a full face of dimension greater than $d-D$.

Reduce centers modulo two and multiply by four. There are $2^d$ center words on eight letters by volume on the torus. Any two differ by four modulo eight somewhere, since otherwise appropriate lifts would have intersecting interiors. Each axis therefore needs at most four unordered cuts, with opposite letters represented by complementary halves. If two words use the same cuts throughout, choose lifts with center differences zero or one in absolute value. They share a full face whose codimension equals the number of differences. Thus that number is at least $D$. The source gives this distance only for words with the **same cuts**. This is exactly the hypothesis in the claim.

For a smaller concrete test one may take $d=10,D=3$ by [Appendix A, Table A.1](https://math.mit.edu/~shor/papers/cube-tilings.pdf#page=40). This example uses just two cuts per auxiliary axis and has $t=p=14$ after the construction below. It resists replacing up to four boxes at once.

## Put sixteen copies behind the switch

Use $t=p=d+4$. Split axes two through four into halves, giving eight blocks. In each block split the first axis into two halves as follows. Take two disjoint common sets of size $k-2$ and four extra positions. On the left use the first common set and one pair of extra positions. On the right use the other common set and the complementary pair. Use all six pairs on the left over the eight blocks, repeating two. This gives sixteen prefix boxes.

Over each prefix box put a full copy of the auxiliary tiling. In each auxiliary axis pair up the $2k$ letters and use cuts whose two halves are transversals of these pairs. There are $2^{k-1}\ge64$ unordered cuts of this form. In the first auxiliary axis give the sixteen copies disjoint sets of four cuts each. In the others just use four distinct cuts per copy. Map opposite letters to opposite sides. Disjointness within a copy is preserved by complementary sides and its volume sum is full. Distinct copies can never have the same signature. Within a copy equal signatures have distance at least $D$. The claim now applies, and $j$ can be fixed large enough for $r\lt D+2$.

## The two prices

Before any change, fix the decoder outputs at the $k-2$ left common positions. Every setting requires at least four rows because the table is arbitrary. At cost $k$ bits exactly four would be available at every setting, and they would have to cover all six pairs on four binary columns, [which is impossible](locked.md#why-all-first-projections-fail). The price $k+1$ suffices. Reuse $k-2$ bit positions on the two common sets, and use three bits to produce the four extra positions with even parity. For axes two through four use offsets within halves. For each auxiliary axis use the index of the letter pair, since every used side is a transversal. The same report numbers can be reused independently by axis. There is no label header.

Designate one index in each common set. The [two-column exchange](exchange.md#exact-two-column-rule) can swap them separately by block, acting on **all** auxiliary labels over the affected prefix boxes. For each tuple on the other coordinates exactly one left and one right label survive in its block. Even if their auxiliary cuts differ, these two labels still divide the first axis after the changes.

For completeness use $k-3$ shared bit positions for the remaining common sets, and three independent bits with coordinate forms $a,b',c$. The two designated indices get $a,b'$ respectively. The four extra positions get

```math
a+b',\quad c,\quad c+a,\quad c+b' .
```

Give the pair avoiding $a+b'$ a designated form different from its sum. Its three forms are independent, as are the three on the complementary side, which has a form involving $c$, the form $a+b'$ and the other designated form. Thus all first sides are covered at cost $k$. No other axis changed. This proves the theorem and illustrates why counting changed labels and counting changed columns give different conclusions. The whole layout also admits the elementary product redesign.

## Scope of checks

[Move.lean](Move.lean) verifies the second singleton from the parity premises (`partner`) and the injection of the two special pieces and all neighbors into the piece set given subcube closure (`many`). Both use `propext`, `Classical.choice` and `Quot.sound`. The translation into independent bits, the signature argument and the decoder construction are hand proofs. The unbounded auxiliary family uses the cited theorem.

[move.py](move.py) builds the ten-dimensional auxiliary code from the numerical blocks in Appendix A, deriving the primed block by a reflection and the odd blocks by translation. It checks all 523776 unordered pairs, including 768 equal-signature pairs with minimum distance three. It checks the availability of the 64 distinct cuts and both report constructions at $k=7,8,16$. Run `python3 -B move.py`. It does not enumerate the unbounded auxiliary family or possible sequences of alterations.
