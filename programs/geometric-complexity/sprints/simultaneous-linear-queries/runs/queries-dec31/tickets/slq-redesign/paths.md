# Undoing the earlier compulsory graph by repeated differences

The [previous construction](https://github.com/amcnamara/research-complexity/blob/5e4d5d80b509749b6918f7ea52d628b2f9da4ad0/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span/relative.md) imposes a large overlap charge on near-shortest policies for groups containing every selected reading individually. It is a useful first test of redesign. Here a logarithmic number of rounds of two-input operations removes its entire graph contribution. There is no dependence on the precision of the real mask entries.

## A common list with predictable cancellations

Use the published [path, chord and tag arrangement](https://github.com/amcnamara/research-complexity/blob/5e4d5d80b509749b6918f7ea52d628b2f9da4ad0/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span/forced.md#graph-colors-and-column-coordinates), with the larger parameters in the first link. Write $n$ for the number of vertices, $`m=16n-1`$ for the number of edges, $q$ for the number of colors and $k$ for the constant number of carry anchors per vertex in that version. The properties used are

```math
        n=o(u^2),\qquad mq^2\le u^3/4,\qquad\space
        q=O(u),\qquad h_{\rm special}=O(n/u)=o(u)
```

where $`h_{\rm special}`$ is the number of special output columns. In the transformed coordinates of that construction, each edge $`i\to j`$ at colors $`c_i,c_j`$ carries

```math
                   w_{i,c_i}-w_{j,c_j}+b_{ij}.
```

For path edges $`b_{ij}=0`$. For a chord it is the unit at its own anchor, plus its owner's color times that owner's tag unit on marked chords. Choose a consistent coloring on every query. One may use the actual prescribed colors and any required individual tag corrections, or the color-zero fallback. This is a choice of policy in the supplied dictionary. No claim is needed that a competing near-shortest policy uses consistent colors at every vertex.

Let $`p_1=0`$ and $`p_j`$ be the sum of the first $`j-1`$ selected path readings, viewed as matrices. Thus $`p_j=w_{1,c_1}-w_{j,c_j}`$. Compute these prefixes by doubling. Initially the array holds zero followed by the individual path edges. At round $r$ starting with zero, add to each entry its old predecessor at distance $`2^r`$ if present. The new entry is a sum over the last at most $`2^{r+1}`$ edges of its prefix. After $`\lceil\log_2 n\rceil`$ rounds the sums are complete. At any round the value at a position depends on at most two endpoint colors, even though different sums have overlapping supports.

Replace each selected chord by its difference from $`p_j-p_i`$. This leaves exactly $`b_{ij}`$. Use the original carry, completion and any needed tag readings. Every path compensation has now been performed inside the changed readings. Indeed the old path coefficient at a cut was minus the sum of the chord coefficients crossing it. Thus for each $z$ the new list gives precisely the previous total, even for chords in different output columns. With no path readings needed in the terminal list, its special part has at most $`15n+kn+O(n)=O(n)`$ entries. The total access stays $`O(t(v)+n)`$ in the notation of the parent. The ordinary part and its decoder are unchanged.

## Width, rank and angles

The intermediate path and chord differences require at most $`O(nq^2\log n)`$ variants if every round is materialized. The endpoints and the round determine the interval. Combining the intervals only for consistent colors suffices. These are proof operations. For an actual dictionary store just the final forms. Unmarked anchors have one variant and each marked anchor at most $q$. Carry anchors use fewer than $`2u`$ choices each. Total special width is $`O(n(q+ku+1))=o(u^3)`$, within the cap with the original ordinary store of size at most $`u^3/4`$. Enumeration of all colorings would grossly overcharge. A label description of logarithmic length suffices, so the special contribution to the sum of activation probabilities times log inverse probabilities is $`O(n\log u)`$.

Before any further quotient the selected special forms are independent. Pivot on each chord anchor, carry anchor and completion coordinate, and lastly on any separate correction tags. They therefore cost their exact rank. To see the effect on the angles, use the original change to transformed coordinates and multiply the tag coordinates by $`u^{-6}`$. All other coordinates stay unchanged. A nontag form now has just its unit plus at most one tag coefficient of magnitude $`O(u^{-4})`$ since $`|qe|\le qu`$. Two distinct normalized forms have inner product at most $`O(u^{-4})`$. Thus even the crude estimate $`O(n^2u^{-8})=o(1)`$ bounds the ordered overlap of this part. This invertible rescaling is an angle test. It need not satisfy a projector balance cap.

For the actual balanced test, give the entire special column space for free, of dimension $`u h_{\rm special}=O(n)=o(u^2)`$. All the changed special readings vanish for **every** common map killing that space. Thus the mean output dimension modulo this space is still $u$, while every surviving contribution to overlap or activation entropy comes from the ordinary list alone. Equivalently one could have dropped the original special list without using the prefix construction, since the masks cancel there. Dropping that whole list is justified by its decoding identity. Individual raw masked readings may extend far outside the special space.

The [balanced test](balanced.md) then applies to the ordinary spans. It gives no inexpensive formula for the remaining directions. This is why the [new obstruction](shared.md) uses many independent conditional mask spaces. The graph calculation also shows the difference between a long final support and a large number of adjustable coefficients. Each prefix may depend on order $n$ original readings but uses only signed additions.

## Exact tests

Run `python3 -B programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-redesign/test.py` from the root. The script uses only integers and rational arithmetic.

* It evaluates two leading stage counts in [the address calculation](addresses.md) at $`\log_2 t_0=4096,8192`$. The two output lengths are respectively $`45144,220`$ and $`90200,220`$. The column products have bit lengths 31,645 and 63,083. It checks the signed magnitude inequality, summand counts and sufficient storage inequalities without constructing the ambient arrays.
* At $`u=8`$ a toy masked coordinate scheme uses 512 dense readings. Each of eight rows has four possible blocks indexed by the query entry modulo four. Every list has 128 labels. The script recovers all 256 possible scaled coordinate choices and checks output coefficients including the edge of the alphabet. For all 32 blocks the successive differences retain rank 16 and have ordered overlap above eight. Projection off one complete active mask span exposes orthogonal coordinates on that block. These are structured integer masks. No finite test supplies the generic independence or small-quotient estimates of the theorem.
* A triangular prefix basis in dimension 16 uses 31 change coefficients to become orthonormal. An invertible shear makes the ordered overlap $`1600/101`$. This tests the danger of carrying a pre-balancing angle estimate through an arbitrary change of coordinates.
* The path test has eight vertices, two matchings, two colors and one marked chord owned by each vertex. It checks all 256 colorings, 2,048 overlapping path cancellations and only 16 distinct final chord variants. All changed lists with the separate tag units have rank 24. On the constant colorings, shrinking tags by $`1/4096`$ brings ordered overlap below $`1/10000`$.

The exponent and uniform rank conclusions in the proofs are independent of these finite checks.
