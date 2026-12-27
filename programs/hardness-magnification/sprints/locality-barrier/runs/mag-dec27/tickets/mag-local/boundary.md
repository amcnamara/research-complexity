# Shared queries at the first feasible depth

**Candidate hand proof.** Keep the [exact list model](image.md) and now take $`d=b=2w`$. Write $`K=|F(D)|`$ and $`t=b\lfloor\log_2 K\rfloor`$. Suppose $`t\lt m/8`$. Put
```math
P=\binom{m-t}{2}.
```
The following three counts have different meanings.

1. At least $P$ output bits are different nonaffine functions of the original input. Even a redesigned ordinary circuit computing this same map requires at least $P$ gates, allowing free fan-out. In fact the functions are distinct even up to complementation.
2. The union of all parity queries must contain at least $bP$ different linear parts. On **one common input**, evaluating the chosen trees along their prescribed paths encounters at least this many, counting duplicate queries once. This counts the given tree evaluations. Jointly inferring replies by linear algebra is a different model.
3. With a common linear sketch exposed to every bit and arbitrary subsequent computation, the exact minimum sketch rank for distinctness is $`N-b`$. The word differences to one reference attain it. Conversely the common kernel preserves $D$. Translations preserving $D$ must shift every position by the same word, since two different shifts create a collision on some distinct pair, which can be completed to a distinct list. Hence the kernel dimension is at most $b$.

For a polynomial-length map to the fixed $`n^2`$ yes slice, $`t=O(w^3\log(w+2))=o(m)`$. Thus at this depth even the **output length** is at least $`(1-o(1))\binom m2`$, and so is the gate cost of the encoder. The pair construction in [the image proof](image.md) matches the leading query count. Its ordinary upper bound still has a factor of order $w$ above this gate lower bound. These charges are for realizing the map before the decision circuit. They cannot be added as a lower bound to the cost of the decoder, or imposed on a redesign of the composite decision alone.

## Rigidity of an exceptional leaf

Use the smaller-image iteration of the [image proof](image.md) at depth $b$. It needs no cube hypothesis to reach a space $A$ of codimension $`c\le t`$ meeting $D$ on which **all yes images coincide**. Use its embedding $E$ of $`s\ge m-c`$ free words, with forbidden set $B$ of size at most $`2c\lt m/4`$. This is one embedding for all pairs. Fix a row and column disjoint from $B$ as in that construction. Let $`G=F\circ E`$ and let $y$ be the common yes image. Any list of distinct free words avoiding $B$ gives $`G=y`$.

For any unordered pair $`i,j`$ of free positions, choose the row for $i$, the column for $j$ and park all other free words at distinct values outside their union and $B$. Call the list where $`i,j`$ both occupy the intersection $z$. The list $`E(z)`$ has a collision. Choose a bit $g$ of $G$ that differs from its value in $y$ at $z$. Substitution of $E$ into the corresponding output tree yields affine queries on free words. Let $L$ be the affine cell of the path followed at $z$.

**Claim.** $L$ is exactly the space where words $`i,j`$ agree, on the entire free input cube.

First, the $b$ coordinates allowed to vary on the row and column are the column bits of $i$ and the row bits of $j$. On their cube $L$ contains only $z$, since every other point is a distinct list avoiding $B$. The path therefore has exactly $b$ queries with an invertible coefficient matrix in those $b$ coordinates. On $L$ those coordinates are affine functions of all remaining bits, which are unrestricted.

Next hold the row of $i$ and column of $j$ at their original indices. Vary any one parked word, keeping all other parked words fixed. For more than half its $`m^2`$ possible labels it avoids the row, column, $B$ and all other parked words, since fewer than $4m$ labels are excluded. For each such choice the two solved words have to coincide. Otherwise the list is distinct and avoids $B$, impossible on $L$. They therefore both occupy the same original intersection. An affine vector function constant on more than half its domain is constant everywhere, since any nonconstant coordinate is balanced. Thus every coefficient on this parked word is zero. Repeat for every parked word. The affine dependence on them vanishes for **all** settings of the two remaining half-words.

Finally choose the row index of $i$ and column index of $j$ freely and uniformly. Each solved word belongs to $B$ with probability at most $`|B|/m`$, since one half of it is uniform. With probability greater than one half both avoid $B$. For every such choice the two solved words must agree. If they differed, one could fill all parked words distinctly away from these two and $B$ without changing the solution, again impossible. Their affine difference vanishes on more than half the settings and hence identically. This proves inclusion in the equality space. Both spaces have codimension $b$, proving equality.

## What can be shared

A single output tree cannot serve two pairs at their chosen collision witnesses. Their equality spaces are different and meet at the all-zero free list. Distinct leaves of a deterministic tree are disjoint. More strongly, the bit assigned to a pair agrees with its yes value at every other pair's chosen witness, since a deviation there would force a second such leaf. On distinct lists avoiding $B$ and on the chosen witnesses, the bits after normalization by their yes values therefore include an identity matrix of deviations. Each such bit is nonaffine even on its own crossed cube, with a single exceptional point among $`2^b`$ inputs. These facts survive pullback to the original functions, giving the first count.

Each of the $b$ independent path rows annihilates the equality space. Thus its linear part uses the same nonzero mask in slots $`i,j`$ and zero elsewhere. Different unordered pairs have disjoint sets of such masks. A common original query up to offset would pull back to the same linear part. Moreover $`E(0)`$ follows every indicated path, proving the second count. If a circuit explicitly materializes every indicated original affine query, at most $N$ linear parts can come from input wires, so it needs at least $`bP-N`$ gates just for these signals. This last estimate assumes explicit materialization. It gives no such gate bound under arbitrary redesign.

The conclusion about a common input needs actual trees or disjoint leaves, beyond the certificate version of the smaller-depth bound. A certificate cover may overlap, and the argument uses a different output for each pair only after excluding overlapping leaves.
