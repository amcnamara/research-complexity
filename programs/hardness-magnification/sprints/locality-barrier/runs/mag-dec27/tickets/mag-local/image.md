# A sharp parity depth for sparse encodings of distinct lists

**LOCAL · local · candidate hand proof.** Let $`w\ge 16`$, $`b=2w`$, $`m=2^w`$ and $`N=bm`$. Let $D$ consist of the ordered lists of $m$ distinct $b$-bit words. Work on the whole binary cube. Let $F$ have any finite fixed number of output bits. Assume $`F(D)`$ and $`F(D^c)`$ are disjoint, equivalently there is an exact decoder of unrestricted cost. Each output has its own deterministic parity decision tree of worst-case depth at most $d$. An affine bit on the entire input costs one observation and can depend on all earlier replies on that path.

**Result.** Put $`K=|F(D)|`$. Depth zero is impossible. For $`1\le d\lt b`$,
```math
\log_2 K\ \ge\ \left\lceil\frac{m-1}{d}\right\rceil .
```
The argument even permits each bit value at each input to have its own monochromatic affine certificate of codimension at most $d$. The certificates need not come from trees. At $`d=b`$, one equality flag per unordered pair gives $`K=1`$. Below we also attain this depth for an exact many-one map to the fixed decision slice.

## An affine restriction with two free words

Let $A$ be an affine subspace of codimension $`c\le m-2`$ containing some $`x\in D`$. View its defining system as $`Hz=h`$ with $c$ independent rows and columns grouped by word. For a set $S$ of word positions put
```math
\delta(S)=c-\mathop{\mathrm{rank}} H_{\bar S}.
```
Here the subscript retains just the indicated blocks of columns. Choose $S$ maximizing $`\delta(S)-|S|`$. The empty set gives zero. Freeze the positions of $S$ to their distinct values in $x$. On the $`l=m-|S|`$ remaining positions the rank is $`q=c-\delta(S)`$, with $`l-q\ge m-c`$. For every subset $T$ of these positions, deleting $T$ from the residual system loses at most $`|T|`$ rank by maximality.

Thus one can choose $q$ independent pivot columns from **different** residual words. Indeed, to every residual block add the same $`l-q`$ dummy vectors forming a basis in a new direct summand. The rank of the augmented union for any nonempty $J$ of the $l$ blocks is at least
```math
q-(l-|J|)+(l-q)=|J|.
```
The independent representatives theorem gives $l$ independent choices, one per block. Exactly $q$ must be real columns by the two dimension bounds. This is the vector version of [Rado's theorem (1942)](https://doi.org/10.1093/qmath/os-13.1.83), as stated in [Efremenko and Itsykson, CCC 2025, Theorem 17](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.8/LIPIcs.CCC.2025.8.pdf#page=11). Block closure and separate pivot blocks are established tools in lifting over parities.

Regard the word alphabet as an $m$ by $m$ array, with row and column each specified by $w$ bits. Choose one row and one column that both avoid all frozen labels. There are fewer than $m$ frozen labels. In each pivot word allow a pair of values differing only in its pivot bit. Choose these pairs disjoint from one another, the frozen labels and the chosen row and column. For any specified pivot bit the candidate pairs partition the alphabet into $`m^2/2`$ pairs. At each step fewer than $4m$ labels are excluded, so a pair remains. Fix all nonpivot bits in the pivot words accordingly.

This leaves $`s=l-q\ge m-c`$ completely free words. **Every** assignment to them extends affinely into $A$ by solving for the $q$ pivot bits. The frozen part leaves a consistent right hand side, and the pivot columns span the residual column space. Denote this affine embedding by $E$. If the free words are distinct and avoid the set $B$ of frozen labels and both possibilities at every pivot word, then $E$ lands in $D$. We have $`|B|=|S|+2q\le 2c`$. A repeated free word always gives a collision. These statements require no converse about free words hitting $B$.

Vary two free words over the chosen row and column independently. Give all other free words distinct constant values outside the row, column and $B$, possible since at most $5m$ labels need be avoided. This gives an affine cube of dimension $b$ in $A$ with **one** point outside $D$, when both moving words equal the intersection. The two moving half-words are recoverable from the list, so the dimension is exact.

## Cutting the image in half

Suppose first that $F$ is constant on $`A\cap D`$. At the unique collision on the cube some bit must differ from this common codeword. Follow only its path at that collision. Intersecting the path equations with the cube leaves dimension at least $`b-d`$, since each answer imposes one affine equation. Every point of the intersection follows that path by induction on the queries. For $`d\lt b`$ there is a second point, necessarily in $D$, a contradiction.

Start with the full space. Whenever two yes images remain, choose a bit separating two of them and select the smaller **nonempty set of images** under this binary split. Take one yes witness for an image on that side and follow the chosen bit's path. Intersect the current space with its equations. The new affine space still contains that witness, its codimension increases by at most $d$, and its yes image has at most half as many elements. The two paths on opposite sides may be unrelated. Nothing requires a translation to respect either path.

After at most $`\lfloor\log_2 K\rfloor`$ steps the yes image is a singleton on an affine space of codimension at most $`d\lfloor\log_2 K\rfloor`$. By the cube argument this codimension must be at least $`m-1`$ if $`d\lt b`$. This proves the claim. In particular this proof avoids both the entropy estimate and the global span of all nodes in a tree in the [opening comparison at the starting revision](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/hardness-magnification/BASELINE.md).

The codimension cutoff of the cube argument is exact. Impose $`m-1`$ equations saying that the first bit is common to all words. This space meets $D$. On it any collision persists under fixing the other $`b-1`$ pair differences, so a $b$-cube through that collision cannot have just one bad point. This does not assert optimality of the image bound at every $d$.

## The decision slice and the boundary construction

Take a single deterministic map to an $`M=2^n`$ entry table, with distinct lists mapping to yes and all other lists to no at De Morgan size threshold $`n^2`$. Counting described circuits in topological order with at most two predecessor indices per gate gives $`\log_2 K=O((n^2+1)\log_2(n+2))`$. For any fixed polynomial length bound in $N$, we have $`n=O(w)`$. The lower bound for $`d\le 2w-1`$ is at least $`(2^w-1)/(2w-1)`$, larger for all sufficiently large $w$. No uniformity is needed.

Conversely choose $`n=3w`$ and a fixed table $`H_*`$ on $w$ variables requiring more than $`n^2`$ gates even with input constants. Such a table exists for large $w$ by the same count since $`2^w`$ dominates $`O(w^2\log w)`$. Index blocks by the first $2w$ address bits, assigning one block per unordered pair with unused blocks zero. In each assigned block output $`H_*`$ if that pair is equal, otherwise zeros. The length is $`m^3`$. Each nonzero template entry uses one equality flag, testable by $b$ bit differences. All distinct lists give the zero table. Any collision exposes $`H_*`$ by hardwiring the block address, ruling out a circuit of size at most $`n^2`$. Choosing the table is nonuniform. No efficient uniform construction of hard tables is assumed.

With free fan-out each output copy of a flag can reuse its wire. The displayed implementation computes $`b\binom m2`$ different two-input differences, each with a constant number of binary De Morgan and unary negation gates, and combines them with $`O(b)`$ gates per pair. The number of gates is $`O(bm^2)`$, separate from the $`m^3`$ output positions. If a circuit for the exact decision slice costs $C$, substitution gives a distinctness circuit of size at most $`O(bm^2)+C`$. This supplies no ordinary lower bound for the decision slice or class separation.
