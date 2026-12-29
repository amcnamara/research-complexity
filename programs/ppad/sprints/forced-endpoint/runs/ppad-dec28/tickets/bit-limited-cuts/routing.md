# Disjoint paths give one rank test for many different cuts

**WIDTH · structural lemma.** Consider the [locality-two matchings](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#the-printed-maps) on an oriented copy of an undirected simple connected graph $G$. Write $`a_i`$ for the data bit of vertex $i$. On enabled tails all enables are one, colour is the printed bit, phase and both auxiliary vectors are zero. Data and selectors are free. The only remaining tests are

```math
 z_e=\begin{cases}
 a_i & d_e=0,\\[0pt]
 a_j & d_e=1
 \end{cases}
 \qquad(e=(i,j)).
```

The source is disabled. These tails are all genuine endpoints. Every other word with the same fixed flags fails to be an endpoint. Thus any exact endpoint indicator, with or without the source, restricts here to this support.

## A rank inequality

Let $F$ over a field be nonzero at every legal word of this slice and zero at every illegal one. Elsewhere it can be arbitrary. In particular the normalized indicator over the reals works. For any exact sum $`F=\sum_j M_j`$ on the slice, use a possibly different bipartition of the physical bits for each term. Write $`r_j`$ for its matrix rank across its own cut before restriction, and $`A_j`$ for the set of vertices whose data bits lie on a chosen side. There is no bound on signs or coefficients.

Take **one** family of $p$ vertex-disjoint nontrivial paths in $G$. Orient their traversals independently of the input wiring. Let $Y$ and $Z$ be their starts and ends respectively. Put

```math
 d_j=\bigl|\,|A_j\cap Y|-|A_j\cap Z|\,\bigr|.
```

Then the same paths test the whole sum, giving

```math
 2^p\le \sum_j r_j\,2^{p-d_j}.
 \qquad (1)
```

In particular $`\sum_j r_j\ge 2^{\min_j d_j}`$. Only the distribution of data bits across the proposed cuts matters in (1).

## The common matrix

On each path index vertices from zero, starting at its source. Fix the copy on step $`i\to i+1`$ to $`i\bmod 2`$. Interpret a selector in path order, complementing it for a backwards edge. Decode the bit of each vertex as its data bit XOR its index parity. For decoded values at the ends of a step the choices are as follows.

| Current | Next | Possible selector in traversal order |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 or 1 |
| 1 | 0 | none |
| 1 | 1 | 1 |

Indeed, the current bit supplies the pinned copy exactly when its decoded value is zero, and the next supplies it exactly when its decoded value is one. Hence decoded bits never decrease. Equal decoded endpoints force a constant sequence and a unique selector on every step.

Pin data outside the paths to zero. On all unused edges, including chords and edges between paths, fix the printed selector to zero and **sum** the copy. This leaves exactly one choice for each copy at any data assignment. Sum the remaining path selectors and internal vertex bits. Retain only the starts as rows and ends as columns, using their decoded values in the same path order. In lexicographic order, a row strictly above its column in numerical value has some coordinate one against zero and has no legal completion. On the diagonal each path has its unique completion, and the unused coordinates are forced. Thus the matrix is upper triangular with nonzero diagonal. This proves rank $`2^p`$ even when weights on different legal words vary and the off-diagonal sums cancel. The same conclusion holds for zero paths by taking one legal completion.

## The competing terms

Every pin, one-bit relabelling or one-bit sum acts separately on the two sides of every cut. Each of the $`r_j`$ products from a rank factorization stays a product across the remaining variables of its own split. For a term orient the proposed split so its first side contains at least as many starts as ends. Suppose this side contains $b$ ends and the other side contains $c$ starts. Then $`b+c=p-d_j`$.

For a row $x$ and column $y$, each such product can be written as

```math
 f(x,\pi(y))\,g(\rho(x),y),
 \qquad |\mathrm{range}(\pi)|\le 2^b,\quad
 |\mathrm{range}(\rho)|\le 2^c,
```

where $`\pi`$ reads those $b$ ends and $`\rho`$ those $c$ starts. Factor it through the pairs $`(u,v)`$ of their possible values. The left matrix entry is $`[\rho(x)=v]f(x,u)`$ and the right one is $`[\pi(y)=u]g(v,y)`$. Summing over pairs retains just the desired product. Concatenate the factorizations for **all** products, keeping their indices disjoint. The inner dimension is at most the right side of (1). This proves (1) by the common matrix rank. The proof makes no comparison between the rank of one term on its own cut and its rank on another proposed cut.

The dimension loss is the usual multilinear rank argument. Compare [Alon, Kumar and Volk, Proposition 2.4](https://arxiv.org/pdf/1708.02037v3#page=9). The step specific to this family is the alternating pin restriction with a unique completion on each diagonal, independent of where any selector or copy is placed.

## Formal coverage

[Routing.lean](Routing.lean) proves the decoded order and diagonal existence and uniqueness for arbitrary path length, then the full rank conclusion for a sum of fibres with the stated zeros and unique nonzero diagonal extensions. It proves the common product factorization bound and combines them in `Routing.simultaneous` for any field, any finite number of cuts and any uniform lower bound on the imbalances. The graph-to-path construction, translation of labels into the fibre hypotheses, selection of orientations, rank factorization of the input terms and gate accounting remain hand arguments.

Replay from the repository root with Lean 4.19.0 and the existing Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
base=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  ~/.elan/bin/lean --trust=0 -j2 -DwarningAsError=true "../$base/Routing.lean")
```

`#print axioms` reports no axioms for `diagonalExists`, only `propext` and `Quot.sound` for `monotonePath` and `diagonalUnique`, and additionally `Classical.choice` for `routedRank`, `productSum` and `simultaneous`.
