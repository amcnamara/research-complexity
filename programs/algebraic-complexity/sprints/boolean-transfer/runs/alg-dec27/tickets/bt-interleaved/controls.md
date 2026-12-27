# Controls for the two checkerboard readings

## Hidden and public projections

If the observer commits to using only labels of one perfect matching in its weights, any free off-matching edge whose endpoints are otherwise pinned gives two witnesses with the same word. They cancel in every such sum. More strongly, on independent two-label switches covering a hidden domino tiling, **any** different perfect matching misses at least one of those switches, so its projection has all multiplicities even.

For example, tile an even square by $`2\times2`$ cells and choose horizontal or vertical dominoes separately in each cell. This gives $`2^{n^2/4}`$ perfect matchings. Put a free binary label on every domino edge and pin all other labels. On the uniform choice among these tilings, a query seeing only one perfect matching hits with probability at most $`2^{-n^2/4}`$, for any order or width. The zero-transcript coupling in the [main proof](README.md#threshold-and-cost) therefore costs at least $`2^{n^2/4}/3`$ queries in this **projection-restricted** model with a NO alternative. Uniformly guessing a matching does not justify the unrestricted upper bound.

Conversely the matching promise need not hold on a two-row mask. For $`n\ge4`$ use the two independent binary switches

```math
 (1,2)\!-\!(1,3),\qquad (2,1)\!-\!(3,1)
```

in one-based coordinates, and pin all other labels. An injective matching projection would have to see both switches. They occupy both neighbors of the corner $`(1,1)`$, so no perfect matching contains them both. This is an instance with at most two enabled tuples per site. If exact counts of two are required, at a singleton table add one row using ones on all incident edges on the black side or twos on the white side. No added row can agree with its neighbors there. The [random order](README.md#a-single-distribution-of-orders) uses the entire tuple at every site on all these inputs.

## A conditional rank argument that fails

Suppose the current outer black and white vertices belong to **different** independent dominoes. The two labels of each domino give the four terms

```math
 \sum_{a,b\in\{0,1\}} U_a Y_{ab} V_b .
```

The two hidden completions of a switch are distinguishable by their inner tuples. The chosen matrices for these tuples can still coincide. Concretely, use three free binary dominoes of a common perfect tiling, with all other edges pinned. Order the first black site on domino one and the last white site on domino two. Such a prefix can also arise from the random order if those sites are adjacent across dominoes, as in a horizontal edge between two vertical dominoes. Condition on identity factors at the inner partners of these two outer sites for both labels. On the third domino use identity at one end and $`I,I+e_1e_2^\top`$ at the other, and use identity at all pinned sites. These choices have positive probability for every $`w\ge2`$. The two contributions on the third domino sum to $`P=e_1e_2^\top`$. All four $`Y_{ab}`$ equal $P$. Hence the new matrix is

```math
 (U_0+U_1)P(V_0+V_1).
```

This is rank one precisely if the two independent uniform nonzero columns differ and the two independent uniform nonzero rows differ. The probability is

```math
 \left(1-\frac{1}{2^w-1}\right)^2 .
```

At width two it is $`4/9`$. For $`w\ge128`$ the loss exceeds $`5\cdot 2^{-w^2/64}`$, since $`w^2/64\ge2w`$. Thus the [aligned estimate, equation (9)](../bt-matrix/matching.md#controlling-losses-of-rank-at-growing-width) at `4814d95b9db9894e9efb0c5c29b0d800d98a3c26` cannot simply be applied to a selected coefficient after conditioning on all inner randomness. A positive-probability conditioning event alone gives no lower bound over all query orders. In this example the outer two sites have not completed a varying edge, so the main proof would keep exposing sites.

## Same distribution on two orientations

Fix two black sites followed by two white sites of a square. Put the white sites in the order making one tiling nested. The other tiling is crossed. With both switches free, the two patterns are $`x,y,y,x`$ and $`x,y,x,y`$. For the same distribution of independent uniform invertible tuple matrices, insert a fixed middle matrix $A$. At width two [controls.py](controls.py) counts the rank laws of the sums.

| Pattern | Rank of $A$ | Probability of rank zero | Rank one | Rank two |
| --- | --- | --- | --- | --- |
| Nested | 1 | $`19/81`$ | $`34/81`$ | $`28/81`$ |
| Crossed | 1 | $`16/81`$ | $`43/81`$ | $`22/81`$ |
| Nested | 2 | $`5/18`$ | $`7/18`$ | $`1/3`$ |
| Crossed | 2 | $`5/24`$ | $`3/8`$ | $`5/12`$ |

To reduce the enumeration, condition on the label-zero factors. On each side of $A$ change bases between successive slots starting at $A$ and moving outwards, setting each zero factor to identity. The fresh label-one matrices stay independent uniform invertibles since left and right multiplication by fixed invertibles are bijections. The outside basis changes preserve rank. This leaves $`6^4`$ choices. The enumeration checks fixed representatives of ranks one and two. The same laws hold at each rank by absorbing changes of basis of $A$ in its adjacent factors before normalizing.

The crossed order loses less often in these two unconditional rank tests. This finite observation is distinct from the estimate over arbitrary orders of the edges in the main proof.

## Order check

On the $`2\times3`$ rectangular grid the script checks the $`7!=5040`$ edge orders for each of the 127 nonempty marked sets. It checks the active-site count at every exposed prefix up to success and the failure probabilities after each number of trials. The largest probabilities of reaching and failing one, two or three trials were $`4/5`$, $`4/15`$ and $`1/14`$, respectively. No fourth trial failed. This checks the exposure rule independently of the matrices. For each set and trial number it also compares the exact failure frequency to the relaxed recurrence, and that recurrence to the geometric bound. The upper bound for arbitrary grid size is the counting proof in the [coverage section](README.md#coverage-of-a-varying-edge).

## Closest comparisons and limits of the search

- The [parent](../bt-matrix/README.md) at `4814d95b9db9894e9efb0c5c29b0d800d98a3c26` proves the order-independent collision lower bound used here and a small-width upper bound when one public matching distinguishes witnesses. The [earlier scalar comparison](../bt-local/README.md) at `0d744f84306bd6574e89381675edb68608b13454` allows changing the partition. Its group weights commute. Neither argument supplies a short block with a rank gain for hidden interleaved labels.
- [Meyer, Swartworth and Woodruff, ICML 2025](https://proceedings.mlr.press/v267/meyer25a.html), [version 2, Theorems 18–19](https://arxiv.org/pdf/2502.08029v2#page=10), treat finite alphabets and zero testing with Kronecker measurements. In Theorem 19(i) the real tensor lower bound uses a product of scalar inner products. The new block map uses matrix products, and its two-sided rank estimate exploits consistent readings at both ends of an edge.
- In the terminology of [Forbes and Guruswami, Definition 2.4](https://arxiv.org/pdf/1411.7455v1#page=5), [RANDOM 2015](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.800), the small-subspace step in [the block proof](block.md#recovering-one-extra-dimension) bounds failures of lossless rank condensation. Here the map has a prescribed product form over the binary field. The gain uses a diagonal minor before applying that map on each side.
- [Rakhshan and Rabusseau, AISTATS 2020](https://proceedings.mlr.press/v108/rakhshan20a.html), [version 1, Theorem 2](https://arxiv.org/pdf/2003.05101v1#page=5), study real norm preservation with tensorized random projections. Two follow-ups address subspace injection directly. [Cazeaux, Dupuy and Figueroa Justiniano, version 3, Theorem 3.9](https://arxiv.org/pdf/2603.11009v3#page=8) gives a least singular value guarantee for TTStack. [Camaño, Epperly, Meyer and Tropp, version 1, Proposition 5.2](https://arxiv.org/pdf/2606.15350v1#page=35) obtains an injection from quadratic form bounds on random matrix product states. These are numerical guarantees. Here each edge label is present in two constrained site tuples, and [the binary subspace statement](README.md#a-linear-consequence) concerns exact nonvanishing and rank. It supplies no norm comparison or fast evaluation guarantee.

The local program and archive searches used operations including repeated variables, matrix product queries and hidden matchings. Some archive vectors were stale, so those results used lexical fallback. Public searches covered tensor sketches, rank condensers and tensor train projections. The offline citation sample used the 10 November 2026 S2AG CS snapshot, July 2026 Crossref–arXiv links and arXiv updates through 25 December 2026. References and citing records were sampled in both directions for the preprints with DOI checks where available. The conference DOI for the rank condenser comparison did not resolve to an offline S2AG record. Recent follow-ups were checked as preprints. These checks are incomplete, and priority remains open.

## Verification

The [exposure calculation](Exposure.lean) proves the geometric upper bound on the finite recurrence under the closed neighborhood size bound. It also proves the active-site cap assuming each such site belongs to an edge touched at a trial. Identifying these hypotheses and the recurrence with the stopped grid order is a hand argument.

The finite arithmetic in [Potential.lean](Potential.lean) verifies the comparison in [the block proof](block.md#combining-the-bounds) assuming its moment and gain inequalities. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` for `Interleaved.two_children`, `Interleaved.Exposure.active_cap` and `Interleaved.Exposure.tail`. The rank tails, stopping argument, induction, lower-bound application and consequences are hand proofs. [controls.py](controls.py) checks finite examples only. No independent verification or priority claim is intended.

Run from the checkout root, setting `packages` to the built Lake packages directory.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-interleaved
python3 -B -Werror "$d/controls.py"
node graph/github_math.cjs "$d/README.md" "$d/block.md" "$d/controls.md"
dir="$PWD/$d"
packages="$HOME/Workspace/math/.lake/packages"
for src in Exposure.lean Potential.lean
do
  (cd lean && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$dir/$src")
done
```
