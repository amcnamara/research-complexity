# Exponential side in the entire printed length

This printing refinement applies to every [board under consideration](counts.md#geometry-and-signs), independently of the labels and promises. It matters because a construction exponential in a witness width can still have much shorter sides than $`2^{\Omega(N)}`$ when gate indices are charged.

For any valid print of length $N$ choose $`l=(N+1)^2`$ and $`L=2^l`$. Keep $t$ and $R$, replace $S,W$ by $`S'=LS,W'=LW`$. At each interior vertex $`(X,Y)`$ take the **old effective label** at

```math
 (\lfloor X/L\rfloor,\lfloor Y/L\rfloor).
```

This includes the old boundary overrides inside the new circuit. Use the prescribed new boundary on the exterior, including only the two exceptional unit-spaced vertices $`(W'-1,0),(W',0)`$ on the bottom.

**Claim.** All full triangles are in bijection, with the same signs, cell halves, box indices and triangle indices. The cell map is

```math
 (x,y)\longmapsto (L(x+1)-1,L(y+1)-1).
```

With pure projection a full face needs both projected coordinates to change across its cell. Otherwise at most two distinct old vertices occur. For each old cell there is just one new cell with both changes, as displayed. Its four labels are the old four in the same order, and its column and row within the enlarged boxes end in the same old intervals. This uses the same diagonal throughout.

The override agrees with pure projection on the vertical sides and the top. On the bottom the projected row at $Y=1$ is constant zero on $`[W'-L,W'-1]`$, constant one on $`[W',W'+L-1]`$ and two elsewhere. These are vertex intervals. Cells with both bottom labels two would need both zero and one on their upper edge to be full. Only column $`W'-1`$ has that upper edge, and there both bottom labels are binary. In the adjacent columns $`W'-2,W'`$ the upper labels are respectively both zero and both one, and the lower edge has only that binary label and two. Thus the new bottom row of cells adds no full face. It contained none under pure projection since $`L\ge2`$. This proves the claim even if the old exterior edge was itself incident with an answer.

The address map applies to any supplied witness and requires no witness search. Every box keeps its unsigned count and charge, and the promises and decision are unchanged in both directions. In particular we have not enlarged the radius in box units or replaced the literal half by an arbitrary coloring.

**Print accounting.** Wire the high coordinate bits directly into the old gate list and implement the old boundary comparisons and label selection with $`O(p+q)`$ gates. The number of gates is $`g'=g+O(p+q)`$, independent of $l$. The new list uses $`p+q+2l`$ declared inputs. In the [binary format](counts.md#from-a-board) the header and any new witness cost $`O(N+l)`$ bits. Including every input, gate, wire and output gives

```math
 N'=\Theta(l+N)+O(N\log(l+N+2))=\Theta(l).
```

Indeed the header and input fields alone give the lower bound and $`g+p+q\le N`$. Thus $`S'=2^{\Theta(N')}`$. The map has polynomial time and output length, using shifts on binary strings. First pad the original list as needed for the unsigned cap. This establishes the strict exponential version of the reductions to large boxes, with or without a witness.

[scale_check.py](scale_check.py) checks all labelings at the smallest test width and selected explicit boards at legal width. It compares entire oriented address lists, including cases failing agreement. The bijection is independent of that promise.
