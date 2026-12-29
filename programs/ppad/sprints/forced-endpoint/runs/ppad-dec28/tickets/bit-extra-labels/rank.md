# Tree cuts with arbitrarily many helper leaves

Keep the hypotheses and notation of the [padding proof](padding.md), even with a decoder guaranteed only on the answers. Over any field, take a tensor on $Y$ whose support is **exactly** $`L(F)`$ with any nonzero entries there. In any tree of maximum degree three with one coordinate per leaf, some edge gives a matrix of rank

```math
2^{\Omega_{a,b}(B_0)}
```

across the two sides. The variable order along a path is one application. On a tree each bond of dimension $d$ gives at most $d$ outer products across that cut, so field cancellation cannot bypass this bound. Here $`B_0`$ has the two original choices in the [graph estimates](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md).

Two changes are needed to carry over the [earlier tree proof](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/trees.md). There may be arbitrarily many leaves, and a decoded word can have the right edge bits while its input was never in the image. In particular freezing a distinct set of labels for each inverse helper row would not yield the required pin bound.

## Use local equations for image membership

For one shore consider all the following checks on a new word $y$.

1. The raw decoder values, after removing the edge offsets, agree on pairs incident at that shore's vertices.
2. For **every** new position $j$, require $`L_j(D(y))=y_j`$.

Together they characterize membership of $y$ in the corresponding transported layer, by whole-layer recovery and [the image test](Reads.lean). Indeed the first check makes $`D(y)`$ a word on that shore, and the second reconstructs the given $y$. In the full bijection model one could instead require the original fixed bits to decode correctly. Re-encoding works for both models.

On a mixture of two encoded words from one shore, across any given cut, each check depends on at most

```math
s=\max(2ab,\ a+a^2b)
```

old labels of that shore. The second check reads $`y_j`$, using at most $a$ labels, and at most $a$ decoded edges, each using at most $`ab`$ labels. The count is over the two sides **together** because the selection of a side for each queried new position is fixed. Every check passes on diagonal mixtures. Only the support per check enters below. The number of checks can grow with the enlarged cube.

## From small rank to closure of splices

Let $W$ be the greatest edge rank. At one cut take a maximal disjoint packing of active checks as in [the product argument](padding.md#partition-by-decoder-reads). A check is active if some splice of two assignments respecting the current zero pins fails it. Disjointness is on unpinned label sets. While there are fewer than $`n/4`$ pins, make the temporary choice of two opposite-shore witness edges and freeze at most $`2ab\le s`$ fresh labels to exclude the other layer and the source. Discard at most $s$ packing members touched by the freeze. These are temporary steps for counting.

Suppose $r$ members survive. For each, fix a pair of failing patterns, indexed 1 for the row side and 0 for the column side. For each $`z\in\{0,1\}^r`$ take one labelling using its designated pattern on each of the disjoint supports, respecting the pins and freeze. Use the two projections of its encoding for the row and column with index $z$. The diagonal is nonzero by the freeze. For a lexicographically larger row index than column index, the first differing support supplies the failing pair. Either a shore equality fails with the opposite layer excluded, or re-encoding fails and the word cannot be an allowed image. This gives a triangular matrix with a nonzero diagonal. Therefore $`2^r\le W`$, and the entire packing has at most $`s+\log_2 W`$ members.

Remove the temporary freeze and pin the union of the packing to zero. A check still active has lost at least one unpinned label. After at most $s$ rounds all splices of words whose initial labels respect these pins stay **in the layer image**. This requires at most $`s^2(s+\log_2 W)`$ pins per shore per cut. If the procedure reaches $`n/4`$ pins earlier then $`\log_2 W=\Omega_{a,b}(n)`$ already.

## Count cut edges by marks and protect only old labels

Root the tree by subdividing an edge, giving two children at the root. Give the leaves in $`J=\bigcup_e J_e`$ weight one and all other leaves weight zero. In postorder cut the parent edge when the still attached weight below a nonroot node exceeds $`B_0/2`$. Each removed component has weight at most $`B_0`$ since both child contributions are at most $`B_0/2`$. The root remainder also has weight at most $`B_0`$. This costs at most $`2bM/B_0`$ cuts, independent of the number of weight-zero leaves. Subdividing the original edge repeats an existing partition. Keep every leaf in its component, including the weight-zero leaves.

On each shore take the union $P$ of the pins over these cuts. For one incident edge per pinned vertex also pin all input labels used by its decoder through $L$. The enlarged set $`P'`$ satisfies

```math
|P'|\le (1+ab)|P|\le(1+ab)(2bM/B_0)s^2(s+\log_2 W).
```

Start with an encoded word per part with labels zero on $`P'`$. Any block mixture of these words decodes with offset zero at the chosen edge of each original pin, since every query there agrees with the all-zero **label** assignment. Begin with the entire root part's chosen word, using any admissible word if that part has no leaves. Process cut edges in parent-before-child order, replacing the descendant side by the corresponding part's assigned word on that side. Each intermediate word is a mixture of entire blocks. It is also an encoded layer word, by induction using the splice closure for each next cut. The chosen-edge observation keeps its labels zero on $P$ after each splice. The induction needs no persistence of zeros on $`P'\setminus P`$, and imposes no separate pins for auxiliary output positions.

We now have all prescribed block mixtures on both shores satisfying the recovered equations. If $`\log_2 W\le c B_0`$ for sufficiently small $c$ depending on the caps, the two enlarged sets together have size at most $`2^{-4ab(64ab)} n/128`$ for all large $n$. The [marked-block forest contradiction](padding.md#partition-by-decoder-reads) applies, proving the bound. The contradiction uses just the edge decoder reads. The extra re-encoding checks are needed only for closure while joining cuts.

## Why contraction is also safe here

As a cross-check one can first sum the tensor over all unmarked positions. If two supported words agree on the marked positions, their decoded edge data agree and hence so do the words themselves. Thus each new entry is a sum with at most one nonzero term, in **every** field. The projected support has the same local encoder restricted to the marks and the same edge decoder. Rank cannot increase across any original cut because rows and columns are summed separately. Pruning unmarked leaves and suppressing degree-two vertices gives cuts induced by original edges. One can therefore use the same re-encoding proof on the shortened image, which has at most $`bM`$ positions. This contraction observation concerns ranks. The full ordered proof groups states across marked boundaries without determinizing a projected scan.
